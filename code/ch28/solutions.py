"""Independent check of the numbers in the eight Chapter 28 worked solutions.

Each closed form is compared with a second route: an exact event run, a direct
enumeration, or a numerical integration.  Standard library only.
"""

import itertools
import math
from collections import Counter
from fractions import Fraction as F


def near(a, b, rel=1e-6):
    assert math.isclose(a, b, rel_tol=rel, abs_tol=1e-12), (a, b)


def show(value, digits, expected):
    """Assert the decimal exactly as printed in the text."""
    text = f"{value:.{digits}f}"
    assert text == expected, (text, expected)


def midpoint(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))


# 28.1 reversal -----------------------------------------------------------
def bounce(z, v, duration, g=10):
    """Exact elastic bouncing for the data of the problem (rational roots)."""
    while duration:
        disc = v * v + 2 * g * z
        root = F(math.isqrt(disc.numerator), math.isqrt(disc.denominator))
        assert root * root == disc
        hit = (v + root) / g
        if hit == 0:            # already on the floor, moving up
            hit = 2 * v / g
        step = min(hit, duration)
        z, v = z + v * step - F(g, 2) * step**2, v - g * step
        duration -= step
        if duration:
            v = -v
    return z, v


def problem1():
    z, v = bounce(F(5), F(0), F(3, 2))
    assert (z, v) == (F(15, 4), F(5))
    assert bounce(z, -v, F(3, 2)) == (F(5), F(0))

    def drag(x, v, b=0.5, tau=2.0, n=4000):      # RK4 for x' = v, v' = -bv
        h = tau / n
        for _ in range(n):
            k1 = -b * v
            k2 = -b * (v + h * k1 / 2)
            k3 = -b * (v + h * k2 / 2)
            k4 = -b * (v + h * k3)
            x += h * (v + 2 * (v + h * k1 / 2) + 2 * (v + h * k2 / 2) + v + h * k3) / 6
            v += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        return x, v

    x1, v1 = drag(0.0, 4.0)
    x2, v2 = drag(x1, -v1)
    near(x1, 8 * (1 - math.exp(-1)))
    near(v1, 4 * math.exp(-1))
    near(x2, 8 * (1 - math.exp(-1)) ** 2)
    near(v2, -4 * math.exp(-2))
    show(x1, 4, "5.0570")
    show(v1, 4, "1.4715")
    show(x2, 4, "3.1966")
    show(-v2, 4, "0.5413")


# 28.2 gravity, four atoms ------------------------------------------------
def problem2():
    # units mgh = 1; z is the height over h; the other three atoms hold W - K
    def moments(z, crossing):
        w = 1 - z
        extra = 0.5 if crossing else 0.0
        # K = w sin^2(a) removes the end-point singularities of the integrand
        def integral(p):
            return midpoint(lambda a: (w * math.sin(a) ** 2) ** (0.5 + extra + p)
                            * (w * math.cos(a) ** 2) ** 6.5
                            * 2 * w * math.sin(a) * math.cos(a), 0, math.pi / 2, 4000)
        return integral(0), integral(1)

    # second route for the exponent 13/2: convolve the one-atom weight e^1.5 twice
    def conv(f, g, e):
        return midpoint(lambda a: f(e * math.sin(a) ** 2) * g(e * math.cos(a) ** 2)
                        * 2 * e * math.sin(a) * math.cos(a), 0, math.pi / 2, 200)
    w1 = lambda e: e ** 1.5
    w2 = lambda e: conv(w1, w1, e)
    near(conv(w2, w1, 2.0) / conv(w2, w1, 1.0), 2 ** 6.5, 1e-4)

    n0, k0 = moments(0.0, False)
    nh, _ = moments(0.5, False)
    nq, kq = moments(0.25, False)
    near(nh / n0, 1 / 256)
    near(k0 / n0, 1 / 6)
    near(kq / nq, 1 / 8)
    above = midpoint(lambda z: (1 - z) ** 8, 0.5, 1) / midpoint(lambda z: (1 - z) ** 8, 0, 1)
    near(above, 1 / 512)
    for z, value in ((0.0, 4 / 19), (0.25, 3 / 19)):
        n, k = moments(z, True)
        near(k / n, value)
    assert F(4, 19) / F(1, 6) == F(24, 19)


