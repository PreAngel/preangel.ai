"""Check a root Jekyll build in Chromium, with all external requests blocked."""

import argparse
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


ADAM = "/essays/before-i-had-a-name/"
DAWN = "/books/42-degrees-at-dawn/read/"
COMPANY = "/essays/company-of-one-partnered-with-ai/"


def check_button_contrast(button):
    # WCAG relative luminance for the opaque sRGB colors of the book buttons.
    def luminance(rgb):
        channels = [float(n) / 255 for n in re.findall(r"\d+", rgb)]
        assert len(channels) == 3, rgb
        linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return sum(weight * c for weight, c in zip((0.2126, 0.7152, 0.0722), linear))

    colors = button.evaluate("""el => {
        const style = getComputedStyle(el)
        return [style.color, style.backgroundColor]
    }""")
    dark, light = sorted(map(luminance, colors))
    assert (light + 0.05) / (dark + 0.05) >= 4.5, (button.inner_text(), colors)


def check_mobile_start(browser, origin):
    # Compare the no-script starting layout with the interactive page.
    positions = []
    for enabled in (False, True):
        page = browser.new_page(java_script_enabled=enabled, device_scale_factor=2,
                                viewport={"width": 390, "height": 844})
        page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin + "/") else r.abort())
        page.goto(origin + "/")
        positions.append(page.locator("main").bounding_box()["y"])
        expect(page.locator("#navigation")).to_be_hidden()
        if enabled:
            expect(page.locator("#theme")).to_be_visible()
            covers = page.locator(".shelf img")
            covers.first.scroll_into_view_if_needed()
            for img in covers.all():
                img.evaluate("el => el.decode()")
                assert "/responsive/books/" in img.evaluate("el => el.currentSrc")
        page.locator("#menu").click()
        expect(page.locator("#navigation a").first).to_be_visible()
        page.close()
    assert positions[0] == positions[1], positions


def check_discussion_theme(page, local):
    # Use an HTTPS origin for the built site without publishing it. A real
    # cross-origin iframe cannot fetch styles from an HTTP loopback server.
    origin = "https://journal.test"

    def serve_journal(route):
        response = route.fetch(url=local + route.request.url.removeprefix(origin))
        route.fulfill(response=response, headers={**response.headers, "access-control-allow-origin": "*"})

    page.route(origin + "/**", serve_journal)
    page.goto(origin + "/about/#giscus_thread")
    client = page.locator('script[src="https://giscus.app/client.js"]')
    light = page.locator("#conversation").get_attribute("data-theme-light")
    expect(client).to_have_attribute("data-theme", origin + light)

    # Stand in for Giscus on its own origin. Load our real stylesheets, and
    # preserve an editor value across the initial load and both theme changes.
    page.route("https://giscus.app/fixture", lambda route: route.fulfill(
        content_type="text/html", body="""<!doctype html>
        <link rel="stylesheet">
        <main><div class="markdown">A reply</div><textarea></textarea></main>
        <script>
          window.onmessage = event => {
            if (event.origin !== 'https://journal.test') return
            document.querySelector('link').href = event.data.giscus.setConfig.theme
          }
        </script>"""))
    page.evaluate("""() => {
      const frame = document.createElement('iframe')
      frame.className = 'giscus-frame'
      frame.src = 'https://giscus.app/fixture'
      document.querySelector('.giscus').append(frame)
    }""")
    widget = page.frame_locator(".giscus-frame")
    draft = widget.locator("textarea")
    draft.fill("Still writing")
    for step, mode in enumerate(("light", "dark", "light")):
        if step:
            page.locator("#theme").click()
        expect(widget.locator("link")).to_have_attribute(
            "href", re.compile(re.escape(origin) + rf"/assets/css/giscus-{mode}\.css\?v=.+"))
        paper = page.locator("body").evaluate("el => getComputedStyle(el).backgroundColor")
        expect(widget.locator("html")).to_have_css("background-color", paper)
        expect(widget.locator(".markdown")).to_have_css("font-family", re.compile("Newsreader"))
        expect(draft).to_have_value("Still writing")


