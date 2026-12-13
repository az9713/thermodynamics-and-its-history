"""List files of some Wikimedia Commons categories with licence fields (ch15 lives, images).
Plain client name; 4 s wait between calls. Output: JSON file given as argv[1]. Prints PASS at the end.
Usage: python -X utf8 -I commons_list.py OUT.json
"""
import json, sys, time, urllib.parse, urllib.request

UA = "history-book-image-check/1.0"
API = "https://commons.wikimedia.org/w/api.php"
CATS = [
    "Julius Robert von Mayer", "Robert Mayer", "James Prescott Joule", "Hermann von Helmholtz",
    "Justus von Liebig", "Marc Seguin", "Ludvig A. Colding", "Johann Christian Poggendorff",
    "John Tyndall", "Heilbronn in the 19th century", "Mayer-Denkmal (Heilbronn)",
]


def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:  # 429 etc.
            print("retry", e)
            time.sleep(10)
    return {}


out = {}
for c in CATS:
    d = get({"action": "query", "format": "json", "generator": "categorymembers",
             "gcmtitle": "Category:" + c, "gcmtype": "file", "gcmlimit": "60",
             "prop": "imageinfo", "iiprop": "extmetadata|url|size",
             "iiextmetadatafilter": "LicenseShortName|Artist|DateTimeOriginal|ObjectName|Credit|Restrictions|UsageTerms"})
    pages = d.get("query", {}).get("pages", {})
    rows = []
    for p in pages.values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {})
        g = lambda k: (em.get(k) or {}).get("value", "")
        rows.append({"title": p["title"], "lic": g("LicenseShortName"), "date": g("DateTimeOriginal")[:60],
                     "artist": g("Artist")[:100], "credit": g("Credit")[:100], "size": [ii.get("width"), ii.get("height")]})
    out[c] = rows
    print(c, len(rows))
    time.sleep(4)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("PASS")
