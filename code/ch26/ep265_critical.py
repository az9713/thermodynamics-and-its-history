"""Check every number and derivation of section 26.5. Writes no file."""

from fractions import Fraction as F
from math import exp, log, sqrt

import numpy as np
import sympy as sp

a_, b_, C_, v_, p_, x_ = sp.symbols("a b C v p x", positive=True)


def bisect(f, lo, hi, n=200):
    flo = f(lo)
    assert flo * f(hi) < 0
    for _ in range(n):
        mid = (lo + hi) / 2
        if flo * f(mid) > 0:
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return (lo + hi) / 2


# reduced units: b=1/3, a=3, R=8/3
def P(v, T):
    return 8 * T / (3 * v - 1) - 3 / v**2


def volumes(T, p):
    roots = np.roots([3 * p, -(p + 8 * T), 9, -3])
    return sorted(r.real for r in roots if abs(r.imag) < 1e-8)


def turning(T):
    g = lambda v: (3 * v - 1) ** 2 / (4 * v**3) - T  # C(v)-RT in reduced units
    return bisect(g, 1 / 3 + 1e-12, 1), bisect(g, 1, 1e6)


def check_critical():
    P_ = C_ / (v_ - b_) - a_ / v_**2
    pc, Cc, vc = a_ / (27 * b_**2), 8 * a_ / (27 * b_), 3 * b_
    cubic = v_**3 - (b_ + C_ / p_) * v_**2 + a_ / p_ * v_ - a_ * b_ / p_
    # (P - p) = -p/(v^2 (v-b)) * cubic
    assert sp.simplify(P_ - p_ + p_ / (v_**2 * (v_ - b_)) * cubic) == 0
    assert sp.factor(cubic.subs({p_: pc, C_: Cc}) - (v_ - vc) ** 3) == 0
    state = {v_: vc, C_: Cc}
    assert sp.simplify(P_.subs(state) - pc) == 0
    for k in (1, 2):
        assert sp.simplify(sp.diff(P_, v_, k).subs(state)) == 0
    assert sp.simplify(sp.diff(P_, v_, 3).subs(state) + a_ / (81 * b_**5)) == 0
    assert sp.simplify(pc * vc / Cc) == sp.Rational(3, 8)
    Cv = 2 * a_ * (v_ - b_) ** 2 / v_**3
    assert sp.simplify(sp.diff(Cv, v_) - 2 * a_ * (v_ - b_) * (3 * b_ - v_) / v_**4) == 0
    assert sp.simplify(Cv.subs(v_, 3 * b_) - Cc) == 0
    assert sp.simplify(sp.diff(Cv, v_, 2).subs(v_, 3 * b_) + sp.Rational(4, 81) * a_ / b_**3) == 0
    assert sp.simplify(sp.diff(P_, v_) - (Cv - C_) / (v_ - b_) ** 2) == 0


def check_count_and_discriminant():
    T, p, v = sp.symbols("T p v")
    disc = sp.discriminant(3 * p * v**3 - (p + 8 * T) * v**2 + 9 * v - 3, v)
    claim = -12 * (p**3 + (54 + 24 * T) * p**2 + (729 - 1080 * T + 192 * T**2) * p + T**2 * (512 * T - 432))
    assert sp.expand(disc - claim) == 0
    assert claim.subs({T: 1, p: 1}) == 0
    assert claim.subs({T: sp.Rational(27, 32), p: 0}) == 0
    d = sp.lambdify((T, p), claim)
    seen = set()
    for t in np.linspace(0.05, 2.0, 79):
        for q in np.linspace(0.003, 3.0, 101):
            n = len(volumes(t, q))
            if t < 1:
                v1, v2 = turning(t)
                expected = 3 if max(P(v1, t), 0) < q < P(v2, t) else 1
            else:
                expected = 1
            assert n == expected, (t, q, n)
            assert min(volumes(t, q)) > 1 / 3
            assert (d(t, q) > 0) == (n == 3), (t, q)
            seen.add(n)
    assert seen == {1, 3}
    r = volumes(0.9, 0.6)
    print("roots at T_r=0.9, p_r=0.6:", [round(x, 4) for x in r])
    v1, v2 = turning(0.9)
    print("turning at 0.9:", f"v1={v1:.8f} p1={P(v1, .9):.8f} v2={v2:.8f} p2={P(v2, .9):.8f}")
    assert [round(x, 8) for x in (v1, P(v1, .9), v2, P(v2, .9))] == [0.71859719, 0.41984347, 1.52850496, 0.72401320]
    assert abs(P(2 / 3 * 1.0, 27 / 32)) < 1e-12  # v=2b crosses p=0


