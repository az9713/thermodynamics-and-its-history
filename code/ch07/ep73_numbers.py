"""code/ch07/ep73_numbers.py  --  episode 7.3, London, 1 May 1783 (Cavendish, Phil. Trans. 73, pp. 303 to 328).
Standalone: inline data, no scratch files, no import from other scripts of the folder.
Every number of ch07/ep73.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch07/ep73_numbers.py §2 -->.
A printed-against-computed difference is asserted at its size (diff): the script fails if the size changes.
Sections: §1 dates, weekdays, ages; §2 the freezing point of the thermometer G (7.70); §3 the contraction (7.71);
§4 the tin (7.72); §5 the spirit thermometer and the acid trials (7.73); §6 the model of the cause (7.74);
§7 the figures for the heat of thawing snow (7.75 to 7.77).
Run:  python -X utf8 -I code/ch07/ep73_numbers.py      (prints the number of checks, then PASS)
"""
import calendar
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
NOTES = []


def _f(x):
    if isinstance(x, sp.Basic):
        return F(int(x.p), int(x.q)) if x.is_Rational else F(repr(float(x)))
    return F(repr(x)) if isinstance(x, float) else F(x)


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (tuple, str)):
        if tuple(got) != tuple(want):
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


# --------------------------------------------------------------------------------------------- §1
def s1():
    chk("1 May 1783 (the margin 'Read May 1, 1783', p. 303) was a Thursday", wd(1783, 5, 1), "Thursday")
    chk("18 June 1783 (memoir) was a Wednesday", wd(1783, 6, 18), "Wednesday")
    chk("1 May to 18 June 1783: 48 days", days((1783, 5, 1), (1783, 6, 18)), 48)
    chk("1 May to 28 June 1783 (Crawford's 'Lu'): 58 days", days((1783, 5, 1), (1783, 6, 28)), 58)
    chk("26 Feb 1783 (Cavendish's own freezing of the mercury, p. 326) was a Wednesday", wd(1783, 2, 26), "Wednesday")
    chk("26 Feb to 1 May 1783: 64 days", days((1783, 2, 26), (1783, 5, 1)), 64)
    # Cavendish's birth date from chapter 6: 51 y 8 m 14 d on 24 June 1783
    b = (1731, 10, 10)
    chk("birth 10 Oct 1731 gives 51 y 8 m 14 d on 24 June 1783 (as in chapter 6)", ymd(b, (1783, 6, 24)), (51, 8, 14))
    chk("Cavendish on 1 May 1783: 51 y 6 m 21 d", ymd(b, (1783, 5, 1)), (51, 6, 21))
    chk("the apparatus made 1776, sent 1781 (p. 309): 5 years", 1781 - 1776, 5)


# --------------------------------------------------------------------------------------------- §2
G_BOIL, G_FREEZE = F("215.3"), F(32)      # p. 308, thermometer G
SPAN_TRUE = F(180)                         # p. 309: "only 180 on a thermometer adjusted as recommended"


def to_true(tg, boil=G_BOIL, freeze=G_FREEZE):
    return 32 + (tg - freeze) * SPAN_TRUE / (boil - freeze)   # the leading 32 is the true freezing point: exact, not a function of freeze


