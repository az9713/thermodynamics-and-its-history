"""Recomputes the numbers of the nine Chapter 33 worked solutions.

Closed forms are checked against a second route where one exists. Standard library only. Ends with PASS.
"""

import math


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def deriv(f, x, h=1e-3, order=1):
    """Central difference of the first, second or third order."""
    if order == 1:
        return (f(x + h) - f(x - h)) / (2 * h)
    if order == 2:
        return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2
    return (f(x + 2 * h) - 2 * f(x + h) + 2 * f(x - h) - f(x - 2 * h)) / (2 * h ** 3)


def bisect(f, lo, hi):
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return mid


def problem1():
    def ends(a, s1, s2, strikes=20000):
        """Follow the probability strike by strike: absorbed, out by hole 1, out by hole 2, mean strikes."""
        live, out, count = 1.0, [0.0, 0.0, 0.0], 0.0
        for _ in range(strikes):
            count += live
            out[0] += live * a
            out[1] += live * (1 - a) * s1
            out[2] += live * (1 - a) * s2
            live *= (1 - a) * (1 - s1 - s2)
        return (*out, count)

    for s2, q, printed in ((0.01, "0.118", ("0.847", "0.076", "0.076", "8.5")),
                           (0.0, "0.109", ("0.917", "0.083", "0.000", "9.2"))):
        near(0.1 + 0.9 * (0.01 + s2), q)
        got = ends(0.1, 0.01, s2)
        for value, shown in zip(got, printed):
            near(value, shown)
        near(got[3], f"{1 / (0.1 + 0.9 * (0.01 + s2)):.1f}")
        assert math.isclose(sum(got[:3]), 1)
    assert ends(0.1, 0.01, 0.01)[0] < ends(0.1, 0.01, 0.0)[0]
    assert ends(0.1, 0.01, 0.01)[1] < ends(0.1, 0.01, 0.0)[1]     # hole 2 takes from both other ends
    holes = 0.1 * 0.01 / (0.99 * 0.9)
    near(holes, "0.00112")
    near(ends(0.1, holes / 2, holes / 2)[0], "0.99")
    assert ends(0.0, 0.01, 0.01, 2000)[0] == 0


def problem2():
    near(1473 / 798, "1.8459")
    near(math.log(11.7) / math.log(1473 / 798), "4.01")
    near(1.0077 ** 675, "177")
    t_star = 4 / math.log(1.0077)
    near(t_star, "521")
    near(t_star - 273, "248")
    near(bisect(lambda t: 4 / t - math.log(1.0077), 100, 2000), "521")
    assert 353 < 513 < t_star < 1473


def problem3():
    abar, p = 7.566e-16, 101325
    near(3 * p, "303975")
    near(3 * p / abar, "4.018e20")
    t = (3 * p / abar) ** 0.25
    near(t, "1.42e5")
    near(abar * t ** 4 / 3, "101325")
    for w in (1 / 3, 1.0, 0.5):
        u = lambda x: x ** ((1 + w) / w)
        for x in (0.7, 1.9):
            assert math.isclose(w * x * deriv(u, x, 1e-5), (1 + w) * u(x), rel_tol=1e-7)


def problem4():
    ratio = 8
    k = ratio ** (-1 / 3)
    near(k, "0.5")
    near(1 / k, "2")
    near(k ** 4, "0.0625")
    near(k ** 4 * ratio, "0.5")
    near((k ** 4 * ratio) / (ratio / k), "0.03125")
    near(k ** 5, "0.03125")
    near(1 - k ** 4 * ratio, "0.5")                     # work, in units of the first energy


def problem5():
    c2, c, t = 14455.0, 2.998e14, 1500.0                # micrometer degrees, micrometer/s
    ul = lambda x: -5 * math.log(x) - c2 / (x * t)
    un = lambda v: 3 * math.log(v) - c2 * v / (c * t)
    wl = bisect(lambda x: deriv(ul, x, 1e-5), 0.5, 5.0)
    vn = bisect(lambda v: deriv(un, v, 1e7), 3e13, 3e14)
    near(wl * t, "2891")
    near(c / vn * t, "4818")
    near(c2 / 5, "2891")
    near(c2 / 3, "4818")


