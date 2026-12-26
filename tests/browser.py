"""Optional browser checks under the same path prefix as GitHub Pages."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

def check(browser, base, width):
    page = browser.new_page(viewport={"width": width, "height": 900})
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)

    def visit(target):
        response = page.goto(base + target)
        assert response and response.ok, target
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+2"), (target, width)

    visit("index.html")
    expect(page.locator("#drought")).to_be_attached()
    visit("explorer.html")
    page.locator("#q").fill("fog")
    expect(page.locator(".idea:visible")).to_have_count(2)
    page.locator("#q").fill("desalination")
    assert page.locator(".idea:visible").count() > 0
    page.locator("#q").fill("")
    first = page.locator("#fields input").first
    first.fill("31")
    first.evaluate("(node) => node.dispatchEvent(new Event('change', {bubbles:true}))")
    page.locator("#tabs button").nth(1).click()
    page.locator("#tabs button").first.click()
    expect(first).to_have_value("31")
    visit("research.html#ch-76")
    expect(page.locator("#ch-76")).to_be_attached()
    visit("atlas.html")
    expect(page.locator("#compare")).to_be_attached()
    visit("replay.html")
    expect(page.locator("#trialApp")).to_be_attached()
    visit("water.html")
    expect(page.locator("#countRange")).to_contain_text("162")
    visit("studies.html")
    visit("ideas/01.html")
    page.locator('a[href*="field.html?idea=01"]').first.click()
    expect(page.locator("#which")).to_have_value("01")
    assert not errors, errors
    page.close()

def run():
    with TemporaryDirectory() as tmp, sync_playwright() as playwright:
        copytree(ROOT / "docs", Path(tmp) / "sahara-lab")
        with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=tmp)) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                browser = playwright.chromium.launch()
                for width in (1280, 390):
                    check(browser, f"http://127.0.0.1:{server.server_port}/sahara-lab/", width)
                browser.close()
            finally:
                server.shutdown()
                thread.join()
    print("Browser checks passed on desktop and mobile under /sahara-lab/")

if __name__ == "__main__":
    run()