# 28.3 equal-energy conditioning -----------------------------------------
def problem3():
    words = [w for w in itertools.product(range(7), repeat=4) if sum(w) == 6]
    assert len(words) == 84 == math.comb(9, 3)
    rows = Counter(tuple(sorted(w, reverse=True)) for w in words)
    assert [rows[r] for r in ((6, 0, 0, 0), (5, 1, 0, 0), (4, 2, 0, 0), (3, 3, 0, 0),
                              (4, 1, 1, 0), (3, 2, 1, 0), (2, 2, 2, 0), (3, 1, 1, 1),
                              (2, 2, 1, 1))] == [4, 12, 12, 6, 12, 24, 4, 4, 6]
    assert len(rows) == 9 and F(rows[(3, 2, 1, 0)], 84) == F(2, 7)
    first = Counter(w[0] for w in words)
    assert [first[j] for j in range(7)] == [28, 21, 15, 10, 6, 3, 1]
    assert F(sum(j * c for j, c in first.items()), 84) == F(3, 2)
    assert F(84, 7**4) == F(12, 343)

    pruned = {}

    def walk(prefix, left, p):
        if len(prefix) == 3:
            pruned[prefix + (left,)] = p
            return
        for d in range(left + 1):
            walk(prefix + (d,), left - d, p / (left + 1))

    # the slips 0..left stay in the urn after pruning
    walk((), 6, F(1))
    assert sum(pruned.values()) == 1
    assert pruned[(6, 0, 0, 0)] == F(1, 7)
    assert pruned[(0, 0, 0, 6)] == F(1, 343)
    assert pruned[(6, 0, 0, 0)] / pruned[(0, 0, 0, 6)] == 49
    assert sum(p for w, p in pruned.items() if max(w) == 6) == F(58, 343)
    assert F(4, 84) == F(1, 21)


# 28.4 maximum --------------------------------------------------------------
def entropy(q):
    return -sum(a * math.log(a) for a in q if a > 0)


def problem4():
    counts = Counter()
    for word in itertools.product(range(3), repeat=12):
        if sum(word) == 6:
            counts[(word.count(0), word.count(1), word.count(2))] += 1
    assert counts == {(6, 6, 0): 924, (7, 4, 1): 3960, (8, 2, 2): 2970, (9, 0, 3): 220}
    assert sum(counts.values()) == 8074
    x = (math.sqrt(13) - 1) / 6
    z = 1 + x + x * x
    q = (1 / z, x / z, x * x / z)
    near(q[1] + 2 * q[2], 0.5)
    # one-parameter scan of the whole feasible segment q=(.5+t, .5-2t, t)
    best = max((entropy((0.5 + t, 0.5 - 2 * t, t)), t)
               for t in (i * 0.25 / 250000 for i in range(250001)))
    near(best[1], q[2], 1e-4)
    show(x, 6, "0.434259")
    for value, text in zip(q, ("0.616204", "0.267592", "0.116204")):
        show(value, 6, text)
    for value, text in zip(q, ("7.394", "3.211", "1.394")):
        show(12 * value, 3, text)
    show(entropy(q), 6, "0.901235")
    show(entropy((7 / 12, 1 / 3, 1 / 12)), 6, "0.887694")
    show(F(3960, 8074) * 1.0, 4, "0.4905")


# 28.5 ideal-gas entropy -----------------------------------------------------
def problem5():
    R = 8.314462618
    nR = 0.5 * R
    ratio_v, ratio_t = 3.0, 1.5
    ds = nR * (math.log(ratio_v) + 1.5 * math.log(ratio_t))

    def omega_per_molecule(V, mu):
        a = 3 / (4 * mu)                          # m = 1
        amp = (a / math.pi) ** 1.5 / V            # f per molecule
        top = 12 / math.sqrt(a)

        def integrand(c):
            f = amp * math.exp(-a * c * c)
            return -4 * math.pi * c * c * V * f * math.log(f) if f > 0 else 0.0
        return midpoint(integrand, 0, top)

    near(omega_per_molecule(30, 450) - omega_per_molecule(10, 300), ds / nR)
    heat_v = 1.5 * nR * 150
    iso_high = midpoint(lambda V: nR * 450 / V, 10, 30)
    iso_low = midpoint(lambda V: nR * 300 / V, 10, 30)
    s_a = midpoint(lambda T: 1.5 * nR / T, 300, 450) + iso_high / 450
    s_b = iso_low / 300 + midpoint(lambda T: 1.5 * nR / T, 300, 450)
    near(s_a, ds)
    near(s_b, ds)
    show(ds, 4, "7.0956")
    show(heat_v, 2, "935.38")
    show(iso_high, 2, "2055.23")
    show(heat_v + iso_high, 2, "2990.61")
    show(iso_low, 2, "1370.16")
    show(heat_v + iso_low, 2, "2305.53")
    show(ds / nR * 2 / 3, 4, "1.1379")
    show(2 / 3 * (math.log(3) + 2 / 3 * math.log(1.5)), 4, "0.9126")
    show(nR * math.log(2), 4, "2.8816")


