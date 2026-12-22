"""Recomputes the numbers of the nine Chapter 38 worked solutions.

Closed forms are checked against a second route (quadrature, root finding or differences) where one exists.
Standard library only. Writes no file. Ends with PASS.
"""

import math


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def simpson(f, a, b, n=20000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def g(u):
    return u * u * math.exp(-u) / math.expm1(-u) ** 2 if u else 1.0


def problem1():
    d = 180.2 - 99.8
    q = (32.41 - 14.576) / d
    near(q, "0.22182")
    term = 0.00000072 * d * d / 24
    near(term, "0.000194")
    near(q + term, "0.22201")
    near(100 * term / q, "0.087")
    bound = 0.01 * q * 24 / d ** 2
    near(bound, "0.0000082")
    near(bound / 0.00000072, "11")


def problem2():
    q, t_tr = 1500.0, 368.6
    a = lambda t: q * (t_tr - t) / t_tr
    for t in (50.0, 200.0, 500.0):
        slope = (a(t + 1e-3) - a(t - 1e-3)) / 2e-3
        assert math.isclose(a(t) - q, t * slope, rel_tol=1e-6)
    assert abs(a(t_tr)) < 1e-9


def problem3():
    near(math.log10(0.325 / 1.2e-4), "3.4327")
    f = lambda t: 1.75 * math.log10(t) + 1.3 - 2625 / t - math.log10(0.325 / 1.2e-4)
    for t, printed in ((850, "-0.0945"), (900, "0.1206"), (871, "-0.0014"), (872, "0.0029")):
        near(f(t), printed)
    lo, hi = 800.0, 950.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    near(lo, "871.3")
    near(893 - lo, "22")
    log = -2625 / 893 + 1.75 * math.log10(893) + 1.3
    near(log, "3.5245")
    near(0.325 / 10 ** log, "0.97e-4")


def problem4():
    near(4.86e-11 * 3e10 / 11.0e-4, "1325")  # the paper's wavelength of 11,0 micrometers
    near(1.146 / 5.94, "0.1929")
    for u, printed in ((4.7, "0.2046"), (4.8, "0.1928"), (4.799, "0.1929")):
        near(g(u), printed)
        near((u / 2 / math.sinh(u / 2)) ** 2, printed)
    near(4.799 * 262.4, "1259")
    near(100 * (1 - 4.799 * 262.4 / 1325), "5")


def problem5():
    kappa = 3 * math.sqrt(3) / 16
    near(kappa, "0.3248")

    def both(kp, p):
        a = kappa * kp * p
        y = (2 * a + 1 - math.sqrt(4 * a + 1)) / (2 * a)
        assert math.isclose(y / (1 - y) ** 2, a, rel_tol=1e-9)
        return a, y

    a, y = both(1.48e-4, 30)
    near(a, "1.442e-3")
    near(y, "1.438e-3")
    near(100 * a, "0.144")
    near(100 * (a - y) / y, "0.29")
    a, y = both(6.8e-4, 200)
    near(a, "0.0442")
    near(100 * a, "4.4")
    near(100 * y, "4.1")


def problem6():
    c = lambda rise: (12.99 / rise - 0.13) / 1.916
    near(12.99 / 1.195, "10.870")
    near(c(1.195), "5.61")
    near(12.99 / 1.219, "10.656")
    near(c(1.219), "5.49")
    near(0.407 / 1.195, "0.3406")
    near(0.407 / 1.219, "0.334")
    near(100 * (1.219 / 1.195 - 1), "2.0")
    ratio = (12.99 / 1.195) / (12.99 / 1.195 - 0.13)
    near(ratio, "1.012")
    near(-100 * (c(1.195 * 1.01) / c(1.195) - 1), "1.00")


def problem7():
    axes = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    for e in ((1, 0, 0), (1 / math.sqrt(3),) * 3, (0.6, 0.8, 0)):
        assert math.isclose(sum(sum(n * x for n, x in zip(axis, e)) ** 2 for axis in axes), 2)
    ratio = (6 / math.pi) ** (1 / 3)
    near(ratio, "1.241")
    factor = 2 * math.pi / math.sqrt(6) * ratio * 3e10 / 7e23 ** (1 / 3)
    near(factor, "1075")
    near(factor / ratio, "867")


def problem8():
    r = 1.985
    near(3 * r * math.log(3), "6.54")
    for t in (1e4, 1e5):
        s = lambda theta: 3 * r * simpson(lambda x: g(math.exp(x)), math.log(theta / t), math.log(60.0))
        assert math.isclose(s(100) - s(300), 3 * r * math.log(3), rel_tol=1e-3)


def problem9():
    k2 = simpson(lambda y: g(y) * y * y, 0.0, 60.0)
    near(k2, "25.976")
    assert math.isclose(k2, 4 * math.pi ** 4 / 15, rel_tol=1e-8)
    near(9 * k2, "233.8")
    tau = 0.01
    c = 3 * simpson(lambda x: g(x / tau) * 3 * x * x, 0.0, 1.0)
    near(c / tau ** 3, "233.8")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8, problem9), 1):
        problem()
        print(f"Solution 38.{number}: PASS")
    print("Nine Chapter 38 worked solutions: PASS")