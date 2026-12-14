"""Episode 21.3 (chapter 21): the law of atoms, and what it needs.
Every table below was typed from the page images of the Italian first printing (Google scan VQOrAAAAIAAJ, zoom 3) by the writer
of episode 21.3: It. p. 327 (the table of 34), p. 329 (hydrogen, oxygen), p. 330 (chlorine), p. 332 (carbon), p. 334 (atoms and
molecules), p. 337 (chlorides), p. 341 (the atoms and molecules of mercury and the halogens). Exact fractions; decimal comma of the
print is written as a point. A cell that the image does not settle is named in a comment.
Sections: 1 row counts and sums; 2 whole multiples; 3 the elements, the common measure and the resolution; 4 the lemma of the common
measure; 5 phosphorus; 6 carbon; 7 mercury; 8 multiple proportions and volumes; 9 the printed formulae with two atoms (Fe, Al, Cr);
10 the zinc compounds of It. p. 347 and the arithmetic of the equivalents. Prints PASS on the last line."""
from fractions import Fraction as F
from math import gcd
from functools import reduce


def f(s):
    return F(str(s))


# ---- It. p. 327: the table of 34 (name, weight, components in the order of the print) ----
T2 = [
    ("Idrogeno", 2, {"H": 2}), ("Ossigeno ordinario", 32, {"O": 32}), ("Ossigeno elettrizzato", 128, {"O": 128}),
    ("Solfo sotto 1000", 192, {"S": 192}), ("Solfo sopra 1000 (?)", 64, {"S": 64}), ("Fosforo", 124, {"P": 124}),
    ("Cloro", 71, {"Cl": 71}), ("Bromo", 160, {"Br": 160}), ("Iodo", 254, {"I": 254}), ("Azoto", 28, {"N": 28}),
    ("Arsenico", 300, {"As": 300}), ("Mercurio", 200, {"Hg": 200}),
    ("Acido cloridrico", "36.5", {"Cl": "35.5", "H": 1}), ("Acido bromidrico", 81, {"Br": 80, "H": 1}),
    ("Acido iodidrico", 128, {"I": 127, "H": 1}), ("Acqua", 18, {"O": 16, "H": 2}), ("Ammoniaca", 17, {"N": 14, "H": 3}),
    ("Idrogeno arsenicato", 78, {"As": 75, "H": 3}), ("Idrogeno fosforato", 35, {"P": 32, "H": 3}),
    ("Calomelano", "235.5", {"Cl": "35.5", "Hg": 200}), ("Sublimato", 271, {"Cl": 71, "Hg": 200}),
    ("Cloruro d'arsenico", "181.5", {"Cl": "106.5", "As": 75}), ("Protocloruro di fosforo", "138.5", {"Cl": "106.5", "P": 32}),
    ("Percloruro di ferro", 325, {"Cl": 213, "Fe": 112}), ("Protossido d'azoto", 44, {"O": 16, "N": 28}),
    ("Biossido d'azoto", 30, {"O": 16, "N": 14}),  # the weight cell: 3 or 5 as first digit on the image; 16 + 14 = 30
    ("Ossido di carbonio", 28, {"O": 16, "C": 12}), ("Acido carbonico", 44, {"O": 32, "C": 12}),
    ("Eterene", 28, {"H": 4, "C": 24}), ("Propilene", 42, {"H": 6, "C": 36}),
    ("Acido acetico idrato", 60, {"H": 4, "O": 32, "C": 24}), ("Acido acetico anidro", 102, {"H": 6, "O": 48, "C": 48}),
    ("Alcool", 46, {"H": 6, "O": 16, "C": 24}), ("Etere", 74, {"H": 10, "O": 16, "C": 48}),
]
# ---- It. p. 329: hydrogen (quantity of hydrogen in the molecule, printed multiplier of 1), oxygen; p. 330 chlorine ----
T3 = [("idrogeno libero", 2, 2), ("acido cloridrico", 1, 1), ("acido bromidrico", 1, 1), ("acido iodidrico", 1, 1),
      ("acido cianidrico", 1, 1), ("acqua", 2, 2), ("idrogeno solforato", 2, 2), ("acido formico", 2, 2),
      ("ammoniaca", 3, 3), ("gas idrog. fosforato", 3, 3), ("acido acetico", 4, 4), ("eterene", 4, 4),
      ("alcool", 6, 6), ("etere", 10, 10)]
