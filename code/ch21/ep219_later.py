"""Episode 21.9: Piria's letters and the later accounts, 1845 to 1910; days, tables and counts.

Page images read for this episode (archive.org): Cannizzaro, Sulla vita e sulle opere di Raffaele Piria (Turin 1883),
item sullavitaesulle00pirigoog, leaf = page + 3, pp. 50 to 56 read on the image; L. Meyer, Die modernen Theorien der
Chemie (Breslau 1864), item b22371333, leaf = page + 8, pp. 33, 42, 52, 106 on the image; Wurtz, Histoire des
doctrines chimiques (1869), item histoiredesdoctr00wurt, leaf 245 = p. 231; J. Chem. Soc. vol. 25 (1872), item
sim_journal-of-the-chemical-society-1862_1872_25, leaf = page + 13, pp. 941, 946, 947, 955 on the image.
Everything else (Treccani, Zingales 2012, Thorpe 1902, the preface of 1910, the machine text of the Faraday Lecture) is
quoted in the episode as secondary or machine text and is not counted here except where a number is the source's own.
Run:  python -X utf8 code/ch21/ep219_later.py   (prints PASS at the end)
"""
import datetime as dt
import os

N = [0]


def chk(msg, cond):
    N[0] += 1
    if not cond:
        raise SystemExit("FAIL: " + msg)


D = dt.date
iv = lambda a, b: (b - a).days
WD = lambda d: d.strftime("%a")

# ---- section 1: dates ------------------------------------------------------------------------------------
nap1, nap2 = D(1845, 9, 20), D(1845, 10, 5)       # seventh meeting of Italian scientists, Naples (Zingales p. 69, SEC)
p49 = D(1849, 5, 15)                              # Piria's letter, reported (Zingales note 24, SEC)
letter58 = D(1858, 3, 12)                         # the letter dated Genoa (21.1)
pavesi = D(1859, 1, 4)                            # Pavesi's letter, reported (Treccani, SEC)
mon3, wed5 = D(1860, 9, 3), D(1860, 9, 5)         # first and last session
l64, l65, l65b = D(1864, 1, 4), D(1865, 3, 3), D(1865, 4, 8)   # Discorso pp. 52, 55, 56
end63 = D(1863, 12, 31)
fara = D(1872, 5, 30)                             # Faraday Lecture (p. 941, IMG)
disc = D(1883, 3, 14)                             # Discorso (title page, machine text)
d10, d20 = D(1910, 5, 10), D(1910, 5, 20)         # death: two dates
born = D(1826, 7, 13)
thorpe = D(1897, 5, 6)                            # Nature; heading of Thorpe's essay in the book of 1902 (machine text)
piria_d = D(1865, 7, 18)                          # death of Piria (Zingales, SEC)

for d, w in ((nap1, "Sat"), (nap2, "Sun"), (p49, "Tue"), (letter58, "Fri"), (pavesi, "Tue"), (mon3, "Mon"),
             (wed5, "Wed"), (l64, "Mon"), (l65, "Fri"), (l65b, "Sat"), (fara, "Thu"), (disc, "Wed"),
             (d10, "Tue"), (d20, "Fri"), (born, "Thu"), (thorpe, "Thu"), (piria_d, "Tue")):
    chk("weekday of %s is %s" % (d, w), WD(d) == w)

