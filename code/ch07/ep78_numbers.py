"""Episode 7.8 (Paris, 1787 to 1789. The word "calorique"): every number of ch07/ep78.md.

Run from the book root:  python -X utf8 -I code/ch07/ep78_numbers.py
The data are inline. Units of the poids de marc: 1 once = 576 grains, 1 gros = 72 grains (Table II of the Traite);
1 livre = 16 onces = 9216 grains (a computation of this book). A bound is the half unit of the last printed digit.
The script ends with PASS.
"""
from fractions import Fraction as F
import datetime as dt

N = 0
FAILS = []
OUT = []

ONCE, GROS = 576, 72
LIV = 16 * ONCE


def chk(label, got, want, tol=0):
    global N
    N += 1
    ok = abs(F(got) - F(want)) <= F(tol)
    OUT.append(("ok  " if ok else "FAIL") + " " + label + " = " + str(float(F(got))))
    if not ok:
        FAILS.append(label)


def truth(label, cond):
    global N
    N += 1
    OUT.append(("ok  " if cond else "FAIL") + " " + label)
    if not cond:
        FAILS.append(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (b - a).days


def gr(l, o, g, n):
    """Grains of l livres, o onces, g gros, n grains."""
    return l * LIV + o * ONCE + g * GROS + n


def lb(grains):
    return F(grains) / LIV


def half(s):
    return F(1, 2) / 10 ** len(s.split(".")[1]) if "." in s else F(1, 2)


# ---------------------------------------------------------------- A: dates of the word (7.260)
def secA():
    truth("A 18 April 1787 is a Wednesday (Lavoisier's memoir)", wd(1787, 4, 18) == "Wednesday")
    truth("A 2 May 1787 is a Wednesday (de Morveau's memoir)", wd(1787, 5, 2) == "Wednesday")
    chk("A 18 April to 2 May 1787: 14 days", days(dt.date(1787, 4, 18), dt.date(1787, 5, 2)), 14)
    truth("A 4 Feb. 1789 is a Wednesday (report of the Academie)", wd(1789, 2, 4) == "Wednesday")
    truth("A 6 Feb. 1789 is a Friday (Societe royale de medecine)", wd(1789, 2, 6) == "Friday")
    truth("A 7 Feb. 1789 is a Saturday (certificates of Condorcet and Vicq d'Azyr)", wd(1789, 2, 7) == "Saturday")
    chk("A 2 May 1787 to 4 Feb. 1789 in days", days(dt.date(1787, 5, 2), dt.date(1789, 2, 4)), 644)
    chk("A the Traite (1789) against the Methode (1787): 2 years", 1789 - 1787, 2)
    chk("A the Traite (1789) against the memoir read in 1783: 6 years", 1789 - 1783, 6)
    chk("A the Traite (1789) against the memoir of 1777: 12 years", 1789 - 1777, 12)
    chk("A the Methode (1787) against the memoir of 1777: 10 years", 1787 - 1777, 10)
    chk("A the Methode (1787) against the memoir read in 1783: 4 years", 1787 - 1783, 4)


# ---------------------------------------------------------------- B: the table of simple substances (7.261)
def secB():
    groups = {"lumiere-azote-hydrogene": 5, "non metalliques": 6, "metalliques": 17, "terreuses": 5}
    chk("B table p. 192: 5 + 6 + 17 + 5 = 33", sum(groups.values()), 33)
    metals = ["Antimoine", "Argent", "Arsenic", "Bismuth", "Cobalt", "Cuivre", "Etain", "Fer", "Manganese", "Mercure",
              "Molybdene", "Nickel", "Or", "Platine", "Plomb", "Tungstene", "Zinc"]
    chk("B the metals listed: 17", len(metals), 17)
    first = ["Lumiere", "Calorique", "Oxygene", "Azote", "Hydrogene"]
    chk("B first group: 5; Calorique is the 2nd", first.index("Calorique") + 1, 2)
    old = ["Chaleur", "Principe de la chaleur", "Fluide igne", "Feu", "Matiere du feu & de la chaleur"]
    chk("B old names of Calorique: 5", len(old), 5)
    chk("B the entries after the first group: 33 - 5 = 28", 33 - 5, 28)


# ---------------------------------------------------------------- C: the tole example (7.263)
def secC():
    mass2 = gr(7, 11, 2, 36)
    mass1 = gr(7, 11, 1, 36)
    chk("C mass 7 l 11 o 2 g 36 gr in grains", mass2, 71028)
    chk("C mass with 1 gros (the OCR reading) in grains", mass1, 70956)
    chk("C mass in livres from the words: 71028 / 9216 = 7.70703125", lb(mass2), F("7.70703125"), F("1e-12"))
    d = F("7.7070319") - lb(mass2)
    chk("C printed 7,7070319 minus the words: 6.5e-7 livre", d, F("6.5e-7"), F("1e-9"))
    chk("C that difference in grains: 0.006 grain", d * LIV, F("0.00599"), F("1e-5"))
    truth("C the words are inside the bound of the grain (half grain = 5.4e-5 livre) of the decimal",
          abs(d) <= F(1, 2) / LIV)
    chk("C mass with 1 gros against 2 gros: 1/128 livre", lb(mass2) - lb(mass1), F(1, 128))
    truth("C the decimal 7,7070319 agrees with 2 gros (6.5e-7) and not with 1 gros (0.0078)",
          abs(F("7.7070319") - lb(mass2)) < abs(F("7.7070319") - lb(mass1)))

    ice_w = gr(1, 1, 5, 4)
    ice_6 = gr(1, 1, 6, 4)
    chk("C ice 1 l 1 o 5 g 4 gr in grains", ice_w, 10156)
    chk("C ice 1 l 1 o 6 g 4 gr in grains", ice_6, 10228)
    chk("C ice in livres from the words: 1.1019965", lb(ice_w), F("1.1019965"), F("1e-7"))
    chk("C ice with 6 gros: 1.1098090", lb(ice_6), F("1.1098090"), F("1e-7"))
    dd = F("1.109795") - lb(ice_w)
    chk("C printed 1,109795 minus the words: 0.0077985 livre", dd, F("0.0077985"), F("1e-7"))
    chk("C that difference in grains: 71.87", dd * LIV, F("71.8708"), F("1e-3"))
    chk("C one gros is 1/128 livre = 0.0078125", F(GROS, LIV), F(1, 128))
    d6 = lb(ice_6) - F("1.109795")
    chk("C the 6-gros reading minus the printed decimal: 1.4e-5 livre = 0.13 grain", d6 * LIV, F("0.1293"), F("1e-3"))
    truth("C the 6-gros reading is inside the half grain of the decimal (0.13 < 0.5 grain)", abs(d6 * LIV) <= F(1, 2))
    chk("C the decimal against the words, relative: 0.71 per cent",
        dd / lb(ice_w) * 100, F("0.7077"), F("1e-3"))

    x = F("1.109795") * 60 / 78
    chk("C x = 1.109795 x 60 / 78 = 0.853688 (printed 0,85369)", x, F("0.853688"), F("1e-6"))
    truth("C the print 0,85369 is inside its half unit (5e-6) of 0.853688", abs(x - F("0.85369")) <= half("0.85369"))
    c_dec = x / F("7.7070319")
    chk("C c = x / 7.7070319 = 0.110767", c_dec, F("0.110767"), F("1e-6"))
    c_print = F("0.85369") / F("7.7070319")
    chk("C c from the printed 0,85369 / 7,7070319 = 0.110767 (printed 0,110770)", c_print, F("0.110767"), F("2e-6"))
    chk("C printed 0,110770 minus 1.109795 x 60 / (7.7070319 x 78): 2.5e-6", F("0.110770") - c_dec, F("2.5e-6"), F("5e-8"))
    truth("C the print 0,110770 is outside the half unit 5e-7 of the computed 0.110767 (2.5e-6 > 5e-7)",
          abs(F("0.110770") - c_dec) > half("0.110770"))

    c_w = lb(ice_w) * 60 / (lb(mass2) * 78)
    chk("C c from the words of the Traite (ice 5 gros) = 0.109989", c_w, F("0.109989"), F("1e-6"))
    chk("C the memoir prints 0,109985; the words give 0.109989: difference 4.1e-6", c_w - F("0.109985"), F("4.1e-6"), F("5e-8"))
    data_bound = F(1, 2) / ice_w * c_w + F(3, 2) / mass2 * c_w
    chk("C the bound of that c from the grains of the data: 7.7e-6", data_bound, F("7.69e-6"), F("5e-8"))
    truth("C 4.1e-6 is inside that bound 7.7e-6", abs(c_w - F("0.109985")) <= data_bound)
    gap = F("0.110770") - F("0.109985")
    chk("C Traite 0,110770 minus memoir 0,109985 = 7.85e-4", gap, F("0.000785"), F("1e-12"))
    chk("C the same as a share of the Traite value: 0.71 per cent", gap / F("0.110770") * 100, F("0.7087"), F("1e-3"))
    chk("C ratio 0,110770 / 0,109985 = 1.0071373", F("0.110770") / F("0.109985"), F("1.0071373"), F("1e-6"))
    chk("C the bound of the two prints: 5e-7 + 5e-7 = 1e-6 (the gap is 785 times it)", gap / (F("5e-7") + F("5e-7")), 785)
    # the "environ 78 degres" sensitivity: both prints use 78
    sens = c_w * F(1, 2) / 78
    chk("C sensitivity: 78 changed by half a degree moves c by 7.05e-4", sens, F("7.05e-4"), F("1e-6"))
    chk("C that sensitivity as a share of c: 0.64 per cent", sens / c_w * 100, F("0.641"), F("1e-3"))
    # the memoir (1784 print, p. 375) prints the same trial: the same words, the same decimals
    chk("C memoir p. 375: 5 l 15 o 4 g 33 gr + 1 l 4 o 4 g 60 gr + 7 o 1 g 15 gr = 71028 grains (2 gros)",
        gr(5, 15, 4, 33) + gr(1, 4, 4, 60) + gr(0, 7, 1, 15), mass2)
    chk("C memoir p. 375: 17 onces 5 gros 4 grains = 10156 grains = 1 l 1 o 5 g 4 gr", 17 * ONCE + 5 * GROS + 4, ice_w)
    chk("C memoir: 17 onces 6 gros 4 grains = 10228 grains (the decimal 1,109795 agrees with this)", 17 * ONCE + 6 * GROS + 4, ice_6)
    c_diff = c_dec - c_w
    chk("C c from the printed decimal minus c from the words: 7.78e-4", c_diff, F("7.78e-4"), F("1e-6"))
    chk("C that is the gap of the two prints (7.85e-4) less 7e-6 (the two print errors 2.5e-6 and 4.1e-6)",
        gap - c_diff, F("7e-6"), F("1e-6"))
    # unit of the Traite: one livre of ice melted by one livre of water at 60 degrees (80-part scale)
    chk("C 78 : 1.109795 :: 60 : x  gives the same x (a proportion)", F("1.109795") * 60 / 78, x)
    chk("C 60 / 78 = 10 / 13", F(60, 78), F(10, 13))
    chk("C 60 degrees of the 80-part scale are 3/4 of 80", F(60, 80), F(3, 4))
    # the 1789 unit text pp. 77 to 78: heat of 1 livre of water from 0 to 60 degrees
    chk("C the tole is heated to about 78 degrees; 78 - 60 = 18", 78 - 60, 18)


# ---------------------------------------------------------------- D: other numbers of tome 2 pp. 313 to 314 (7.264)
def secD():
    # the extract p. 314: phosphorus melts 100 livres of ice per livre burned, absorbing 1 livre 8 onces of pure air
    chk("D p. 314: 1 livre 8 onces = 24 onces", 16 + 8, 24)
    chk("D p. 314: 100 livres of ice per 1.5 livres of air: 66.67 livres per livre of air",
        F(100) / F(3, 2), F("66.6667"), F("1e-4"))
    pr = gr(66, 10, 5, 24)
    chk("D p. 314: 66 l 10 o 5 g 24 gr = 66.6667 livres (printed 66 livres 10 onces 5 gros 24 grains)",
        lb(pr), F("66.6667"), F("2e-4"))
    chk("D tome 2: the passage on Black (p. 299) and the passage on Wilcke (p. 313) are 14 pages apart", 313 - 299, 14)


def main():
    for s in (secA, secB, secC, secD):
        s()
    if "-v" in __import__("sys").argv:
        for line in OUT:
            print(line)
    print("checks:", N)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
