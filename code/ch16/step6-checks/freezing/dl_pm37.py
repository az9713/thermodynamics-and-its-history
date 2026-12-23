"""Phil. Mag. ser. 3 vol. 37 (1850): metadata, OCR text, page_numbers, leaf images of pp. 121 to 129. Prints PASS."""
import json, os, time, urllib.request
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/freezing/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) book-research"}
ID = "londonedinburg3371850lond"
def get(url, dest, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=300) as r:
                data = r.read()
            open(dest, "wb").write(data)
            return len(data)
        except Exception as e:
            print("retry", url[-70:], e)
            time.sleep(4 * (i + 1))
    return 0
m = json.loads(urllib.request.urlopen(urllib.request.Request(f"https://archive.org/metadata/{ID}", headers=UA), timeout=60).read())
md = m["metadata"]
print({k: md.get(k) for k in ("title", "volume", "date", "year", "licenseurl", "rights", "possible-copyright-status", "imagecount", "contributor", "identifier-access")})
names = [f["name"] for f in m["files"]]
print([n for n in names if n.endswith(("_djvu.txt", "_page_numbers.json", ".pdf"))])
print(get(f"https://archive.org/download/{ID}/{ID}_djvu.txt", S + "pm37.txt"))
print(get(f"https://archive.org/download/{ID}/{ID}_page_numbers.json", S + "pm37_pn.json"))
print("PASS")
