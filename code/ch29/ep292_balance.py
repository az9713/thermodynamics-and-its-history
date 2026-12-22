"""Chapter 29.2: paired rates, detailed balance, the constant from chemical
potentials, standard states, uniqueness of the equilibrium. Prints PASS."""

from math import isclose, log, sqrt

import numpy as np

R = 8.31446261815324      # J/(mol K)
ATM = 101325.0            # Pa
P0 = 1.0e5                # standard pressure, Pa
C0 = 1000.0               # standard concentration 1 mol/L, in mol/m^3


def dissociation_numbers():
    """x from the two densities that van 't Hoff prints (p. 132), T = t + 273."""
    for t, density in ((26.7, 2.65), (111.3, 1.65)):
        T = 273 + t
        x = 3.179 / density - 1
        total = ATM / (R * T)                        # mol/m^3 of all molecules
        c1 = total * (1 - x) / (1 + x)               # N2O4
        c2 = total * 2 * x / (1 + x)                 # NO2
        K_his = (c2 / 2 / 1000) ** 2 / (c1 / 1000)   # C'' counts pairs, unit 1 kmol/m^3
        K_c = (c2 / C0) ** 2 / (c1 / C0)
        K_p = (c2 * R * T / P0) ** 2 / (c1 * R * T / P0)
        assert isclose(K_c, 4 * K_his, rel_tol=1e-12)
        want = {26.7: (0.001688, 0.006750, 0.1682), 111.3: (0.1927, 0.7709, 24.63)}[t]
        for got, printed, tol in zip((K_his, K_c, K_p), want, (6e-7 if t < 50 else 6e-5, 6e-7 if t < 50 else 6e-5, 6e-5 if t < 50 else 6e-3)):
            assert abs(got - printed) < tol
        assert isclose(K_p, K_c * C0 * R * T / P0, rel_tol=1e-12)
        assert isclose(K_p, 4 * x * x / (1 - x * x) * ATM / P0, rel_tol=1e-12)
        print(f"t={t}: x={x:.6f} c1={c1:.3f} c2={c2:.3f} mol/m3 K_his={K_his:.6f} "
              f"K_c={K_c:.6f} K_p={K_p:.5f} c0RT/p0={C0 * R * T / P0:.3f}")


def relaxation():
    """dy/dt = k+(c0-y) - 4 k- y^2, illustrative constants k+=k-=1, c0=1."""
    kp = km = c0 = 1.0
    root = sqrt(kp**2 + 16 * kp * km * c0)
    ye = (-kp + root) / (8 * km)
    ym = (-kp - root) / (8 * km)
    assert isclose(4 * km * (ye - ym), root)

    def exact(t):
        s = (ye / ym) * np.exp(-root * t)            # (y-ye)/(y-ym), y(0)=0
        return (ye - ym * s) / (1 - s)

    def f(y):
        return kp * (c0 - y) - 4 * km * y * y

    y, h = 0.0, 1e-4
    for step in range(1, 30001):                     # Runge-Kutta to t = 3
        a = f(y); b = f(y + h * a / 2); c = f(y + h * b / 2); d = f(y + h * c)
        y += h * (a + 2 * b + 2 * c + d) / 6
        if step % 5000 == 0:
            assert abs(y - exact(step * h)) < 1e-9
    assert abs(exact(0)) < 1e-15 and abs(exact(30) - ye) < 1e-12
    print(f"relaxation: y_e={ye:.6f} y_minus={ym:.6f} decay rate={root:.6f} "
          f"y(0.5)={exact(0.5):.6f} y(1)={exact(1.0):.6f}")
    return ye


def lyapunov_and_minimum():
    """F/RT for n1 = 1-xi, n2 = 2 xi in unit volume (units of c0); K = 1."""
    K = 1.0

    def F(xi):
        n1, n2 = 1 - xi, 2 * xi
        return n1 * (log(n1) - 1) + n2 * (log(n2) - 1) - xi * log(K)

    def slope(xi):
        return log((2 * xi) ** 2 / (1 - xi) / K)

    grid = np.linspace(1e-6, 1 - 1e-6, 200001)
    values = [F(x) for x in grid]
    best = grid[int(np.argmin(values))]
    ye = (-1 + sqrt(17)) / 8
    assert abs(best - ye) < 1e-5
    for x in (0.001, 0.1, 0.39, 0.4, 0.7, 0.999):
        curvature = 1 / (1 - x) + 4 / (2 * x)
        h = 1e-5 * min(x, 1 - x)
        assert isclose((slope(x + h) - slope(x - h)) / (2 * h), curvature, rel_tol=1e-6)
        assert isclose((F(x + h) - F(x - h)) / (2 * h), slope(x), abs_tol=1e-6, rel_tol=1e-6)
        rplus, rminus = 1 - x, 4 * x * x
        assert slope(x) * (rplus - rminus) <= 0
        assert isclose(slope(x), -log(rplus / rminus), rel_tol=1e-9, abs_tol=1e-12)
    print(f"minimum of F at xi={best:.5f}; root of rate balance {ye:.5f}")


def driven_cycle():
    """A -> B -> C -> A with forward constants 2, backward constants 1."""
    f, b = 2.0, 1.0
    M = np.array([[-(f + b), b, f],
                  [f, -(f + b), b],
                  [b, f, -(f + b)]])
    assert np.allclose(M.sum(axis=0), 0)
    system = np.vstack([M[:2], np.ones(3)])
    c = np.linalg.solve(system, np.array([0.0, 0.0, 1.0]))
    assert np.allclose(c, 1 / 3)
    net = [f * c[0] - b * c[1], f * c[1] - b * c[2], f * c[2] - b * c[0]]
    assert np.allclose(net, 1 / 3)
    assert (f**3, b**3) == (8.0, 1.0)
    # entropy production per unit time over R: sum J ln(r+/r-)
    production = sum(j * log(2) for j in net)
    assert isclose(production, log(2))
    # fuel step: C + X -> A + Y with k_f [X] = 2 and k_b [Y] = 1 gives the same M
    print(f"driven cycle: c=1/3 each, net flux {net[0]:.6f} on every step, "
          f"products 8 and 1, sum J ln(r+/r-) = {production:.6f}")


if __name__ == "__main__":
    dissociation_numbers()
    relaxation()
    lyapunov_and_minimum()
    driven_cycle()
    error = 4e-5 * 3e5 / (R * 1000)      # solids: V (p - p0) / RT, chosen values
    assert round(error, 4) == 0.0014
    print(f"limestone estimate V(p-p0)/RT = {error:.2e}")
    assert 2 + 2 - 3 == 1
    print("PASS")
