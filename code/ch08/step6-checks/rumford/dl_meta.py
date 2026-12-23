"""Download metadata and page-number files of the items used by task rumford (scratch folder only)."""
import urllib.request, json, os, sys
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-client"}
def get(url, out=None, binary=False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if out:
        open(S + out, "wb").write(data)
    return data
ids = ["jstor-106970", "bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1798_88",
       "jstor-107032", "bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1799_89",
       "bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1785_75",
       "bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1787_77",
       "philosophicaltra1401roya"]
for i in ids:
    try:
        d = get("https://archive.org/metadata/" + i, "meta_" + i[:40] + ".json")
        j = json.loads(d)
        files = [(f["name"], f.get("size")) for f in j.get("files", [])]
        print(i, len(d), [f for f in files if f[0].endswith(("djvu.txt", ".pdf", "page_numbers.json", "_jp2.zip"))])
    except Exception as e:
        print(i, "ERR", e)
print("PASS")