def s2():
    span = G_BOIL - G_FREEZE
    chk("G: 215.3 - 32 = 183.3 degrees between its fixed points (p. 309: 183,3)", span, F("183.3"))
    below = G_FREEZE - (-40)
    chk("the reading -40 is 72 degrees of G below its freezing point 32", below, 72)
    true_below = below * SPAN_TRUE / span
    diff("72 G-degrees: Cavendish 70 2/3 (p. 309) against 72 x 180/183.3", F(212, 3), true_below, F("0.0370"), tol=F(1, 10**4))
    t_true = to_true(F(-40))
    diff("the freezing point: Cavendish -38 2/3 against the linear rescale", F(-116, 3), t_true, F("-0.0370"), tol=F(1, 10**4))
    chk("rescale = -38.704 (3 decimals)", round(float(t_true), 3), -38.704)
    truth("the rescale lies inside the third-unit 1/6 of the printed 38 2/3", abs(t_true - F(-116, 3)) <= F(1, 6))
    truth("'or in whole numbers 39' lies inside half-unit 1/2 of the rescale", abs(t_true - (-39)) <= F(1, 2))
    chk("'too great by 1 1/3' (p. 309): 40 - 38 2/3", 40 - F(116, 3), F(4, 3))
    chk("rescale: 40 - 38.704 = 1.296", round(float(40 + t_true), 3), 1.296)
    # the bound from the raw datum: the reading of G is printed to the whole degree
    slope = SPAN_TRUE / span
    chk("slope 180/183.3 = 0.9820", round(float(slope), 4), 0.9820)
    chk("bound from the reading -40 (whole degree, half-unit 1/2) carried to the true scale: +-0.491", round(float(F(1, 2) * slope), 3), 0.491)
    dB = F(72) * SPAN_TRUE / span ** 2
    chk("d t / d(boiling reading) = 72 x 180/183.3^2 = 0.3857 per degree", round(float(dB), 4), 0.3857)
    chk("boiling reading 215,3 (half-unit 0.05): +-0.019 on the true point", round(float(dB * F(1, 20)), 3), 0.019)
    # modern reference [assumption]
    hg_c = F("-38.8344")                   # triple point of mercury, ITS-90, 234.3156 K
    hg_f = hg_c * F(9, 5) + 32
    chk("modern mercury freezing point -38.8344 C = -37.902 F", round(float(hg_f), 3), -37.902)
    diff("Cavendish's -38 2/3 against the modern -37.902 (in F-degree units)", F(-116, 3), hg_f, F("0.7647"), tol=F(1, 10**3))
    diff("the rescale -38.704 against the modern -37.902", t_true, hg_f, F("0.802"), tol=F(1, 10**3))
    # the bound from ALL THREE raw readings (review A, B2): 32 and -40 whole degrees, 215,3 one decimal; 8 corners of the box.
    # Model: T = 32 + (r - F)*180/(B - F). The leading 32 is the true freezing point of water on the true scale and is
    # exact whatever G reads at that point, so it does NOT vary with F (the first repair, T = F + ..., was wrong).
    lo = hi = t_true
    for a_ in (-F(1, 2), F(1, 2)):
        for b_ in (-F(1, 2), F(1, 2)):
            for d_ in (-F(1, 20), F(1, 20)):
                v_ = to_true(F(-40) + b_, boil=G_BOIL + d_, freeze=G_FREEZE + a_)
                lo, hi = min(lo, v_), max(hi, v_)
    below, above = t_true - lo, hi - t_true
    max_dev = max(below, above)
    r_, B_, f0_ = sp.symbols("r B f0")
    t_s = 32 + (r_ - f0_) * 180 / (B_ - f0_)
    sub = {r_: -40, B_: sp.Rational(2153, 10), f0_: 32}
    d_r, d_f, d_b = (sp.diff(t_s, v).subs(sub) for v in (r_, f0_, B_))
    chk("SymPy: dT/dr = 180/(B-F) = 0.9820", round(float(d_r), 4), 0.9820)
    chk("SymPy: dT/dF = (r-B) 180/(B-F)^2 = -1.368", round(float(d_f), 3), -1.368)
    chk("SymPy: dT/dF is exactly (r-B)*180/(B-F)^2", sp.simplify(sp.diff(t_s, f0_) - (r_ - B_) * 180 / (B_ - f0_) ** 2), 0)
    chk("SymPy: dT/dB = (r-F) (-180)/(B-F)^2 = 0.3857", round(float(d_b), 4), 0.3857)
    chk("the mercury reading -40 (half-unit 1/2) moves the result by +-0.491", round(float(abs(d_r) / 2), 3), 0.491)
    chk("the freezing reading 32 (half-unit 1/2) moves the result by +-0.684", round(float(abs(d_f) / 2), 3), 0.684)
    chk("the boiling reading (half-unit 0.05) moves the result by +-0.019", round(float(abs(d_b) / 20), 3), 0.019)
    chk("the three first-order parts add to +-1.194", round(float(abs(d_r) / 2 + abs(d_f) / 2 + abs(d_b) / 20), 3), 1.194)
    chk("the interval of the rescale runs from -39.9015 to -37.5132 (corner search)", (round(float(lo), 4), round(float(hi), 4)), (-39.9015, -37.5132))
    chk("the worst corner is 1.198 below and 1.191 above the rescale -38.7038", (round(float(below), 3), round(float(above), 3)), (1.198, 1.191))
    truth("the bound is about +-1.19 to +-1.20 (the review's +-1.20)", F("1.19") <= above <= F("1.20") and F("1.19") <= below <= F("1.20"))
    truth("the modern -37.902 lies INSIDE the interval", lo < hg_f < hi)
    truth("Cavendish's -38 2/3 lies INSIDE the interval", lo < F(-116, 3) < hi)
    truth("the difference to the modern value (0.802) is inside the bound 1.198 of the three readings", abs(hg_f - t_true) < max_dev)
    truth("the difference of Cavendish's print to the modern value (0.765) is inside the bound", abs(hg_f - F(-116, 3)) < max_dev)
    chk("the modern value lies 0.389 below the top of the interval and 2.000 above the bottom",
        (round(float(hi - hg_f), 3), round(float(hg_f - lo), 3)), (0.389, 2.000))
    chk("the differences 0.765 and 0.802 are 0.64 and 0.67 of the bound 1.198",
        (round(float(abs(hg_f - F(-116, 3)) / max_dev), 2), round(float(abs(hg_f - t_true) / max_dev), 2)), (0.64, 0.67))
    # SymPy: the map is linear and exact at its fixed points
    tg, B, f0 = sp.symbols("t_G B f0")
    t = 32 + (tg - f0) * 180 / (B - f0)
    chk("SymPy: the map gives 32 at the freezing reading", sp.simplify(t.subs(tg, f0) - 32), 0)
    chk("SymPy: the map gives 212 at the boiling reading", sp.simplify(t.subs(tg, B) - (32 + 180)), 0)
    chk("SymPy: slope 180/(B-f0)", sp.simplify(sp.diff(t, tg) - sp.Rational(180) / (B - f0)), 0)
    val = t.subs({tg: -40, B: sp.Rational(2153, 10), f0: 32})
    chk("SymPy: -38.7037 at G = -40", float(val), float(t_true), tol=F(1, 10**9))


