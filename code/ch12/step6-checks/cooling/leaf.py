import sys, json
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
t = open(S + sys.argv[1], encoding="utf-8", errors="replace").read()
pages = t.split("\f")
print("n pages (ff):", len(pages))
offs = [int(x) for x in sys.argv[2:]]
pos = 0
starts = []
for p in pages:
    starts.append(pos); pos += len(p) + 1
import bisect
for o in offs:
    i = bisect.bisect_right(starts, o) - 1
    print(o, "-> leaf index (0-based)", i, "1-based", i + 1)
