"""Numbers of Section 25.8 (Freiberg 1886 to London 1889). Reads nothing and writes nothing.

Sources: Winkler, J. prakt. Chem. 34 (1886), pp. 182-224; Brauner, J. Chem. Soc. 55 (1889),
pp. 382-411; the weights of the 1871 table (K68 p. 56). Arithmetic uses the printed decimals.
"""
from datetime import date, timedelta
from fractions import Fraction as F

count = 0


def check(test, what=""):
    global count
    assert test, what
    count += 1


def near(a, s):
    """a rounds to the printed decimal s (half a unit of its last place)."""
    places = len(s.split(".")[1]) if "." in s else 0
    check(abs(a - F(s)) <= F(1, 2 * 10 ** places), (float(a), s))


def numbers(s):
    return [F(x) for x in s.split()]


# Dates. Russian dates of the 19th century run 12 days behind, those of 1900-1918 13 days.
check(date(1886, 2, 14) + timedelta(12) == date(1886, 2, 26))
check(date(1886, 2, 15) + timedelta(12) == date(1886, 2, 27))
check(date(1886, 2, 17) + timedelta(12) == date(1886, 3, 1))
check(date(1886, 2, 28) + timedelta(12) == date(1886, 3, 12))
check(date(1886, 3, 7) + timedelta(12) == date(1886, 3, 19))
check(date(1907, 1, 20) + timedelta(13) == date(1907, 2, 2))
check(date(1889, 6, 4).weekday() == 1)  # Tuesday
check(1889 - 1869 == 20 and 1886 - 1871 == 15)
check(date(1886, 2, 6).weekday() == 5)  # Saturday
for d, wd in [(25, 3), (26, 4), (27, 5)]:
    check(date(1886, 2, d).weekday() == wd)
check(date(1886, 3, 1).weekday() == 0)

# Argyrodite, p. 188 (analysis) and p. 189 (formula)
found = numbers("74.72 6.93 17.13 0.66 0.22 0.31")
check(sum(found) == F("99.97"))
near(100 - (sum(found) - F("6.93")), "6.96")
parts = numbers("645.96 72.32 159.90")
check(sum(parts) == F("878.18"))
for part, pct in zip(parts, ["73.56", "8.23", "18.21"]):
    check(abs(100 * part / sum(parts) - F(pct)) < F("0.006"), pct)

# Titration, p. 203: chloride taken, chlorine found, printed percentage, printed weight
cl4 = F("141.48")
rows = [numbers(r) for r in (
    "0.1067 0.076112 66.177 72.31", "0.1258 0.083212 66.146 72.41",
    "0.2223 0.147136 66.188 72.27", "0.2904 0.192190 66.182 72.29")]
from_masses = []
for (x, y, p, a), pm, am in zip(rows, ["71.333", "66.146", "66.188", "66.181"],
                                ["56.858", "72.410", "72.275", "72.297"]):
    near(100 * y / x, pm)
    near(cl4 * (x / y - 1), am)
    near(cl4 * (100 / p - 1), "%.2f" % a)
    from_masses.append(cl4 * (x / y - 1))
x1, y1, p1, a1 = rows[0]
low = 100 * (y1 - F("0.0000005")) / (x1 + F("0.00005"))
check(low > F("71.29") > p1)
near(x1 * p1 / 100, "0.070611")
near(100 * y1 / p1, "0.11501")
for x, y, p, a in rows[1:]:
    check(abs(100 * y / p - x) <= F("0.00005"))
check(sum(r[3] for r in rows) / 4 == F("72.32"))
near(sum(from_masses) / 4, "68.460")
near(sum(from_masses[1:]) / 3, "72.327")
near(sum(r[2] for r in rows) / 4, "66.173")
near(100 * cl4 / (cl4 + F("72.32")), "66.17")

# The equivalent: one fourth of the weight that goes with 141.48 of chlorine
cl = cl4 / 4
check(cl == F("35.37"))
E = F("72.32") / 4
check(E == F("18.08"))
x2, y2 = rows[1][0], rows[1][1]
near(cl * (x2 - y2) / y2, "18.10")

