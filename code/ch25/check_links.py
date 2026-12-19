"""Check rendered figure links and first-print page targets for Chapter 25."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
from urllib.request import Request, urlopen
import argparse
import re
from time import sleep
from urllib.error import URLError

from add_figures import CHAPTER, manifest
from add_links import PAGE_LINKS, repair


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if id_ := values.get("id"):
            self.ids.append(id_)
        for key in ("href", "src"):
            if url := values.get(key):
                self.links.append(url)
                if key == "href":
                    self.hrefs.append(url)


def download(item, page, width):
    url = f"https://archive.org/download/{item}/page/{page}_w{width}.jpg"
    request = Request(url, headers={"User-Agent": "book-page-verification"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=15) as response:
                assert response.headers.get_content_type().startswith("image/"), url
                return response.read()
        except (TimeoutError, URLError):
            if attempt == 2:
                raise
            sleep(attempt + 1)


def verify_page(target):
    item, leaf, viewer = target
    for width in (200, 1000, 400):
        by_leaf = sha256(download(item, f"leaf{leaf}", width)).digest()
        by_viewer = sha256(download(item, f"n{viewer}", width)).digest()
        if by_leaf == by_viewer:
            return target
    raise AssertionError(target)


def main():
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--online", action="store_true", help="compare viewer and leaf images over the network")
    args = options.parse_args()

    text = (CHAPTER / "chapter25.md").read_text(encoding="utf-8")
    assert repair(text)[1] == 0, "run add_links.py before checking links"
    links = Links()
    links.feed((CHAPTER / "chapter25.html").read_text(encoding="utf-8"))
    ids = set(links.ids)
    assert len(ids) == len(links.ids), "duplicate HTML anchor"
    for target in links.links:
        if target.startswith("#"):
            assert target[1:] in ids, f"missing anchor {target}"
        elif not target.startswith(("https://", "http://")):
            assert (CHAPTER / target).is_file(), f"missing local file {target}"

    records = manifest()
    checked = set()
    for filename, (_, label, url, *_) in records.items():
        assert links.hrefs.count(f"img/{filename}") == 1, filename
        assert url in links.links, filename
        if match := re.fullmatch(r"leaf (\d+), n(\d+)", label):
            item = re.search(r"archive\.org/details/([^/]+)/page/n(\d+)/", url)
            assert item and item[2] == match[2], (label, url)
            checked.add((item[1], int(match[1]), int(match[2])))

    if args.online:
        checked.update(target for group in PAGE_LINKS.values() for target in group.values())
        checked.update({
            ("comptes-rendus-hebdomadaires-academie-des-sciences_1862-04-21_54_15", 36, 35),
            ("comptes-rendus-hebdomadaires-academie-des-sciences_1862-05-05_54_17", 27, 26),
        })
        with ThreadPoolExecutor(max_workers=6) as pool:
            verified = list(pool.map(verify_page, sorted(checked)))
        assert len(verified) == len(checked)
        direct = "https://archive.org/download/chemicalnewsand48unkngoog/page/leaf141_w1000.jpg"
        assert direct in links.links
        with urlopen(direct, timeout=20) as response:
            assert response.headers.get_content_type().startswith("image/")
        print(f"{len(verified)} viewer-to-leaf matches and one direct page image verified")

    print(f"{len(ids)} HTML anchors and {len(records)} figure sources checked: PASS")


if __name__ == "__main__":
    main()
