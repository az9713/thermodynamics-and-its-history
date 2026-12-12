"""IA search for Annales de chimie volumes of 1812-1813 and Journal de physique 1813. Prints identifier, title, year."""
import json, sys, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
queries = [
    'title:(annales de chimie) AND year:[1811 TO 1814]',
    'title:(annales de chimie) AND date:[1811-01-01 TO 1814-12-31]',
    'identifier:(annalesdechimie*)',
    'title:(journal de physique) AND year:[1812 TO 1814]',
]
for q in queries:
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        [("q", q), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "year"), ("fl[]", "volume"), ("rows", "100"), ("output", "json")])
    try:
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60))
        print("Q:", q, d["response"]["numFound"])
        for r in d["response"]["docs"]:
            print("  ", r.get("identifier"), "|", r.get("title"), "|", r.get("year"), "|", r.get("volume"))
    except Exception as e:
        print("ERR", q, e)
    time.sleep(2)