def problem6():
    lam = 4.96
    near(3000 * lam, "14880")
    values = []
    for c2, printed in ((13510, "2.48"), (16510, "3.03")):
        u = lambda t: math.exp(-c2 / (lam * t))
        near(u(1500) / u(1000), printed)
        near(math.exp(c2 / 14880), printed)
        values.append(u(1500) / u(1000))
    near(100 * (values[1] / values[0] - 1), "22")


def problem7():
    """Identities for arbitrary smooth functions: each residual of a reversed pair against the original."""
    cc, k, l, tau = 1.3, 2.1, 0.7, 0.9
    f = lambda t: math.sin(1.7 * t) * math.exp(-0.2 * t) + 0.1 * t ** 4
    phi = lambda t: math.cos(0.8 * t + 0.3) + 0.05 * t ** 5
    fu = lambda t: f(-t)
    good = lambda t: -phi(-t) - f(-t)
    planck = lambda t: -phi(-t)
    q = lambda p, g, t: p(t + tau) - p(t) - g(t)

    def r(p, g, t, h=1e-2):
        return (k * g(t) + l * deriv(g, t, h, 2) - 2 / (3 * cc ** 3) * deriv(g, t, h, 3)
                - 4 / (3 * cc ** 3) * deriv(p, t, h, 3))

    for t in (-1.1, 0.2, 1.4):
        assert math.isclose(q(good, fu, t), q(phi, f, -t - tau), abs_tol=1e-12)
        assert math.isclose(r(good, fu, t), r(phi, f, -t), abs_tol=1e-6)
        extra = r(planck, fu, t) - r(phi, f, -t)
        assert math.isclose(extra, 4 / (3 * cc ** 3) * deriv(f, -t, 1e-2, 3), abs_tol=1e-6)
        assert abs(extra) > 0.1
        assert math.isclose(q(planck, fu, t) - q(phi, f, -t - tau), f(-t - tau) - f(-t), abs_tol=1e-12)


def problem8():
    c, erg = 3e10, 419e5
    over = 0.01763 * erg * c ** 2 / (12 * math.pi * (373 ** 4 - 273 ** 4))
    near(over, "1.278e15")
    out = []
    for c2, a_printed, b_printed in ((1.4395, "4.798e-11", "6.773e-27"), (1.4455, "4.818e-11", "6.887e-27")):
        a = c2 / c
        b = over * a ** 4
        near(a, a_printed)
        near(b, b_printed)
        near(12 * math.pi * b / (c ** 2 * a ** 4) * (373 ** 4 - 273 ** 4) / erg, "0.01763")
        out.append(b)
    near(100 * (out[1] / out[0] - 1), "1.7")


def problem9():
    n, u, du_small, du = 10, 1.0, 0.01, -0.001
    for phi, one, system, substituted in ((lambda x: 1 / x ** 2, "1e-5", "1e-4", "1e-5"),
                                          (lambda x: 1 / x, "1e-5", "1e-4", "1e-4")):
        phi_n = lambda x: phi(x / n) / n
        near(-phi(u) * du * du_small, one)
        near(-phi_n(n * u) * (n * du) * (n * du_small), system)
        near(-phi(n * u) * (n * du) * (n * du_small), substituted)
    # the function of the system from the second derivative of n S(x/n), S'' = -(5/3) phi
    s = lambda x: math.log(x) - x ** 1.5
    sn = lambda x: n * s(x / n)
    assert math.isclose(deriv(sn, 7.0, 1e-3, 2), deriv(s, 0.7, 1e-3, 2) / n, rel_tol=1e-5)


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8, problem9), 1):
        problem()
        print(f"Solution 33.{number}: PASS")
    print("Nine Chapter 33 worked solutions: PASS")
