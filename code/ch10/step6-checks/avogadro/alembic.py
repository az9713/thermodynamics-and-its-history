import re, urllib.request, os
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
a = open(OUT + "s6a/b2168764x_djvu.txt", encoding="utf-8", errors="replace").read()
print(len(a))
for m in re.finditer(r"AVOGADRO", a):
    print(m.start(), repr(a[max(0, m.start() - 100):m.start() + 200]))
    break
i = a.find("Essay on a Manner")
print("essay head:", i, repr(a[i - 400:i + 900]))
for key in [r"13\s*\+\s*[35]\s*\n?\s*2", "92.02", "95.02", "13.25", "0.0732", "4.21267", "94", "15.074", "13.238", "8.537", "1.10359", "17.45", "Translated", "translated", "Ostwald", "Klassiker"]:
    print(key, [m.start() for m in re.finditer(key, a)][:8])
# German: Ostwald's Klassiker (bub_gb_H3c6AAAAMAAJ)
p = OUT + "avogadro/german_H3c6.txt"
if not os.path.exists(p):
    try:
        u = "https://archive.org/download/bub_gb_H3c6AAAAMAAJ/bub_gb_H3c6AAAAMAAJ_djvu.txt"
        d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=200).read()
        open(p, "wb").write(d)
        print("german downloaded", len(d))
    except Exception as e:
        print("german FAIL", e)
if os.path.exists(p):
    s = open(p, encoding="utf-8", errors="replace").read()
    print("german", len(s), repr(s[:600]))
    for key in ["Avogadro", "Juli 1811", "1811", "13 + 5", "13 + 3", "92,02", "95,02", "13,25", "4,21267", "15,074"]:
        print(key, [m.start() for m in re.finditer(re.escape(key), s)][:8])
print("PASS")
