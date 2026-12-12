"""Download the OCR text of IA items of the Annals of Philosophy and report the volume and the Berzelius essay hits.
Usage: python -X utf8 -I an_scan.py outdir ID [ID ...]"""
import sys, os, re, urllib.request, time
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-client"}
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for ident in sys.argv[2:]:
    fn = os.path.join(out, ident + ".txt")
    if not (os.path.exists(fn) and os.path.getsize(fn) > 10000):
        url = "https://archive.org/download/%s/%s_djvu.txt" % (ident, ident)
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()
            open(fn, "wb").write(data)
        except Exception as e:
            print(ident, "FAIL", str(e)[:80])
            continue
        time.sleep(0.5)
    t = open(fn, encoding="utf-8", errors="replace").read()
    vol = re.findall(r"VOL(?:UME)?\.?\s+([IVXL]+|\d+)", t[:6000], flags=re.I)[:3]
    yr = re.findall(r"18[01]\d", t[:6000])[:4]
    ess = [m.start() for m in re.finditer(r"CAUSE\s+OF\s+CHEMICAL\s+PROPORTIONS|Cause\s+of\s+Chemical\s+Proportions", t)]
    berz = len(re.findall(r"Berzelius", t))
    print(ident, len(t), "vol", vol, "years", yr, "essay-hits", len(ess), ess[:8], "Berzelius", berz)
print("PASS")
