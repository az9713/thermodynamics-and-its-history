"""Section 26.7: the pressure of a liquid with its vapor, by bisection and by the closed form.

Reduced units: v in v_c, p in p_c, T in T_c, energies in p_c v_c. Then R = 8/3, a = 3, b = 1/3.
"""

from datetime import date
from fractions import Fraction as Q
from math import cosh, exp, log, log10, sinh, sqrt
import random

R = 8 / 3


def pressure(v, T):
    return 8 * T / (3 * v - 1) - 3 / v**2


def slope(v, T):
    return -24 * T / (3 * v - 1)**2 + 6 / v**3


def primitive(v, T):
    return R * T * log(3 * v - 1) + 3 / v


def bisect(function, left, right):
    low = function(left)
    assert low * function(right) < 0, (left, right)
    for _ in range(300):
        middle = (left + right) / 2
        if middle in (left, right):
            break
        value = function(middle)
        if value * low > 0:
            left = middle
        else:
            right = middle
    return (left + right) / 2


def turns(T):
    def f(v):
        return (3 * v - 1)**2 / (4 * v**3) - T
    far = 2.0
    while f(far) > 0:
        far *= 2
    return bisect(f, 1 / 3 + 1e-12, 1), bisect(f, 1, far)


def outer(P, T):
    v1, v2 = turns(T)
    return (bisect(lambda v: pressure(v, T) - P, 1 / 3 + 1e-13, v1),
            bisect(lambda v: pressure(v, T) - P, v2, R * T / P + 2))


def area(P, T):
    l, g = outer(P, T)
    return primitive(g, T) - primitive(l, T) - P * (g - l)


def saturation(T, excess=0.0):
    v1, v2 = turns(T)
    low, high = max(pressure(v1, T), 0), pressure(v2, T)
    gap = 1e-9 * (high - low)
    return bisect(lambda P: area(P, T) - excess, low + gap, high - gap)


def close(x, y, tolerance):
    assert abs(x - y) <= tolerance, (x, y, tolerance)


def closed(y):
    """T_r, p_r, v_l, v_g, slope and L from half the entropy step in units of R."""
    phi = (y * cosh(y) - sinh(y)) / (sinh(y) * cosh(y) - y)
    G = 1 + 2 * phi * cosh(y) + phi**2
    T = 27 / 4 * phi * (phi + cosh(y)) / G**2
    l, g = (1 + exp(-y) / phi) / 3, (1 + exp(y) / phi) / 3
    return T, 27 * phi**2 * (1 - phi**2) / G**2, l, g, R * 2 * y / (g - l), R * T * 2 * y


def closed_at(T):
    return closed(bisect(lambda y: closed(y)[0] - T, 1e-2, 150))


def example():
    T = 0.9
    v1, v2 = turns(T)
    assert [round(x, 8) for x in (v1, pressure(v1, T), v2, pressure(v2, T))] == [
        0.71859719, 0.41984347, 1.52850496, 0.72401320]
    assert (round(area(0.64, T), 8), round(area(0.65, T), 8)) == (0.01240233, -0.00520474)
    p = saturation(T)
    l, g = outer(p, T)
    m = bisect(lambda v: pressure(v, T) - p, v1, v2)
    assert [round(x, 8) for x in (p, l, m, g)] == [0.64699835, 0.60340190, 1.09052663, 2.34884238]
    lower = p * (m - l) - (primitive(m, T) - primitive(l, T))
    upper = primitive(g, T) - primitive(m, T) - p * (g - m)
    close(lower, upper, 1e-13)
    assert round(lower, 8) == 0.06175265

    def D(v):  # free energy above the common tangent
        return primitive(l, T) - primitive(v, T) + p * (v - l)
    assert min(D(1 / 3 + k * 1e-3) for k in range(1, 20000)) > -1e-12
    print("height above the tangent at v1, 1, v2, middle:", *(round(D(v), 5) for v in (v1, 1, v2, m)))
    assert [round(D(v), 5) for v in (v1, 1.0, v2)] == [0.01894, 0.05973, 0.03796]
    print("vapor share at the critical volume", round((1 - l) / (g - l), 4))
    assert round((1 - l) / (g - l), 4) == 0.2272
    # Theorem 3 on random mixtures of three parts with a fixed mean volume
    rng = random.Random(267)
    for _ in range(20000):
        parts = [rng.uniform(0.4, 5) for _ in range(3)]
        shares = [rng.random() for _ in range(3)]
        shares = [x / sum(shares) for x in shares]
        V = sum(x * v for x, v in zip(shares, parts))
        f = -sum(x * primitive(v, T) for x, v in zip(shares, parts))
        best = -primitive(l, T) - p * (V - l) if l < V < g else -primitive(V, T)
        assert f >= best - 1e-12
    # Theorem 1: a liquid whose heat capacity is larger by R at T_r = 0.9
    kappa = R / (6 * T * (1 - T))
    delta = kappa * (1 - T)**3
    n = 20000
    h = (1 - T) / n
    # minus the integral of (theta - T)(c_g - c_l)/theta, with c_g - c_l = -6 kappa theta (1 - theta)
    integral = sum((k + .5) * h * 6 * kappa * (1 - T - (k + .5) * h) * h for k in range(n))
    close(integral, delta, 1e-10)
    moved = saturation(T, delta)
    print("kappa, delta, moved pressure, percent:", kappa, delta, moved, 100 * (moved / p - 1))
    assert (round(delta, 6), round(moved, 5), round(100 * (moved / p - 1), 2)) == (0.004938, 0.64419, -0.43)
    # near the critical point the shift is -delta/(v_g - v_l), of the order t^(5/2)
    shift = [saturation(1 - t, kappa * t**3) - saturation(1 - t) for t in (0.02, 0.005)]
    power = log(shift[0] / shift[1]) / log(4)
    print("shift near the critical point:", shift, "power", power)
    close(power, 2.5, 0.05)
    close(shift[1] / (-kappa * 0.005**3 / (4 * 0.005**0.5)), 1, 0.05)


