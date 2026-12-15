"""Static checks and a disposable Git fixture. Run with Python 3.10+ and PyYAML."""
import json
from html.parser import HTMLParser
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

# GitHub renders the pictures from local files, including separate phone artwork.
class Pictures(HTMLParser):
    def __init__(self, doc):
        super().__init__()
        self.doc = doc

    def handle_starttag(self, tag, attrs):
        if tag in {"source", "img"}:
            values = dict(attrs)
            src = values["srcset" if tag == "source" else "src"]
            target = (self.doc.parent / src).resolve()
            assert target.is_relative_to(root) and target.is_file(), (self.doc, src)
            if tag == "img":
                assert values.get("alt", "").strip(), src

for f in root.rglob("*.md"):
    if any(p.startswith(".") for p in f.relative_to(root).parts):
        continue
    content = f.read_text(encoding="utf-8")
    pictures = Pictures(f)
    pictures.feed(content)
    pictures.close()
    for link in re.findall(r'\]\(([^ )]+)\)', content):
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
# Check the overnight example against its published limits, including midnight.
log = read("examples/decision-log.md")
total, concurrent = map(int, re.search(r"at most (\d+) agents in all, (\d+) at once", log).groups())
rows = re.findall(r"^\| (\d\d:\d\d) \| (\d\d:\d\d) \|", log, re.M)
assert len(rows) == int(re.search(r"(\d+) starts", log)[1]) <= total
def minutes(clock):
    h, m = map(int, clock.split(":"))
    assert 0 <= h < 24 and 0 <= m < 60
    return h * 60 + m
start = minutes(re.search(r"\*\*Started\*\* .*? at (\d\d:\d\d) UTC", log)[1])
def elapsed(clock):
    return (minutes(clock) - start) % 1440
end = elapsed(re.search(r"\*\*Ended\*\* .*? at (\d\d:\d\d) UTC", log)[1])
cutoff = elapsed(re.search(r"\*\*End:\*\* .*? at (\d\d:\d\d) UTC", log)[1])
jobs = [(elapsed(a), elapsed(b)) for a, b in rows]
assert all(0 <= a < b <= end and a < cutoff for a, b in jobs)
assert max(sum(a <= t < b for a, b in jobs) for t, _ in jobs) <= concurrent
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

assert (root / plugin["icon"]).is_file()
print("Verified plugin icon and picture sources and text alternatives throughout the documentation.")
