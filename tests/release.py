"""Static checks and a disposable Git fixture. Run with Python 3.10+ and PyYAML."""
import hashlib
import json
from html.parser import HTMLParser
from io import BytesIO
import runpy
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
import yaml

root = Path(__file__).resolve().parents[1]
read = lambda path: (root / path).read_text(encoding="utf-8")
market = json.loads(read(".claude-plugin/marketplace.json"))
entry, = market["plugins"]
assert entry["source"] == "./plugins/sparkling-factory"
package = root / entry["source"]
manifest = ".claude-plugin/plugin.json"
plugin = json.loads(read(package / manifest))
assert entry["name"] == market["name"] == plugin["name"] == "sparkling-factory"
assert entry["description"] == plugin["description"]
assert not (root / manifest).exists()
skills = sorted(package.glob("skills/*/SKILL.md"))
agents = sorted(package.glob("agents/*.md"))
assert {f.parent.name for f in skills} == {
    "brief", "decide", "mock", "night-shift", "second-opinion", "setup", "start"
}
assert {f.stem for f in agents} == {"blind-reviewer", "debug", "ops", "walker"}

# Keep the install boundary explicit. Review every new file before shipping it.
expected = {
    manifest, "LICENSE", "README.md", "assets/logo.svg",
    "skills/setup/project-rules.md", "skills/setup/decisions.md", "skills/setup/guards.md",
    "skills/start/principles.md", "skills/night-shift/decision-log.md",
    "skills/start/board-check.mjs", "skills/setup/board.md",
    "skills/mock/flow-scoring/rubric.md", "skills/mock/flow-scoring/scenarios.json", "skills/mock/flow-scoring/score.js",
    *(f.relative_to(package).as_posix() for f in skills + agents),
}
paths = list(package.rglob("*"))
assert not any(f.is_symlink() for f in paths)
actual = {f.relative_to(package).as_posix() for f in paths if f.is_file()}
assert actual == expected, actual ^ expected
size = 0
for name in sorted(actual):
    file = package / name
    body = read(file)
    assert not file.stat().st_mode & 0o111 and not body.startswith("#!") and "\0" not in body, name
    if name != "assets/logo.svg":
        size += file.stat().st_size
    # Guard against reintroducing credential reads and dynamic shell evaluation.
    assert not re.search(r"\.env\b|\$\{?[A-Z_]+|\b(?:curl|wget|eval)\b|job-settings\.sh", body), name
assert size <= 500 * 1024
assert plugin["icon"] == "./assets/logo.svg"
for name in ["assets/logo.svg", "LICENSE"]:
    assert read(package / name) == read(name)
icon = package / plugin["icon"]
assert icon.stat().st_size <= 256 * 1024
assert "<!DOCTYPE" not in read(icon)
for element in ET.parse(icon).iter():
    assert element.tag.split("}")[-1] in {"svg", "title", "desc", "g", "rect", "circle", "path"}
    assert all(not attr.startswith("on") and "href" not in attr for attr in element.attrib)
guards = read(package / "skills/setup/guards.md").split("```json\n", 1)[1].split("```", 1)[0]
rules = json.loads(guards)["permissions"]
assert set(rules) == {"ask", "deny"} and "Bash(git push *)" in rules["ask"]
assert "Bash(git push *--force*)" in rules["deny"]
for source, reference, heading in [
    ("WAY-OF-WORKING.md", "start/principles.md", "## Who does what"),
    ("examples/decision-log.md", "night-shift/decision-log.md", "## Shift Plan"),
]:
    bundled = read(package / "skills" / reference)
    original = read(source)
    section = original[original.index(heading):].rsplit("\n[", 1)[0]
    assert bundled[bundled.index(heading):].strip() == section.strip(), source
print(f"Verified package contents ({len(actual)} files, {size} non-image bytes).")
for f in skills + agents:
    meta = yaml.safe_load(f.read_text().split("---", 2)[1])
    assert meta["name"] == (f.parent.name if f in skills else f.stem), f
    assert isinstance(meta["description"], str) and meta["description"].strip(), f
for f in root.glob("assets/*.svg"):
    ET.parse(f)
# Pin the mock to the booking example revision cited in GUIDE.md.
mock = (root / "docs/index.html").read_bytes()
assert hashlib.sha1(b"blob %d\0" % len(mock) + mock).hexdigest() == "0ed01c03b402c853199e5f31d88d7e2e0f9e0e1c"
assert read("docs/checkout.html") == read("examples/mock/example.html")
for name in ["booking", "checkout"]:
    assert "MIT License" in read(f"docs/{name}-LICENSE.txt")