def check_zero_pressure():
    for alpha, Tc, out in [(0.00366, 30.9, -16.6), (0.00366, 32.5, -15.3)]:
        t2 = (27 / 32 * (1 + alpha * Tc) - 1) / alpha
        print(f"liquid at p=0, CO2, from {Tc}: {t2:.2f} C")
        assert round(t2, 1) == out
    for alpha in (1 / 273, 0.00366, 0.00367):
        t2 = (27 / 32 * (1 + alpha * 412) - 1) / alpha
        print(f"water from 412 C: {t2:.1f}")
    assert round((27 / 32 * (1 + 0.00366 * 412) - 1) / 0.00366) == 305


def check_fits():
    alpha = F("0.00366")
    # (26.250)
    t, p0, v = sp.symbols("t p0 v")
    al, A, B, k = sp.symbols("alpha a b k", positive=True)
    pr = k * (1 + al * t) / (v - B) - A / v**2
    lhs = sp.diff(pr, t) / pr.subs(t, 0)
    rhs = al * (1 + A / (pr.subs(t, 0) * v**2))
    assert sp.simplify(lhs - rhs) == 0
    assert F("0.00874") == F("0.0115") * F("0.76") and F("0.003") * F("0.76") == F("0.00228")


def check_andrews_and_critical_numbers():
    A, B = 0.00874, 0.0023
    K = (1 + A) * (1 - B)
    print("(1+a)(1-b) =", f"{K:.9f}", "; with b=.00228:", f"{(1 + A) * (1 - 0.00228):.10f}")
    for al in (1 / 273, 0.00366, 0.00367, 0.00368):
        tc = (8 * A / (27 * B * K) - 1) / al
        print(f"t_c with alpha={al:.6f}: {tc:.2f}")
    assert round((8 * A / (27 * B * K) - 1) / 0.00366, 2) == 32.44
    assert round((8 * A / (27 * B * K) - 1) * 273, 2) == 32.42
    pc = A / (27 * B**2)
    print(f"p_c={pc:.3f} atm, v_c={3 * B}")
    assert round(pc, 3) == 61.192
    # sensitivity
    s1 = 8 / (27 * 0.00366 * K)
    s2 = s1 * A / B
    print(f"sensitivity {s1:.2f} deg per unit a/b; {s2:.1f} deg per unit relative error")
    # worked example of p.78
    C = K * (1 + 0.00368 * 13.2)
    vv = (1 + 0.00368 * 13.2) / 76.16
    t1, t2 = C / (vv - B), A / vv**2
    print(f"v={vv:.7f} v-b={vv - B:.6f} {t1:.6f} - {t2:.6f} = {t1 - t2:.6f}")
    # turning maxima of the loop, alpha=0.00366
    for tc, want, meas in [(0.0, 43.473, 36), (-25.5, 33.564, 17)]:
        Ct = K * (1 + tc * 0.00366)
        g = lambda v: 2 * A * (v - B) ** 2 / v**3 - Ct
        v2 = bisect(g, 3 * B, 10)
        pm = Ct / (v2 - B) - A / v2**2
        print(f"max of loop at {tc}: {pm:.3f} atm (measured {meas})")
        assert round(pm, 3) == want
        for al in (0.00366, 0.00367):
            Ct2 = K * (1 + al * tc)
            v3 = bisect(lambda v: 2 * A * (v - B) ** 2 / v**3 - Ct2, 3 * B, 10)
            print(f"   alpha={al}: {Ct2 / (v3 - B) - A / v3**2:.3f}")


