import sys, json, urllib.request, urllib.parse
qs = sys.argv[1:]
for q in qs:
    url = "https://archive.org/advancedsearch.php?q=" + urllib.parse.quote(q) + "&fl[]=identifier&fl[]=title&fl[]=year&fl[]=volume&fl[]=creator&rows=25&output=json"
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent":"curl/8"}), timeout=60)
        d = json.load(r)
        print("==", q, d["response"]["numFound"])
        for x in d["response"]["docs"]:
            print("  ", x.get("identifier"), "|", str(x.get("title"))[:90], "|", x.get("year"), "|", x.get("volume"), "|", str(x.get("creator"))[:40])
    except Exception as e:
        print("==", q, "ERR", e)
