"""Download helper (source 1): metadata of transactionsofro16roy, page images of pp. 574 to 581.
Scratch folder holds the files. Prints PASS at the end."""
import json, os, sys, urllib.request, time
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}

def get(url, dest, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(dest, "wb") as f:
                f.write(data)
            return len(data)
        except Exception as e:
            print("retry", url, e)
            time.sleep(5 * (i + 1))
    return 0

ID = "transactionsofro16roy"
n = get(f"https://archive.org/metadata/{ID}", S + "meta_rse16.json")
m = json.load(open(S + "meta_rse16.json", encoding="utf-8"))
md = m["metadata"]
print({k: md.get(k) for k in ("title", "volume", "date", "licenseurl", "rights", "possible-copyright-status", "imagecount", "contributor")})
print([f["name"] for f in m["files"]][:30])
get(f"https://archive.org/download/{ID}/{ID}_page_numbers.json", S + "pn_rse16.json")
pn = json.load(open(S + "pn_rse16.json", encoding="utf-8"))
print(type(pn), list(pn.keys())[:5] if isinstance(pn, dict) else len(pn))
for leaf in range(614, 626):
    d = S + f"img/rse16_leaf{leaf}.jpg"
    if not os.path.exists(d) or os.path.getsize(d) < 1000:
        sz = get(f"https://archive.org/download/{ID}/page/leaf{leaf}_w1800.jpg", d)
        print(leaf, sz)
print("PASS")
