"""Check the signs, counting factors and molar normalization of section 26.4."""

import sympy as sp


def main():
    separation, attraction = sp.symbols("r phi", positive=True)
    origin = sp.symbols("x", real=True)
    position_i = origin + separation
    position_j = origin
    force_i, force_j = -attraction, attraction
    assert sp.expand(position_i * force_i + position_j * force_j) == -separation * attraction

    volume, moles, pressure, a, b, temperature, gas_constant = sp.symbols(
        "v n p a b T R", positive=True
    )
    total_volume = moles * volume
    original = (pressure + moles**2 * a / total_volume**2) * (total_volume - moles * b)
    assert sp.simplify(original / moles - (pressure + a / volume**2) * (volume - b)) == 0

    diameter = sp.symbols("d", positive=True)
    sphere = 4 * sp.pi * (diameter / 2)**3 / 3
    radial = sp.integrate(2 * sp.pi * separation**2, (separation, 0, diameter))
    assert sp.simplify(radial / sphere) == 4

    inverse_volume = sp.symbols("w")
    model = gas_constant * temperature * inverse_volume / (1 - b * inverse_volume) - a * inverse_volume**2
    second = sp.series(model, inverse_volume, 0, 3).removeO().coeff(inverse_volume, 2)
    assert second == gas_constant * temperature * b - a
    assert sp.simplify(second / (gas_constant * temperature) - b + a / (gas_constant * temperature)) == 0
    print("Chapter 26.4 pair signs, molar scaling, excluded volume and dilute expansion: PASS")


if __name__ == "__main__":
    main()