# --------------------------------------------------------------------------------------------- §3
def s3():
    chk("p. 305: 450 - 46 = 404", 450 - 46, 404)
    chk("p. 322, 4th experiment: 450 - (40 + 6) = 404", 450 - (40 + 6), 404)
    chk("p. 322, 4th experiment, with 5 degrees: 450 - (40 + 5) = 405", 450 - (40 + 5), 405)
    chk("p. 322, 1st experiment: 448 - (40 + 2 1/2) = 405 1/2", 448 - (40 + F(5, 2)), F(811, 2))
    chk("the least of the three is 404 ('at least equal to 404')", min(404, 405, F(811, 2)), 404)
    chk("footnote of p. 322: the true contraction 25 less: 404 - 25 = 379", 404 - 25, 379)
    chk("Albany Fort, p. 323: 490 - 40 = 450", 490 - 40, 450)
    chk("Braun's 544 with a contraction of 500: the mixture was 44 below nothing", 544 - 500, 44)
    chk("Braun's 556 with a contraction of 510: the mixture was 46 below nothing", 556 - 510, 46)
    chk("the two imply 4 and 6 degrees below -40", (544 - 500 - 40, 556 - 510 - 40), (4, 6))
    chk("1/23 = 0.04348", round(float(F(1, 23)), 5), 0.04348)


