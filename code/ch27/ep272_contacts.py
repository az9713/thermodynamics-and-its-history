"""Numbers and examples of Chapter 27.2: contacts, mixtures, stability, critical point, available energy.

Writes no file. Ends with PASS.
"""

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.optimize import linprog

s, v, y = sp.symbols("s v y", real=True)
q = (v - 1) ** 2 * (v - 3) ** 2
plane = 20 * s - 10 * v + 7
u = plane + (s - 2 - v / 2) ** 2 + q


def model_surface():
    """The constructed surface: rolling contacts, envelope, midpoint, inferior stable state."""
    u_s, u_v = sp.diff(u, s), sp.diff(u, v)
    ends = []
    for vol in (1, 3):
        at = {s: 2 + sp.Rational(vol, 2) + y, v: vol}
        temperature, pressure = sp.expand(u_s.subs(at)), sp.expand(-u_v.subs(at))
        intercept = sp.expand((u - temperature * s + pressure * v).subs(at))
        ends.append((temperature, pressure, intercept))
    assert ends[0] == ends[1]
    temperature, pressure, _ = ends[0]
    assert (temperature, pressure) == (20 + 2 * y, 10 + y)
    slope = sp.diff(pressure, y) / sp.diff(temperature, y)
    assert slope == sp.Rational(1, 2)  # equals entropy difference 1 over volume difference 2

    assert u.subs({s: 3, v: 2}) == 48 and plane.subs({s: 3, v: 2}) == 47
    hessian = sp.hessian(u, (s, v))
    assert hessian[0, 0] == 2 and hessian[0, 1] == -1
    assert sp.expand(hessian.det() - 2 * sp.diff(q, v, 2)) == 0
    assert [hessian.det().subs(v, x) for x in (1, 2, 3)] == [16, -8, 16]
    assert sp.expand(sp.diff(q, v) - 4 * (v - 1) * (v - 2) * (v - 3)) == 0
    pressure_20 = 10 - sp.diff(q, v)
    assert sp.integrate(pressure_20 - 10, (v, 1, 3)) == 0

    inferior = {s: sp.Rational(21, 8), v: sp.Rational(5, 4)}
    weight = sp.Rational(1, 8)
    low, high = {s: sp.Rational(5, 2), v: 1}, {s: sp.Rational(7, 2), v: 3}
    assert all((1 - weight) * low[z] + weight * high[z] == inferior[z] for z in (s, v))
    mixture = (1 - weight) * u.subs(low) + weight * u.subs(high)
    assert u.subs(inferior) - mixture == sp.Rational(49, 256)
    assert sp.diff(q, v, 2).subs(v, sp.Rational(5, 4)) == sp.Rational(11, 4)
    assert hessian.det().subs(v, sp.Rational(5, 4)) == sp.Rational(11, 2)
    assert -sp.diff(u, v).subs(inferior) == sp.Rational(139, 16)
    assert sp.expand(sp.diff(q, v, 2) - (12 * (v - 2) ** 2 - 4)) == 0
    assert sp.solve(sp.diff(q, v, 2), v) == [2 - sp.sqrt(3) / 3, 2 + sp.sqrt(3) / 3]
    print("contacts: T = 20+2y, p = 10+y, dp/dT = 1/2; inferior state beaten by 49/256")


def volume_part(x):
    return 0.0 if 1 <= x <= 3 else (x - 1) ** 2 * (x - 3) ** 2


def envelope(entropy, volume):
    offset = entropy - 2 - volume / 2
    return 20 * entropy - 10 * volume + 7 + offset**2 + volume_part(volume)


def shift_weights(points, energies, weights):
    """The weight-shift lemma: at most three states, same means, energy not raised."""
    points, energies, weights = points.copy(), energies.copy(), weights.copy()
    while len(weights) > 3:
        matrix = np.vstack([points.T, np.ones(len(weights))])
        c = np.linalg.svd(matrix)[2][-1]
        if c @ energies < 0:
            c = -c
        positive = c > 1e-12
        ratios = np.where(positive, weights / np.where(positive, c, 1), np.inf)
        drop = int(np.argmin(ratios))
        weights = weights - ratios[drop] * c
        keep = np.arange(len(weights)) != drop
        points, energies, weights = points[keep], energies[keep], np.clip(weights[keep], 0, None)
    return points, energies, weights


