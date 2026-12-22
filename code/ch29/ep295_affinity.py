"""Numbers of section 29.5: the work of affinity, 1884. Standard library only."""
from math import exp, fsum, isclose, log, log10, sqrt

# --- the units of the 1884 book
KGF_M2 = 10333.0          # one atmosphere in kgf/m^2
V18 = 18 / 1000           # m^3 of 18 kg of water
J423 = 423.0              # kgf m per kilogram-calorie (p. 186)
KCAL_J = J423 * 9.80665   # J per kilogram-calorie of that size
TTR = 273 + 50.4          # his P
R_SI = 8.31446261815324
F = 96485.33212

TENSIONS = ((40.2, 40.1, 46.3, 205, 38130, 90), (50.4, 77.0, 77.0, 0, 0, 0), (60.0, 131.3, 122.5, -105, -19530, -46))


def integrate(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * fsum(f(a + i * h) for i in range(1, n, 2)) + 2 * fsum(f(a + i * h) for i in range(2, n, 2)))


def constants():
    vap = 0.000806 * 273
    print(f"0.000806*273 = {vap:.4f}; reciprocal = {1 / vap:.3f}; times ln10 = {4.55 * log(10):.3f}")
    assert isclose(1 / vap, 4.55, rel_tol=.002) and round(4.55 * log(10), 1) == 10.5
    conv = 4.55 * KGF_M2 * V18 / J423
    print(f"4.55*10333*0.018/423 = {conv:.4f}")
    assert abs(conv - 2) < .001
    rv = R_SI / 18.015e-6 / 101325
    print(f"R/Vbar = {rv:.4f} atm/K")
    assert abs(rv - 4.55) < .01
    print(f"kg-molecule gas constant R = 2 in kcal/K; 423 kgf m = {KCAL_J:.1f} J")


def mitscherlich():
    se, sz = 8.72, 8.72 - 3.27
    d = 4.55 * 282 * log(se / sz)
    ratio = 604 / (3.27 / 760)
    print(f"sodium sulphate, 9 C: tensions {se}, {sz:.2f} mm; D = {d:.1f} atm (printed 604); 604 atm / 3.27 mm = {ratio:.3g}")
    assert abs(d - 604) < 2
    cu = 1100 * KGF_M2 * V18
    print(f"copper sulphate: {cu:.0f} kgf m (printed 204600), /423 = {cu / J423:.1f} cal (printed 484)")
    assert abs(cu - 204600) < 100 and round(cu / J423) == 484


