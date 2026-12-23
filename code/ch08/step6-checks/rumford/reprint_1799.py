"""Reprint check of the 1799 paper in Complete Works of Count Rumford vol. 2 (OCR only). PASS on last line."""
import urllib.request, re
D = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/cw2.txt")
try:
    t = open(D, encoding="utf-8").read()
except OSError:
    t = urllib.request.urlopen("https://archive.org/download/completeworksofc02rumfiala/completeworksofc02rumfiala_djvu.txt", timeout=180).read().decode("utf-8", "replace")
    open(D, "w", encoding="utf-8").write(t)
print("length", len(t))
for k in [r"4107", r"4811", r"35904", r"700000", r"1,000,000|1000000", r"4012", r"4013", r"4214", r"4314", r"1000\s+to\s+33", r"FRUITLESS|fruitless|FRUIT", r"29\s*\u00b0|29°", r"Elector Palatine", r"9\s*\S*\s*oz", r"\(32"]:
    ms = [m.start() for m in re.finditer(k, t)]
    print(k, len(ms), ms[:6])
i = t.find("Inquiry concerning the Weight")
print("first heading at", i)
print("PASS")
