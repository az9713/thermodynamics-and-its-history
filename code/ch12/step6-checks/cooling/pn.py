import sys, json
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
d = json.load(open(S + sys.argv[1], encoding="utf-8"))
lo, hi = int(sys.argv[2]), int(sys.argv[3])
for p in d["pages"]:
    if lo <= p["leafNum"] <= hi:
        print(p["leafNum"], repr(p["pageNumber"]))
