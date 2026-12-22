"""Recomputes the numbers of the nine Chapter 36 worked solutions.

Closed forms are checked against a second route (quadrature, enumeration or differences) where one exists.
Standard library only. Writes no file. Ends with PASS.
"""

import cmath
import math
from itertools import product


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def problem1():
    n, beta, r, c = 6.17e23, 4.866e-11, 8.31e7, 3e10
    near(8 * math.pi * r * beta, "0.10163")
    near(n * c ** 3, "1.666e55")
    near(8 * math.pi * r * beta / (n * c ** 3), "6.10e-57")
    near((beta / 6.10e-56) * 8 * math.pi * r / c ** 3, "6.17e22")


def problem2():
    total = 0
    for triple in product(range(4), repeat=3):
        zeros = triple.count(0)
        if sum(x * x for x in triple) <= 9:
            total += {0: 2, 1: 1}.get(zeros, 0)
    assert total == 26
    near(math.pi * 27 / 3, "28.3")


def problem3():
    # Fourier integral of the force with a jump by Simpson's rule, F0 = tau = 1, omega = 10
    w, hi, n = 10.0, 40.0, 40000
    h = hi / n
    total = h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * cmath.exp(-i * h * (1 + 1j * w))
                        for i in range(n + 1))
    jump = abs(total) ** 2
    assert math.isclose(jump, 1 / 101, rel_tol=1e-6)
    near(jump, "9.9e-3")
    smooth = math.pi ** 2 * math.exp(-20)
    near(smooth, "2.03e-8")
    near(smooth / jump, "2.05e-6")


def problem4():
    assert 0.5 ** 10 == 1 / 1024
    near(math.exp(-0.1), "0.905")
    assert math.isclose(0.001 * 10000, 10)


def problem5():
    r, beta, f, c = 8.31e7, 4.866e-11, 9.6e3, 3e10
    nu = c / 2.9e-5
    near(nu, "1.0345e15")
    volts = r * beta * nu / f * 1e-8
    near(volts, "4.36")
    near(volts - 2, "2.36")
    slope = r * beta / f * 1e-8
    near(slope, "4.21e-15")
    near(2 / slope, "4.75e14")
    near(c / (2 / slope) * 1e4, "0.632")


def problem6():
    lists = [m for m in product(range(5), repeat=3) if sum(m) == 4]
    assert len(lists) == math.comb(6, 4) == 15
    assert sum(m[0] == 0 for m in lists) == 5
    q = (4 / 3) / (1 + 4 / 3)
    assert math.isclose(q, 4 / 7) and math.isclose(1 - q, 3 / 7)


def problem7():
    near(288 / 1473 / 10, "0.0196")
    near(1473 / 288 * 10, "51.1")
    near(1473 / 288, "5.11")


def problem8():
    hk, c, t = 4.866e-11, 3e10, 1700
    nu = t * math.log(2) / hk
    near(nu, "2.42e13")
    near(c / nu, "1.24e-3")
    near(c / nu * 1e4, "12.4")
    assert math.isclose(1 / (math.exp(hk * nu / t) - 1), 1)


def problem9():
    u = lambda nu: 2.5 * nu ** 3
    nu, d = 3.0, 1e-5
    assert abs(u(nu) - nu / 3 * (u(nu + d) - u(nu - d)) / (2 * d)) < 1e-6


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8, problem9), 1):
        problem()
        print(f"Solution 36.{number}: PASS")
    print("Nine Chapter 36 worked solutions: PASS")
