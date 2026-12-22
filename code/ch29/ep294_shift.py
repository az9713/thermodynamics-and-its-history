"""Numbers of section 29.4: rate fits, freedom of the rates, shift of equilibrium. Standard library only."""
from math import exp, log, log10, isclose, sqrt, fsum

LN10 = log(10)
R = 8.31446261815324
CAL = 4.184

# 1884, pp. 112-114: (Celsius, observed k, printed calculated k)
DIBROMO = ((101, .0138, .0138), (89.4, .00454, .00458), (80, .002, .00188), (70.1, .000734, .000734),
           (60.2, .000284, .000287), (50, .000108, .000109), (40, .0000375, .0000422), (15, .0000042, .0000039))
SALT = ((130, .217, .217), (120, .0857, .0856), (110, .0305, .0338), (100, .0128, .0133),
        (90, .00499, .0525), (80, .00198, .00207), (70, .000822, .000818))
ACID = ((130, .00237, .00237), (120, .00105, .00102), (110, .000436, .000424),
        (100, .000173, .000167), (90, .0000603, .0000627), (80, .0000222, .0000222))
# p. 116 formulae (common logarithm), t in Celsius, T = t + 273
A3 = 10 ** 3.76125
FITS = (("dibromo", DIBROMO, lambda t: 10 ** (.0412 * t - 6.02219), (101, 70.1), "exp"),
        ("salt", SALT, lambda t: 10 ** (.0404 * t - 5.91554), (130, 70), "exp"),
        ("acid", ACID, lambda t: 10 ** (11.695 - A3 / (t + 273)), (130, 80), "inv"))


def two_point(rows, anchors, kind):
    """Line log10 k = a + b*x through two observed rows; x = t (exp) or -1/T (inv)."""
    x = (lambda t: t) if kind == "exp" else (lambda t: -1 / (t + 273))
    obs = {c: k for c, k, _ in rows}
    hi, lo = anchors
    b = (log10(obs[hi]) - log10(obs[lo])) / (x(hi) - x(lo))
    a = log10(obs[hi]) - b * x(hi)
    return a, b, lambda t: 10 ** (a + b * x(t))


def least_squares(rows, kind):
    xs = [c if kind == "exp" else -1 / (c + 273) for c, _, _ in rows]
    ys = [log(k) for _, k, _ in rows]
    mx, my = fsum(xs) / len(xs), fsum(ys) / len(ys)
    b = fsum((x - mx) * (y - my) for x, y in zip(xs, ys)) / fsum((x - mx) ** 2 for x in xs)
    res = [y - my - b * (x - mx) for x, y in zip(xs, ys)]
    return sqrt(fsum(r * r for r in res) / len(res))


def fits():
    print("A3 = %.2f" % A3)
    for name, rows, f, anchors, kind in FITS:
        worst_o = worst_p = 0
        print(f"--- {name}")
        for c, obs, printed in rows:
            v = f(c)
            ro = v / obs - 1
            rp = printed / v - 1
            print(f"{c:6} obs {obs:.3g} printed {printed:.3g} formula {v:.4g} formula/obs-1 {ro:+.1%} printed/formula-1 {rp:+.1%}")
            worst_o = max(worst_o, abs(ro))
            if not (name == "salt" and c == 90):
                worst_p = max(worst_p, abs(rp))
        a, b, _ = two_point(rows, anchors, kind)
        print(f"worst vs obs {worst_o:.1%}; worst printed vs formula {worst_p:.1%}; two-row constants a={a:.5f} b={b:.6g}")
        other = "inv" if kind == "exp" else "exp"
        _, _, g = two_point(rows, anchors, other)
        worst_g = max(abs(g(c) / o - 1) for c, o, _ in rows)
        print(f"other form through same rows: worst {worst_g:.1%}")
        print(f"rms of ln residual, least squares: exponential {least_squares(rows, 'exp'):.4f} inverse {least_squares(rows, 'inv'):.4f}")
        assert worst_p < .02
    # printed constants against rows of the print
    assert round(log10(.217) - .0404 * 130, 5) == -5.91554
    a_acid, b_acid, _ = two_point(ACID, (130, 80), "inv")
    assert round(a_acid, 2) == 11.70 and round(b_acid) == 5771
    print("salt constant from the 130 row: %.5f; dibromo from the 101 and 70.1 rows with B=0.0412: %.5f %.5f"
          % (log10(.217) - .0404 * 130, log10(.0138) - .0412 * 101, log10(.000734) - .0412 * 70.1))
    assert isclose(FITS[1][2](90), .005253636, rel_tol=1e-6)
    # factors per 10 degrees stated in the text
    assert round(10 ** (10 * .0412), 1) == 2.6 and round(10 ** (10 * .0404), 1) == 2.5
    acid = FITS[2][2]
    assert [round(acid(t + 10) / acid(t), 1) for t in (80, 120)] == [2.8, 2.3]
    assert round(FITS[0][2](40), 7) == .0000422
    low, high = (log10(k) - .0412 * t for t, k in ((70.1, .000734), (101, .0138)))
    assert low < -6.02219 < high
    print("p. 113, 90 C: printed 0.0525, formula %.6f, observed 0.00499, ratio printed/formula %.3f"
          % (FITS[1][2](90), .0525 / FITS[1][2](90)))
    for name, slope in (("dibromo", .0412), ("salt", .0404), ("acid at 100 C", A3 / 373 ** 2)):
        print(f"{name}: B_natural {slope * LN10:.5f} per K; factor per 10 K {10 ** (10 * slope):.3f}; 1 K error {10 ** slope - 1:.1%}")
    print("2 ln 10 = %.4f" % (2 * LN10))


