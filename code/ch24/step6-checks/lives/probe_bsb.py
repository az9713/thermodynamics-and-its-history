# probe BSB IIIF manifests: label and canvas count. Usage: python -X utf8 -I probe_bsb.py first last
import sys, json, urllib.request, re
UA = {"User-Agent": "book-research-client/1.0"}
a, b = int(sys.argv[1]), int(sys.argv[2])
for n in range(a, b + 1):
    i = f"bsb{n:08d}"
    assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
    url = f"https://api.digitale-sammlungen.de/iiif/presentation/v2/{i}/manifest"
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            m = json.loads(r.read())
        lab = m.get("label")
        nc = len(m["sequences"][0]["canvases"])
        print(i, nc, str(lab)[:110])
    except Exception as e:
        print(i, "ERR", str(e)[:60])
print("PASS")
