"""Every computed number of section 26.8. Writes no file; ends with PASS."""

from datetime import date, datetime
import math
import random

import sympy as sp


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y)
    return x


def bisect(f, lo, hi, n=80):
    flo = f(lo)
    assert flo * f(hi) < 0, (lo, hi)
    for _ in range(n):
        mid = (lo + hi) / 2
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
    return (lo + hi) / 2


def pr(v, t):
    return 8 * t / (3 * v - 1) - 3 / v**2


def coexistence(t):
    """Equal areas in reduced van der Waals units: (p_s, v_l, v_g)."""
    dp = lambda v: -24 * t / (3 * v - 1) ** 2 + 6 / v**3
    s1, s2 = bisect(dp, 0.34, 1.0), bisect(dp, 1.0, 50.0)

    def roots(p):
        return (bisect(lambda v: pr(v, t) - p, 1 / 3 + 1e-9, s1),
                bisect(lambda v: pr(v, t) - p, s2, 1e9))

    def area(p):
        v1, v2 = roots(p)
        prim = lambda v: 8 * t / 3 * math.log(3 * v - 1) + 3 / v - p * v
        return prim(v2) - prim(v1)

    p = bisect(area, max(pr(s1, t), 1e-6) + 1e-9, pr(s2, t) - 1e-9)
    return (p, *roots(p))


def reduced_law():
    a, b, R, v, T = sp.symbols("a b R v T", positive=True)
    pc, vc, Tc = a / (27 * b**2), 3 * b, 8 * a / (27 * R * b)
    p_r, v_r, T_r = sp.symbols("p_r v_r T_r", positive=True)
    lhs = (pc * p_r + a / (vc * v_r) ** 2) * (vc * v_r - b)
    assert sp.simplify(lhs / (a / (27 * b)) - (p_r + 3 / v_r**2) * (3 * v_r - 1)) == 0
    assert sp.simplify(R * Tc * T_r / (a / (27 * b)) - 8 * T_r) == 0
    red = 8 * T_r / (3 * v_r - 1) - 3 / v_r**2
    at = {v_r: 1, T_r: 1}
    assert [red.subs(at), sp.diff(red, v_r).subs(at), sp.diff(red, v_r, 2).subs(at)] == [1, 0, 0]
    prim = 8 * T_r / 3 * sp.log(3 * v_r - 1) + 3 / v_r
    assert sp.simplify(sp.diff(prim, v_r) - red) == 0
    assert sp.simplify(pc * vc / (R * Tc)) == sp.Rational(3, 8)
    p09 = coexistence(0.9)
    near(p09[0], 0.646998, 1e-6)
    near(p09[1], 0.603402, 1e-6)
    near(p09[2], 2.348842, 1e-6)
    print("Tr=0.9 p, vl, vg", p09)


def theorem_a():
    """Scaling identity and critical point for random constants."""
    random.seed(1)
    R = 8.314
    for _ in range(5):
        a, b = random.uniform(0.01, 2), random.uniform(1e-5, 1e-4)
        p = lambda v, T: R * T / (v - b) - a / v**2
        Pi = lambda x, th: th / (x - 1) - 1 / x**2
        v, T = b * random.uniform(1.5, 9), a / (b * R) * random.uniform(0.2, 2)
        near(p(v, T) / (a / b**2), Pi(v / b, b * R * T / a), 1e-9)
        pc, vc, Tc = a / (27 * b**2), 3 * b, 8 * a / (27 * R * b)
        near(p(1.7 * vc, 0.9 * Tc) / pc, pr(1.7, 0.9), 1e-9)
    x, th = sp.symbols("x th", positive=True)
    Pi = th / (x - 1) - 1 / x**2
    sol = sp.solve([sp.diff(Pi, x), sp.diff(Pi, x, 2)], [x, th], dict=True)
    assert sol == [{x: 3, th: sp.Rational(8, 27)}]
    assert Pi.subs(sol[0]) == sp.Rational(1, 27)
    # Boyle curve d(p v)/dv = 0 and inversion curve T p_T + v p_v = 0, limits at large volume
    boyle = sp.solve(sp.diff(x * Pi, x), th)[0]
    inv = sp.solve(th * sp.diff(Pi, th) + x * sp.diff(Pi, x), th)[0]
    assert sp.limit(boyle, x, sp.oo) == 1 and sp.limit(inv, x, sp.oo) == 2
    assert 1 / sp.Rational(8, 27) == sp.Rational(27, 8)
    assert 2 / sp.Rational(8, 27) == sp.Rational(27, 4)
    print("Boyle 27/8, inversion 27/4")
    # end-comment problem: Pi = tau exp(-1/(tau x))/(x-1)
    D = th * sp.exp(-1 / (th * x)) / (x - 1)
    at = {x: 2, th: sp.Rational(1, 4)}
    assert [sp.simplify(sp.diff(D, x, k).subs(at)) for k in (1, 2)] == [0, 0]
    near(float((D * x / th).subs(at)), 2 * math.exp(-2), 1e-12)
    near(2 * math.exp(-2), 0.2707, 5e-5)


