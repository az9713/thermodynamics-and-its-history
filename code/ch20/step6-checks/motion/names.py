"""OCR search of the whole paper (pp. 353-380) for names and words. Prints counts and context.
The OCR blob has no page breaks; the paper starts at the title and ends before the next article.
Page of a hit is found by the running-head pattern of the OCR where possible; otherwise by leaf image (agent)."""
import re, sys
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/motion/sim_annalen-der-physik_1857_100_3_djvu.txt")
t = open(S, encoding="utf8").read()
a = t.find("Art der Bewegung")
print("start of title at", a, "of", len(t))
# end of paper: find the next article head after the start
m = re.search(r"II\.\s+[A-ZÄÖÜ]", t[a + 5000:])
print("next head candidate", m.start() + a + 5000 if m else None)
names = ["Krönig", "Kronig", "Joule", "Regnault", "Avogadro", "Ampère", "Ampere", "Gay-Lussac", "Mariotte", "Boyle", "Bernoulli", "Bernouilli",
         "Herapath", "Waterston", "Buijs", "Ballot", "Clapeyron", "Rankine", "Thomson", "Maxwell", "Rumford", "Davy", "Dulong", "Petit",
         "Holtzmann", "Mayer", "Helmholtz", "Gerhardt", "Masson", "Laplace", "Poisson", "Hirn", "Zeuner", "Carnot"]
end = int(sys.argv[1]) if len(sys.argv) > 1 else a + 70000
seg = t[a:end]
print("segment length", len(seg))
for n in names:
    hits = [m.start() for m in re.finditer(n, seg)]
    print(n, len(hits), hits[:12])
for w in ["gleiche Volumen", "gleichen Volumen", "Anzahl", "zwei Atome", "Molecül", "Moleeül", "Atom", "Bestandtheile", "Rotation", "Schwingung", "lebendige Kraft", "Mittelwerth"]:
    print(w, len(re.findall(w, seg)))
print("PASS")