def check_test_without_constants():
    al, t, v = 0.00366, 30.9, 0.0066
    lhs = 3 / 8 * (1 + al * t)
    print(f"(3/8)(1+alpha t)={lhs:.5f}")
    print(f"short form p={lhs / v:.2f}")
    A_of = lambda p: 3 * p * v * v  # a = 3 p_c v_c^2
    f = lambda p: lhs - p * v / ((1 + 3 * p * v * v) * (1 - v / 3))
    pex = bisect(f, 1, 200)
    print(f"exact form p={pex:.2f}")
    assert round(lhs / v, 2) == 63.24 and round(pex, 1) == 63.6
    # measured pressure in place of 3/8 -> ratio pv/RT
    for pm in (70, 73):
        print(f"measured ratio with p={pm}: {pm * v / ((1 + A_of(pm) * 0 + 3 * pm * v * v) * (1 - v / 3) * (1 + al * t)):.4f}")
        print(f"   plain p v/(1+alpha t) = {pm * v / (1 + al * t):.4f}")
    # his air explanation
    C = 1.00874 * 0.9977 * (1 + al * 30.9)
    q = C / (v - 0.0023) - 70
    print(f"C/(v-b)-70={q:.1f}, a={q * v * v:.5f}")


def check_N10():
    T = sp.symbols("R_T", positive=True)
    v = v_
    bf = sp.Function("b")(v)
    P_ = T / (v - bf) - a_ / v**2
    e1, e2 = sp.diff(P_, v), sp.diff(P_, v, 2)
    bp, bpp = bf.diff(v), bf.diff(v, 2)
    w = v - bf
    assert sp.simplify(e1 - (-T * (1 - bp) / w**2 + 2 * a_ / v**3)) == 0
    assert sp.simplify(e2 - (2 * T * (1 - bp) ** 2 / w**3 + T * bpp / w**2 - 6 * a_ / v**4)) == 0
    # from e1: a = T(1-b') v^3/(2 w^2); insert into e2
    sol = T * (1 - bp) * v**3 / (2 * w**2)
    lhs = e2.subs(a_, sol)
    claim = 2 * T * (1 - bp) / w**2 / v * (v * (1 - bp) / w + v * bpp / (2 * (1 - bp)) - sp.Rational(3, 2))
    assert sp.simplify(lhs - claim) == 0
    print(f"3/sqrt2={3 / sqrt(2):.4f}, 3/(8 sqrt2)={3 / (8 * sqrt(2)):.4f}=1/{8 * sqrt(2) / 3:.2f}")


def check_pv_minimum():
    x, T = sp.symbols("x T")
    vv = v_
    pv = sp.Symbol("RT") * vv / (vv - b_) - a_ / vv
    assert sp.simplify(sp.diff(pv, vv) - (a_ / vv**2 - sp.Symbol("RT") * b_ / (vv - b_) ** 2)) == 0
    Tr = sp.Rational(27, 8) * (1 - x) ** 2
    vr = 1 / (3 * x)
    pr = 8 * Tr / (3 * vr - 1) - 3 / vr**2
    assert sp.simplify(pr - 27 * x * (1 - 2 * x)) == 0
    dP = -24 * Tr / (3 * vr - 1) ** 2 + 6 / vr**3
    want = -24 * Tr / (3 * vr - 1) ** 2 * (1 - 2 * x)
    assert sp.simplify(dP - want) == 0
    assert sp.solve(sp.diff(27 * x * (1 - 2 * x), x), x) == [sp.Rational(1, 4)]
    assert (27 * x * (1 - 2 * x)).subs(x, sp.Rational(1, 4)) == sp.Rational(27, 8)
    assert Tr.subs(x, sp.Rational(1, 4)) == sp.Rational(243, 128)
    assert Tr.subs(x, sp.Rational(1, 2)) == sp.Rational(27, 32)
    print(f"x at T_c: {1 - sqrt(8 / 27):.4f}")
    # numerical check of exactness for T>=Tc
    for t in (1.0, 1.5, 3.0, 3.374, 3.4, 5.0):
        vs = 1 / 3 + np.logspace(-4, 4, 40000)
        y = P(vs, t) * vs
        i = int(np.argmin(y))
        interior = i < len(vs) - 1
        assert interior == (t < 27 / 8), t
        if interior:
            xm = 1 / (3 * vs[i])
            assert abs(27 / 8 * (1 - xm) ** 2 - t) < 2e-3
    # air of section 58
    A, B, al = 0.0037, 0.0026, 0.00366
    return A, B, al