def clausius():
    R, c, al, be = 1.00682 / 273, 2.0935, 0.000843, 0.000977
    g = al + be
    Tc = math.sqrt(8 * c / (27 * R * g))
    vc, pc = al + 2 * g, c / (27 * Tc * g**2)
    p = lambda v, T: R * T / (v - al) - c / (T * (v + be) ** 2)
    h = 1e-6
    near(p(vc, Tc), pc, 1e-9)
    near((p(vc + h, Tc) - p(vc - h, Tc)) / (2 * h) / (pc / vc), 0, 1e-3)
    near((p(vc + 1e-5, Tc) - 2 * p(vc, Tc) + p(vc - 1e-5, Tc)) / 1e-10 / (pc / vc**2), 0, 1e-2)
    near(Tc, 303.996, 2e-3)
    near(Tc - 273, 31.0, 0.01)
    near(pc, 77.0, 0.05)
    near(vc, 0.004483, 1e-6)
    ratio = pc * vc / (R * Tc)
    near(ratio, 0.30790, 1e-4)
    near(ratio, 3 / 8 - be / (8 * g), 1e-12)
    slope = Tc / pc * (p(vc, Tc + 1e-3) - p(vc, Tc - 1e-3)) / 2e-3
    near(slope, 7, 1e-6)
    print("Clausius Tc, t, pc, vc, ratio, slope", Tc, Tc - 273, pc, vc, ratio, slope)
    # shifted volume w = (v+beta)/(vc+beta) removes alpha and beta
    for al2, be2 in [(al, be), (0.0, 0.001), (0.001, 0.0), (0.0005, 0.002)]:
        g2 = al2 + be2
        Tc2 = math.sqrt(8 * c / (27 * R * g2))
        pc2 = c / (27 * Tc2 * g2**2)
        for w, t in [(2.0, 1.2), (0.6, 0.9)]:
            v = w * 3 * g2 - be2
            val = (R * t * Tc2 / (v - al2) - c / (t * Tc2 * (v + be2) ** 2)) / pc2
            near(val, 8 * t / (3 * w - 1) - 3 / (t * w**2), 1e-9)
    # volume in units of gamma = alpha + beta: 3 w_r minus the shift beta/gamma
    near((vc + 0.001) / g, 3 * (vc + 0.001 + be) / (vc + be) - be / g, 1e-9)
    # in v_r = v/vc the law differs between beta = 0 and alpha = 0
    w_of = lambda vr, al2, be2: (vr * (3 * al2 + 2 * be2) + be2) / (3 * (al2 + be2))
    red = lambda w, t: 8 * t / (3 * w - 1) - 3 / (t * w**2)
    x, y = red(w_of(2, 1, 0), 1.2), red(w_of(2, 0, 1), 1.2)
    near(w_of(2, 1, 0), 2, 1e-12)
    near(w_of(2, 0, 1), 5 / 3, 1e-12)
    assert abs(x - y) > 0.1
    print("Clausius p_r at v_r=2, T_r=1.2:", x, "(beta=0)", y, "(alpha=0)")
    # equal areas in w: f(w, t) = f_vdW(w, t^2) / t, one solution for every alpha, beta
    t = 0.85
    f = lambda w: 8 * t / (3 * w - 1) - 3 / (t * w**2)
    ps, w1, w2 = coexistence(t**2)  # vdW at temperature t^2
    near(f(w1), t**-1 * ps, 1e-9)
    near(f(w2), t**-1 * ps, 1e-9)
    print("Clausius common vapor-pressure curve at Tr=0.85:", ps / t)


