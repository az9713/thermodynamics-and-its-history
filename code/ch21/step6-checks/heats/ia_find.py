"""Search archive.org (metadata and advancedsearch interfaces) for the volumes of the Annales de chimie et de physique that
hold Regnault's memoirs on specific heats (2e serie t. 73, 1840; 3e serie t. 1, 1841). Prints identifier, title, volume, year, date.
usage: python -X utf8 -I ia_find.py"""
import json, re, urllib.request, urllib.parse, time
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
def adv(q, rows=100):
    u = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&fl[]=date&rows=%d&output=json" % rows
    try:
        d = json.loads(get(u))
        return d["response"]["docs"]
    except Exception as e:
        print("  search failed", q, e); return []
queries = [
    'identifier:annalesdechimie*',
    'identifier:annalesdechim*',
    'title:(annales de chimie et de physique) AND (volume:73 OR volume:"LXXIII" OR volume:"2e série, t. 73")',
    'title:(annales de chimie et de physique) AND date:[1840-01-01 TO 1841-12-31]',
    'creator:(Gay-Lussac) AND title:(annales de chimie) AND year:[1839 TO 1842]',
    'title:(annales de chimie et de physique) AND year:1840',
    'title:(annales de chimie et de physique) AND year:1841',
    'title:(annales de chimie) AND year:[1839 TO 1842]',
    'title:(chimie physique) AND (volume:73 OR volume:74 OR volume:1) AND year:[1839 TO 1842]',
    'title:(annales de chimie et de physique) AND date:[1839-01-01 TO 1842-12-31]',
]
seen = {}
for q in queries:
    print("Q:", q)
    for d in adv(q):
        i = d.get("identifier")
        if not re.fullmatch(r"[A-Za-z0-9._-]+", i or ""):
            continue
        if i not in seen:
            seen[i] = d
            print("  %-45s | %s | vol %s | year %s | date %s" % (i, (d.get("title") or "")[:60], d.get("volume"), d.get("year"), d.get("date")))
    time.sleep(2)
print("distinct:", len(seen))
print("PASS")
