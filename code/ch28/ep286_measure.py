"""Independent numerical checks for Chapter 28, §28.6."""

from fractions import Fraction
from math import cos, exp, fsum, isclose, log, pi, sin, sqrt


def integrate(function, low, high, panels=2000):
    """Composite Simpson quadrature on an even number of intervals."""
    assert panels % 2 == 0
    width = (high - low) / panels
    terms = (
        (4 if i % 2 else 2) * function(low + width * i)
        for i in range(1, panels)
    )
    return width / 3 * (function(low) + function(high) + fsum(terms))


def close(actual, expected):
    assert isclose(actual, expected, rel_tol=2e-10, abs_tol=2e-10), (actual, expected)


def omega(count, volume, energy, mass, reference):
    a = 3 * mass / (4 * energy)
    return count * (1.5 + log(volume * reference / count * (pi / a)**1.5))


def check_gaussian(count, volume, energy, mass, reference):
    a = 3 * mass / (4 * energy)
    amplitude = count / volume * (a / pi)**1.5
    cutoff = 9 / sqrt(a)
    first = 2 * integrate(lambda v: exp(-a * v*v), 0, cutoff)
    second = 2 * integrate(lambda v: v*v * exp(-a * v*v), 0, cutoff)
    close(first, sqrt(pi / a))
    close(second, sqrt(pi) / (2 * a**1.5))
    total = volume * amplitude * first**3
    speed_squared_integral = 3 * volume * amplitude * second * first**2
    entropy_integral = -total * log(amplitude / reference) + a * speed_squared_integral
    close(total, count)
    close(mass / 2 * speed_squared_integral, count * energy)
    close(entropy_integral, omega(count, volume, energy, mass, reference))

    # Integrate incoming momentum flux at a wall separately.
    flux_pressure = 2 * mass * amplitude * (second / 2) * first**2
    close(flux_pressure * volume, 2 * count * energy / 3)
    print(f"Integrated N={total:.8f}, U={mass / 2 * speed_squared_integral:.8f}, Omega={entropy_integral:.8f}")


def check_heat_comparison():
    count, mass, reference = 17, 2.3, 0.7
    initial_volume, initial_energy = 1.3, 2.1
    final_volume, final_energy = 4.4, 3.2
    volume_span = final_volume - initial_volume
    energy_span = final_energy - initial_energy

    def heat_over_energy(s):
        volume = initial_volume + volume_span * s**2
        energy = initial_energy + energy_span * sin(pi * s / 2)
        d_volume = 2 * volume_span * s
        d_energy = energy_span * pi / 2 * cos(pi * s / 2)
        return count * d_energy / energy + (2 * count / 3) * d_volume / volume

    base = omega(count, initial_volume, initial_energy, mass, reference)
    final = omega(count, final_volume, final_energy, mass, reference)
    comparison_heat = integrate(heat_over_energy, 0, 1)
    close((2 / 3) * (final - base), comparison_heat)
    close(comparison_heat, count * log(final_energy / initial_energy)
          + (2 * count / 3) * log(final_volume / initial_volume))

    scaled_reference = 9.7 * reference
    close(
        final - base,
        omega(count, final_volume, final_energy, mass, scaled_reference)
        - omega(count, initial_volume, initial_energy, mass, scaled_reference),
    )
    assert Fraction(2, 3) * Fraction(2, 3) == Fraction(4, 9)
    assert Fraction(2, 3) * Fraction(3, 2) == 1
    doubled_energy = omega(count, initial_volume, 2 * initial_energy, mass, reference)
    close((2 / 3) * (doubled_energy - base), count * log(2))
    assert not isclose((4 * count / 9) * log(2), count * log(2))

    # The ideal gas does zero work on the removable partition in the idealized
    # free expansion. Heat on the reversible isotherm is a separate quantity.
    doubled_volume = omega(count, 2 * initial_volume, initial_energy, mass, reference)
    close(doubled_volume - base, count * log(2))
    kinetic_heat = integrate(
        lambda volume: (2 * count / 3) / volume, initial_volume, 2 * initial_volume
    )
    close((2 / 3) * (doubled_volume - base), kinetic_heat)
    print(f"Reversible nonisothermal comparison, integral dQ/mu = {comparison_heat:.8f}")
    print(f"Same-temperature doubled volume: Delta Omega={doubled_volume - base:.8f}")


