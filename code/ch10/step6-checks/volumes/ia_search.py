import sys, json, urllib.request, urllib.parse
# usage: python -X utf8 -I ia_search.py "<lucene query>"
q = sys.argv[1]
url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
    [("q", q), ("fl[]", "identifier"), ("fl[]", "title"), ("fl[]", "volume"), ("fl[]", "date"), ("rows", "40"), ("output", "json")])
d = json.load(urllib.request.urlopen(url, timeout=60))
for x in d["response"]["docs"]:
    print(x.get("identifier"), "|", x.get("title"), "|", x.get("volume"), "|", x.get("date"))
