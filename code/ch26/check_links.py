"""Check Chapter 26 reading links, images, and optional source reachability."""

from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from time import sleep
from urllib.parse import quote, unquote, urldefrag, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
import re

from add_figures import CHAPTER, LINK, PLACEMENTS, manifest


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.href = []
        self.src = []
        self.figures = []
        self.image_src = []

    def handle_starttag(self, tag, attributes):
        data = dict(attributes)
        if identifier := data.get("id"):
            self.ids.append(identifier)
            if tag == "figure":
                self.figures.append(identifier)
        if link := data.get("href"):
            self.href.append(link)
        if source := data.get("src"):
            self.src.append(source)
            if tag == "img":
                assert data.get("alt"), source
                self.image_src.append(source)


def check_html(text, records):
    page = Page()
    page.feed(text)
    identifiers = set(page.ids)
    assert len(identifiers) == len(page.ids), "duplicate element ID"
    expected = [f"fig26-{index}" for index in range(1, len(PLACEMENTS) + 1)]
    assert page.figures == expected

    external = set()
    root = CHAPTER.parent.resolve()
    for target in (*page.href, *page.src):
        parsed = urlsplit(target)
        if parsed.scheme in ("http", "https"):
            assert parsed.netloc and not parsed.username, target
            external.add(target)
        elif not parsed.scheme and not parsed.netloc:
            if not parsed.path and parsed.fragment:
                assert unquote(parsed.fragment) in identifiers, target
            elif parsed.path:
                local = (CHAPTER / unquote(parsed.path)).resolve()
                assert local.is_relative_to(root) and local.is_file(), target
            else:
                raise ValueError(f"Empty local URL: {target!r}")
        else:
            raise ValueError(f"Unexpected link scheme: {target}")

    image_paths = Counter(f"{'img' if name in records else 'fig'}/{name}"
                          for _, _, names in PLACEMENTS for name in names)
    assert Counter(page.image_src) == image_paths, "image count or placement mismatch"
    assert Counter(link for link in page.href if link.startswith(("img/", "fig/"))) == image_paths
    for record in records.values():
        assert {link for _, link in record[1]} <= external, record
    print(f"{len(identifiers)} anchors, {len(page.href)} links, {len(image_paths)} images checked: PASS")
    return external


def manuscript_sources(path, records):
    text = path.read_text(encoding="utf-8")
    sources = {url for _, url in LINK.findall(text)}
    sources.update(link for _, links, _, _ in records.values() for _, link in links)
    assert len(sources) >= 40, "expected historical source links"
    for source in sources:
        parsed = urlsplit(source)
        assert parsed.scheme == "https" and parsed.netloc and not re.search(r"\s", source), source
        if match := re.fullmatch(r"page=(\d+)", parsed.fragment):
            assert int(match[1]) > 0, source
    print(f"{len(sources)} manuscript and figure source destinations parsed: PASS")
    return sources


def probe(url):
    parts = urlsplit(url)
    normalized = urlunsplit((parts.scheme, parts.netloc, quote(parts.path, safe="/%:@(),"),
                             quote(parts.query, safe="%&=+/:?"), ""))
    request = Request(normalized, headers={"User-Agent": "History Book link verification/1.0",
                                           "Range": "bytes=0-511"})
    for attempt in range(2):
        try:
            with urlopen(request, timeout=12) as response:
                if not response.read(16):
                    return url, "empty response"
                return url, None
        except HTTPError as error:
            if error.code in (404, 410, 451):
                return url, f"HTTP {error.code}"
            reason = f"HTTP {error.code}"
        except (URLError, UnicodeError, TimeoutError) as error:
            reason = str(error)
        if attempt == 0:
            sleep(1)
    return url, reason


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="check links in a separate Markdown assembly only")
    parser.add_argument("--online", action="store_true", help="probe source URLs without fetching entire files")
    args = parser.parse_args()
    records = manifest()
    if args.preview:
        sources = manuscript_sources(args.preview, records)
    else:
        sources = check_html((CHAPTER / "chapter26.html").read_text(encoding="utf-8"), records)

    if args.online:
        documents = sorted({urldefrag(url).url for url in sources})
        with ThreadPoolExecutor(max_workers=6) as pool:
            failures = [(url, issue) for url, issue in pool.map(probe, documents) if issue]
        for url, issue in failures:
            print(f"Source unavailable to the automated probe ({issue}): {url}")
        print(f"{len(documents) - len(failures)}/{len(documents)} remote source documents reachable")
        if failures:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
