"""Source 2 helper: find the Proceedings RSE item with pp. 267 to 271 and the Phil. Mag. 37 volume. Prints PASS."""
import json, os, time, urllib.request, urllib.parse
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}

def get(url, dest=None, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            if dest:
                open(dest, "wb").write(data)
            return data
        except Exception as e:
            print("retry", url[:100], e)
            time.sleep(4 * (i + 1))
    return None

base = "per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-socie_1849-1850_2_"
for n in (34, 35, 36, 37):
    ident = base + str(n)
    d = get(f"https://archive.org/metadata/{ident}")
    if not d:
        print(n, "no metadata")
        continue
    m = json.loads(d)
    md = m.get("metadata", {})
    print(n, md.get("title"), "|", md.get("date"), "|", md.get("volume"), "|", md.get("issue"), "|", md.get("licenseurl"), "|", md.get("rights"), "|", md.get("imagecount"))
    names = [f["name"] for f in m.get("files", [])]
    print("   ", [x for x in names if x.endswith(("_djvu.txt", "_page_numbers.json", ".pdf"))])

# Phil Mag 37
for ident in ("londonedinburghp37lond", "londonedinburghp37lond_0"):
    d = get(f"https://archive.org/metadata/{ident}")
    if d:
        m = json.loads(d)
        md = m.get("metadata", {})
        print(ident, md.get("title"), "|", md.get("volume"), "|", md.get("date"), "|", md.get("licenseurl"), "|", md.get("rights"), "|", md.get("imagecount"), "|", md.get("contributor"))
        names = [f["name"] for f in m.get("files", [])]
        print("   ", [x for x in names if x.endswith(("_djvu.txt", "_page_numbers.json"))])
    else:
        print(ident, "none")
print("PASS")
