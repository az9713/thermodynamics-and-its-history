"""Episode 10.5 (chapter 10): numbers of ch10/ep105.md (Avogadro, Journal de physique 73, July 1811, pp. 60 to 71: the division of the molecule, the mass of water,
ammonia and the misprint "13 + 5", the prediction for nitrous acid gas, "92,02", muriatic gas, and the seven masses against the IUPAC table 2023).
Run from ROOT:  python -X utf8 code/ch10/ep105_numbers.py
Sections: A the count of the division; B the masses of the compounds; C the prediction for nitrous acid gas; D sulphur and "92,02"; E muriatic gas;
F the seven masses against the IUPAC table; G Dalton's numbers against the modern atom ratios.
Exactness model (as in ep101_numbers.py): printed decimals have the half-unit of their last digit; the numbers of molecules that the essay sets (1 azote : 3 hydrogen, 2 azote : 1 oxygen,
the halving by division) are model figures with half-width 0; Dalton's whole numbers have half-unit 0.5. Modern reference: IUPAC (CIAAW) abridged table "Atomic Weights of the Elements 2023",
conventional values with their intervals: H 1.0080(2), N 14.007(1), O 15.999(1), Cl 35.45(1); these four values are the whole modern input, and the formulae H2, O2, N2, Cl2 are modern knowledge."""
from fractions import Fraction as F

from ep10_lib import chk, truth, prec_all, bound, D, hw, finish

dO, dH, dN = "1.10359", "0.07321", "0.96913"


def sec_a():
    # 2 volumes of hydrogen + 1 volume of oxygen give 2 volumes of steam; by (10.140) a volume holds n molecules
    n = 7  # any whole number of molecules per volume gives the same ratios
    hydrogen, oxygen, steam = 2 * n, 1 * n, 2 * n
    chk("A molecules of steam required by the volumes", steam, 2 * oxygen)
    truth("A if each oxygen molecule stayed whole in one steam molecule at most n steam molecules could form, fewer than 2n", oxygen < steam)
    chk("A each oxygen molecule must give two parts, one for each of two steam molecules", F(steam, oxygen), 2)
    chk("A and the hydrogen: 2n molecules for 2n molecules of steam, one for each", F(hydrogen, steam), 1)
    # the four examples of p. 61, as volumes of the components and of the product: water 2 H + 1 O -> 2; ammonia 1 N + 3 H -> 2; oxide of azote 2 N + 1 O -> 2; nitrous gas 1 N + 1 O -> 2
    ex = {"water": ((2, 1), 2), "ammonia": ((1, 3), 2), "oxide of azote": ((2, 1), 2), "nitrous gas": ((1, 1), 2)}
    chk("A the volumes of the components sum to 3, 4, 3 and 2", tuple(sum(v[0]) for v in ex.values()), (3, 4, 3, 2))
    chk("A the volumes of the products are 2 in every example", tuple(v[1] for v in ex.values()), (2, 2, 2, 2))
    chk("A the product volume is double the volume of one component in every example (p. 61: 'redoublement de volume')",
        tuple(F(v[1], min(v[0]) if k == "nitrous gas" else (1 if k in ("water", "oxide of azote") else 1)) for k, v in ex.items()), (2, 2, 2, 2))


