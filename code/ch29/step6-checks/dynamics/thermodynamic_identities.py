#!/usr/bin/env python3
"""Check Gibbs–Helmholtz, ideal-gas mass action, and reversible work numerically."""

from math import exp, fsum, isclose, log, sqrt

R = 8.31446261815324
STANDARD_PRESSURE = 100000.0
STANDARD_CONCENTRATION = 1.7
REFERENCE_TEMPERATURE = 350.0
INTERNAL_ENERGY = 54500.0


def derivative(function, x, step=0.001):
    return (function(x + step) - function(x - step)) / (2 * step)


def close(actual, expected):
    assert isclose(actual, expected, rel_tol=2e-8, abs_tol=2e-10), (actual, expected)


def ln_pressure_equilibrium(t):
    # N2O4 -> 2 NO2 toy model with constant Delta U. Delta H = Delta U + RT.
    return (
        -1.1
        + INTERNAL_ENERGY / R * (1 / REFERENCE_TEMPERATURE - 1 / t)
        + log(t / REFERENCE_TEMPERATURE)
    )


def ln_concentration_equilibrium(t):
    return ln_pressure_equilibrium(t) + log(STANDARD_PRESSURE / (R * t * STANDARD_CONCENTRATION))


def check_equilibrium_derivatives():
    for t in (275.0, 350.0, 525.0):
        close(derivative(ln_pressure_equilibrium, t), (INTERNAL_ENERGY + R * t) / (R * t**2))
        close(derivative(ln_concentration_equilibrium, t), INTERNAL_ENERGY / (R * t**2))

    t = 346.0
    for arbitrary_log_reverse_rate in (
        lambda t: 0.002 * t,
        lambda t: -t / 370 + 0.5 * log(t),
        lambda t: 0.1 * (t / 350) ** 4,
    ):
        # Numerical k_+/k_- includes fixed concentration normalization.
        def log_forward_rate(t):
            return (
                arbitrary_log_reverse_rate(t)
                + ln_concentration_equilibrium(t)
                + log(STANDARD_CONCENTRATION)
            )

        close(
            derivative(log_forward_rate, t) - derivative(arbitrary_log_reverse_rate, t),
            INTERNAL_ENERGY / (R * t**2),
        )
    print("Pressure and concentration derivatives agree with their heat terms.")
    print("Three distinct common temperature functions preserve the paired-rate derivative.")


def check_mobile_equilibrium():
    initial_dimer, volume = 1.2, 2.5

    def extent(t):
        # Qc=4*x^2/[(initial_dimer-x)*V*c_ref]. Use a stable positive root.
        b = exp(ln_concentration_equilibrium(t)) * volume * STANDARD_CONCENTRATION
        return 2 * b * initial_dimer / (b + sqrt(b**2 + 16 * b * initial_dimer))

    for t in (300.0, 350.0, 415.0):
        x = extent(t)
        dimer, monomer = initial_dimer - x, 2 * x
        quotient = (monomer / volume / STANDARD_CONCENTRATION) ** 2 / (
            dimer / volume / STANDARD_CONCENTRATION
        )
        close(log(quotient), ln_concentration_equilibrium(t))
        curvature = 1 / dimer + 4 / monomer
        slope = (INTERNAL_ENERGY / (R * t**2)) / curvature
        close(derivative(extent, t), slope)
        assert slope > 0
    assert extent(300) < extent(350) < extent(415)
    print("Fixed-volume extent derivative has the predicted positive dissociation sign.")


def integrate(function, low, high, panels=1000):
    width = (high - low) / panels
    odd_sum = fsum(function(low + i * width) for i in range(1, panels, 2))
    even_sum = fsum(function(low + i * width) for i in range(2, panels, 2))
    return width / 3 * (function(low) + function(high) + 4 * odd_sum + 2 * even_sum)


def check_affinity():
    transition, transition_heat, heat_slope = 400.0, 12000.0, -45.0

    def heat_out(t):
        return transition_heat + heat_slope * (t - transition)

    def work(t):
        return transition_heat * (1 - t / transition) + heat_slope * t * (
            log(transition / t) + 1 - transition / t
        )

    for t in (330.0, 390.0, 400.0, 420.0):
        close(work(t), t * integrate(lambda temp: heat_out(temp) / temp**2, t, transition))
        close(derivative(lambda temp: work(temp) / temp, t), -heat_out(t) / t**2)

    constant_heat_work = transition_heat * (1 - 330 / transition)
    close(
        constant_heat_work,
        330 * integrate(lambda temp: transition_heat / temp**2, 330, transition),
    )
    close(work(transition), 0.0)
    assert work(390) > 0 > work(420)
    assert abs(work(330) - constant_heat_work) > 240
    print("Reversible work matches the integral and has the correct sign across the transition.")
    print("The constant-heat line misses the changing-heat model away from the crossing.")


if __name__ == "__main__":
    check_equilibrium_derivatives()
    check_mobile_equilibrium()
    check_affinity()
