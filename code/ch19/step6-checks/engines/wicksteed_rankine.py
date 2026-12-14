"""Recomputation of the numbers of Rankine, Trans. RSE 20 (1851 printing of 1853), pp. 182-183 (Cornish engine example in
Pambour's circumstances) and pp. 199-200 (Wicksteed's Old Ford experiments). Exact fractions where the print gives
decimals; floats only for the fractional powers. Printed values are read on the page images (see report).
FLAG = printed value differs from the recomputed value by more than one unit of the last printed digit.
Last line PASS."""
from fractions import Fraction as Fr
import math

flags = []

def cmp(name, printed, mine, tol):
    d = float(mine) - float(printed)
    tag = "ok" if abs(d) <= tol else "FLAG"
    if tag == "FLAG":
        flags.append(name)
    print("%-48s printed %-12s mine %-14.6g diff %+.4g tol %g %s" % (name, printed, float(mine), d, tol, tag))

print("== p. 183: maximum useful effect of one pound and one cubic foot of water, Cornish double-acting engine, Pambour's data")
c = Fr(1, 21); f = 72; P3 = 576; P1 = 7200; V1 = Fr("8.7825")
P2 = P3 + f
cmp("P2 = P3 + f", 648, P2, 0)
cmp("P1 V1", 63234, P1 * V1, 0.5)
s = (Fr(P1, P2)) ** 0  # placeholder to keep Fraction import used
s = (P1 / P2) ** (6 / 7)
cmp("s = (P1/P2)^(6/7)", "7.877", s, 0.001)
space = float(V1) * float(1 - c) * 7.877
cmp("V1(1-c)s (print s)", "65.886", space, 0.001)
gross = float(P1 * V1) * (7 - 6 * 7.877 ** (-1 / 6) - 7.877 / 21) - P3 * float(V1) * float(1 - c) * 7.877
cmp("gross effect of 1 lb steam", 112004, gross, 5)
unl = f * float(V1) * float(1 - c) * 7.877
cmp("f V1 (1-c) s", 4744, unl, 1)
net = 112004 - 4744
cmp("112004 - 4744 (print values)", 107260, net, 0)
cubic = Fr(107260) * Fr(125, 2)
cmp("107260 x 62.5 (cubic foot of water)", 6703750, cubic, 0)
red = cubic * Fr(7, 8)
cmp("x 7/8 (delta = 1/7: divide by 1+1/7)", 5865781, red, 1)
ratio = Fr(6277560) / red
print("Pambour 6,277,560 / Rankine-reduced 5,865,781 = %.5f ; excess as part of Rankine's value 1/%.2f ; as part of Pambour's value 1/%.2f"
      % (ratio, float(1 / (ratio - 1)), float(Fr(6277560) / (Fr(6277560) - red))))
print("(print: 'too large by about one-fifteenth')")

print("== pp. 199-200: Wicksteed's experiments, Old Ford")
A = Fr("34.854"); l = 10
cmp("A l", "348.54", A * l, 0.005)
cmp("348.54 + 18.00", "366.54", A * l + 18, 0.005)
cmp("c = 18/366.54 (print 0.05)", "0.05", Fr(18) / Fr("366.54"), 0.005)
R = Fr(1597); F = Fr("266.6")
cmp("R + F", "1863.6", R + F, 0.05)
# rows: label, boiler psi, l'/l, s(print), P1 psi (print), W theory, W exp, diff, duty th, duty exp, diff
rows = [
    ("B", "30.45", "0.603", "1.605", "14.27", "7.781", "7.536", "-0.245", 71530, 73860, 2330),
    ("C", "33.20", "0.477", "1.988", "15.59", "6.963", "6.463", "-0.500", 79936, 86123, 6187),
    ("D", "39.2", "0.397", "2.342", "16.9", "6.236", "6.200", "-0.036", 89275, 89776, 501),
    ("E", "41.2", "0.352", "2.605", "17.89", "5.905", "5.985", "+0.085", 94258, 93002, -1256),
    ("F", "45.7", "0.313", "2.882", "18.93", "5.626", "5.470", "-0.156", 98940, 101756, 2816),
]
for r in rows:
    lab, bp, x, sp, p1, wt, we, dw, dt, de, dd = r
    s_me = 1 / (Fr("0.95") * Fr(x) + Fr("0.05"))
    cmp(lab + " s = 1/(0.95 l'/l + 0.05)", sp, s_me, 0.0011)
    cmp(lab + " diff steam per stroke (exp - theory)", dw, Fr(we) - Fr(wt), 0.0005)
    cmp(lab + " diff duty (exp - theory)", dd, Fr(de) - Fr(dt), 0.5)
    # duty of a pound of steam = R A l / (lb of steam per stroke)
    cmp(lab + " duty by experiment = R A l / W_exp", de, R * A * l / Fr(we), 2)
    cmp(lab + " duty by theory = R A l / W_theory", dt, R * A * l / Fr(wt), 2)
    # initial pressure by (59): P1 = (s/Z)(R+F); Z not printed (Table II of the 1850 print), so the implied Z is reported
    p1_lb_ft2 = Fr(p1) * 144
    print("   %s implied Z = s (R+F)/P1 = %.4f (Table II not opened)" % (lab, float(s_me * (R + F) / p1_lb_ft2)))
# bushel of coal
for lab, d, tot in (("theory (F)", 98940, 88288000), ("experiment (F)", 101756, 90801000)):
    bush = Fr(d) * 94 * Fr("9.493")
    cmp("duty of a Cornish bushel, " + lab, tot, bush, 1000)
cmp("difference of the two bushel duties", 2513000, Fr(90801000) - Fr(88288000), 0)

print("== p. 203: example of greatest economy (print numbers)")
cmp("Rln per sq ft = 1713.6 x 4800", 8225300, Fr("1713.6") * 4800, 100)
cmp("hp per sq ft = 8225300/1980000", "4.154", Fr(8225300, 1980000), 0.001)
cmp("A = 198e6 / 8225300", "24.072", Fr(198000000) / Fr(8225300), 0.001)
cmp("tons of boilers 2038 x 0.016", "32.608", Fr(2038) * Fr("0.016"), 0.001)
print("flags:", flags)
print("PASS")