def exercise(page, origin, screenshots):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.route("**/*", lambda route: route.continue_() if
               route.request.url.startswith(origin + "/") else route.abort())

    def visit(path):
        response = page.goto(origin + path)
        assert response.ok, path
        page.evaluate("document.fonts.ready")

    routes = {
        "home": "/", "essay": ADAM, "contents": DAWN + "#table-of-contents",
        "contact": "/contact/", "archive": "/essays/", "books": "/books/",
        "profile": "/about/huan/", "playbook": "/playbook/#architecture", "letter": COMPANY,
    }
    for name, path in routes.items():
        visit(path)
        for width in (320, 390, 768, 1200, 1440):
            height = 844 if width < 768 else 1000
            page.set_viewport_size({"width": width, "height": height})
            page.evaluate("new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)))")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (name, width)
            if name == "essay":
                assert page.locator(".opening-quote").bounding_box()["y"] < height
                cover = page.locator("#meet-adam img")
                credits = page.locator("#meet-adam > div").bounding_box()
                assert cover.evaluate("img => img.offsetWidth") >= (140 if width < 768 else 200)
                box = cover.bounding_box()
                if width < 768:
                    assert box["y"] + box["height"] < credits["y"]
                else:
                    assert box["x"] + box["width"] < credits["x"]
                assert page.locator(".book-end .cta").count() == 1
                for link in page.locator(".book-end a").all():
                    assert link.bounding_box()["height"] >= 44, (link.inner_text(), width)
            if name == "contents":
                assert page.locator(".chapter-index").evaluate("el => el.scrollWidth <= el.clientWidth")
            if name == "letter":
                expect(page.locator(".article-head .lead-art")).to_have_count(0)
                expect(page.locator(".opening-quote")).to_be_in_viewport(ratio=1)
                expect(page.locator(".skill-tree ~ h3")).to_have_count(11)
                expect(page.locator('meta[property="og:image"]')).to_have_attribute(
                    "content", re.compile(r"/ai-native-incubator\.webp$"))
            if screenshots and width in (390, 1440):
                if "#" in path:
                    page.locator("#" + path.split("#")[1]).evaluate("el => el.scrollIntoView()")
                page.screenshot(path=screenshots / f"{name}-{width}.png")

    visit("/")
    page.keyboard.press("Tab")
    expect(page.locator(".skip")).to_be_focused()
    page.keyboard.press("Enter")
    page.keyboard.press("Tab")
    expect(page.locator(".journal-intro .cta")).to_be_focused()
    page.set_viewport_size({"width": 390, "height": 844})
    page.locator("#menu").click()
    expect(page.locator("#navigation a").first).to_be_focused()
    page.keyboard.press("Escape")
    expect(page.locator("#menu")).to_be_focused()
    visit("/about/huan/")
    profile = page.get_by_role("link", name="X", exact=True)
    destination = profile.get_attribute("href")
    assert re.fullmatch(r"https://x\.com/[A-Za-z0-9_]+", destination)
    handle = "@" + destination.rsplit("/", 1)[1]
    expect(page.get_by_role("link", name=handle, exact=True)).to_have_attribute("href", destination)

    visit("/contact/")
    expect(page.locator("iframe")).to_have_count(0)
    for label in ("Your name", "Email address", "Message"):
        expect(page.get_by_label(label, exact=True)).to_be_visible()

    visit(DAWN)
    expect(page.locator("main h1")).to_have_count(1)
    expect(page.locator(".giscus")).to_have_attribute("data-term", "5")
    read = page.locator(".book-intro .cta")
    for scheme in ("dark", "light"):
        page.emulate_media(color_scheme=scheme)
        page.mouse.move(0, 0)
        page.locator(".book-intro .book-label").press("Tab")
        expect(read).to_be_focused()
        expect(read).to_have_css("outline-style", "solid")
        check_button_contrast(read)
        for button in (read, page.locator(".book-intro .outline")):
            button.hover()
            check_button_contrast(button)
    # Reserve the space above deep links even when the artwork is still downloading.
    artwork = page.locator(".lead-art, .article-post img")
    assert artwork.count() > 29
    assert artwork.evaluate_all("""images => images.every(img =>
        img.hasAttribute('width') && img.hasAttribute('height') && img.offsetHeight > 0 &&
        (img.matches('.lead-art') || img.loading === 'lazy'))""")
    appendix = page.locator('h2[id^="appendix-"]')
    assert appendix.evaluate("e => parseFloat(getComputedStyle(e).fontSize)") > 24
    chapters = page.locator(".chapter-index a").evaluate_all("items => items.map(a => a.hash)")
    assert len(set(chapters)) == len(chapters) == 29
    nav = page.locator(".chapter-nav")
    expect(nav).to_have_count(len(chapters))
    for i, anchor in enumerate(chapters):
        title = page.locator(f'h3[id="{anchor[1:]}"]').inner_text()
        assert title.startswith(f"{i + 1}. "), title
        links = nav.nth(i).locator("a").evaluate_all("items => items.map(a => a.hash)")
        assert links == chapters[max(0, i-1):i] + ["#table-of-contents"] + chapters[i+1:i+2]
    page.locator(".chapter-index a").nth(16).click()
    assert page.url.endswith(chapters[16])
    expect(page.locator("h3:target")).to_be_in_viewport()
    nav.nth(16).get_by_text("Contents").click()
    assert page.url.endswith("#table-of-contents")

    visit("/search/")
    for title, target in (("Before I Had a Name", "https://wechaty.js.org/books/before-i-had-a-name/"),
                          ("42 Degrees at Dawn", "/books/42-degrees-at-dawn/")):
        page.get_by_role("searchbox").fill(title)
        expect(page.locator(".result").first).to_have_attribute("href", target)
    for query, href in (("What Should an AI Remember?", DAWN + "#what-should-an-ai-remember"),
                        ("The Night Plateau", DAWN + "#1-the-night-plateau"),
                        ("Pandora", "/about/pandora/"), ("Wechaty", "https://wechaty.js.org/")):
        page.get_by_role("searchbox").fill(query)
        expect(page.locator(".result").first).to_have_attribute("href", href)
    page.get_by_role("searchbox").fill("spec review scrubbing")
    expect(page.locator(".result").first).to_contain_text("Spec review & scrubbing")
    visit("/essays/?topic=ai-agents")
    expect(page.locator(".filters select")).to_have_value("ai-agents")
    assert page.locator("[data-topics]:visible").count() > 0
    expect(page.locator('[data-topics]:not([data-topics~="ai-agents"]):visible')).to_have_count(0)
    page.locator('[data-filter="engineering"]').click()
    assert page.url.endswith("?topic=engineering")
    expect(page.locator('[data-topics]:not([data-topics~="engineering"]):visible')).to_have_count(0)
    expect(page.locator(".filters select")).to_have_value("engineering")
    page.locator(".filters select").select_option("")
    expect(page.locator("[data-topics][hidden]")).to_have_count(0)
    page.go_back()
    page.go_back()
    expect(page.locator(".filters select")).to_have_value("ai-agents")
    page.locator('[data-filter=""]').click()
    expect(page.locator("[data-topics][hidden]")).to_have_count(0)

    visit(ADAM)
    summary = page.locator("#conversation summary")
    client = page.locator('script[src="https://giscus.app/client.js"]')
    expect(client).to_have_count(0)
    page.locator("#theme").click()
    expect(page.locator("#theme")).to_have_attribute("aria-pressed", "true")
    summary.press("Enter")
    expect(page.locator("#conversation [role=status]")).to_contain_text("could not load")
    summary.click()
    summary.click()
    expect(client).to_have_count(1)
    expect(client).to_have_attribute("data-mapping", "pathname")
    expect(client).to_have_attribute("data-theme", "noborder_dark")
    page.locator("#theme").click()
    visit("/about/#giscus_thread")
    expect(client).to_have_attribute("data-term", "3")
    expect(client).to_have_attribute("data-mapping", "number")
    expect(client).to_have_attribute("data-theme", "noborder_light")
    check_discussion_theme(page, origin)
    assert not errors, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("docs/_site"))
    parser.add_argument("--screenshots", type=Path)
    parser.add_argument("--chromium", help="Use a system Chromium executable")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    handler = partial(QuietHandler, directory=str(args.root.resolve()))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=args.chromium)
        try:
            origin = f"http://127.0.0.1:{server.server_port}"
            check_mobile_start(browser, origin)
            exercise(browser.new_page(), origin, args.screenshots)
            print("Reading, navigation, responsive layout and comment fallback checks passed.")
        finally:
            browser.close()
            server.shutdown()