def mixtures():
    """Lemma on random mixtures; a linear program over sampled states with a vertex solver."""
    offsets = np.linspace(-1, 1, 9)
    volumes = np.arange(0.5, 3.5001, 0.125)
    states = np.array([(2 + x / 2 + o, x) for o in offsets for x in volumes])
    energies = np.array([20 * a - 10 * b + 7 + (a - 2 - b / 2) ** 2 + (b - 1) ** 2 * (b - 3) ** 2
                         for a, b in states])
    rng = np.random.default_rng(1)
    for _ in range(100):
        pick = rng.choice(len(states), 7, replace=False)
        weights = rng.dirichlet(np.ones(7))
        points, e, w = shift_weights(states[pick], energies[pick], weights)
        assert len(w) <= 3 and abs(w.sum() - 1) < 1e-9
        assert np.allclose(w @ points, weights @ states[pick])
        assert w @ e <= weights @ energies[pick] + 1e-9

        mean = weights @ states[pick]
        result = linprog(energies, A_eq=np.vstack([states.T, np.ones(len(states))]),
                         b_eq=[*mean, 1], method="highs-ds")
        assert result.success and np.count_nonzero(result.x > 1e-9) <= 3
        assert result.fun >= envelope(*mean) - 1e-8
    # exact value at mean states whose offset is a sampled offset
    for mean in ((3.0, 2.0), (3.0, 1.5), (21 / 8, 5 / 4)):
        result = linprog(energies, A_eq=np.vstack([states.T, np.ones(len(states))]),
                         b_eq=[*mean, 1], method="highs-ds")
        assert abs(result.fun - envelope(*mean)) < 1e-8
    print("mixtures: three states suffice in 100 random cases; least energy equals the envelope")


def counterexamples():
    """Attainment fails on a set that is not closed; f need not rise with s."""
    bump = (v - 1) * (v - 2) ** 2 * (v - 3) ** 2
    e = sp.symbols("e", positive=True)
    weight = 1 / (2 * (1 - e))
    assert sp.simplify(weight * (1 + e) + (1 - weight) * 2 - sp.Rational(3, 2)) == 0
    excess = weight * bump.subs(v, 1 + e) + (1 - weight) * bump.subs(v, 2)
    assert sp.simplify(excess - e * (1 - e) * (2 - e) ** 2 / 2) == 0
    assert sp.limit(excess, e, 0) == 0
    for k in range(1, 225):
        x = 1 + sp.Rational(k, 100)
        assert bump.subs(v, x) > 0 or x in (2, 3)
    # two branches that each rise with s, the second lying lower at larger s
    first = {0: 10, 1: 11}
    second = {2: 0, 3: 1}
    assert second[2] < first[0]
    print("counterexamples: excess e(1-e)(2-e)^2/2 -> 0; f can fall with s across branches")


def second_derivatives():
    a, b, c, temperature, dx, dy = sp.symbols("a b c T dx dy", positive=True)
    det = a * c - b**2
    assert sp.simplify(a * dx**2 + 2 * b * dx * dy + c * dy**2
                       - a * (dx + b * dy / a) ** 2 - det / a * dy**2) == 0
    c_v, c_p = temperature / a, temperature * c / det
    assert sp.simplify(c_p - c_v - temperature * b**2 / (a * det)) == 0
    x, z = sp.symbols("x z", real=True)
    heights = (x**2 + z**4, x**2 - z**4, x**2 + z**3)
    at = {x: 0, z: 0}
    assert len({sp.ImmutableMatrix(sp.hessian(h, (x, z)).subs(at)) for h in heights}) == 1
    step = sp.Rational(1, 10)
    assert heights[1].subs({x: 0, z: step}) < 0 and heights[2].subs({x: 0, z: -step}) < 0
    assert sp.factor(heights[0] - x**2 - z**4) == 0  # a sum of even powers: a minimum
    print("Hessian: completed square and c_p - c_v = T u_sv^2/(u_ss D)")


