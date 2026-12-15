"""Run from the repository root with Playwright and Google Chrome installed."""
import os
from pathlib import Path
from markdown_it import MarkdownIt
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
url = (root / "docs/index.html").as_uri()


def check_readme(browser, width):
    """Check the local Markdown rendering, independent of GitHub hosting."""
    page = browser.new_page(viewport={"width": width, "height": 900})
    page.route("https://**/*", lambda route: route.abort())
    # Use the same local origin as the demo so relative artwork can load.
    page.goto(url)
    html = MarkdownIt("commonmark", {"html": True}).enable("table").render(
        (root / "README.md").read_text(encoding="utf-8"))
    page.set_content(f'<base href="{root.as_uri()}/"><style>img{{max-width:100%}}</style>' + html)
    for pic in page.locator("picture img").all():
        assert pic.evaluate("el => el.complete && el.naturalWidth > 0")
        assert pic.evaluate("el => el.currentSrc.endsWith('-mobile.svg')") == (width <= 640)
    # Compare rendered pixels in the embedded SVG, without saving screenshots.
    if width in (390, 1280):
        hero = page.locator("picture img").first
        for mode in ("no-preference", "reduce"):
            page.emulate_media(reduced_motion=mode)
            variant = "hero" + ("-still" if mode == "reduce" else "")
            variant += "-mobile.svg" if width <= 640 else ".svg"
            page.wait_for_function(
                "name => document.querySelector('picture img').currentSrc.endsWith('/' + name)",
                arg=variant, timeout=3000)
            hero.evaluate("img => img.decode()")
            before = hero.screenshot(animations="allow")
            page.wait_for_timeout(1850)
            changed = hero.screenshot(animations="allow") != before
            assert changed == (mode == "no-preference"), (width, mode)
        print(f"{width}px hero motion and reduced-motion still passed")
    for label in ["Release table 08", "Add Undo", "Undo release", "Allow phone bookings",
                  "Keep online bookings only"]:
        page.locator("summary").filter(has_text=label).click(timeout=3000)
    for phrase in ["Restored · Lina", "Next mock", "Next check"]:
        assert page.get_by_text(phrase, exact=False).first.is_visible(), phrase
    page.close()
    print(f"{width}px README artwork, nested demo and both follow-up briefs passed")


def record(browser, folder):
    """Capture the real HTML walkthrough, including both simulated outcomes."""
    size = {"width": 1280, "height": 900}
    page = browser.new_page(viewport=size, record_video_dir=folder, record_video_size=size)
    page.goto(url)
    for button in ["next"] * 7 + ["back", "back", "back", "later", "next", "later"]:
        control = page.locator("#" + button)
        page.wait_for_timeout(1500 if button == "back" else 4800)
        control.hover()
        page.wait_for_timeout(650)
        control.click()
    assert "Online only" in page.locator("#name").inner_text()
    page.wait_for_timeout(5000)
    page.close()
    target = Path(folder).resolve() / "booking-walkthrough.webm"
    page.video.save_as(str(target))
    assert target.stat().st_size > 0
    playback = browser.new_page()
    playback.goto(url)
    playback.set_content(f'<video autoplay muted src="{target.as_uri()}"></video>')
    playback.wait_for_function("document.querySelector('video').currentTime > 0")
    assert playback.locator("video").evaluate("v => [v.videoWidth,v.videoHeight]") == [1280, 900]
    playback.close()
    print("Verified playback at 1280 × 900")


def check(browser, width, height):
    page = browser.new_page(viewport={"width": width, "height": height})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    page.keyboard.press("Tab")
    assert page.locator("#next").evaluate("el => el === document.activeElement")
    for step in range(1, 9):
        assert page.locator("#count").text_content() == f"Step {step} / 8"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, step)
        if step == 4:
            assert page.locator("#next").inner_text() == "Undo release"
        if step == 5:
            assert "Lina · 4 guests" in page.locator("#details").inner_text()
        if step == 6:
            assert page.locator("#name").inner_text() == "Undo after reload"
        if step == 7:
            assert page.locator("#later").is_visible()
        if step < 8:
            page.keyboard.press("Enter")
    assert "Phone entry" in page.locator("#name").inner_text()
    page.locator("#back").click()
    page.locator("#later").click()
    assert "Online only" in page.locator("#name").inner_text()
    page.keyboard.press("Enter")
    assert page.locator("#back").is_disabled()
    for _ in range(4):
        page.locator("#next").click()
    page.locator("#later").click()
    assert "Merges and pushes wait" in page.locator("#state").inner_text()
    page.keyboard.press("Enter")
    assert "0 merges" in page.locator("#details").inner_text()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("#later").click()
    assert "Online only" in page.locator("#name").inner_text()
    page.locator("#reset").click()
    assert page.locator("#state").inner_text() == "Reserved"
    assert not errors, errors
    page.close()
    print(f"{width} × {height} passed both choices, keyboard navigation and replay")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for size in [(320, 640), (390, 844), (1280, 800)]:
            check(browser, *size)
            check_readme(browser, size[0])
        if folder := os.environ.get("BOOKING_VIDEO_DIR"):
            record(browser, folder)
        browser.close()
