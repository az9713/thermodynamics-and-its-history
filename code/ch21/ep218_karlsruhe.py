"""Episode 21.8: the congress of Karlsruhe, Monday 3 to Wednesday 5 September 1860; days, counts and lists.

Printed numbers and lists were read on page images: Revue germanique tome 11 pp. 726 to 732 (archive.org item
revuegermanique00onzigoog, leaf = page + 6; Google scan); Moniteur scientifique tome 2 pp. 984 to 986 (item
lemoniteurscient2185unse, leaf = page + 18). Chemical News vol. 2 (20 Oct. 1860) pp. 226 to 228: p. 226 on the
image, the rest not used here. The translation of 1984 (SEC), Anschutz's notes (SEC) and the letter of
Mendeleev (SEC) are quoted in the episode and not counted here except where the number is the source's own.
Run:  python -X utf8 code/ch21/ep218_karlsruhe.py   (prints PASS at the end)
"""
import datetime as dt

N = [0]


def chk(msg, cond):
    N[0] += 1
    if not cond:
        raise SystemExit("FAIL: " + msg)


D = dt.date
iv = lambda a, b: (b - a).days
WD = lambda d: d.strftime("%a")

# ---- section 1: dates -----------------------------------------------------------------------------------
c15, c16 = D(1860, 6, 15), D(1860, 6, 16)      # the circular: "le 15 juin dernier" (second digit bold: 15 or 16)
eng, ger = D(1860, 7, 1), D(1860, 7, 10)       # the English and German texts (Anschutz's note, SEC)
sun2, mon3, tue4, wed5 = D(1860, 9, 2), D(1860, 9, 3), D(1860, 9, 4), D(1860, 9, 5)
mend = D(1860, 9, 7)                           # Mendeleev's letter "7 September" (SEC; read as New Style)
mon9 = D(1860, 9, 9)                           # the Moniteur's "Lundi 9 septembre" and "Mardi 9 septembre"
mon_mon = D(1860, 10, 15)                      # Moniteur scientifique, 92e livraison, 15 Oct. 1860
chemnews = D(1860, 10, 20)                     # Chemical News, 20 Oct. 1860
letter = D(1861, 1, 12)                        # Cannizzaro to Kekule (catalogue record, SEC)
nat58a, nat58b, nat58c = D(1858, 9, 16), D(1858, 9, 18), D(1858, 9, 22)   # naturalists' meeting of 1858
born_c = D(1826, 7, 13)                        # Cannizzaro (SEC)
sunto = D(1858, 3, 12)
note58 = D(1858, 6, 14)

for d, w in ((c15, "Fri"), (c16, "Sat"), (eng, "Sun"), (ger, "Tue"), (sun2, "Sun"), (mon3, "Mon"), (tue4, "Tue"),
             (wed5, "Wed"), (mend, "Fri"), (mon9, "Sun"), (mon_mon, "Mon"), (chemnews, "Sat"), (letter, "Sat"),
             (nat58a, "Thu"), (nat58b, "Sat"), (nat58c, "Wed"), (born_c, "Thu"), (sunto, "Fri"), (note58, "Mon")):
    chk("weekday of %s is %s" % (d, w), WD(d) == w)

chk("15 June to Mon. 3 Sept.: 80 days", iv(c15, mon3) == 80)
chk("16 June to Mon. 3 Sept.: 79 days", iv(c16, mon3) == 79)
chk("1 July to Mon. 3 Sept.: 64 days", iv(eng, mon3) == 64)
chk("10 July to Mon. 3 Sept.: 55 days", iv(ger, mon3) == 55)
chk("Sun. 2 Sept. to Wed. 5 Sept.: 3 days", iv(sun2, wed5) == 3)
chk("Wed. 5 Sept. to the Moniteur of 15 Oct.: 40 days", iv(wed5, mon_mon) == 40)
chk("Wed. 5 Sept. to the Chemical News of 20 Oct.: 45 days", iv(wed5, chemnews) == 45)
chk("Wed. 5 Sept. to Mendeleev's letter, Fri. 7 Sept.: 2 days", iv(wed5, mend) == 2)
chk("Wed. 5 Sept. 1860 to Sat. 12 Jan. 1861: 129 days", iv(wed5, letter) == 129)
chk("Mon. 3 Sept. 1860 to Sat. 12 Jan. 1861: 131 days", iv(mon3, letter) == 131)
chk("22 Sept. 1858 to Mon. 3 Sept. 1860: 712 days", iv(nat58c, mon3) == 712)
chk("16 Sept. 1858 to Mon. 3 Sept. 1860: 718 days", iv(nat58a, mon3) == 718)
chk("the Moniteur's 'Lundi 9 septembre' is a Sunday in 1860 (3 Sept. is the Monday)", WD(mon9) == "Sun" and iv(mon3, mon9) == 6)
chk("Cannizzaro's age at the first session: 12 471 days", iv(born_c, mon3) == 12471)
chk("Sunto (12 Mar. 1858) to the first session: 906 days", iv(sunto, mon3) == 906)
chk("note of Couper (14 June 1858) to the first session: 812 days", iv(note58, mon3) == 812)
chk("Moniteur: 15 Oct. is 42 days after Mon. 3 Sept.", iv(mon3, mon_mon) == 42)