def tables():
    want = {
        0.5: "0.02779 0.4068 45.984 0.3764 8.577", 0.6: "0.08687 0.4326 16.729 0.8357 8.171",
        0.7: "0.20046 0.4672 7.811 1.4608 7.509", 0.8: "0.38336 0.5174 4.172 2.2162 6.480",
        0.9: "0.64700 0.6034 2.349 3.0708 4.824", 0.95: "0.81188 0.6841 1.727 3.5273 3.495",
        0.99: "0.96048 0.8309 1.243 3.9043 1.593", 0.999: "0.99600 0.9402 1.067 3.9904 0.506"}
    for T, row in want.items():
        p = saturation(T)
        l, g = outer(p, T)
        step = R * log((3 * g - 1) / (3 * l - 1))
        L = 3 * (1 / l - 1 / g) + p * (g - l)
        close(L, T * step, 1e-6)
        for x, y in zip(closed_at(T), (T, p, l, g, step / (g - l), L)):
            close(x, y, 2e-6 * max(1, abs(y)))
        d = 1e-4 * (1 - T)
        close((saturation(T + d) - saturation(T - d)) / (2 * d), step / (g - l), 1e-4)
        text = f"{p:.5f} {l:.4f} {g:.3f} {step / (g - l):.4f} {L:.3f}"
        print(T, text)
        assert text == row
    # values that Section 27.2 uses
    for T, l, g, s in ((0.99, .83091, 1.24295, 3.9043), (0.999, .94018, 1.06704, 3.9904),
                       (0.9999, .98035, 1.02037, 3.9990)):
        c = closed_at(T)
        assert (round(c[2], 5), round(c[3], 5), round(c[4], 4)) == (l, g, s)
    v1, v2 = turns(27 / 32)
    close(pressure(v1, 27 / 32), 0, 1e-12)
    assert round(saturation(27 / 32), 4) == 0.4882
    for T in (0.3, 0.1, 0.05):  # cold end: v_l -> b, L -> a/b = 9
        c = closed_at(T)
        print("cold end", T, "p", c[1], "v_l", c[2], "v_g", c[3], "L", c[5])
        v1 = bisect(lambda v: (3 * v - 1)**2 / (4 * v**3) - T, 1 / 3 + 1e-12, 1)
        assert c[2] < v1 and c[1] * (c[3] - c[2]) < R * T * (1 + 1e-12)
        close(c[5], 9, 1.2 * T * T)


