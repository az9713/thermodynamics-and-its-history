"""OCR name search over the paper of Clausius 1858 (leaves 78 to 97 of sim_annalen-der-physik_1858_105_10) from the djvu.xml.
Prints, for each name, the count of hits in the paper and the printed pages. The OCR is not the image: a hit is checked on the image where the report says IMG.
Run first: pagetext.py needs the djvu.xml in the scratch folder (downloaded by fetch step). PASS last."""
import re, sys, json, xml.etree.ElementTree as ET
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/path/")
ID = "sim_annalen-der-physik_1858_105_10"
pages = []
for ev, el in ET.iterparse(f"{SCR}{ID}_djvu.xml", events=("end",)):
    if el.tag == "OBJECT":
        pages.append("\n".join(" ".join((w.text or "") for w in ln.iter("WORD")) for ln in el.iter("LINE")))
        el.clear()
names = ["Buijs", "Ballot", "Kr.nig", "Joule", "Maxwell", "Regnault", "Thomson", "Rankine", "Holtzmann", "Mayer", "Helmholtz",
         "Hoppe", "Eisenlohr", "Bernoulli", "Bernouilli", "Herapath", "Waterston", "Gay-Lussac", "Mariotte", "Avogadro", "Kopp",
         "Meter", "Millimeter", "Kilometer", "Fuss", "Fufs", "Wirkungssph", "Weglänge", "Weg", "diffus", "Diffus", "Reibung", "Leitung"]
tot = {}
for n in names:
    rx = re.compile(n)
    hits = []
    for leaf in range(78, 98):
        c = len(rx.findall(pages[leaf]))
        if c:
            hits.append((leaf + 161, c))
    tot[n] = hits
    print(f"{n:14s} total {sum(c for _, c in hits):3d}  pages(count): {hits}")
# the OCR leaves 78 and 97 hold other articles in part: say so
print("note: p. 239 and p. 258 hold the end of the article before and the start of the article after")
print("PASS")
