"""Helper (prints no PASS): list Commons file candidates and their licence fields; no download of any image.
Usage: python -X utf8 -I img_probe.py 'QUERY' [N]. Waits 4 s between calls (rule: 3 to 8 s)."""
import sys, json, time, urllib.request, urllib.parse
UA = "research-client/1.0"
API = "https://commons.wikimedia.org/w/api.php?"
def get(params):
    time.sleep(4)
    req = urllib.request.Request(API + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    return json.load(urllib.request.urlopen(req, timeout=60))
q = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
s = get({"action": "query", "list": "search", "srsearch": q, "srnamespace": 6, "srlimit": n, "format": "json"})
titles = [x["title"] for x in s["query"]["search"]]
if titles:
    r = get({"action": "query", "titles": "|".join(titles), "prop": "imageinfo", "iiprop": "extmetadata|url|size",
             "iiextmetadatafilter": "LicenseShortName|Artist|DateTimeOriginal|Credit|Restrictions|UsageTerms", "format": "json"})
    for p in r["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]
        m = ii.get("extmetadata", {})
        g = lambda k: (m.get(k, {}).get("value", "") or "")[:110].replace("\n", " ")
        print(p["title"], "|", g("LicenseShortName"), "|", g("DateTimeOriginal"), "|", g("Artist"), "|", g("Credit"), "|", ii.get("width"), "x", ii.get("height"))
print("queried", q, "hits", len(titles))
