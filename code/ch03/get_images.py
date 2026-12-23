"""Download the public-domain images of ch03 (list 9 of ch03-lives.md).

Commons files: API lookup (licence, artist, page URL), then the 1600 px thumb.
archive.org leaves: archive.org metadata, then the page image at width 1000.
Every file is checked with PIL after saving; a file that fails is deleted.
Run: python -X utf8 code/ch03/get_images.py
"""
import io
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

ROOT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book")
OUT_DIR = os.path.join(ROOT, "ch03", "img")
RESULTS = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/992101074435/scratchpad/ch03-images-results.json")
UA = "book-research-bot/1.0"
API = "https://commons.wikimedia.org/w/api.php"
PD_MARKERS = ("public domain", "cc0", "pd-", "no restrictions", "public domain mark")

# (list no, local stem, Commons title or None, search key if title is None)
COMMONS = [
    (2, "black-engraving-heath-1800", "Black Joseph.jpg", None),
    (6, "black-rijksmuseum-portrait", "Portret van Joseph Black, RP-P-1910-1162.jpg", None),
    (8, "black-posselwhite-pa05525", "Black, PA05525.jpg", None),
    (10, "black-rogers-nlm-b02979", "Joseph Black b1728.jpg", None),
    (13, "black-figuier-calorique-scene", "T1- d083 - Joseph Black fait l'expérience du calorique latent.png", None),
    (17, "black-lectures-1807-elements", "Elements-1.jpg", None),
    (20, "cullen-cochran-pg1479", "William Cochran - William Cullen, 1710 - 1790. Chemist and physician - PG 1479 - National Galleries of Scotland.jpg", None),
    (21, "cullen-hunterian-style-of-cochran", None, "GLAHA-44194"),
    (22, "cullen-david-martin-1776", "WilliamCullenportrait.jpg", None),
    (26, "cullen-glasgow-university", "William Cullen.jpg", None),
    (27, "cullen-pettigrew-1834", "Cullen William.jpg", None),
    (28, "robison-raeburn-c1798", "John Robison.png", None),
    (37, "boerhaave-de-gelder-mauritshuis", "Arent de Gelder - Portrait of Herman Boerhaave (1688-1738) - 757 - Mauritshuis.jpg", None),
    (38, "boerhaave-troost-leuven", "H. Boerhaave, PA00471.jpg", None),
    (41, "richmann-death-scene-1863", "Mort du Richmann.png", None),
    (43, "bernoulli-huber-portrait", "Porträt des Daniel Bernoulli.jpg", None),
    (44, "bernoulli-grooth-1790", "Daniel Bernoulli by Grooth.jpg", None),
    (45, "bernoulli-rijksmuseum-1744", "Portret van Daniel Bernoulli, RP-P-1908-3249.jpg", None),
    (46, "bernoulli-haid-print", "Daniel Bernoulli 001.jpg", None),
    (47, "bernoulli-eth-portrait", "ETH-BIB-Bernoulli, Daniel (1700-1782)-Portrait-Portr 10971.jpg", None),
    (49, "taylor-goupy-npg-1720", "Taylor Brook Goupy NPG.jpg", None),
    (53, "wilcke-lithograph-1847", "Johan Carl Wilcke.jpg", None),
    (54, "hales-mcardell-1759", "Stephen Hales Mezzotint.jpg", None),
    (55, "krafft-majer-1746", "Georg Wolfgang Krafft (1701–1754).jpg", None),
    (56, "krafft-rijksmuseum-1747", "Portret van Georg Wolfgang Krafft, RP-P-1918-657.jpg", None),
    (57, "reaumur-bernigeroth", "Réaumur.jpg", None),
    (59, "celsius-arenius", "Anders Celsius.jpg", None),
    (60, "celsius-rijksmuseum-1794", "Portret van Anders Celsius, RP-P-1909-20.jpg", None),
    (61, "glasgow-prospect-slezer-type", "Glasgow - 'The Prospect of ye Town of Glasgow from ye South' (5372742532).jpg", None),
    (62, "bordeaux-sduk-map-1832", None, "1832 S.D.U.K. Map of Bordeaux"),
]

# (list no, local stem, archive.org item id, leaf number)
ARCHIVE = [
    (18, "black-lectures-1803-title-leaf", "b22014366_0003", 7),
    (19, "black-essays-1756-title-leaf", "essaysobservatio02roya", 5),
    (48, "bernoulli-hydrodynamica-1738-title-leaf", "bub_gb_VP5xrx373N4C", 3),
]


