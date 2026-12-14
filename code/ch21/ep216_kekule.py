"""Episode 21.6: Kekule's papers of 15 August 1857 and 16 March 1858, and the count of units.

Printed numbers and lines were read on page images: Annalen 104 pp. 129, 130, 132, 133, 150 and
Annalen 106 pp. 129, 136, 143, 153, 154, 155, 159 (Zenodo records 1427096 and 1427102, reading only);
Comptes rendus 47 pp. 378, 379 (archive.org item comptesrendusheb47acad); Lehrbuch Bd. 1 (archive.org
item 10073032bsb) pp. III, IV, 100, 115, 162, 163.
Run:  python -X utf8 code/ch21/ep216_kekule.py   (prints PASS at the end)
"""
import datetime as dt
import itertools
from fractions import Fraction as Fr

N = [0]


def chk(msg, cond):
    N[0] += 1
    if not cond:
        raise SystemExit("FAIL: " + msg)


def near(msg, value, expected, tol):
    N[0] += 1
    if abs(value - expected) > tol:
        raise SystemExit("FAIL: %s: %r against %r (tol %r)" % (msg, value, expected, tol))


D = dt.date
iv = lambda a, b: (b - a).days
WD = lambda d: d.strftime("%a")

# ---- §1 dates (New Style) -------------------------------------------------------------------
aug57 = D(1857, 8, 15)      # date line of Annalen 104 p. 150 (IMG)
sunto = D(1858, 3, 12)      # letter of Cannizzaro (episode 21.1)
mar58 = D(1858, 3, 16)      # date line of Annalen 106 p. 159 (IMG)
may58 = D(1858, 5, 19)      # "publie le 19 mai 1858", Comptes rendus 47 p. 378, Kekule's words (IMG)
jun58 = D(1858, 6, 14)      # "seance du 14 juin", Comptes rendus 47 p. 378 (IMG)
aug58 = D(1858, 8, 30)      # seance of the reply, Comptes rendus 47 (source report; head not read here)
nov57a, nov57b = D(1857, 11, 1), D(1857, 11, 30)    # "novembre 1857": a month, so a range
vorwort = D(1859, 5, 21)    # "Gent, 21. Mai 1859", Lehrbuch p. IV (IMG)
y61a, y61b = D(1861, 1, 1), D(1861, 12, 31)

for d, w in ((aug57, "Sat"), (sunto, "Fri"), (mar58, "Tue"), (may58, "Wed"), (jun58, "Mon"),
             (aug58, "Mon"), (vorwort, "Sat"), (nov57a, "Sun"), (nov57b, "Mon")):
    chk("weekday of %s is %s" % (d, w), WD(d) == w)
chk("15 Aug 1857 to 16 Mar 1858: 213 days", iv(aug57, mar58) == 213)
chk("12 Mar 1858 to 16 Mar 1858: 4 days", iv(sunto, mar58) == 4)
chk("16 Mar 1858 to 19 May 1858: 64 days", iv(mar58, may58) == 64)
chk("16 Mar 1858 to 14 Jun 1858: 90 days", iv(mar58, jun58) == 90)
chk("19 May 1858 to 14 Jun 1858: 26 days", iv(may58, jun58) == 26)
chk("12 Mar 1858 to 19 May 1858: 68 days", iv(sunto, may58) == 68)
chk("12 Mar 1858 to 14 Jun 1858: 94 days", iv(sunto, jun58) == 94)
chk("15 Aug 1857 to 14 Jun 1858: 303 days", iv(aug57, jun58) == 303)
chk("14 Jun 1858 to 30 Aug 1858: 77 days", iv(jun58, aug58) == 77)
chk("16 Mar 1858 to 30 Aug 1858: 167 days", iv(mar58, aug58) == 167)
# "novembre 1857" is a month: the range, against the date line of 15 Aug 1857
chk("15 Aug 1857 to 1 Nov 1857: 78 days", iv(aug57, nov57a) == 78)
chk("15 Aug 1857 to 30 Nov 1857: 107 days", iv(aug57, nov57b) == 107)
chk("1 Nov 1857 to 16 Mar 1858: 135 days", iv(nov57a, mar58) == 135)
chk("30 Nov 1857 to 16 Mar 1858: 106 days", iv(nov57b, mar58) == 106)
# the Lehrbuch: a preface of 1859 under a title page of 1861 (the day of issue is a year only)
chk("21 May 1859 to 1 Jan 1861: 591 days", iv(vorwort, y61a) == 591)
chk("21 May 1859 to 31 Dec 1861: 955 days", iv(vorwort, y61b) == 955)

