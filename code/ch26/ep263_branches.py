"""Chapter 26, section 26.3: every number of the text, and checks of its theorems. Writes no file."""

from datetime import date
from fractions import Fraction as F
import math

import sympy as sp


def close(a, b, tol=1e-9):
    assert abs(a - b) <= tol, (a, b)


def bisect(f, lo, hi):
    flo = f(lo)
    assert flo * f(hi) <= 0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if (f(mid) > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def dates():
    born, died = date(1822, 2, 16), date(1892, 5, 8)
    assert born.strftime("%A") == "Saturday" and died.strftime("%A") == "Sunday"
    age = lambda d: d.year - born.year - ((d.month, d.day) < (born.month, born.day))
    assert age(date(1862, 6, 9)) == 40 and age(date(1871, 8, 3)) == 49 and age(died) == 70
    assert date(1871, 8, 3).strftime("%A") == "Thursday"
    assert 1871 - 1862 == 9 and 1870 - 1861 == 9
    assert 1873 - 1869 == 4 and 1871 - 1869 == 2  # four years before the thesis; two after the lecture
    assert (date(1871, 8, 10) - date(1871, 8, 3)).days == 7
    close((213 - 32) * 5 / 9, 100.556, 1e-3)
    close((220 - 32) * 5 / 9, 104.444, 1e-3)


def stability_identities():
    v, t, p0 = sp.symbols("v T p0", positive=True)
    u, s = sp.Function("u")(v, t), sp.Function("s")(v, t)
    f = u - t * s
    total = s - (u + p0 * v) / t
    assert sp.simplify(total + (f + p0 * v) / t) == 0
    x = sp.symbols("x")
    # quartic and cubic: second derivative zero, one minimum and one not
    assert sp.diff(x**4, x, 2).subs(x, 0) == 0 and sp.diff(x**3, x, 2).subs(x, 0) == 0
    assert all(h**4 > 0 for h in (-0.1, 0.1)) and (-0.1)**3 < 0 < 0.1**3
    # constant-pressure section: dv/dT = -p_T / p_v
    a, b, T = sp.symbols("a b T")
    pressure = a * T + b * x
    volume = sp.solve(sp.Symbol("P") - pressure, x)[0]
    assert sp.simplify(sp.diff(volume, T) + sp.diff(pressure, T) / sp.diff(pressure, x)) == 0


def worked_example():
    """Invented cubic isotherm p = p* - x(x^2-1), x = v - v*; g = x^4/4 - x^2/2 + D x."""
    g = lambda x, D: x**4 / 4 - x**2 / 2 + D * x
    curv = lambda x: 3 * x**2 - 1
    assert [curv(x) for x in (-1, 0, 1)] == [2, -1, 2]
    assert [g(x, 0) for x in (-1, 0, 1)] == [-0.25, 0, -0.25]
    D = 0.2
    cubic = lambda x: x**3 - x + D
    roots = [bisect(cubic, -2, -0.6), bisect(cubic, -0.5, 0.5), bisect(cubic, 0.6, 2)]
    for r, shown in zip(roots, (-1.088, 0.209, 0.879)):
        close(r, shown, 5e-4)
    for r, value, c in zip(roots, (-0.4592, 0.0204, -0.0613), (2.55, -0.87, 1.32)):
        close(g(r, D), value, 5e-5)
        close(curv(r), c, 5e-3)
    close(2 / (3 * math.sqrt(3)), 0.3849, 5e-5)
    close(1 / math.sqrt(3), 0.5774, 5e-5)
    # rigid vessel at x = 0: f(x) = x^4/4 - x^2/2 (linear term cancels)
    f = lambda x: x**4 / 4 - x**2 / 2
    close(round(g(roots[0], D), 3) - round(g(roots[2], D), 3), -0.398, 1e-9)
    # proposed problem, x0 = 0.7
    assert -(3 * F(7, 10)**2 - 1) == F(-47, 100)
    assert F(85, 100) - F(15, 100) == F(7, 10)
    assert f(0.7) - (-0.25) > 0 and abs(f(0.7) + 0.184975) < 1e-12 and abs(f(0.7) + 0.25 - 0.065025) < 1e-12
    for d in (0.01, 0.5, 1.0, 1.4):
        close(f(d) + f(-d) - 2 * f(0), d**4 / 2 - d**2)
        assert f(d) + f(-d) < 0
    assert f(1.5) + f(-1.5) > 0 and abs(math.sqrt(2) - 1.414) < 1e-3
    # x0 = 0.8: stable against small equal splits, not against a finite one
    x0 = F(4, 5)
    fx = lambda x: x**4 / 4 - x**2 / 2
    assert -(3 * x0**2 - 1) == F(-23, 25)
    assert fx(x0) == F(-136, 625) and float(fx(x0)) == -0.2176
    share = (x0 + 1) / 2
    assert share == F(9, 10) and (1 - share) * -1 + share * 1 == x0
    assert fx(F(1)) == F(-1, 4) < fx(x0)
    assert fx(x0) - fx(F(1)) == F(81, 2500)
    for d in (0.01, 0.1):
        assert fx(float(x0) + d) + fx(float(x0) - d) > 2 * fx(float(x0))


def turning_tangent():
    """p_v = c t - k x^2/2 with t = Tc - T: two turning points below Tc."""
    c, k = 2.0, 3.0
    for t in (1e-2, 1e-4):
        root = math.sqrt(2 * c * t / k)
        pv = lambda x: c * t - k * x**2 / 2
        assert pv(0) > 0 and pv(2 * root) < 0
        close(pv(root), 0, 1e-12)


def coexistence(t):
    """Unnamed test isotherm (reduced cubic form) used only to test the path theorem."""
    p = lambda v: 8 * t / (3 * v - 1) - 3 / v**2
    dp = lambda v: -24 * t / (3 * v - 1)**2 + 6 / v**3
    a, b = bisect(dp, 0.34, 1), bisect(dp, 1, 50)
    liq = lambda P: bisect(lambda v: p(v) - P, 0.3334, a)
    gas = lambda P: bisect(lambda v: p(v) - P, b, 1e5)
    H = lambda v: 8 * t / 3 * math.log(3 * v - 1) + 3 / v
    area = lambda P: H(gas(P)) - H(liq(P)) - P * (gas(P) - liq(P))
    P = bisect(area, max(p(a), 1e-6) + 1e-9, p(b) - 1e-9)
    return P, liq(P), gas(P)


def path_theorem():
    temps = [0.85 + 0.01 * i for i in range(15)]
    data = [coexistence(t) for t in temps]
    ps = [d[0] for d in data]
    assert all(a < b for a, b in zip(ps, ps[1:])) and ps[-1] < 1
    assert all(a[1] < b[1] and a[2] > b[2] for a, b in zip(data, data[1:]))
    T1, T2 = 0.85, 1.1
    low, high = 0.5 * ps[0], 1.2
    line = lambda t: coexistence(t)[0]
    for t in temps:
        assert low < line(t) < high
    v1, v2 = 1.1 * data[0][2], 0.9 * data[0][1]
    for _, vl, vg in data:
        assert v1 > vg and v2 < vl
    assert T1 < 1 < T2


def cohesion():
    water, ether = F("15.33") / F("0.0282"), F("5.35") / F("0.0280")
    assert round(float(water), 2) == 543.62 and round(float(ether), 2) == 191.07
    assert int(water) == 543 and round(water) == 544
    assert round(float(water - F("543")), 1) == 0.6
    sicl = F("20.4") + F("2.72") / F("0.0142")
    assert round(float(sicl), 2) == 211.95 and round(sicl) == 212
    assert (235 - 212, 240 - 212) == (23, 28)
    ratios = [F(a) / F(b) for a in ("15.325", "15.335") for b in ("0.02815", "0.02825")]
    assert round(float(min(ratios)), 2) == 542.48 and round(float(max(ratios)), 2) == 544.76
    assert round(float(water - 80), 2) == 463.62 and 80 - 8 == 72
    assert round(float((water - 80) / 72), 2) == 6.44
    # later critical temperatures (NIST WebBook: 647 K water, 467 K ether)
    assert round(647 - 273.15) == 374 and round(467 - 273.15) == 194
    assert round(float(water) - (647 - 273.15)) == 170
    assert round((467 - 273.15) - float(ether)) == 3
    # a law equal to the line on the data and zero at any chosen tstar between 80 and A/B
    A, B = 15.33, 0.0282
    for tstar in (100.0, 374.0, 540.0):
        law = lambda t: A - B * t - (A - B * tstar) * (max(t - 80, 0) / (tstar - 80))**3
        close(law(tstar), 0)
        close(law(50), A - B * 50)
        assert A - B * tstar > 0


if __name__ == "__main__":
    dates()
    stability_identities()
    worked_example()
    turning_tangent()
    path_theorem()
    cohesion()
    print("PASS")
