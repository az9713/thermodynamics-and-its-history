"""Pages of name hits in the quoted sentences of the part files (pages from the page-map headings). Prints PASS last."""
import re, glob
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch20/parts-motion/")
names = ["Gay-Lussac", "Mariotte", "Regnault", "Rankine", "Joule", "Krönig"]
hits = {}
for f in sorted(glob.glob(D + "p4[0-7]*.md")):
    page = ""
    for l in open(f, encoding="utf8"):
        m = re.match(r"\*\*p\. (\d+)", l)
        if m:
            page = m.group(1)
        for n in names:
            for q in re.findall(r'"([^"]*)"', l):
                if n in q:
                    hits.setdefault(n, {}).setdefault(page, 0)
                    hits[n][page] += q.count(n)
for n in names:
    print(n, hits.get(n))
print("PASS")
