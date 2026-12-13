"""Download text and metadata of items for the ch16 lives task. Usage: python -X utf8 -I dl1.py OUTDIR ID [ID ...]"""
import sys, os, json, urllib.request, urllib.parse

UA = "research-client/1.0"

def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    return data if binary else data.decode("utf-8", "replace")

def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for ident in sys.argv[2:]:
        try:
            meta = get(f"https://archive.org/metadata/{ident}")
            open(os.path.join(out, ident + "_meta.json"), "w", encoding="utf-8").write(meta)
            m = json.loads(meta)
            md = m.get("metadata", {})
            print(ident, "|", md.get("title"), "|", md.get("date"), "|", md.get("licenseurl"), "|", md.get("rights"))
            txt = get(f"https://archive.org/download/{ident}/{ident}_djvu.txt")
            open(os.path.join(out, ident + "_djvu.txt"), "w", encoding="utf-8").write(txt)
            print("  text bytes", len(txt))
        except Exception as e:
            print(ident, "FAILED", e)

main()