def check_air_hydrogen(A, B):
    al, t = 0.00366, 15.0
    a, b = 0.002812, 0.001976  # pp. 90 and 92
    C = (1 + a) * (1 - b) * (1 + al * t)
    r = 1 / (1 - sqrt(b * C / a))
    v = r * b
    p = C / (v - b) - a / v**2
    print(f"air min pv at {t}: v/b={r:.3f} v={v:.6f} v/(v-b)={v / (v - b):.3f} p={p:.2f}; print 7.25b=0.014326, 72")
    r2 = a / (a - b * C)
    v2 = r2 * b
    p2 = C / (v2 - b) - a / v2**2
    print(f"   pv back to C at v/b={r2:.3f}, p={p2:.1f}; print 3.85, 140")
    assert abs(p2 * v2 - C) < 1e-12 and round(p, 1) == 72.2 and round(r2, 2) == 3.87 and round(p2) == 138
    Kc = (1 + a) * (1 - b)
    tc = (8 * a / (27 * b * Kc) - 1) / al
    print(f"air: t_c={tc:.2f}, p_c={a / (27 * b * b):.2f} atm; print -158, 14.5")
    assert round(a / (27 * b * b), 1) == 26.7


def check_cagniard():
    al = 0.00366
    for name, tc, pc in [("ether", 187.5, 37.5), ("carbon disulfide", 262.5, 78)]:
        theta = 1 + al * tc

        def f(b):
            a = 27 * b * b * pc
            return (1 + a) * (1 - b) * theta - 8 * a / (27 * b)

        b = bisect(f, 1e-4, 0.02)
        a = 27 * b * b * pc
        print(f"{name}: a={a:.5f} b={b:.6f} v_c={3 * b:.5f}")
    for t, v, p in [(187.5, 0.01334, 37.5), (187.5, 0.02668, 42)]:
        print(f"  pv={p * v:.3f} pv/(1+at)={p * v / (1 + al * t):.3f}")
    print(f"Cagniard volumes: ether {20 / 7 * 1.41 / 302:.5f}, CS2 {20 / 8 * 0.81 / 291:.5f}")


def check_molecular_pressure():
    a, b = 0.00874, 0.0023
    v500 = 1 / 500
    print(f"K CO2 at 1/500: {a / v500**2:.0f}; at critical volume {a / (3 * b) ** 2:.0f}")
    assert round(a / v500**2) == 2185 and round(a / (3 * b) ** 2) == 184
    assert abs(a / (9 * b * b) - 3 * a / (27 * b * b)) < 1e-12  # K = 3 p_c
    air = 0.002812 / (3 * 0.001976) ** 2
    print(f"K air at critical volume: {air:.1f} atm; print 24")
    assert round(air, 1) == 80.0
    C, A, B, v = sp.symbols("C a b v")
    for r in sp.solve(C * v**2 - A * v + A * B, v):
        assert sp.simplify((2 * C * r - A) ** 2 - (A**2 - 4 * A * B * C)) == 0
    ke = sqrt(302 * 1 / ((1 / 0.7365) * 0.000111))
    va = 1.0137 / 0.8095
    k1 = sqrt(486 * (1 + 0.00366 * 13.1) / (va * 0.0000904))
    k0 = sqrt(486 / (va * 0.0000904))
    print(f"K ether={ke:.0f}; alcohol with factor {k1:.0f}, without {k0:.0f}; 2070*1.0137^2={2070 * 1.0137 ** 2:.0f}")
    assert (round(ke), round(k1), round(k0)) == (1416, 2121, 2072)