def hydrates():
    for c, s1, s2, d_p, w_p, a_p in TENSIONS:
        T = 273 + c
        lnr = log(s2 / s1)
        d = 4.55 * T * lnr
        kgm = d_p * KGF_M2 * V18
        a = 2 * T * lnr
        lin = 2860 * (1 - T / TTR)
        print(f"{c} C: D {d:+.1f} atm, kgf m from printed D {kgm:+.0f}, work 2T ln {a:+.2f}, line with 2860 {lin:+.2f}")
        assert abs(d - d_p) < 1 and abs(kgm - w_p) < 10 and round(a) == a_p
    q = {}
    for c, s1, s2, *_ in (TENSIONS[0], TENSIONS[2]):
        T = 273 + c
        q[c] = 2 * T * log(s2 / s1) * TTR / (TTR - T)
        print(f"q required by the {c} C row: {q[c]:.0f}")
    # printed T-denominator form beside the P form
    T = 313.2
    good, bad = 2860 * (TTR - T) / TTR, 2860 * (TTR - T) / T
    print(f"40.2 C: q(P-T)/P = {good:.2f}; q(P-T)/T = {bad:.2f}; ratio {bad / good:.4f}")
    # linear heat q(T) = q0 + b (T - P), fitted to both unequal-tension rows
    def coeff(T):
        return (1 - T / TTR, T * (log(TTR / T) + 1 - TTR / T))
    (a1, b1), (a2, b2) = coeff(313.2), coeff(333.0)
    w1, w2 = 2 * 313.2 * log(46.3 / 40.1), 2 * 333 * log(122.5 / 131.3)
    det = a1 * b2 - a2 * b1
    q0 = (w1 * b2 - w2 * b1) / det
    b = (a1 * w2 - a2 * w1) / det
    print(f"linear heat through both rows: q0 = {q0:.0f}, b = {b:.1f} per K; heat capacity of 18 kg water = 18 per K; ratio {abs(b) / 18:.1f}")
    for T, w in ((313.2, w1), (333.0, w2)):
        assert isclose(q0 * (1 - T / TTR) + b * T * (log(TTR / T) + 1 - TTR / T), w, rel_tol=1e-9)
    # rounding intervals: tensions +-0.05 mm, temperatures +-0.05 K (60 C: also +-0.5 K)
    for label, c, s1, s2, dT, dP in (("40.2", 40.2, 40.1, 46.3, .05, .05), ("60", 60, 131.3, 122.5, .05, .05), ("60 whole degree", 60, 131.3, 122.5, .5, .05)):
        ws, qs = [], []
        for x in (-1, 1):
            for y in (-1, 1):
                for z in (-1, 1):
                    for u in (-1, 1):
                        T = 273 + c + x * dT
                        P = TTR + u * dP
                        w = 2 * T * log((s2 + y * .05) / (s1 + z * .05))
                        ws.append(w)
                        qs.append(w * P / (P - T))
        print(f"{label}: work {min(ws):+.2f} to {max(ws):+.2f}; q {min(qs):.0f} to {max(qs):.0f}")


def theorems():
    P, q0, b = TTR, 2860.0, -30.0
    q = lambda t: q0 + b * (t - P)
    W = lambda t: q0 * (1 - t / P) + b * t * (log(P / t) + 1 - P / t)
    for t in (300, 313.2, 323.4, 340):
        assert isclose(W(t), t * integrate(lambda x: q(x) / x ** 2, t, P), rel_tol=1e-8, abs_tol=1e-9)
        assert isclose(t * integrate(lambda x: q0 / x ** 2, t, P), q0 * (1 - t / P), rel_tol=1e-8, abs_tol=1e-9)
    for h in (1.0, .1):
        assert abs(W(P - h) - q0 * h / P) < abs(b) * h * h / P
    # piston route: ideal vapour, unit quantity
    T, s1, s2 = 313.2, 40.1, 46.3
    n, p2, p1 = 1.0, s2, s1                        # pressures in any unit, R = 2
    v2, v1 = n * 2 * T / p2, n * 2 * T / p1
    stroke1, stroke2, stroke3 = p2 * v2, integrate(lambda v: n * 2 * T / v, v2, v1), -p1 * v1
    assert isclose(stroke1, -stroke3) and isclose(stroke1 + stroke2 + stroke3, 2 * T * log(s2 / s1))
    print(f"piston strokes: {stroke1:.1f}, {stroke2:.2f}, {stroke3:.1f}; sum {stroke1 + stroke2 + stroke3:.2f}")
    # thermal cycle with unequal heat capacities C1 - C2 = -dq/dT: entropy balance
    T = 313.2
    C2 = 50.0
    C1 = C2 - b
    w = W(T)
    dS = -q(P) / P + integrate(lambda x: C2 / x, T, P) + (q(T) - w) / T - integrate(lambda x: C1 / x, T, P)
    assert abs(dS) < 1e-9
    print("W(T) = T * integral of q/theta^2 holds; reversible cycle entropy balance closes with unequal heat capacities")


