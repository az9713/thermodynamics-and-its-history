"""Episode 21.4 (chapter 21): what the heat adds to the weight of mercury.
Every table below is typed by the writer of episode 21.4 from the page images of the Italian first printing (Google scan
VQOrAAAAIAAJ, zoom 3) It. pp. 339, 342, 343, 344, 345, 346; the decimal comma of the print is written as a point and every value is
an exact fraction (a string through Fraction). A cell the image does not settle is named in a comment and settled by the arithmetic
of its row. The product of the print is p x c (weight times specific heat); the per-atom number is p x c / n.
Sections: 1 data; 2 the products p x c against the print; 3 the per-atom numbers against the print; 4 the 37 products and their spread;
5 mercury, bromine, iodine, and the test of 100 against 200; 6 copper (the integer 6 and the composition by 100);
7 the chlorides MCl or M2Cl2 (the doubling); 8 the table of 1819 against the Sunto; 9 the limit 3R in calories; 10 the date.
Prints PASS on the last line."""
from fractions import Fraction as F
from datetime import date


def f(s):
    return F(str(s))


# (label, p, c, product as printed, n, per atom as printed); None where the print has no cell
ELEM = [  # p. 339 and p. 344 (Br, I, Hg, Cu, K, Na, Ag), p. 345 (Au), p. 346 (Zn, Pb, Fe, Mn, Sn, Pt)
    ("Br", "80", "0.08432", "6.74560"), ("I", "127", "0.05412", "6.87324"), ("Hg", "200", "0.03241", "6.48200"),
    ("Cu", "63", "0.09515", "6"),            # printed as the integer 6 on pp. 342, 344, 346
    ("K", "39", "0.169556", "6.612684"), ("Na", "23", "0.2934", "6.7482"), ("Ag", "108", "0.05701", "6.15708"),
    ("Au", "196.32", "0.03244", "6.3696208"),  # p. 345
    ("Zn", "66", "0.09555", "6.30630"), ("Pb", "207", "0.0314", "6.4998"), ("Fe", "56", "0.11379", "6.37224"),
    ("Mn", "55", "0.1181", "6.4955"), ("Sn", "117.6", "0.05623", "6.612648"), ("Pt", "197", "0.03243", "6.38871"),
]
COMP = [  # label, p printed, c, product printed, n, per atom printed
    ("HgCl", "235.5", "0.05205", "12.257745", 2, "6.128872"),      # p. 339
    ("HgI", "327", "0.03949", "12.91323", 2, "6.45661"),           # p. 339; the image reads 12.91523 or 12.91323: the row and the half 6.45661 give ...323
    ("HgCl2", "271", "0.06889", "18.66919", 3, "6.22306"),         # p. 339 and p. 346; the last glyph of 6.22306 is blurred: 18.66919/3
    ("HgI2", "454", "0.04197", "19.05438", 3, "6.35146"),
    ("CuCl", "98.5", "0.13827", "13.619595", 2, "6.809797"),       # p. 343
    ("CuI", "190", "0.06869", "14.0511", 2, "7.0255"),             # p. 343
    ("KCl", "74.5", "0.17295", "12.884775", 2, "6.442387"), ("NaCl", "58.5", "0.21401", "12.519585", 2, "6.259792"),
    ("AgCl", "143.5", "0.09109", "13.071415", 2, "6.535707"), ("KBr", "119", "0.11321", "13.47318", 2, "6.73659"),
    ("NaBr", "10", "0.13842", "14.25726", 2, "7.12863"),           # p. 344: the weight is printed 10
    ("AgBr", "188", "0.07391", "13.89508", 2, "6.94754"), ("KI", "166", "0.08191", "13.59706", 2, "6.79853"),
    ("NaI", "150", "0.08684", "13.0260", 2, "6.5130"), ("AgI", "235", "0.06159", "14.47365", 2, "7.23682"),
    ("ZnCl2", "134", "0.13618", "18.65666", 3, "6.21888"),         # p. 346: the weight is printed 134
    ("SnCl2", "188.6", "0.10161", "19.163646", 3, "6.387882"), ("MnCl2", "126", "0.14255", "17.96130", 3, "5.98710"),
    ("PbCl2", "278", "0.06641", "18.46198", 3, "6.15399"), ("MgCl2", "95", "0.1946", "18.4870", 3, "6.1623"),
    ("CaCl2", "111", "0.1642", "18.2262", 3, "6.0754"), ("BaCl2", "208", "0.08957", "18.63056", 3, "6.21018"),
    ("PbI2", "461", "0.04267", "19.67087", 3, "6.55695"),
]
assert (len(ELEM), len(COMP)) == (14, 23)

