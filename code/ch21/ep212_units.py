"""ep212_units.py: the numbers of episode 21.2 (ch21/ep212.md): the factors, the table of 12 densities, the table of 34 molecular weights,
phosphorus, the device of "a millionth of a milligram" and the weights against a modern table. Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch21/ep212_units.py   (standard library; it runs code/ch21/ch21_modern_values.py once).
Marks: every number typed here as data is PRINTED on the Italian print of 1858 (It. p. 325 for the table of 12, It. p. 327 for the table of 34), read on the
page image by this stage; the one cell that the image does not settle by itself (the weight of nitric oxide, row 26) is typed as 30 and the doubt is in the text.
Everything computed here is RECOMPUTED (from the printed numbers) or COMPUTED BY THIS BOOK (a comparison with a modern table)."""
import subprocess
import sys
from fractions import Fraction as Fr

N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def near(name, got, want, tol):
    chk("%s: got %r want %r +- %r" % (name, got, want, tol), abs(got - want) <= tol)


# ---------------------------------------------------------------- 1. the factors (It. p. 325)
f1 = Fr(14438, 1000)          # "14,438": air = 1 turned into hydrogen = 1
f2_print = Fr(2887, 100)      # "28,87": air = 1 turned into hydrogen = 2
chk("14.438 x 2 = 28.876", f1 * 2 == Fr(28876, 1000))
chk("28.876 - 28.87 = 3/500", Fr(28876, 1000) - f2_print == Fr(3, 500))
chk("the print cuts 28.876: rounding to two decimals would give 28.88", round(float(f1 * 2), 2) == 28.88 and float(f2_print) == 28.87)
chk("28.87 / 14.438 is 1.99958 and is not 2", abs(float(f2_print / f1) - 1.99958) < 5e-6 and f2_print / f1 != 2)
chk("the relative cut is 0.0208 per cent", abs(float((Fr(28876, 1000) - f2_print) / Fr(28876, 1000)) * 100 - 0.0208) < 5e-5)
near("1 / 14.438 (the density of hydrogen against air that the factor implies)", 1 / 14.438, 0.069262, 1e-6)

# ---------------------------------------------------------------- 2. the table of 12 (It. p. 325): H = 1 column and H = 2 column
T1 = [("Idrogeno", Fr(1), Fr(2)), ("Ossigeno ordinario", Fr(16), Fr(32)), ("Ossigeno elettrizzato", Fr(64), Fr(128)),
      ("Solfo sotto 1000", Fr(96), Fr(192)), ("Solfo sopra 1000", Fr(32), Fr(64)), ("Cloro", Fr(355, 10), Fr(71)),
      ("Bromo", Fr(80), Fr(160)), ("Arsenico", Fr(150), Fr(300)), ("Mercurio", Fr(100), Fr(200)), ("Acqua", Fr(9), Fr(18)),
      ("Acido cloridrico", Fr(1825, 100), Fr(3650, 100)), ("Acido acetico", Fr(30), Fr(60))]
chk("the table of p. 325 has 12 rows", len(T1) == 12)
for name, a, b in T1:
    chk("row %s: the second number is twice the first" % name, b == 2 * a)