def check_cooling():
    R, T, a, b, v, cp = sp.symbols("R T a b v c_p", positive=True)
    p = R * T / (v - b) - a / v**2
    pT, pv = sp.diff(p, T), sp.diff(p, v)
    vT = -pT / pv  # (dv/dT)_p
    lhs = T * vT - v
    claim = (2 * a / (R * T) * (1 - b / v) ** 2 - b) / (1 - 2 * a * (v - b) ** 2 / (R * T * v**3))
    assert sp.simplify(lhs - claim) == 0
    x = sp.symbols("x")
    Tr = sp.Rational(27, 4) * (1 - x) ** 2
    vr = 1 / (3 * x)
    pr = 8 * Tr / (3 * vr - 1) - 3 / vr**2
    assert sp.factor(pr - 27 * x * (2 - 3 * x)) == 0
    den = 1 - (2 * 3 * (vr - sp.Rational(1, 3)) ** 2) / (sp.Rational(8, 3) * Tr * vr**3)
    assert sp.simplify(den - (1 - x)) == 0
    assert (27 * x * (2 - 3 * x)).subs(x, sp.Rational(1, 3)) == 9
    assert Tr.subs(x, sp.Rational(1, 3)) == 3
    assert Tr.subs(x, 0) == sp.Rational(27, 4)
    # Boyle temperature 27/8
    # intersection with the coexistence curve
    def coex(t):
        v1, v2 = turning(t)
        lo = max(P(v1, t), 0) + 1e-12
        hi = P(v2, t) - 1e-12

        def J(q):
            r = volumes(t, q)
            vl, vg = r[0], r[-1]
            integral = 8 * t / 3 * log((3 * vg - 1) / (3 * vl - 1)) + 3 / vg - 3 / vl
            return integral - q * (vg - vl)

        q = bisect(J, lo, hi, 100)
        r = volumes(t, q)
        return q, r[0], r[-1]

    def gap(t):
        q, vl, vg = coex(t)
        # border point on the liquid side: x = 1 - sqrt(4t/27)
        xx = 1 - sqrt(4 * t / 27)
        return 27 * xx * (2 - 3 * xx) - q

    t = bisect(gap, 0.6, 0.95, 80)
    q = coex(t)[0]
    print(f"cooling border meets coexistence at T_r={t:.5f}, p_r={q:.5f}")
    assert round(t, 5) == 0.77870 and round(q, 5) == 0.33799
    return coex


def check_band_and_problem():
    B = 0.0023
    out = [(8 * a * 0.76 / (27 * B * (1 + a * 0.76) * (1 - B)) - 1) / 0.00366 for a in (0.0107, 0.0127)]
    print(f"t_c at fixed b for a=.0107, .0127: {out[0]:.1f}, {out[1]:.1f}")
    assert [round(t) for t in out] == [11, 64]
    assert [round(a * 0.76, 5) for a in (0.0107, 0.0127)] == [0.00813, 0.00965]
    # one row in detail: thermal term and attraction term against their difference
    assert abs(92.021 / 45.915 - 2.004) < 1e-3 and abs(46.107 / 45.915 - 1.004) < 1e-3
    # a from the two pressure coefficients at 0.758 m, with the volume of the equation of p. 66
    v = 1 / 0.758
    for _ in range(60):
        v = 0.003 + 1.0115 * 0.997 / (0.758 + 0.0115 / v**2)
    found = [round((c / 0.00366 - 1) * 0.758 * v**2, 4) for c in (0.0036856, 0.003695)]
    print("a recomputed at 0.758 m:", found)
    assert found == [0.0093, 0.0127]
    # p_0 v^2 of carbonic acid at 0 degrees falls with v down to v = 2b and then rises
    pv2 = lambda v: 1.00646 * v**2 / (v - B) - 0.00874
    grid = [B * (1.05 + k * 1e-3) for k in range(9000)]
    assert abs(min(grid, key=pv2) - 2 * B) < 2e-3 * B and pv2(2 * B) > 0
    r = sorted(np.roots([6.4, -9, 3]).real)
    print(f"problem: volumes at p=0, T_r=0.8: {r[0]:.4f} {r[1]:.4f}")
    g = [(3 * v - 1) ** 2 / (4 * v**3) for v in r]
    assert abs(P(r[0], 0.8)) < 1e-10 and g[0] < 0.8 < g[1]