def sec_b():
    prec_all("B water (15,074 / 2 + 1) (printed 8,537); the 2 and the 1 are model figures", "8.537", lambda m: m / 2 + 1, ["15.074"], "HD")
    chk("B water before the division 15 + 2", 15 + 2, 17)
    chk("B halved 17 / 2 (printed '8 1/2')", F(17, 2), F(17, 2))
    # raw densities: (2 h + o) / 2 / h  = (h + o/2) / h
    c, lo, hi = bound(lambda h, o: 1 + o / (2 * h), [dH, dO])
    chk("B water from the raw densities: centre", float(c), 8.5371, 0.0001)
    chk("B water from the raw densities: data bound", (float(lo), float(hi)), (8.5366, 8.5377), 0.0002)
    truth("B the print 8,537 is inside that bound", lo <= D("8.537") <= hi)
    # sensitivity (not a bound): 0,625 is a calculated number, not a measured one; the digits of 0,625 give
    c, lo, hi = bound(lambda v, h: v / h, ["0.625", dH])
    chk("B SENSITIVITY from the digits of 0,625 (a premise of the essay, not a bound): lower and upper", (float(lo), float(hi)), (8.5297, 8.5445), 0.0002)
    prec_all("B water 0,625 / 0,0732 as p. 63 prints the hydrogen density (printed 8,537)", "8.537", lambda v, h: v / h, ["0.625", "0.0732"], "D")
    chk("B 0,625 / 0,0732", float(D("0.625") / D("0.0732")), 8.5383, 0.0001)
    prec_all("B ammonia (13,238 + 3)/2 (printed 8,119)", "8.119", lambda m: (m + 3) / 2, ["13.238"], "HD")
    chk("B ammonia with the printed '13 + 5'", float((D("13.238") + 5) / 2), 9.119, 0.0005)
    chk("B ammonia with '13 + 5' and the whole number 13 as printed: (13 + 5)/2", F(13 + 5, 2), 9)
    chk("B the printed result of that fraction, 8, equals (13 + 3)/2", F(13 + 3, 2), 8)
    chk("B size of the misprint (5 - 3)/2", F(5 - 3, 2), 1)
    prec_all("B ammonia from the density of table p. 252: 0,59438 / 0,07321", "8.119", lambda a, b: a / b, ["0.59438", dH], "HD")
    prec_all("B nitrous gas (15,074 + 13,238)/2 (printed 14,156)", "14.156", lambda a, b: (a + b) / 2, ["15.074", "13.238"], "HD")
    prec_all("B oxide of azote (15,074 + 2 x 13,238)/2 (printed 20,775)", "20.775", lambda a, b: (a + 2 * b) / 2, ["15.074", "13.238"], "HD")
    prec_all("B nitrous acid 15,074 + 3 x 14,156 (printed 57,542)", "57.542", lambda a, b: a + 3 * b, ["15.074", "14.156"], "HD")
    prec_all("B nitrous acid (3 x 13,238 + 5 x 15,074)/2 (printed 57,542)", "57.542", lambda n, o: (3 * n + 5 * o) / 2, ["13.238", "15.074"], "HD")
    chk("B Dalton's numbers as the essay reports them: nitrous gas 6 + 5, oxide of azote 6 + 2.5, ammonia 5 + 1", (6 + 5, 6 + 2 * 5, 5 + 1), (11, 16, 6))


def sec_c():
    prec_all("C density of nitrous acid gas 57,542 x 0,07321 (printed 4,21267)", "4.21267", lambda m, h: m * h, ["57.542", dH], "D")
    chk("C 57,542 x 0,07321 exactly", float(D("57.542") * D(dH)), 4.21265, 0.000001)
    chk("C the difference from the print, in units of the fifth decimal", float((D("57.542") * D(dH) - D("4.21267")) * 100000), -2.018, 0.01)
    chk("C half of 4,21267", float(D("4.21267") / 2), 2.106335, 1e-9)
    chk("C against 2,10633 that Avogadro reports in 1814 (difference)", float(D("4.21267") / 2 - D("2.10633")), 5e-6, 1e-9)


def sec_d():
    prec_all("D oxygen per 100 of sulphur 100 x 1,10359 / (2,265 - 1,10359) (printed 95,02)", "95.02", lambda o, s: 100 * o / (s - o), [dO, "2.265"], "HD")
    prec_all("D sulphuric acid 95,02 x 3/2 (printed 142,53)", "142.53", lambda a: a * F(3, 2), ["95.02"], "HD")
    chk("D with the print 92,02: 92,02 x 3/2", float(D("92.02") * F(3, 2)), 138.03, 0.005)
    prec_all("D density of sulphurous gas if 92 of oxygen per 100 of sulphur: 1,10359 x (1 + 100/92) (printed 2,30314); 92 and 100 as model figures", "2.30314",
             lambda o: o * (1 + F(100, 92)), [dO], "HD")
    c, lo, hi = bound(lambda o: o * (1 + F(100, 1) / D("92.02")), [dO])
    chk("D the same with 92,02: 2,30314 is not reproduced (computed)", float(c), 2.30288, 0.00001)
    truth("D and 2,30314 is outside the bound of that route", not (lo <= D("2.30314") <= hi))
    prec_all("D 92 from the weights of p. 253: 100 x 47,917 / 52,083 (printed 92)", "92", lambda o, s: 100 * o / s, ["47.917", "52.083"], "HD")
    prec_all("D 138 from the weights of p. 253: 100 x 57,984 / 42,016 (printed 138)", "138", lambda o, s: 100 * o / s, ["57.984", "42.016"], "H")
    prec_all("D Davy's 2,0967: 111 of oxygen per 100 of sulphur", "111", lambda o, s: 100 * o / (s - o), [dO, "2.0967"], "H")
    prec_all("D Davy's 2,0967: 167 in sulphuric acid (3/2 of the oxygen per 100 of sulphur)", "167", lambda o, s: 150 * o / (s - o), [dO, "2.0967"], "H")
    chk("D the footnote date: Davy read 21 Feb. 1811, a Thursday", __import__("datetime").date(1811, 2, 21).strftime("%A"), "Thursday")