def series():
    # power series in x = y^2 with exact fractions
    N = 6

    def mul(a, b):
        return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]

    def div(a, b):
        q = []
        for k in range(N):
            q.append((a[k] - sum(q[i] * b[k - i] for i in range(k))) / b[0])
        return q

    def add(*rows):
        return [sum(c) for c in zip(*rows)]

    def times(c, a):
        return [c * x for x in a]

    fact = [Q(1)]
    for k in range(1, 30):
        fact.append(fact[-1] * k)
    ch = [1 / fact[2 * k] for k in range(N)]
    sh = [1 / fact[2 * k + 1] for k in range(N)]                       # sinh y / y
    up = [1 / fact[2 * k + 2] - 1 / fact[2 * k + 3] for k in range(N)]  # (y cosh y - sinh y)/y^3
    down = [Q(2)**(2 * k + 2) / fact[2 * k + 3] for k in range(N)]      # (sinh y cosh y - y)/y^3
    one = [Q(1)] + [Q(0)] * (N - 1)
    phi = div(up, down)
    G = add(one, times(2, mul(phi, ch)), mul(phi, phi))
    T = times(Q(27, 4), div(mul(phi, add(phi, ch)), mul(G, G)))
    p = times(27, div(mul(mul(phi, phi), add(one, times(-1, mul(phi, phi)))), mul(G, G)))
    mean = times(Q(1, 3), add(one, div(ch, phi)))
    half = times(Q(1, 3), div(sh, phi))                                 # over y
    assert phi[:3] == [Q(1, 2), Q(-1, 20), Q(19, 8400)]
    assert T[:3] == [1, Q(-1, 9), Q(1, 75)]
    assert mean[:2] == [1, Q(2, 5)] and half[:2] == [Q(2, 3), Q(8, 45)]
    assert p[:3] == [1, Q(-4, 9), Q(76, 675)]
    # y^2 = 9 t + (243/25) t^2: check t(y) and substitute
    A, B = Q(9), Q(243, 25)
    assert (-T[1] * A, -T[1] * B - T[2] * A * A) == (1, 0)
    assert (p[1] * A, p[1] * B + p[2] * A * A) == (-4, Q(24, 5))
    assert mean[1] * A == Q(18, 5)
    # width: 2 sqrt t (1 + c t); L = (16/3) T y = 16 sqrt t (1 + d t)
    root = B / A / 2
    assert half[0] * 3 == 2 and half[1] / half[0] * A + root == Q(147, 50)
    assert 16 * (root + T[1] * A) == Q(-184, 25)
    for t in (1e-2, 1e-3, 1e-4):
        c = closed_at(1 - t)
        close((c[3] - c[2]) / 2, 2 * sqrt(t) * (1 + 2.94 * t), 60 * t**2.5)
        close((c[3] + c[2]) / 2, 1 + 3.6 * t, 11 * t**2)
        close(c[1], 1 - 4 * t + 4.8 * t**2, 2 * t**3 + 1e-9)
        close(c[5], 16 * sqrt(t) * (1 - .46 * t), 60 * t**2.5)
        v1, v2 = turns(1 - t)
        close((c[3] - c[2]) / (v2 - v1), sqrt(3), 4 * t)


def energy_rule():
    def energy(P, T):
        l, g = outer(P, T)
        return 3 / l - 3 / g
    for T in (0.9, 0.5):
        v1, v2 = turns(T)
        low, high = max(pressure(v1, T), 0), pressure(v2, T)
        n = 4000
        grid = [low + (high - low) * (k + .5) / n for k in range(n)]
        values = [energy(P, T) for P in grid]
        tops = [k for k in range(1, n - 1) if values[k - 1] < values[k] > values[k + 1]]
        if T == 0.9:
            assert len(tops) == 1

            def rate(P):  # zero where v^2 |p'(v)| is equal at the two ends
                l, g = outer(P, T)
                return 1 / (g * g * slope(g, T)) - 1 / (l * l * slope(l, T))
            best = bisect(rate, grid[tops[0] - 2], grid[tops[0] + 2])
            print("greatest energy difference at", best, energy(best, T), "equal areas", energy(saturation(T), T))
            assert (round(best, 5), round(energy(best, T), 4), round(energy(saturation(T), T), 4)) == (
                0.51798, 3.8604, 3.6946)
        else:
            assert not tops and values == sorted(values, reverse=True)


