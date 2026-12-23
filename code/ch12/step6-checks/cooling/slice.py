import sys
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/")
t = open(S + sys.argv[1], encoding="utf-8", errors="replace").read()
a, b = int(sys.argv[2]), int(sys.argv[3])
import re
s = t[a:b]
s = re.sub(r"[ \t]+", " ", s)
open(S + sys.argv[4], "w", encoding="utf-8").write(s)
print(len(s))
