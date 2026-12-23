"""Checks for section 26.2: Clausius's theorem of 13 June 1870 and what follows from it.

Writes no file. Ends with PASS.
"""

from datetime import date
from fractions import Fraction
from itertools import product

import numpy as np
import sympy as sp
from scipy.integrate import quad


def clausius_lines():
    """Clausius pp. 128-130: one coordinate, then the vector identity (26.61)-(26.64)."""
    t, m = sp.symbols("t m", positive=True)
    x = sp.Function("x")(t)
    X = m * x.diff(t, 2)
    lhs = (x**2).diff(t, 2)
    assert sp.simplify(lhs - 2 * x.diff(t) ** 2 - 2 * x * x.diff(t, 2)) == 0
    assert sp.simplify(m / 2 * x.diff(t) ** 2 - (-X * x / 2 + m / 4 * lhs)) == 0
    pos = [sp.Function(c)(t) for c in "xyz"]
    inertia = m * sum(q**2 for q in pos)
    kinetic = m * sum(q.diff(t) ** 2 for q in pos) / 2
    moment = sum(q * m * q.diff(t, 2) for q in pos)
    assert sp.expand(inertia.diff(t) - 2 * m * sum(q * q.diff(t) for q in pos)) == 0
    assert sp.expand(inertia.diff(t, 2) - 4 * kinetic - 2 * moment) == 0


def oscillator():
    """(26.66): incomplete period."""
    s = sp.symbols("s", real=True)
    m, A, w = sp.symbols("m A omega", positive=True)
    x = A * sp.cos(w * s)
    scale = m * A**2 * w**2
    K = m * x.diff(s) ** 2 / 2
    W = m * w**2 * x**2 / 2  # -x F / 2
    Idot = m * (x**2).diff(s)
    tau = sp.pi / (4 * w)
    mk = sp.integrate(K, (s, 0, tau)) / tau / scale
    mw = sp.integrate(W, (s, 0, tau)) / tau / scale
    end = (Idot.subs(s, tau) - Idot.subs(s, 0)) / (4 * tau) / scale
    assert sp.simplify(mk - (sp.Rational(1, 4) - 1 / (2 * sp.pi))) == 0
    assert sp.simplify(mw - (sp.Rational(1, 4) + 1 / (2 * sp.pi))) == 0
    assert sp.simplify(end + 1 / sp.pi) == 0 and sp.simplify(mk - mw - end) == 0
    print(f"oscillator: {float(mk):.5f} {float(mw):.5f} {float(end):.5f}")
    period = 2 * sp.pi / w
    assert sp.simplify(sp.integrate(K, (s, 0, period)) / period / scale - sp.Rational(1, 4)) == 0


def counterexample():
    """(26.66a): the real trajectory with its joins, omega = 2 pi, m = 1, times in units of s0."""
    w = 2 * np.pi
    top = 4**8

    def target(n):  # amplitude on the unit interval [n, n+1) away from a join
        if n < 2:
            return 1.0
        k = 0
        while 4 ** (k + 1) <= n:
            k += 1
        return 1.0 if n < 2 * 4**k else 2.0

    nodes, weights = np.polynomial.legendre.leggauss(24)
    u = (nodes + 1) / 2
    wu = weights / 2
    h = u**3 * (10 - 15 * u + 6 * u**2)
    h1 = 30 * u**2 * (1 - u) ** 2
    h2 = 60 * u * (1 - u) * (1 - 2 * u)
    cache = {}

    def unit(a0, a1):
        if (a0, a1) not in cache:
            A = a0 + (a1 - a0) * h
            A1 = (a1 - a0) * h1
            A2 = (a1 - a0) * h2
            c, sn = np.cos(w * u), np.sin(w * u)  # integer start times
            x = A * c
            v = A1 * c - A * w * sn
            acc = A2 * c - 2 * A1 * w * sn - A * w**2 * c
            cache[(a0, a1)] = (np.dot(wu, v**2 / 2), np.dot(wu, -x * acc / 2), x[0] * v[0])
        return cache[(a0, a1)]

    SK = SW = 0.0
    previous = 1.0
    seen = {}
    marks = {4**k for k in range(3, 9)} | {2 * 4**k for k in range(3, 8)}
    for n in range(top):
        a = target(n)
        k_part, w_part, _ = unit(previous, a)
        SK += k_part
        SW += w_part
        previous = a
        if n + 1 in marks:
            seen[n + 1] = (SK / (n + 1) / w**2, SW / (n + 1) / w**2)
    for k in range(3, 9):
        print(f"tau=4^{k}: K {seen[4**k][0]:.5f}  virial {seen[4**k][1]:.5f}", end="")
        if 2 * 4**k in seen:
            print(f"  | tau=2*4^{k}: K {seen[2 * 4**k][0]:.5f}  virial {seen[2 * 4**k][1]:.5f}", end="")
        print()
    assert abs(seen[4**8][0] - 0.75) < 1e-3 and abs(seen[2 * 4**7][0] - 0.5) < 1e-3
    for tau, (k_mean, w_mean) in seen.items():
        assert abs(k_mean - w_mean) < 2 / tau * 4
    # the geometric weights of the proof
    for n in (6, 10):
        ones = 1 + sum(4**k for k in range(0, n + 1))
        twos = sum(2 * 4**k for k in range(0, n))
        total = 2 * 4**n
        assert ones + twos == total
        assert abs(Fraction(ones, total) - Fraction(2, 3)) < Fraction(1, 1000)
    assert Fraction(2, 3) * 1 + Fraction(1, 3) * Fraction(1, 4) == Fraction(3, 4)
    assert Fraction(2, 3) * Fraction(1, 4) + Fraction(1, 3) * 1 == Fraction(1, 2)


