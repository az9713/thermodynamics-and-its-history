"""Where does the leaf offset change between p. 373 and p. 408 of histoiredelacad80hist? Uses _page_numbers.json (a record, not an image)."""
import json, urllib.request
url = "https://archive.org/download/histoiredelacad80hist/histoiredelacad80hist_page_numbers.json"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
d = json.loads(urllib.request.urlopen(req, timeout=60).read())
pages = d["pages"] if isinstance(d, dict) else d
for p in pages:
    leaf = p.get("leafNum")
    if leaf is not None and 476 <= leaf <= 518:
        print(leaf, repr(p.get("pageNumber")), "offset", (leaf - int(p["pageNumber"])) if str(p.get("pageNumber")).isdigit() else "-")
print("PASS")
