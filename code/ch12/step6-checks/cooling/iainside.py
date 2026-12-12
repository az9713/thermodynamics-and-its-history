"""usage: iainside.py ID 'query' : print leaf (page) numbers of in-book full-text hits"""
import sys, json, urllib.request, urllib.parse
ID, q = sys.argv[1], sys.argv[2]
H = {"User-Agent": "Mozilla/5.0"}
m = json.loads(urllib.request.urlopen(urllib.request.Request("https://archive.org/metadata/" + ID, headers=H), timeout=60).read())
u = "https://%s/fulltext/inside.php?item_id=%s&doc=%s&path=%s&q=%s" % (m["d1"], ID, ID, m["dir"], urllib.parse.quote(q))
d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read())
for x in d["matches"]:
    p = x["par"][0]
    print("leaf", p["page"], "y", round(p["t"] / p["page_height"], 2), "|", x["text"][:90].replace("\n", " "))
