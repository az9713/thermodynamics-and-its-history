"""code/ch06/ep67_numbers.py -- chapter 6, episode 6.7 (Meusnier and Lavoisier, Mem. 1781 pp. 269 to 283, read 21 Apr. 1784).
Every number printed in ch06/ep67.md that is not a printed number of a source comes from this file (sections A to G).
Standalone: inline data, no scratch files. Run:  python -X utf8 -I code/ch06/ep67_numbers.py   (prints PASS).
Sources of the inline data: Mem. Acad. Sci. 1781 (printed 1784), pp. 276 to 281 (page images seen by the writer of 6.7);
units 576 grains to the once and 72 to the gros (Traite 1789, tome 2, Table II; chapter 5 (5.103)); 9216 grains to the livre is the book's own computation.
"""
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
OUT = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    ok = (tuple(got) == tuple(want)) if isinstance(got, tuple) else abs(float(got) - float(want)) <= float(tol) + 1e-9
    if not ok:
        FAILS.append(f"{label}: got {got!r} want {want!r}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def say(s):
    OUT.append(s)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    import calendar
    ya, ma, da = a
    yb, mb, db = b
    y, m, d = yb - ya, mb - ma, db - da
    if d < 0:
        mb2 = mb - 1 or 12
        yb2 = yb if mb != 1 else yb - 1
        d += calendar.monthrange(yb2, mb2)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


def easter(y):
    """Gregorian computus (Meeus/Jones/Butcher): month, day."""
    a = y % 19
    b, c = divmod(y, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = (h + l - 7 * m + 114) % 31 + 1
    return month, day


O, G = 576, 72                 # grains per once, per gros
LIV = 16 * O                   # 9216 grains per livre: the book's computation (assumption)


def og(o, g, gr):
    """once, gros, grains -> grains"""
    return o * O + g * G + gr


# ---------------------------------------------------------------------------------------------
# A. Dates, weekdays, ages, intervals (6.198)
# ---------------------------------------------------------------------------------------------
def secA():
    truth("21 Apr. 1784 Wednesday", wd(1784, 4, 21) == "Wednesday")
    truth("Easter 1784 is 11 April", easter(1784) == (4, 11))
    chk("21 April is 10 days after Easter 1784", days((1784, 4, 11), (1784, 4, 21)), 10)
    truth("11 Apr. 1784 is a Sunday", wd(1784, 4, 11) == "Sunday")
    chk("Meusnier on 21 Apr. 1784 (b. 19 June 1754)", ymd((1754, 6, 19), (1784, 4, 21)), (29, 10, 2))
    chk("Lavoisier on 21 Apr. 1784 (b. 26 Aug. 1743)", ymd((1743, 8, 26), (1784, 4, 21)), (40, 7, 26))
    chk("Meusnier at death 13 June 1793", ymd((1754, 6, 19), (1793, 6, 13)), (38, 11, 25))
    chk("21 Apr. to 5 May 1784 (Blagden Secretary)", days((1784, 4, 21), (1784, 5, 5)), 14)
    truth("5 May 1784 is a Wednesday", wd(1784, 5, 5) == "Wednesday")
    chk("21 Apr. 1784 to 2 June 1785", days((1784, 4, 21), (1785, 6, 2)), 407)
    chk("24 June 1783 to 21 Apr. 1784", days((1783, 6, 24), (1784, 4, 21)), 302)
    chk("24 June 1783 to 5 May 1784", days((1783, 6, 24), (1784, 5, 5)), 316)
    chk("1 Dec. 1783 to 21 Apr. 1784", days((1783, 12, 1), (1784, 4, 21)), 142)
    truth("1 Dec. 1783 is a Monday", wd(1783, 12, 1) == "Monday")
    chk("22 Nov. 1783 (Rozier's date for the first reading) to 21 Apr. 1784", days((1783, 11, 22), (1784, 4, 21)), 151)
    say(f"22 Nov. 1783 weekday: {wd(1783, 11, 22)}")
    chk("21 Apr. 1784 to 15 May 1784 (Watt to Fry)", days((1784, 4, 21), (1784, 5, 15)), 24)
    chk("Meusnier's age on 24 June 1783", ymd((1754, 6, 19), (1783, 6, 24)), (29, 0, 5))
    chk("Lavoisier's age on 24 June 1783", ymd((1743, 8, 26), (1783, 6, 24)), (39, 9, 29))


# ---------------------------------------------------------------------------------------------
# B. The four experiments in grains and the fractions (6.190 to 6.193)
# ---------------------------------------------------------------------------------------------
def secB():
    d1 = og(3, 1, 0)
    chk("E1 deficit 3 o 1 g", d1, 1800)
    chk("E1 one sixth", F(d1, 6), 300)
    chk("E1 one sixth is 4 gros 12 grains", F(d1, 6), og(0, 4, 12))
    chk("E1 five sixths", F(5 * d1, 6), 1500)
    d2 = og(1, 7, 0)
    chk("E2 loss 1 o 7 g", d2, 1080)
    chk("E2 one sixth", F(d2, 6), 180)
    chk("E2 one sixth is 2 gros 36 grains", F(d2, 6), og(0, 2, 36))
    chk("E2 five sixths", F(5 * d2, 6), 900)
    rod, gain, wat = og(2, 5, 47), og(0, 2, 54), og(1, 5, 54)
    chk("E3 rod", rod, 1559)
    chk("E3 gain", gain, 198)
    chk("E3 water consumed", wat, 990)
    chk("E3 rod plus gain", rod + gain, 1757)
    r1, r2, r3 = F(gain, rod), F(gain, rod + gain), F(gain, wat)
    chk("198/1559 = 0.1270", round(float(r1), 4), F("0.1270"))
    chk("198/1757 = 0.1127", round(float(r2), 4), F("0.1127"))
    chk("198/990 = 1/5", r3, F(1, 5))
    chk("1559/198 = 7.87", round(float(F(rod, gain)), 2), F("7.87"))
    chk("1757/198 = 8.87", round(float(F(rod + gain, gain)), 2), F("8.87"))
    chk("1/7 = 0.1429", round(float(F(1, 7)), 4), F("0.1429"))
    chk("1/8 = 0.125", F(1, 8), F("0.125"))
    chk("1/7 minus 198/1559 = 0.0159", round(float(F(1, 7) - r1), 4), F("0.0159"))
    chk("198/1559 minus 1/8 = 0.0020", round(float(r1 - F(1, 8)), 4), F("0.0020"))
    chk("1/6 percent", round(float(F(100, 6)), 2), F("16.67"))
    chk("1/7 percent", round(float(F(100, 7)), 2), F("14.29"))
    chk("1/12 = 0.0833", round(float(F(1, 12)), 4), F("0.0833"))
    # (6.193) the 13.13 per cent of the memoir of Lavoisier (chapter 6.3): 0.13133727
    th_h = F("0.13133727")
    chk("1/7 minus 13.13 per cent = 1.15 points", round(float(F(100, 7) - 100 * th_h), 2), F("1.15"))
    chk("1/6 minus 13.13 per cent = 3.53 points", round(float(F(100, 6) - 100 * th_h), 2), F("3.53"))
    chk("12.70 minus 13.13 = -0.43 points", round(float(100 * r1 - 100 * th_h), 2), F("-0.43"))
    # E4
    ch, w4 = og(0, 4, 15), og(2, 3, 0)
    chk("E4 charcoal", ch, 303)
    chk("E4 water", w4, 1368)
    chk("E4 sum", ch + w4, 1671)
    chk("E4 sum in onces 2.90", round(float(F(ch + w4, O)), 2), F("2.90"))
    gas4 = og(0, 9, 22)
    chk("E4 gas 9 g 22 gr", gas4, 670)
    chk("E4 gas over charcoal 2.21", round(float(F(gas4, ch)), 2), F("2.21"))
    ash = 6
    chk("E4 ash plus gas", ash + gas4, 676)
    chk("E4 not recovered", (ch + w4) - ash - gas4, 995)
    chk("E4 not recovered as a fraction of the input 0.595", round(float(F(995, ch + w4)), 3), F("0.595"))
    chk("E4 not recovered in onces 1.73", round(float(F(995, O)), 2), F("1.73"))
    # (6.202) the five-sixths rule from assumption (C): deficit = gas + absorbed by the metal
    D, g, a = sp.symbols("D g a")
    sol = sp.solve([sp.Eq(D, g + a), sp.Eq(g, D / 6)], [g, a])
    truth("sympy: absorbed = 5 D / 6", sp.simplify(sol[a] - sp.Rational(5, 6) * D) == 0)
    # (6.204) E3: what the rule predicts for the gain of the rod and what is printed
    pred = F(5, 6) * wat
    chk("E3 predicted absorption 5/6 of 990 = 825", pred, 825)
    chk("E3 printed gain over predicted 0.24", round(float(F(gain) / pred), 2), F("0.24"))
    chk("E3 predicted minus printed gain = 627", pred - gain, 627)
    chk("E3 predicted gain over the rod: 825/1559 = 0.529", round(float(pred / rod), 3), F("0.529"))
    # iron calcined in free air gains about a quarter of its weight (p. 279): a quarter of the rod
    chk("a quarter of the rod = 389.75", F(rod, 4), F("389.75"))
    # (6.203) E1, E2: the predicted absorption by the tube
    chk("E1 predicted absorption 1500 grains = 2 o 4 g 60 gr", 1500, og(2, 4, 60))
    chk("E2 predicted absorption 900 grains = 1 o 4 g 36 gr", 900, og(1, 4, 36))


# ---------------------------------------------------------------------------------------------
# C. The checks by volume (6.195): premises are the book's (pinte of 48 pouces cubes; weight ratio 9.5 of E1)
# ---------------------------------------------------------------------------------------------
RHO_A = F("0.46005")      # Traite tome 2 Table VII: common air, grain per pouce cube (later source, [assumption] for 1784)
RHO_I = F("0.037449")     # Mem. 1781 p. 474, inflammable air (this memoir's own volume)


def secC():
    pinte = 48
    for lab, rho in (("Traite 0.46005", RHO_A), ("0.037449 x 12.5", RHO_I * F("12.5"))):
        w = F(125 * pinte) * rho / F("9.5")
        say(f"E1 weight of 125 pintes at 9.5 times lighter, {lab}: {float(w):.2f} grains = {float(w / G):.3f} gros")
    w1a = F(125 * pinte) * RHO_A / F("9.5")
    chk("E1 check with the Traite density: 290.6 grains", round(float(w1a), 1), F("290.6"))
    chk("E1 check: 4.04 gros", round(float(w1a / G), 2), F("4.04"))
    w1b = F(125 * pinte) * RHO_I * F("12.5") / F("9.5")
    chk("E1 check with 0.037449 x 12.5: 296 grains", round(float(w1b)), 296)
    chk("E1 check: 4.11 gros", round(float(w1b / G), 2), F("4.11"))
    chk("E1 290.6 against 300: -3.1 per cent", round(float((w1a - 300) / 300 * 100), 1), F("-3.1"))
    chk("E1 296 against 300: -1.3 per cent", round(float((F(296) - 300) / 300 * 100), 1), F("-1.3"))
    # sensitivity to the pinte: Monge's pinte 48.18, and the pinte implied by a weight of exactly 300 grains
    chk("E1 pinte implied by exactly 300 grains (ratio 9.5, Traite density): 49.6", round(float(F(300) * F("9.5") / (125 * RHO_A)), 1), F("49.6"))
    # the same 125 pintes if the gas were pure inflammable air, 13 times lighter than air (Traite Table VII ratio)
    w1_13 = F(125 * pinte) * RHO_A / 13
    chk("E1 pure gas at 13 times lighter: 212.3 grains", round(float(w1_13), 1), F("212.3"))
    chk("E1 pure gas: 2 gros 68 grains", round(float(w1_13)), og(0, 2, 68))
    chk("E1 pure gas over 300: 0.708", round(float(w1_13 / 300), 3), F("0.708"))
    chk("E1 13.13 per cent of 1800 = 236.4", round(float(1800 * F("0.13133727")), 1), F("236.4"))
    chk("E1 1/7 of 1800 = 257.1", round(float(F(1800, 7)), 1), F("257.1"))
    # E2 with E1's ratio, and the ratio E2 would need
    w2 = F(61 * pinte) * RHO_A / F("9.5")
    chk("E2 weight with E1's ratio: 141.8 grains", round(float(w2), 1), F("141.8"))
    chk("E2 one sixth is 180", F(1080, 6), 180)
    chk("E2 ratio needed for 180 grains: 7.5", round(float(F(61 * pinte) * RHO_A / 180), 1), F("7.5"))
    chk("E2 180 minus 141.8 = 38 grains", round(float(180 - w2)), 38)
    # E3 under the same premises
    w3 = F(53 * pinte) * RHO_A / F("9.5")
    chk("E3 gas weight under E1's premises: 123.2 grains", round(float(w3), 1), F("123.2"))
    chk("E3 gas over water consumed: 0.1244", round(float(w3 / 990), 4), F("0.1244"))
    chk("E3 water consumed minus gas: 866.8 grains", round(float(990 - w3), 1), F("866.8"))
    chk("E3 printed gain over that: 0.228", round(float(F(198) / (990 - w3)), 3), F("0.228"))
    # E4: 118 pintes at about half of atmospheric density
    w4 = F(118 * pinte) * RHO_A / 2
    chk("E4 118 pintes at half the density of air, pinte 48: 1303 grains", round(float(w4)), 1303)
    chk("E4 that over the printed 670: 1.94", round(float(w4 / 670), 2), F("1.94"))
    chk("E4 pinte implied by 670 grains at half the density of air: 24.7 pouces cubes", round(float(F(670) / (118 * RHO_A / 2)), 1), F("24.7"))
    # the check of E1 and E4 under one pinte cannot both hold
    truth("E1 and E4 give pintes 49.6 and 24.7 (a factor of two)", 1.9 < 49.6 / 24.7 < 2.1)


# ---------------------------------------------------------------------------------------------
# D. "The deficit a priori, about one twelfth" (6.206, 6.207): a reconstruction by this book
# ---------------------------------------------------------------------------------------------
def secD():
    g, h, s, r = sp.symbols("g h s r", positive=True)
    # volume fraction x of the heavier fluid in a gas of density g (common air = 1), the rest pure inflammable air of density h
    x = sp.symbols("x", positive=True)
    xsol = sp.solve(sp.Eq(x * s + (1 - x) * h, g), x)[0]
    truth("sympy: x = (g-h)/(s-h)", sp.simplify(xsol - (g - h) / (s - h)) == 0)
    w = sp.simplify(xsol * s)                       # weight of the heavy fluid per unit volume of the gas
    pureH = sp.simplify((1 - xsol) * h)              # weight of pure inflammable air per unit volume of the gas
    truth("sympy: w + pure = g", sp.simplify(w + pureH - g) == 0)
    Ssum = g + r * pureH                             # weight of the two airs: the gas as taken, and r times the pure part of oxygen air
    Dfrac = sp.simplify(w / Ssum)
    gv, hv = sp.Rational(1, 10), sp.Rational(1, 13)   # p. 281: the gas weighs at least 1/10 of air; pure inflammable air about 13 times lighter
    # r: weight of oxygen air per weight of inflammable air in water. p. 281 "la septieme partie de son poids" gives 6;
    # the proportion of p. 474 (0.86866273 : 0.13133727) gives 6.614 (a sensitivity)
    r_print = sp.Integer(6)
    ro = F("0.86866273") / F("0.13133727")
    chk("oxygen per hydrogen, p. 474: 6.614", round(float(ro), 3), F("6.614"))
    r_alt = sp.Rational(ro.numerator, ro.denominator)
    def D_of(sval, rv=r_print):
        return Dfrac.subs({g: gv, h: hv, r: rv, s: sval})
    chk("s = 1 (a fluid as heavy as common air): w = 1/40", sp.simplify(w.subs({g: gv, h: hv, s: 1})), sp.Rational(1, 40))
    chk("1/7 of water: s = 1, deficit over the weight of the two airs, 1/22", sp.simplify(D_of(1)), sp.Rational(1, 22))
    chk("1/7 of water: s = 1, 0.0455", round(float(D_of(1)), 4), F("0.0455"))
    chk("p. 474 proportion: s = 1, 1/23.8", round(float(1 / D_of(1, r_alt)), 1), F("23.8"))
    Dinf = sp.limit(Dfrac.subs({g: gv, h: hv, r: r_print}), s, sp.oo)
    chk("s very large, r = 6: 0.0411 = 3/73", Dinf, sp.Rational(3, 73))
    chk("s very large, r = 6: 1/24.3", round(float(1 / Dinf), 1), F("24.3"))
    chk("s = 1/2, r = 6: 1/19.7", round(float(1 / D_of(sp.Rational(1, 2))), 1), F("19.7"))
    chk("s = 1/4, r = 6: 1/15", 1 / D_of(sp.Rational(1, 4)), 15)
    chk("s = 1/5, r = 6: 1/12.7", round(float(1 / D_of(sp.Rational(1, 5))), 1), F("12.7"))
    # the s that gives exactly 1/12
    ssol = [v for v in sp.solve(sp.Eq(D_of(s), sp.Rational(1, 12)), s) if v.is_real]
    chk("s that gives 1/12, r = 6: 7/37 = 0.1892 of common air", ssol[0], sp.Rational(7, 37))
    chk("that fluid against pure inflammable air (1/13): 2.46 times heavier", round(float(ssol[0] * 13), 2), F("2.46"))
    ssol2 = [v for v in sp.solve(sp.Eq(D_of(s, r_alt), sp.Rational(1, 12)), s) if v.is_real]
    chk("s that gives 1/12, r = 6.614: 0.1765", round(float(ssol2[0]), 4), F("0.1765"))
    # closed form check of the 1/12 condition: w = g (1 + r) / (12 + r)
    wneed = gv * (1 + r_print) / (12 + r_print)
    chk("w needed for 1/12, r = 6: 7/180 = 0.0389", wneed, sp.Rational(7, 180))
    chk("w for s large is g - h = 3/130 = 0.0231", round(float(gv - hv), 4), F("0.0231"))
    chk("weight share of the heavy fluid in the gas for s = 1: w/g = 0.25", sp.Rational(1, 40) / gv, sp.Rational(1, 4))
    truth("1/10 is greater than 1/13", gv > hv)


# ---------------------------------------------------------------------------------------------
# E. "Quinze cents fois" (6.196)
# ---------------------------------------------------------------------------------------------
def secE():
    wpo3 = F(70 * LIV, 1728)            # grains of water in one pouce cube: 70 livres to the pied cube, Traite tome 2 p. 263 (a later source: [assumption])
    chk("373.33 grains of water per pouce cube", round(float(wpo3), 2), F("373.33"))
    v1 = F(1, 7) * wpo3 / (RHO_I * F("12.5") / 13)
    v2 = F("0.13133727") * wpo3 / RHO_I
    chk("1/7 and 13 times lighter than air (air = 0.037449 x 12.5): 1481", round(float(v1)), 1481)
    chk("13.13 per cent with 0.037449: 1309", round(float(v2)), 1309)
    chk("1500 against 1481: +1.3 per cent", round(float((F(1500) - v1) / v1 * 100), 1), F("1.3"))
    chk("1500 against 1309: +14.6 per cent", round(float((F(1500) - v2) / v2 * 100), 1), F("14.6"))
    # the two inputs of the first: with the Traite's own 0.46005 and 13
    v3 = F(1, 7) * wpo3 / (RHO_A / 13)
    chk("1/7, Traite density of air, 13 times lighter: 1507", round(float(v3)), 1507)
    chk("memoir density 0.037449 is 1/12.285 of the Traite's air", round(float(RHO_A / RHO_I), 3), F("12.285"))


# ---------------------------------------------------------------------------------------------
# F. Layer 2 of the proof of (6.202): assumption (C) and the sinks of a run
# ---------------------------------------------------------------------------------------------
def secF():
    Win, Wout, gas, absorbed = sp.symbols("Win Wout gas absorbed")
    # (C): the mass that leaves the water in the apparatus is in the gas, in the metal, or in another sink
    other = sp.symbols("other")
    eq = sp.Eq(Win - Wout, gas + absorbed + other)
    truth("sympy: deficit - gas - absorbed = other", sp.simplify(eq.lhs - eq.rhs - (Win - Wout - gas - absorbed - other)) == 0)
    # E4 in this notation: inputs 1671, outputs 6 + 670, other = 995
    chk("E4 other sink = 995", 1671 - 6 - 670, 995)
    # E3 in this notation: the deficit is 990, gas about 123.2 (premises of section C), absorbed 198, other
    chk("E3 other sink under the premises of C: 668.8", round(float(990 - F("123.2") - 198), 1), F("668.8"))
    chk("E3 other sink over the water consumed: 0.676", round(float((990 - F("123.2") - 198) / 990), 3), F("0.676"))


# ---------------------------------------------------------------------------------------------
# G. Bounds and small ratios printed in ch06/ep67.md
# ---------------------------------------------------------------------------------------------
def secG():
    chk("half a gros = 36 grains", G // 2, 36)
    chk("36 of 1800 = 2.0 per cent", round(36 / 1800 * 100, 1), 2.0)
    chk("36 of 1080 = 3.3 per cent", round(36 / 1080 * 100, 1), 3.3)
    chk("1 grain on 198 = 0.5 per cent", round(1 / 198 * 100, 1), 0.5)
    chk("0.5 on 198 = 0.25 per cent", round(0.5 / 198 * 100, 2), 0.25)
    chk("0.5 on 1559 = 0.03 per cent", round(0.5 / 1559 * 100, 2), 0.03)
    ratio = F(198, 1559)
    bound = ratio * (F(1, 2) / 198 + F(1, 2) / 1559)
    chk("bound on 198/1559: 0.00036", round(float(bound), 5), 0.00036)
    chk("gap 0.0159 over the bound: 44", round(float((F(1, 7) - ratio) / bound)), 44)
    chk("1303 grains minus 6 and 1671: remainder 362", 1671 - 6 - 1303, 362)
    chk("1303 over the charcoal 303: 4.3", round(1303 / 303, 1), 4.3)
    chk("825 over a quarter of the rod 389.75: 2.1", round(825 / 389.75, 1), 2.1)
    chk("0.037449 x 12.5 = 0.4681", round(0.037449 * 12.5, 4), 0.4681)
    chk("1/12 = 8.33 per cent", round(100 / 12, 2), 8.33)
    chk("98.55 of 2187.56 (section 6.4)", round(98.55 / 2187.56 * 100, 2), 4.51)
    chk("Grimaux 1888 to 1793: 95 years", 1888 - 1793, 95)


def main():
    secA(); secB(); secC(); secD(); secE(); secF(); secG()
    for line in OUT:
        print("NOTE", line)
    print(f"checks: {N}")
    if FAILS:
        for f in FAILS:
            print("FAIL", f)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
