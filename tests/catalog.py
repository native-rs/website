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
            repos = {"Hub": "hub", "Срез": "srez", "Clip": "clip", "Path": "path",
                     "Flow": "flow", "Pack": "pack", "Run": "run", "Shell": "shell",
                     "Peek": "path", "Find": "path", "Disk": "path"}
            rows = page.locator("article")
            names = rows.locator("h2").all_text_contents()
            assert sorted(names) == sorted(repos)
            snapshots = set()
            companions = {"Peek", "Find", "Disk"}
            companion_tags = set()
            for row, name in zip(rows.all(), names):
                root_url = "https://github.com/native-rs/" + repos[name] + "/releases/"
                release = row.locator("a.install")
                url = release.get_attribute("href")
                asset = row.locator("a.snapshot")
                direct = asset.get_attribute("href")
                digest = row.locator("a.checksum").get_attribute("href")
                assert direct.startswith(root_url + "download/") and direct.endswith(".exe")
                tag, filename = direct.removeprefix(root_url + "download/").split("/")
                assert filename.startswith((name if name != "Срез" else "Srez"))
                if name in companions:
                    assert tag.startswith("light-v") and url == root_url + "tag/" + tag
                    companion_tags.add(tag)
                else:
                    assert tag.startswith("v") and url == root_url + "latest"
                assert digest == (direct.rsplit("/", 1)[0] + "/SHA256SUMS.txt"
                                  if name == "Shell" else direct + ".sha256")
                assert asset.inner_text().split()[1] in filename
                assert release.bounding_box()["height"] >= 40
                snapshots.add(direct)
            assert len(snapshots) == len(repos)
            assert len(companion_tags) == 1
            assert page.locator(".plans a").count() == 0
            page.screenshot(path=output / f"{mode}-{width}.png", full_page=True)
        page.keyboard.press("Tab")
        assert page.locator("a:focus").get_attribute("href") == "#downloads"
        page.keyboard.press("Enter")
        assert page.url.endswith("#downloads")
        page.close()
    browser.close()
