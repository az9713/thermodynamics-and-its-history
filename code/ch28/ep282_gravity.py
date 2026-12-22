"""Chapter 28.2: Maxwell's field distribution, the canonical column, the
fixed-energy height law, the two ways of sampling, and an exact replay of a
two-atom version of Loschmidt's Fig. 9."""

from datetime import date
from fractions import Fraction as F
from math import exp, isqrt, log1p, sqrt

import sympy as sp


def check_dates():
    days = [date(1870, 3, 10), date(1873, 10, 23), date(1875, 11, 25), date(1876, 1, 27),
            date(1876, 3, 9), date(1877, 1, 11), date(1877, 2, 8), date(1877, 7, 5)]
    assert days == sorted(days) and all(d.weekday() == 3 for d in days)  # Thursdays
    assert (days[3] - days[2]).days == 63
    assert (days[5] - days[3]).days == 350
    print("dates: all Thursdays; letter 63 days before 27 Jan 1876; reply 350 days after")


def check_maxwell():
    a = sp.symbols("a", positive=True)          # a = -A
    M, g = sp.symbols("M g", positive=True)
    v = sp.symbols("v", real=True)
    w = sp.exp(-a * M * v**2)
    norm = sp.integrate(w, (v, -sp.oo, sp.oo))
    second = sp.integrate(v**2 * w, (v, -sp.oo, sp.oo)) / norm
    assert sp.simplify(3 * M * second / 2 - sp.Rational(3, 4) / a) == 0
    assert sp.simplify(norm**3 - (sp.pi / (a * M))**sp.Rational(3, 2)) == 0
    # streaming derivative of c(z) + A(z) M v^2 along dz = v dt, dv = -g dt (psi = g z)
    z = sp.symbols("z")
    c, A = sp.Function("c")(z), sp.Function("A")(z)
    logf = c + A * M * v**2
    rate = v * logf.diff(z) - g * logf.diff(v)
    assert sp.expand(rate - (v * c.diff(z) - 2 * A * M * g * v + M * v**3 * A.diff(z))) == 0
    print("Maxwell: mean kinetic energy 3/(4(-A)), norm (pi/(-A M))^(3/2), derivative terms")


def check_canonical():
    beta, m, g, z, L = sp.symbols("beta m g z L", positive=True)
    v = sp.symbols("v", real=True)
    F_ = sp.exp(-beta * m * g * z - beta * m * v**2 / 2)
    assert sp.simplify(v * F_.diff(z) - g * F_.diff(v)) == 0
    n0 = beta * m * g / (1 - sp.exp(-beta * m * g * L))   # times N/A_c
    anti = -n0 * sp.exp(-beta * m * g * z) / (beta * m * g)
    assert sp.simplify(anti.diff(z) - n0 * sp.exp(-beta * m * g * z)) == 0
    assert sp.simplify(anti.subs(z, L) - anti.subs(z, 0) - 1) == 0
    gauss = sp.exp(-beta * m * v**2 / 2) * sp.sqrt(beta * m / (2 * sp.pi))
    m2 = sp.integrate(v**2 * gauss, (v, -sp.oo, sp.oo))
    cross = (sp.integrate(v**3 * gauss, (v, 0, sp.oo))
             / sp.integrate(v * gauss, (v, 0, sp.oo)))
    assert sp.simplify(m2 - 1 / (beta * m)) == 0 and sp.simplify(cross - 2 / (beta * m)) == 0
    assert sp.simplify(m * (3 * m2) / 2 - 3 / (2 * beta)) == 0
    assert sp.simplify(m * (2 * m2 + cross) / 2 - 2 / beta) == 0
    # nitrogen molecule, one metre, 300 K
    mass, kB = 28.0134e-3 / 6.02214076e23, 1.380649e-23
    H = kB * 300 / (mass * 9.80665)
    drop = 1 - exp(-1.0 / H)
    print(f"canonical: N2 at 300 K scale height {H:.0f} m, density drop over 1 m {drop:.4e}")