def data_1880():
    e = 71.45 / 78.9
    near(e * 36.9, 33.42, 0.01)
    near((273 + 150) / 428.4, 0.987, 5e-4)
    near((273 + 183.3) / 463, 0.986, 6e-4)
    near(36.9 * 760 / 73, 384, 0.5)
    near(36.9 * 760 / 72, 389.5, 0.1)
    near((273 + 16.9) / 463, 0.625, 2e-3)
    T = 0.625 * 303.9
    near(T - 273, -83.1, 0.1)
    near(-79 - (1.2 - 1) * (-73.3 + 79) / (1.8 - 1.2), -80.9, 0.05)
    ether = [184, 286, 432, 634, 907, 1264]
    water = [1920, 2917, 4330, 6250, 8800, 12050]
    r = [w / x for w, x in zip(water, ether)]
    assert [round(k, 2) for k in r] == [10.43, 10.2, 10.02, 9.86, 9.7, 9.53]
    near(7.55 * 36.9, 278.6, 0.05)
    for tw, te in zip([128, 142.7, 157.4, 172.1, 186.8, 201.5], range(0, 60, 10)):
        near((273 + te) * 683 / 463 - 273 - tw, 1.8, 0.2)   # the print lies about 1.8 K low
    print("water/ether pressure ratios", [round(k, 2) for k in r], "CO2 t", T - 273)


def nobel():
    near(3 / math.sqrt(2), 2.121, 5e-4)
    near(3 / (8 * math.sqrt(2)), 0.2652, 5e-5)
    near(1 / 3.77, 0.2653, 5e-5)
    near(3 / 8 * 3.77, 1.41, 5e-3)


def leiden():
    ratios = [100 / 7, 100 / 5]
    assert [round(x) for x in ratios] == [14, 20]
    pc = lambda T, b: T / (273 * 8 * b)
    near(pc(5.5, 0.0005), 5.04, 5e-3)
    near(5.5 / (2184 * 7), 0.00036, 5e-6)
    table = {b: [round(pc(T, b), 2) for T in (5, 5.5, 6)] for b in (0.0005, 0.0007)}
    assert table == {0.0005: [4.58, 5.04, 5.49], 0.0007: [3.27, 3.6, 3.92]}
    bH = [2 * 5.5 / (2184 * 5), 3 * 5.5 / (2184 * 7)]
    near(bH[0], 0.00101, 5e-6)
    near(bH[1], 0.00108, 5e-6)
    near(27 / 8 * 5.3, 17.9, 0.05)
    near(27 / 4 * 5.3, 35.8, 0.05)
    near(15 / 5.3, 2.83, 5e-3)
    Tc = lambda a, b: 8 * 273 * a / (27 * b)
    near(Tc(5e-5, 7e-4), 5.78, 5e-3)
    near(Tc(5e-5, 1e-3), 4.04, 5e-3)
    near(Tc(5e-5, 8e-4), 5.06, 5e-3)
    for b, p in ((7e-4, 3.78), (8e-4, 2.89), (1e-3, 1.85)):
        near(5e-5 / (27 * b**2), p, 5e-3)
    near(0.0007 / 0.0005, 1.4, 1e-12)
    v = 2 * 2.01 / (22410 * 0.15)
    near(v, 0.00120, 5e-6)
    out = []
    for t in (4.5 / 5.3, 4.3 / 5.2, 0.85):
        p, vl, vg = coexistence(t)
        out.append((t, p, 3 * vl, vg / vl, v / (3 * vl)))
    near(out[0][2], 1.66, 0.006)
    near(out[0][4], 0.00072, 5e-6)
    near(out[1][4], 0.00074, 5e-6)
    near(out[2][3], 5.7, 0.05)
    print("Tr, pr, vl/b, vg/vl, b:", out)
    near(200 * 20, 4000, 0)
    near(4000 / 1400, 2.86, 5e-3)
    start = datetime(1908, 7, 10, 5, 45)
    assert (datetime(1908, 7, 10, 13, 30) - start).seconds == 27900
    assert (datetime(1908, 7, 10, 19, 30) - start).seconds == 49500
    assert date(1908, 7, 10).weekday() == 4 and date(1910, 12, 12).weekday() == 0


if __name__ == "__main__":
    reduced_law()
    theorem_a()
    clausius()
    data_1880()
    nobel()
    leiden()
    print("PASS")
