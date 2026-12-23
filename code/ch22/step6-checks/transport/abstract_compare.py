import difflib, re
b = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/transport/")
a = open(b + "philtrans00461941/djvu.txt", encoding="utf-8").read()
c = open(b + "paper-doi-10_1098_rspl_1866_0039/djvu.txt", encoding="utf-8").read()
w = lambda s: re.sub(r"\s+", " ", s).split()
wa, wc = w(a), w(c)
r = difflib.SequenceMatcher(None, wa, wc, autojunk=False).ratio()
print("words", len(wa), len(wc), "ratio %.3f" % r)
for t in ("3500", "3525", "5,1", "0.0235", "0\u00b70235", "Kronig", "Kr\u00f6nig", "May 31", "Received May 16"):
    print(t, a.count(t), c.count(t))
print("PASS")