# ---- section 2: the circular's signatories as printed on p. 728 (Revue germanique, IMG) ------------------------
cols = [
    ["Babo (de)", "Balard", "Beketoff", "Boussingault", "Brodie", "Bunsen", "Bussy", "Cahours", "Cannizaro"],
    ["Deville. H.", "Dumas", "Engelhardt", "Erdmann (O. L.)", "Fehling (de)", "Frankland", "Fremy", "Fritzche",
     "Hofmann (A. W.)"],
    ["Kekulé", "Kopp. H.", "Hlasiwetz", "Liebig (J. de)", "Malaguti", "Marignac", "Mitscherlich", "Odling", "Pasteur"],
    ["Payen", "Pebal", "Peligot", "Pelouse", "Piria", "Regnault. V.", "Roscoë", "Schroetter (A.)", "Socoloff"],
    ["Staedeler", "Stas", "Strecker", "Weltzien. C.", "Will. H.", "Williamson (W.)", "Woehler. F.", "Wurtz. Ad.", "Zinin"],
]
names = [x for c in cols for x in c]
chk("five columns of nine names", len(cols) == 5 and all(len(c) == 9 for c in cols))
chk("45 names", len(names) == 45 and len(set(names)) == 45)
for key in ("Cannizaro", "Piria", "Kekulé", "Weltzien. C.", "Wurtz. Ad.", "Liebig (J. de)", "Woehler. F.", "Dumas",
            "Kopp. H.", "Regnault. V."):
    chk("%s is in the list" % key, key in names)
chk("Bunsen is in the list (he declined the chair of the first session)", "Bunsen" in names)
chk("Mendeleev, Meyer and Pavesi are not in the list", not any(k in n for n in names for k in ("Mend", "Meyer", "Pavesi")))
chk("alphabetical by column: the first names of the five columns begin Ba, De, Ke, Pa, St",
    [c[0][:2] for c in cols] == ["Ba", "De", "Ke", "Pa", "St"])

# ---- section 3: the proposals and the persons, as printed ---------------------------------------------------
tue_props = 5          # Moniteur p. 985: five questions "soumises au congres"
wed_props = 3          # Moniteur p. 986: three propositions of the notation
secretaries = ["Wurtz", "Roscoë", "Schischkoff", "Strecker", "Kékulé"]       # Moniteur p. 984, RG p. 729
chk("five propositions on Tuesday, three on Wednesday", (tue_props, wed_props) == (5, 3))
chk("five secretaries named in 1860", len(secretaries) == 5)
tue_speakers_4th = ["Miller", "Kékulé", "Strecker", "Perzoz/Persoz", "Cannizzaro", "Béchamp"]     # on the fourth proposition
chk("six speakers named on the fourth proposition", len(tue_speakers_4th) == 6)
wed_speakers = ["Strecker", "Kékulé", "Will", "Erdmann", "Kopp"]     # on the notation (after Cannizzaro)
chk("five speakers named after Cannizzaro on Wednesday", len(wed_speakers) == 5)
chk("the Revue germanique's page range for the report is pp. 726 to 732: 7 pages", 732 - 726 + 1 == 7)
chk("the Moniteur's pages 984 to 986: 3 pages", 986 - 984 + 1 == 3)
chk("leaf = page + 6 for the Revue germanique: p. 727 is leaf 733, p. 732 is leaf 738", 727 + 6 == 733 and 732 + 6 == 738)
chk("leaf = page + 18 for the Moniteur: p. 984 is leaf 1002, p. 986 is leaf 1004", 984 + 18 == 1002 and 986 + 18 == 1004)

# ---- section 4: the numbers of members in the sources (each printed or reported, none the same) --------------
counts = {"Grandeau (RG p. 728)": 120, "banquet, Moniteur p. 984": 120, "Anschutz's note, names on the list": 126,
          "translation of 1984 text": 140, "Mendeleev's letter (Gordin 2018)": 150}
chk("the member counts range from 120 to 150", min(counts.values()) == 120 and max(counts.values()) == 150)
chk("the largest count is 5/4 of the smallest", 150 * 4 == 120 * 5)
chk("the four different member counts are 120, 126, 140 and 150", sorted(set(counts.values())) == [120, 126, 140, 150])

print("PASS (%d checks)" % N[0])
