"""Episode 10.4 (chapter 10): numbers of ch10/ep104.md (Avogadro, Journal de physique 73, July 1811, pp. 58 to 72: the hypothesis and the masses from densities).
Run from ROOT:  python -X utf8 code/ch10/ep104_numbers.py
Sections: A dates and intervals; B the hypothesis in its smallest setting (SymPy) and the modern premise; C the masses from densities (R2);
D the densities that the essay prints against the two columns of Gay-Lussac's table (p. 252); E the masses against Dalton's numbers as the essay reports them;
F the printed number of this episode that is a real difference (the radical of sulphuretted hydrogen); the mercury density is inside the bound of its inputs (section C).
Exactness model (as in ep101_numbers.py): a printed decimal has the half-unit of its last digit; the factors that the essay states as the volume ratios of Gay-Lussac
(1 azote : 3 hydrogen; 2 volumes of hydrogen : 1 of oxygen; the halving of a volume) are statements of the model and have half-width 0 where they are used; a whole number
that Dalton prints as an atom weight is a printed whole number, half-unit 0.5."""
from datetime import date
from fractions import Fraction as F

import sympy as sp

from ep10_lib import chk, truth, prec_all, bound, wd, days, ymd, D, hw, finish

dO, dH, dN = "1.10359", "0.07321", "0.96913"