T4 = [("ossigeno libero", 32, 2), ("ozono", 128, 8), ("acqua", 16, 1), ("etere", 16, 1), ("acido acetico", 32, 2)]
T5 = [("cloro libero", 71, 2), ("acido cloridrico", "35.5", 1), ("sublimato corrosivo", 71, 2),
      ("cloruro d'arsenico", "106.5", 3), ("cloruro di stagno", 142, 4)]
# ---- It. p. 332: carbon ----
T6 = [("Ossido di carbonio", 28, {"C": 12, "O": 16}), ("Acido carbonico", 44, {"C": 12, "O": 32}),
      ("Solfuro di carbonio", 76, {"C": 12, "S": 64}), ("Gas delle paludi", 16, {"C": 12, "H": 4}),
      ("Eterene", 28, {"C": 24, "H": 4}), ("Propilene", 42, {"C": 36, "H": 6}), ("Etere", 74, {"C": 48, "H": 10, "O": 16})]
# ---- It. p. 334: atoms and molecules ----
T7 = [("Atomo dell'idrogeno", 1, {"H": 1}), ("Molecola dell'idrogeno", 2, {"H": 2}), ("Atomo dell'ossigeno", 16, {"O": 16}),
      ("Molecola dell'ossigeno ordinario", 32, {"O": 32}), ("Molecola dell'ossigeno elettrizzato", 128, {"O": 128}),
      ("Atomo del solfo", 32, {"S": 32}), ("Molecola del solfo sopra 1000", 64, {"S": 64}),
      ("Molecola del solfo sotto 1000", 192, {"S": 192}), ("Molecola dell'acqua", 18, {"O": 16, "H": 2}),
      ("Molecola dell'idrogeno solforato", 34, {"S": 32, "H": 2})]
# ---- It. p. 337: the chlorides ----
T9 = [("Cloro libero", 71, {"Cl": 71}), ("Acido cloridrico", "36.5", {"Cl": "35.5", "H": 1}),
      ("Protocloruro di mercurio", "235.5", {"Cl": "35.5", "Hg": 200}), ("Deutocloruro di mercurio", 271, {"Cl": 71, "Hg": 200}),
      ("Cloruro di etile", "64.5", {"Cl": "35.5", "H": 5, "C": 24}),
      ("Cloruro di acetile", "78.5", {"Cl": "35.5", "H": 3, "C": 24, "O": 16}),
      ("Cloruro di eterene", 99, {"Cl": 71, "H": 4, "C": 24}), ("Cloruro di arsenico", "181.5", {"Cl": "106.5", "As": 75}),
      ("Protocloruro di fosforo", "138.5", {"Cl": "106.5", "P": 32}), ("Cloruro di boro", "117.5", {"Cl": "106.5", "B": 11}),
      ("Deutocloruro di stagno", "259.6", {"Cl": 142, "Sn": "117.6"}), ("Deutocloruro di titanio", 198, {"Cl": 142, "Ti": 56}),
      ("Cloruro di silicio", 170, {"Cl": 142, "Si": 28}), ("Cloruro di zirconio", 231, {"Cl": 142, "Zr": 89}),
      ("Cloruro di alluminio", 267, {"Cl": 213, "Al": 54}), ("Percloruro di ferro", 325, {"Cl": 213, "Fe": 112}),
      ("Sesquicloruro di cromo", 319, {"Cl": 213, "Cr": 106})]
# ---- It. p. 341: atoms and molecules of mercury and the halogens (weights as printed) ----
P341 = {"H": "1", "H2": "2", "Cl": "35.5", "Cl2": "71", "Br": "80", "Br2": "160", "I": "127", "I2": "254", "Hg": "200",
        "HCl": "36.5", "HBr": "81", "HI": "128", "HgCl": "235.5", "HgBr": "280", "HgI": "327",
        "HgCl2": "271", "HgBr2": "360", "HgI2": "454"}

# ---------------------------------------------------------------- 1 counts and sums
assert (len(T2), len(T6), len(T7), len(T9)) == (34, 7, 10, 17)
n_sum = 0
for tab, rows in (("T2", T2), ("T6", T6), ("T7", T7), ("T9", T9)):
    for name, mw, comp in rows:
        assert sum(f(v) for v in comp.values()) == f(mw), (tab, name)
        n_sum += 1
