"""Static checks and a disposable Git fixture. Run with Python 3.10+ and PyYAML."""
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
read = lambda path: (root / path).read_text(encoding="utf-8")
plugin = json.loads(read(".claude-plugin/plugin.json"))
market = json.loads(read(".claude-plugin/marketplace.json"))
entry = market["plugins"][0]
assert entry["name"] == market["name"] == plugin["name"] == "sparkling-factory"
assert entry["source"] == "./" and entry["description"] == plugin["description"]
json.loads(read("templates/settings.json"))
skills = list(root.glob("skills/*/SKILL.md"))
agents = list(root.glob("agents/*.md"))
for f in skills + agents:
    meta = yaml.safe_load(f.read_text().split("---", 2)[1])
    assert meta["name"] == (f.parent.name if f in skills else f.stem), f
    assert isinstance(meta["description"], str) and meta["description"].strip(), f
for f in root.glob("assets/*.svg"):
    ET.parse(f)
assert (root/"assets/booking.gif").read_bytes().startswith(b"GIF8")
assert (root/"assets/social-preview.png").read_bytes().startswith(b"\x89PNG")
for f in root.rglob("*.md"):
    if any(p.startswith(".") for p in f.relative_to(root).parts):
        continue
    for link in re.findall(r'\]\(([^ )]+)\)', f.read_text()):
        if "://" in link:
            continue
        path, _, anchor = link.partition("#")
        target = (f.parent/path).resolve() if path else f
        assert target.is_relative_to(root) and target.is_file(), (f, link)
        if anchor:
            heads = re.findall(r'^#+ (.*)', target.read_text(), re.M)
            assert anchor in [re.sub('[^a-z0-9 -]', '', h.lower()).replace(' ', '-') for h in heads], (f, link)
for name in ["start", "night-shift"]:
    s = read(f"skills/{name}/SKILL.md")
    for trigger in ["night shift", "dark mode", "carry on without me", "I'm going to sleep, go on"]:
        assert trigger in s, trigger
for heading in ["Shift Plan", "Decision Log", "Morning Report"]:
    for f in ["skills/night-shift/SKILL.md", "examples/decision-log.md"]:
        assert heading in read(f)
for f in ["agents/ops.md", "skills/brief/SKILL.md"]:
    assert "Night Shift" in read(f)
print(f"Verified {len(skills)} skills, {len(agents)} agents, metadata, assets, links and Night Shift wording.")
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)/"project"
    project.mkdir()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(project), *args], text=True).strip()
    git("init", "-q", "-b", "main")
    (project/"CLAUDE.md").write_text("Existing instructions")
    git("add", "CLAUDE.md")
    git("-c","user.name=Fixture","-c","user.email=test@example.invalid","commit","-qm","Initial")
    before = git("rev-parse","HEAD")
    job = Path(tmp)/"job"
    git("worktree","add","-q","-b","booking",str(job))
    (job/"CLAUDE.md").write_text("Builder change")
    assert (project/"CLAUDE.md").read_text() == "Existing instructions"
    assert git("rev-parse","main") == before and not git("status","--porcelain")
print("Clean Git project and isolated branch fixture passed.")
