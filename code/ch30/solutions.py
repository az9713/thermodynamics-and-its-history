"""Recomputes the numbers of the eight Chapter 30 worked solutions.

Closed forms are checked against a second route where one exists. Standard library only. Ends with PASS.
"""

import math

R = 8.31446          # J/(mol K)
F = 96485.0          # C/mol
MW = 0.018015        # kg/mol, water
LN10 = math.log(10)


def near(value, printed, tol=None):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    if tol is None:
        digits = len(printed.split(".")[1]) if "." in printed else 0
        tol = 0.5 * 10 ** -digits
    target = float(printed)
    assert abs(value - target) <= tol * (1 + 1e-9), (value, printed)


def bisect(f, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return mid


def problem1():
    area, d, c, up, um, volt = 1.0e-4, 0.10, 10.0, 4.0e-8, 6.0e-8, 10.0
    kappa = F * c * (up + um)
    near(kappa, "0.0965")
    near(1000 * kappa / c, "9.65")                       # in 1e-3 S m^2/mol
    res = d / (kappa * area)
    near(res / 1e4, "1.036")
    current = volt / res
    near(1000 * current, "0.965")
    tp = up / (up + um)
    near(tp, "0.40")
    field = volt / d
    near(up * field * 1e6, "4.0")
    near(um * field * 1e6, "6.0")
    charge = current * 3600
    near(charge, "3.47")
    n = 1000 * charge / F                                # mmol
    near(n, "0.0360")
    near((1 - tp) * n, "0.0216")
    near(tp * n, "0.0144")
    near((1 - tp) * n + tp * n, "0.0360")


def problem2():
    kf, m, drop, ddrop = 1.860, 0.100, 0.189, 0.005
    i = drop / (kf * m)
    near(i, "1.016")
    near(i - 1, "0.016")
    di = ddrop / (kf * m)
    near(di, "0.027")
    rel = math.hypot(0.5, 0.5)
    near(rel, "0.71")
    near(0.016 * rel / 100, "0.00011")


def problem3():
    g, alpha, i_f = 3, 0.62, 1.91
    i_c = 1 + (g - 1) * alpha
    near(i_c, "2.24")
    y = 2 * (i_c - i_f) / (1 - alpha)
    near(y, "1.74")
    near(i_c - (1 - alpha) / 2, "2.05")
    s = (1 - alpha) / (i_f - g * alpha)
    near(s, "7.6")
    near(g * alpha + (1 - alpha) / s, "1.91")
    near(g * alpha, "1.86")
    alpha_f = (i_f - 1) / (g - 1)
    near(alpha_f, "0.455")
    near(alpha / alpha_f, "1.36")


def problem4():
    L, t0, m, i = 6010.0, 273.15, 0.100, 2.70
    R4 = 8.3145
    slope = L / R4 / t0 ** 2
    near(L / R4, "722.8")
    near(slope, "0.009688")
    ratio = i * m * MW
    near(ratio, "0.004864")
    near(ratio / slope, "0.502")
    near(m * MW / slope, "0.186")
    near(3 * m * MW / slope, "0.558")


def problem5():
    k = 1.78e-5
    c = 0.010
    s = k / c
    alpha = (-s + math.sqrt(s * s + 4 * s)) / 2
    near(alpha, "0.0413")
    near(bisect(lambda a: a * a / (1 - a) - s, 1e-12, 1 - 1e-12), "0.0413")
    near(math.sqrt(s), "0.0422")
    near(1 / math.sqrt(1 - alpha), "1.021")
    c_half = 2 * k
    near(c_half * 1e5, "3.56")
    for a, printed, pct in ((alpha, "2.04", "2.1"), (0.5, "3.00", "3.0")):
        near((2 - a) / (1 - a), printed)
        finite = lambda x: x * x / (1 - x)
        near(100 * (finite(1.01 * a) / finite(a) - 1), pct)


def problem6():
    up, um = 30.0, 54.0
    dp, dm = up / 2, um
    near(dp / dm, "0.278")
    d = dp * dm * 3 / (2 * dp + dm)
    near(d, "28.9")
    near(d / dm, "0.536")
    tp = 2 * dp / (2 * dp + dm)
    near(tp, "0.357")
    near(up / (up + um), "0.357")
    weight = tp / 2 - (1 - tp)
    near(weight, "-0.464")
    rtf = R * 291.15 / F
    near(1000 * rtf, "25.09")
    near(1000 * rtf * weight * LN10, "-26.8")
    wrong = 3 * up * um / (2 * up + um)
    near(wrong, "42.6")
    near(wrong / um, "0.79")
    near(2 * up * um / (up + um) / um, "0.71")


def problem7():
    rtf = R * 291 / F
    near(1000 * rtf, "25.077")
    tm = 0.527
    electrodes = -rtf * LN10
    junction = rtf * (1 - 2 * tm) * LN10
    near(1000 * electrodes, "-57.74")
    near(1000 * junction, "-3.12")
    total = electrodes + junction
    near(1000 * total, "-60.86")
    near(1000 * (-tm * 2 * rtf * LN10), "-60.86")
    factor = math.log(8.86 / 1.017) / LN10
    near(100 * (1 - factor), "6", 0.05)
    near(-1000 * total * factor, "57.21")
    near(100 * (-total * factor / 0.055 - 1), "4", 0.1)


def problem8():
    e1, e2, t_eq = 50.0e3, 100.0e3, 300.0

    def share2(t):
        x = math.exp(-(e2 - e1) / R * (1 / t - 1 / t_eq))
        return x / (1 + x)

    for t, w2, ea in ((280, "0.193", "59.6"), (300, "0.500", "75.0"), (320, "0.778", "88.9")):
        near(share2(t), w2)
        value = (1 - share2(t)) * e1 + share2(t) * e2
        near(value / 1000, ea)
        # second route: numerical derivative of ln k

        def lnk(u):
            return math.log(math.exp(-e1 / R * (1 / u - 1 / t_eq)) + math.exp(-e2 / R * (1 / u - 1 / t_eq)))

        h = 1e-3
        near(R * t * t * (lnk(t + h) - lnk(t - h)) / (2 * h) / 1000, ea)
    w = share2(t_eq)
    assert w * (1 - w) * (e1 - e2) ** 2 > 0


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8), 1):
        problem()
        print(f"Solution 30.{number}: PASS")
    print("Eight Chapter 30 worked solutions: PASS")