# ---- §2 the units of the elements, and the sum for one atom of carbon ----------------------------
E = {"H": 1, "Cl": 1, "Br": 1, "I": 1, "K": 1, "O": 2, "S": 2, "N": 3}   # groups 1, 2, 3 of p. 133 (1857)
chk("group 1 H Cl Br K; group 2 O S; group 3 N P As (1857 p. 133)", E["H"] == E["Cl"] == E["Br"] == E["K"] == 1
    and E["O"] == E["S"] == 2 and E["N"] == 3)


def units(formula):
    """Sum of the units of the atoms joined to ONE atom of carbon: dict element -> count, without C."""
    return sum(E[el] * n for el, n in formula.items() if el != "C")


# the eight examples of 1858 p. 154 (IMG), with the four types printed there
P154 = {
    "CH4": ({"C": 1, "H": 4}, "IV + 4 I"),
    "CCl4": ({"C": 1, "Cl": 4}, "IV + 4 I"),
    "CH3Cl": ({"C": 1, "H": 3, "Cl": 1}, "IV + 4 I"),
    "CHCl3": ({"C": 1, "H": 1, "Cl": 3}, "IV + 4 I"),
    "COCl2": ({"C": 1, "O": 1, "Cl": 2}, "IV + (II + 2 I)"),
    "CO2": ({"C": 1, "O": 2}, "IV + 2 II"),
    "CS2": ({"C": 1, "S": 2}, "IV + 2 II"),
    "CNH": ({"C": 1, "N": 1, "H": 1}, "IV + (III + I)"),
}
chk("eight examples on p. 154", len(P154) == 8)
for name, (f, typ) in P154.items():
    chk("sum of units for %s is 4" % name, units(f) == 4)
types = sorted(set(t for _, t in P154.values()))
chk("four types are printed", types == ["IV + (II + 2 I)", "IV + (III + I)", "IV + 2 II", "IV + 4 I"])
# each type, as printed, is the sum 4 written out
chk("IV + 4 I : 4 x 1 = 4", 4 * 1 == 4)
chk("IV + 2 II : 2 x 2 = 4", 2 * 2 == 4)
chk("IV + (II + 2 I) : 2 + 2 x 1 = 4", 2 + 2 * 1 == 4)
chk("IV + (III + I) : 3 + 1 = 4", 3 + 1 == 4)
# the footnote of 1857 p. 133: 1 atom C = 12 is equivalent to 4 atoms H; CH4 and CCl4
chk("CH4 holds 4 atoms of group 1 (1857 p. 133)", P154["CH4"][0]["H"] == 4 and P154["CCl4"][0]["Cl"] == 4)

# the exceptions printed in the Lehrbuch p. 162, footnote *): CO and CS
chk("CO has a sum of 2, not 4 (Lehrbuch p. 162 note)", units({"C": 1, "O": 1}) == 2)
chk("CS has a sum of 2, not 4 (Lehrbuch p. 162 note)", units({"C": 1, "S": 1}) == 2)
# CNCl is printed in the Lehrbuch p. 162 as a further example
chk("CNCl: 3 + 1 = 4 (Lehrbuch p. 162)", units({"C": 1, "N": 1, "Cl": 1}) == 4)

# ---- §3 the chain count: n atoms of carbon, n - 1 single links, no ring ---------------------------
chk("two atoms: 2 x 4 = 8, minus 2 used = 6", 2 * 4 - 2 * 1 == 6)
for n in range(1, 13):
    free = 4 * n - 2 * (n - 1)
    chk("2n + 2 at n = %d" % n, free == 2 * n + 2 == 2 + n * (4 - 2) == n * (4 - 2) + 2)
for n, v in ((2, 6), (3, 8), (4, 10), (5, 12)):
    chk("n = %d gives %d (1858 p. 154 gives 6 and 12; Lehrbuch p. 163 gives 8, 10, 12)" % (n, v), 2 * n + 2 == v)
