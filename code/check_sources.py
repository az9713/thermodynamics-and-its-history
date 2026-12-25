"""Validate chapter footnotes and build the Pages source finder using the standard library."""
import csv
import json
import re
from collections import Counter, defaultdict
from html import unescape
from pathlib import Path


def records(name):
    with open(name, encoding="utf8", newline="") as stream:
        yield from csv.DictReader(stream)


def collect():
    notes = {}
    counts = Counter()
    for n in range(1, 40):
        ch = f"ch{n:02}"
        path = Path(ch, f"chapter{n:02}.html")
        html = path.read_text()
        md = path.with_suffix(".md").read_text()
        definitions = re.findall(r"^\[\^([^\]]+)\]:(.*)", md, re.M)
        rendered = re.findall(r'<li id="fn:([^"]+)">(.*?)</li>', html, re.S)
        keys = [k for k, _ in definitions]
        if not keys or len(keys) != len(set(keys)) or Counter(keys) != Counter(k for k, _ in rendered):
            raise ValueError(f"{ch} has inconsistent note IDs")
        ids = Counter(re.findall(r'\bid="([^"]+)"', html))
        links = set(re.findall(r'href="#([^"]+)"', html))
        if any(ids[target] != 1 for target in links):
            raise ValueError(f"{ch} has missing or ambiguous internal links")
        source = dict(definitions)
        for key, body in rendered:
            if "fn:" + key not in links:
                raise ValueError(f"Unreferenced note {ch} {key}")
            counts["notes"] += 1
            counts["notes with external links"] += bool(re.search('href="https?://', body))
            counts["notes with Archive page links"] += bool(re.search(
                r'href="https?://archive.org/details/[^/"]+/page/', body))
            plain = unescape(re.sub(r"<[^>]+>", " ", body)).replace("↩", "")
            notes[ch, key] = (source[key], body, " ".join(plain.split()))

    for row in records("archive-pages.csv"):
        key = row["chapter"], row["note"]
        md, html, _ = notes[key]
        url = f'https://archive.org/details/{row["item"]}/page/{row["page"]}'
        if f"]({url})" not in md or f'href="{url}"' not in html:
            raise ValueError(f"Page link changed for {key}")
        counts["page mappings"] += 1

    scans = defaultdict(list)
    for row in records("scan-matches.csv"):
        key = row["chapter"], row["note"]
        scan = Path(key[0], "img", row["scan"])
        if row["phrase"] not in notes[key][0] or not scan.is_file():
            raise ValueError(f"Missing phrase or image for {key}")
        scans[key].append([str(scan), row["phrase"]])
        counts["OCR matches"] += 1
    counts["notes with OCR matches"] = len(scans)
    print(dict(counts))
    return [[int(ch[2:]), k, t, scans.get((ch, k), [])] for (ch, k), (_, _, t) in notes.items()]


def build(site):
    data = collect()
    for _, _, _, matches in data:
        for image, _ in matches:
            if not (site / image).is_file():
                raise ValueError(f"Missing published scan {image}")
    (site / "notes.json").write_text(json.dumps(data, ensure_ascii=False))


if __name__ == "__main__":
    collect()
