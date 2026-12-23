"""Many searches in one OCR file. usage: python -X utf8 -I mg.py FILE "before,after,max:REGEX" ["..."]
Example: mg.py valson "150,300,3:Bourg" . Prints PASS last."""
import sys, re, os
name = sys.argv[1]
if not name.endswith(".txt"):
    name += "_djvu.txt"
base = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
path = base + "lives/ocr/" + name
if not os.path.exists(path):
    path = base + "s6a/" + name
t = open(path, encoding="utf-8", errors="replace").read()
for spec in sys.argv[2:]:
    head, rx = spec.split(":", 1)
    b, a, mx = [int(x) for x in head.split(",")]
    n = 0
    print(f"##### {rx}")
    for m in re.finditer(rx, t, re.I):
        n += 1
        if n <= mx:
            print(f"--- offset {m.start()}\n" + re.sub(r"\s+", " ", t[max(0, m.start() - b): m.end() + a]))
    print(f"[{n} matches]")
print("PASS")
