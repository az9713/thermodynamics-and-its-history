"""Check the mathematical comparisons in Chapter 27.7."""

from pathlib import Path
import runpy

import sympy as sp


def main():
    directory = Path(__file__).resolve().parent
    checks = directory / "step6-checks" / "mixing" / "mixing.py"
    runpy.run_path(str(checks), run_name="__main__")
    amount, gas_constant, temperature, volume = sp.symbols("n R T V", positive=True)
    pressure = amount * gas_constant * temperature / volume
    assert sp.expand(temperature * sp.diff(pressure, temperature) - pressure) == 0

    a, initial_volume, expanded_volume = sp.symbols("a V_i V_f", positive=True)
    work_over_temperature = sp.integrate(a / volume, (volume, initial_volume, expanded_volume))
    difference = work_over_temperature - a * sp.log(expanded_volume / initial_volume)
    assert sp.expand(sp.expand_log(difference, force=True)) == 0
    first, second, volume_per_mass, constant, mass_coefficient = sp.symbols("m_1 m_2 s c a", positive=True)
    specific_entropy = constant + mass_coefficient * sp.log(volume_per_mass)
    assert sp.expand((first + second) * specific_entropy - first * specific_entropy - second * specific_entropy) == 0
    print("Chapter 27.7 ideal-gas endpoints, reversible work and one-species entropy: PASS")


if __name__ == "__main__":
    main()