# Vapor densities, p. 206. Which divisor gives the printed calculated values?
cl_mol = F("72.32") + cl4
four_i = F("506.12")  # p. 227
i_mol = F("72.32") + four_i
check(cl_mol == F("213.80") and i_mol == F("578.44") and F("506.16") - four_i == F("0.04"))  # p. 206 prints 506,16
lo = max(cl_mol / F("7.405"), i_mol / F("20.025"))
hi = min(cl_mol / F("7.395"), i_mol / F("20.015"))
near(lo, "28.886")
near(hi, "28.900")
check(lo < F("28.9") <= hi)
near(cl_mol / F("28.87"), "7.41")  # Cannizzaro's factor misses the print by 0.01
near(i_mol / F("28.87"), "20.04")
near(cl_mol / F("28.9"), "7.40")
near(i_mol / F("28.9"), "20.02")
vd = numbers("7.43 7.46 7.44")
near(sum(vd) / 3, "7.443")
near(sum(vd) / 3 * F("28.9"), "215.1")
near(100 * (sum(vd) / 3 * F("28.9") / cl_mol - 1), "0.6")
for n, d in zip(range(1, 7), ["1.85", "3.70", "5.55", "7.40", "9.25", "11.10"]):
    near(n * (E + cl) / F("28.9"), d)
near(sum(vd) / 3 * F("28.9") / (E + cl), "4.02")
near(100 * (F("17.19") / F("20.02") - 1), "-14")
near(100 * (F("20.43") / F("20.02") - 1), "2")

# Heats, p. 205
for c, h in zip("0.0737 0.0772 0.0768 0.0757".split(), ["5.33", "5.58", "5.55", "5.47"]):
    near(F(c) * F("72.32"), h)
near(F("0.0737") * F("36.16"), "2.66")
near(F("0.0772") * F("36.16"), "2.79")
near(F("0.1293") * F("104.24"), "13.48")

# Oxide, p. 212
o2 = F("31.92")
check(F("72.32") + o2 == F("104.24"))
near(100 * F("72.32") / (F("72.32") + o2), "69.38")
near(100 * o2 / (F("72.32") + o2), "30.62")
check(F("70.38") + F("29.62") == 100 and F("70.38") - F("69.38") == 1)

# Winkler 1887: germanium ethyl, vapor density calculated against 8.50 measured
near((F("72.32") + 8 * F("11.97") + 20) / F("28.9"), "6.51")
check(F("72.32") + F("95.76") + 20 == F("188.08"))

# Predicted and found: predicted, found, predicted - found, found/predicted in lowest terms
table = [
    ("Ga weight", "68", "69.865", "-1.865", None),
    ("Ga density, German 1871, May 1876", "6.0", "4.7", "1.3", "47/60"),
    ("Ga density, German 1871, Sept 1876", "6.0", "5.935", "0.065", "1187/1200"),
    ("Ga density, May 1876", "5.9", "4.7", "1.2", "47/59"),
    ("Ga density, Sept 1876", "5.9", "5.935", "-0.035", "1187/1180"),
    ("Ga density, later", "5.9", "5.956", "-0.056", "1489/1475"),
    ("Sc weight", "44", "45", "-1", "45/44"),
    ("Sc oxide density", "3.5", "3.8", "-0.3", "38/35"),
    ("Ge weight", "72", "72.32", "-0.32", "226/225"),
    ("Ge density", "5.5", "5.469", "0.031", "5469/5500"),
    ("GeO2 density", "4.7", "4.703", "-0.003", "4703/4700"),
    ("GeCl4 boiling", "100", "86", "14", "43/50"),
    ("GeCl4 density", "1.9", "1.887", "0.013", "1887/1900"),
    ("GeCl4 volume", "113", "113.3", "-0.3", None),
    ("GeEt4 boiling", "160", "160", "0", "1"),
]
for name, p, f, d, ratio in table:
    check(F(p) - F(f) == F(d), name)
    if ratio:
        check(F(f) / F(p) == F(ratio), name)
near(F("72.32") / F("5.469"), "13.22")
near((F("72.32") + o2) / F("4.703"), "22.16")
near(cl_mol / F("1.887"), "113.3")
near(100 * F("-1.865") / F("69.865"), "-2.7")
near(100 * F("-0.32") / F("72.32"), "-0.44")
near(100 * F("-1") / 45, "-2.2")
near((F(57) + 115) / 2, "86")
near((F("1.9") / F("1.887") - 1) / 18 * 10000, "3.83")

# The 1871 table as a grid: rows 1-12, groups I-VII. None = empty; "*" = number without element
T = {
    2: "7 9.4 11 12 14 16 19", 3: "23 24 27.3 28 31 32 35.5", 4: "39 40 * 48 51 52 55",
    5: "63 65 * * 75 78 80", 6: "85 87 88 90 94 96 *", 7: "108 112 113 118 122 125 127",
    8: "133 137 138 140 - - -", 10: "- - 178 180 182 184 -", 11: "199 200 204 207 208 - -",
    12: "- - - 231 - 240 -",
}
w = {(1, 1): F(1)}
for n, row in T.items():
    for g, s in enumerate(row.split(), 1):
        if s not in "-*":
            w[n, g] = F(s)

