"""For named Wikimedia Commons files: print the licence templates on the file page, the credit and the source line.
usage: python -X utf8 -I cfile.py "File:A.jpg" "File:B.jpg" ...   (waits 5 s between calls; plain client name)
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
            print("  retry", e); time.sleep(10)
    return {}
def strip(s): return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()[:160]
for t in sys.argv[1:]:
    r = call({"action": "query", "titles": t, "prop": "templates|imageinfo", "tllimit": 60, "iiprop": "url|size|extmetadata",
              "iiextmetadatafilter": "LicenseShortName|Credit|Artist|DateTimeOriginal|ImageDescription|Restrictions|Copyrighted", "format": "json"})
    time.sleep(5)
    for p in r.get("query", {}).get("pages", {}).values():
        tpl = [x["title"].replace("Template:", "") for x in p.get("templates", [])]
        tpl = [x for x in tpl if re.search(r"PD|CC|Cc|licen|Licen|Public|Copyright|Free|Attribution|Restrict|Information|Artwork|Book", x)]
        ii = (p.get("imageinfo") or [{}])[0]; em = ii.get("extmetadata", {})
        g = lambda k: strip(em.get(k, {}).get("value", ""))
        print("##", p.get("title"))
        print("   templates:", "; ".join(tpl))
        print("   lic:", g("LicenseShortName"), "| copyrighted:", g("Copyrighted"), "| restrictions:", g("Restrictions"))
        print("   artist:", g("Artist"), "| date:", g("DateTimeOriginal"))
        print("   credit:", g("Credit"))
        print("   descr:", g("ImageDescription"))
        print("   url:", ii.get("url"), ii.get("width"), "x", ii.get("height"))
print("PASS")