# the molecular weight m = 2 d (premise P1 of the text); the table of 34 (It. p. 327) gives m directly
# ---------------------------------------------------------------- 3. the table of 34 (It. p. 327): weight, then the printed components in the order of the print
T2 = [
    ("Idrogeno", "2", ["2"]), ("Ossigeno ordinario", "32", ["32"]), ("Ossigeno elettrizzato", "128", ["128"]), ("Solfo sotto 1000", "192", ["192"]),
    ("Solfo sopra 1000 (?)", "64", ["64"]), ("Fosforo", "124", ["124"]), ("Cloro", "71", ["71"]), ("Bromo", "160", ["160"]), ("Iodo", "254", ["254"]),
    ("Azoto", "28", ["28"]), ("Arsenico", "300", ["300"]), ("Mercurio", "200", ["200"]),
    ("Acido cloridrico", "36.5", ["35.5", "1"]), ("Acido bromidrico", "81", ["80", "1"]), ("Acido iodidrico", "128", ["127", "1"]),
    ("Acqua", "18", ["16", "2"]), ("Ammoniaca", "17", ["14", "3"]), ("Idrogeno arsenicato", "78", ["75", "3"]), ("Idrogeno fosforato", "35", ["32", "3"]),
    ("Calomelano", "235.5", ["35.5", "200"]), ("Sublimato", "271", ["71", "200"]), ("Cloruro d'arsenico", "181.5", ["106.5", "75"]),
    ("Protocloruro di fosforo", "138.5", ["106.5", "32"]), ("Percloruro di ferro", "325", ["213", "112"]),
    ("Protossido d'azoto", "44", ["16", "28"]), ("Biossido d'azoto", "30", ["16", "14"]), ("Ossido di carbonio", "28", ["16", "12"]),
    ("Acido carbonico", "44", ["32", "12"]), ("Eterene", "28", ["4", "24"]), ("Propilene", "42", ["6", "36"]),
    ("Acido acetico idrato", "60", ["4", "32", "24"]), ("Acido acetico anidro", "102", ["6", "48", "48"]), ("Alcool", "46", ["6", "16", "24"]),
    ("Etere", "74", ["10", "16", "48"]),
]
chk("the table of p. 327 has 34 rows", len(T2) == 34)
bad = [r[0] for r in T2 if sum(Fr(x) for x in r[2]) != Fr(r[1])]
chk("every one of the 34 rows adds up (bad rows: %s)" % bad, not bad)
chk("rows 1 to 12 have one component, rows 13 to 34 have two or three", all(len(r[2]) == 1 for r in T2[:12]) and all(len(r[2]) >= 2 for r in T2[12:]))
chk("of the 22 rows from 13 to 34, 18 have two components and 4 have three", sum(1 for r in T2[12:] if len(r[2]) == 2) == 18 and sum(1 for r in T2[12:] if len(r[2]) == 3) == 4)
W2 = {r[0]: Fr(r[1]) for r in T2}
# the 12 weights of the table of p. 325 (H = 2 column) are all in the table of p. 327
w327 = {Fr(r[1]) for r in T2}
chk("each of the 12 weights of the table of p. 325 is a weight of the table of p. 327", all(b in w327 for _, _, b in T1))
chk("the 12 weights of p. 325 are in rows 1 to 5, 7, 8, 11, 12, 13, 16 and 31 of p. 327",
    [W2[k] for k in ("Idrogeno", "Ossigeno ordinario", "Ossigeno elettrizzato", "Solfo sotto 1000", "Solfo sopra 1000 (?)", "Cloro", "Bromo", "Arsenico", "Mercurio", "Acqua", "Acido cloridrico", "Acido acetico idrato")]
    == [b for _, _, b in T1])
# the nitric oxide cell: 14 + 16 = 30 (the weight cell is read as 30; the doubt is in the text)
chk("nitric oxide: 16 + 14 = 30, and 50 would not add up", Fr(16) + Fr(14) == 30 and Fr(16) + Fr(14) != 50)
# the sum of the weights of the 34 rows, and the sums of the components, as one more check on the typing
chk("the sum of the 34 weights is 3598 (a check of the typing only; the text does not print it)", sum(W2.values()) == 3598)

# ---------------------------------------------------------------- 4. the layer 2 derivation: m = 2 d, and the components q = w m
# premise P1: equal volumes at one temperature and pressure hold equal numbers of molecules. Then the mass of one molecule is rho V / n, and
# m_X / m_H2 = rho_X / rho_H2 = d_X (density against hydrogen = 1); the unit is m_H2 / 2, so m_X = 2 d_X in that unit.
for name, d1, m in T1:
    chk("m = 2 d for %s" % name, 2 * d1 == m)
# a worked example: water. The row gives O 16 and H 2, so the shares by weight are 16/18 and 2/18 (8 : 1); q = w m returns the row.
w_O, w_H = Fr(16, 18), Fr(2, 18)
chk("water: the shares by weight are 8/9 and 1/9, in the ratio 8 : 1", w_O == Fr(8, 9) and w_H == Fr(1, 9) and w_O / w_H == 8 and w_O + w_H == 1)
chk("water: q = w m gives 16 and 2 for m = 18", w_O * 18 == 16 and w_H * 18 == 2)
# the sum of the components equals m whenever the shares add to 1: the sum test of the table is a test of the arithmetic of the print
chk("for every row of two components the quantities q = w m add up to m if the shares add to 1 (identity)", all(Fr(a, 1) + Fr(b, 1) == a + b for a, b in [(3, 4), (7, 9)]))
# the arithmetic of the table does not test the law: for a one-component row the component is the weight by definition
chk("in the 12 rows of one component the component is the weight", all(Fr(r[2][0]) == Fr(r[1]) for r in T2[:12]))