# ---------------------------------------------------------------- 2 the products against the print
flags = {}
for lab, p, c, pr in ELEM:
    if f(p) * f(c) != f(pr):
        flags[lab] = (f(p) * f(c), f(pr))
for lab, p, c, pr, n, pa in COMP:
    if f(p) * f(c) != f(pr):
        flags[lab] = (f(p) * f(c), f(pr))
assert sorted(flags) == ["Au", "Cu", "CuI", "HgCl", "KBr", "NaBr", "ZnCl2"], sorted(flags)
assert flags["HgCl"] == (f("12.257775"), f("12.257745"))
assert flags["CuI"] == (f("13.0511"), f("14.0511"))
assert flags["KBr"] == (f("13.47199"), f("13.47318"))
assert flags["Au"] == (f("6.3686208"), f("6.3696208"))
assert flags["Cu"] == (f("5.99445"), F(6))
assert flags["ZnCl2"] == (f("134") * f("0.13618"), f("18.65666")) and f("134") * f("0.13618") == f("18.24812")
assert flags["NaBr"] == (f("10") * f("0.13842"), f("14.25726")) and f("1.3842") == f("10") * f("0.13842")
# the weights printed wrongly: the sum of the components and the product agree on the other number
assert f("103") * f("0.13842") == f("14.25726") and 23 + 80 == 103
assert f("137") * f("0.13618") == f("18.65666") and 66 + 71 == 137
assert f("190") * f("0.06869") == f("13.0511")
print("2: flags", sorted(flags))

# ---------------------------------------------------------------- 3 the per-atom numbers against the print
def trunc_ok(a, b, digits):      # a/b agrees with the printed per-atom number to its printed digits (the print truncates or rounds)
    return abs(a - b) < F(1, 10 ** digits)


for lab, p, c, pr, n, pa in COMP:
    dec = len(pa.split(".")[1])
    assert trunc_ok(f(pr) / n, f(pa), dec), lab           # the print divides its own printed product
bad_pa = {lab: (f(p) * f(c) / n, f(pa)) for lab, p, c, pr, n, pa in COMP if not trunc_ok(f(p) * f(c) / n, f(pa), len(pa.split(".")[1]))}
assert sorted(bad_pa) == ["CuI", "HgCl", "KBr", "NaBr", "ZnCl2"] or sorted(bad_pa) == ["CuI", "KBr", "NaBr", "ZnCl2"], sorted(bad_pa)
assert round(float(bad_pa["CuI"][0]), 5) == 6.52555 and f("7.0255") == bad_pa["CuI"][1]
print("3: per-atom printed numbers follow the printed products; against p x c / n these differ:", sorted(bad_pa))

# ---------------------------------------------------------------- 4 the 37 products and their spread
vals = {}
for lab, p, c, pr in ELEM:
    vals[lab] = f(p) * f(c) if lab == "Cu" else f(pr)        # copper: the exact product 5.99445, not the integer 6
for lab, p, c, pr, n, pa in COMP:
    vals[lab + "(c)"] = f(pa)                                 # compounds: the per-atom number as printed
assert len(vals) == 37
lo = min(vals, key=vals.get)
hi = max(vals, key=vals.get)
assert (lo, hi) == ("MnCl2(c)", "AgI(c)")
assert vals[lo] == f("5.9871") and vals[hi] == f("7.23682")
ratio = vals[hi] / vals[lo]
assert abs(float(ratio) - 1.2087) < 5e-5, float(ratio)
el = {k: v for k, v in vals.items() if not k.endswith("(c)")}
assert len(el) == 14 and min(el, key=el.get) == "Cu" and max(el, key=el.get) == "I"
assert el["Cu"] == f("5.99445") and el["I"] == f("6.87324")
assert abs(float(el["I"] / el["Cu"]) - 1.1466) < 5e-5
assert abs(float(vals[hi] / vals[lo] - 1) - 0.2087) < 5e-5
nine = [f(pa) for lab, p, c, pr, n, pa in COMP if lab in ("KCl", "NaCl", "AgCl", "KBr", "NaBr", "AgBr", "KI", "NaI", "AgI")]
assert len(nine) == 9 and min(nine) == f("6.259792") and max(nine) == f("7.23682")
assert abs(float(max(nine) / min(nine)) - 1.1561) < 5e-5
# potassium: the combining weight 39 against 78 and 19.5 (21.189)
assert round(float(78 * f("0.169556")), 4) == 13.2254 and round(float(f("19.5") * f("0.169556")), 4) == 3.3063
# the compounds of mercury against the free body (21.187): per atom as printed over 6.482
r = [float(f(pa) / hg_) for hg_, pa in ((f("6.482"), "6.128872"), (f("6.482"), "6.45661"), (f("6.482"), "6.22306"), (f("6.482"), "6.35146"))]
assert [round(x * 100, 1) for x in r] == [94.6, 99.6, 96.0, 98.0], [round(x * 100, 1) for x in r]
assert abs((1 - 6.128872 / 6.482) * 100 - 5.45) < 0.005
# the compounds of copper against the free body (21.188)
cu = f("5.99445")
assert [round(float(x / cu) * 100 - 100, 1) for x in (f("6.809797"), f("6.52555"), f("7.0255"))] == [13.6, 8.9, 17.2]
print("4: 37 products", float(vals[lo]), float(vals[hi]), float(ratio), "elements alone", float(el["I"] / el["Cu"]))

