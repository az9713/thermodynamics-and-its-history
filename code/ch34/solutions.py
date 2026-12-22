"""Recomputes the numbers of the eight Chapter 34 worked solutions.

Closed forms are checked against a second route where one exists. Standard library only.
Writes no file. Ends with PASS.
"""

from itertools import product
from math import comb, exp, isclose, log, pi

X_M = 4.965114
ZETA4 = pi ** 4 / 90


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def integral(f, a, b, n=20000):
    """Simpson's rule with n (even) steps."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def problem1():
    c1, c2, t = 2.0, 1.4, 1500.0
    u = lambda lam: c1 * t * lam ** -4 * exp(-c2 / (lam * t)) if lam > 0 else 0.0
    # substitution lam = s/(1-s) * scale maps (0, 1) to (0, inf)
    scale = c2 / t
    total = integral(lambda s: u(scale * s / (1 - s)) * scale / (1 - s) ** 2 if s < 1 else 0.0, 0.0, 1.0)
    assert isclose(total, 2 * c1 / c2 ** 3 * t ** 4, rel_tol=1e-6), total
    for power, divisor in ((4, 4), (5, 5)):
        f = lambda lam: lam ** -power * exp(-c2 / (lam * t))
        top = c2 / divisor / t
        assert f(top) > f(top * 0.999) and f(top) > f(top * 1.001)


def problem2():
    lam, inv = 12.3, 1 / 1200 - 1 / 1650
    near(1 / inv, "4400")
    near(14455 / lam, "1175.2")
    near(14455 / lam * inv, "0.2671")
    near(exp(14455 / lam * inv), "1.306")
    near(1.96 / 1.29, "1.519")
    c = lambda r: lam * log(r) / inv
    assert abs(c(1.96 / 1.29) - 22640) < 5  # printed to the nearest ten
    assert abs(c(1.955 / 1.295) - 22290) < 5 and abs(c(1.965 / 1.285) - 22990) < 5
    assert 0.014 < (c(1.965 / 1.285) - c(1.955 / 1.295)) / 2 / c(1.96 / 1.29) < 0.017
    assert abs(c(1.96 / 1.29) - 14455 - 8200) < 50


def problem3():
    kappa, beta = 1.7, 0.6
    phi = lambda u: 0.6 * kappa / (u * (beta + u))
    for n in (2, 10):
        for u in (0.01, beta, 40.0):
            ratio = n * phi(n * u) / phi(u)
            assert isclose(ratio, (beta + u) / (beta + n * u))
            assert ratio < 1
    assert isclose(10 * phi(10 * beta) / phi(beta), 2 / 11)
    assert abs(10 * phi(1e-7) / phi(1e-8) - 1) < 1e-6
    assert abs(10 * phi(1e8) / phi(1e7) - 0.1) < 1e-6


def problem4():
    cl, t = 14455 / 51.2, 1500.0
    x = cl / t
    near(cl, "282.32")
    near(x, "0.18822")
    near(cl / 2, "141.16")
    near(100 * cl / 2 / t, "9.4")
    near(t - cl / 2, "1358.84")
    exact = cl / (exp(x) - 1)
    near(exact, "1363.3")
    near(exact - (t - cl / 2), "4.4")
    near(cl ** 2 / (12 * t), "4.43")
    assert 0 < exact - (t - cl / 2) < cl ** 2 / (12 * t)


def problem5():
    words = [w for w in product(range(5), repeat=3) if sum(w) == 4]
    rows = {}
    for w in words:
        key = tuple(sorted(w, reverse=True))
        rows[key] = rows.get(key, 0) + 1
    assert rows == {(4, 0, 0): 3, (3, 1, 0): 6, (2, 2, 0): 3, (2, 1, 1): 3}
    assert len(words) == 15 == comb(6, 2)
    near(log(6), "1.792")
    near(log(15), "2.708")
    near(log(6) / log(15), "0.66")
    pr = [sum(w[0] == n for w in words) / 15 for n in range(5)]
    assert all(isclose(p, (5 - n) / 15) for n, p in enumerate(pr))
    assert isclose(sum(pr), 1) and isclose(sum(n * p for n, p in enumerate(pr)), 4 / 3)


def problem6():
    law = lambda z: z / (exp(z) - 1)
    wien = lambda z: z * exp(-z)
    near(law(1), "0.582")
    near(law(5), "0.0339")
    near(wien(1), "0.368")
    near(wien(5), "0.0337")
    assert 0.005 < 1 - wien(5) / law(5) < 0.0075
    assert 29 < 1 / law(5) < 30.5


def constants(sigma_watt, lmt_micron, c=3e10):
    u1 = 4 * sigma_watt * 1e7 / c
    big_x = u1 * c ** 3 / (48 * pi * ZETA4)
    r = X_M * lmt_micron * 1e-4 / c
    k = big_x * r ** 3
    return u1, big_x, r, k, k * r


def problem7():
    assert abs((1 - X_M / 5) * exp(X_M) - 1) < 1e-4
    u1, big_x, r, k, h = constants(5.45e-12, 2940)
    near(u1, "7.267e-15")
    near(big_x, "1.2021e15")
    near(r, "4.8658e-11")
    near(k, "1.385e-16")
    near(h, "6.739e-27")
    assert isclose(k ** 4 / h ** 3, big_x) and isclose(h / k, r)
    sigma_1900 = 0.0731 / (373 ** 4 - 273 ** 4)
    near(sigma_1900, "5.296e-12")
    near(5.45e-12 / sigma_1900, "1.029")
    _, _, r0, k0, h0 = constants(sigma_1900, 2940)
    near(k0, "1.346e-16")
    assert abs(h0 - 6.55e-27) < 0.005e-27
    assert isclose(k / k0, h / h0) and isclose(r, r0)


def problem8():
    u1, big_x, r, k, _ = constants(5.32e-12, 2898)
    near(u1, "7.093e-15")
    near(big_x, "1.1735e15")
    near(r, "4.7963e-11")
    near(k, "1.295e-16")
    number = 8.31e7 / k
    near(number, "6.418e23")
    near(100 * (1 - k / 1.380649e-16), "6.2")
    near(100 * (number / 6.022e23 - 1), "6.6")
    near(100 * (1 - 5.32e-12 / 5.670e-12), "6.2")
    near(100 * (6.175e23 / 6.022e23 - 1), "2.5")
    near(100 * (1 - 0.0731 / (373 ** 4 - 273 ** 4) / 5.6704e-12), "6.6")
    near(100 * (2940 / 2897.8 - 1), "1.5")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4,
                                      problem5, problem6, problem7, problem8), 1):
        problem()
        print(f"Solution 34.{number}: PASS")
    print("Eight Chapter 34 worked solutions: PASS")
