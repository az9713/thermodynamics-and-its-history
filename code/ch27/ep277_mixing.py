"""Checks and numbers of section 27.7. Writes no file; ends with PASS."""

import itertools
import math
import random

import sympy as sp

R = 8.314462618  # J/(mol K)


def check(condition, label):
    if not condition:
        raise SystemExit(f"FAIL: {label}")
    print("ok:", label)


def zero(expr):
    return sp.simplify(sp.expand_log(expr, force=True)) == 0


def ideal_gas_mixture():
    """(273) to (279) for two gases, and the converse."""
    t, v = sp.symbols("t v", positive=True)
    gases = []
    for i in (1, 2):
        a, c, m = sp.symbols(f"a{i} c{i} m{i}", positive=True)
        H, E, mu = sp.symbols(f"H{i} E{i} mu{i}", real=True)
        p = a * sp.exp((H - c - a) / a) * t ** ((c + a) / a) * sp.exp((mu - E) / (a * t))
        S = m * (H + c * sp.log(t) + a * sp.log(v / m))
        F = E * m + m * t * (c - H - c * sp.log(t) + a * sp.log(m / v))
        mu_m = E + t * (c + a - H - c * sp.log(t) + a * sp.log(m / v))
        gases.append(dict(a=a, c=c, m=m, E=E, mu=mu, p=p, S=S, F=F, mu_m=mu_m))

    for g in gases:
        check(zero(sp.diff(g["F"], g["m"]) - g["mu_m"]), "(27.361b) mu = dF/dm")
        check(zero(-sp.diff(g["F"], t) - g["S"]), "S = -dF/dt for one gas")
        check(zero((g["E"] * g["m"] + g["c"] * g["m"] * t) - (g["F"] + t * g["S"])), "U = m(ct+E)")
        check(zero(t * sp.diff(g["S"], t) - g["c"] * g["m"]) and zero(sp.diff(g["S"], v) - g["a"] * g["m"] / v),
              "(27.361a)")

    total_p = sum(g["p"] for g in gases)
    at_state = {g["mu"]: g["mu_m"] for g in gases}

    def value(expr):
        return sp.simplify(sp.powsimp(sp.expand_log(expr.subs(at_state), force=True), force=True))

    for g in gases:
        check(zero(value(sp.diff(total_p, g["mu"])) - g["m"] / v), "(275) m/v = dp/dmu")
    check(zero(value(total_p) - sum(g["a"] * g["m"] * t / v for g in gases)), "(277) pressure sum")
    entropy = value(v * sp.diff(total_p, t))
    check(zero(entropy - sum(g["S"] for g in gases)), "(278) entropy sum from (273)")
    free = -value(total_p) * v + sum(g["m"] * g["mu_m"] for g in gases)
    check(zero(free - sum(g["F"] for g in gases)), "(279) free energy sum")

    F = sum(g["F"] for g in gases)
    for g in gases:
        check(zero(sp.diff(F, g["m"]) - g["mu_m"]), "converse: potential")
    check(zero(-sp.diff(F, v) - sum(g["a"] * g["m"] * t / v for g in gases)), "converse: pressure")
    check(zero(-sp.diff(F, t) - sum(g["S"] for g in gases)), "converse: entropy")


def walls_and_one_gas():
    p1, p2 = sp.symbols("p1 p2", positive=True)
    check(sp.expand(p2 - (p1 + p2) + p1) == 0, "(27.361f) force on the moving vessel")
    m1, m2, V, T, a, c = sp.symbols("m1 m2 V T a c", positive=True)
    H = sp.symbols("H", real=True)

    def S(m, volume):
        return m * (H + c * sp.log(T) + a * sp.log(volume / m))

    v1, v2 = V * m1 / (m1 + m2), V * m2 / (m1 + m2)
    check(zero(S(m1 + m2, V) - S(m1, v1) - S(m2, v2)), "(27.367) one gas")
    v, vi, n = sp.symbols("v v_i n", positive=True)
    work = sp.integrate(n * R * T / v, (v, vi, V))
    check(zero(work - n * R * T * (sp.log(V) - sp.log(vi))), "(27.365) isothermal expansion")


def mix(amounts):
    total = sum(amounts)
    return -sum(n * math.log(n / total) for n in amounts if n > 0)  # Delta S / R


def numbers():
    # (27.363) by two routes: moles, and Gibbs's molecule counts
    for counts in ((1, 2), (3, 5, 11)):
        M = sum(counts)
        check(math.isclose(mix(counts), M * math.log(M) - sum(r * math.log(r) for r in counts)), "(27.363) two routes")
    # bounds and concavity
    random.seed(1)
    for k in (2, 3, 4):
        for _ in range(3000):
            x = [random.random() for _ in range(k)]
            y = [random.random() for _ in range(k)]
            x, y = [u / sum(x) for u in x], [u / sum(y) for u in y]
            lam = random.random()
            z = [lam * p + (1 - lam) * q for p, q in zip(x, y)]
            assert -1e-12 <= mix(x) <= math.log(k) + 1e-12
            assert mix(z) >= lam * mix(x) + (1 - lam) * mix(y) - 1e-12
        grid = [g for g in itertools.product(range(11), repeat=k) if sum(g) == 10]
        assert all(mix([u / 10 for u in g]) <= math.log(k) + 1e-12 for g in grid)
    check(True, "(27.363a), (27.363b) on samples")
    for y in (1, 5, 50, 500):
        assert y * math.exp(-y) <= 2 / y
    check(True, "small amount")

    two_moles = R * mix((1, 1))
    check(f"{two_moles:.3f}" == "11.526", "2R log 2 = 11.526 J/K")
    s12 = mix((1, 2))
    check(math.isclose(s12, math.log(27 / 4)) and f"{s12:.5f}" == "1.90954", "(27.364)")
    check(f"{R * s12:.3f}" == "15.877", "15.877 J/K")
    check(f"{s12 / 3:.4f}" == "0.6365" and f"{math.log(2):.4f}" == "0.6931", "per mole of mixture")
    check(f"{298.15 * R * s12:.0f}" == "4734", "least work 4734 J")

    # Rayleigh (6) with v1 : v2 = 1 : 2 at total pressure P: equals T * (27.362)
    P, v1, v2 = 101325.0, 1.0, 2.0
    W = P * ((v1 + v2) * math.log(v1 + v2) - v1 * math.log(v1) - v2 * math.log(v2))
    check(math.isclose(W, P * (v1 * math.log(3) + v2 * math.log(1.5))), "Rayleigh (6) = T Delta S")

    per_minor = {x: 298.15 * R * mix((x, 1 - x)) / x / 1000 for x in (0.2, 0.001)}
    check(f"{per_minor[0.2]:.2f}" == "6.20" and f"{per_minor[0.001]:.2f}" == "19.60", "6.20 and 19.60 kJ/mol")

    # proposed problem
    s13 = R * mix((1, 3))
    check(f"{s13:.3f}" == "18.702" and f"{300 * s13:.0f}" == "5611", "problem: 18.702 J/K, 5611 J")


if __name__ == "__main__":
    ideal_gas_mixture()
    walls_and_one_gas()
    numbers()
    print("PASS")
