"""Check the Carnot and nonlinear area examples and the reciprocal derivatives."""

from pathlib import Path
import runpy

import sympy as sp


def main():
    source = Path(__file__).resolve().parent / "step6-checks" / "surfaces" / "surfaces.py"
    runpy.run_path(str(source), run_name="__main__")
    temperature, temperature_step, entropy_step = sp.symbols("T dT dS", positive=True)
    net_heat = (temperature + temperature_step) * entropy_step - temperature * entropy_step
    assert sp.simplify(net_heat) == temperature_step * entropy_step
    x, y = sp.symbols("X Y", positive=True)
    assert (5 - 3) * (9 - 4) == 10
    assert sp.integrate(1 / (2 * sp.sqrt(y)), (y, 4, 9), (x, 3, 5)) == 2
    print("Chapter 27.1 Carnot cell and nonlinear area scale: PASS")


if __name__ == "__main__":
    main()