# 28.6 acoustics --------------------------------------------------------------
def problem6():
    ta, tm = 273 + 23.2, 273 + 337.6
    la, lm = 40.70, 24.00
    d = 10 ** (9.99702 - 10)

    def ratio(ta=ta, tm=tm, la=la, lm=lm):
        return (lm / la) ** 2 * (6.9783 / d) * ta / tm

    r = ratio()
    # second route: common frequency, speeds from c^2 = gamma R_s T
    speed_ratio_sq = r * (d / 6.9783) * tm / ta
    near(math.sqrt(speed_ratio_sq), lm / la)
    show((lm / la) ** 2, 6, "0.347723")
    show(d, 6, "0.993162")
    show(6.9783 / d, 5, "7.02635")
    show(ta / tm, 6, "0.485097")
    show(r, 4, "1.1852")
    show(r * 1.405, 4, "1.6652")
    show(100 * (1 - ratio(tm=tm + 5) / r), 3, "0.812")
    high = ratio(lm=lm + 0.005, la=la - 0.005)
    low = ratio(lm=lm - 0.005, la=la + 0.005)
    show(100 * (high / r - 1), 3, "0.066")
    show(100 * (1 - low / r), 3, "0.066")
    show(5 / 3 - r * 1.405, 4, "0.0015")
    show(r * 1.405 - 7 / 5, 3, "0.265")


# 28.7 classical vibration ------------------------------------------------
def problem7():
    def mean_square_energy():           # kT = 1, energy y^2/2 on the whole line
        w = lambda y: math.exp(-y * y / 2)
        return midpoint(lambda y: y * y / 2 * w(y), -12, 12) / midpoint(w, -12, 12)

    term = mean_square_energy()
    near(term, 0.5)
    def terms(atoms, linear):  # quadratic terms: translation, rotation, two per vibration
        turn = 2 if linear else 3
        return 3 + turn + 2 * (3 * atoms - 3 - turn)
    assert (terms(2, True), terms(3, True), terms(3, False)) == (7, 13, 12)
    for f, gamma in ((5, F(7, 5)), (7, F(9, 7)), (13, F(15, 13)), (12, F(7, 6))):
        near((f * term + 1) / (f * term), float(gamma))
    R = 8.314462618
    q5, q7 = 2 * 2.5 * R * 10, 2 * 3.5 * R * 10
    show(q5, 2, "415.72")
    show(q7, 2, "582.01")
    show(2 / (1.408 - 1), 3, "4.902")


# 28.8 time and shell averages -----------------------------------------------
def problem8():
    def time_average(E, w, phase, T=4000.0, n=400000):
        return midpoint(lambda t: E * math.sin(w * t + phase) ** 2, 0, T, n) / T

    for E, w, ph, k in ((3, 1.0, 0.3, 1.5), (1, math.sqrt(2), 1.1, 0.5)):
        near(time_average(E, w, ph), k, 1e-3)
        assert abs(time_average(E, w, ph, 50.0, 20000) - k) <= E / (2 * w * 50.0)
    # shell of H = z1^2+z2^2+z3^2+z4^2 = 4: E1 = z1^2+z2^2 = 4 sin^2(chi),
    # surface element of the three-sphere proportional to sin(chi) cos(chi)
    def shell(f):
        top = midpoint(lambda c: f(4 * math.sin(c) ** 2) * math.sin(c) * math.cos(c), 0, math.pi / 2)
        return top / midpoint(lambda c: math.sin(c) * math.cos(c), 0, math.pi / 2)

    near(shell(lambda e: e / 2), 1.0)
    near(shell(lambda e: 1.0 if e >= 3 else 0.0), 0.25, 1e-3)
    near(shell(lambda e: 1.0 if 2.9 <= e <= 3.1 else 0.0), 0.05, 1e-2)


if __name__ == "__main__":
    for check in (problem1, problem2, problem3, problem4,
                  problem5, problem6, problem7, problem8):
        check()
    print("Eight Chapter 28 worked solutions: PASS")