# a ring of n atoms has n links and leaves 2n
for n in range(3, 9):
    chk("ring of %d: 4n - 2n = 2n" % n, 4 * n - 2 * n == 2 * n)


# every labelled tree on n vertices (Pruefer sequences) has n - 1 links and sum of (4 - degree) = 2n + 2
def trees(n):
    if n == 2:
        yield [(0, 1)]
        return
    for seq in itertools.product(range(n), repeat=n - 2):
        deg = [1] * n
        for s in seq:
            deg[s] += 1
        edges = []
        seq = list(seq)
        for s in seq:
            for leaf in range(n):
                if deg[leaf] == 1:
                    edges.append((leaf, s))
                    deg[leaf] -= 1
                    deg[s] -= 1
                    break
        u, v = [i for i in range(n) if deg[i] == 1]
        edges.append((u, v))
        yield edges


counts = {}
for n in range(2, 8):
    allt = ok = over = 0
    for edges in trees(n):
        allt += 1
        deg = [0] * n
        for a, b in edges:
            deg[a] += 1
            deg[b] += 1
        chk("tree has n - 1 links", len(edges) == n - 1)
        if max(deg) <= 4:                      # the premise: no atom of carbon with more than 4 links
            ok += 1
            chk("free units of a tree, n = %d" % n, sum(4 - d for d in deg) == 2 * n + 2)
        else:
            over += 1
    counts[n] = (allt, ok, over)
    chk("Cayley n^(n-2) labelled trees for n = %d" % n, allt == n ** (n - 2))
chk("n = 6: 6 labelled stars have a centre of degree 5 and are excluded", counts[6] == (1296, 1290, 6))
chk("n = 5: all 125 labelled trees have degree at most 4", counts[5] == (125, 125, 0))
chk("n = 7: 16807 trees, 217 with an atom of 5 or more links", counts[7] == (16807, 16590, 217))
chk("all n = 2 to 7: 18248 trees, 223 left out, 18025 checked",
    sum(c[0] for c in counts.values()) == 18248 and sum(c[2] for c in counts.values()) == 223
    and sum(c[1] for c in counts.values()) == 18025)

# ---- §4 the compounds with two atoms of carbon, formulae of the Lehrbuch p. 163 (IMG) -------------
P163 = {
    "Aethylwasserstoff": {"C": 2, "H": 6},
    "Aethylchlorid": {"C": 2, "H": 5, "Cl": 1},
    "Elaylchlorid": {"C": 2, "H": 4, "Cl": 2},
    "1 1/2 Chlorkohlenstoff": {"C": 2, "Cl": 6},
    "Aldehyd": {"C": 2, "H": 4, "O": 1},
    "Acetylchlorid": {"C": 2, "H": 3, "O": 1, "Cl": 1},
    "Chloral": {"C": 2, "Cl": 3, "O": 1, "H": 1},
    "Glycolid": {"C": 2, "H": 2, "O": 2},
    "Acetonitril": {"C": 2, "H": 3, "N": 1},
    "Cyan": {"C": 2, "N": 2},
}
chk("ten compounds on p. 163", len(P163) == 10)
for name, f in P163.items():
    chk("%s: sum of units is 6" % name, units(f) == 6)
# the 1858 list (p. 154) names nine of them; Chloral is added in the Lehrbuch
n1858 = {"Aethylwasserstoff", "Aethylchlorid", "Elaylchlorid", "1 1/2 Chlorkohlenstoff", "Acetonitril", "Cyan",
         "Aldehyd", "Acetylchlorid", "Glycolid"}
chk("nine names of 1858 are among the ten of 1861; Chloral is the tenth", n1858 <= set(P163) and set(P163) - n1858 == {"Chloral"})

# ---- §5 the scale: Lehrbuch p. 100 (IMG) against the weights of the letter (episode 21.4 table) -----
K = {"H": Fr(1), "Cl": Fr("35.5"), "Br": Fr(80), "I": Fr(127), "K": Fr("39.2"), "Na": Fr(23), "Ba": Fr("68.5"),
     "Ca": Fr(20), "Zn": Fr("32.6"), "Ag": Fr(108), "N": Fr(14), "O": Fr(16), "S": Fr(32), "C": Fr(12)}