def freedom():
    q, t0 = 12900.0, 300.0                       # q in his units; R = 2
    lnK = lambda t: -q / (2 * t) + q / (2 * t0)
    d = lambda f, t: (f(t + 1e-3) - f(t - 1e-3)) / 2e-3
    for h in (lambda t: 0.0, lambda t: -0.05 * (t - t0), lambda t: 30 * exp(-((t - 320) / 40) ** 2)):
        kf = lambda t: h(t) + lnK(t)
        for t in (280, 320, 400):
            assert isclose(d(kf, t) - d(h, t), q / (2 * t * t), rel_tol=1e-6)
    # q = 12900: with h' = -0.2 per K both rates fall on heating near 300 K
    assert -0.2 + q / (2 * 300 ** 2) < 0
    print("freedom of h(T): three choices reproduce q/(2T^2) =", round(q / (2 * 300 ** 2), 5), "at 300 K")


def mobile():
    """N2O4 <-> 2NO2, ideal gas, constant Delta U."""
    dU = 12900 * CAL
    x0, T0 = 0.1996, 299.7
    Kp0 = 4 * x0 * x0 / (1 - x0 * x0)            # p = 1 atm
    lnKc = lambda T: log(Kp0 / T0) + dU / R * (1 / T0 - 1 / T) - log(R / 101325)   # mol/m3 basis
    n0, V = 1.0, n0_vol(1 + x0, T0)

    def xi_V(T):
        K = exp(lnKc(T))
        return (-K * V + sqrt((K * V) ** 2 + 16 * K * V * n0)) / 8

    for T in (290, 330, 380):
        x = xi_V(T)
        F2 = R * T * (1 / (n0 - x) + 4 / (2 * x))
        slope = dU / (T * F2)
        assert isclose((xi_V(T + 1e-3) - xi_V(T - 1e-3)) / 2e-3, slope, rel_tol=1e-6)
        assert slope > 0
    # fixed pressure
    p = 101325.0
    lnKp = lambda T: lnKc(T) + log(R * T / p)

    def xi_p(T):
        K = exp(lnKp(T))
        return n0 * sqrt(K / (4 + K))

    for T in (290, 330, 380):
        x = xi_p(T)
        n1, n2 = n0 - x, 2 * x
        G2 = R * T * (1 / n1 + 4 / n2 - 1 / (n1 + n2))
        dH = dU + R * T
        assert G2 > 0
        assert isclose((xi_p(T + 1e-3) - xi_p(T - 1e-3)) / 2e-3, dH / (T * G2), rel_tol=1e-6)
    print("dxi/dT = U_xi/(T F_xixi) and H_xi/(T G_xixi) agree with finite differences")
    # direct test of the heat rule: pure N2O4 at 26.7 C
    for x in (1e-6, 1e-3, x0):
        dG = -R * T0 * log(Kp0) + R * T0 * log((2 * x) ** 2 / ((1 - x) * (1 + x)))
        print(f"pure N2O4 at 26.7 C: x={x:g}  Delta_r G = {dG / 1000:+.2f} kJ/mol  (Delta H = {(dU + R * T0) / 1000:.1f} kJ/mol)")
        assert dG <= 1e-9
    print("K_p at 26.7 C = %.4f atm" % Kp0)


def n0_vol(nt, T):
    return nt * R * T / 101325.0


def coupled():
    H = ((1.0, 0.8), (0.8, 1.0))
    U = (0.1, 1.0)
    det = H[0][0] * H[1][1] - H[0][1] ** 2
    v = ((H[1][1] * U[0] - H[0][1] * U[1]) / det, (H[0][0] * U[1] - H[0][1] * U[0]) / det)
    total = U[0] * v[0] + U[1] * v[1]
    print(f"coupled example: T dxi/dT = ({v[0]:.4f}, {v[1]:.4f}); U.dxi = {total:.4f}")
    assert v[0] < 0 < U[0] and total > 0


def zero_limit():
    # q >= q0 > 0 gives ln K(T) <= ln K(T1) - (q0/2)(1/T - 1/T1)
    q0, T1 = 12900.0, 300.0
    for T in (100, 10, 1):
        bound = -(q0 / 2) * (1 / T - 1 / T1)
        print(f"T={T}: ln K(T)-ln K(T1) <= {bound:.1f}")
    # q = c*T^2: the integral converges and K stays finite
    c = 1e-2
    assert isclose(c / 2 * T1, 1.5)
    # q = c*T vanishes at zero and still drives K to zero: integral (c/2) ln(T1/T)
    for T in (100.0, 1.0):
        n = 20000
        h = log(T1 / T) / n
        integral = fsum(c / 2 * h for _ in range(n))     # in ln(theta) the integrand is c/2
        assert isclose(exp(-integral), (T / T1) ** (c / 2), rel_tol=1e-9)
    print("q = c T^2 with c=0.01: ln K(T1) - ln K(0) =", c / 2 * T1)


if __name__ == "__main__":
    fits()
    freedom()
    mobile()
    coupled()
    zero_limit()
    print("PASS")