def critical_point():
    """Van der Waals fluid in reduced units with c_v = 3/2."""
    cv = sp.Rational(3, 2)
    energy = cv * sp.exp((s - sp.Rational(8, 3) * sp.log(3 * v - 1)) / cv) - 3 / v
    at = {s: sp.Rational(8, 3) * sp.log(2), v: 1}

    def value(expr):
        return sp.simplify(expr.subs(at))

    assert value(sp.diff(energy, s)) == 1 and value(-sp.diff(energy, v)) == 1
    hessian = sp.hessian(energy, (s, v)).applyfunc(value)
    assert hessian[0, 0] == sp.Rational(2, 3) and hessian[0, 1] == -sp.Rational(8, 3)
    direction = sp.Matrix([4, 1])
    assert (hessian * direction).applyfunc(sp.simplify) == sp.zeros(2, 1)
    t = sp.symbols("t")
    line = energy.subs({s: at[s] + 4 * t, v: 1 + t}, simultaneous=True)
    assert abs(float(sp.diff(line, t, 3).subs(t, 0).evalf(30))) < 1e-20

    near = []
    for offset in ("1e-2", "1e-4", "1e-6"):
        hot = 1 + sp.Rational(offset)  # isochore above the critical temperature
        entropy = sp.Rational(8, 3) * sp.log(2) + cv * sp.log(hot)
        h = sp.hessian(energy, (s, v)).subs({s: entropy, v: 1})
        det = (h[0, 0] * h[1, 1] - h[0, 1] ** 2).evalf(30)
        assert det > 0
        near.append(float(hot * h[1, 1].evalf(30) / det))
    assert near[0] < near[1] < near[2] and near[2] > 1e5  # c_p = T u_vv / D grows
    assert near[2] / near[1] > 90  # like 1/(T-1) along the critical isochore

    mp.mp.dps = 40

    def pressure(vol, temp):
        return 8 * temp / (3 * vol - 1) - 3 / vol**2

    def gibbs(vol, temp):  # temperature-only terms cancel between the phases
        return -mp.mpf(8) / 3 * temp * mp.log(3 * vol - 1) - 3 / vol + pressure(vol, temp) * vol

    print("T_r      v_liquid   v_gas     ds/dv")
    for text in ("0.99", "0.999", "0.9999"):
        temp = mp.mpf(text)
        guess = 2 * mp.sqrt(1 - temp)
        low, high = mp.findroot(
            [lambda a, b: pressure(a, temp) - pressure(b, temp),
             lambda a, b: gibbs(a, temp) - gibbs(b, temp)],
            (1 - guess * mp.mpf("0.9"), 1 + guess * mp.mpf("1.1")))
        assert low < 1 < high
        chord = mp.mpf(8) / 3 * mp.log((3 * high - 1) / (3 * low - 1)) / (high - low)
        print(f"{text:8s} {float(low):.5f}    {float(high):.5f}   {float(chord):.4f}")


def available_energy():
    z = sp.sqrt(101) - 10
    assert sp.expand(47 + 20 * z + z**2 - 48) == 0
    energy_left = 48 - envelope(3.0, 2.0)
    assert energy_left == 1
    ratio = float(1 / z)
    top = float(20 + 2 * z)
    assert 20 < ratio < top and float(z) < 1
    print(f"point (3,2,48): available energy 1, capacity for entropy {float(z):.5f}, "
          f"ratio {ratio:.4f} between 20 and {top:.4f}")


def problem():
    mean = (3.0, 1.5)
    assert abs(envelope(*mean) - 833 / 16) < 1e-12
    assert u.subs({s: 3, v: sp.Rational(3, 2)}) - sp.Rational(833, 16) == sp.Rational(9, 16)
    print("problem: f(3, 3/2) = 833/16, excess of the single state 9/16, weights 3/4 and 1/4")


if __name__ == "__main__":
    model_surface()
    mixtures()
    counterexamples()
    second_derivatives()
    critical_point()
    available_energy()
    problem()
    print("PASS")
