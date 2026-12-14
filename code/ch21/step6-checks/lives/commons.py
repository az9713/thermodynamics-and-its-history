"""Wikimedia Commons lookup (read-only metadata) for image candidates of chapter 20.
Usage: python -X utf8 -I commons.py search "query"  |  info "File:Name.jpg"
Plain client name, 4-second wait between calls (the API answers 429 to a browser User-Agent)."""
import sys, time, json, re, urllib.request, urllib.parse
UA = {"User-Agent": "history-book-research-client/1.0"}
API = "https://commons.wikimedia.org/w/api.php"
def call(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json"})
    for attempt in range(4):
        try:
            time.sleep(4)
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except Exception as e:
            print("retry", attempt, e); time.sleep(10)
    raise SystemExit("failed")
def search(q):
    d = call({"action": "query", "list": "search", "srsearch": q, "srnamespace": "6", "srlimit": "12"})
    if "query" not in d: print("   API:", str(d)[:140]); return
    for h in d["query"]["search"]:
        print(h["title"])
def cat(name):
    d = call({"action": "query", "list": "categorymembers", "cmtitle": name, "cmtype": "file", "cmlimit": "40"})
    if "query" not in d: print("   API:", str(d)[:140]); return
    for h in d["query"]["categorymembers"]: print(h["title"])
def info(title):
    d = call({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "size|url|extmetadata", "iiextmetadatafilter":
              "LicenseShortName|License|UsageTerms|Artist|DateTimeOriginal|Credit|Restrictions|Categories|ImageDescription|Copyrighted"})
    for p in d["query"]["pages"].values():
        ii = p.get("imageinfo", [{}])[0]
        em = ii.get("extmetadata", {})
        g = lambda k: re.sub(r"<[^>]+>", "", str(em.get(k, {}).get("value", "")))[:160]
        print(title, "|", ii.get("width"), "x", ii.get("height"), "|", g("LicenseShortName"), "|", g("License"), "| copyrighted:", g("Copyrighted"),
              "| date:", g("DateTimeOriginal"), "| artist:", g("Artist"), "| restr:", g("Restrictions"))
        print("   url:", ii.get("descriptionurl"))
if __name__ == "__main__":
    if sys.argv[1] == "search":
        for q in sys.argv[2:]: print("##", q); search(q)
    elif sys.argv[1] == "cat":
        for t in sys.argv[2:]: print("##", t); cat(t)
    else:
        for t in sys.argv[2:]: info(t)
    print("PASS")

