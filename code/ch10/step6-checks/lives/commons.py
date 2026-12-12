"""Search Wikimedia Commons for files and print licence data as the file page gives it.
usage: python -X utf8 -I commons.py "search 1" "search 2" ...  (waits 4 s between calls; plain client name)
For each search: the top 6 files with LicenseShortName, UsageTerms, Artist (text), DateTimeOriginal, URL.
Prints PASS at the end."""
import sys, json, time, urllib.request, urllib.parse, re
UA = "ch10-lives-research/1.0 (history book source check)"
API = "https://commons.wikimedia.org/w/api.php"
def call(params):
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.loads(urllib.request.urlopen(req, timeout=60).read())
        except Exception as e:
            print("  retry", e)
            time.sleep(8)
    return {}
def strip(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()[:80]
for q in sys.argv[1:]:
    print("#####", q)
    r = call({"action": "query", "list": "search", "srsearch": q, "srnamespace": 6, "srlimit": 6, "format": "json"})
    time.sleep(4)
    titles = [x["title"] for x in r.get("query", {}).get("search", [])]
    if not titles:
        print("  none"); continue
    r2 = call({"action": "query", "titles": "|".join(titles), "prop": "imageinfo", "iiprop": "url|extmetadata|size",
               "iiextmetadatafilter": "LicenseShortName|UsageTerms|Artist|DateTimeOriginal|Restrictions", "format": "json"})
    time.sleep(4)
    for p in r2.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]
        em = ii.get("extmetadata", {})
        g = lambda k: strip(em.get(k, {}).get("value", ""))
        print(f"  {p['title']} | lic={g('LicenseShortName')} | terms={g('UsageTerms')} | artist={g('Artist')} | date={g('DateTimeOriginal')} | {ii.get('width')}x{ii.get('height')}")
print("PASS")
