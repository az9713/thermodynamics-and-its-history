"""Recomputes the numbers of the nine Chapter 35 worked solutions.

Closed forms are checked against a second route (quadrature or finite differences) where one exists.
Standard library only. Writes no file. Ends with PASS.
"""

import math


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def integrate(f, lo, hi, n=4000):
    """Simpson's rule."""
    h = (hi - lo) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(lo + i * h) for i in range(n + 1))


def problem1():
    # determinant of a friction motion with three coordinates: each pair (q, p) shrinks by exp(-gamma t)
    gamma, t, n, steps = 0.2, 5.0, 3, 2000

    def run(q, p):
        h = t / steps
        f = lambda q, p: (p, -math.sin(q) - gamma * p)
        for _ in range(steps):
            k1 = f(q, p)
            k2 = f(q + h / 2 * k1[0], p + h / 2 * k1[1])
            k3 = f(q + h / 2 * k2[0], p + h / 2 * k2[1])
            k4 = f(q + h * k3[0], p + h * k3[1])
            q += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            p += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        return q, p

    d = 1e-5
    a, b = run(0.7 + d, 0.3), run(0.7 - d, 0.3)
    c, e = run(0.7, 0.3 + d), run(0.7, 0.3 - d)
    det = ((a[0] - b[0]) * (c[1] - e[1]) - (c[0] - e[0]) * (a[1] - b[1])) / (4 * d * d)
    near(det ** n, "0.0498")
    near(math.exp(-n * gamma * t), "0.0498")
    near(math.exp(n * gamma * t), "20.1")


def problem2():
    def numbers(theta, omega):
        line = lambda k: integrate(lambda x: math.exp(-k * x * x / (2 * theta)), -12 / math.sqrt(k), 12 / math.sqrt(k))
        z = line(1.0) * line(omega ** 2)
        psi = -theta * math.log(z)
        second = integrate(lambda x: x * x / 2 * math.exp(-x * x / (2 * theta)), -12, 12) / line(1.0)
        energy = 2 * second
        return psi, energy, (psi - energy) / theta

    psi, energy, eta = numbers(1.0, 1.0)
    near(psi, "-1.838")
    near(energy, "1.000")
    near(eta, "-2.838")
    d = 1e-4
    up, down = numbers(1.3 + d, 0.8), numbers(1.3 - d, 0.8)
    assert math.isclose((up[1] - down[1]) / (2 * d), 1.3 * -(up[2] - down[2]) / (2 * d), rel_tol=1e-6)


def problem3():
    n = 20000
    near(math.sqrt((n * 0.5) / (n / 2) ** 2), "0.01")
    near(n / 3, "6667")


def problem4():
    for m in (1, 2, 3, 6):
        v = lambda y: math.pi ** (m / 2) / math.gamma(m / 2 + 1) * y ** (m / 2)
        y, d = 2.0, 1e-4
        om = lambda x: (v(x + d) - v(x - d)) / (2 * d)
        assert math.isclose(v(y) / om(y), 2 * y / m, rel_tol=1e-6)
        slope = (math.log(om(y + 1e-3)) - math.log(om(y - 1e-3))) / 2e-3
        if m == 2:
            assert abs(slope) < 1e-6
        else:
            assert math.isclose(1 / slope, 2 * y / (m - 2), rel_tol=1e-5)


def problem5():
    xlog = lambda p: p * math.log(p) if p else 0.0
    near(0.25 * xlog(4), "1.386")
    near(xlog(1), "0.000")
    for shift, printed in ((0.125, "0.693"), (0.25, "1.386")):
        n = 8000
        density = [4 if (i / n - shift) % 1 < 0.25 else 0 for i in range(n)]
        means = [sum(density[k * n // 4:(k + 1) * n // 4]) / (n / 4) for k in range(4)]
        near(sum(xlog(p) / 4 for p in means), printed)


def problem6():
    near(20 * math.log(2), "13.863")
    assert math.comb(20, 10) == 184756
    near(math.log(184756), "12.127")
    change = 20 * math.log(2) - math.log(184756)
    near(change, "1.736")
    near(0.5 * math.log(10 * math.pi), "1.724")
    near(0.5 * math.log(10.5 * math.pi), "1.748")
    assert 0.5 * math.log(10 * math.pi) < change < 0.5 * math.log(10.5 * math.pi)
    for nu in range(1, 8):
        integral = lambda j: integrate(lambda x: math.sin(x) ** j, 0, math.pi / 2, 2000)
        c = math.comb(2 * nu, nu) / 4 ** nu
        assert math.isclose(integral(2 * nu), math.pi * c / 2, rel_tol=1e-9)
        assert math.isclose(integral(2 * nu + 1), 1 / ((2 * nu + 1) * c), rel_tol=1e-9)
        assert math.isclose(integral(2 * nu - 1), 1 / (2 * nu * c), rel_tol=1e-9)


def problem7():
    n, x = 1000, 5.0
    log_omega = lambda y: (n / 2 - 1) * math.log(y)
    h = (log_omega(x + 1e-4) - log_omega(x - 1e-4)) / 2e-4 / 2
    assert math.isclose(1 / (4 * h), x / (n - 2), rel_tol=1e-6)
    near(n / (n - 2), "1.002")


def problem8():
    # (a) constant density: divergence of (y, -x) by differences
    f = lambda x, y: (y, -x)
    d = 1e-5
    div = (f(0.3 + d, 0.7)[0] - f(0.3 - d, 0.7)[0] + f(0.3, 0.7 + d)[1] - f(0.3, 0.7 - d)[1]) / (2 * d)
    assert abs(div) < 1e-9
    # (b) D(y) = D(1)/y satisfies the condition and grows without bound at 0
    dens = lambda y: 1 / y
    for x, t in ((1.0, 0.5), (0.3, 2.0)):
        assert math.isclose(dens(x * math.exp(-t)) * math.exp(-t), dens(x))
    assert dens(1e-9) > 1e8


def problem9():
    kappa, c = 6.49e-17, 7.06e-15
    near(8.31e7 / (2 * 6.4e23), "6.49e-17")
    near(kappa / c, "9.19e-3")
    near((kappa / c) ** (1 / 3), "0.2095")
    for q, printed in ((1.0, "0.419"), (0.1, "0.90")):
        coefficient = 2 * (kappa / (q * c)) ** (1 / 3)
        near(coefficient, printed)
        t = 1500.0
        v = (coefficient / t) ** 3
        assert math.isclose(2 * kappa * t * t * 4 * c * v * t ** 3, q * (c * v * t ** 4) ** 2, rel_tol=1e-9)


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8, problem9), 1):
        problem()
        print(f"Solution 35.{number}: PASS")
    print("Nine Chapter 35 worked solutions: PASS")