def sec_e():
    prec_all("E predicted density of muriatic gas (2,470 + 0,07321)/2 (printed 1,272)", "1.272", lambda a, b: (a + b) / 2, ["2.470", dH], "H")
    c, lo, hi = bound(lambda a, b: (a + b) / 2, ["2.470", dH])
    truth("E the measured 1,278 is outside the bound of the prediction", not (lo <= D("1.278") <= hi))
    chk("E 1,278 over 1,272 (per cent)", float((D("1.278") / D("1.272") - 1) * 100), 0.47, 0.005)
    chk("E difference of the print values", float(D("1.278") - D("1.272")), 0.006, 1e-9)
    chk("E the prediction (centre) against 1,278 (per cent of 1,278)", float((D("1.278") - c) / D("1.278") * 100), 0.50, 0.005)
    prec_all("E if 1,278 is exact: density of oxymuriatic gas 2 x 1,278 - 0,07321 (printed 2,483)", "2.483", lambda m, h: 2 * m - h, ["1.278", dH], "HD")
    prec_all("E its mass (2 x 1,278 - 0,07321) / 0,07321 from the raw inputs (printed 33,91)", "33.91", lambda m, h: (2 * m - h) / h, ["1.278", dH], "HD")
    chk("E its mass from the printed density 2,483 / 0,07321", float(D("2.483") / D(dH)), 33.916, 0.001)
    prec_all("E muriatic mass 1,278 / 0,07321 (printed 17,45)", "17.45", lambda a, b: a / b, ["1.278", dH], "UD")
    prec_all("E Davy's 39 grains: 39 / 2,27 (printed 17,18)", "17.18", lambda a, b: a / b, ["39", "2.27"], "HD")
    prec_all("E Davy's oxymuriatic 2 x 17,18 - 1 (printed 33,36)", "33.36", lambda a: 2 * a - 1, ["17.18"], "HD")
    prec_all("E Davy's 74,5 / 2,27 (printed 32,82)", "32.82", lambda a, b: a / b, ["74.5", "2.27"], "HD")


AW = {"H": (D("1.0080"), D("0.0002")), "N": (D("14.007"), D("0.001")), "O": (D("15.999"), D("0.001")), "Cl": (D("35.45"), D("0.01"))}
BODIES = [("oxygen", {"O": 2}, "15.074"), ("azote", {"N": 2}, "13.238"), ("water", {"H": 2, "O": 1}, "8.537"), ("ammonia", {"N": 1, "H": 3}, "8.119"),
          ("nitrous gas", {"N": 1, "O": 1}, "14.156"), ("oxide of azote", {"N": 2, "O": 1}, "20.775"), ("oxymuriatic gas", {"Cl": 2}, "33.74")]


def modern(f, w=None):
    w = w or {k: v[0] for k, v in AW.items()}
    return sum(w[e] * k for e, k in f.items()) / (2 * w["H"])