def kepler():
    """(26.66c): eccentricity 0.6, units G M m / a."""
    e = 0.6
    period = quad(lambda E: 1 - e * np.cos(E), 0, 2 * np.pi)[0]
    U = quad(lambda E: -1 / (1 - e * np.cos(E)) * (1 - e * np.cos(E)), 0, 2 * np.pi)[0] / period
    K = quad(lambda E: (1 / (1 - e * np.cos(E)) - 0.5) * (1 - e * np.cos(E)), 0, 2 * np.pi)[0] / period
    print(f"Kepler e=0.6: <K> {K:.6f}  -<U>/2 {-U / 2:.6f}")
    assert abs(K - 0.5) < 1e-12 and abs(-U / 2 - 0.5) < 1e-12


def pairs_and_wall():
    """(26.67)-(26.72)."""
    d = sp.Matrix(sp.symbols("d_x d_y d_z", real=True))
    r1 = sp.Matrix(sp.symbols("x y z", real=True))
    r2 = r1 + d
    phi = sp.symbols("phi", real=True)
    rij = sp.sqrt(d.dot(d))
    F1 = phi * d / rij
    assert sp.simplify(r1.dot(F1) + r2.dot(-F1) + rij * phi) == 0
    # pyramids, origin outside: cube [1,2]^3, faces x_k = 2 (outward +) and x_k = 1 (outward -)
    signed = sum(Fraction(2, 3) - Fraction(1, 3) for _ in range(3))
    assert signed == 1
    # divergence form on the same cube, pressure 1: integral of r . n dA = 3 V
    assert sum(2 - 1 for _ in range(3)) == 3
    # one particle between walls 0 and L, speed speed
    m, speed, L = sp.symbols("m w L", positive=True)
    impulse, interval = -2 * m * speed, 2 * L / speed
    assert sp.simplify(-L * impulse / interval / 2 - m * speed**2 / 2) == 0


def canonical():
    """(26.73)-(26.74) on a solvable case: two particles on a line, U = c (x2 - x1)^2."""
    T, c = 0.7, 1.3

    def lnQ(L):
        inner = lambda x: quad(lambda y: np.exp(-c * (y - x) ** 2 / T), 0, L)[0]
        return np.log(quad(inner, 0, L)[0])

    def mean_rgradU(L):
        inner = lambda x: quad(lambda y: 2 * c * (y - x) ** 2 * np.exp(-c * (y - x) ** 2 / T), 0, L)[0]
        return quad(inner, 0, L)[0] / np.exp(lnQ(L))

    L, h = 2.0, 1e-4
    left = T * (lnQ(L + h) - lnQ(L - h)) / (2 * h) * L  # p L
    right = 2 * T - mean_rgradU(L)  # one dimension: factor 1, not 1/3
    print(f"canonical, one dimension: {left:.8f} {right:.8f}")
    assert abs(left - right) < 1e-6


