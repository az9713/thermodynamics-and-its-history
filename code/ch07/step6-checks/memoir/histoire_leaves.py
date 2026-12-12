"""Leaf numbers of the Histoire part (pages 1 to 10 and the table of contents) of histoiredelacad80hist, from _page_numbers.json (a record, tested later on images)."""
import json, urllib.request
url = "https://archive.org/download/histoiredelacad80hist/histoiredelacad80hist_page_numbers.json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req, timeout=60).read())
pages = d["pages"] if isinstance(d, dict) else d
for p in pages:
    leaf = p.get("leafNum")
    if leaf is not None and leaf <= 40:
        print(leaf, repr(p.get("pageNumber")))
print("PASS")
