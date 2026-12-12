"""Search Wikimedia Commons for images of ch06 people and objects. Prints title, license, date, size. Waits 5 s between queries (429)."""
import json, sys, time, urllib.parse, urllib.request
QUERIES = sys.argv[1:]
API = "https://commons.wikimedia.org/w/api.php"
def get(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for _ in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "history-book-research/1.0"})
            return json.load(urllib.request.urlopen(req, timeout=30))
        except Exception as e:
            time.sleep(8)
    return {}
for q in QUERIES:
    d = get({"action": "query", "generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 8,
             "prop": "imageinfo", "iiprop": "extmetadata|size", "format": "json"})
    print("##", q)
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {})
        print(" ", p["title"], "|", em.get("LicenseShortName", {}).get("value"), "|", em.get("DateTimeOriginal", {}).get("value", "")[:40], "|", ii.get("width"), "x", ii.get("height"))
    time.sleep(5)
