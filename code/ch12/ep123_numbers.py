"""Chapter 12, episode 12.3 (Petit 1818, Annales de chimie et de physique 8, pp. 287 to 305): every number printed in ch12/ep123.md.
Run from ROOT:   python -X utf8 -I code/ch12/ep123_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of every printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Sections: A dates, weekdays, ages, intervals; B the equations (1) to (3) of pp. 291 to 293 and the three laws;
C the steam, 17 kg m; D the air, 2500 g, 0m,0375, 1925 dm3, 72.2 kg m, the ratio; E Layer 2: the work as p dV;
F the paddle wheel, pp. 298 to 299."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F
import sympy as sp

FAILS = []
N = 0
OUT = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def chk(label, got, want, tol=0):
    truth(label, abs(F(got) - F(want)) <= F(tol))


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    nd = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** nd)


def box(fn, ins):
    """value at the printed inputs, and the minimum and maximum over all corners of the half-unit box.
    ins: printed strings (each has its half-unit) or (value, 0) for a definition."""
    v = [F(x[0]) if isinstance(x, tuple) else D(x) for x in ins]
    h = [F(x[1]) if isinstance(x, tuple) else hw(x) for x in ins]
    c = fn(*v)
    lo = hi = c
    free = [i for i, x in enumerate(h) if x != 0]
    for s in itertools.product([-1, 1], repeat=len(free)):
        w = list(v)
        for i, sg in zip(free, s):
            w[i] = v[i] + sg * h[i]
        r = fn(*w)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(printed, c, lo, hi):
    """H: print inside the half-unit of its last digit of the computed value; U: inside one unit; D: inside the data bound"""
    p, hp, g = D(printed), hw(printed), ""
    d = abs(c - p)
    if d <= hp:
        g += "H"
    elif d <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    mo = 0
    while add_ym(d1, y, mo + 1) <= d2:
        mo += 1
    return y, mo, (d2 - add_ym(d1, y, mo)).days


def wd(d):
    return d.strftime("%A")


# --------------------------------------------------------------------------------------------------------------------------
# A. dates
# --------------------------------------------------------------------------------------------------------------------------
def secA():
    prize = date(1818, 3, 16)
    cahier = date(1818, 7, 27)        # the paper of Thenard in the same cahier: "Lu a l'Academie des Sciences le 27 juillet 1818"
    arrival = date(1818, 8, 24)       # Berzelius reaches Paris (sheet BZ10 / BT12, type R)
    born = date(1791, 10, 2)
    wife = date(1817, 4, 5)
    philo = date(1818, 2, 21)
    died = date(1820, 6, 21)
    for d, name in [(prize, "Monday"), (cahier, "Monday"), (arrival, "Monday"), (born, "Sunday"), (wife, "Saturday"),
                    (philo, "Saturday"), (died, "Wednesday")]:
        truth("weekday of %s is %s" % (d, name), wd(d) == name)
    chk("prize to the cahier of 27 July: 133 days", (cahier - prize).days, 133)
    chk("cahier to the arrival of Berzelius: 28 days", (arrival - cahier).days, 28)
    chk("prize to arrival: 161 days", (arrival - prize).days, 161)
    chk("cahier to the memoir of Mon. 12 April 1819: 259 days", (date(1819, 4, 12) - cahier).days, 259)
    truth("12 April 1819 is a Monday", wd(date(1819, 4, 12)) == "Monday")
    chk("wife's death to the cahier: 478 days", (cahier - wife).days, 478)
    chk("Societe philomathique to the cahier: 156 days", (cahier - philo).days, 156)
    chk("cahier to the death of Petit: 695 days", (died - cahier).days, 695)
    chk("death of Petit to the notice of Biot, Thu. 15 Feb 1821: 239 days", (date(1821, 2, 15) - died).days, 239)
    truth("15 Feb 1821 is a Thursday", wd(date(1821, 2, 15)) == "Thursday")
    a = ymd(born, cahier)
    truth("Petit on 27 July 1818: 26 y 9 m 25 d", a == (26, 9, 25))
    b = ymd(born, prize)
    truth("Petit on 16 March 1818: 26 y 5 m 14 d", b == (26, 5, 14))
    c = ymd(born, died)
    truth("Petit at death: 28 y 8 m 19 d (Biot: vingt-neuf ans)", c == (28, 8, 19))
    chk("Biot: 'seize mois' after the marriage of Nov. 1814 to the death of 5 Apr 1817 is about 29 months",
        (wife.year - 1814) * 12 + wife.month - 11, 29)
    say("A: 16 Mar 1818 Mon; 27 Jul 1818 Mon; 24 Aug 1818 Mon; 133 d and 28 d (161 d); Petit 27 Jul 1818 aged", a,
        "; 478 d after 5 Apr 1817 (Sat); 156 d after 21 Feb 1818 (Sat); 695 d before 21 Jun 1820 (Wed); age at death", c)


# --------------------------------------------------------------------------------------------------------------------------
# B. equations (1) to (3) and the three laws (pp. 291 to 293), SymPy
# --------------------------------------------------------------------------------------------------------------------------
def secB():
    x, a, b, h, hp, g, dl, m = sp.symbols("x a b h hp g delta m", positive=True)
    # the pressure of the fluid at length x (Mariotte: elasticity h a / x), as a height of water; force on the piston g delta b h a / x
    # equation of motion m v dv = g delta b (h a / x) dx   (p. 291); v = 0 at x = a
    v2 = 2 * g * dl * h * a * b * sp.log(x / a) / m                    # (1): m v^2 = 2 g delta h a b log(x/a)
    truth("(1): d(m v^2 / 2)/dx = g delta b h a / x", sp.simplify(sp.diff(m * v2 / 2, x) - g * dl * b * h * a / x) == 0)
    truth("(1): v = 0 at x = a", sp.simplify(v2.subs(x, a)) == 0)
    v2b = 2 * g * dl * b * (h * a * sp.log(x / a) - hp * (x - a)) / m  # (2): external pressure hp
    truth("(2): d(m v^2 / 2)/dx = g delta b (h a / x - hp)", sp.simplify(sp.diff(m * v2b / 2, x) - g * dl * b * (h * a / x - hp)) == 0)
    truth("(2): v = 0 at x = a", sp.simplify(v2b.subs(x, a)) == 0)
    v2c = 2 * g * dl * b * (h - hp) * (x - a) / m                      # (3): internal pressure kept at h
    truth("(3): d(m v^2 / 2)/dx = g delta b (h - hp)", sp.simplify(sp.diff(m * v2c / 2, x) - g * dl * b * (h - hp)) == 0)
    truth("(3): v = 0 at x = a", sp.simplify(v2c.subs(x, a)) == 0)
    # law 3: m v^2 = 2 g (h - hp) M_w with M_w = delta b (x - a) the mass of water of the volume b (x - a) travelled by the piston
    Mw = dl * b * (x - a)
    truth("law 3: m v^2 = 2 g (h - hp) M_w", sp.simplify(m * v2c - 2 * g * (h - hp) * Mw) == 0)
    # the effect g M H and the force vive M V^2 with V^2 = 2 g H (p. 289)
    M, H, V = sp.symbols("M H V", positive=True)
    truth("effect: M V^2 = 2 g M H when V^2 = 2 g H", sp.simplify(M * V ** 2 - 2 * g * M * H).subs(V, sp.sqrt(2 * g * H)) == 0)
    # law 1 in volume: the work of (1) from x = a to x: m v^2 = 2 g h M_a log(x/a) with M_a = delta a b the mass of water of the volume a b
    truth("law 1: m v^2 = 2 g h (delta a b) log(x/a): water of volume a log(x/a) raised to h",
          sp.simplify(m * v2 - 2 * g * h * (dl * b * (a * sp.log(x / a)))) == 0)
    # (1) is the isothermal work of a gas: integral of p dV from a to x with p = p0 a / x is p0 a log(x/a)
    p0 = sp.symbols("p0", positive=True)
    truth("(1) is the integral of p dx with p = p0 a/x", sp.simplify(sp.integrate(p0 * a / x, (x, a, sp.Symbol("X", positive=True))) - p0 * a * sp.log(sp.Symbol("X", positive=True) / a)) == 0)
    say("B: (1), (2), (3) and the laws 1 and 3 verified by SymPy")


# --------------------------------------------------------------------------------------------------------------------------
# C. the steam: 17 kg m (p. 294)
# --------------------------------------------------------------------------------------------------------------------------
def secC():
    # 10 m of water: 1000 cm of water of 1 g per cm3 on 1 cm2 is 1000 g = 1 kg on each cm2
    chk("a column of water 10 m high on 1 cm2 weighs 1 kg", F(1000) * 1 * 1 / 1000, 1)
    # the force vive of law 3 with h - h' = 10 m (condensation to vacuum, h' = 0) and the volume 1700 cm3: weight 1.7 kg raised 10 m
    w = F(1700, 1000) * 10                      # kg m (1700 cm3 = 1.7 dm3 = 1.7 kg of water)
    chk("steam: 1.7 kg x 10 m = 17 kg m", w, 17)
    chk("17 kg raised 1 m is 17 kg m", 17 * 1, w)
    # sensitivity: 1700 is 'a-peu-pres'; the half-unit of a hundred is 50 cm3
    c, lo, hi = box(lambda v: v / 1000 * 10, [(1700, 50)])
    truth("sensitivity of 17 to 'a-peu-pres 1700' (half-unit 50 cm3): 16.5 to 17.5", (lo, hi) == (F(33, 2), F(35, 2)))
    c2, lo2, hi2 = box(lambda v: v / 1000 * 10, ["1700"])
    say("C: steam", w, "kg m; formal half-unit of the digit 1700: ", float(lo2), float(hi2), "; sensitivity at half-unit 50 cm3:", float(lo), float(hi))
    return w


# --------------------------------------------------------------------------------------------------------------------------
# D. the air and the ratio
# --------------------------------------------------------------------------------------------------------------------------
def secD(w_steam):
    c, lo, hi = box(lambda q, s: q / s, ["666", "0.267"])
    say("D: 666/0.267 =", float(c), "bound", float(lo), float(hi))
    truth("666/0.267 = 2494.38", abs(float(c) - 2494.382) < 0.001)
    truth("the printed 2500 is inside the data bound 2487.85 to 2500.94 of 666/0.267, 5.62 g above the centre (flag D only)",
          lo <= 2500 <= hi and abs(float(lo) - 2487.8505) < 1e-3 and abs(float(hi) - 2500.9381) < 1e-3
          and abs(float(2500 - c) - 5.618) < 0.001 and flags("2500", c, lo, hi) == "D")
    say("D: 2500 against 2494.38: difference", float(2500 - c), "g,", float((2500 - c) / c * 100), "per cent; bound", float(lo), float(hi))
    # the rise of elasticity 10 m / 267
    dp = F(10, 267)
    truth("10/267 = 0.037453 m (print 0m,0375)", abs(float(dp) - 0.0374532) < 1e-7)
    c, lo, hi = box(lambda e: 10 * e, [(F(1, 267), 0)])
    say("D: 10 m / 267 =", float(dp), "; the print 0.0375 differs by", float(F("0.0375") - dp), "m (", float((F("0.0375") - dp) / dp * 100), "per cent)")
    truth("the print 0.0375 is inside the half-unit of its last digit of 10/267 (flag H)", abs(F("0.0375") - dp) <= hw("0.0375"))
    # the coefficient 0.00375 gives the print exactly
    chk("10 m x 0.00375 = 0.0375 exactly", F(10) * F("0.00375"), F("0.0375"))
    chk("1 / 0.00375 = 266.67", 1 / F("0.00375"), F("266.6667"), F("0.0001"))
    chk("1925 x 10 x 0.00375 = 72.1875", F(1925) * 10 * F("0.00375"), F("72.1875"))
    chk("0.00375 against 1/267: 0.125 per cent", (F("0.00375") - F(1, 267)) / F(1, 267) * 100, F("0.125"), F("0.001"))
    # 1/267 as the coefficient
    chk("1/267 = 0.003745", F(1, 267), F("0.0037453"), F("0.0000001"))
    # the volume: 2500 g at 770 cm3 per g is 1925 dm3
    chk("770 cm3 per g x 2500 g = 1925 dm3", F(2500) * 770 / 1000, 1925)
    chk("1925 dm3 / 2500 g = 0.770 dm3 per g", F(1925, 2500), F("0.77"))
    chk("1 g of air takes 770 cm3, 1 g of water 1 cm3: ratio 770", F(770), 770 * F(1))
    chk("mass of air per dm3: 2500 g / 1925 dm3 = 1.2987 g", F(2500, 1925), F("1.2987013"), F("0.0000001"))
    # the work, the printed chain
    c, lo, hi = box(lambda v, e: v * e, ["1925", "0.0375"])
    g = flags("72.2", c, lo, hi)
    truth("1925 x 0.0375 = 72.1875", c == F("72.1875"))
    truth("data bound of 72.2: 72.0725 to 72.3025 (exact 72.072525 to 72.302525)", (lo, hi) == (F("72.072525"), F("72.302525")))
    truth("print 72.2 flags H and D", g == "HD")
    say("D: 1925 x 0.0375 =", float(c), "bound", float(lo), float(hi), "flags", g)
    w_exact = F(1925) * dp
    truth("with 10/267: 72.097", abs(float(w_exact) - 72.0974) < 1e-4)
    say("D: with 10/267", float(w_exact), "; difference from the print", float(F("72.2") - w_exact))
    # the sensitivity to the mass: 2494.38 g instead of 2500 g (volume scaled by 2494.382/2500), with 10/267
    m_air = F(666) / D("0.267")
    v_air = m_air * F(770, 1000)
    w_unr = v_air * dp
    truth("unrounded chain: 1920.67 dm3 and 71.94 kg m", abs(float(v_air) - 1920.675) < 0.001 and abs(float(w_unr) - 71.9355) < 0.001)
    say("D: unrounded chain: volume", float(v_air), "dm3; work", float(w_unr), "kg m")
    # the three values of the work are a sensitivity (premise: which roundings are kept)
    vals = [F("72.2"), F("72.1875"), w_exact, w_unr]
    say("D: sensitivity of the work over the roundings", [float(x) for x in vals], "spread", float(max(vals) - min(vals)), "per cent of 72.2",
        float((max(vals) - min(vals)) / F("72.2") * 100))
    # the ratio
    r = F("72.2") / 17
    chk("72.2 / 17 = 4.247", r, F("4.2470588"), F("0.0000001"))
    rc, rlo, rhi = box(lambda a, b: a / b, ["72.2", "17"])
    say("D: ratio", float(rc), "bound", float(rlo), float(rhi))
    truth("the ratio exceeds 4 at every corner of the box of the printed inputs 72.2 and 17", rlo > 4)
    for w in vals:
        truth("ratio of %s to 17 above 4" % float(w), w / 17 > 4)
    say("D: ratios 72.097/17 =", float(w_exact / 17), "; 71.94/17 =", float(w_unr / 17))
    return w_exact, w_unr


# --------------------------------------------------------------------------------------------------------------------------
# E. Layer 2: the work as p dV for heating at constant pressure
# --------------------------------------------------------------------------------------------------------------------------
def secE():
    p, V, T, a = sp.symbols("p V T a", positive=True)
    # Gay-Lussac: at constant pressure the volume grows by V a per degree; at constant volume the pressure by p a per degree (same a)
    dV = V * a
    dp = p * a
    truth("p dV = V dp when dV/V = dp/p", sp.simplify(p * dV - V * dp) == 0)
    # the numbers: p = 10 m of water, V = 1925 dm3, a = 1/267 per degree, one degree
    w1 = F(10) * F(1925) / 267
    w2 = F(1925) * F(10, 267)
    truth("p dV with dV = V/267 equals V x (p/267): 72.097", w1 == w2 and abs(float(w1) - 72.0974) < 1e-4)
    chk("dV = 1925/267 = 7.2097 dm3", F(1925, 267), F("7.2097378"), F("0.0000001"))
    # law 3 read with dp = 10/267 m and the volume 1925 dm3 gives the same number as the work p dV of an expansion by V/267 at p = 10 m
    # (the equal numbers; the two readings are different processes; Layer 2 states the premise a_p = a_V)
    say("E: p dV at p = 10 m, dV = 1925/267 dm3 =", float(w1), "kg m (= 1925 x 10/267)")


# --------------------------------------------------------------------------------------------------------------------------
# F. the paddle wheel
# --------------------------------------------------------------------------------------------------------------------------
def secF():
    x, u, M = sp.symbols("x u M", positive=True)
    f = M * u ** 2 - M * x ** 2 - M * (u - x) ** 2
    sol = sp.solve(sp.diff(f, x), x)
    truth("stationary point x = u/2", sol == [u / 2])
    truth("value M u^2 / 2", sp.simplify(f.subs(x, u / 2) - M * u ** 2 / 2) == 0)
    truth("second derivative -4 M", sp.diff(f, x, 2) == -4 * M)
    truth("f simplifies to 2 M x (u - x)", sp.expand(f - 2 * M * x * (u - x)) == 0)
    truth("f(0) = 0 and f(u) = 0", f.subs(x, 0) == 0 and f.subs(x, u) == 0)
    # Layer 2: the shock of the water (mass M, speed u) on a paddle of mass P, speed x, without elasticity
    P, w = sp.symbols("P w", positive=True)
    wf = (M * u + P * x) / (M + P)
    loss = sp.Rational(1, 2) * M * u ** 2 + sp.Rational(1, 2) * P * x ** 2 - sp.Rational(1, 2) * (M + P) * wf ** 2
    truth("inelastic shock: loss of kinetic energy = 1/2 mu (u - x)^2 with mu = M P/(M + P)", sp.simplify(loss - sp.Rational(1, 2) * (M * P / (M + P)) * (u - x) ** 2) == 0)
    truth("limit P -> oo: mu -> M and the common speed -> x", sp.limit(M * P / (M + P), P, sp.oo) == M and sp.limit(wf, P, sp.oo) == x)
    truth("half of M u^2 is the ratio 1/2 of the force vive M u^2 of the current", sp.simplify(f.subs(x, u / 2) / (M * u ** 2)) == sp.Rational(1, 2))
    say("F: f = M u^2 - M x^2 - M (u-x)^2 = 2 M x (u-x); maximum at u/2 of M u^2/2; f'' = -4M")


def main():
    secA()
    secB()
    w = secC()
    secD(w)
    secE()
    secF()
    print("\n".join(OUT))
    print("checks:", N)
    if FAILS:
        print("FAILED:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