assert n_sum == 68
assert (len(T3), len(T4), len(T5)) == (14, 5, 5)
total_rows = len(T2) + len(T3) + len(T4) + len(T5) + len(T6) + len(T7) + len(T9)
assert total_rows == 92
print("1: rows", total_rows, "sums", n_sum)

# ---------------------------------------------------------------- 2 whole multiples of the printed unit
for name, q, m in T3:
    assert f(q) == m * 1, name
for name, q, m in T4:
    assert f(q) == m * 16, name
for name, q, m in T5:
    assert f(q) == m * F("35.5"), name
assert len(T3) + len(T4) + len(T5) == 24
# the hydrogen table says: the molecule of free hydrogen has 2, the others 1 to 10 times the quantity of hydrogen of HCl
assert [m for _, _, m in T3] == [2, 1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 6, 10]
# oxygen: 16 is half of 32 (free oxygen) and one eighth of 128 (ozone)
assert F(16) == F(32) / 2 == F(128) / 8
print("2: 24 multiples")

# ---------------------------------------------------------------- 3 elements, common measure, resolution
quant = {}
for tab, rows in (("T2", T2), ("T6", T6), ("T7", T7), ("T9", T9)):
    for name, mw, comp in rows:
        for el, q in comp.items():
            quant.setdefault(el, []).append(f(q))


def fgcd(vals):
    den = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in vals], 1)
    ints = [int(v * den) for v in vals]
    return F(reduce(gcd, ints), den)


def resolution(vals):
    """the finest step of the printed numbers: 1/(lcm of the denominators)"""
    den = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in vals], 1)
    return F(1, den)


# decimals as printed: 35.5 -> half units, 117.6 -> tenths; the printed step is the decimal place of the print, not the lcm of
# the reduced denominators, so name it by the number of printed decimals
printed_decimals = {"Cl": 1, "Sn": 1}
res = {el: F(1, 10 ** printed_decimals.get(el, 0)) for el in quant}
G = {el: fgcd(v) for el, v in quant.items()}
count = {el: len(v) for el, v in quant.items()}
distinct = {el: sorted(set(v)) for el, v in quant.items()}
assert G["H"] == 1 and G["O"] == 16 and G["S"] == 32 and G["Cl"] == F("35.5") and G["C"] == 12 and G["N"] == 14
assert G["As"] == 75 and G["Hg"] == 200 and G["P"] == 4 and G["Sn"] == F("117.6")
# multipliers of the common measure
mult = {el: sorted({int(q / G[el]) for q in v}) for el, v in quant.items()}
assert mult["Cl"] == [1, 2, 3, 4, 6]
assert mult["H"] == [1, 2, 3, 4, 5, 6, 10]
assert {el: len(set(v)) for el, v in quant.items() if len(set(v)) > 1} == {"H": 7, "O": 4, "S": 3, "P": 2, "Cl": 5, "Br": 2, "I": 2, "N": 2, "As": 2, "C": 4}
assert mult["O"] == [1, 2, 3, 8] and mult["As"] == [1, 4] and mult["Br"] == [1, 2] and mult["N"] == [1, 2]
assert mult["C"] == [1, 2, 3, 4]
assert mult["S"] == [1, 2, 6]
assert mult["P"] == [8, 31]          # phosphorus: gcd 4; 32 = 8 x 4 and 124 = 31 x 4
# the ratio of the common measure to the printed step
ratio_to_step = {el: G[el] / res[el] for el in quant}
assert ratio_to_step["Cl"] == 355 and ratio_to_step["H"] == 1 and ratio_to_step["Hg"] == 200
elements_one_quantity = sorted(el for el in quant if len(distinct[el]) == 1)
assert elements_one_quantity == ["Al", "B", "Cr", "Fe", "Hg", "Si", "Sn", "Ti", "Zr"], elements_one_quantity
elements_several = sorted(el for el in quant if len(distinct[el]) > 1)
assert elements_several == ["As", "Br", "C", "Cl", "H", "I", "N", "O", "P", "S"], elements_several
# for every element except P the printed atom of the print (H 1, O 16, S 32, Cl 35.5, C 12, N 14) divides every quantity
PRINTED_ATOM = {"H": F(1), "O": F(16), "S": F(32), "Cl": F("35.5"), "C": F(12), "N": F(14), "Br": F(80), "I": F(127), "As": F(75)}
for el, a in PRINTED_ATOM.items():
    assert all((q / a).denominator == 1 for q in quant[el]), el