def check_temperature():
    th, v, b, C = sp.symbols("theta v b C", positive=True)
    cv, f = sp.Function("c_v"), sp.Function("f")
    N = C * th / (v - b)
    # dQ/theta exact
    assert sp.diff(cv(th) / th, v) - sp.diff(N / th, th) == 0
    mixed = sp.diff(f(th) * cv(th), v) - sp.diff(f(th) * N, th)
    assert sp.simplify(mixed + C / (v - b) * sp.diff(th * f(th), th)) == 0


def check_expansion():
    tau, phi = sp.symbols("tau phi")
    pr = 8 * (1 + tau) / (3 * (1 + phi) - 1) - 3 / (1 + phi) ** 2
    ser = sp.series(sp.series(pr, phi, 0, 5).removeO(), tau, 0, 2).removeO()
    ser = sp.expand(ser)
    want = {(0, 0): 1, (1, 0): 4, (1, 1): -6, (1, 2): 9, (0, 1): 0, (0, 2): 0, (0, 3): -sp.Rational(3, 2),
            (0, 4): sp.Rational(21, 4), (1, 3): -sp.Rational(27, 2)}
    poly = sp.Poly(ser, tau, phi)
    for (i, j), c in want.items():
        assert poly.coeff_monomial(tau**i * phi**j) == c, (i, j)
    assert sp.simplify(sp.diff(pr, phi).subs(phi, 0) + 6 * tau) == 0
    for t in (1e-4, -1e-4):
        if t < 0:
            v1, v2 = turning(1 + t)
            for v in (v1, v2):
                ratio = abs(v - 1) / (2 / sqrt(3) * sqrt(-t))
                print(f"instability border ratio at tau={t}: {ratio:.4f}")
                assert abs(ratio - 1) < 0.02
        h = 1e-6
        slope = -(P(1 + h, 1 + t) - P(1 - h, 1 + t)) / (2 * h)
        print(f"-dp/dv at v_c, tau={t}: {slope:.6e} against {6 * t:.6e}")
        assert abs(slope / (6 * t) - 1) < 1e-3
    for f_ in (1e-2, -1e-2):
        ratio = (P(1 + f_, 1) - 1) / (-1.5 * f_**3)
        print(f"critical isotherm ratio at phi={f_}: {ratio:.4f}")


