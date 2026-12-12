"""S6b later, source 5: download the OCR of Thomson's System of Chemistry (4th ed. 1810, 5th ed. 1817)
and list the places that name Gay-Lussac's volumes, Avogadro, Ampere, or an equal-numbers rule.
Run: python -X utf8 -I thomson_scan.py OUTDIR
Writes OUTDIR/<id>.txt and OUTDIR/thomson_hits.txt. No other side effect."""
import os, re, sys, urllib.request

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
IDS = ["systemofchemistr0%dthomuoft" % i for i in range(1, 6)] + ["b29325717_000%d" % i for i in range(1, 5)]
PAT = re.compile(r"Avog|Amp[eè]re|Gay[ -]*Lussac|equal (?:number|numbers) of (?:atoms|particles|molecules)|"
                 r"equal volumes|volumes? of (?:oxygen|hydrogen|azote|nitrogen)", re.I)
res = []
for i in IDS:
    p = os.path.join(OUT, i + ".txt")
    if not os.path.exists(p):
        try:
            u = "https://archive.org/download/%s/%s_djvu.txt" % (i, i)
            d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=180).read()
            open(p, "wb").write(d)
        except Exception as e:
            res.append("%s FAIL %s" % (i, e))
            continue
    t = open(p, encoding="utf-8", errors="replace").read()
    t2 = re.sub(r"\s+", " ", t)
    head = t2[:400]
    n_av = len(re.findall(r"Avog", t2, re.I))
    n_am = len(re.findall(r"Amp[eè]re", t2, re.I))
    n_gl = len(re.findall(r"Gay[ -]*Lussac", t2, re.I))
    res.append("%s len=%d Avog=%d Ampere=%d GayLussac=%d | %s" % (i, len(t2), n_av, n_am, n_gl, head[:200]))
open(os.path.join(OUT, "thomson_hits.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(res))
print("\n".join(res))
