"""Find the volume of 'Die Fortschritte der Physik' for the year 1858 (Jahrgang 14, Berlin 1860) among the archive.org ids
diefortschritteNNgesegoog whose metadata has no volume field. Reads the first 60 KB of each OCR text (HTTP Range) and prints
the lines that hold 'Jahre 18..' or 'Jahrgang'. Read only; prints PASS last."""
import re, urllib.request, sys
SKIP = {"09","66","32","59","02","54","52","08","07","35","75","05","53","40","03","57","62","01","04","49","29","00","06","64","10","31","65"}
hdr = {"User-Agent": "Mozilla/5.0", "Range": "bytes=0-60000"}
for nn in sorted(SKIP):
    i = f"diefortschritte{nn}gesegoog"
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    try:
        req = urllib.request.Request(f"https://archive.org/download/{i}/{i}_djvu.txt", headers=hdr)
        t = urllib.request.urlopen(req, timeout=90).read().decode("utf8", "replace")
    except Exception as e:
        print(i, "ERR", e); continue
    hits = re.findall(r"(?:Jahre|Jahrgang|Jahr)\s+(?:18\d\d|[XVI]+\.?|\d+)", t)[:4]
    print(i, hits)
print("PASS")
