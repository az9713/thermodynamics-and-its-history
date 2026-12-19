"""Check Chapter 27.8's thermodynamic signs and historical cell estimate."""

from fractions import Fraction as F
from pathlib import Path
import runpy

import sympy as sp


def main():
    source = Path(__file__).resolve().parent / "step6-checks" / "equilibrium" / "equilibrium.py"
    runpy.run_path(str(source), run_name="__main__")
    temperature, charge = sp.symbols("T q", positive=True)
    free = -temperature**2 / 10 - (2 - temperature / 1000) * charge
    entropy, voltage = -sp.diff(free, temperature), -sp.diff(free, charge)
    energy = free + temperature * entropy
    assert sp.diff(entropy, charge) == sp.diff(voltage, temperature)
    assert sp.simplify(sp.diff(energy, charge) - temperature * sp.diff(voltage, temperature) + voltage) == 0
    assert sp.diff(voltage, temperature) < 0
    heat_released_ratio = -temperature * sp.diff(voltage, temperature) / voltage
    assert heat_released_ratio.subs(temperature, 298) == sp.Rational(149, 851)

    paper_ratio = 298 * F(".0008")
    bounds = tuple(298 * slope for slope in (F(".00075"), F(".00085")))
    assert paper_ratio == F(".2384")
    assert round(1 / paper_ratio, 1) == F("4.2")
    assert bounds == (F(".2235"), F(".2533"))
    print("Chapter 27.8 reversible cell signs, printed temperature slope and rounding bounds: PASS")


if __name__ == "__main__":
    main()
