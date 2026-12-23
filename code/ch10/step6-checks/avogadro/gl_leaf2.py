import re, urllib.request, os, json
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/avogadro/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
def get(u, n=400):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=n).read()
for ID in ["bub_gb_Nl87AAAAcAAJ", "bub_gb_Nl87AAAAcAAJ_2"]:
    try:
        m = json.loads(get("https://archive.org/metadata/" + ID, 60))
        fl = [f["name"] for f in m.get("files", [])]
        print(ID, m.get("metadata", {}).get("title"), m.get("metadata", {}).get("volume"), [f for f in fl if f.endswith(("xml", "txt"))][:8], len(fl))
    except Exception as e:
        print(ID, "FAIL", e)
print("PASS")
