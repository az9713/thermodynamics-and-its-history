"""Download the OCR text (<id>_djvu.txt) of archive.org items to the scratch folder and print the size.
usage: python -X utf8 -I ia_txt.py ID [ID ...]   (ids validated with re.fullmatch; last line PASS)"""
import re, sys, os, urllib.request
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
os.makedirs(OUT, exist_ok=True)
for i in sys.argv[1:]:
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i), i
    p = os.path.join(OUT, i + ".txt")
    if not os.path.exists(p):
        b = urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/%s_djvu.txt" % (i, i), headers=UA), timeout=300).read()
        open(p, "wb").write(b)
    print(i, os.path.getsize(p), "bytes")
print("PASS")
