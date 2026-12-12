# code/ch03/ep33_rods.py -- exact event simulation of the column of hard rods of Layer 2, lemma (3.61) of episode 3.3.
# N rods of length d, equal mass m = 1, centres on a line between a lid at 0 and a bottom at L. Collisions: rod with
# rod (equal masses: the velocities are exchanged), rod with the lid or the bottom (reflection). All arithmetic is
# exact (fractions.Fraction). The claim (3.61): the impulse that the rods give to the lid in one common period T of
# the contracted system is T * sum(m u_k^2) / L', with L' = L - N d, where u_k are the N speeds.
# Run from ROOT:  python -X utf8 code/ch03/ep33_rods.py      (prints PASS at the end)
from fractions import Fraction as F
from math import gcd

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def lcm_fr(a, b):
    """least common multiple of two positive fractions: the smallest positive fraction that both divide"""
    # for fractions p/q and r/s in lowest terms: lcm = lcm(p, r) / gcd(q, s)
    p, q, r, s = a.numerator, a.denominator, b.numerator, b.denominator
    l = p * r // gcd(p, r)
    g = gcd(q, s)
    return F(l, g)


def simulate(d, L, x, v, T):
    """Return (impulse on the lid in [0, T], final x, final v, number of events). Mass 1."""
    n = len(x)
    x = list(x)
    v = list(v)
    t = F(0)
    impulse = F(0)
    events = 0
    while True:
        cands = []                                              # (time to event, kind, index)
        if v[0] < 0:
            cands.append(((x[0] - d / 2) / (-v[0]), "lid", 0))
        if v[-1] > 0:
            cands.append((((L - d / 2) - x[-1]) / v[-1], "bottom", n - 1))
        for i in range(n - 1):
            if v[i] > v[i + 1]:
                cands.append((((x[i + 1] - x[i] - d)) / (v[i] - v[i + 1]), "pair", i))
        dt = min(c[0] for c in cands)
        ties = [c for c in cands if c[0] == dt]
        check(len(ties) == 1, "no simultaneous events at t = %s (generic initial data)" % (t,))
        if t + dt > T:
            dt_last = T - t
            x = [xi + vi * dt_last for xi, vi in zip(x, v)]
            return impulse, x, v, events
        x = [xi + vi * dt for xi, vi in zip(x, v)]
        t += dt
        kind, i = ties[0][1], ties[0][2]
        if kind == "lid":
            impulse += 2 * (-v[0])
            v[0] = -v[0]
        elif kind == "bottom":
            v[-1] = -v[-1]
        else:
            v[i], v[i + 1] = v[i + 1], v[i]
        events += 1


def run(d, L, x, v, label):
    n = len(x)
    Lp = L - n * d
    check(Lp > 0, "L' > 0")
    # constraints on the start
    check(x[0] >= d / 2 and x[-1] <= L - d / 2 and all(x[i + 1] - x[i] >= d for i in range(n - 1)), "legal start")
    # common period of the ghosts: 2 L'/|u_k|
    T = F(1)
    periods = [2 * Lp / abs(vi) for vi in v]
    T = periods[0]
    for pk in periods[1:]:
        T = lcm_fr(T, pk)
    for pk in periods:
        check((T / pk).denominator == 1, "T is a whole number of periods of every ghost")
    imp, xf, vf, ev = simulate(d, L, x, v, T)
    pred = T * sum(vi * vi for vi in v) / Lp
    point_gas = T * sum(vi * vi for vi in v) / L               # what point particles in the whole length L would give
    check(imp == pred, label + ": impulse on the lid in one period = T sum(u^2) / L'")
    check(xf == list(x) and sorted(vf) == sorted(v) and vf == list(v), label + ": the state returns after T")
    print("%s: N=%d d=%s L=%s L'=%s T=%s events=%d  impulse=%s  T*sum(u^2)/L'=%s  (point gas in L: %s, ratio L/L' = %s)"
          % (label, n, d, L, Lp, T, ev, imp, pred, point_gas, L / Lp))
    return imp, pred, T, ev


# run 1: three rods, d = 1, L = 9 (L' = 6); speeds 3/2, 1, 2 (periods 8, 12, 6, T = 24)
run(F(1), F(9), [F(7, 6), F(31, 10), F(61, 10)], [F(3, 2), F(-1), F(2)], "run 1")
# run 2: four rods, d = 1/2, L = 7 (L' = 5); speeds 1, -1, 1/2, -2 (periods 10, 10, 20, 5, T = 20)
run(F(1, 2), F(7), [F(3, 5), F(19, 10), F(33, 10), F(59, 10)], [F(1), F(-1), F(1, 2), F(-2)], "run 2")
# run 3: four rods, d = 2/5, L = 5 (L' = 17/5), four different speeds, odd fractions
run(F(2, 5), F(5), [F(1, 4), F(7, 10), F(21, 10), F(3)], [F(-1, 3), F(1, 7), F(-1, 5), F(1, 2)], "run 3")
# the per-column force of the lattice: F = m u^2 / (L/N - d), for equal speeds u (N rods, spacing ell = L/N)
N_, ell_, d_ = 4, F(3), F(1)
u_ = F(2)
L_ = N_ * ell_
check(N_ * u_ * u_ / (L_ - N_ * d_) == u_ * u_ / (ell_ - d_), "(3.62): N u^2/(L - N d) = u^2/(ell - d)")
print("column of the lattice: N u^2/(L - N d) = %s = u^2/(ell - d)" % (u_ * u_ / (ell_ - d_)))
print("\nPASS  ep33_rods.py  (%d checks)" % N_CHECKS)
