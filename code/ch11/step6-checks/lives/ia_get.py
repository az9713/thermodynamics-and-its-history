"""Download the OCR text of archive.org items into the scratch folder. Usage: python -X utf8 -I ia_get.py ID [ID...]
Lists the file names with /metadata first and picks the *_djvu.txt file."""
import sys, json, urllib.request, os, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/lives/")
H = {"User-Agent": "Mozilla/5.0"}
for i in sys.argv[1:]:
    try:
        m = json.load(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/" + i, headers=H), timeout=60))
        names = [f["name"] for f in m.get("files", []) if f["name"].endswith("_djvu.txt")]
        if not names:
            print(i, "NO djvu.txt"); continue
        u = "https://archive.org/download/" + i + "/" + urllib.parse.quote(names[0]) if False else "https://archive.org/download/" + i + "/" + names[0].replace(" ", "%20")
        data = urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=180).read()
        open(OUT + i + "_djvu.txt", "wb").write(data)
        print(i, names[0], len(data), m.get("metadata", {}).get("title"), m.get("metadata", {}).get("date"))
    except Exception as e:
        print(i, "ERR", e)
    time.sleep(1)
print("PASS")
