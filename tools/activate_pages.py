"""Reveal the staged demo links only after GitHub Pages serves this checkout."""
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://sparklingneuronics.github.io/sparkling-factory/"
PAGES = ("README.md", "GUIDE.md", "FAQ.md", "REFERENCE.md")


def activate(root=ROOT, fetch=urlopen):
    # No uploads or settings changes. A redirect to a sign-in page must fail too.
    for resource, filename in [("", "index.html"), ("checkout.html", "checkout.html")]:
        expected = (root / "docs" / filename).read_bytes()
        with fetch(SITE + resource, timeout=15) as response:
            if response.read(len(expected) + 1) != expected:
                raise SystemExit(f"Pages does not yet serve the expected {filename}. No edits made.")
    edits = {}
    for name in PAGES:
        file = root / name
        before = file.read_text(encoding="utf-8")
        after = re.sub(r"^<!-- pages (.+?) -->$", r"\1", before, flags=re.M)
        if after != before:
            edits[file] = after
    for file, text in edits.items():
        file.write_text(text, encoding="utf-8")
    print(f"Verified both demos. Updated {len(edits)} pages locally. Review the diff before committing.")


if __name__ == "__main__":
    activate()