# ---------------------------------------------------------------- 5 mercury, bromine, iodine; 100 against 200
hg, br, i_ = f("6.482"), f("6.7456"), f("6.87324")
assert f("200") * f("0.03241") == hg and f("80") * f("0.08432") == br and f("127") * f("0.05412") == i_
assert abs(float(i_ / hg) - 1.0604) < 5e-5 and abs(float(br / hg) - 1.0407) < 5e-5 and abs(float(hg / br) - 0.9609) < 5e-5
assert f("100") * f("0.03241") == f("3.241") and hg / f("3.241") == 2
# with Hg = 100 the compounds would hold more atoms: Hg2Cl (3), Hg2Cl2 (4), Hg2I (3), Hg2I2 (4) in the molecule weights of the table
alt = {"Hg2Cl": (f("235.5") * f("0.05205"), 3), "Hg2Cl2": (f("271") * f("0.06889"), 4), "Hg2I": (f("327") * f("0.03949"), 3),
       "Hg2I2": (f("454") * f("0.04197"), 4)}
alt_pa = {k: v[0] / v[1] for k, v in alt.items()}
assert [round(float(v), 4) for v in alt_pa.values()] == [4.0859, 4.6673, 4.3044, 4.7636], [round(float(v), 4) for v in alt_pa.values()]
# against Hg = 100 itself (3.241) the compounds are 1.26 to 1.47 times it, against 6.7456 and 6.87324 for Br and I they are 0.59 to 0.71
rr = [float(v / f("3.241")) for v in alt_pa.values()]
assert 1.26 < min(rr) and max(rr) < 1.48
# the four compounds with Hg = 200: per atom (product / n) against the 6.482 of the element
pa200 = {lab: f(pa) for lab, p, c, pr, n, pa in COMP if lab in ("HgCl", "HgI", "HgCl2", "HgI2")}
assert all(abs(float(v / hg) - 1) < 0.06 for v in pa200.values()), {k: float(v / hg) for k, v in pa200.items()}
# the molecule needs twice the heat of one atom for HgCl, HgI (n = 2) and three times for HgCl2, HgI2 (n = 3)
for lab, n in (("HgCl", 2), ("HgI", 2), ("HgCl2", 3), ("HgI2", 3)):
    row = [r for r in COMP if r[0] == lab][0]
    assert abs(float(f(row[1]) * f(row[2]) / (n * hg)) - 1) < 0.06, lab
print("5: Hg 100 against 200 checked; alt per atom", [round(float(v), 4) for v in alt_pa.values()])

# ---------------------------------------------------------------- 6 copper
assert f("63") * f("0.09515") == f("5.99445") and abs(float(F(6) - f("5.99445")) - 0.00555) < 1e-9
tol = F(51, 10000)                                           # the print gives two decimals: 0.005 half-unit, a little more for rounding
for cl, cu, pcl, pcu in ((f("35.5"), f("63"), f("36.04"), f("63.96")), (f("71"), f("63"), f("52.98"), f("47.02"))):
    assert abs(100 * cl / (cl + cu) - pcl) <= tol and abs(100 * cu / (cl + cu) - pcu) <= tol
    assert pcl + pcu == 100
assert f("35.5") / f("98.5") * 100 > f("36.04") - tol and f("98.5") == f("35.5") + f("63")
assert f("134") == f("71") + f("63")
# CuCl at 98.5 is CuCl; the copper "6" is within 0.0056 of 63 x 0.09515 and the spread of the elements is 1.1466 (section 4)
print("6: copper")

# ---------------------------------------------------------------- 7 MCl or M2Cl2: the doubling
for lab, p, c, pr, n, pa in COMP:
    if n == 2:
        p_ = f(p) if lab != "NaBr" else f("103")
        assert (2 * p_) * f(c) / (2 * n) == p_ * f(c) / n, lab     # formula doubled: weight 2p, atoms 2n
        assert (3 * p_) * f(c) / (3 * n) == p_ * f(c) / n, lab
