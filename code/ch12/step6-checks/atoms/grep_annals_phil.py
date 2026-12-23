# Source 5 search 2: Thomson's Annals of Philosophy, 1819-1820 (IA ids), OCR: every "Dulong"/"Petit" hit with context.
# usage: python -X utf8 -I grep_annals_phil.py
import os, re, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/atoms/")
IDS = ["annalsofphilosop13phil", "annalsofphilosop14phil", "annalsofphilosop15phil", "annalsofphilosop16phil"]
for ID in IDS:
    fn = S + ID + ".txt"
    try:
        if not os.path.exists(fn):
            r = urllib.request.Request(f"https://archive.org/download/{ID}/{ID}_djvu.txt", headers={"User-Agent": "Mozilla/5.0"})
            open(fn, "wb").write(urllib.request.urlopen(r, timeout=300).read())
    except Exception as e:
        print("===", ID, "FAILED", e); continue
    t = open(fn, encoding="utf8", errors="replace").read()
    m0 = re.search(r"VOL(?:UME)?\.?\s+([XVI]+)", t[:20000])
    print("===", ID, len(t), "chars; first VOL:", m0.group(0) if m0 else None)
    for m in re.finditer(r"Dulong|Petit\b", t):
        print("  @%d: %s" % (m.start(), " ".join(t[max(0, m.start() - 130):m.start() + 260].split())))
print("DONE")