def sulphur():
    T_rf, T_mf = 273 + 114.5, 273 + 120.0
    # first method, pp. 159-160: (T_rf - T)/(T_mf - T_rf) = (d_mf / T_mf^2) / (d_rm / T^2)
    def first(d_mf, d_rm, trf=T_rf, tmf=T_mf):
        k = (tmf - trf) * d_mf / (d_rm * tmf ** 2)
        return (-1 + sqrt(1 + 4 * k * trf)) / (2 * k) - 273

    # second method, p. 202
    def second(q_rf, q_mf, trf=T_rf, tmf=T_mf):
        r = q_rf / q_mf
        return (r - 1) / (r / trf - 1 / tmf) - 273

    print(f"first method {first(.15, .04):.2f} C (printed 96.3); second {second(.19, .15):.2f} C (printed 95.2); measured 95.6")
    assert abs(first(.15, .04) - 96.3) < .1 and abs(second(.19, .15) - 95.2) < .05
    a = [first(x, y) for x in (.145, .155) for y in (.035, .045)]
    c = [second(x, y) for x in (.185, .195) for y in (.145, .155)]
    e = [second(.19, .15, 273 + 114.5 + u, 273 + 120 + v) for u in (-.05, .05) for v in (-.5, .5)]
    print(f"rounding of heats: first {min(a):.1f} to {max(a):.1f}; second {min(c):.1f} to {max(c):.1f}; melting points {min(e):.1f} to {max(e):.1f}")
    # work lines cross
    Wr = lambda t: .19 * (1 - t / T_rf)
    Wm = lambda t: .15 * (1 - t / T_mf)
    t = second(.19, .15) + 273
    assert isclose(Wr(t), Wm(t), rel_tol=1e-12)
    print(f"Reicher pressure shift: 0.6 K / (12 atm) = {0.6 / 12:.3f} K/atm")
    # p. 147 heights (first and last reading of each column): sign of the drift
    heights = {94.5: (357, 342.75), 95.1: (343.5, 333), 95.6: (368.75, 366), 96.1: (342.75, 361.5)}
    for temp, (first_h, last_h) in heights.items():
        print(f"{temp} C: height change {last_h - first_h:+.2f}")
    assert heights[95.1][1] < heights[95.1][0] and heights[96.1][1] > heights[96.1][0]


def electric():
    w = 2 * 313.2 * log(46.3 / 40.1)          # cal per mole (kcal per kg-molecule)
    joule = w * KCAL_J / 1000
    print(f"hydrate work {w:.2f} -> {joule:.0f} J/mol; with one faraday {joule / F * 1000:.2f} mV")
    q, work = 131600 - 117500, 99200 - 97000
    for T in (273, 290):
        print(f"Cu2Cl2/AgCl: q {q}, work {work}, T {T}: transition {T / (1 - work / q):.1f} K")
    assert abs(273 / (1 - work / q) - 324) < .6          # printed 324
    print(f"ratio work/heat = {work / q:.3f}")
    br = 760 * exp(-85000 / (2 * (273 + 58.6)))
    cl = 760 * exp(-97000 / (2 * 273))
    print(f"S_BrAg = {br:.2e} mm (printed 1.7e-53); S_ClAg = {cl:.2e} mm at 273 K (printed 5.4e-75)")
    assert isclose(br, 1.7e-53, rel_tol=.05) and isclose(cl, 5.4e-75, rel_tol=.05)
    # Braun rows: work / heat
    for name, heat, emf in (("Ag+Cl2", 117500, 97000), ("Cu+Cl2", 131600, 99200), ("Ag+Br2", 90800, 85000)):
        print(f"{name}: {emf / heat:.3f}")
    # identities: A = q (1 - T/P) gives dA/dT = -q/P = (A - q)/T
    qq, P, T = 2860.0, TTR, 300.0
    A = qq * (1 - T / P)
    assert isclose(-qq / P, (A - qq) / T)
    assert isclose(qq / (qq - A), P / T)


if __name__ == "__main__":
    constants()
    mitscherlich()
    hydrates()
    theorems()
    sulphur()
    electric()
    print("PASS")