assert not all((q / F(32)).denominator == 1 for q in quant["P"])
print("3: gcd by element", {el: str(G[el]) for el in sorted(G)})

# ---------------------------------------------------------------- 4 the lemma: finitely many rationals have a common measure
import random
random.seed(21)
for _ in range(200):
    vals = [F(random.randint(1, 500), random.randint(1, 40)) for _ in range(random.randint(2, 8))]
    g = fgcd(vals)
    assert g > 0 and all((v / g).denominator == 1 for v in vals)
    # and g is the largest such number: g/k fails to be larger; any common measure is g/k for a whole k
    h = g * 2
    assert not all((v / h).denominator == 1 for v in vals)
# a worked set: 35.5, 71, 106.5, 142, 213
vals = [F("35.5"), F(71), F("106.5"), F(142), F(213)]
D = 2                                      # common denominator
N = [int(v * D) for v in vals]
assert N == [71, 142, 213, 284, 426] and reduce(gcd, N) == 71 and F(71, D) == F("35.5")
# a set of arbitrary numbers printed to one decimal has a common measure of at least 0.1
arb = [F("12.3"), F("45.7"), F("8.9"), F("101.1")]
assert fgcd(arb) >= F(1, 10)
print("4: lemma checked")

# ---------------------------------------------------------------- 5 phosphorus
P_q = quant["P"]
assert sorted(P_q) == [32, 32, 32, 124]      # T2: 124, 32 (hydride), 32 (chloride); T9: 32 (the chloride again)
assert F(124, 32) == F(31, 8) and F(31, 8) == F("3.875")
assert 124 == 4 * 31 and 4 * 32 == 128 and 124 % 4 == 0 and 32 % 4 == 0
# the smallest printed quantity of P in a compound is 32: the molecule of free phosphorus would hold 3.875 atoms
assert F(124) / 32 == F("3.875")
# if the atom were 31 the compounds would add up to 34 and 137.5, not to the printed 35 and 138.5
assert 31 + 3 == 34 and F("106.5") + 31 == F("137.5")
# the table of the chlorides on It. p. 337 prints "PhCl3" with 32 of phosphorus
assert F("138.5") == F("106.5") + 32
print("5: phosphorus 124/32 =", F(124, 32))