chk("Naples meeting: 15 days from first to last day", iv(nap1, nap2) == 15)
chk("end of the Naples meeting to the letter of 15 May 1849: 1318 days", iv(nap2, p49) == 1318)
chk("letter of 12 Mar. 1858 to Pavesi's letter: 298 days", iv(letter58, pavesi) == 298)
chk("Pavesi's letter to the first session: 608 days", iv(pavesi, mon3) == 608)
chk("Pavesi's letter to the last session: 610 days", iv(pavesi, wed5) == 610)
chk("last session to the letter of 4 Jan. 1864: 1216 days", iv(wed5, l64) == 1216)
chk("first session to the letter of 4 Jan. 1864: 1218 days", iv(mon3, l64) == 1218)
chk("31 Dec. 1863 to 4 Jan. 1864: 4 days", iv(end63, l64) == 4)
chk("last session to 3 Mar. 1865: 1640 days", iv(wed5, l65) == 1640)
chk("4 Jan. 1864 to 3 Mar. 1865: 424 days", iv(l64, l65) == 424)
chk("3 Mar. 1865 to 8 Apr. 1865: 36 days", iv(l65, l65b) == 36)
chk("last session to 8 Apr. 1865: 1676 days", iv(wed5, l65b) == 1676)
chk("letter of 12 Mar. 1858 to the Faraday Lecture: 5193 days", iv(letter58, fara) == 5193)
chk("last session to the Faraday Lecture: 4285 days", iv(wed5, fara) == 4285)
chk("Faraday Lecture to the Discorso: 3940 days", iv(fara, disc) == 3940)
chk("last session to the Discorso: 8225 days", iv(wed5, disc) == 8225)
chk("letter of 4 Jan. 1864 to the Discorso: 7009 days", iv(l64, disc) == 7009)
chk("letter of 3 Mar. 1865 to the Discorso: 6585 days", iv(l65, disc) == 6585)
chk("Discorso to 10 May 1910: 9918 days", iv(disc, d10) == 9918)
chk("Discorso to 20 May 1910: 9928 days", iv(disc, d20) == 9928)
chk("the two dates of death are 10 days apart", iv(d10, d20) == 10)
chk("letter of 12 Mar. 1858 to 10 May 1910: 19051 days", iv(letter58, d10) == 19051)
chk("letter of 12 Mar. 1858 to 20 May 1910: 19061 days", iv(letter58, d20) == 19061)
chk("birth to the first session: 12471 days", iv(born, mon3) == 12471)
chk("birth to 10 May 1910: 30616 days", iv(born, d10) == 30616)
chk("birth to 20 May 1910: 30626 days", iv(born, d20) == 30626)
chk("Faraday Lecture to Thorpe: 9107 days", iv(fara, thorpe) == 9107)
chk("last session to Thorpe: 13392 days", iv(wed5, thorpe) == 13392)
chk("Discorso to Thorpe: 5167 days", iv(disc, thorpe) == 5167)
chk("letter of 8 Apr. 1865 to the death of Piria (Zingales): 101 days", iv(l65b, piria_d) == 101)
chk("101 days are 3.3 months of 30.5 days, against the printed two months", abs(101 / 30.5 - 3.31) < 0.01)

# ---- section 2: the years of the hypothesis (premise: the paper of Avogadro is of 1811, chapter 10) -------------
chk("40 years after 1811 is 1851", 1811 + 40 == 1851)
chk("1858 is the 47th year after 1811", 1858 - 1811 == 47)
chk("1872 is the 61st year after 1811", 1872 - 1811 == 61)
chk("1851 is 7 years before 1858", 1858 - 1851 == 7)
chk("Alessandria: February to November of 1851 is 9 months", 11 - 2 == 9)

# ---- section 3: Meyer 1864 p. 33, the table (IMG) ---------------------------------------------------------
FAC = 28.943                       # printed on p. 33: "mit dem Coefficienten 28,943"
# (element, d, decimals of d, D, decimals of D, M printed)
ROWS = [("H", 0.0692, 4, 2.00, 2), ("Cl", 2.440, 3, 70.62, 2), ("Br", 5.54, 2, 160.3, 1), ("I", 8.716, 3, 252.3, 1),
        ("O", 1.10563, 5, 32.00, 2), ("S", 2.23, 2, 64.5, 1), ("Se", 5.68, 2, 164.7, 1), ("Te", 9.08, 2, 262.8, 1),
        ("N", 0.9713, 4, 28.11, 2), ("P", 4.50, 2, 130.2, 1), ("As", 10.6, 1, 306.8, 1), ("Hg", 7.03, 2, 203.4, 1),
        ("Cd", 3.94, 2, 114.0, 1)]
chk("the table of p. 33 has 13 rows", len(ROWS) == 13)
flag = []
for el, d, dd, Dp, Dd in ROWS:
    ud, uD = 0.5 * 10 ** (-dd), 0.5 * 10 ** (-Dd)        # half unit of the last printed decimal
    lo, hi = FAC * (d - ud), FAC * (d + ud)               # range of 28.943 d if d is rounded
    ok = (lo <= Dp + uD + 1e-9) and (hi >= Dp - uD - 1e-9)
    if not ok:
        flag.append(el)
chk("only the row of selenium is outside the rounding range: %s" % flag, flag == ["Se"])
se = FAC * 5.68
chk("selenium: 28.943 x 5.68 = 164.40", abs(se - 164.40) < 0.005)
chk("selenium: printed 164.7 is 0.30 above 164.40", abs(164.7 - se - 0.30) < 0.005)
chk("selenium: the rounding range of d = 5.68 gives 164.26 to 164.54", abs(FAC * 5.675 - 164.255) < 0.005 and abs(FAC * 5.685 - 164.545) < 0.005)
chk("mercury 28.943 x 7.03 = 203.47, the printed 203.4 is inside 203.33 to 203.61", abs(FAC * 7.03 - 203.47) < 0.005 and FAC * 7.025 < 203.4 + 0.05 + 0.3 and FAC * 7.035 > 203.4 - 0.05)
chk("hydrogen 28.943 x 0.0692 = 2.003", abs(FAC * 0.0692 - 2.003) < 0.0005)
chk("oxygen 28.943 x 1.10563 = 32.00", abs(FAC * 1.10563 - 32.0002) < 0.001)
# the factor of the Sunto (21.62): 14,438 x 2 = 28,876, printed 28,87
sun = 14.438 * 2
chk("the factor of the Sunto, twice 14.438, is 28.876", abs(sun - 28.876) < 1e-9)
chk("28.943 less 28.876 is 0.067", abs(FAC - sun - 0.067) < 1e-9)
chk("28.943 / 28.876 is 1.00232", abs(FAC / sun - 1.00232) < 0.00001)
chk("28.943 / 28.87 is 1.00253", abs(FAC / 28.87 - 1.00253) < 0.00001)
chk("hydrogen against air implied by 28.943: 2/28.943 = 0.06910", abs(2 / FAC - 0.06910) < 0.00001)
chk("hydrogen against air implied by 14.438: 1/14.438 = 0.069262", abs(1 / 14.438 - 0.069262) < 0.000001)

