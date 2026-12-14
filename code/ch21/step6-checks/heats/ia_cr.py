"""Metadata of the Comptes rendus volumes of 1840 and 1841 on archive.org (ids comptesrendusheb<N>acad) and a search by title.
usage: python -X utf8 -I ia_cr.py   (prints id, title, year, date, imagecount; last line PASS)"""
import json, re, urllib.request, urllib.parse
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
for n in range(8, 15):
    i = "comptesrendusheb%dacad" % n
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    try:
        m = json.loads(get("https://archive.org/metadata/" + i)).get("metadata", {})
        print("%-26s | %s | %s | %s | imgs %s" % (i, str(m.get("title"))[:60], m.get("year"), str(m.get("date"))[:10], m.get("imagecount")))
    except Exception as e:
        print("%-26s | error %s" % (i, e))
q = 'title:("comptes rendus hebdomadaires") AND date:[1839-06-01 TO 1842-01-01]'
for q2 in ('identifier:comptesrendus*heb*acad*', 'title:("séances de l\'Académie des sciences") AND (volume:10 OR date:[1840-01-01 TO 1840-06-30])'):
    try:
        for d in json.loads(get("https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q2) + "&fl[]=identifier&fl[]=volume&fl[]=date&rows=100&output=json"))["response"]["docs"]:
            if re.fullmatch(r"[A-Za-z0-9._-]+", d["identifier"]):
                print("  q2:", d["identifier"], "| vol", d.get("volume"), "|", str(d.get("date"))[:10])
    except Exception as e:
        print("q2 failed", e)
u = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&fl[]=title&fl[]=volume&fl[]=date&rows=40&output=json"
try:
    for d in json.loads(get(u))["response"]["docs"]:
        if re.fullmatch(r"[A-Za-z0-9._-]+", d["identifier"]):
            print("  search:", d["identifier"], "|", str(d.get("title"))[:70], "| vol", d.get("volume"), "|", str(d.get("date"))[:10])
except Exception as e:
    print("search failed", e)
print("PASS")
