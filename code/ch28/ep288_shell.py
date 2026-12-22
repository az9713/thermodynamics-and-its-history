"""Checks for Chapter 28, section 28.8: preserved volume, energy shells, shares and averages."""

from fractions import Fraction
from math import cos, erf, exp, gamma, log, pi, sin, sqrt

import numpy as np
from scipy.integrate import dblquad, quad, solve_ivp


def near(a, b, tol=1e-8):
    assert abs(a - b) <= tol * max(1, abs(b)), (a, b)


def check_volume():
    """Linearized flow of H = p1^2/2 + p2^2 + q1^4/4 + q1 q2 + q2^2 + p1 q2/3."""
    def grad(z):
        q1, q2, p1, p2 = z
        return np.array([q1**3 + q2, q1 + 2 * q2 + p1 / 3, p1 + q2 / 3, 2 * p2])

    def hess(z):
        q1 = z[0]
        return np.array([[3 * q1**2, 1, 0, 0], [1, 2, 1 / 3, 0],
                         [0, 1 / 3, 1, 0], [0, 0, 0, 2]], float)

    turn = np.block([[np.zeros((2, 2)), np.eye(2)], [-np.eye(2), np.zeros((2, 2))]])
    energy = lambda z: z[2]**2 / 2 + z[3]**2 + z[0]**4 / 4 + z[0] * z[1] + z[1]**2 + z[2] * z[1] / 3

    def rhs(_, y):
        z, m = y[:4], y[4:].reshape(4, 4)
        return np.concatenate([turn @ grad(z), (turn @ hess(z) @ m).ravel()])

    start = np.array([0.7, -0.4, 0.3, 0.9])
    sol = solve_ivp(rhs, (0, 6), np.concatenate([start, np.eye(4).ravel()]),
                    method="DOP853", rtol=1e-12, atol=1e-13)
    end, matrix = sol.y[:4, -1], sol.y[4:, -1].reshape(4, 4)
    near(np.linalg.det(matrix), 1, 1e-8)
    near(energy(end), energy(start), 1e-9)
    # Maxwell's (21): dq1 dq2 dp2 / qdot1 on the shell, coordinates (q1,q2,p2)
    def tangent(z):
        g = grad(z)
        rows = np.eye(4)[[0, 1, 3]].copy()
        for row, k in zip(rows, (0, 1, 3)):
            row[2] = -g[k] / g[2]
        return rows
    image = tangent(start) @ matrix.T
    local = np.linalg.det(image[:, [0, 1, 3]])
    near(abs(local) / abs(grad(end)[2]), 1 / abs(grad(start)[2]), 1e-7)
    print(f"flow matrix determinant - 1 = {np.linalg.det(matrix) - 1:.1e}; "
          f"shell element dq dp2: factor {abs(local):.6f}, qdot1 ratio "
          f"{abs(grad(end)[2] / grad(start)[2]):.6f}")


def check_shell_measure():
    """H = p^2/2 + q^2/2 and H = p^2/2 + q^4/4: band average against dq/|p| form, n = 1."""
    for power, coefficient in ((2, 0.5), (4, 0.25)):
        energy = 1.3
        top = lambda e: (e / coefficient)**(1 / power)
        def shell(phi, e=energy):
            # q = top sin(theta) removes the end singularity
            f = lambda th: phi(top(e) * sin(th)) * top(e) * cos(th) / sqrt(
                max(2 * (e - coefficient * (top(e) * sin(th))**power), 1e-300))
            return 2 * quad(f, -pi / 2, pi / 2, limit=200)[0]
        exact = shell(lambda q: q * q) / shell(lambda q: 1.0)
        errors = []
        for eta in (0.1, 0.01, 0.001):
            number = quad(lambda e: shell(lambda q: q * q, e), energy, energy + eta)[0]
            volume = quad(lambda e: shell(lambda q: 1.0, e), energy, energy + eta)[0]
            errors.append(number / volume - exact)
        assert abs(errors[2]) < abs(errors[1]) < abs(errors[0]) < 0.06
        print(f"  q^{power} well: shell mean of q^2 {exact:.6f}, band minus shell", [f"{x:.2e}" for x in errors])


def check_shares():
    """Maxwell's (41) and (49) and the moments of one share."""
    for n in (2, 3, 5, 30):
        # u = z_i^2/(E-V) has density u^(-1/2)(1-u)^((n-3)/2)/B(1/2,(n-1)/2)
        beta = gamma(0.5) * gamma((n - 1) / 2) / gamma(n / 2)
        # substitute u = sin^2(theta): 2 cos^(n-2)(theta)/B
        for k, want in ((0, 1), (1, 1 / n), (2, 3 / (n * (n + 2)))):
            got = quad(lambda th: 2 * sin(th)**(2 * k) * cos(th)**(n - 2) / beta, 0, pi / 2)[0]
            near(got, want)
        # Maxwell's prefactor in (49), E-V = 1.7, mu_n = 0.6
        ev, mu = 1.7, 0.6
        a_top = sqrt(2 * ev / mu)
        pre = 2**-0.5 * gamma(n / 2) / (gamma(0.5) * gamma((n - 1) / 2)) * sqrt(mu)
        total = quad(lambda th: pre * (ev * cos(th)**2)**((n - 3) / 2) / ev**((n - 2) / 2)
                     * a_top * cos(th), -pi / 2, pi / 2)[0]
        near(total, 1)
        print(f"  n={n}: mean share {1/n:.6f}, relative standard deviation {sqrt(2*(n-1)/(n+2)):.6f}")
    # shell integral of delta(E-V-|z|^2) in n = 3 through a thin band
    r = lambda e: 4 / 3 * pi * e**1.5
    near((r(1.7 + 1e-5) - r(1.7 - 1e-5)) / 2e-5, pi**1.5 / gamma(1.5) * 1.7**0.5, 1e-8)
    # one momentum of a system of N atoms, theta fixed: density at a=0 against Gaussian
    for n in (3, 30, 300, 3000):
        from math import lgamma
        ratio = exp(lgamma(n / 2) - lgamma((n - 1) / 2)) / sqrt(n / 2)
        print(f"  n={n}: density at zero momentum over its Gaussian limit {ratio:.6f}")
    near(sqrt(2 * (2e20 - 1e20) / (1e20 * (2e20 + 2))), 1e-10)
    # block of r = 2 momenta out of n = 7 with a fixed seed
    rng = np.random.default_rng(28)
    x = rng.normal(size=(400000, 7))
    share = (x[:, :2]**2).sum(1) / (x**2).sum(1)
    assert abs(share.mean() - 2 / 7) < 4 * share.std() / sqrt(len(x))