# --------------------------------------------------------------------------------------------- §4
def s4():
    lo, hi = F(7252, 1000), F(7294, 1000)
    d = hi - lo
    chk("tin densities 7,252 and 7,294 differ by 0,042", d, F(42, 1000))
    rel = d / lo
    chk("relative change 42/7252 = 0.0057915", round(float(rel), 7), 0.0057915)
    per_deg = rel / 66
    chk("per degree 0.0057915/66 = 8.775e-5", round(float(per_deg) * 1e5, 3), 8.775)
    chk("one degree is 1/11396 of the bulk (1/11,396)", round(float(1 / per_deg)), 11396)
    c500, c510 = per_deg * 500, per_deg * 510
    chk("by 500 degrees: 0.04388 = 1/22.79", (round(float(c500), 5), round(float(1 / c500), 2)), (0.04388, 22.79))
    chk("by 510 degrees: 0.04475 = 1/22.35", (round(float(c510), 5), round(float(1 / c510), 2)), (0.04475, 22.35))
    truth("1/22.79 lies inside 1/23.5 to 1/22.5 ('almost 1/23')", F(10, 235) <= c500 <= F(10, 225))
    truth("1/22.35 lies outside 1/23.5 to 1/22.5", not (F(10, 235) <= c510 <= F(10, 225)))
    # the data bound: each density printed to 3 decimals, half-unit 0.0005; the difference +-0.001
    d_lo, d_hi = F(41, 1000), F(43, 1000)
    r_lo, r_hi = d_lo / lo / 66 * 500, d_hi / lo / 66 * 500
    chk("the density difference 41 to 43 thousandths gives, at 500 degrees, 1/23.35 to 1/22.26",
        (round(float(1 / r_lo), 2), round(float(1 / r_hi), 2)), (23.35, 22.26))
    truth("the 500 against 510 difference is inside that data bound (1/22.35 lies between 1/23.35 and 1/22.26)", r_lo <= c510 <= r_hi)
    # the other choice of denominator
    chk("with 7294 as the denominator: 1/22.92 at 500 degrees", round(float(1 / (d / hi / 66 * 500)), 2), 22.92)
    # the same per-degree figure applied to Cavendish's own contraction
    chk("404 degrees give 1/28.2", round(float(1 / (per_deg * 404)), 1), 28.2)
    chk("379 degrees give 1/30.1", round(float(1 / (per_deg * 379)), 1), 30.1)


# --------------------------------------------------------------------------------------------- §5
def s5():
    xx = sp.symbols("x")
    fp = sp.solve(sp.Eq(xx, (50 + xx) * sp.Rational(155, 1700)), xx)[0]
    chk("fixed point (ball at -30 - x, air +20): x = 7750/1545 = 5.016", round(float(fp), 3), 5.016)
    fp25 = sp.solve(sp.Eq(xx, (55 + xx) * sp.Rational(155, 1700)), xx)[0]
    chk("fixed point with the air at 25 (p. 327: between 20 and 25): 5.518", round(float(fp25), 3), 5.518)
    corr = F(55) * 155 / 1700
    diff("p. 327 footnote: 'or 5 degrees' against 55 x 155/1700", 5, corr, F("0.0147"), tol=F(1, 10**4))
    chk("55 x 155 / 1700 = 5.0147", round(float(corr), 4), 5.0147)
    truth("5.0147 lies inside the half-unit 1/2 of the printed 5", abs(corr - 5) <= F(1, 2))
    chk("185 - 30 = 155 degrees of spirit in the tube above the mixture", 185 - 30, 155)
    chk("the heat of the spirit in the ball -35, the air above +20: 20 - (-35) = 55", 20 - (-35), 55)
    chk("p. 325: from +26 to -29: 26 + 29 = 55 degrees of cold", 26 + 29, 55)
    chk("-35 is 5 below -30 (the spirit thermometer at mercury's freezing, p. 321)", -30 - (-35), 5)
    chk("Hutchins's mixtures went at most 6 below that point (p. 325): 6 - 5 = 1", 6 - 5, 1)
    chk("p. 325: snow and acid, the heat rose from 28 to 51: 23 degrees", 51 - 28, 23)
    chk("the snow is one quarter of the acid by weight: 1/4", F(1, 4), F(25, 100))