# the generic algebra: (k p) c / (k n) = p c / n for every whole k
import random
random.seed(214)
for _ in range(200):
    p_, c_, n_, k = F(random.randint(1, 500), 7), F(random.randint(1, 300), 1000), random.randint(1, 5), random.randint(1, 6)
    assert (k * p_) * c_ / (k * n_) == p_ * c_ / n_
# the number of atoms that the doubled formula M2Cl2 holds is 4 and that the formula MCl holds is 2: the same per-atom number
assert F(4) == 2 * 2
print("7: doubling leaves p c / n unchanged")

# ---------------------------------------------------------------- 8 the table of 1819 against the Sunto (eight bodies)
T1819 = {"Pb": ("0.0293", "0.3794"), "Au": ("0.0298", "0.3704"), "Pt": ("0.0314", "0.3740"), "Sn": ("0.0514", "0.3779"),
         "Ag": ("0.0557", "0.3759"), "Zn": ("0.0927", "0.3736"), "Cu": ("0.0949", "0.3755"), "Fe": ("0.1100", "0.3731")}
SUNTO = {lab: (c, pr) for lab, p, c, pr in ELEM}
diff = {k: (f(SUNTO[k][0]) / f(T1819[k][0]) - 1) * 100 for k in T1819}
assert all(v > 0 for v in diff.values())
assert min(diff, key=diff.get) == "Cu" and max(diff, key=diff.get) == "Sn"
assert abs(float(diff["Cu"]) - 0.26) < 0.005 and abs(float(diff["Sn"]) - 9.40) < 0.005
assert abs(float(sum(diff.values()) / 8) - 4.73) < 0.005, float(sum(diff.values()) / 8)
p1819 = [f(v[1]) for v in T1819.values()]
assert abs(float(max(p1819) / min(p1819)) - 1.0243) < 5e-5
ps = [f("5.99445") if k == "Cu" else f(SUNTO[k][1]) for k in T1819]
assert abs(float(max(ps) / min(ps)) - 1.1031) < 5e-5, float(max(ps) / min(ps))
print("8: 1819 against the Sunto", {k: round(float(v), 2) for k, v in diff.items()})

# ---------------------------------------------------------------- 9 the limit 3R in calories (modern; a comparison by this book)
R = 8.314462618
lim_th, lim_it = 3 * R / 4.184, 3 * R / 4.1868
assert abs(lim_th - 5.9616) < 5e-5 and abs(lim_it - 5.9576) < 5e-5, (lim_th, lim_it)
assert abs(float(vals[lo]) / lim_th - 1.0043) < 5e-5 and abs(float(vals[hi]) / lim_th - 1.2139) < 5e-5
assert abs(lim_it / lim_th - 1) < 8e-4 and abs((1 - lim_it / lim_th) * 100 - 0.07) < 0.005
print("9: 3R", round(lim_th, 4), round(lim_it, 4))

# ---------------------------------------------------------------- 9b numbers that the text gives in prose
assert round(float(f("6.87324") / f("3.241")), 4) == 2.1207
assert [round(float(f(x) / hg), 3) for x in ("12.257745", "12.91323", "18.66919", "19.05438")] == [1.891, 1.992, 2.880, 2.940]
pc = lambda d, base: round(float(f(d) / f(base)) * 100, 5)
assert round(pc("0.00003", "12.257775"), 5) == 0.00024
assert round(pc("1", "13.0511"), 2) == 7.66
assert round(pc("0.00119", "13.47199"), 4) == 0.0088
assert round(pc("0.001", "6.3686208"), 4) == 0.0157
assert round(pc("0.00555", "5.99445"), 4) == 0.0926
assert f("134") * f("0.13618") == f("18.24812") and f("10") * f("0.13842") == f("1.3842")
assert f("12.257775") - f("12.257745") == f("0.00003") and f("14.0511") - f("13.0511") == 1
assert f("6.3696208") - f("6.3686208") == f("0.001") and f("13.47318") - f("13.47199") == f("0.00119")
assert round(10.31 / 2.43, 1) == 4.2 and round(20.87 / 0.0926) == 225
assert abs(float((f("7.23682") / f("5.9871") - 1) * 100) - 20.87) < 0.005
assert f("5.9871") * F(3, 2) > f("7.23682") and f("5.99445") * F(3, 2) > f("6.87324")   # 1.5 is excluded for all 37 and for the elements
print("9b: prose numbers checked")

# ---------------------------------------------------------------- 10 the date of the letter
assert date(1858, 3, 12).weekday() == 4        # Friday
print("PASS")