def rods():
    """(26.77)-(26.78): event-driven elastic rods on a line in exact fractions."""
    d, L = Fraction(1), Fraction(10)
    for N, velocities in ((1, [3]), (2, [3, -2]), (3, [3, -2, 5])):
        x = [d / 2 + i * (L - N * d) / (N + 1) + i * d for i in range(N)]
        v = [Fraction(q) for q in velocities]
        twoK = sum(q * q for q in v)
        free = L - N * d
        # in the reduced system each speed |v| returns to the same state after 2*free/|v|
        period = 2 * free * 1  # multiple of all periods for integer speeds
        t = Fraction(0)
        right = left = Fraction(0)
        contacts = [Fraction(0)] * (N - 1)
        steps = 0
        while t < period:
            events = []
            if v[0] < 0:
                events.append(((x[0] - d / 2) / -v[0], "left"))
            if v[-1] > 0:
                events.append(((L - d / 2 - x[-1]) / v[-1], "right"))
            for i in range(N - 1):
                if v[i] > v[i + 1]:
                    events.append(((x[i + 1] - x[i] - d) / (v[i] - v[i + 1]), i))
            dt = min(e[0] for e in events)
            if t + dt > period:
                break
            t += dt
            x = [q + u * dt for q, u in zip(x, v)]
            for when, what in events:
                if when != dt:
                    continue
                if what == "left":
                    left += 2 * -v[0]
                    v[0] = -v[0]
                elif what == "right":
                    right += 2 * v[-1]
                    v[-1] = -v[-1]
                else:
                    contacts[what] += v[what] - v[what + 1]  # impulse for unit masses
                    v[what], v[what + 1] = v[what + 1], v[what]
            steps += 1
            assert steps < 10000
        p = twoK / free
        # a collision counted at t=period belongs to the next period
        assert right / period == p and left / period == p, (N, right / period, left / period, p)
        assert all(c / period == p for c in contacts), (N, [c / period for c in contacts], p)
        assert p * (L - d) == twoK + (N - 1) * d * p
        print(f"rods N={N}: p = {p}  = 2K/(L-Nd), contacts {[str(c / period) for c in contacts]}")
    # counting: volume of the ordered region for N = 2 and 3 is free^N / N!
    for N, fact in ((2, 2), (3, 6)):
        y = sp.symbols(f"y1:{N + 1}")
        free = sp.symbols("f", positive=True)
        integral = sp.Integer(1)
        for i in range(N):
            upper = y[i + 1] if i + 1 < N else free
            integral = sp.integrate(integral, (y[i], 0, upper))
        assert sp.simplify(integral - free**N / fact) == 0


def small_checks():
    """Laplacian of r^2, and the coefficient of rho^2 for rods."""
    x, y, z = sp.symbols("x y z")
    assert sum(sp.diff(x**2 + y**2 + z**2, q, 2) for q in (x, y, z)) == 6
    rho, d = sp.symbols("rho d", positive=True)
    assert sp.series(rho / (1 - rho * d), rho, 0, 3).removeO().coeff(rho, 2) == d
    # collision lemma on one particle between walls, window of 5 periods
    m, w, L = Fraction(2), Fraction(3), Fraction(5)
    tau = 5 * 2 * L / w
    kinetic = m * w * w / 2
    impulses = 5 * (L * (-2 * m * w) + 0 * (2 * m * w))
    assert 0 == 2 * kinetic * tau + impulses  # D(tau) - D(0) = 0


def pair_integral():
    """(26.76): ideal gas and the sign of an attraction."""
    r = sp.symbols("r", positive=True)
    rho = sp.symbols("rho", positive=True)
    u = -sp.exp(-r)  # attraction: u' > 0
    correction = -2 * sp.pi / 3 * rho**2 * sp.integrate(r**3 * u.diff(r), (r, 0, sp.oo))
    assert correction < 0
    assert sp.simplify(sp.Rational(1, 2) * 4 * sp.pi / 3 - 2 * sp.pi / 3) == 0


if __name__ == "__main__":
    assert date(1870, 6, 13).weekday() == 0
    clausius_lines()
    oscillator()
    counterexample()
    kepler()
    pairs_and_wall()
    canonical()
    rods()
    small_checks()
    pair_integral()
    print("PASS")
