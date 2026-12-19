"""Check the exchange coefficients and worked stability tests of section 27.4."""

from sympy import Matrix, Rational, diag, simplify, symbols


def main():
    temperature_a, temperature_b = symbols("T_A T_B", positive=True)
    pressure_a, pressure_b, potential_a, potential_b = symbols("p_A p_B mu_A mu_B")
    amount_a = Matrix(symbols("d_thermal dV_A dm_A"))
    energy_a = Matrix([temperature_a, -pressure_a, potential_a])
    energy_b = Matrix([temperature_b, -pressure_b, potential_b])
    energy_variation = (energy_a - energy_b).dot(amount_a)
    assert energy_variation.expand().coeff(amount_a[1]) == pressure_b - pressure_a
    assert energy_variation.expand().coeff(amount_a[2]) == potential_a - potential_b

    entropy_a = diag(1, -1, -1) * energy_a / temperature_a
    entropy_a[0] = 1 / temperature_a
    entropy_b = diag(1, -1, -1) * energy_b / temperature_b
    entropy_b[0] = 1 / temperature_b
    entropy_variation = (entropy_a - entropy_b).dot(amount_a)

    common_temperature = {temperature_a: temperature_b}
    assert simplify(entropy_variation.subs(common_temperature) +
                    energy_variation.subs(common_temperature) / temperature_b) == 0
    assert (1 / Rational(310) - 1 / Rational(300)) < 0

    addition_energy = (7000 - 5000) * Rational(5, 1000)
    assert addition_energy == 10
    assert -addition_energy / Rational(300) == -Rational(1, 30)

    temperature, capacity_a, capacity_b, transfer = 300, 200, 300, 10
    curvature = -(Rational(1, capacity_a) + Rational(1, capacity_b)) / temperature**2
    assert curvature < 0
    assert curvature * transfer**2 / 2 == -Rational(1, 216000)

    print("PASS: exchange signs, one-sided addition and constrained thermal curvature")


if __name__ == "__main__":
    main()
