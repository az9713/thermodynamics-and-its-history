"""Check Chapter 28 anchors, links and images; with --online also probe the sources."""

from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import runpy
from time import sleep
from urllib.parse import unquote, urldefrag, urlsplit

from add_figures import CHAPTER, DRAWN, NUMBER, manifest

SHARED = runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch27" / "check_links.py"))


def check_html(path):
    folder = path.resolve().parent
    records = manifest(folder)
    page = SHARED["Page"]()
    page.feed(path.read_text(encoding="utf-8"))
    identifiers = set(page.ids)
    assert len(identifiers) == len(page.ids), "duplicate element ID"
    expected = [f"fig{NUMBER}-{i}" for i in range(1, len(records) + len(DRAWN) + 1)]
    assert page.figures == expected, f"figures found: {page.figures}"
    external, problems = set(), []
    for target in (*page.href, *page.src):
        parsed = urlsplit(target)
        if parsed.scheme in ("http", "https"):
            external.add(target)
        elif parsed.scheme or parsed.netloc:
            problems.append(f"unexpected scheme {target}")
        elif not parsed.path:
            if unquote(parsed.fragment) not in identifiers:
                problems.append(f"missing anchor {target}")
        elif target != "../vendor/mathjax-3.2.2-tex-mml-svg.js" and not (folder / unquote(parsed.path)).is_file():
            problems.append(f"missing file {target}")
    assert not problems, problems
    images = Counter([f"img/{n}" for n in records] + [f"fig/{n}" for n in DRAWN])
    assert Counter(page.image_src) == images, "image count or placement mismatch"
    for record in records.values():
        assert {url for _, url in record[1]} <= external, record
    insecure = [u for u in external if not u.startswith("https://")]
    assert not insecure, insecure
    print(f"{len(identifiers)} anchors, {len(page.href)} links, {sum(images.values())} images, "
          f"{len(external)} source URLs checked: PASS")
    return external


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="?", type=Path, default=CHAPTER / f"chapter{NUMBER}.html")
    parser.add_argument("--online", action="store_true", help="probe source URLs")
    args = parser.parse_args()
    sources = check_html(args.html)
    if args.online:
        documents = sorted({urldefrag(url).url for url in sources})
        hosts = {}
        for url in documents:
            hosts.setdefault(urlsplit(url).netloc, []).append(url)

        def probe_host(urls):  # one request at a time per host, 1 s apart
            results = []
            for url in urls:
                results.append(SHARED["probe"](url))
                sleep(1)
            return results

        with ThreadPoolExecutor(max_workers=8) as pool:
            results = [item for group in pool.map(probe_host, hosts.values()) for item in group]
        refused = [(u, why) for u, why in results if why in ("HTTP 401", "HTTP 403", "HTTP 429")]
        failed = [(u, why) for u, why in results if why and (u, why) not in refused]
        for url, why in failed:
            print(f"FAILURE ({why}): {url}")
        for url, why in refused:
            print(f"Refuses automated requests ({why}): {url}")
        print(f"{len(documents) - len(failed) - len(refused)}/{len(documents)} reachable on {len(hosts)} hosts; "
              f"{len(refused)} refused; {len(failed)} failed")
        if failed:
            raise SystemExit(1)

if __name__ == "__main__":
    main()