def http_get(url, params=None):
    """GET with User-Agent. On HTTP 429 wait 10-30 s and retry, at most 3 times."""
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 3:
                raise
            time.sleep(20)


def strip_html(text):
    return re.sub(r"<[^>]+>", "", text or "").strip()


def ext_of(url):
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
    return ext if ext in (".jpg", ".jpeg", ".png", ".gif", ".webp", ".tif", ".tiff") else ".jpg"


def commons_info(title):
    data = json.loads(http_get(API, dict(action="query", titles="File:" + title, prop="imageinfo",
                                         iiprop="url|extmetadata", iiurlwidth=1600, format="json")))
    page = next(iter(data["query"]["pages"].values()))
    if "missing" in page or "imageinfo" not in page:
        return None
    return page["imageinfo"][0]


def commons_search(key):
    data = json.loads(http_get(API, dict(action="query", list="search", srsearch=key,
                                         srnamespace=6, srlimit=20, format="json")))
    for hit in data["query"]["search"]:
        t = hit["title"].split(":", 1)[1]
        if key.lower() in t.lower():
            return t
    return None


def save_checked(name, data):
    """Save bytes, reopen with PIL, delete the file if it is not a valid image."""
    if data[:1] == b"<":
        return {"status": "invalid (HTML error page)"}
    path = os.path.join(OUT_DIR, name)
    with open(path, "wb") as f:
        f.write(data)
    try:
        Image.open(path).verify()
        w, h = Image.open(path).size
    except Exception as e:
        os.remove(path)
        return {"status": "invalid (%s), deleted" % type(e).__name__}
    return {"status": "downloaded", "file": name, "bytes": len(data), "px": "%d x %d" % (w, h)}


def do_commons(no, stem, title, search_key):
    rec = {"no": no, "kind": "commons"}
    try:
        if title is None:
            title = commons_search(search_key)
            if title is None:
                return dict(rec, status="not found (search: %s)" % search_key)
        rec["title"] = title
        info = commons_info(title)
        if info is None:
            return dict(rec, status="not found (title)")
        meta = info.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "")
        rec.update(licence=lic,
                   artist=strip_html(meta.get("Artist", {}).get("value")),
                   credit=strip_html(meta.get("Credit", {}).get("value")),
                   date=strip_html(meta.get("DateTimeOriginal", {}).get("value")),
                   source_page=info.get("descriptionurl"))
        if not any(m in lic.lower() for m in PD_MARKERS):
            return dict(rec, status="skipped: licence not public domain (%s)" % lic)
        url = info.get("thumburl") or info["url"]
        rec["image_url"] = url
        time.sleep(2)
        name = stem + ext_of(url)
        return dict(rec, **save_checked(name, http_get(url)))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return dict(rec, status="not downloaded (429)")
        return dict(rec, status="error HTTP %d" % e.code)


def do_archive(no, stem, ident, leaf):
    rec = {"no": no, "kind": "archive", "id": ident, "leaf": leaf}
    try:
        m = json.loads(http_get("https://archive.org/metadata/" + ident)).get("metadata", {})
        rec.update(title=m.get("title"), date=m.get("date"), rights=m.get("rights"),
                   licenseurl=m.get("licenseurl"))
        url = "https://archive.org/download/%s/page/leaf%d_w1000.jpg" % (ident, leaf)
        rec["image_url"] = url
        time.sleep(2)
        return dict(rec, **save_checked(stem + ".jpg", http_get(url)))
    except urllib.error.HTTPError as e:
        if e.code == 429:
            return dict(rec, status="not downloaded (429)")
        return dict(rec, status="error HTTP %d" % e.code)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(RESULTS), exist_ok=True)
    results = []
    for row in COMMONS:
        results.append(do_commons(*row))
        time.sleep(2)
    for row in ARCHIVE:
        results.append(do_archive(*row))
        time.sleep(2)
    results.sort(key=lambda r: r["no"])
    with open(RESULTS, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=1)
    ok = [r for r in results if r.get("status") == "downloaded"]
    for r in results:
        print(r["no"], "|", r["status"], "|", r.get("file", ""), "|", r.get("px", ""), "|", r.get("licence", ""))
    print("downloaded:", len(ok), "of", len(results), "| total bytes:", sum(r["bytes"] for r in ok))


if __name__ == "__main__":
    main()
