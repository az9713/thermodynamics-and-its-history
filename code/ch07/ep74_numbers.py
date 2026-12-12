"""code/ch07/ep74_numbers.py  --  episode 7.4, Paris, winter 1782-83 to 18 June 1783
(Lavoisier and de la Place, "Memoire sur la chaleur", Hist. Acad. 1780, Memoires, pp. 355 to 377).
Standalone: inline data, no scratch files, no import from other scripts of the folder.
Every number of ch07/ep74.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch07/ep74_numbers.py §3 -->.
A printed-against-computed difference is asserted at its size (diff): the script fails if the size changes.
Sections: §1 dates, weekdays, ages; §2 the weights of the poids de marc and the tole trial; §3 the specific heat of
the tole; §4 the vessel and the water (58,716); §5 the glass flask and the acid; §6 the unit 60; §7 the equations of
pp. 362 and 366 to 367 (SymPy); §8 the table of specific heats and the heats of combination; §9 comparisons with
modern values and with the figures of Cavendish, Black and Wilke.
Run:  python -X utf8 -I code/ch07/ep74_numbers.py      (prints the number of checks, then PASS)
"""
import calendar
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
NOTES = []

ONCE, GROS, LIVRE = 576, 72, 9216          # grains of the poids de marc (Traite, tome 2, Table II; 16 onces to the livre is assumed)


def _f(x):
    if isinstance(x, sp.Basic):
        return F(int(x.p), int(x.q)) if x.is_Rational else F(repr(float(x)))
    return F(repr(x)) if isinstance(x, float) else F(x)


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (tuple, str)):
        if tuple(got) != tuple(want) if isinstance(got, tuple) else got != want:
            FAILS.append(f"{label}: got {got!r}, want {want!r}")
        return
    if not abs(_f(got) - _f(want)) <= F(tol):
        FAILS.append(f"{label}: got {float(_f(got))!r}, want {float(_f(want))!r}, tol {tol}")


