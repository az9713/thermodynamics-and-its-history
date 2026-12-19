"""Chapter 26.6. Check the calendar, amount and unit conversions, and pressure series.

Run with python -X utf8 code/ch26/ep266_normalization.py (requires SymPy).
The hydrogen data are the printed row in Mendeleev, 1875, I, ch. II, §20.
The proposed mg and L convention is conditional. Rounding limits are not
measurement uncertainty. The logarithm is from Maxwell, Nature 10 (1874), 480.
"""
from datetime import date, timedelta
from fractions import Fraction as F
from math import ceil, floor

import sympy as sp


def calendar():
    # Difference between the Julian and Gregorian labels for September 1874.
    century = 1874 // 100
    offset = century - century // 4 - 2
    assert offset == 12
    for day, gregorian in [(12, 24), (17, 29)]:
        assert date(1874, 9, day) + timedelta(days=offset) == date(1874, 9, gregorian)
    dates = [(1873, 10, 11, 5), (1874, 2, 5, 3), (1874, 4, 15, 2),
             (1874, 4, 16, 3), (1874, 8, 19, 2), (1874, 8, 26, 2),
             (1874, 9, 24, 3), (1874, 9, 29, 1), (1874, 10, 15, 3),
             (1877, 3, 22, 3), (1877, 4, 5, 3)]
    for year, month, day, wk in dates:
        assert date(year, month, day).weekday() == wk
    assert date(1874, 8, 20) - timedelta(days=1) == date(1874, 8, 19)
    print("Calendar", offset, "days,", len(dates), "weekday checks")


def ideal_law():
    # Boyle at t, Gay-Lussac at P0, and Avogadro at (P0, 0).
    P, P0, C, t, V0, K, M, A, Mi, Mj, Ai, Aj, R, alpha = sp.symbols(
        "P P0 C t V0 K M A Mi Mj Ai Aj R alpha", positive=True)
    V = P0 / P * V0 * (1 + t / C)
    assert sp.simplify(P * V / (C + t) - P0 * V0 / C) == 0
    charge_volume = V.subs(V0, K * C * M / (P0 * A))
    vi = charge_volume.subs({M: Mi, A: Ai})
    vj = charge_volume.subs({M: Mj, A: Aj})
    assert sp.simplify(vi / vj - (Mi / Ai) / (Mj / Aj)) == 0  # 26.301
    assert sp.simplify(A * P * charge_volume - K * M * (C + t)) == 0  # 26.302
    assert sp.expand(R * (1 + alpha * t) - alpha * R * (t + 1 / alpha)) == 0
    assert sp.simplify(M * (C + t) / (A * P * charge_volume) - 1 / K) == 0
    print("26.301–302, 304: ideal scaling, thesis slope, matched-unit reciprocal")


def coefficients():
    pa_per_m_hg = 1000 * F("133.322")
    m3_per_litre = F(1, 1000)
    mol_per_kgmolecule = 1000
    factor = pa_per_m_hg * m3_per_litre / mol_per_kgmolecule
    r74 = 62 * factor
    assert r74 == F("8.265964") and round(r74, 3) == F("8.266")
    print("26.303", float(r74), "J/(mol K) with historical K near 62")

    # 26.304–305. Fixed row entries, then variable printed inputs.
    a, p, v, t = 2, F(".76"), 1, 0
    m, c = F("89.578"), F("273.15")

    def k0(mass, offset):
        return mass * (offset + t) / (a * p * v)

    # Same table, carbon dioxide at p=.76, v=1, t=0.
    a_co2, c_co2 = 44, F("269.5")
    assert F(a, a_co2) == F(1, 22) and c_co2 < c
    k = k0(m, c)
    assert floor(1000 * k) == 16097520 and round(k) == 16098
    dm, dc = F(".0005"), F(".005")
    lo, hi = k0(m - dm, c - dc), k0(m + dm, c + dc)
    assert (floor(100 * lo), ceil(100 * hi)) == (1609713, 1609791)
    assert round(lo) == 16097 and round(hi) == 16098
    print("26.305", float(k), "rounding limits", float(lo), float(hi))

    # Only if the table has mg per litre at pressures in m Hg.
    k_from_row = F(10**6, round(k))
    r75 = k_from_row * factor
    assert round(k_from_row, 2) == F("62.12")
    assert round(r75, 3) == F("8.282")
    assert r75 == pa_per_m_hg / 16098
    print("1875 conditional K", float(k_from_row), "and R", float(r75))

    # 26.306–307. 845 kgf m per kilogram-molecule per degree.
    r77 = 845 * F("9.80665") / mol_per_kgmolecule
    assert r77 == F("8.28661925") and round(r77, 3) == F("8.287")
    print("26.306–307", float(r77), "J/(mol K)")


def mechanical_comparison():
    # W is the inward-positive pair sum and K is the time mean.
    K, W, p, V = sp.symbols("K W p V")
    wall = sp.solve(2 * K - 3 * p * V - W, p)[0] * V
    assert sp.simplify(wall - (2 * K / 3 - W / 3)) == 0
    eta = sp.symbols("eta")
    ell = sp.log(1 - 8 * eta + 17 * eta**2)
    maxwell = 1 - 2 * ell
    thesis = 1 / (1 - 4 * eta)
    for f, coefficients in [(ell, (0, -8, -15)), (maxwell, (1, 16, 30)),
                            (thesis, (1, 4, 16))]:
        actual = tuple(sp.diff(f, eta, i).subs(eta, 0) / sp.factorial(i)
                       for i in range(3))
        assert actual == coefficients
        print("26.308–311", f, "coefficients", actual)
    diameter = sp.symbols("d", positive=True)
    exclusion = 4 * sp.pi * diameter**3 / 3
    particle = 4 * sp.pi * (diameter / 2)**3 / 3
    assert sp.simplify(exclusion / (2 * particle)) == thesis.diff(eta).subs(eta, 0)
    # The two conditions for all vapour have differences of the same sign.
    m, rho, v = sp.symbols("m_c rho_star V", positive=True)
    assert sp.simplify((rho - m / v) / (v - m / rho)) == rho / v
    assert (rho / v).is_positive
    print("26.312 equivalent under positive density and volume")


if __name__ == "__main__":
    calendar()
    ideal_law()
    coefficients()
    mechanical_comparison()
    print("PASS")