def check_shell():
    a_, E = sp.symbols("a E", positive=True)
    # convolution of omega_1 = a eps^(3/2)
    x = sp.symbols("x", positive=True)
    omega = a_ * E**sp.Rational(3, 2)
    for n in range(2, 6):
        p = sp.Rational(5 * (n - 1), 2) - 1
        coeff = omega.subs(E, 1)
        integral = sp.gamma(p + 1) * sp.gamma(sp.Rational(5, 2)) / sp.gamma(p + sp.Rational(7, 2))
        omega = sp.gammasimp(coeff * a_ * integral) * E**(p + sp.Rational(5, 2))
        closed = a_**n * sp.gamma(sp.Rational(5, 2))**n / sp.gamma(sp.Rational(5 * n, 2)) \
            * E**(sp.Rational(5 * n, 2) - 1)
        assert sp.simplify(omega - closed) == 0
    for n in (2, 3, 7, 40):
        q = sp.Rational(5 * n - 7, 2)
        # velocity integral: W^(q + 3/2); kinetic fraction u has law u^(1/2)(1-u)^q
        assert q + sp.Rational(3, 2) == sp.Rational(5 * n - 4, 2)
        mean = sp.beta(sp.Rational(5, 2), q + 1) / sp.beta(sp.Rational(3, 2), q + 1)
        assert sp.simplify(sp.gammasimp(mean) - sp.Rational(3, 5 * n - 2)) == 0
        cross = sp.beta(3, q + 1) / sp.beta(2, q + 1)
        assert sp.simplify(sp.gammasimp(cross) - sp.Rational(4, 5 * n - 1)) == 0
        # probability that one atom is above the fraction s of E/(mg)
        s = sp.Rational(1, 3)
        k = sp.Rational(5 * n - 4, 2)
        above = sp.integrate((1 - x)**k, (x, s, 1)) / sp.integrate((1 - x)**k, (x, 0, 1))
        assert sp.simplify(above - (1 - s)**(k + 1)) == 0
    # canonical limit with E = (5/2) N kT, x = m g z / kT, and the two-sided bound
    for n in (100, 10**4, 10**6):
        for X in (0.5, 1.0, 3.0):
            y = 2 * X / (5 * n)
            expo = (5 * n - 4) / 2 * log1p(-y)
            low = -(5 * n - 4) / 2 * y / (1 - y)
            high = -(5 * n - 4) / 2 * y
            assert low - 1e-12 <= expo <= high + 1e-12
    print("N | n(h/2)/n(0) | mean K at bottom/(mgh) | at h/2 | per crossing at bottom")
    for n in (2, 7, 100, 1000):
        k = (5 * n - 4) / 2
        print(f"{n:5d} 2^-{k:g}  {3/(5*n-2):.6f} {1.5/(5*n-2):.6f} {4/(5*n-1):.6f}")
    mass, kB = 28.0134e-3 / 6.02214076e23, 1.380649e-23
    for n in (10, 10**22):
        dT = 2 * mass * 9.80665 * 1.0 / (kB * (5 * n - 2))
        print(f"N2, N={n:.0e}: temperature difference over 1 m = {dT:.3e} K")


def root(q):
    """Exact square root of a rational square."""
    a, b = isqrt(q.numerator), isqrt(q.denominator)
    assert a * a == q.numerator and b * b == q.denominator, q
    return F(a, b)


D = F(127, 1800)       # distance of centres at contact
G = F(1)


def advance(atoms, t):
    return [(x + vx * t, y + vy * t - G * t * t / 2, vx, vy - G * t) for x, y, vx, vy in atoms]


