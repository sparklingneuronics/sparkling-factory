"""Run from the repository root with Playwright and Google Chrome installed."""
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / "docs/index.html").as_uri()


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
    page.locator("#next").click()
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
        browser.close()
