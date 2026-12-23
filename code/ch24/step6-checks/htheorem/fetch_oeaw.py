# Fetch page images of MN_2Abt_66_1872 (OEAW Goobi viewer, IIIF) for reading (IMG checks only: licence CC BY-SA 4.0 on the manifest).
# Usage: python -X utf8 -I fetch_oeaw.py first_canvas last_canvas [width]
import json, os, re, sys, time, urllib.request
UA = {"User-Agent": "book-research-client/1.0"}
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch24/htheorem")
m = json.load(open(f"{OUT}/oeaw_manifest.json", encoding="utf-8"))
cs = m["sequences"][0]["canvases"]
a, b = int(sys.argv[1]), int(sys.argv[2]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 1700
os.makedirs(f"{OUT}/oeaw", exist_ok=True)
for n in range(a, b + 1):
    svc = cs[n - 1]["images"][0]["resource"]["service"]["@id"]
    assert re.fullmatch(r"https://viewer\.acdh\.oeaw\.ac\.at/viewer/api/v1/records/MN_2Abt_66_1872/files/images/[A-Za-z0-9_.]+\.tif", svc), svc
    dest = f"{OUT}/oeaw/c{n:03d}.jpg"
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        print(n, "cached"); continue
    try:
        with urllib.request.urlopen(urllib.request.Request(f"{svc}/full/{w},/0/default.jpg", headers=UA), timeout=90) as r:
            data = r.read()
        open(dest, "wb").write(data); print(n, len(data))
    except Exception as e:
        print(n, "ERR", str(e)[:80])
    time.sleep(0.3)
print("PASS")
