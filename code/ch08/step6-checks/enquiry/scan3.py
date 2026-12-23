import json, datetime
d = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/enquiry/")
pn = json.load(open(d + "pn.json", encoding="utf-8"))
print(type(pn), list(pn.keys()) if isinstance(pn, dict) else len(pn))
pages = pn["pages"] if isinstance(pn, dict) and "pages" in pn else pn
print(len(pages))
for i, p in enumerate(pages[:12]): print(i, p)
for i, p in enumerate(pages):
    if isinstance(p, dict) and str(p.get("pageNumber", "")) in ("77", "78", "79", "182", "183", "23", "29"):
        print(i, p)
for dt in [(1804, 2, 2), (1804, 2, 3), (1803, 12, 15), (1798, 1, 25), (1799, 5, 2), (1797, 5, 4), (1805, 10, 24)]:
    print(dt, datetime.date(*dt).strftime("%A"))
print("PASS")