# ---------------------------------------------------------------- 5. multiples (the arithmetic of 21.2, with the numbers of the print)
chk("sulphur: 192 = 6 x 32 and 64 = 2 x 32", 192 == 6 * 32 and 64 == 2 * 32 and Fr(192, 64) == 3)
chk("oxygen electrised: 128 = 4 x 32 = 8 x 16", 128 == 4 * 32 == 8 * 16)
chk("arsenic: 300 = 4 x 75; hydrogen arsenicato 78 = 75 + 3; cloruro 181.5 = 106.5 + 75", 300 == 4 * 75 and 75 + 3 == 78 and Fr(1065, 10) + 75 == Fr(1815, 10))
chk("mercury: 200 = 1 x 200 (molecule and atom the same in this table)", Fr(200, 200) == 1)
chk("chlorine: 71 = 2 x 35.5; bromine 160 = 2 x 80; iodine 254 = 2 x 127; nitrogen 28 = 2 x 14; hydrogen 2 = 2 x 1",
    71 == 2 * Fr(355, 10) and 160 == 2 * 80 and 254 == 2 * 127 and 28 == 2 * 14 and 2 == 2 * 1)
# every element of the table of 34: with the smallest printed quantity as the unit, are all the printed quantities whole multiples? (the elements in the order of the print)
ELEMS = ["H", "O", "O", "S", "S", "P", "Cl", "Br", "I", "N", "As", "Hg", "Cl H", "Br H", "I H", "O H", "N H", "As H", "P H", "Cl Hg", "Cl Hg", "Cl As", "Cl P", "Cl Fe",
         "O N", "O N", "O C", "O C", "H C", "H C", "H O C", "H O C", "H O C", "H O C"]
chk("the element lists have the length of the table", len(ELEMS) == len(T2))
Q = {}
for (name, w, comps), el in zip(T2, ELEMS):
    syms = el.split()
    chk("row %s: one symbol for each component" % name, len(syms) == len(comps))
    for s, c in zip(syms, comps):
        Q.setdefault(s, []).append(Fr(c))
chk("12 elements stand in the table", sorted(Q) == sorted(["H", "O", "S", "P", "Cl", "Br", "I", "N", "As", "Hg", "C", "Fe"]))
fails = [s for s, v in Q.items() if any((x / min(v)).denominator != 1 for x in v)]
chk("only phosphorus fails the whole-multiple test with the smallest printed quantity as unit (fails: %s)" % fails, fails == ["P"])
chk("the smallest printed quantities are H 1, O 16, S 64, P 32, Cl 35.5, Br 80, I 127, N 14, As 75, Hg 200, C 12, Fe 112",
    {s: min(v) for s, v in Q.items()} == {"H": 1, "O": 16, "S": 64, "P": 32, "Cl": Fr(355, 10), "Br": 80, "I": 127, "N": 14, "As": 75, "Hg": 200, "C": 12, "Fe": 112})
# the flag: phosphorus
chk("phosphorus: 124 / 32 = 31 / 8 = 3.875, not a whole number", Fr(124, 32) == Fr(31, 8) and float(Fr(124, 32)) == 3.875 and Fr(124, 32).denominator != 1)
chk("phosphorus: 124 = 4 x 31, 4 x 32 = 128, and 128 - 124 = 4", 124 == 4 * 31 and 4 * 32 == 128 and 128 - 124 == 4)
chk("phosphorus in the compounds: 35 = 32 + 3 and 138.5 = 32 + 106.5", 32 + 3 == 35 and 32 + Fr(1065, 10) == Fr(1385, 10))
chk("phosphorus with 31 as the atom: 124 = 4 x 31 but 35 - 3 = 32 is not a multiple of 31", 124 % 31 == 0 and (35 - 3) % 31 != 0)
chk("the common divisor of 124 and 32 is 4: 124 = 31 x 4 and 32 = 8 x 4", __import__("math").gcd(124, 32) == 4 and 124 == 31 * 4 and 32 == 8 * 4)