# --------------------------------------------------------------------------------------------- §6
def s6():
    d, L, c, x = sp.symbols("delta L c x", positive=True)
    # water at d degrees below its freezing point; a part x freezes and gives x*L degrees (equal weights);
    # the whole mass is warmed by d degrees: c*d = x*L
    sol = sp.solve(sp.Eq(c * d, x * L), x)[0]
    chk("SymPy: the fraction frozen is x = c d / L", sp.simplify(sol - c * d / L), 0)
    chk("with c = 1, L = 150: 1 degree gives x = 1/150", sol.subs({c: 1, L: 150, d: 1}), sp.Rational(1, 150))
    chk("with c = 1, L = 150: 2 degrees give x = 1/75", sol.subs({c: 1, L: 150, d: 2}), sp.Rational(1, 75))
    chk("1/150 = 0.0067 and 2/150 = 0.0133", (round(1 / 150, 4), round(2 / 150, 4)), (0.0067, 0.0133))
    chk("SymPy: x increases with d (the footnote of p. 311)", sp.diff(sol, d).subs({c: 1, L: 150}), sp.Rational(1, 150))
    chk("x = 1 at d = L = 150: no more than 150 degrees below freezing", sp.solve(sp.Eq(sol, 1), d)[0].subs({c: 1, L: 150}), 150)
    chk("p. 317: 400/150 = 2.67, between 2 and 3 ('two or three times')", round(400 / 150, 2), 2.67)
    truth("2 < 400/150 < 3", 2 < F(400, 150) < 3)


# --------------------------------------------------------------------------------------------- §7
def s7():
    lf, cw = F("333.55"), F("4.186")       # [assumption] modern: J/g and J/(g K)
    k = lf / cw
    chk("modern reference: 333.55/4.186 = 79.68 K of water per unit mass", round(float(k), 2), 79.68)
    f = k * F(9, 5)
    chk("in Fahrenheit-degree units: 143.4", round(float(f), 1), 143.4)
    f2 = lf / F("4.2177") * F(9, 5)
    chk("with c = 4.2177 (water at 0 C): 142.4", round(float(f2), 1), 142.4)
    chk("Black 140 against 143.4: 0.976", round(float(F(140) / f), 3), 0.976)
    chk("Wilke 130 against 143.4: 0.906", round(float(F(130) / f), 3), 0.906)
    chk("Cavendish 150 against 143.4: 1.046", round(float(F(150) / f), 3), 1.046)
    chk("Wilcke's 72 on the 100-part scale = 129.6 F-degree units", F(72) * 9 / 5, F("129.6"))
    diff("Cavendish's printed 130 for Wilke against 72 x 9/5", 130, F("129.6"), F("-0.4"), tol=F(1, 10**6))
    chk("the ratio 150/140 = 1.071 and 150/130 = 1.154", (round(float(F(150, 140)), 3), round(float(F(150, 130)), 3)), (1.071, 1.154))
    chk("as fractions of the 180 degrees from ice to boiling water: 150, 140, 130, modern 143.4",
        tuple(round(float(v / 180), 3) for v in (F(150), F(140), F(130), f)), (0.833, 0.778, 0.722, 0.797))


if __name__ == "__main__":
    for fn in (s1, s2, s3, s4, s5, s6, s7):
        fn()
    for n in NOTES:
        print(n)
    if FAILS:
        for m in FAILS:
            print("FAIL", m)
        raise SystemExit(f"FAIL ({len(FAILS)} of {N} checks)")
    print(f"{N} checks")
    print("PASS")

