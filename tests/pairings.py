"""Install optional pairings together on a disposable CI runner only.

No model calls, session hooks or browser tools are needed for plugin discovery.
"""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

# The official Anthropic marketplace requires a branch or tag. Pin the other two.
sources = [
    ("sparklingneuronics/sparkling-skills", "f35566c7bf1ea49996c6bf98be9e34aa4faf6da0",
     "dispatch@sparkling-skills", ["codex"]),
    ("anthropics/skills", "main",
     "example-skills@anthropic-agent-skills", ["frontend-design", "webapp-testing"]),
    ("obra/superpowers", "522986dabe61efd8bee711a6ffe30df679cf6195",
     "superpowers@superpowers-dev", ["brainstorming"]),
]


def check():
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        raise SystemExit("Use a disposable GitHub-hosted runner. This check changes plugin settings.")
    with TemporaryDirectory() as work:
        for repo, ref, plugin, _ in sources:
            if repo == "anthropics/skills":
                # Claude verifies the official publisher from the GitHub source.
                source = f"{repo}#{ref}"
            else:
                folder = Path(work) / repo.split("/")[1]
                subprocess.run(["git", "init", "-q", str(folder)], check=True)
                subprocess.run(["git", "-C", str(folder), "fetch", "-q", "--depth=1",
                                "https://github.com/" + repo + ".git", ref], check=True)
                subprocess.run(["git", "-C", str(folder), "checkout", "-q", "--detach", ref], check=True)
                source = str(folder)
            subprocess.run(["claude", "plugin", "marketplace", "add", source], check=True)
            subprocess.run(["claude", "plugin", "install", plugin], check=True)
        plugins = json.loads(subprocess.check_output(["claude", "plugin", "list", "--json"]))
        for _, _, plugin, skills in sources + [("", "", "sparkling-factory@sparkling-factory",
                                                ["night-shift", "second-opinion"])]:
            entry = next(p for p in plugins if p["id"] == plugin)
            assert entry["enabled"] and not entry.get("errors"), entry
            root = Path(entry.get("readFromFolder") or entry["installPath"])
            for name in skills:
                assert (root / "skills" / name / "SKILL.md").is_file(), (plugin, name)
            print(plugin, entry["version"], "enabled with", ", ".join(skills))


if __name__ == "__main__":
    check()