def next_event(atoms):
    events = []
    for i, (x, y, vx, vy) in enumerate(atoms):
        if y == 0 and vy > 0:
            events.append((float(2 * vy), "floor", i, lambda v=vy: 2 * v / G))
        else:
            disc = vy * vy + 2 * G * y
            events.append((float(vy) + sqrt(disc), "floor", i, lambda v=vy, d=disc: v + root(d)))
    (x1, y1, u1, w1), (x2, y2, u2, w2) = atoms
    dx, dy, du, dw = x1 - x2, y1 - y2, u1 - u2, w1 - w2
    qa, qb, qc = du * du + dw * dw, dx * du + dy * dw, dx * dx + dy * dy - D * D
    disc = qb * qb - qa * qc
    if qa and qb < 0 and disc > 0:
        approx = (-float(qb) - sqrt(disc)) / float(qa)
        if approx > 1e-12:
            events.append((approx, "pair", None, lambda: (-qb - root(disc)) / qa))
    return min((e for e in events if e[0] > 1e-12), key=lambda e: e[0])


def run(atoms, duration):
    elapsed, log = F(0), []
    while True:
        approx, kind, i, exact = next_event(atoms)
        if float(elapsed) + approx > float(duration) + 1e-12:
            return advance(atoms, duration - elapsed), log
        t = exact()
        atoms, elapsed = advance(atoms, t), elapsed + t
        if kind == "floor":
            x, y, vx, vy = atoms[i]
            assert y == 0 and vy < 0
            atoms[i] = (x, y, vx, -vy)
        else:
            (x1, y1, u1, w1), (x2, y2, u2, w2) = atoms
            nx, ny = (x1 - x2) / D, (y1 - y2) / D
            assert nx * nx + ny * ny == 1
            j = (u1 - u2) * nx + (w1 - w2) * ny
            atoms = [(x1, y1, u1 - j * nx, w1 - j * ny), (x2, y2, u2 + j * nx, w2 + j * ny)]
        log.append((elapsed, kind, i))


def energy(atoms):
    return sum((vx * vx + vy * vy) / 2 + G * y for x, y, vx, vy in atoms)


def check_replay():
    delta = F(8, 225)
    top = delta + F(4, 5) * D + F(1, 2)
    # state one time unit before the impact: atom 1 at rest at the top, atom 2 hopping
    start = [(F(3, 5) * D, top, F(0), F(0)), (F(0), F(1, 30), F(0), F(-1, 15))]
    end, log = run(start, F(3, 2))
    times = [(t - 1, kind, i) for t, kind, i in log]
    pairs = [t for t, kind, i in times if kind == "pair"]
    assert pairs == [0]
    after = run(start, F(1) + F(1, 10**9))[0]
    v1, v2 = after[0][2], after[1][2]
    assert (v1, v2) == (F(12, 25), F(-12, 25))
    assert (after[0][3], after[1][3]) == (F(-9, 25) - F(1, 10**9), F(-16, 25) - F(1, 10**9))
    floor2 = [t for t, kind, i in times if kind == "floor" and i == 1 and t > 0]
    floor1 = [t for t, kind, i in times if kind == "floor" and i == 0 and t > 0]
    assert floor2[0] == F(4, 75) and floor1[0] == F(1, 5)
    assert energy(start) == energy(end) == top + F(1, 30) + F(1, 450) == top + delta
    back = [(x, y, -vx, -vy) for x, y, vx, vy in end]
    recovered, log_back = run(back, F(3, 2))
    assert recovered == [(x, y, -vx, -vy) for x, y, vx, vy in start]
    assert [t for t, _, _ in log_back] == [F(3, 2) - t for t, _, _ in reversed(log)]
    print("replay: events (time from impact, kind, atom):")
    for t, kind, i in times:
        print("   ", t, kind, "" if i is None else i + 1)
    print("D =", D, "delta =", delta, "top =", top, "energy =", energy(start))
    print("state at t=+1/2:", [tuple(str(c) for c in a) for a in end])
    print("replay returns the start exactly")


if __name__ == "__main__":
    check_dates()
    check_maxwell()
    check_canonical()
    check_shell()
    check_replay()
    print("Chapter 28.2 column, height law, sampling and replay checks PASS")