assert (root / "docs/.nojekyll").is_file()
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
    if f.name in {"README.md", "GUIDE.md", "REFERENCE.md", "FAQ.md"}:
        assert not re.search(r'download raw file|download (?:the )?html|\]\((?:docs/index|examples/mock/example)\.html\)', content, re.I), f
    pictures = Pictures(f)
    pictures.feed(content)
    pictures.close()
    for link in re.findall(r'\]\(([^ )]+)\)', content):
        if "://" in link:
            continue
        path, _, anchor = link.partition("#")
        target = (f.parent/path).resolve() if path else f
        assert target.is_relative_to(root) and target.is_file(), (f, link)
        if f.is_relative_to(package):
            assert target.is_relative_to(package), (f, link)
        if anchor:
            heads = re.findall(r'^#+ (.*)', target.read_text(), re.M)
            assert anchor in [re.sub('[^a-z0-9 -]', '', h.lower()).replace(' ', '-') for h in heads], (f, link)
for name in ["start", "night-shift"]:
    s = read(package / f"skills/{name}/SKILL.md")
    for trigger in ["night shift", "dark mode", "carry on without me", "I'm going to sleep, go on"]:
        assert trigger in s, trigger
for heading in ["Shift Plan", "Decision Log", "Morning Report"]:
    for f in [package / "skills/night-shift/SKILL.md", "examples/decision-log.md"]:
        assert heading in read(f)
for f in ["agents/ops.md", "skills/brief/SKILL.md"]:
    assert "Night Shift" in read(package / f)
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

# The board check reports what the board leaves out, and changes nothing.
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp) / "project"
    project.mkdir()
    def git(*args):
        identity = ["-c", "user.name=Fixture", "-c", "user.email=test@example.invalid"]
        return subprocess.check_output(["git", "-C", str(project), *identity, *args], text=True).strip()
    git("init", "-q", "-b", "main")
    git("commit", "-q", "--allow-empty", "-m", "Initial")
    for branch in ["listed", "forgotten"]:
        git("switch", "-q", "-c", branch, "main")
        (project / f"{branch}.txt").write_text(branch)
        git("add", f"{branch}.txt")
        git("commit", "-qm", branch)
    git("switch", "-q", "main")
    board = project / "docs/factory/board.md"
    board.parent.mkdir(parents=True)
    board.write_text(read(package / "skills/setup/board.md") + "\n## Work\n\n| AB-1 | `listed` | READY | | | |\n")
    before = git("status", "--porcelain", "--untracked-files=all"), git("for-each-ref")
    checked = subprocess.check_output(
        ["node", str(package / "skills/start/board-check.mjs"), "--root", str(project)], text=True)
    assert "forgotten +1" in checked and "listed +1" not in checked, checked
    assert "AB-1 is READY" in checked, checked
    assert (git("status", "--porcelain", "--untracked-files=all"), git("for-each-ref")) == before
print("Board check fixture passed.")

print("Verified plugin icon and picture sources and text alternatives throughout the documentation.")

# Exercise the launch switch offline. Neither a stale site nor a failed check
# may expose a link prematurely. A second successful run must be a no-op.
pages = runpy.run_path(str(root / "tools/activate_pages.py"))
with tempfile.TemporaryDirectory() as tmp:
    preview = Path(tmp)
    (preview / "docs").mkdir()
    for filename in ["index.html", "checkout.html"]:
        (preview / "docs" / filename).write_bytes(filename.encode())
    for name in pages["PAGES"]:
        (preview / name).write_text(read(name), encoding="utf-8")

    def serve(url, timeout):
        assert url.startswith(pages["SITE"])
        return BytesIO((url.removeprefix(pages["SITE"]) or "index.html").encode())

    try:
        pages["activate"](preview, lambda url, timeout: BytesIO(b"index.html"))
    except SystemExit:
        pass
    else:
        raise AssertionError("Mismatched checkout should prevent activation")
    assert all((preview / n).read_text() == read(n) for n in pages["PAGES"])
    pages["activate"](preview, serve)
    for name in pages["PAGES"]:
        visible = (preview / name).read_text()
        assert "<!-- pages " not in visible and pages["SITE"] in visible, name
    pages["activate"](preview, serve)
print("Verified staged demo links and launch checks offline.")