def check_two_oscillators():
    """E1 = 9, E2 = 1, frequencies 1 and sqrt 2; ensemble at E = 10."""
    e1, e2, w1, w2 = 9.0, 1.0, 1.0, sqrt(2)
    for T in (10, 100, 1000, 10000):
        k1 = e1 * (0.5 - sin(2 * w1 * T) / (4 * w1 * T))
        k2 = e2 * (0.5 - sin(2 * w2 * T) / (4 * w2 * T))
        print(f"  T={T}: time means {k1:.6f} {k2:.6f}")
        assert abs(k1 - 4.5) <= e1 / (4 * w1 * T) and abs(k2 - 0.5) <= e2 / (4 * w2 * T)
    # E = |z|^2 in four dimensions: share of oscillator 1 is uniform on [0, 1]
    rng = np.random.default_rng(288)
    x = rng.normal(size=(400000, 4))
    y = x**2 / (x**2).sum(1, keepdims=True)
    share = y[:, :2].sum(1)
    grid = np.sort(share)
    gap = np.max(np.abs(grid - np.arange(1, len(grid) + 1) / len(grid)))
    assert gap < 0.004
    assert abs(10 * y[:, 0].mean() - 2.5) < 0.02
    print("  ensemble mean of each kinetic energy 2.5; spread of the time mean",
          f"sd = {10 / 2 / sqrt(12):.6f}")


def check_canonical():
    """k_B T = 1 everywhere. Three cases where p H_p or q H_q does not average to 1."""
    def mean(product, energy, low, high):
        z = quad(lambda x: exp(-energy(x)), low, high)[0]
        return quad(lambda x: product(x) * exp(-energy(x)), low, high)[0] / z
    near(mean(lambda x: x * x, lambda x: x * x / 2, -np.inf, np.inf), 1)
    near(mean(lambda x: 4 * x**4, lambda x: x**4, -np.inf, np.inf), 1)
    # relativistic form |p|: product equals the energy
    near(mean(lambda x: x, lambda x: x, 0, np.inf), 1)
    # spring stopped at |x| <= a
    for a in (0.5, 1, 2, 4):
        got = mean(lambda x: x * x, lambda x: x * x / 2, -a, a)
        want = 1 - 2 * a * exp(-a * a / 2) / (sqrt(2 * pi) * erf(a / sqrt(2)))
        near(got, want)
        print(f"  spring stopped at {a}: <q H_q>/kT = {got:.6f}")
    # pendulum angle, H = -h cos(angle), over a full turn, h/kT
    for h in (0.0, 0.1, 1.0, 10.0, 100.0):
        got = mean(lambda x: h * x * sin(x), lambda x: h * (1 - cos(x)), -pi, pi)
        z = quad(lambda x: exp(-h * (1 - cos(x))), -pi, pi)[0]
        near(got, 1 - 2 * pi * exp(-2 * h) / z, 1e-7)
        print(f"  pendulum h/kT={h}: <q H_q>/kT = {got:.6f}")
    # linear rotor H = p_t^2/2 + p_f^2/(2 sin^2 t)
    def rotor(which):
        inner = lambda pt, pf, t: exp(-pt**2 / 2 - pf**2 / (2 * sin(t)**2))
        z = quad(lambda t: 2 * pi * sin(t), 0, pi)[0]
        value = quad(lambda t: dblquad(
            lambda pf, pt: (pt**2 if which == 0 else pf**2 / sin(t)**2) * inner(pt, pf, t),
            -9, 9, lambda _: -9 * sin(t), lambda _: 9 * sin(t))[0], 0.02, pi - 0.02, limit=8,
            epsabs=1e-6, epsrel=1e-6)[0]
        zc = 2 * pi * 2 * cos(0.02)
        assert abs(z - 4 * pi) < 1e-9
        return value / zc
    for which in (0, 1):
        near(rotor(which), 1, 1e-6)


def check_ratios():
    for f, want in ((3, Fraction(5, 3)), (5, Fraction(7, 5)), (7, Fraction(9, 7))):
        assert 1 + Fraction(2, f) == want


def check_dates_and_scaling():
    from datetime import date
    assert (date(1879, 11, 5) - date(1878, 5, 6)).days == 548
    hours = 2 * 1720**2
    print(f"  1720 m column at two hours for one metre: {hours / 24 / 365.25:.1f} years; "
          f"20 cm: {120 * 0.2**2:.2f} minutes")


def main():
    check_volume()
    check_shell_measure()
    check_shares()
    check_two_oscillators()
    check_canonical()
    check_ratios()
    check_dates_and_scaling()
    print("Shell invariance, energy shares, oscillator averages, boundary terms and ratios: PASS")


if __name__ == "__main__":
    main()