def sec_a():
    for (y, m, d), w in {(1776, 8, 9): "Friday", (1811, 2, 21): "Thursday", (1810, 9, 28): "Friday"}.items():
        chk("A weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w, True)
    chk("A Avogadro's age on 1 July 1811", ymd(date(1776, 8, 9), date(1811, 7, 1)), (34, 10, 22))
    chk("A Avogadro's age on 31 July 1811", ymd(date(1776, 8, 9), date(1811, 7, 31)), (34, 11, 22))
    chk("A Avogadro's age on 1 July 1811 if he was born 9 June 1776 (his own date to Poggendorff)", ymd(date(1776, 6, 9), date(1811, 7, 1)), (35, 0, 22))
    chk("A Avogadro's age on 31 July 1811 if he was born 9 June 1776", ymd(date(1776, 6, 9), date(1811, 7, 31)), (35, 1, 22))
    chk("A the number of July 1811 is 130 to 160 days after Davy's reading of 21 Feb. 1811",
        (days(date(1811, 2, 21), date(1811, 7, 1)), days(date(1811, 2, 21), date(1811, 7, 31))), (130, 160))
    chk("A the number of July 1811 is 276 to 306 days after 28 Sept. 1810",
        (days(date(1810, 9, 28), date(1811, 7, 1)), days(date(1810, 9, 28), date(1811, 7, 31))), (276, 306))
    chk("A Dalton's preface 'Nov. 1810' to the number of July 1811: 213 to 272 days (1 Nov. to 1 July; 30 Nov. to 31 July = 243; 1 Nov. to 31 July = 272; 30 Nov. to 1 July = 213)",
        (days(date(1810, 11, 30), date(1811, 7, 1)), days(date(1810, 11, 1), date(1811, 7, 31))), (213, 272))


def sec_b():
    # R1 in its smallest setting: n molecules in the volume V of gas A and n in V of gas B at equal p and t
    n, mA, mB, V = sp.symbols("n m_A m_B V", positive=True)
    massA, massB = n * mA, n * mB
    truth("B the ratio of the masses of the two volumes is m_A / m_B", sp.simplify(massA / massB - mA / mB) == 0)
    truth("B the ratio of the densities is m_A / m_B", sp.simplify((massA / V) / (massB / V) - mA / mB) == 0)
    # Layer 2 (assumed premise, modern): p V = (2/3) n E_tr, with E_tr the mean energy of translation of one molecule, the same for every gas at one t
    p, E, n1, n2 = sp.symbols("p E_tr n1 n2", positive=True)
    s1 = sp.solve(sp.Eq(p * V, sp.Rational(2, 3) * n1 * E), n1)[0]
    s2 = sp.solve(sp.Eq(p * V, sp.Rational(2, 3) * n2 * E), n2)[0]
    truth("B equal p, V and equal E_tr give equal n", sp.simplify(s1 - s2) == 0)
    truth("B and unequal n at equal p, V give unequal E_tr", sp.simplify(sp.solve(sp.Eq(p * V, sp.Rational(2, 3) * (2 * n1) * E), E)[0] - sp.solve(sp.Eq(p * V, sp.Rational(2, 3) * n1 * E), E)[0]) != 0)


# name: (printed mass, density printed or computed input, expected flags)
MASSES = [("oxygen", "15.074", dO, "HD"), ("azote", "13.238", dN, "HD"), ("nitrous gas", "14.156", "1.03636", "HD"), ("oxide of azote", "20.775", "1.52092", "HD"),
          ("oxymuriatic gas", "33.74", "2.470", "HD"), ("carbon gas", "11.36", "0.832", "HD"), ("carbonic acid", "20.75", "1.5196", "U"),
          ("carbonic oxide", "13.22", "0.96782", "HD"), ("sulphurous acid", "30.94", "2.265", "HD")]


def sec_c():
    for name, pr, d, ex in MASSES:
        prec_all("C mass of %s = density / 0,07321" % name, pr, lambda a, b: a / b, [d, dH], ex)
    # mercury gas: the density is computed by the essay from 100 : 8,32 and the density of oxygen; the mass from the printed density
    # the datum is Fourcroy and Thenard's 4,16 (half-unit 0.005); the factor 2 (mercury gas takes half its volume of oxygen) and the ratio 100 belong to the model
    prec_all("C mercury gas density 100 x 1,10359 / (2 x 4,16) (printed 13,25); factor 2 and ratio 100 exact", "13.25",
             lambda o, h: o * 100 / (2 * h), [dO, "4.16"], "D")
    prec_all("C mercury gas mass 13,25 / 0,07321 (printed 181)", "181", lambda a, b: a / b, ["13.25", dH], "HD")
    c, lo, hi = bound(lambda o, h: o * 100 / (2 * h), [dO, "4.16"])
    chk("C mercury density: centre and bound", (float(lo), float(c), float(hi)), (13.2481, 13.2640, 13.2803), 0.001)
    # if the printed 8,32 is read as an independent decimal (half-unit 0.005), as a reader of the page alone would, the bound is narrower and 13,25 is outside it
    c2, lo2, hi2 = bound(lambda o, h: o * 100 / h, [dO, "8.32"])
    chk("C mercury density bound with 8,32 as an independent printed decimal: 13.256 to 13.272", (float(lo2), float(hi2)), (13.2561, 13.2720), 0.0005)
    truth("C 13,25 lies outside that narrower bound", not (lo2 <= D("13.25") <= hi2))
    c3 = D(dO) * 100 / D("8.32") / D(dH)
    chk("C mercury mass from the computed density 13.264", float(c3), 181.18, 0.01)
    chk("C the ten masses (nine of the list and mercury): 9 with H and D (mercury included), 1 with U only (carbonic acid)",
        (sum(1 for m in MASSES if m[3] == "HD") + 1, sum(1 for m in MASSES if m[3] == "U")), (9, 1))
    # the masses of nitrous gas and oxide of azote by the two routes: 'comme on le trouveroit aussi' is an identity of the arithmetic
    prec_all("C nitrous gas (m_O + m_N)/2 (printed 14,156)", "14.156", lambda a, b: (a + b) / 2, ["15.074", "13.238"], "HD")
    prec_all("C table p. 252: nitrous gas calculated density (1,10359 + 0,96913)/2 (printed 1,03636)", "1.03636", lambda a, b: (a + b) / 2, [dO, dN], "HD")
    prec_all("C table p. 252: oxide of azote calculated density (1,10359 + 2 x 0,96913)/2 (printed 1,52092)", "1.52092", lambda a, b: (a + 2 * b) / 2, [dO, dN], "HD")
    prec_all("C table p. 252: ammonia calculated density (0,96913 + 3 x 0,07321)/2 (printed 0,59438)", "0.59438", lambda a, b: (a + 3 * b) / 2, [dN, dH], "HD")
    prec_all("C table p. 252: vapour of water calculated density (2 x 0,07321 + 1,10359)/2 (printed 0,625)", "0.625", lambda h, o: (2 * h + o) / 2, [dH, dO], "HD")
    prec_all("C table p. 252: oxymuriatic gas calculated 2,468 against measured 2,470 (a different route; the pair differs by 0.002)", "2.468", lambda a: a, ["2.470"], "")
    # the page 253 weights give the same mass of azote (3 x 81,525 / 18,475)
    prec_all("C azote from the weights of p. 253 (3 x 81,525 / 18,475) (printed 13,238)", "13.238", lambda a, h: 3 * a / h, ["81.525", "18.475"], "HD")
    # carbon gas density from the weights of p. 253
    prec_all("C carbon gas density 2 x 1,10359 x 27,376 / 72,624 (printed 0,832)", "0.832", lambda o, c, w: 2 * o * c / w, [dO, "27.376", "72.624"], "HD")


def sec_d():
    # measured column against the calculated column of the table of p. 252 (IMG); percent of the measured value over the calculated value
    rows = [("ammonia, measured 0,59669", "0.59669", "0.59438", 0.39), ("nitrous gas, Berard 1,0788 (third digit damaged on the scan)", "1.0788", "1.03636", 4.09),
            ("oxide of azote, Davy 1,61414", "1.61414", "1.52092", 6.13), ("oxide of azote, Berthollet 1,36293", "1.36293", "1.52092", -10.39),
            ("oxide of carbon, Cruikshank 0,9569", "0.9569", "0.96782", -1.13), ("vapour of water, Tralès 0,6896", "0.6896", "0.625", 10.34),
            ("oxymuriatic gas, Thenard and Gay-Lussac 2,470 over 2,468", "2.470", "2.468", 0.08)]
    for name, m, c, want in rows:
        cc, lo, hi = bound(lambda a, b: (a / b - 1) * 100, [m, c])
        chk("D %s over the calculated density (per cent)" % name, float(cc), want, 0.006)
        truth("D %s: the bound excludes zero (%.3f to %.3f)" % (name, float(lo), float(hi)), lo > 0 or hi < 0)
    # the vapour of water: the printed 8,537 uses 0,625 (calculated); with the measured 0,6896 the mass would be
    chk("D mass of water vapour from the measured 0,6896: 0,6896 / 0,07321", float(D("0.6896") / D(dH)), 9.4193, 0.001)
    chk("D mass of oxide of azote from Davy's 1,61414: 1,61414 / 0,07321", float(D("1.61414") / D(dH)), 22.048, 0.001)
    chk("D mass of oxide of azote from Berthollet's 1,36293: 1,36293 / 0,07321", float(D("1.36293") / D(dH)), 18.616, 0.001)


def sec_e():
    # Dalton's atom weights as the essay reports them (via Thomson): oxygen 6, azote 5; with the half-unit 0.5 of a printed whole number
    chk("E 15,074 / 6", float(D("15.074") / 6), 2.512, 0.001)
    chk("E 13,238 / 5", float(D("13.238") / 5), 2.648, 0.001)
    c1, lo1, hi1 = bound(lambda m, a: m / a, ["15.074", "6"])
    c2, lo2, hi2 = bound(lambda m, a: m / a, ["13.238", "5"])
    chk("E oxygen quotient bound", (float(lo1), float(hi1)), (2.3195, 2.7403), 0.001)
    chk("E azote quotient bound", (float(lo2), float(hi2)), (2.4068, 2.9419), 0.001)
    truth("E the two intervals overlap, so the half-units of 6 and 5 do not exclude one common quotient", lo2 <= hi1 and lo1 <= hi2)
    chk("E the two quotients differ by (per cent of the first)", float((D("13.238") / 5) / (D("15.074") / 6) * 100 - 100), 5.4, 0.05)
    chk("E 15,074 / 2 = 7,537 = 1,10359 / (2 x 0,07321)", (float(D("15.074") / 2), float(D(dO) / (2 * D(dH)))), (7.537, 7.5372), 0.0005)
    chk("E Dalton's 6 over 15,074 (less than half)", float(F(6) / D("15.074")), 0.398, 0.001)
    chk("E Dalton's 5 over 13,238 (less than half)", float(F(5) / D("13.238")), 0.378, 0.001)
    chk("E 1808 value 7 over 15,074 (chapter 9 table; also less than half)", float(F(7) / D("15.074")), 0.464, 0.001)
    chk("E the essay's ratio 'double' of 7 1/2", F(15, 1), 2 * F(15, 2))
    chk("E nitrous gas by Dalton in the essay 6 + 5 against Avogadro 14,156", float(D("14.156") / 11), 1.287, 0.001)
    chk("E carbon 11,36 / 15,074 and 4,4 / 5,5 (Dalton's carbon over his oxygen if 5,5)", (float(D("11.36") / D("15.074")), 4.4 / 5.5), (0.7536, 0.8), 0.0001)


def sec_f():
    # the radical of sulphuretted hydrogen in the footnote of p. 66: 1,0645 / 0,07321 - 1 = 13,54 against the printed 13,4
    c, lo, hi = bound(lambda d, h: d / h - 1, ["1.0645", dH, ])
    chk("F route of this book from 1,0645: centre", float(c), 13.5404, 0.001)
    chk("F bound", (float(lo), float(hi)), (13.5387, 13.5420), 0.0005)
    truth("F the print 13,4 is outside the bound (a real difference of 0.14)", not (lo <= D("13.4") <= hi))
    chk("F difference", float(c - D("13.4")), 0.14, 0.001)
    # the two potassium-footnote numbers need no check here; Davy's radical 1,9862 / 0,07321 = 27,13
    prec_all("F Davy's radical density 1,9862 / 0,07321 (printed 27,13)", "27.13", lambda a, b: a / b, ["1.9862", dH], "HD")


def main():
    sec_a(); sec_b(); sec_c(); sec_d(); sec_e(); sec_f()
    finish("ep104_numbers.py")


if __name__ == "__main__":
    main()