def check_thesis_rest():
    A, B = 0.00874, 0.0023
    K = (1 + A) * (1 - B)
    for t in (13.1, 21.45, 31.1):
        C = K * (1 + 0.00366 * t)
        g = lambda v: 2 * A * (v - B) ** 2 / v**3 - C
        v1, v2 = bisect(g, B + 1e-6, 3 * B), bisect(g, 3 * B, 1)
        print(f"turning volumes at {t}: {v2:.4f} {v1:.4f}")
    print(f"a/v^2 at v=.0020527: {A / 0.0020527**2:.0f} atm; 2b={2 * B}")
    # ninth series of p. 70, units 1 m of mercury, a=.0115, b=.003, t=3.3 (inferred)
    a, b, t = 0.0115, 0.003, 3.3
    pr = lambda v: 1.00846 * (1 + 0.00366 * t) / (v - b) - a / v**2
    v1, v2, v3 = 1 / 9, 1 / 18, 1 / (9 * 2.87)
    p1, p2, p3 = pr(v1), pr(v2), pr(v3)
    print(f"ninth series: {p1:.3f} {p2:.3f} {p3:.3f}; ratios {p1 * v1 / (p2 * v2):.4f} {p1 * v1 / (p3 * v3):.4f}")
    printed = 8.509 / 9 / (20.905 / (9 * 2.87))
    print(f"  ratio (1)/(3) from the printed pressures and 2.87: {printed:.4f}; print 1.1673")
    assert [round(p1, 3), round(p2, 3), round(p3, 3), round(printed, 4)] == [8.509, 15.694, 20.905, 1.1682]
    a_vals = [0.0127, 0.0114, 0.0115, 0.0107, 0.0120, 0.0113, 0.0116, 0.0111, 0.0116]
    print(f"nine a: {min(a_vals)}..{max(a_vals)}, mean without first {sum(a_vals[1:]) / 8:.4f}")
    for al_p, p0 in [(0.0037725, 0.7515), (0.0037438, 0.5887), (0.0037091, 3.655)]:
        print(f"a from alpha_p={al_p} at {p0} m: {(al_p / 0.00366 - 1) / p0:.4f}")
    print(f"air b = a - (a-b) = {0.0037 - 0.0011:.4f}")
    # internal work of Joule's vessel, p. 112
    print(f"p.112: {11 * 0.002812 * 10334 / (1.293 * 1.055):.0f} kgm")


def check_joule_thomson_numbers():
    al = 0.00366
    for name, a, b, d0, c, t, printed in [("air", .002812, .001976, 1.0, .2377, 17, .265),
                                          ("air", .002812, .001976, 1.0, .2377, 90, .18),
                                          ("CO2", .00874, .0023, 1.525, .2163, 18, .8),
                                          ("CO2", .00874, .0023, 1.525, .2163, 91.5, .62)]:
        k = 10334 / (1.293 * d0) * (2 * a / (1 + al * t) - b) / (424 * c)
        print(f"cooling per atm {name} at {t}: {k:.3f} (print {printed})")


def check_constant_enthalpy():
    # (26.259) against a numerical derivative at constant enthalpy, reduced-like test values
    R, a, b, cv = 1.0, 1.0, 0.1, 1.5

    def p(T, v):
        return R * T / (v - b) - a / v**2

    def h(T, v):
        return cv * T - a / v + p(T, v) * v

    def T_of(h0, v):
        return bisect(lambda T: h(T, v) - h0, 0.05, 100)

    T0, v0 = 3.0, 1.0
    h0 = h(T0, v0)
    d = 1e-4
    Tm, Tp = T_of(h0, v0 - d), T_of(h0, v0 + d)
    num = (Tp - Tm) / (p(Tp, v0 + d) - p(Tm, v0 - d))
    pv_ = -R * T0 / (v0 - b) ** 2 + 2 * a / v0**3
    pT = R / (v0 - b)
    cp = cv - T0 * pT**2 / pv_
    formula = (2 * a / (R * T0) * (1 - b / v0) ** 2 - b) / (1 - 2 * a * (v0 - b) ** 2 / (R * T0 * v0**3)) / cp
    print(f"dT/dp at constant h: numeric {num:.6f}, formula {formula:.6f}")
    assert abs(num / formula - 1) < 1e-5


if __name__ == "__main__":
    check_critical()
    check_count_and_discriminant()
    check_zero_pressure()
    check_fits()
    check_andrews_and_critical_numbers()
    check_test_without_constants()
    check_N10()
    A, B, _ = check_pv_minimum()
    check_air_hydrogen(A, B)
    check_cagniard()
    check_molecular_pressure()
    check_cooling()
    check_thesis_rest()
    check_joule_thomson_numbers()
    check_constant_enthalpy()
    check_temperature()
    check_band_and_problem()
    check_expansion()
    print("PASS")
