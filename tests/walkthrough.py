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
    for label, result in [("Undo immediately", "Table 9 is Daniel’s again."),
                          ("Seat Priya’s party first", "Priya keeps table 9.")]:
        page.locator("summary").filter(has_text=label).click(timeout=3000)
        assert page.get_by_text(result, exact=True).is_visible()
    page.close()
    print(f"{width}px README artwork and both table 9 outcomes passed")


def walk(page, path, pause=0):
    page.goto(f"{url}?path={path}&v=2")
    assert page.locator("#path").inner_text().startswith(path + " ·")
    steps = 4 if path == "C3" else 7
    for i in range(steps):
        assert page.locator("#count").inner_text() == f"Step {i+1} of {steps+1}"
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if (path, i) in {("C3", 1), ("C2", 2)}:
            assert page.locator('[data-do="undo:daniel"]').count() > 0
        if (path, i) == ("C2", 3):
            assert not page.locator('[data-do="undo:daniel"]').count()
            assert "Undo" in page.locator("#words").inner_text()
        if (path, i) == ("C3", 2):
            assert "again" in page.locator("#words").inner_text()
        control = page.locator("#next")
        if pause:
            control.hover()
            page.wait_for_timeout(pause)
            control.click()
        elif path == "C3" and i < 2:
            # Exercise the actual host buttons as well as the guided controls.
            page.locator("#app .tap-here").press("Enter", timeout=3500)
        else:
            control.press("Enter")
    end = page.locator("#words").inner_text()
    assert "The end." in end and ("table 9" if path == "C3" else "Daniel still eats here") in end
    if pause:
        page.wait_for_timeout(pause)


def record(browser, folder):
    size = {"width": 1280, "height": 900}
    page = browser.new_page(viewport=size, record_video_dir=folder, record_video_size=size)
    for path in ["C3", "C2"]:
        walk(page, path, pause=3400)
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
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    for path in ["C3", "C2"]:
        walk(page, path)
        page.locator("#prev").press("Enter")
        assert "The end." not in page.locator("#words").inner_text()
    page.goto(url + "?path=C2&step=2&v=2")
    assert "Give away" in page.locator("#words").inner_text()
    page.goto(url + "?path=C3&v=1")
    assert "Daniel Okonkwo" in page.locator("#words").inner_text()
    page.goto(url + "?path=A1")
    assert page.locator("#path").inner_text().startswith("A1 ·")
    page.goto((root / "docs/checkout.html").as_uri() + "?path=B1")
    assert page.locator("#path").inner_text().startswith("B1 ·")
    assert not errors, errors
    page.close()
    print(f"{width} × {height} passed booking, keyboard navigation and checkout links")


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for size in [(320, 640), (390, 844), (1280, 800)]:
            check(browser, *size)
            check_readme(browser, size[0])
        if folder := os.environ.get("BOOKING_VIDEO_DIR"):
            record(browser, folder)
        browser.close()