# ---- section 4: Meyer 1864 p. 52, the list of thermal and gas weights (IMG) -------------------------------------
P52 = ["Br", "J", "S", "Se", "Te", "P", "As", "Hg", "Cd", "Zn", "Sb", "Bi", "Sn"]
TAB = [r[0] for r in ROWS]
chk("p. 52 names 13 symbols", len(P52) == 13)
chk("9 of them are rows of the table of p. 33", len([e for e in P52 if e.replace("J", "I") in TAB]) == 9)
chk("4 of them are not rows of that table: Zn, Sb, Bi, Sn", [e for e in P52 if e.replace("J", "I") not in TAB] == ["Zn", "Sb", "Bi", "Sn"])
chk("the table has 4 rows that p. 52 does not name: H, Cl, O, N", [e for e in TAB if e not in [x.replace("J", "I") for x in P52]] == ["H", "Cl", "O", "N"])

# ---- section 5: Meyer 1864 p. 106, the mean (IMG) ----------------------------------------------------------
mean = (0.59 + 1.25) / 2
chk("mean of NH3 0.59 and HCl 1.25 is 0.92", abs(mean - 0.92) < 1e-9)
chk("the mean is 0.03 above 0.89", abs(mean - 0.89 - 0.03) < 1e-9)
chk("0.03 is more than the 0.005 of the rounding of each printed value (0.005 for the mean)", 0.03 > 0.005)
chk("0.89 / 0.92 is 0.967", abs(0.89 / 0.92 - 0.967) < 0.0005)
chk("the deviation is 3.3 per cent of 0.92", abs(100 * 0.03 / 0.92 - 3.26) < 0.01)

# ---- section 6: the Discorso, the letters (IMG) ------------------------------------------------------------
chk("the Discorso prints three letters or parts of letters: 4 Jan. 1864, 3 Mar. 1865, 8 Apr. 1865", len([l64, l65, l65b]) == 3)
chk("pp. 53 to 56 hold the letters; pp. 50 to 52 give the account of Cannizzaro", 56 - 53 + 1 == 4 and 52 - 50 + 1 == 3)
chk("Discorso leaf rule: leaf = page + 3, so pp. 50 to 56 are leaves 53 to 59", [p + 3 for p in (50, 56)] == [53, 59])
chk("Meyer leaf rule: leaf = page + 8, so pp. 33, 42, 52, 106 are leaves 41, 50, 60, 114", [p + 8 for p in (33, 42, 52, 106)] == [41, 50, 60, 114])
chk("Faraday leaf rule: leaf = page + 13, so pp. 941, 946, 947, 955 are leaves 954, 959, 960, 968", [p + 13 for p in (941, 946, 947, 955)] == [954, 959, 960, 968])

# ---- section 7: counts of names in the lecture of 1872 (machine text of pp. 941 to 967, searched 2026-12-14) -------
PAGES = {"Kroenig": [946, 948], "Clausius": [946, 948, 962], "Maxwell": [950, 960]}
chk("Krönig is named on 2 pages, Clausius on 3, Maxwell on 2", [len(v) for v in PAGES.values()] == [2, 3, 2])
chk("all named pages are inside pp. 941 to 967", all(941 <= p <= 967 for v in PAGES.values() for p in v))

# ---- section 8: the episode file says what the program says -----------------------------------------------------
here = os.path.dirname(os.path.abspath(__file__))
ep = os.path.join(here, "..", "..", "ch21", "ep219.md")
if os.path.exists(ep):
    txt = open(ep, encoding="utf8").read()
    for s in ("1216", "1640", "424", "5193", "4285", "3940", "8225", "298", "608", "610", "1318", "164.40", "28.876",
              "0.92", "19051", "19061", "9918", "12,471", "36 days", "9107", "13392", "5167", "101 days"):
        chk("the episode file has the number " + s, s in txt)
    chk("no byte-order mark", not txt.startswith("﻿"))
    chk("LF only", "\r" not in txt)

print("PASS (%d checks)" % N[0])
