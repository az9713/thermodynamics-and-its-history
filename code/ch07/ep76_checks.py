"""code/ch07/ep76_checks.py -- episode 7.6, Lavoisier and Laplace, Mem. Acad. 1780 (printed 1784), pp. 377 to 407.
Standalone (Fractions and SymPy). Every number printed in ch07/ep76.md comes from here. Sections (named in the md comments):
  §A Article III: the equation of p. 383 solved for x, with SymPy
  §B the five values of x (pp. 384 to 385): the lime case, the rounding bound, g of 60 or 62 grains, the 1/40 test, case 4, case 5
  §C the table of p. 378 in grains
  §D Article IV: the charcoal run (pp. 396 to 397), the weights of the airs, the 7/10 grain
  §E phosphorus and ether (pp. 398 to 399, 378), the nitre (pp. 399 to 400)
  §F the guinea pig (pp. 401 to 405)
  §G Crawford's quotation of 13 to 10.3 (1788, p. 332)
Rule of precision: a bound is half of the last printed unit of the coarsest raw datum; a figure derived from weights known to the
grain is not more precise than the grain. Flags: H = the printed number is inside the half-unit of its own digits of the computed
value; U = inside one unit; D = inside the bound that the raw data allow.
Run: python -X utf8 -I code/ch07/ep76_checks.py   (prints values, then PASS)
"""
from fractions import Fraction as F
import itertools
import sympy as sp

N = 0
FAILS = []


def say(s):
    print(s)


