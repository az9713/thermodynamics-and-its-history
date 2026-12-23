"""print the nearest page heads before an offset.  python -X utf8 -I pg.py ID OFFSET REGEX ; PASS last
REGEX example for Arago: 'GAY-LUSSAC\\.\\s+(\\d+)|(\\d+)\\s+GAY-LUSSAC\\.'"""
import sys, re, os
SC = [(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/"), (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/s6a/")]
f = sys.argv[1]
for s in SC:
    if os.path.exists(s + f + "_djvu.txt"):
        f = s + f + "_djvu.txt"
        break
t = open(f, encoding="utf-8", errors="replace").read()
off = int(sys.argv[2])
ms = [m for m in re.finditer(sys.argv[3], t[:off])]
print("before:", [(m.start(), m.group(0)) for m in ms[-2:]])
ms2 = [m for m in re.finditer(sys.argv[3], t[off:off + 6000])]
print("after:", [(off + m.start(), m.group(0)) for m in ms2[:2]])
print("PASS")
