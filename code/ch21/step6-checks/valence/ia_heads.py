"""Read the first bytes of the OCR text of archive.org items to identify the volume of the Annalen der Chemie und Pharmacie by its title page.
usage: python -X utf8 -I ia_heads.py ID [ID ...]   -> for each id prints the first lines of the text (HTTP Range 0-5000) that contain Band / Bd / Jahr / year numbers
Ids validated. Last line PASS."""
import re, sys, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
for i in sys.argv[1:]:
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i), i
    u = "https://archive.org/download/%s/%s_djvu.txt" % (i, i)
    try:
        req = urllib.request.Request(u, headers=dict(UA, Range="bytes=0-6000"))
        b = urllib.request.urlopen(req, timeout=60).read()
    except Exception as e:
        print(i, "ERR", e); continue
    t = b.decode("utf-8", "replace")
    t = re.sub(r"\s+", " ", t)
    m = re.search(r"(Band|Bd\.|BAND|Neue Reihe|Supplement|Jahrgang|1[78]\d\d)[^|]{0,120}", t)
    print(i, "|", t[:260].replace("\n", " "), "||", m.group(0)[:100] if m else "")
print("PASS")
