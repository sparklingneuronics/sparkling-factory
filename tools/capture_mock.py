"""Record the actual, unchanged checkout mock for the README.
Optional documentation tool only; no factory runtime dependency.

Install: python -m pip install playwright pillow
         python -m playwright install chromium
Run:     python tools/capture_mock.py
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image, ImageOps, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MOCK = ROOT / "examples/mock/example.html"
OUTPUT = ROOT / "assets/mock-demo.gif"
W, H = 800, 880

def card(image, caption):
    canvas = Image.new("RGB", (W, H), "#0B122E")
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 28)
    except OSError:
        font = ImageFont.load_default(size=24)
    draw.text((24, 18), caption, font=font, fill="#F5F7FF")
    image = ImageOps.contain(image.convert("RGB"), (W-48, H-80))
    canvas.paste(image, ((W-image.width)//2, 60+(H-80-image.height)//2))
    return canvas

def main():
    frames, durations = [], []
    with TemporaryDirectory() as temp, sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1000, "height": 850},
                                device_scale_factor=1, color_scheme="light")
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        def snap(caption, ms=1800):
            page.wait_for_timeout(350)
            assert page.evaluate("!!window.mock"), "Mock did not initialize"
            file = Path(temp) / "frame.png"
            page.screenshot(path=str(file), animations="disabled")
            with Image.open(file) as im:
                frames.append(card(im, caption))
            durations.append(ms)
        # Drive the existing page using its actual controls, not recreated UI.
        page.goto(MOCK.as_uri()+"?path=B1&v=1&view=phone&t=light")
        snap("01  Try the checkout on a phone")
        for _ in range(4):
            page.locator("#next").click()
        snap("02  Walk the payment path")
        page.locator("#next").click()
        assert page.evaluate("window.mock.state.app.refused") == "4821"
        snap("03  A declined card: address stays", 2500)
        page.locator("#quiet summary").click()
        page.locator('[data-bar="variant:2"]').click()
        assert page.evaluate("window.mock.state.variant") == "2"
        snap("04  Compare the step-by-step variant", 2500)
        page.locator('[data-bar="view:desktop"]').click()
        assert page.evaluate("document.documentElement.dataset.view") == "desktop"
        snap("05  Same moment, desktop layout", 2500)
        assert not errors, errors
        browser.close()
    frames[0].save(OUTPUT, save_all=True, append_images=frames[1:],
                   duration=durations, loop=0, optimize=True, disposal=2)
    print(OUTPUT)

if __name__ == "__main__":
    main()
