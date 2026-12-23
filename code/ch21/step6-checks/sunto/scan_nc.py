"""Download the djvu text of candidate Nuovo Cimento Google scans and look for the Sunto (volume 7, 1858)."""
import re, sys, os, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/nc/")
os.makedirs(SCR, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ids = sys.argv[1:]
for i in ids:
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    dest = SCR + i + ".txt"
    if not os.path.exists(dest):
        try:
            data = urllib.request.urlopen(urllib.request.Request(f"https://archive.org/download/{i}/{i}_djvu.txt", headers=UA), timeout=180).read()
            open(dest, "wb").write(data)
        except Exception as e:
            print(i, "FAIL", e); continue
    t = open(dest, encoding="utf-8", errors="replace").read()
    n1 = len(re.findall(r"filosofia\s+chimica", t, re.I))
    n2 = len(re.findall(r"Cannizzaro", t, re.I))
    m = re.search(r"TOMO\s+([IVX]+)", t[:20000])
    yrs = re.findall(r"18[56]\d", t[:20000])
    print(i, len(t), "filosofia chimica:", n1, "Cannizzaro:", n2, "tomo:", m.group(0) if m else None, yrs[:6])