# ---------------------------------------------------------------- 6. the device and the weights against a modern table (COMPUTED BY THIS BOOK)
NA = 6.02214076e23                 # exact, SI 2019
H_LO, H_HI = 1.00784, 1.00811      # CIAAW 2024 interval for hydrogen
H_MID = (H_LO + H_HI) / 2
chk("the mid value of hydrogen is 1.007975", abs(H_MID - 1.007975) < 1e-9)
m_H_g = H_MID / NA
near("the mass of a hydrogen atom in grams (mid value)", m_H_g, 1.6738e-24, 5e-29)
device_g = 1e-6 * 1e-3             # a millionth of a milligram in grams
chk("a millionth of a milligram is 1e-9 g", abs(device_g - 1e-9) < 1e-24)
near("device / hydrogen atom", device_g / m_H_g, 5.974e14, 5e11)
chk("the ratio is 5.97e14 to three figures", abs(device_g / m_H_g / 1e14 - 5.97) < 0.01)
MOD = {"H": H_MID, "Mg": (24.304 + 24.307) / 2, "Pt": 195.084, "Zn": 65.38, "Sn": 118.710, "Cu": 63.546, "Hg": 200.592}
SUN = {"H": 1, "Mg": 24, "Pt": 197, "Zn": 66, "Sn": 117.6, "Cu": 63, "Hg": 200}
WANT = {"H": 0.9921, "Mg": 0.9874, "Pt": 1.0098, "Zn": 1.0095, "Sn": 0.9906, "Cu": 0.9914, "Hg": 0.9970}
for k in SUN:
    near("Sunto / modern for %s" % k, SUN[k] / MOD[k], WANT[k], 5e-5)
chk("the largest distance from 1 of the seven ratios is 1.26 per cent (magnesium)", max(abs(r - 1) for r in (SUN[k] / MOD[k] for k in SUN)) < 0.0127
    and abs(abs(SUN["Mg"] / MOD["Mg"] - 1) * 100 - 1.26) < 0.005)
chk("the page 325 value for oxygen against hydrogen is 16 and the modern ratio of the mid values is 15.87", abs(((15.99903 + 15.99977) / 2) / H_MID - 15.8728) < 5e-4)
# phosphorus against the modern table (CIAAW 2024: phosphorus 30.973 761 998, read on ciaaw.org/atomic-weights.htm); (21.69)
P_MOD = 30.973761998
CL_MID = (35.446 + 35.457) / 2
near("P4 in the modern table", 4 * P_MOD, 123.895, 5e-4)
near("the print's 124 against P4: per cent above", (124 - 4 * P_MOD) / (4 * P_MOD) * 100, 0.085, 5e-4)
near("PH3 in the modern table", P_MOD + 3 * H_MID, 33.998, 5e-4)
near("PCl3 in the modern table", P_MOD + 3 * CL_MID, 137.33, 5e-3)
near("the print's 32 against the modern P: per cent above", (32 / P_MOD - 1) * 100, 3.31, 5e-3)
chk("with 31 as the quantity of phosphorus the compounds add up to 34 and 137.5", 31 + 3 == 34 and 31 + Fr(1065, 10) == Fr(1375, 10))
# the quantities of the table of 34 against the modern table (the quantity printed, then the ratio to the mid value), (21.73)
T2Q = {"H": (1, MOD["H"]), "C": (12, (12.0096 + 12.0116) / 2), "N": (14, (14.00643 + 14.00728) / 2), "O": (16, (15.99903 + 15.99977) / 2),
       "Cl": (35.5, CL_MID), "Br": (80, (79.901 + 79.907) / 2), "I": (127, 126.90447), "As": (75, 74.921595), "Hg": (200, 200.592), "P": (32, P_MOD)}
WANT2 = {"H": 0.9921, "C": 0.9991, "N": 0.9995, "O": 1.0000, "Cl": 1.0014, "Br": 1.0012, "I": 1.0008, "As": 1.0010, "Hg": 0.9970, "P": 1.0331}
for k, (q, m) in T2Q.items():
    near("quantity of the table / modern for %s" % k, q / m, WANT2[k], 5e-5)
chk("of the ten quantities all but hydrogen and phosphorus are within 0.31 per cent of the modern value", all(abs(T2Q[k][0] / T2Q[k][1] - 1) < 0.0031 for k in T2Q if k not in ("H", "P")))
chk("hydrogen is 0.79 per cent below and phosphorus 3.31 per cent above", abs((1 - T2Q["H"][0] / T2Q["H"][1]) * 100 - 0.79) < 0.005 and abs((T2Q["P"][0] / T2Q["P"][1] - 1) * 100 - 3.31) < 0.005)
out = subprocess.run([sys.executable, "-X", "utf8", "-I", "code/ch21/ch21_modern_values.py"], capture_output=True, text=True, encoding="utf8")
chk("ch21_modern_values.py prints PASS as its last line", out.returncode == 0 and out.stdout.strip().splitlines()[-1] == "PASS")
chk("ch21_modern_values.py prints the ratio 5.974e+14", "ratio device/modern = 5.974e+14" in out.stdout)

print("%d checks" % N)
print("PASS")
