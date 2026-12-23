"""print a slice of an OCR text, whitespace squeezed.  python -X utf8 -I show.py ID START LENGTH ; prints PASS last"""
import sys, os, re
SC = [(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/"), (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/s6a/")]
f = sys.argv[1]
for s in SC:
    if os.path.exists(s + f + "_djvu.txt"):
        f = s + f + "_djvu.txt"
        break
t = open(f, encoding="utf-8", errors="replace").read()
a = int(sys.argv[2]); n = int(sys.argv[3])
print(re.sub(r"\s+", " ", t[a:a + n]))
print("PASS")