def clausius():
    # p = R T/(v - alpha) - c/(T (v + beta)^2) for carbon dioxide at 13.1 degrees
    T, r, c, alpha, beta = 273 + 13.1, 1.00682 / 273, 2.0935, .000843, .000977

    def p(v):
        return r * T / (v - alpha) - c / (T * (v + beta)**2)

    def F(v):
        return r * T * log(v - alpha) + c / (T * (v + beta))
    printed = ((.013768, 47.98), (.013037, 49.27), (.012, 51.12), (.011, 52.87), (.010, 54.50), (.009, 55.84),
               (.008, 56.63), (.007, 56.38), (.006, 54.28), (.005, 49.00), (.004, 38.83), (.0035, 32.05),
               (.00325, 28.83), (.003, 26.53), (.00285, 26.11), (.00275, 26.52), (.0025, 31.52),
               (.0021828, 54.66), (.0020532, 74.96))
    worst = max(abs(p(v) - q) for v, q in printed)
    print("Clausius's table: greatest difference", round(worst, 3))
    assert worst < 0.021

    def dp(v):
        return -r * T / (v - alpha)**2 + 2 * c / (T * (v + beta)**3)
    v1, v2 = bisect(dp, .0022, .0035), bisect(dp, .006, .012)

    def lobes(P):
        l, m, g = (bisect(lambda v: p(v) - P, x, y) for x, y in ((.0009, v1), (v1, v2), (v2, .05)))
        return P * (m - l) - F(m) + F(l), F(g) - F(m) - P * (g - m)
    level = bisect(lambda P: lobes(P)[1] - lobes(P)[0], 40, 56)
    print("Clausius's curve: equal areas at", level, "lobes at 48.89", lobes(48.89))
    assert round(level, 2) == 49.42
    assert [round(1000 * x, 1) for x in lobes(48.89)] == [34.7, 40.5]


def carbon_dioxide():
    a, b, warm = .00874, .0023, 1 / 273
    pc, unit = a / 27 / b**2, 27 * b * (1 + a) * (1 - b) / (8 * a)
    celsius = (1 / unit - 1) / warm
    print("critical point of the equation", pc, celsius, "pressure turns negative below", (27 / 32 / unit - 1) / warm)
    assert (round(pc, 1), round(celsius, 1), round((27 / 32 / unit - 1) / warm, 1)) == (61.2, 32.4, -15.3)
    want = {-25.5: (-17.0, 24.9, 33.6), 0: (23.1, 38.4, 43.5), 5.45: (30.6, 41.8, 45.9), 11.45: (38.4, 45.8, 48.8),
            16.92: (45.0, 49.5, 51.6), 22.22: (51.1, 53.3, 54.6), 25.39: (54.5, 55.7, 56.5), 28.30: (57.4, 57.9, 58.3)}
    seen = {-25.5: 17, 0: 35.04, 5.45: 40.44, 11.45: 47.04, 16.92: 53.77, 22.22: 61.13, 25.39: 65.78, 28.30: 70.39}
    for t, row in want.items():
        T = (1 + warm * t) * unit
        v1, v2 = turns(T)
        got = tuple(round(pc * x, 1) for x in (pressure(v1, T), saturation(T), pressure(v2, T)))
        print(t, round(T, 4), got, seen[t], round(pc * saturation(T) - seen[t], 1))
        assert got == row, (got, row)
        assert (seen[t] > row[2]) == (t > 16)
    assert [round(x, 1) for x in (24.891 - 17, 33.557 - 17, 43.473 - 35.04)] == [7.9, 16.6, 8.4]
    assert round(12.4 / (36 - 35.04)) == 13 and seen[22.22] < pc < seen[25.39]
    T0, T28 = unit, (1 + warm * 28.3) * unit
    assert (round(pc * saturation(T0) - 35.04, 1), round(pc * saturation(T28) - 70.39, 1)) == (3.4, -12.4)


def water():
    # van der Waals p. 123: constants from r = 606.5 - 0.695 t, 424 and 47.05
    r0 = 606.5 + .695 * 273
    first, second = 424 * r0 / (47.05 * 273) * log10(exp(1)), 424 * .695 / 47.05
    print("water constants", first, second)
    assert (round(first, 1), round(second, 2)) == (11.4, 6.26)
    at100 = 4.525 * 10**(11.4 * 100 / 373 - 6.277 * log10(1 + 100 / 273))
    assert round(at100) == 726
    assert round(4.525 * 10**(11.4 * -32 / 241 - 6.277 * log10(1 - 32 / 273)), 3) == 0.303


def main():
    assert date(1875, 2, 18).strftime("%A") == "Thursday" and date(1879, 9, 19).strftime("%A") == "Friday"
    example()
    tables()
    series()
    energy_rule()
    clausius()
    carbon_dioxide()
    water()
    print("Section 26.7: PASS")


if __name__ == "__main__":
    main()