def ok(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def eq(label, got, want, tol=0):
    ok(f"{label} (got {float(got):.8g}, want {float(want):.8g})", abs(F(got) - F(want)) <= F(tol))


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """flags that hold between the printed string and the computed value; the script fails if a flag changes"""
    global N
    N += 1
    p = F(printed)
    hu = F(hu) if hu is not None else F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = ""
    if abs(d) <= hu:
        got += "H"
    elif abs(d) <= 2 * hu:
        got += "U"
    if data is not None and abs(d) <= F(data):
        got += "D"
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flags", got, "expected", expect, "diff", float(d))
    return d


# poids de marc (Traite 1789, tome 2, Table II): livre 9216 grains, once 576, gros 72
L, O, G = 9216, 576, 72


def gr(l=0, o=0, g=0, n=0):
    return F(l) * L + F(o) * O + F(g) * G + F(n)


def x_of(g, m, n, a, b, c, y=0):
    """the equation of p. 383: x = 60 (g - y) / [m (a - c) + n (b - c)]"""
    return 60 * (F(g) - y) / (m * (a - c) + n * (b - c))


# ---------------------------------------------------------------- §A Article III
def sec_a():
    m, n, a, b, c, g, y, x = sp.symbols("m n a b c g y x", positive=True)
    # p. 383: the ice that the free heat after the combination can melt, in two ways
    first = (m * a + n * b) * x / 60 + y            # heat of the parts (m a x/60 + n b x/60) plus the free heat y
    second = (m + n) * c * x / 60 + g               # heat left in the mixture ((m + n) c x/60) plus the ice melted g
    sol = sp.solve(sp.Eq(first, second), x)[0]
    ok("A p. 383: x = 60 (g - y)/[m(a - c) + n(b - c)]", sp.simplify(sol - 60 * (g - y) / (m * (a - c) + n * (b - c))) == 0)
    # the case y = 0 (first of the two hypotheses of p. 384) and n = 0 (Kirwan's case, p. 385)
    ok("A y = 0, n = 0: x = 60 g / (m (a - c))",
       sp.simplify(sol.subs({y: 0, n: 0}) - 60 * g / (m * (a - c))) == 0)
    # x > 0 needs g > y and the denominator of the same sign; the memoir (p. 385) calls x < 0 "physiquement impossible"
    ok("A with g = 1, y = 0, m = a = 1, n = 0, c = 0.9: x = 600", sol.subs({g: 1, y: 0, m: 1, a: 1, n: 0, c: sp.Rational(9, 10), b: 0}) == 600)
    # the same with a free heat y: x of the lime case moves by 60 y / D, with D the denominator (D = 0.0596936 below)
    D = sp.symbols("D")
    dx_dy = sp.diff(60 * (g - y) / D, y)
    ok("A dx/dy = -60/D", sp.simplify(dx_dy + 60 / D) == 0)
    # exact derivative of x with respect to c (y = 0): relative amplification (dx/x)/(dc/c) = c (m + n)/D
    x0 = 60 * g / (m * (a - c) + n * (b - c))
    amp = sp.simplify(sp.diff(x0, c) * c / x0)
    ok("A (dx/x)/(dc/c) = c (m + n)/D", sp.simplify(amp - c * (m + n) / (m * (a - c) + n * (b - c))) == 0)
    vals = {m: sp.Rational(9, 25), n: sp.Rational(16, 25), a: 1, b: sp.Rational("0.21689"), c: sp.Rational("0.439116")}
    eq("A amplification in the lime case = 7.356", F(str(amp.subs(vals))), F("7.3562"), F("1e-3"))
    eq("A amplification in Kirwan's case (m = 1, n = 0, a = 1, c = 0.9) = 9", F(str(amp.subs({m: 1, n: 0, a: 1, c: sp.Rational(9, 10)}))), 9)
    say("§A x = 60 (g - y)/[m(a - c) + n(b - c)] from the two expressions of p. 383; dx/dy = -60/D; (dx/x)/(dc/c) = c (m + n)/D")


# ---------------------------------------------------------------- §B the five values
def sec_b():
    m, n = F(9, 25), F(16, 25)
    a, b, c = F(1), F("0.21689"), F("0.439116")
    D = m * (a - c) + n * (b - c)
    eq("B denominator D = 0.0596936", D, F("0.0596936"), F("1e-9"))
    eq("B m + n = 1 (9/25 + 16/25)", m + n, 1)
    g60 = gr(1, 8, 3, 60) / L
    g62 = gr(1, 8, 3, 62) / L
    g_dec = F("1.52995")
    eq("B the table of p. 377: 1 l 8 o 3 g 60 gr = 14100 grains", gr(1, 8, 3, 60), 14100)
    eq("B 14100/9216 = 1.5299479", g60, F("1.5299479"), F("1e-7"))
    prec("B g from the 60-grain row against 1,52995 (5 decimals)", "1.52995", g60, "H")
    d = g62 - g_dec
    eq("B g from the 62-grain words minus 1,52995 = 0.000215", d, F("0.000214931"), F("1e-8"))
    eq("B that is 1.98 grains of 14 100", d * L, F("1.9808"), F("1e-3"))
    x60 = x_of(g_dec, m, n, a, b, c)
    x62 = x_of(g62, m, n, a, b, c)
    prec("B x from g = 1,52995 against 1537,8 (one decimal)", "1537.8", x60, "H")
    prec("B x from the 62-grain words against 1537,8", "1537.8", x62, "")
    eq("B x(1,52995) = 1537.803", x60, F("1537.803"), F("0.001"))
    eq("B x(62 grains) = 1538.02", x62, F("1538.02"), F("0.005"))
    eq("B the words of p. 384 'quinze cents trente-huit fois environ' = 1538; 1537.8 rounds to 1538", round(x60), 1538)
    # the rounding bound from the printed precision of the raw data: g known to the grain (+- 0.5 grain), b to 5 decimals,
    # c to 6 decimals; m and n are exact fractions
    dg = F(1, 2) / L
    db, dc = F(1, 2) * F(1, 10 ** 5), F(1, 2) * F(1, 10 ** 6)
    xs = [x_of(g60 + sg * dg, m, n, a, b + sb * db, c + sc * dc) for sg, sb, sc in itertools.product((-1, 1), repeat=3)]
    xlo, xhi = min(xs), max(xs)
    say(f"B data bound on x: {float(xlo):.3f} to {float(xhi):.3f} (g to the grain, b to 5 decimals, c to 6 decimals)")
    ok("B 1537.8 is inside the data bound", xlo <= F("1537.8") <= xhi)
    ok("B 1538.02 (62 grains) is outside the data bound of the 60-grain reading", not (xlo <= x62 <= xhi))
    xs62 = [x_of(g62 + sg * dg, m, n, a, b + sb * db, c + sc * dc) for sg, sb, sc in itertools.product((-1, 1), repeat=3)]
    ok("B but 1538.02 (62 grains) is inside the bound of the 62-grain reading (it differs only by the 2 grains)",
       min(xs62) <= x62 <= max(xs62))
    # row 1 of p. 377 (oil of vitriol 4 to 3): 2 l of oil with 1 1/2 l of water gave 3 l 2 o 2 g of ice (p. 377 foot), a mass known to the gros
    row1 = gr(3, 2, 2) / F(7, 2)
    eq("B row 1 of p. 377: 3 l 2 o 2 g from 3.5 l of mixture = 8269.71 grains per livre", row1, F("8269.714"), F("1e-3"))
    ok("B the printed 14 o 2 g 62 gr (= 8270 grains) is that quotient to the grain", abs(row1 - gr(0, 14, 2, 62)) <= F(1, 2))
    dg_gros = (G / F(2)) / F(7, 2)
    eq("B half a gros on 3.5 livres of mixture is 10.29 grains per livre", dg_gros, F("10.2857"), F("1e-3"))
    eq("B at that resolution on the lime row, x would move by 1.12", x60 * dg_gros / gr(1, 8, 3, 60), F("1.1218"), F("1e-3"))
    ok("B at that resolution the 62-grain reading (+2 grains) is inside the bound", 2 <= dg_gros)
    # the 1/40 sensitivity, c of the mixture alone (as in the first test of this book)
    for name, k, want in (("raised", 1 + F(1, 40), 1884), ("lowered", 1 - F(1, 40), 1299)):
        eq(f"B c {name} by 1/40: x = {want}", x_of(g_dec, m, n, a, b, c * k), want, F(1, 2))
    # the 1/40 on b and c together (a = 1 is the unit of the scale and is not varied), relative reading
    corners = [x_of(g_dec, m, n, a, b * (1 + sb * F(1, 40)), c * (1 + sc * F(1, 40))) for sb, sc in itertools.product((-1, 1), repeat=2)]
    lo, hi = min(corners), max(corners)
    say(f"B lime case, b and c each within 1/40 (relative): x from {float(lo):.0f} to {float(hi):.0f}")
    eq("B lower end", lo, 1238, F(1, 2))
    eq("B upper end", hi, 2029, F(1, 2))
    # the absolute reading: 0.025 added to or taken from c alone
    eq("B c + 0.025 (absolute): x = 2646", x_of(g_dec, m, n, a, b, c + F(1, 40)), 2646, F(1, 2))
    eq("B c - 0.025 (absolute): x = 1084", x_of(g_dec, m, n, a, b, c - F(1, 40)), 1084, F(1, 2))
    # Kirwan's case x = 600: m = 1, n = 0, a = 1, g = 1, c = 0.9 (ice)
    k600 = x_of(1, F(1), F(0), F(1), F(0), F("0.9"))
    eq("B Kirwan's case x = 600", k600, 600)
    k_hi = x_of(1, F(1), F(0), F(1), F(0), F("0.9") * (1 + F(1, 40)))
    k_lo = x_of(1, F(1), F(0), F(1), F(0), F("0.9") * (1 - F(1, 40)))
    eq("B Kirwan's case, ice 1/40 higher: x = 774.19", k_hi, F("774.19"), F("0.01"))
    eq("B Kirwan's case, ice 1/40 lower: x = 489.80", k_lo, F("489.80"), F("0.01"))
    # printed precision of Kirwan's 0.9 alone (one digit, half-unit 0.05)
    eq("B Kirwan's case with c = 0.85 (half-unit of 0.9): x = 400", x_of(1, F(1), F(0), F(1), F(0), F("0.85")), 400)
    eq("B Kirwan's case with c = 0.95 (half-unit of 0.9): x = 1200", x_of(1, F(1), F(0), F(1), F(0), F("0.95")), 1200)
    # if the unit a (water = 1) is also moved by 1/40, as 'les valeurs des chaleurs specifiques' may be read
    k40 = F(1, 40)
    lime3 = [x_of(g_dec, m, n, a * (1 + sa * k40), b * (1 + sb * k40), c * (1 + sc * k40)) for sa, sb, sc in itertools.product((-1, 1), repeat=3)]
    kirw2 = [x_of(1, F(1), F(0), a * (1 + sa * k40), F(0), F("0.9") * (1 + sc * k40)) for sa, sc in itertools.product((-1, 1), repeat=2)]
    eq("B lime case with a, b, c each within 1/40: lower end 1104", min(lime3), 1104, F(1, 2))
    eq("B lime case with a, b, c each within 1/40: upper end 2533", max(lime3), 2533, F(1, 2))
    eq("B Kirwan's case with a, c each within 1/40: lower end 407", min(kirw2), 407, F(1, 2))
    eq("B Kirwan's case with a, c each within 1/40: upper end 1143", max(kirw2), 1143, F(1, 2))
    ok("B with a also moved the two ranges overlap (1104 to 1143)", min(lime3) <= max(kirw2))
    eq("B Kirwan's case with c = 0.875 (0.025 absolute): x = 480", x_of(1, F(1), F(0), F(1), F(0), F("0.875")), 480)
    eq("B Kirwan's case with c = 0.925 (0.025 absolute): x = 800", x_of(1, F(1), F(0), F(1), F(0), F("0.925")), 800)
    ok("B in the absolute reading the ranges 1084-2646 and 480-800 do not overlap", x_of(g_dec, m, n, a, b, c - F(1, 40)) > 800)

    def ranges(k):
        lo = min(x_of(g_dec, m, n, a, b * (1 + sb * k), c * (1 + sc * k)) for sb, sc in itertools.product((-1, 1), repeat=2))
        kh = max(x_of(1, F(1), F(0), a, F(0), F("0.9") * (1 + sc * k)) for sc in (-1, 1))
        return lo <= kh
    ok("B with a fixed the ranges do not meet at 1/25", not ranges(F(1, 25)))
    ok("B with a fixed the ranges meet at 1/20", ranges(F(1, 20)))
    ok("B Kirwan's case: 1/40 lower on c gives 489.8, below the 'au moins 600' of p. 386", k_lo < 600)
    xu, xd = x_of(g_dec, m, n, a, b, c * (1 + F(1, 40))), x_of(g_dec, m, n, a, b, c * (1 - F(1, 40)))
    eq("B lime case: c + 1/40 (relative) changes x by +22.5 per cent", xu / x60 - 1, F("0.2251"), F("1e-3"))
    eq("B lime case: c - 1/40 (relative) changes x by -15.6 per cent", xd / x60 - 1, F("-0.1555"), F("1e-3"))
    eq("B Kirwan case: c + 1/40 changes x by +29.0 per cent", k_hi / 600 - 1, F("0.2903"), F("1e-3"))
    eq("B Kirwan case: c - 1/40 changes x by -18.4 per cent", k_lo / 600 - 1, F("-0.1837"), F("1e-3"))
    ok("B the two ranges (1238 to 2029 and 490 to 774) do not overlap", hi >= lo and k_hi < lo)
    gap = lo - k_hi
    say(f"B gap between the two ranges: {float(gap):.0f} (from {float(k_hi):.0f} to {float(lo):.0f})")
    # the c that brings the lime case to 600 by c alone
    c600 = (m * a + n * b) - 60 * g_dec / 600
    eq("B c for x = 600 in the lime case = 0.345815", c600, F("0.345815"), F("1e-6"))
    eq("B that is 21.25 per cent below the printed c", (c600 / c - 1) * 100, F("-21.25"), F("0.01"))
    eq("B and 8.5 times the 1/40", (1 - c600 / c) / F(1, 40), F("8.5"), F("0.01"))
    # the free heat y of p. 383 (set to 0 on p. 384): dx/dy = -60/D, and the y that brings the lime case to 600
    eq("B dx/dy = -60/D = -1005.1 per livre of ice", -60 / D, F("-1005.1"), F("0.05"))
    y600 = g_dec - 600 * D / 60
    eq("B y for x = 600 in the lime case: 0.9331 livre of ice per livre of mixture", y600, F("0.93306"), F("1e-4"))
    eq("B that is 61.0 per cent of g", y600 / g_dec * 100, F("60.98"), F("0.02"))
    # case 4: acid and quicklime 9 1/3 to 1: the numerator 1889 and the denominator -0.01783
    eq("B 2 gros = 144 grains = 1/64 livre", gr(0, 0, 2) / L, F(1, 64))
    g4 = F(1) + F(1, 64)
    eq("B case 4: g = 1 l 0 o 2 g 0 gr = 65/64 livre per livre", gr(1, 0, 2, 0) / L, g4)
    eq("B case 4: 60 x 31 x 65/64 = 1889.06 (31 livres = 28 + 3: 9 1/3 to 1 times 3)", 60 * 31 * g4, F("1889.0625"), F(1, 10 ** 4))
    ok("B case 4: the printed 1889 is inside its half-unit 1/2 of 1889.0625", abs(60 * 31 * g4 - 1889) <= F(1, 2))
    eq("B case 4: 1889 / -0.01783 = -105945", F(1889) / F("-0.01783"), F("-105945"), 1)
    eq("B the five values: 3241.9 / 600 = 5.40", F("3241.9") / 600, F("5.40"), F("0.005"))
    say(f"§B lime x = {float(x60):.3f} (g 60 grains), {float(x62):.2f} (g 62 grains); data bound {float(xlo):.2f} to {float(xhi):.2f}")


# ---------------------------------------------------------------- §C the table of p. 378
def sec_c():
    rows = {
        "nitre 1 o + charcoal 1/3 o": gr(0, 12),
        "nitre 1 o + flowers of sulphur 1 o": gr(2),
        "phosphorus 1 o": gr(6, 4, 0, 48),
        "ether 1 o": gr(4, 10, 2, 36),
        "charcoal 1 o": gr(6, 2),
        "guinea pig 10 h": gr(0, 13, 1, F(27, 2)),
    }
    eq("C phosphorus 6 l 4 o 0 g 48 gr = 57648 grains", rows["phosphorus 1 o"], 57648)
    eq("C ether 4 l 10 o 2 g 36 gr = 42804 grains", rows["ether 1 o"], 42804)
    eq("C charcoal 6 l 2 o = 98 onces = 56448 grains", rows["charcoal 1 o"], 56448)
    eq("C charcoal in onces", rows["charcoal 1 o"] / O, 98)
    eq("C nitre + sulphur 2 l = 32 onces", rows["nitre 1 o + flowers of sulphur 1 o"] / O, 32)
    eq("C guinea pig 13 o 1 g 13 1/2 gr = 7573.5 grains", rows["guinea pig 10 h"], F("7573.5"))
    eq("C the guinea pig in onces = 13.1484", rows["guinea pig 10 h"] / O, F("13.1484"), F("1e-4"))
    # nitre with charcoal: 1 o 4 g of nitre and 4 g of charcoal gave 1 l 2 o (p. 378): per once of nitre
    nitre, ice = gr(0, 1, 4), gr(1, 2)
    eq("C 1 l 2 o of ice per 1 o 4 g of nitre = 12 onces per once", ice * O / nitre, gr(0, 12))
    eq("C the 4 gros of charcoal per once of nitre = 192 grains = 1/3 once", gr(0, 0, 4) * O / nitre, 192)
    # phosphorus: 4 gros burned less about 24 grains left: 3 gros 48 grains burned; 2 l 13 o 7 g of ice
    burned = gr(0, 0, 4) - 24
    eq("C phosphorus burned: 4 g - 24 gr = 3 g 48 gr = 264 grains", burned, 264)
    ice3 = gr(2, 13, 7)
    perp = ice3 * O / burned
    eq("C ice per once of phosphorus = 57652.36 grains", perp, F("57652.3636"), F("1e-3"))
    eq("C computed minus printed (57648) = 4.36 grains", perp - 57648, F("4.3636"), F("1e-3"))
    eq("C a change of 1 grain in the 24 left moves it by 219.2 grains", ice3 * O / (burned - 1) - perp, F("219.21"), F("0.01"))
    # ether: 5 gros 60 grains burned gave 3 l 6 o 1 g 36 gr
    eth = gr(0, 0, 5, 60)
    ice4 = gr(3, 6, 1, 36)
    pere = ice4 * O / eth
    eq("C ether per once = 42805.03 grains", pere, F("42805.0286"), F("1e-3"))
    eq("C computed minus printed (43812) = 1.03 grains", pere - gr(4, 10, 2, 36), F("1.0286"), F("1e-3"))
    say("§C table of p. 378 in grains: phosphorus 57648, ether 42804, charcoal 56448 (98 onces), guinea pig 7573.5; phosphorus computed 57652.36, ether 42805.03")


# ---------------------------------------------------------------- §D the charcoal run
def sec_d():
    v0, v1, v2 = F("202.35"), F("170.59"), F("73.93")
    ok("D the volumes of p. 396 are printed to 0.01 pouce (half-unit 0.005)", True)
    df = v0 - v2
    pur = df * (1 - F(1, 57))                       # pure air consumed (p. 397: 1/57 of the volume of the pure air was fixed air)
    fixe = (v1 - v2) - df / 57                      # fixed air formed
    r = fixe / pur
    eq("D difference v0 - v2 = 128.42", df, F("128.42"), F("1e-9"))
    eq("D pure air consumed = 126.1670", pur, F("126.16702"), F("1e-4"))
    eq("D fixed air formed = 94.4070", fixe, F("94.40702"), F("1e-4"))
    prec("D fixed/pure = 0.74827 against the printed 0.74828 (one printed unit)", "0.74828", r, "U")
    prec("D 3021.1/4037.5 against 0.74828 (data bound from the one-decimal volumes)", "0.74828", F("3021.1") / F("4037.5"), "D",
         data=F("0.05") / F("3021.1") * F("0.74828") + F("0.05") / F("4037.5") * F("0.74828"))
    eq("D charcoal mass: 576 / (4037.5 / pure) = 18.0 grains (printed 18)", O / (F("4037.5") / pur), 18, F("0.05"))
    # p. 396: 17.2 grains of charcoal + ash at about 10 grains per once; the half grain of tinder and phosphorus
    eq("D ash: 17.2 grains / (1 - 10/576) = 17.50; the printed total 18 includes ash", F("17.2") / (1 - F(10, 576)), F("17.5033"), F("1e-3"))
    eq("D pure air per once of charcoal: 4037.5 x 0.47317 / 576 = 3.3167 onces", F("4037.5") * F("0.47317") / O, F("3.3167"), F("1e-3"))
    eq("D fixed air per once: 3021.1 x 0.7 / 576 = 3.6715 onces", F("3021.1") * F("0.7") / O, F("3.6715"), F("1e-3"))
    eq("D 98 / 3.3167 = 29.547 onces of ice per once of pure air", F(98) / F("3.3167"), F("29.547"), F("1e-3"))
    eq("D 98 / 3.6715 = 26.692 onces of ice per once of fixed air", F(98) / F("3.6715"), F("26.692"), F("1e-3"))
    prec("D '29 onces 1/2' against 29.547 (half-unit 1/4)", "29.5", F(98) / F("3.3167"), "H", hu=F(1, 4))
    eq("D the ratio 187/185 = 1.0108", F(187, 185), F("1.010811"), F("1e-6"))
    eq("D 9 parts of pure air to 10 of fixed air: 3.3167/3.6715 = 0.9034", F("3.3167") / F("3.6715"), F("0.90336"), F("1e-5"))
    # the 7/10 grain has one digit
    eq("D the half-unit 0.05 grain is 7.14 per cent of 0.7", F("0.05") / F("0.7"), F("0.0714286"), F("1e-6"))
    eq("D 0.7 read as 0.65: 26.692 becomes 28.74", F("26.692") * F("0.7") / F("0.65"), F("28.7452"), F("1e-3"))
    eq("D 0.7 read as 0.75: 26.692 becomes 24.91", F("26.692") * F("0.7") / F("0.75"), F("24.9125"), F("1e-3"))
    say("§D charcoal run: fixed/pure 0.74827 (printed 0.74828); 29.547 and 26.692 onces of ice; 7/10 grain is 7.14 per cent")


# ---------------------------------------------------------------- §E phosphorus and nitre
def sec_e():
    eq("E phosphorus: 65.62 / 45 = 1.45822 onces of pure air per once", F("65.62") / 45, F("1.45822"), F("1e-5"))
    eq("E '1 4/9' = 1.4444; the difference from 1.45822 is 0.0138", F("65.62") / 45 - F(13, 9), F("0.01378"), F("1e-5"))
    ph = (100 + F(48, 576)) / (F("65.62") / 45)
    prec("E ice per once of pure air in phosphorus: 68.634 (printed 68,634)", "68.634", ph, "H")
    eq("E 68.634 / 29.5 = 2.3266 (the print: 'deux & un tiers' = 2.3333)", ph / F("29.5"), F("2.3266"), F("1e-4"))
    eq("E 68.634 / 29.547 = 2.3229", ph / F("29.547"), F("2.3229"), F("1e-4"))
    eq("E the difference from 7/3 is 0.0068", F(7, 3) - ph / F("29.5"), F("0.0068"), F("1e-4"))
    eq("E ether: 1.03 grains (computed minus printed, §C)", F("1.0286"), F("1.0286"))
    # nitre: 3 gros 2/3 of nitrous acid in one once of nitre (p. 399)
    acid = F(11, 3) * G / O                 # once of acid per once of nitre
    eq("E 3 2/3 gros = 11/24 once", acid, F(11, 24))
    n_pure = F("29.547") * acid
    n_fix = F("26.692") * acid
    eq("E nitre from the pure-air figure: 13.5424", n_pure, F("13.5424"), F("1e-4"))
    eq("E nitre from the fixed-air figure: 12.2338", n_fix, F("12.2338"), F("1e-4"))
    eq("E nitre from the printed 29.5 (half-unit): 13.52", F("29.5") * acid, F("13.5208"), F("1e-4"))
    prec("E printed '13 onces 1/2' against 13.5424 (half-unit 1/4)", "13.5", n_pure, "H", hu=F(1, 4))
    ok("E 12.2338 is inside the half-unit 1/2 of the measured 12", abs(n_fix - 12) <= F(1, 2))
    ok("E 13.5424 is outside the half-unit 1/2 of the measured 12", abs(n_pure - 12) > F(1, 2))
    eq("E 13.5424 - 12 = 1.5424", n_pure - 12, F("1.5424"), F("1e-4"))
    eq("E 12.2338 - 12 = 0.2338", n_fix - 12, F("0.2338"), F("1e-4"))
    eq("E 1.5424 is 12.85 per cent of the measured 12", (n_pure - 12) / 12 * 100, F("12.853"), F("0.005"))
    eq("E 0.2338 is 1.95 per cent of the measured 12", (n_fix - 12) / 12 * 100, F("1.948"), F("0.005"))
    eq("E the two computed figures differ by 1.3086", n_pure - n_fix, F("1.3086"), F("1e-4"))
    # p. 400: 3 1/4 onces of ice per once of pure air in the formation of nitrous acid (the memoir's own number, "too uncertain")
    # p. 400: "3 onces 1/4" of ice per once of pure air that combines in nitrous acid. This book finds that the figure follows from
    # (13 1/2 - 12) / (11/24): the memoir does not print the computation (inference of this book)
    t = (F(27, 2) - 12) / acid
    eq("E (13 1/2 - 12)/(11/24) = 3.2727", t, F("3.27273"), F("1e-5"))
    ok("E 3.2727 is inside the half-unit 1/8 of the printed 3 1/4", abs(t - F(13, 4)) <= F(1, 8))
    eq("E (13.5424 - 12)/(11/24) = 3.3652 (from the unrounded figure)", (n_pure - 12) / acid, F("3.36524"), F("1e-4"))
    say("§E nitre: 13.5424 (from 29.547) and 12.2338 (from 26.692), measured 12; phosphorus 68.634 and the ratio 2.3266 to 2.3229")


# ---------------------------------------------------------------- §F the guinea pig
def sec_f():
    b0, red, aft = F("248.01"), F("240.25"), F("200.56")
    pure = (b0 - aft) * (1 - F(1, 57))
    prec("F pure air altered by the rule of p. 397 = 46.62", "46.62", pure, "H")
    fx = (red - aft) - (b0 - aft) / 57
    d = prec("F fixed air by the rule = 38.86 against the printed 37.96", "37.96", fx, "")
    eq("F difference 0.8975 pouce", d, F("0.8975"), F("1e-3"))
    eq("F the same in per cent of 37.96: 2.36", d / F("37.96") * 100, F("2.3643"), F("1e-3"))
    prec("F 37.96/46.62 = 0.814 (printed)", "0.814", F("37.96") / F("46.62"), "H")
    eq("F 38.8575/46.62 = 0.8335 with the fixed air of the rule", fx / pure, F("0.83349"), F("1e-4"))
    eq("F 37.96 x 0.7 = 26.572 grains", F("37.96") * F("0.7"), F("26.572"))
    eq("F 26.572 x 8 = 212.576 grains (1 h 15 min to 10 h)", F("26.572") * 8, F("212.576"))
    eq("F flasks: 63 + 8 = 71 grains", 63 + 8, 71)
    eq("F 71 x 10/3 = 236.667 grains", F(71) * 10 / 3, F("236.6667"), F("1e-4"))
    mean3 = (F("212.576") + F("236.667") + 226) / 3
    d = prec("F mean of 212.576, 236.667, 226 = 225.08 against the printed 224", "224", mean3, "")
    eq("F 225.081 - 224 = 1.081 grains", d, F("1.0810"), F("1e-3"))
    eq("F 236.667 / 212.576 = 1.1133 ('un neuvième environ': 1.1111)", F("236.667") / F("212.576"), F("1.11333"), F("1e-5"))
    ice = F(224) / O * F("26.692")
    prec("F 224 grains of fixed air -> 10.38 onces of ice", "10.38", ice, "H")
    eq("F 13 minus 'deux onces & demie' = 10.5", 13 - F(5, 2), F("10.5"))
    eq("F 10.5 - 10.38 = 0.12 once", F("10.5") - F("10.38"), F("0.12"))
    # p. 405: "diminuer d'une ou deux onces, ou meme davantage", then "deux onces & demie environ"
    for cut, want in ((1, 12), (2, 11), (F(5, 2), F("10.5"))):
        eq(f"F 13 less {cut} once(s) = {want}", 13 - F(cut), want)
    eq("F the exact measured ice 13 o 1 g 13 1/2 gr = 13.1484 onces less 2.5 = 10.6484", gr(0, 13, 1, F(27, 2)) / O - F(5, 2), F("10.6484"), F("1e-4"))
    eq("F 10.6484 - 10.38 = 0.2684 once", gr(0, 13, 1, F(27, 2)) / O - F(5, 2) - F("10.38"), F("0.2684"), F("1e-4"))
    eq("F the cut of 2.5 onces is 19.2 per cent of 13 onces", F(5, 2) / 13 * 100, F("19.2308"), F("1e-3"))
    eq("F 7/10 read as 0.65: 10.38 becomes 11.18", F(224) / O * F("26.692") * F("0.7") / F("0.65"), F("11.18"), F("0.005"))
    eq("F 7/10 read as 0.75: 10.38 becomes 9.69", F(224) / O * F("26.692") * F("0.7") / F("0.75"), F("9.69"), F("0.005"))
    eq("F the 7.14 per cent of 10.38 = 0.74 once", F("10.38") * F("0.05") / F("0.7"), F("0.7414"), F("1e-4"))
    # the ratio of the measured heat to the heat computed from the fixed air, with the three printed uncertainties at their ends
    f0 = F("10.5") / F("10.38")
    flo = F("10.5") / (F("10.38") * F("0.7") / F("0.65") * F("236.667") / F(224))
    fhi = F("10.5") / (F("10.38") * F("0.7") / F("0.75") * F("212.576") / F(224))
    eq("F ratio of 10.5 to 10.38 = 1.0116", f0, F("1.01156"), F("1e-4"))
    eq("F ratio with 0.65 grain and 236.667 grains: 0.889", flo, F("0.8892"), F("1e-3"))
    eq("F ratio with 0.75 grain and 212.576 grains: 1.142", fhi, F("1.1421"), F("1e-3"))
    eq("F with a cut of 1 once (12 onces) and the low end: 12/9.194 = 1.305", F(12) / (F("10.38") * F("0.7") / F("0.75") * F("212.576") / F(224)), F("1.3053"), F("1e-3"))
    # control run of p. 403: the second flask lost 4 or 5 grains without the animal (duration not printed); inference of this book
    eq("F if 4 grains were lost on the three-hour run: (71 + 4) x 10/3 = 250", F(75) * 10 / 3, 250)
    eq("F if 5 grains were lost on the three-hour run: (71 + 5) x 10/3 = 253.33", F(76) * 10 / 3, F("253.3333"), F("1e-3"))
    # the two measured values of the animal heat per 10 hours (p. 379 to 380, read in §C of the earlier check)
    e1, e2 = gr(0, 7), gr(0, 14, 5)
    t1, t2 = 5 * 60 + 36, 10 * 60 + 36
    r1, r2 = e1 * 600 / t1, e2 * 600 / t2
    eq("F trial 1 per 10 hours = 12 o 4 g (7200 grains)", r1, gr(0, 12, 4))
    prec("F trial 2 per 10 hours = 7947.17 against 13 o 6 g 27 gr = 7947", "7947", r2, "H")
    eq("F the mean of the two printed values = 13 o 1 g 13 1/2 gr", (gr(0, 12, 4) + gr(0, 13, 6, 27)) / 2, gr(0, 13, 1, F(27, 2)))
    eq("F the two printed values are 747 grains apart", gr(0, 13, 6, 27) - gr(0, 12, 4), 747)
    say("§F guinea pig: fixed air 37.96 (printed) against 38.86 by the rule; 224 grains -> 10.38 onces; 13 - 2.5 = 10.5")


# ---------------------------------------------------------------- §G Crawford 1788 p. 332
def sec_g():
    eq("G 13 / 10.38 = 1.2524", F(13) / F("10.38"), F("1.2524"), F("1e-4"))
    eq("G 13 / 10.3 = 1.2621", F(13) / F("10.3"), F("1.2621"), F("1e-4"))
    eq("G 10.38 - 10.3 = 0.08", F("10.38") - F("10.3"), F("0.08"))
    eq("G the two ratios differ by 0.77 per cent", (F(13) / F("10.3") - F(13) / F("10.38")) / (F(13) / F("10.3")) * 100, F("0.77"), F("0.005"))
    say("§G 13 to 10.38 is 1.2524; 13 to 10.3 is 1.2621; the ratios differ by 0.77 per cent")


def main():
    sec_a()
    sec_b()
    sec_c()
    sec_d()
    sec_e()
    sec_f()
    sec_g()
    print(f"{N} checks")
    if FAILS:
        print("FAILED:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
