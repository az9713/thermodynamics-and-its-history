"""Check every number and identity of Chapter 27.8 (cells, free energy, measured heats). Writes no file."""

from fractions import Fraction as Fr
from math import log

import sympy as sp

R = 8.314462618          # J/(mol K), exact SI value rounded
FARADAY = 96485.33212    # C/mol
KCAL = 4184.0            # J, calorie of one kilogram of water


def free_energy_identities():
    T, q, a, b, c, g, p = sp.symbols("T q a b c g p", positive=True)
    free = sp.Function("F")(T, q)
    S, E = -sp.diff(free, T), -sp.diff(free, q)
    U = free + T * S
    assert sp.simplify(sp.diff(S, q) - sp.diff(E, T)) == 0                      # (27.423b)
    assert sp.simplify(sp.diff(U, T) + T * sp.diff(free, T, 2)) == 0            # (27.423a)
    assert sp.simplify(sp.diff(U, q) - (-E + T * sp.diff(E, T))) == 0           # (27.424b)
    assert sp.simplify(T * sp.diff(S, q) / E - T / E * sp.diff(E, T)) == 0      # (27.424)
    gibbs = sp.Function("G")(T, p, q)                                           # (27.424a)
    Eg, Sg = -sp.diff(gibbs, q), -sp.diff(gibbs, T)
    assert sp.simplify(T * sp.diff(Sg, q) - T * sp.diff(Eg, T)) == 0
    # model with negative temperature slope: heat is given off
    model = -T**2 / 10 - (2 - T / 1000) * q
    voltage = -sp.diff(model, q)
    assert sp.diff(voltage, T) < 0 and sp.diff(model, T, 2) < 0
    # Helmholtz (1l), constant heat capacity Gamma
    J, G, S0, T0, T1, x = sp.symbols("J Gamma S0 T0 T1 x", positive=True)
    integral = sp.integrate(G * (1 - T1 / x), (x, T0, T1))
    lhs = J * ((T0 - T1) * S0 + integral)
    rhs = J * (G - S0) * (T1 - T0) - J * G * T1 * (sp.log(T1) - sp.log(T0))
    assert sp.simplify(sp.expand_log(lhs - rhs, force=True)) == 0


def lodge_letter():
    # cycle (1)-(4) with the integral I of d[Q]/t
    Q, W, Wp, bQ, bW, I, t, t2 = sp.symbols("Q W Wp bQ bW I t t2")
    minus_EG = sp.symbols("Vdiff")                      # V'' - V'
    sol = sp.solve([W + Q + bW + bQ, Q / t + I, W - (-minus_EG + Wp)], [Q, W, minus_EG], dict=True)[0]
    assert sp.simplify(sol[minus_EG] - (Wp + bW + bQ - t * I)) == 0        # (4)
    assert sp.simplify(sol[minus_EG].subs(I, bQ / t2) - ((t2 - t) / t2 * bQ + bW + Wp)) == 0  # (6)
    # sign: his E_G = V' - V'' is minus the electromotive force of the text; dE_G/dt = -Q/t
    T = sp.symbols("T", positive=True)
    emf = sp.Function("E")(T)
    heat = -T * sp.diff(-emf, T)                        # Q from his (11)
    assert sp.simplify(heat / emf - T / emf * sp.diff(emf, T)) == 0


def favre_rows():
    # (W, delta_epsilon, W_P, Q), calories per equivalent, G3 pp. 515-516
    rows = {
        "Daniell": (24327, -25394, 0, -1067),
        "Grove 7HO": (46781, -41824, 0, 4957),
        "Grove HO": (49847, -52714, 0, -2867),
        "Cd-Pt": (9256, -8258, -290, 1288),
        "Zn-Pt first": (16950, -16189, -290, 1051),
        "Zn-Pt later": (16738, -17702, -290, -674),
    }
    ratios = {"Daniell": "-0.0439", "Grove 7HO": "+0.1060", "Grove HO": "-0.0575",
              "Cd-Pt": "+0.1392", "Zn-Pt first": "+0.0620", "Zn-Pt later": "-0.0403"}
    for name, (w, de, wp, q) in rows.items():
        assert w == -de + wp + q, name                  # (27.422h)
        assert f"{q / w:+.4f}" == ratios[name], name
    assert 9256 - 1288 == 7968 == 8258 - 290            # footnote, p. 516
    assert 34825 + 2113 == 36938                        # electrolysis, p. 517
    assert round(100 * (25394 - 24327) / 25394, 1) == 4.2
    assert 1 / 9 < (46781 - 41824) / 41824 < 1 / 8
    assert round((9256 - 7968) / 7968, 3) == 0.162
    daniell_volt = 24327 * KCAL / (1000 * FARADAY)
    assert round(daniell_volt, 3) == 1.055


def arguments():
    # hydrogen at two pressures
    T = 298.15
    emf = R * T * log(2) / (2 * FARADAY)
    assert f"{1000 * emf:.2f}" == "8.90"                # (27.422e)
    work = R * T * log(2)
    assert round(work) == 1718
    height = 101325 / (1000 * 9.81)
    gravity = 2.016e-3 * 9.81 * height
    assert round(height, 1) == 10.3 and round(gravity, 2) == 0.20
    assert 1e-4 < gravity / work < 1.3e-4
    # 2500 C and 4 C
    assert Fr(277, 2773) == Fr(277, 2773) and f"{277 / 2773:.4f}" == "0.0999"
    assert round(34000 * 277 / 2773, -2) == 3400 and f"{1 - 277 / 2773:.3f}" == "0.900"
    # bismuth, p. 519 footnote
    assert round(12.64 * 70) == 885 and f"{885 / 24000:.3f}" == "0.037"
    assert round((885 / 24000) / 0.002) == 18


def clark_and_helmholtz():
    T = 298
    slopes = {"0.06": Fr("0.0006"), "0.08": Fr("0.0008"), "0.03": Fr("0.0003")}
    heat = {k: T * v for k, v in slopes.items()}
    assert heat == {"0.06": Fr("0.1788"), "0.08": Fr("0.2384"), "0.03": Fr("0.0894")}
    assert f"{float(1 / heat['0.08']):.6f}" == "4.194631"          # (27.425)
    assert (T * Fr("0.00075"), T * Fr("0.00085")) == (Fr("0.2235"), Fr("0.2533"))  # (27.426)
    implied = 1 / (Fr("4.2") * Fr("0.0008"))
    assert f"{float(implied):.1f}" == "297.6"                      # (27.427)
    one = [float(1 / (Fr(r) * Fr("0.0008"))) for r in ("4.25", "4.15")]
    both = [float(1 / (Fr("4.25") * Fr("0.00085"))), float(1 / (Fr("4.15") * Fr("0.00075")))]
    assert [f"{v:.1f}" for v in one] == ["294.1", "301.2"]
    assert [f"{v:.1f}" for v in both] == ["276.8", "321.3"]
    assert [round(v - 273) for v in both] == [4, 48]
    change = -1 + heat["0.08"] * -1                                 # (dU/dq)/E
    assert change == Fr("-1.2384")
    assert round(100 * float(heat["0.08"] / -change), 2) == 19.25


if __name__ == "__main__":
    free_energy_identities()
    lodge_letter()
    favre_rows()
    arguments()
    clark_and_helmholtz()
    print("PASS")