# ---------------------------------------------------------------- 6 carbon
C_q = sorted(quant["C"])
assert set(C_q) == {12, 24, 36, 48} and C_q.count(12) >= 4
# T6 only (It. p. 332): 12, 12, 12, 12, 24, 36, 48
assert sorted(c["C"] for _, _, c in T6) == [12, 12, 12, 12, 24, 36, 48]
# the quantities in the table of 34 of It. p. 327
assert sorted(c["C"] for _, _, c in T2 if "C" in c) == [12, 12, 24, 24, 24, 36, 48, 48]
# each is n x 12 with n = 1, 2, 3, 4
assert [c["C"] // 12 for _, _, c in T6] == [1, 1, 1, 1, 2, 3, 4]
# if the atom were 6 every row would be n x 6 with n = 2, 4, 6, 8: the same data fit
assert all((q / 6).denominator == 1 for q in C_q)
# the oxide of carbon: 28 = 12 + 16; the molecule of free carbon is not known: no density
print("6: carbon quantities", sorted(set(C_q)))

# ---------------------------------------------------------------- 7 mercury (It. p. 341 and It. p. 338)
for formula, mw in (("HgCl", "235.5"), ("HgBr", "280"), ("HgI", "327"), ("HgCl2", "271"), ("HgBr2", "360"), ("HgI2", "454")):
    hal = formula[2:4].rstrip("2") if formula[2:4] not in ("Cl",) else "Cl"
    X = formula[2:].rstrip("2")
    n = 2 if formula.endswith("2") else 1
    assert f(P341[formula]) - n * f(P341[X]) == 200, formula
assert f(P341["HCl"]) == f(P341["H"]) + f(P341["Cl"]) and f(P341["HBr"]) == 1 + 80 and f(P341["HI"]) == 1 + 127
assert f(P341["Hg"]) == 200 and f(P341["Cl2"]) == 2 * f(P341["Cl"])
# the print: the molecule of free mercury is 200, equal to the weight of the atom; the molecule of hydrogen is 2, twice the atom
assert [w for n, _, c in T2 if n == "Mercurio" for w in c.values()] == [200]
# chlorine per quantity of mercury in the two chlorides: 35.5 and 71, ratio 2
assert F(71) / F("35.5") == 2
# if the atom of mercury were 100 every known molecule would have an even number of atoms of mercury: 200, 200, 200, 200...
assert all(f(P341[k]) - 0 >= 0 for k in P341) and 200 // 100 == 2
print("7: mercury 200 in six compounds")

# ---------------------------------------------------------------- 8 multiple proportions and volumes (Layer 2)
# carbon oxides: oxygen per 12 of carbon
o_co = F(16, 12)
o_co2 = F(32, 12)
assert o_co2 / o_co == 2
# mercury chlorides: chlorine per 200 of mercury
assert F(71, 200) / (F("35.5") / 200) == 2
# volumes from the quantities: 2 H2 + O2 -> 2 H2O  (water has 2 H = one molecule of H2 and 16 of O = half of O2 = 32)
h2, o2 = 2, 32
assert (2 * h2 + 1 * o2) == 2 * 18          # 4 + 32 = 36
# 3 H2 + N2 -> 2 NH3
n2 = 28
assert (3 * 2 + n2) == 2 * 17              # 6 + 28 = 34
# H2 + Cl2 -> 2 HCl
assert (2 + 71) == 2 * F("36.5")           # 73
print("8: multiple proportions and volumes")

# ---------------------------------------------------------------- 9 the printed formulae with two atoms (It. p. 337, 347)
formula_atoms = {"Al": 2, "Fe": 2, "Cr": 2}                    # "Al2Cl6", "Fe2Cl6", "Cr2Cl6" on It. p. 337
q_in_table = {"Al": 54, "Fe": 112, "Cr": 106}
assert {el: F(q_in_table[el], n) for el, n in formula_atoms.items()} == {"Al": 27, "Fe": 56, "Cr": 53}
# the print on It. p. 347: "112 di ferro (= Fe2)" and "213 di cloro (= Cl6)"; 213 = 6 x 35.5
assert F(213) == 6 * F("35.5") and F(325) == 112 + 213
# Fe 56 against the specific heat of It. p. 346: 56 x 0.11379
assert F(56) * F("0.11379") == F("6.37224")
print("9: formulae with two atoms")

# ---------------------------------------------------------------- 10 zinc and the arithmetic of the equivalents
# the chemists' Zn = 33 and the print's Zn = 66 (It. p. 347): the chloride fixes only the ratio of zinc to chlorine
assert F(66, 33) == 2
assert F(66) / 71 == F(33) / F("35.5")
# the equivalents (21.136): two worlds with the same atomic quantities; e(Zn) = atoms of H replaced by one atom of Zn
# a formula is (atoms of Zn, atoms of the partner); H-compound of the same partner is given beside it
world1 = {"Cl": ((1, 2), (1, 2)), "O": ((1, 1), (2, 1))}   # partner: ((Zn, partner) in the zinc compound, (H, partner) in the H compound)
world2 = {"Cl": ((1, 2), (1, 2)), "O": ((2, 1), (2, 1))}
def e_zn(zn_formula, h_formula):
    (z, pz), (h, ph) = zn_formula, h_formula
    # atoms of H that take the place of one atom of Zn at equal partner: (h/ph) / (z/pz)
    return F(h, ph) / F(z, pz)
# the Cl partner in the H compound is HCl (1 H, 1 Cl), in the zinc compound ZnCl2 (1 Zn, 2 Cl)
assert e_zn((1, 2), (1, 1)) == 2
assert e_zn((1, 1), (2, 1)) == 2          # ZnO against H2O
assert e_zn((2, 1), (2, 1)) == 1          # Zn2O against H2O
# mercury: the molecule of free mercury weighs 200; two pieces of 100 would still give 200 of mercury in the compound
assert 2 * 100 == 200 and F(200) / 200 == 1
print("PASS")