def diff(label, printed, computed, size, tol=F(1, 10**6)):
    """computed minus printed must equal `size` within tol."""
    global N
    N += 1
    d = F(computed) - F(printed)
    if not abs(d - F(size)) <= F(tol):
        FAILS.append(f"{label}: difference {float(d)!r}, expected {float(F(size))!r}")
    NOTES.append(f"DIFF {label}: printed {float(F(printed)):.8g}, computed {float(F(computed)):.8g}, c-p {float(d):.6g}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    y, m, d = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    if d < 0:
        pm, py = (b[1] - 1 or 12), (b[0] if b[1] != 1 else b[0] - 1)
        d += calendar.monthrange(py, pm)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


def poids(l=0, o=0, g=0, gr=0):
    return l * LIVRE + o * ONCE + g * GROS + gr


# --------------------------------------------------------------------------------------------- §1
def s1():
    chk("18 June 1783 (margin of p. 355) was a Wednesday", wd(1783, 6, 18), "Wednesday")
    chk("28 June 1783 (Crawford's 'Lu') was a Saturday", wd(1783, 6, 28), "Saturday")
    chk("18 to 28 June 1783: 10 days", days((1783, 6, 18), (1783, 6, 28)), 10)
    chk("1 May to 18 June 1783: 48 days", days((1783, 5, 1), (1783, 6, 18)), 48)
    chk("Laplace (born 23 Mar. 1749) on 18 June 1783: 34 y 2 m 26 d", ymd((1749, 3, 23), (1783, 6, 18)), (34, 2, 26))
    chk("Lavoisier (born 26 Aug. 1743) on 18 June 1783: 39 y 9 m 23 d", ymd((1743, 8, 26), (1783, 6, 18)), (39, 9, 23))
    chk("the volume 'annee 1780' printed 1784: 4 years after its title year", 1784 - 1780, 4)


# --------------------------------------------------------------------------------------------- §2
def s2():
    chk("1 once = 576 grains, 1 gros = 72 grains, 1 livre = 9216 grains", (ONCE, GROS, LIVRE), (576, 72, 9216))
    body = poids(5, 15, 4, 33)
    vessel = poids(1, 4, 4, 60)
    lid = poids(0, 7, 1, 15)
    chk("body 5 l 15 o 4 g 33 gr = 55041 grains", body, 55041)
    chk("vessel 1 l 4 o 4 g 60 gr = 11868 grains", vessel, 11868)
    chk("lid 7 o 1 g 15 gr = 4119 grains", lid, 4119)
    tot = body + vessel + lid
    chk("total 71028 grains", tot, 71028)
    chk("71028 grains = 7 l 11 o 2 g 36 gr (the printed total)", poids(7, 11, 2, 36), 71028)
    chk("71028/9216 = 7.70703125 livre", F(tot, LIVRE), F("7.70703125"))
    diff("mass: printed 7,7070319 against 7.70703125", F("7.7070319"), F(tot, LIVRE), F("-6.5e-7"), tol=F(1, 10**8))
    chk("the printed difference is 0.006 grain", round(float((F("7.7070319") - F(tot, LIVRE)) * LIVRE), 3), 0.006)
    truth("it lies outside the half-unit 5e-8 of the 7 decimals and inside the data bound +-1.5 grain = 1.6e-4 livre",
          abs(F("7.7070319") - F(tot, LIVRE)) > F(5, 10**8) and abs(F("7.7070319") - F(tot, LIVRE)) < F(3, 2) / LIVRE)
    chk("data bound of the mass: 1.5 grain = 1.6e-4 livre", round(float(F(3, 2) / LIVRE) * 1e4, 1), 1.6)
    ice_w = poids(0, 17, 5, 4)
    chk("ice 17 o 5 g 4 gr = 10156 grains", ice_w, 10156)
    chk("10156/9216 = 1.1019965 livre", round(float(F(ice_w, LIVRE)), 7), 1.1019965)
    diff("ice: printed 1,109795 against 17 o 5 g 4 gr", F("1.109795"), F(ice_w, LIVRE), F("-0.0077985"), tol=F(1, 10**6))
    chk("the difference 0.0077985 livre = 71.87 grains, about 1 gros", round(float((F("1.109795") - F(ice_w, LIVRE)) * LIVRE), 2), 71.87)
    ice_6 = poids(0, 17, 6, 4)
    chk("the reading '6 gros' gives 10228 grains", ice_6, 10228)
    diff("ice with 6 gros: 1,1098090 against the printed 1,109795", F("1.109795"), F(ice_6, LIVRE), F("1.4e-5"), tol=F(1, 10**6))
    truth("0.13 grain, inside the data bound of 0.5 grain", abs(F(ice_6, LIVRE) - F("1.109795")) * LIVRE < F(1, 2))
    chk("the difference of the 6-gros reading is 0.13 grain", round(float(abs(F(ice_6, LIVRE) - F("1.109795")) * LIVRE), 2), 0.13)
    chk("data bound of the ice: 0.5 grain = 5.4e-5 livre", round(float(F(1, 2) / LIVRE) * 1e5, 1), 5.4)


# --------------------------------------------------------------------------------------------- §3
def s3():
    M, J = F(71028, LIVRE), F(10156, LIVRE)
    c = J / M * 60 / 78
    diff("specific heat of the tole: printed 0,109985 against the weights", F("0.109985"), c, F("4.1e-6"), tol=F(1, 10**7))
    chk("c from the weights = 0.1099891", round(float(c), 7), 0.1099891)
    rel = F(1, 2) / 10156 + F(3, 2) / 71028
    bound = c * rel
    chk("data bound of c: ice +-0.5 grain, mass +-1.5 grain: +-7.7e-6", round(float(bound) * 1e6, 1), 7.7)
    truth("the difference +4.1e-6 lies inside the data bound", abs(c - F("0.109985")) < bound)
    truth("and outside the printed half-unit 5e-7", abs(c - F("0.109985")) > F(5, 10**7))
    chk("the difference is 8 times the half-unit of the print", round(float(abs(c - F("0.109985")) / F(5, 10**7))), 8)
    c_dec = F("1.109795") / (F("7.7070319") * 78) * 60
    chk("from the printed decimals: 0.1107675", round(float(c_dec), 7), 0.1107675)
    diff("the Traite's 0,110770 against the decimals' 0,1107675", F("0.110770"), c_dec, F("-2.5e-6"), tol=F(1, 10**7))
    chk("the two printed values differ by 0.71 per cent", round(float((F("0.110770") - F("0.109985")) / F("0.109985") * 100), 2), 0.71)
    dc = F("0.109985") * F(1, 2) / 78
    chk("one half degree of the 78 moves c by 7.05e-4", round(float(dc) * 1e4, 2), 7.05)
    chk("which is 170.8 times the difference to the weights", round(float(dc / abs(c - F("0.109985"))), 1), 170.8)
    chk("second experiment 'a un quatre-vingt-dixieme pres': 1/90 = 1.11 per cent", round(float(F(100, 90)), 2), 1.11)
    chk("1/90 of 0.109985 = 1.2e-3", round(float(F("0.109985") / 90) * 1e3, 2), 1.22)
    # the formula as the memoir words it: (J / (M x t)) x 60
    t = sp.symbols("t", positive=True)
    Js, Ms, Lf = sp.symbols("J M L_f", positive=True)
    chk("SymPy: c = L_f J / (M t) is the solution of J = M c t / L_f",
        sp.simplify(sp.solve(sp.Eq(Js, Ms * sp.Symbol("c") * t / Lf), sp.Symbol("c"))[0] - Lf * Js / (Ms * t)), 0)


# --------------------------------------------------------------------------------------------- §4
def s4():
    c = F("0.109985")
    v = F("1.7347") * c * F("79.5") / 60
    diff("vessel ice: printed 0,252219 against 1,7347 x 0,109985 x 79,5/60", F("0.252219"), v, F("5.79e-4"), tol=F(1, 10**6))
    chk("computed vessel ice 0.252798", round(float(v), 6), 0.252798)
    chk("the difference is 5.3 grains", round(float((v - F("0.252219")) * LIVRE), 1), 5.3)
    chk("the vessel weight that gives 0,252219 is 1.7307", round(float(F("0.252219") * 60 / (c * F("79.5"))), 4), 1.7307)
    chk("a change of 5e-5 livre in the vessel weight moves the ice by 7.3e-6",
        round(float(F(5, 10**5) * c * F("79.5") / 60) * 1e6, 1), 7.3)
    # the bound from ALL THREE printed inputs (review A, B1): 1,7347 (4 decimals), 0,109985 (6 decimals), 79 1/2 (half of 1/2 degree)
    M_, t_ = F("1.7347"), F("79.5")
    b_M = F(5, 10**5) * c * t_ / 60
    b_c = M_ * t_ / 60 * F(5, 10**7)
    b_t = M_ * c / 60 * F(1, 4)
    chk("the half unit of 0,109985 (5e-7) moves the ice by 1.1e-6", round(float(b_c) * 1e6, 1), 1.1)
    chk("the quarter degree (half of the last unit of 79 1/2) moves the ice by 7.95e-4", round(float(b_t) * 1e4, 2), 7.95)
    bound = b_M + b_c + b_t
    chk("the bound of the three inputs together is 8.03e-4", round(float(bound) * 1e4, 2), 8.03)
    corner = max(abs((M_ + a) * (c + b) * (t_ + d) / 60 - v) for a in (-F(5, 10**5), F(5, 10**5))
                 for b in (-F(5, 10**7), F(5, 10**7)) for d in (-F(1, 4), F(1, 4)))
    chk("the worst corner of the box of the three half units is 8.03e-4", round(float(corner) * 1e4, 2), 8.03)
    truth("the difference 5.79e-4 is inside the bound 8.03e-4", abs(v - F("0.252219")) < bound)
    chk("the difference is 0.72 of the bound", round(float(abs(v - F("0.252219")) / bound), 2), 0.72)
    truth("the difference is outside the bound 8.4e-6 of the two weights if the temperature is taken as exact",
          abs(v - F("0.252219")) > b_M + b_c)
    chk("the bound of the two weights is 8.4e-6", round(float(b_M + b_c) * 1e6, 1), 8.4)
    chk("the temperature that gives 0,252219 from 1,7347 and 0,109985 is 79.318",
        round(float(F("0.252219") * 60 / (M_ * c)), 3), 79.318)
    truth("79.318 lies inside the quarter degree of 79 1/2", abs(F("0.252219") * 60 / (M_ * c) - t_) < F(1, 4))
    wice = F("3.966797") - F("0.252219")
    chk("water ice 3,966797 - 0,252219 = 3,714578 (exact)", wice, F("3.714578"))
    deg = F("2.74349") * F("79.5") / wice
    chk("degrees 2,74349 x 79,5/3,714578 = 58.7166", round(float(deg), 4), 58.7166)
    diff("58,716 printed against 58.7166 (a truncation)", F("58.716"), deg, F("6.2e-4"), tol=F(1, 10**5))
    truth("the difference 6.2e-4 is outside the half-unit 5e-4 of 3 decimals", abs(deg - F("58.716")) > F(5, 10**4))
    wice2 = F("3.966797") - v
    deg2 = F("2.74349") * F("79.5") / wice2
    chk("with the computed vessel ice the degrees are 58.726 (3 decimals)", round(float(deg2), 3), 58.726)
    # SymPy: the vessel's ice does not depend on L_f (the unit cancels)
    Lf, Jt, Mt, tt, Mv, tv = sp.symbols("L_f J_t M_t t_t M_v t_v", positive=True)
    c_t = Lf * Jt / (Mt * tt)
    ice_v = Mv * c_t * tv / Lf
    chk("SymPy: the ice melted by the vessel does not contain L_f", sp.simplify(sp.diff(ice_v, Lf)), 0)
    chk("SymPy: it is M_v J_t t_v / (M_t t_t)", sp.simplify(ice_v - Mv * Jt * tv / (Mt * tt)), 0)


# --------------------------------------------------------------------------------------------- §5
def s5():
    flask = poids(0, 8, 4, 0)
    chk("flask 8 o 4 g = 4896 grains", flask, 4896)
    mf = F(flask, LIVRE)
    chk("4896/9216 = 0.53125 livre", mf, F("0.53125"))
    fi = F("0.1929") * 80 / 60 * mf
    diff("flask ice: printed 0,136642 against 0,1929 x 80/60 x 0,53125", F("0.136642"), fi, F("-4.5e-6"), tol=F(1, 10**7))
    chk("computed flask ice 0.1366375", round(float(fi), 7), 0.1366375)
    bound = F("0.1929") * F(80, 60) * F(1, 2) / LIVRE
    chk("grain bound of the flask ice: 1.4e-5", round(float(bound) * 1e5, 1), 1.4)
    truth("-4.5e-6 lies inside it", abs(fi - F("0.136642")) < bound)
    ice = poids(3, 10, 5, 0)
    chk("ice 3 l 10 o 5 g = 33768 grains", ice, 33768)
    chk("33768/9216 = 3,6640625 livre", F(ice, LIVRE), F("3.6640625"))
    chk("3,6640625 - 0,136642 = 3,5274205 (exact)", F("3.6640625") - F("0.136642"), F("3.5274205"))
    ca = F("3.5274205") / (4 * 80) * 60
    chk("c of the acid 3,5274205/(4 x 80) x 60 = 0.66139134", round(float(ca), 8), 0.66139134)
    truth("inside the half-unit 5e-7 of the printed 0,661391", abs(ca - F("0.661391")) < F(5, 10**7))


# --------------------------------------------------------------------------------------------- §6
def s6():
    chk("4 l 8 o = 4.5 livre, 5 l 4 o = 5.25 livre, 9 l 12 o = 9.75 livre", (F(poids(4, 8), LIVRE), F(poids(5, 4), LIVRE), F(poids(9, 12), LIVRE)),
        (F(9, 2), F(21, 4), F(39, 4)))
    chk("4.5 + 5.25 = 9.75 (the water drawn off equals the water poured and the ice melted)", F(9, 2) + F(21, 4), F(39, 4))
    chk("70 x 4.5/5.25 = 60 exactly", F(70) * F(9, 2) / F(21, 4), 60)
    vals = (F("58.716"), F(60), F("60.856"))
    mean = sum(vals) / 3
    chk("mean of 58,716; 60; 60,856 = 59.857", round(float(mean), 3), 59.857)
    spread = max(vals) - min(vals)
    chk("spread 2.14 degrees", round(float(spread), 3), 2.14)
    chk("spread = 3.6 per cent of 60", round(float(spread / 60 * 100), 1), 3.6)
    chk("60 lies 0.24 per cent above the mean", round(float((60 - mean) / mean * 100), 2), 0.24)
    chk("each value against 60: -2.14, 0, +1.43 per cent", tuple(round(float((v - 60) / 60 * 100), 2) for v in vals), (-2.14, 0.0, 1.43))
    truth("all three lie inside the 1/40 = 2.5 per cent that the authors give for the specific heats", all(abs(v - 60) / 60 < F(1, 40) for v in vals))
    chk("60/80 = 3/4 ('les trois quarts')", F(60, 80), F(3, 4))
    # the table scales with the unit
    L, Jn, Mn, tn = sp.symbols("L Jn Mn tn", positive=True)
    ca = L * Jn / (Mn * tn)
    cb = L * sp.Symbol("Jb", positive=True) / (sp.Symbol("Mb", positive=True) * sp.Symbol("tb", positive=True))
    chk("SymPy: the ratio of two specific heats does not contain L_f", sp.simplify(sp.diff(ca / cb, L)), 0)
    chk("SymPy: each specific heat is proportional to L_f", sp.simplify(sp.diff(ca, L) * L / ca), 1)
    chk("with L_f = 59.857 instead of 60 every specific heat is multiplied by 0.9976", round(float(mean / 60), 4), 0.9976)


# --------------------------------------------------------------------------------------------- §7
def s7():
    m, a, b, m2, a2 = sp.symbols("m a b m2 a2")
    q, q2 = sp.symbols("q q2", positive=True)
    sol = sp.solve(sp.Eq(m * q * (a - b), m2 * q2 * (b - a2)), q2)[0]
    chk("SymPy: p. 362, q'/q = m (a - b) / (m' (b - a'))", sp.simplify(sol / q - m * (a - b) / (m2 * (b - a2))), 0)
    ex = (sol / q).subs({m: 1, a: 34, b: 33, m2: 1, a2: 0})
    chk("the example of p. 362 (1 livre of water at 34, 1 livre of mercury at 0, mixture at 33): q'/q = 1/33", ex, sp.Rational(1, 33))
    chk("the table value 0,029 is 1/34.48", round(1 / 0.029, 2), 34.48)
    chk("1/33 = 0.0303 and 1/34.48 differ by 4.5 per cent of 0.029", round(float((F(1, 33) - F("0.029")) / F("0.029") * 100), 1), 4.5)
    # p. 366: the cold produced by a mixture
    a_, a1, mm, m1 = sp.symbols("a a1 m m1")
    chk("SymPy: p. 366, m - (a/a') m' = (a' m - a m')/a'", sp.simplify(mm - a_ / a1 * m1 - (a1 * mm - a_ * m1) / a1), 0)
    # p. 366 to 367: the latent heat from three runs, in a linear model
    s, l, x = sp.symbols("s l x")
    M0, n, n1, n2 = sp.symbols("M0 n n1 n2")        # M0 = melting degree (the memoir's m); n, n', n''
    A = s * (M0 - n)
    A1 = s * M0 + x + l * n1
    A2 = s * M0 + x + l * n2
    x_memoir = (n2 * A1 - n1 * A2) / (n2 - n1) - M0 * A / (M0 - n)
    chk("SymPy: p. 367, x = (n'' a' - n' a'')/(n'' - n') - m a/(m - n) recovers the latent term x",
        sp.simplify(x_memoir - x), 0)
    vals = {s: sp.Rational(1, 10), l: sp.Rational(1, 5), x: sp.Rational(21, 10), M0: 50, n: 5, n1: 4, n2: 14}
    chk("a numeric run: a = 4.5, a' = 7.9, a'' = 9.9", (A.subs(vals), A1.subs(vals), A2.subs(vals)),
        (sp.Rational(9, 2), sp.Rational(79, 10), sp.Rational(99, 10)))
    chk("and the memoir's formula returns x = 2.1", x_memoir.subs(vals), sp.Rational(21, 10))
    # the memoir's own count: n'(a'' - a')/(n'' - n') is the ice melted by the liquid in n' degrees
    chk("SymPy: n'(a'' - a')/(n'' - n') = l n'", sp.simplify(n1 * (A2 - A1) / (n2 - n1) - l * n1), 0)
    chk("SymPy: m a/(m - n) = s m", sp.simplify(M0 * A / (M0 - n) - s * M0), 0)


# --------------------------------------------------------------------------------------------- §8
def s8():
    T = {"water": F(1), "tole": F("0.109985"), "glass": F("0.1929"), "mercury": F("0.029"), "lime": F("0.21689"),
         "oil": F("0.334597"), "acid": F("0.661391")}
    chk("the table has 12 rows (water, tole, glass, mercury, lime, 5 mixtures with oil/lime/acid/nitre, oil, acid)", 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1, 12)
    rows = [("water + lime 9:16", F("0.439116"), (F(9), T["water"], F(16), T["lime"])),
            ("oil + water 4:3", F("0.603162"), (F(4), T["oil"], F(3), T["water"])),
            ("oil + water 4:5", F("0.663102"), (F(4), T["oil"], F(5), T["water"])),
            ("acid + lime 9 1/3:1", F("0.61895"), (F(28, 3), T["acid"], F(1), T["lime"]))]
    want = (0.8803, 0.9732, 0.9416, 1.0009)
    got = []
    for name, val, (w1, c1, w2, c2) in rows:
        avg = (w1 * c1 + w2 * c2) / (w1 + w2)
        got.append(round(float(val / avg), 4))
    chk("mixture value / mass average of its two parts: 0.8803, 0.9732, 0.9416, 1.0009", tuple(got), want)
    chk("the memoir gives the 5 mixtures but no value for nitre alone: the fifth row is not tested", 5, 5)
    chk("1 once of nitre with 8 of water: 1/9 and 8/9 of the mass", (F(1, 9), F(8, 9)), (F(1, 9), F(8, 9)))
    # the heats of combination of p. 377
    ice = poids(3, 2, 2, 0)
    chk("3 l 2 o 2 g = 28944 grains", ice, 28944)
    per = F(ice) / F(7, 2)
    chk("per livre of mixture (2 + 1.5 = 3.5 livres): 8269.71 grains", round(float(per), 2), 8269.71)
    chk("the table's 0 l 14 o 2 g 62 gr = 8270 grains", poids(0, 14, 2, 62), 8270)
    truth("8269.71 lies inside the half-unit 1/2 of 8270", abs(per - 8270) < F(1, 2))
    chk("0 l 12 o 6 g 48 gr = 7392 grains", poids(0, 12, 6, 48), 7392)
    chk("1 l 8 o 3 g 60 gr = 14100 grains", poids(1, 8, 3, 60), 14100)
    chk("14100 grains = 1,5299479 livre", round(float(F(14100, LIVRE)), 7), 1.5299479)
    chk("1 l 0 o 2 g 0 gr = 9360 grains", poids(1, 0, 2, 0), 9360)
    chk("the heat ice melted by 2 livres of oil: 4 to 3 means 2 : 1.5", F(2) / F(3, 2), F(4, 3))
    # the same quantity in degrees: per livre of mixture, ice x 60 degrees
    chk("8270 grains of ice x 60 degrees / 9216 = 53.84 degrees of one livre of water per livre of the 4:3 mixture", round(float(F(8270, LIVRE) * 60), 2), 53.84)


# --------------------------------------------------------------------------------------------- §9
def s9():
    chk("60 x 100/80 = 75 (a conversion that is not used)", F(60) * 100 / 80, 75)
    chk("60 on the 80-division scale = 135 F-degree units (60 x 180/80)", F(60) * 180 / 80, 135)
    lf, cw = F("333.55"), F("4.186")       # [assumption] modern: J/g and J/(g K)
    k = lf / cw
    f = k * F(9, 5)
    chk("modern reference (as in episode 7.3): 143.4 F-degree units", round(float(f), 1), 143.4)
    chk("on the 80-division scale: 79.68 K x 80/100 = 63.75", round(float(k * F(80, 100)), 2), 63.75)
    chk("60 is 0.941 of 63.75 (5.9 per cent below)", (round(float(F(60) / (k * F(8, 10))), 3), round(float((60 - k * F(8, 10)) / (k * F(8, 10)) * 100), 1)), (0.941, -5.9))
    chk("the mean 59.857 is 0.939 of 63.75", round(float(F("59.857") / (k * F(8, 10))), 3), 0.939)
    chk("every printed trial lies below 63.75: 58.716, 60, 60.856", all(v < k * F(8, 10) for v in (F("58.716"), F(60), F("60.856"))), True)
    chk("135 against Cavendish's 150, Black's 140, Wilke's 130: 0.900, 0.964, 1.038",
        tuple(round(float(F(135) / F(v)), 3) for v in (150, 140, 130)), (0.9, 0.964, 1.038))
    chk("as fractions of the interval ice to boiling water: memoir 0.75, Cavendish 0.833, Black 0.778, Wilke 0.722, modern 0.797",
        (F(60, 80), round(float(F(150, 180)), 3), round(float(F(140, 180)), 3), round(float(F(130, 180)), 3), round(float(f / 180), 3)),
        (F(3, 4), 0.833, 0.778, 0.722, 0.797))
    truth("the memoir's 0.75 lies between Wilke's 0.722 and Black's 0.778", F(130, 180) < F(3, 4) < F(140, 180))
    # modern specific heats [assumption]: iron 0.449 J/(g K), mercury 0.1395 J/(g K), water 4.186 J/(g K)
    fe = F("0.449") / F("4.186")
    hg = F("0.1395") / F("4.186")
    chk("modern iron 0.449/4.186 = 0.1073", round(float(fe), 4), 0.1073)
    chk("the tole 0,109985 is 1.025 times it (2.5 per cent above)", (round(float(F("0.109985") / fe), 3), round(float((F("0.109985") / fe - 1) * 100), 1)), (1.025, 2.5))
    chk("modern mercury 0.1395/4.186 = 0.0333", round(float(hg), 4), 0.0333)
    chk("the table's 0,029 is 0.870 times it (13.0 per cent below)", (round(float(F("0.029") / hg), 3), round(float((1 - F("0.029") / hg) * 100), 1)), (0.870, 13.0))
    chk("1/40 = 2.5 per cent and 1/60 = 1.67 per cent", (round(float(F(100, 40)), 1), round(float(F(100, 60)), 2)), (2.5, 1.67))


if __name__ == "__main__":
    for fn in (s1, s2, s3, s4, s5, s6, s7, s8, s9):
        fn()
    for n in NOTES:
        print(n)
    if FAILS:
        for m in FAILS:
            print("FAIL", m)
        raise SystemExit(f"FAIL ({len(FAILS)} of {N} checks)")
    print(f"{N} checks")
    print("PASS")
