"""Install pinned optional pairings together on a disposable CI runner only.

No model calls, session hooks or browser tools are needed for plugin discovery.
"""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

# Public sources, pinned so changes upstream need a new verification.
sources = [
    ("sparklingneuronics/sparkling-skills", "4e55709fc0f0c650eb6abc16054baa5aec3aae1d",
     "dispatch@sparkling-skills", ["codex"]),
    ("anthropics/skills", "c82f95bc9d46711013adb11f692bcd915f559ce0",
     "example-skills@anthropic-agent-skills", ["frontend-design", "webapp-testing"]),
    ("obra/superpowers", "522986dabe61efd8bee711a6ffe30df679cf6195",
     "superpowers@superpowers-dev", ["brainstorming"]),
]


def check():
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("RUNNER_ENVIRONMENT") != "github-hosted":
        raise SystemExit("Use a disposable GitHub-hosted runner. This check changes plugin settings.")
    with TemporaryDirectory() as work:
        for repo, sha, plugin, _ in sources:
            if repo == "anthropics/skills":
                # Claude verifies the official publisher from the GitHub source.
                source = f"{repo}#{sha}"
            else:
                folder = Path(work) / repo.split("/")[1]
                subprocess.run(["git", "init", "-q", str(folder)], check=True)
                subprocess.run(["git", "-C", str(folder), "fetch", "-q", "--depth=1",
                                "https://github.com/" + repo + ".git", sha], check=True)
                subprocess.run(["git", "-C", str(folder), "checkout", "-q", "--detach", sha], check=True)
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