# Cu, Ag and Au at the start of rows 5, 7 and 11 repeat group VIII; Section 25.5 does not count them
for k in ((5, 1), (7, 1), (11, 1)):
    del w[k]


def row_mean(n, g):
    if (n, g - 1) in w and (n, g + 1) in w:
        return (w[n, g - 1] + w[n, g + 1]) / 2


def group_mean(n, g):
    if (n - 2, g) in w and (n + 2, g) in w:
        return (w[n - 2, g] + w[n + 2, g]) / 2


def four_mean(n, g):
    a, b = row_mean(n, g), group_mean(n, g)
    if a is not None and b is not None:
        return (a + b) / 2


def proportion(n, g):
    """R = R' + X - X', R' two rows above, X the left neighbor, X' above X (the form of Section 25.5)."""
    h = g - 1
    if (n - 2, g) in w and (n, h) in w and (n - 2, h) in w:
        return w[n - 2, g] + w[n, h] - w[n - 2, h]


spread = {}
for rule in (four_mean, proportion):
    err = [rule(*k) - w[k] for k in w if rule(*k) is not None]
    mean = sum(err) / len(err)
    rms = (sum(e * e for e in err) / len(err)) ** 0.5
    spread[rule.__name__] = rms
    print("%-10s cells %2d  mean %+.2f  rms %.3f  largest %.3f" % (
        rule.__name__, len(err), float(mean), rms, float(max(map(abs, err)))))
near(F(spread["four_mean"]), "1.9")
near(F(spread["proportion"]), "1.07")

# The three places. Printed numbers of 1871 stand in for unknown neighbors.
ea = (65 + 72 + F("27.3") + 113) / F(4)
es = F(68 + 75 + 28 + 118, 4)
eb = F(40 + 48 + 11 + 88, 4)
check(ea == F("69.325") and es == F("72.25") and eb == F("46.75"))
pa = F("27.3") + 65 - 24
ps = F(28 + 75 - 31)
pb = ((11 + 40 - F("9.4")) + (11 + 48 - 12)) / 2
check(pa == F("68.3") and ps == 72 and pb == F("44.3"))
errors = [  # place: found, print - found, four - found, proportion - found
    (F("69.865"), 68, ea, pa, "-1.865", "-0.540", "-1.565"),
    (F(45), 44, eb, pb, "-1", "1.75", "-0.70"),
    (F("72.32"), 72, es, ps, "-0.32", "-0.07", "-0.32"),
]
for found_w, printed, four, prop, d1, d2, d3 in errors:
    check(printed - found_w == F(d1) and four - found_w == F(d2) and prop - found_w == F(d3))
    print("ratios to spread: four %.2f  proportion %.2f" % (
        abs(float(four - found_w)) / spread["four_mean"],
        abs(float(prop - found_w)) / spread["proportion"]))

# Ratios of the errors to the spreads of two rules (part 7)
for err, r4, rp in [("1.865", "0.96", "1.74"), ("1", "0.52", "0.93"), ("0.32", "0.16", "0.30")]:
    near(F(float(F(err)) / spread["four_mean"]), r4)
    near(F(float(F(err)) / spread["proportion"]), rp)
near(F("69.865") / 68, "1.027")
check(F("113.3") / 113 == F("1133/1130"))
near(F("8.23") - F("6.93"), "1.3")
near(F("74.72") - F("73.56"), "1.2")
check(73 - F("72.32") == F("0.68"))
near(100 * (max(vd) - min(vd)) / F("7.44"), "0.4")
check(F("71.29") - F("66.177") > 5)

# Brauner, pp. 382 and 409-410
check((F("119.96") + F("126.86")) / 2 == F("123.41"))
te = 4 * F("107.938") * F("34.59027") / F("33.37355") - 4 * F("79.963")
near(te, "127.64")
check(te > F("126.86"))  # the tetrabromide puts Te above Brauner's iodine
near(100 * 2 * F("79.963") / (F("127.64") + 2 * F("79.963")), "55.61")  # printed 55.62, p. 410
for p, a in [("55.14", "130.1"), ("54.658", "132.7")]:
    near(2 * F("79.963") * (100 - F(p)) / F(p), a)

print(count, "checks")
print("PASS")
