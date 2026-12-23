"""Download ID_hocr_searchtext.txt.gz, split into pages, save per-page text as ID_pages.json
usage: pages_txt.py ID"""
import sys, gzip, json, urllib.request, re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
ID = sys.argv[1]
url = "https://archive.org/download/%s/%s_hocr_searchtext.txt.gz" % (ID, ID)
req = urllib.request.Request(url, headers=UA)
data = urllib.request.urlopen(req, timeout=300).read()
t = gzip.decompress(data).decode("utf-8", errors="replace")
pages = t.split("\x0c")
print(len(pages), "pages (formfeed)")
json.dump(pages, open(S + ID + "_pages.json", "w", encoding="utf-8"))
# find printed page marks like ( 113 ) in each page
for i, p in enumerate(pages):
    m = re.search(r"\(\s*(\d{1,3})\s*\)", p[:200])
    if i in range(0, 5) or (m and m.group(1) in ("113", "114", "225", "226", "337", "338")):
        print(i + 1, m.group(0) if m else None, p[:60].replace("\n", "|"))
