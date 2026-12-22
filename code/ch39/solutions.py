"""Recomputes the numbers of the Chapter 39 worked solutions.

Closed forms are checked against a second route (series, quadrature, differences or a simulation
on a grid) where one exists. Standard library only. Writes no file. Ends with PASS.
"""

import math


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def simpson(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def problem1():
    # October 1911 less sixteen months is June 1910; 16 November is 13 days after 3 November.
    year, month = divmod(1911 * 12 + 10 - 1 - 16, 12)
    assert (year, month + 1) == (1910, 6)
    assert 0 < 16 - 3 <= 14


def problem2():
    x = 1.0

    def mean_and_variance(s):
        p = [math.exp(-x * (s + j)) for j in range(60)]
        return sum(p), sum(q * (1 - q) for q in p)

    for s in (0.0, 0.3, 0.9):
        m, v = mean_and_variance(s)
        assert math.isclose(m, math.exp(-x * s) / (1 - math.exp(-x)), rel_tol=1e-12)
        assert math.isclose(v, m - math.exp(-2 * x * s) / (1 - math.exp(-2 * x)), rel_tol=1e-12)
    mean = simpson(lambda s: mean_and_variance(s)[0], 0, 1, 400)
    within = simpson(lambda s: mean_and_variance(s)[1], 0, 1, 400)
    between = simpson(lambda s: mean_and_variance(s)[0] ** 2, 0, 1, 400) - mean ** 2
    assert math.isclose(mean, 1 / x, rel_tol=1e-8)
    assert math.isclose(within, 1 / (2 * x), rel_tol=1e-8)
    assert math.isclose(between, 1 / math.tanh(x / 2) / (2 * x) - 1 / x ** 2, rel_tol=1e-7)
    near(within, "0.5000")
    near(between, "0.0820")
    near(within + between, "0.5820")
    near(mean + mean ** 2, "2")


def problem3():
    mass, d, b, kt = 2.0, 1.5, 1.2, 0.7
    s = mass - b * b / d
    assert s > 0
    for xdot, qdot in ((1.0, 0.0), (0.3, -2.0), (-1.1, 0.8)):
        pi, p = mass * xdot + b * qdot, b * xdot + d * qdot
        big = pi - b * p / d
        assert math.isclose(big, s * xdot, abs_tol=1e-12)
        energy = (mass * xdot ** 2 + 2 * b * xdot * qdot + d * qdot ** 2) / 2
        assert math.isclose(energy, big ** 2 / (2 * s) + p ** 2 / (2 * d))

    # mean of d qdot^2 / 2 by quadrature over the Gaussian law of the two velocities
    def weight(u, v):
        return math.exp(-(mass * u * u + 2 * b * u * v + d * v * v) / (2 * kt))

    axis = [-9 + 0.05 * i for i in range(361)]
    norm = total = 0.0
    for u in axis:
        for v in axis:
            w = weight(u, v)
            norm += w
            total += w * d * v * v / 2
    assert math.isclose(total / norm, kt / 2 * mass / s, rel_tol=1e-6)
    assert math.isclose(kt / 2 * (1 + b * b / (d * s)), kt / 2 * mass / s)
    assert total / norm > kt / 2


def problem4():
    ratio = (146 / 142) ** 3
    near(ratio, "1.087")
    near(100 * (ratio - 1), "8.7")
    near(100 * 3 * 400 / 14200, "8.5")
    assert abs(4.69 / ratio - 4.32) < 0.006  # the two printed table values, each rounded
    first = 14600 * (4.89 / 4.69) ** (1 / 3)
    second = 14600 * (4.89 / (4.69 * 1.0045)) ** (1 / 3)
    assert round(first, -1) == 14800 and round(second, -1) == 14780
    near(100 * (first / second - 1), "0.15")
    near(100 * (5.32 / 5.296 - 1), "0.45")


def problem5():
    rate = 2e8
    t = lambda x: math.expm1(x) / rate
    near(math.expm1(2), "6.389")
    near(t(2), "3.19e-8")
    near(math.expm1(20), "4.85e8")
    near(t(20), "2.43")
    x = math.log(rate + 1)
    near(x, "19.11")
    assert math.isclose(t(x), 1.0)


def problem6():
    n, d, tau = 3.0, 0.7, 2.0
    missing = simpson(lambda x: n * math.erfc(x / (2 * math.sqrt(d * tau))), 0, 30)
    assert math.isclose(missing, 2 * n * math.sqrt(d * tau / math.pi), rel_tol=1e-9)
    assert math.isclose(simpson(math.erfc, 0, 8), 1 / math.sqrt(math.pi), rel_tol=1e-9)
    # second route: the flux D df/dx at the wall, integrated over the time (t = s^2)
    flux = simpson(lambda s: 2 * n * math.sqrt(d / math.pi), 0, math.sqrt(tau))
    assert math.isclose(flux, missing, rel_tol=1e-9)
    exact = math.pi * missing ** 2 / (4 * n * n * tau)
    assert math.isclose(exact, d, rel_tol=1e-8)
    report = 2 * missing ** 2 / (n * n * tau)
    near(report / exact, "2.55")
    near(69 * 8 / math.pi, "176")


def problem7():
    k = 1.0
    states, added, count = (0.0, 0.4, 1.3, 2.0), 0.9, 5

    def free(t, shift):
        return -count * k * t * math.log(sum(math.exp(-(e + shift) / (k * t)) for e in states))

    def entropy(t, shift, h=1e-4):
        return -(free(t + h, shift) - free(t - h, shift)) / (2 * h)

    def energy(t, shift):
        return free(t, shift) + t * entropy(t, shift)

    for t in (0.3, 1.0, 4.0):
        assert math.isclose(free(t, added) - free(t, 0), count * added, rel_tol=1e-9)
        assert math.isclose(entropy(t, added), entropy(t, 0), abs_tol=1e-7)
        assert math.isclose(energy(t, added) - energy(t, 0), count * added, abs_tol=1e-6)
    # the change of A and U: M1 E1 - M2 E2
    m1, m2, e1, e2 = 3, 7, 0.5, -0.2
    for t in (0.5, 2.0):
        a = lambda s1, s2: free(t, s1) * m1 / count - free(t, s2) * m2 / count
        assert math.isclose(a(e1, e2) - a(0, 0), m1 * e1 - m2 * e2, rel_tol=1e-9)


def problem8():
    g = 1.0

    def phi_and_slope(q, m):
        # z in (0,1): put z = w^4 so that m > -1 stays bounded; z > 1 in closed form
        low = simpson(lambda w: 4 * w ** (4 * m + 3) * math.exp(-q * w ** 4), 0, 1)
        low1 = simpson(lambda w: 4 * w ** (4 * m + 7) * math.exp(-q * w ** 4), 0, 1)
        high = math.exp(-q) / q
        high1 = math.exp(-q) * (1 / q + 1 / q ** 2)
        return g + low + high, low1 + high1

    def integrand(q, m):
        phi, slope = phi_and_slope(q, m)
        return q ** 3 * slope / phi

    for m in (1.0, 2.0, 3.0):
        q = 60.0
        assert math.isclose(integrand(q, m), math.gamma(m + 2) / (g * q ** (m - 1)), rel_tol=0.1)
        near(integrand(1e-3, m) / 1e-6, "1")  # q^3 y is about q^2 at small q
    # m = 2: each factor 10 in q adds 6 ln 10 / g
    added = simpson(lambda v: integrand(math.exp(v), 2.0) * math.exp(v), math.log(30), math.log(300), 600)
    assert math.isclose(added, 6 * math.log(10) / g, rel_tol=0.1)
    near(6 * math.log(10), "13.8")
    # with g = 0, y is about (m+1)/q
    g = 0.0
    q = 60.0
    phi, slope = phi_and_slope(q, 3.0)
    assert math.isclose(slope / phi, 4 / q, rel_tol=1e-3)


def problem9():
    n_avogadro, volume, r, temperature, k = 67e22, 22400.0, 8.31e7, 273.0, 1.346e-16
    per_cm3 = n_avogadro / volume
    energy = 1.5 * r * temperature / n_avogadro
    near(per_cm3, "2.99e19")
    near(energy, "5.08e-14")
    pressure = 2 / 3 * per_cm3 * energy
    assert math.isclose(pressure, r * temperature / volume)
    near(pressure, "1.013e6")
    inch = 13.6 * 981 * 2.54
    near(pressure / inch, "29.9")
    radiation = per_cm3 * k * temperature
    near(radiation, "1.099e6")
    near(radiation / inch, "32.4")
    near(radiation / pressure, "1.085")
    near(100 * (radiation / pressure - 1), "8.5")
    near(r / k / 1e22, "61.7")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8, problem9), 1):
        problem()
        print(f"Solution 39.{number}: PASS")
    print("Nine Chapter 39 worked solutions: PASS")