def printed_numbers():
    """Recompute every number printed in the text of section 28.6."""
    # Invented worked case: N, V, mean kinetic energy, mass, unit reference density.
    n, v, mu, m = 7, 3, 2, 1
    a = 3 * m / (4 * mu)
    base = omega(n, v, mu, m, 1)
    print(f"Worked case: a={a}, Omega={base:.4f}, U={n * mu}, P={2 * n * mu / (3 * v):.4f}")
    print(f"Volume doubled: {omega(n, 2 * v, mu, m, 1) - base:.4f}; energy doubled: "
          f"{omega(n, v, 2 * mu, m, 1) - base:.4f}")
    close(a, 0.375)
    close(2 * n * mu / (3 * v), 28 / 9)

    # Same N and energy, three quarters of the molecules in one half of the vessel.
    loss = 0.75 * log(1.5) + 0.25 * log(0.5)
    print(f"Uneven halves: loss per molecule={loss:.5f}, for N=7: {7 * loss:.4f}")
    amplitude = n / v * (a / pi)**1.5
    uneven = -sum(share * n * (log(amplitude * 2 * share) - 1.5) for share in (0.75, 0.25))
    close(base - uneven, n * loss)

    # Two reversible paths from (V, mu) to (2V, 2 mu), in units N*mu and N.
    heat_first = 1 + (2 / 3) * 2 * log(2)
    heat_second = (2 / 3) * log(2) + 1
    ratio_first = log(2) + (2 / 3) * log(2)
    change = 2.5 * log(2)
    print(f"Paths: Q_A={heat_first:.5f}, Q_B={heat_second:.5f}, integral={ratio_first:.5f}, "
          f"Delta Omega={change:.5f} (per molecule)")
    close(ratio_first, (2 / 3) * change)
    close(omega(n, 2 * v, 2 * mu, m, 1) - base, n * change)

    # Energy doubled at fixed volume: correct and printed exponent.
    print(f"Energy doubled: needed={log(2):.5f}, printed={(4 / 9) * log(2):.5f} (per molecule)")

    # Constant C of the reversible integral in (65), at fixed N.
    constant = n + n * log(4 * pi / (3 * m)) - (2 * n / 3) * log(n)
    close((2 * n / 3) * log(v * mu**1.5) + constant, (2 / 3) * base)
    print(f"C at N=7, m=1: {constant:.4f}; (2/3) Omega={(2 / 3) * base:.4f}; "
          f"(2N/3) ln(V mu^1.5)={(2 * n / 3) * log(v * mu**1.5):.4f}")
    close(omega(2 * n, 2 * v, mu, m, 1), 2 * base)

    # One mole of monatomic gas at 300 K (SI 2019 constants).
    k, avogadro, kelvin = 1.380649e-23, 6.02214076e23, 300
    r = k * avogadro
    print(f"mu(300 K)={1.5 * k * kelvin:.4e} J; R={r:.5f}")
    print(f"R ln2={r * log(2):.4f} J/K; isothermal heat={r * kelvin * log(2):.2f} J")
    print(f"T doubled: 1.5 R ln2={1.5 * r * log(2):.4f}; printed (2/3) R ln2="
          f"{(2 / 3) * r * log(2):.4f} J/K; heat={1.5 * r * kelvin:.1f} J")

    # Surroundings of N' = ratio * N molecules take the compression heat (per N).
    for ratio in (10, 1000):
        gain = 1.5 * ratio * log(1 + (2 / 3) * log(2) / ratio)
        print(f"Surroundings N'={ratio}N: Delta Omega/N={gain:.5f}")
    print(f"Limit ln2={log(2):.5f}; cycle integral/N={-(2 / 3) * log(2):.5f}")


if __name__ == "__main__":
    check_gaussian(17, 2.3, 3.1, 2.5, 0.007)
    check_gaussian(81, 10.4, 0.09, 5.7, 0.57)
    check_heat_comparison()
    printed_numbers()
    print("PASS: Gaussian and pressure, entropy differential, print correction, expansion")
