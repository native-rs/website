"""Check the real catalogue as a static site, with no external requests."""
from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
output = root / "previews"
output.mkdir(exist_ok=True)
with sync_playwright() as runtime:
    browser = runtime.chromium.launch(channel="chrome")
    for mode in ("light", "dark"):
        page = browser.new_page(color_scheme=mode, reduced_motion="reduce")
        page.goto((root / "index.html").as_uri())
        for width in (320, 390, 720, 1280):
            page.set_viewport_size({"width": width, "height": 900})
            page.evaluate("Promise.all(Array.from(document.images, img => img.decode()))")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert page.evaluate(
                "mode => Array.from(document.images).every(i => i.currentSrc.endsWith('-' + mode + '.svg'))",
                mode,
            )
            assert page.locator(".install").count() == 10
            links = page.locator(".install").evaluate_all("els => els.map(a => a.href)")
            assert len(set(links)) == 10
            hashes = page.locator(".checksum").evaluate_all("els => els.map(a => a.href)")
            assert hashes == [url + ".sha256" for url in links]
            assert page.locator(".plans a").count() == 0
            for link in page.locator(".install").all():
                url = link.get_attribute("href")
                assert url.startswith("https://github.com/native-rs/") and url.endswith(".exe")
                assert link.bounding_box()["height"] >= 40
            page.screenshot(path=output / f"{mode}-{width}.png", full_page=True)
        page.keyboard.press("Tab")
        assert page.locator("a:focus").get_attribute("href") == "#downloads"
        page.keyboard.press("Enter")
        assert page.url.endswith("#downloads")
        page.close()
    browser.close()
