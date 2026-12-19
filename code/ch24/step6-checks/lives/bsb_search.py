# IIIF content search in a BSB volume. Usage: python -X utf8 -I bsb_search.py bsbID "query" [maxhits]
import sys, re, json, urllib.request, urllib.parse
UA = {"User-Agent": "book-research-client/1.0"}
bid, q = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 30
assert re.fullmatch(r"[A-Za-z0-9._-]+", bid)
url = f"https://api.digitale-sammlungen.de/iiif/services/search/v1/{bid}?" + urllib.parse.urlencode({"q": q})
with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
    d = json.loads(r.read())
res = d.get("resources", [])
print("query", q, "hits", len(res), "within", d.get("within", {}).get("total"))
for h in res[:mx]:
    on = h["on"]; 
    can = re.search(r"canvas/(\d+)", on) or re.search(r"(\d{5})", on)
    print(on[-60:], "|", h.get("resource", {}).get("chars", "")[:80])
print("PASS")
