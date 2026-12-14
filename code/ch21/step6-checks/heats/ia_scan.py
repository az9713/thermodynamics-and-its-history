"""Scan archive.org metadata for id patterns of the Google scans of the Annales de chimie et de physique and report the year and
volume fields. usage: python -X utf8 -I ia_scan.py"""
import json, re, urllib.request, time
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
def meta(i):
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    try:
        d = json.loads(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/" + i, headers=UA), timeout=40).read())
    except Exception as e:
        return None
    return d
ids = []
for n in range(0, 46):
    for suf in ("willgoog", "unkngoog", "nuclgoog", "gengoog", "bubgoog"):
        ids.append("annalesdechimie%02d%s" % (n, suf))
for n in range(0, 12):
    ids.append("annalesdechimiee%02dunkngoog" % n)
found = 0
for i in ids:
    d = meta(i)
    if not d or "metadata" not in d:
        continue
    m = d["metadata"]
    found += 1
    print("%-34s | %-48s | vol %s | year %s | date %s | imgs %s | lic %s" % (
        i, str(m.get("title"))[:48], m.get("volume"), m.get("year"), str(m.get("date"))[:10], m.get("imagecount"), m.get("licenseurl")))
    time.sleep(0.3)
print("found", found, "of", len(ids))
print("PASS")