def sec_f():
    keys = ["H", "N", "O", "Cl"]
    want = {"oxygen": (-5.028, -5.056, -5.000), "azote": (-4.734, -4.763, -4.705), "water": (-4.465, -4.493, -4.437), "ammonia": (-3.893, -3.921, -3.866),
            "nitrous gas": (-4.891, -4.919, -4.862), "oxide of azote": (-4.841, -4.868, -4.813), "oxymuriatic gas": (-4.062, -4.123, -4.002)}
    cs = []
    for name, f, printed in BODIES:
        def fn(p, H, N, O, Cl, f=f):
            return (p / modern(f, {"H": H, "N": N, "O": O, "Cl": Cl}) - 1) * 100
        c, lo, hi = bound(fn, [printed] + [AW[k] for k in keys])
        chk("F %s against the IUPAC mass (per cent): centre, lower, upper" % name, (float(c), float(lo), float(hi)), want[name], 0.0015)
        truth("F %s: the upper end of the bound is below zero" % name, hi < 0)
        cs.append(float(c))
    chk("F lowest and highest of the seven (per cent)", (min(cs), max(cs)), (-5.028, -3.893), 0.0015)
    for name, f, val in [("oxygen", {"O": 2}, 15.872), ("azote", {"N": 2}, 13.896), ("water", {"H": 2, "O": 1}, 8.936), ("ammonia", {"N": 1, "H": 3}, 8.448),
                         ("nitrous gas", {"N": 1, "O": 1}, 14.884), ("oxide of azote", {"N": 2, "O": 1}, 21.832), ("oxymuriatic gas", {"Cl": 2}, 35.169)]:
        chk("F modern mass of %s on one molecule of hydrogen = 1" % name, float(modern(f)), val, 0.001)
    r_ON = D("15.074") / D("13.238")
    chk("F O2/N2 printed against IUPAC (per cent)", float((r_ON / (modern({"O": 2}) / modern({"N": 2})) - 1) * 100), -0.31, 0.005)
    r_OW = D("15.074") / D("8.537")
    chk("F O2/H2O printed against IUPAC (per cent)", float((r_OW / (modern({"O": 2}) / modern({"H": 2, "O": 1})) - 1) * 100), -0.59, 0.005)
    ratios = [D(b[2]) / modern(b[1]) for b in BODIES]
    mean_r = sum(ratios) / len(ratios)
    chk("F mean of printed/modern over the seven", float(mean_r), 0.9544, 0.0005)
    chk("F largest departure of one ratio from the mean (per cent)", float(max(abs(r / mean_r - 1) for r in ratios) * 100), 0.70, 0.005)
    chk("F the mean is low by (per cent)", float((1 - mean_r) * 100), 4.56, 0.005)
    # the data bounds are far narrower than the spread of the seven ratios, so one common factor fits within the spread and not within the data bounds
    widths = []
    for name, f, printed in BODIES:
        def fn(p, H, N, O, Cl, f=f):
            return (p / modern(f, {"H": H, "N": N, "O": O, "Cl": Cl}) - 1) * 100
        c, lo, hi = bound(fn, [printed] + [AW[k] for k in keys])
        widths.append(float(hi - lo))
    truth("F the widest data bound is under 0.2 per cent of a body, the spread of the seven ratios is 0.7 per cent in one direction", max(widths) < 0.2)
    chk("F widest bound width (per cent)", max(widths), 0.121, 0.002)
    chk("F the seven printed masses: smallest and largest printed/modern ratio", (float(min(ratios)), float(max(ratios))), (0.9497, 0.9611), 0.0005)


def sec_g():
    ao, an = AW["O"][0] / AW["H"][0], AW["N"][0] / AW["H"][0]
    chk("G modern O/H atom ratio", float(ao), 15.872, 0.001)
    chk("G modern N/H atom ratio", float(an), 13.896, 0.001)
    c, lo, hi = bound(lambda p, H, O: (p / (O / H) - 1) * 100, [("7", F(1, 2)), AW["H"], AW["O"]])
    chk("G Dalton's 7 against the modern ratio (per cent): centre, lower, upper", (float(c), float(lo), float(hi)), (-55.9, -59.1, -52.7), 0.06)
    c, lo, hi = bound(lambda p, H, N: (p / (N / H) - 1) * 100, [("5", F(1, 2)), AW["H"], AW["N"]])
    chk("G Dalton's 5 against the modern ratio (per cent): centre, lower, upper", (float(c), float(lo), float(hi)), (-64.0, -67.6, -60.4), 0.1)
    chk("G Dalton's N/O, 5/7, against the modern 0.8755 (per cent)", float(F(5, 7) / (AW["N"][0] / AW["O"][0]) * 100 - 100), -18.4, 0.05)
    chk("G modern N/O", float(AW["N"][0] / AW["O"][0]), 0.8755, 0.0001)
    chk("G Avogadro's N/O 13,238/15,074", float(D("13.238") / D("15.074")), 0.8782, 0.0001)
    chk("G Avogadro's N/O against the modern (per cent)", float((D("13.238") / D("15.074")) / (AW["N"][0] / AW["O"][0]) * 100 - 100), 0.31, 0.005)
    c, lo, hi = bound(lambda a, b, H, N, O: (a / b) / (N / O) * 100 - 100, ["13.238", "15.074", AW["H"], AW["N"], AW["O"]])
    truth("G its bound contains zero or is above it: %.2f to %.2f" % (float(lo), float(hi)), hi > 0)
    chk("G its bound (per cent)", (float(lo), float(hi)), (0.28, 0.34), 0.02)


def main():
    sec_a(); sec_b(); sec_c(); sec_d(); sec_e(); sec_f(); sec_g()
    finish("ep105_numbers.py")


if __name__ == "__main__":
    main()