chk("old C = 6 (H = 1) doubled is 12; old O = 8 doubled is 16; old S = 16 doubled is 32", 6 * 2 == 12 and 8 * 2 == 16 and 16 * 2 == 32)
# letter's weights p, from episode 21.4 (ZnCl2 137 and NaBr 103 are the sums; the print has 134 and 10)
LET = {("K", "Cl", 1): Fr("74.5"), ("Na", "Cl", 1): Fr("58.5"), ("Ag", "Cl", 1): Fr("143.5"),
       ("K", "Br", 1): Fr(119), ("Na", "Br", 1): Fr(103), ("Ag", "Br", 1): Fr(188),
       ("K", "I", 1): Fr(166), ("Na", "I", 1): Fr(150), ("Ag", "I", 1): Fr(235),
       ("Ca", "Cl", 2): Fr(111), ("Ba", "Cl", 2): Fr(208), ("Zn", "Cl", 2): Fr(137)}
diff = {}
for (m, x, n), p in LET.items():
    k = K[m] + n * K[x]
    diff[(m, x, n)] = (k - p) / p
for key in (("Na", "Cl", 1), ("Ag", "Cl", 1), ("Na", "Br", 1), ("Ag", "Br", 1), ("Na", "I", 1), ("Ag", "I", 1)):
    chk("Lehrbuch sum equals the letter's weight for %s%s" % key[:2], diff[key] == 0)
near("KCl: 74.7 against 74.5", float(diff[("K", "Cl", 1)]) * 100, 0.2684, 0.0001)
near("KBr: 119.2 against 119", float(diff[("K", "Br", 1)]) * 100, 0.1681, 0.0001)
near("KI: 166.2 against 166", float(diff[("K", "I", 1)]) * 100, 0.1205, 0.0001)
# the three metals of the second group: the table's number is half of the letter's
for m, p, ratio in (("Ca", 111, Fr(2)), ("Ba", 208, Fr(2))):
    letter_metal = LET[(m, "Cl", 2)] - 2 * K["Cl"]
    chk("letter's %s = %s - 71" % (m, p), letter_metal == p - 71)
    chk("letter's %s over the table's %s is exactly 2" % (m, m), letter_metal / K[m] == ratio)
letter_zn = LET[("Zn", "Cl", 2)] - 2 * K["Cl"]
chk("letter's Zn = 137 - 71 = 66", letter_zn == 66)
near("letter's Zn over the table's 32.6", float(letter_zn / K["Zn"]), 2.02454, 0.00001)

# the atoms of the letter's tables (episode 21.3, (21.125)): H 1, O 16, S 32, Cl 35.5, C 12, N 14, Br 80, I 127, As 75
LETTER_ATOMS = {"H": Fr(1), "O": Fr(16), "S": Fr(32), "Cl": Fr("35.5"), "C": Fr(12), "N": Fr(14), "Br": Fr(80),
                "I": Fr(127), "As": Fr(75)}
K["As"] = Fr(75)
for el, w in LETTER_ATOMS.items():
    chk("Lehrbuch p. 100 and the letter's atom agree for %s" % el, K[el] == w)
chk("nine elements agree", len(LETTER_ATOMS) == 9)
# phosphorus: the letter's quantity is 32 in compounds (21.126) and 124 in free phosphorus; the Lehrbuch prints 31
chk("124 = 4 x 31", 124 == 4 * 31)
near("31 against 32: 3.125 per cent", float((Fr(32) - 31) / 32) * 100, 3.125, 1e-9)
near("K 39.2 against 39: 0.5128 per cent of 39", float((Fr("39.2") - 39) / 39) * 100, 0.5128, 0.0001)
chk("mercury (200 in the letter) is not in the table of p. 100", "Hg" not in K)
# 1857 p. 132: H = 1, O = 16, C = 12, N = 14: the same four numbers as the Lehrbuch and the letter
P132 = {"H": 1, "O": 16, "C": 12, "N": 14}
chk("1857 p. 132 weights equal the Lehrbuch's and the letter's", all(K[e] == v and LETTER_ATOMS[e] == v for e, v in P132.items()))

print("PASS (%d checks)" % N[0])
