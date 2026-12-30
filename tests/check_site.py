"""Check a Jekyll build at the domain root. Uses only the Python standard library."""

import argparse
import json
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
from xml.etree import ElementTree


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.path = path
        markup = path.read_text(encoding="utf-8")
        assert "&lt;img src=" not in markup, f"{path} escaped a local image"
        self.feed(markup)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            name = values["id"]
            assert name not in self.ids, f"{self.path} repeats #{name}"
            self.ids.add(name)
        for key in ("src", "href", "data-index"):
            if key in values:
                self.links.append(values[key])
        for candidate in values.get("srcset", "").split(","):
            if candidate.strip():
                self.links.append(candidate.split()[0])


def check(root, future):
    pages = {file: Page(file) for file in root.rglob("*.html")}
    versions = set()
    for source, page in pages.items():
        base = "/" + source.relative_to(root).as_posix()
        for link in page.links:
            url = urlsplit(urljoin(base, link))
            if url.netloc or url.scheme:
                continue
            if url.path.endswith((".css", ".js")) or url.path == "/search.json":
                version = parse_qs(url.query).get("v", [])
                assert len(version) == 1, f"{source} has an unversioned asset {link}"
                versions.add(version[0])
            target = root / unquote(url.path.lstrip("/"))
            if target.is_dir():
                target /= "index.html"
            assert target.is_file(), f"{source} links to missing {link}"
            if target in pages and url.fragment:
                assert unquote(url.fragment) in pages[target].ids, f"{source} links to missing {link}"

    assert len(versions) == 1, f"Expected one asset revision across all pages, got {versions}"
    home = pages[root / "index.html"]
    for section in ("essays", "books", "projects", "about", "playbook", "search"):
        assert f"/{section}/" in home.links, f"Missing navigation to {section}"

    feed = ElementTree.parse(root / "feed.xml")
    entries = feed.findall("{*}entry")
    latest = urlsplit(entries[0].find("{*}link").get("href")).path
    assert latest in home.links and latest in pages[root / "essays/index.html"].links
    if not future:
        built = datetime.fromisoformat(feed.findtext("{*}updated"))
        assert all(datetime.fromisoformat(p.findtext("{*}published")) <= built for p in entries)

    index = json.loads((root / "search.json").read_text(encoding="utf-8"))["docs"]
    indexed = [doc["url"] for doc in index if doc["kind"] == "Essay"]
    published = {"/" + f.parent.relative_to(root).as_posix() + "/"
                 for f in root.glob("essays/*/index.html")}
    assert sorted(published) == sorted(indexed)
    assert all(urlsplit(e.find("{*}link").get("href")).path in published for e in entries)
    assert not (root / "blog").exists()
    reader = pages[root / "books/42-degrees-at-dawn/read/index.html"]
    assert "what-should-an-ai-remember" in reader.ids
    assert sum(key.split("-")[0].isdigit() for key in reader.ids) >= 29

    archive = pages[root / "essays/index.html"]
    assert published == {link for link in archive.links if link in published}
    markup = archive.path.read_text()
    for doc in index:
        target = urlsplit(doc["url"])
        if target.fragment and not target.netloc:
            assert unquote(target.fragment) in pages[root / target.path.lstrip("/") / "index.html"].ids, doc
        if doc["kind"] != "Essay":
            continue
        for group, maximum in (("categories", 1), ("tags", 2)):
            keys = doc[group] or []
            assert 1 <= len(keys) <= maximum and len(set(keys)) == len(keys), (doc["url"], group)
            for key in keys:
                attr = "data-filter" if group == "categories" else "value"
                assert f'{attr}="{key}"' in markup, (doc["url"], key)

    shelf = pages[root / "books/index.html"]
    dawn = pages[root / "books/42-degrees-at-dawn/index.html"]
    assert "/books/42-degrees-at-dawn/" in shelf.links
    assert any(link.endswith("#preface") for link in dawn.links)
    for page, count in ((shelf, 4), (dawn, 2)):
        stores = {url for url in page.links if "blurb.com/hub/buy/" in url and "#" not in url}
        assert len(stores) == count
        assert all(url + "#book-preview" in page.links for url in stores)
    print(f"Checked {len(pages)} pages and {len(published)} essays in {root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("docs/_site"))
    parser.add_argument("--future", action="store_true", help="Allow scheduled entries in the feed")
    options = parser.parse_args()
    check(options.root, options.future)
