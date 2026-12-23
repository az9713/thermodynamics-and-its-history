"""Download metadata and OCR text of the three IA volumes (gases task). Run: python -X utf8 -I fetch.py"""
import urllib.request, os, sys, json
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/gases/")
os.makedirs(S, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-reader"}

def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    print("got", dest, len(data))

for ident in ["s3id13208100", "s3id13208120", "s3id13207760"]:
    get(f"https://archive.org/metadata/{ident}", S + ident + "_meta.json")
    try:
        get(f"https://archive.org/download/{ident}/{ident}_djvu.txt", S + ident + "_djvu.txt")
    except Exception as e:
        print("ERR", ident, e)
for ident in ["s3id13208100", "s3id13208120", "s3id13207760"]:
    m = json.load(open(S + ident + "_meta.json", encoding="utf8"))
    print(ident, m.get("metadata", {}).get("title"), m.get("metadata", {}).get("date"), m.get("metadata", {}).get("year"))
    print([f["name"] for f in m.get("files", [])][:12])
