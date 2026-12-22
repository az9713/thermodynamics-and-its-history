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


if __name__ == "__main__":
    check_gaussian(17, 2.3, 3.1, 2.5, 0.007)
    check_gaussian(81, 10.4, 0.09, 5.7, 0.57)
    check_heat_comparison()
    print("PASS: Gaussian and pressure, entropy differential, print correction, expansion")
