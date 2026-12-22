#!/usr/bin/env python3
"""Recompute selected tables from the 1884 French first print. Standard library only."""

from math import isclose, log, log10


def first_order_titer_rate(initial_titer, start_titer, time, titer):
    reference = 3 * initial_titer - 2 * start_titer
    remainder = 3 * initial_titer - 2 * titer
    return log10(reference / remainder) / time


def check_titrations():
    # 1884 pp. 96–97. The iso series starts reacting before the timing starts.
    series = (
        ("dibromo", 10.095, 10.095, ((214, 10.37, 0.000114), (380, 10.57, 0.000113))),
        (
            "isodibromo", 9.83, 9.94,
            ((60, 10.45, 0.00081), (150, 11.11, 0.00081), (300, 11.93, 0.00077)),
        ),
        (
            "mixture", 9.87, 9.87,
            ((60, 10.31, 0.00068), (155, 10.76, 0.00056), (300, 11.23, 0.00047)),
        ),
    )
    for label, initial, start, rows in series:
        calculated = [
            first_order_titer_rate(initial, start, time, titer) for time, titer, _ in rows
        ]
        for value, (_, _, printed) in zip(calculated, rows):
            assert isclose(value, printed, rel_tol=0.009), (label, value, printed)
        print(f"{label:12s} k10 / min^-1  " + ", ".join(f"{k:.9f}" for k in calculated))
    assert calculated[0] > calculated[1] > calculated[2]

    # 1884 pp. 88–90. Footnote calls these mean concentrations. Using its
    # printed subtraction gives a result inconsistent with the printed n.
    decay_rates = (8.88 - 7.87) / 95, (3.81 - 3.51) / 132
    mean_ratio = (8.88 + 7.87) / (3.81 + 3.51)
    slope_ratio = decay_rates[0] / decay_rates[1]
    order = log(slope_ratio) / log(mean_ratio)
    assert abs(order - 1.87) < 0.01
    bad_mean_ratio = (8.88 - 7.87) / (3.81 - 3.51)
    bad_order = log(slope_ratio) / log(bad_mean_ratio)
    assert abs(bad_order - 1.87) > 0.5
    print(f"Reicher's bromine exponent, arithmetic means vs printed subtraction: {order:.5f}, {bad_order:.5f}")


def check_temperature_fits():
    # 1884 pp. 112–116. Use printed coefficients with Celsius t, T=t+273.
    dibromo = (
        (101, 0.0138, 0.0138), (89.4, 0.00454, 0.00458), (80, 0.002, 0.00188),
        (70.1, 0.000734, 0.000734), (60.2, 0.000284, 0.000287), (50, 0.000108, 0.000109),
        (40, 0.0000375, 0.0000422), (15, 0.0000042, 0.0000039),
    )
    salt_with_base = (
        (130, 0.217, 0.217), (120, 0.0857, 0.0856), (110, 0.0305, 0.0338),
        (100, 0.0128, 0.0133), (90, 0.00499, 0.0525), (80, 0.00198, 0.00207),
        (70, 0.000822, 0.000818),
    )
    acid_in_water = (
        (130, 0.00237, 0.00237), (120, 0.00105, 0.00102), (110, 0.000436, 0.000424),
        (100, 0.000173, 0.000167), (90, 0.0000603, 0.0000627), (80, 0.0000222, 0.0000222),
    )
    series = (
        ("dibromo", dibromo, lambda t: 10 ** (0.0412 * t - 6.02219)),
        ("salt with base", salt_with_base, lambda t: 10 ** (0.0404 * t - 5.91554)),
        ("acid in water", acid_in_water, lambda t: 10 ** (11.695 - 10 ** 3.76125 / (t + 273))),
    )
    for label, rows, fit in series:
        observed_errors = []
        for celsius, observed, printed in rows:
            computed = fit(celsius)
            is_bad_cell = label == "salt with base" and celsius == 90
            reference = printed / 10 if is_bad_cell else printed
            assert isclose(computed, reference, rel_tol=0.02), (label, celsius, computed, reference)
            observed_errors.append(abs(computed / observed - 1))
            if is_bad_cell:
                print(f"p. 113, 90 C calculated k: print {printed:g}, formula {computed:.9f}")
        print(f"{label:14s} worst fit residual relative to observation: {max(observed_errors):.1%}")


def check_equilibrium_heat():
    # 1884 pp. 131–134. Factors shared by both equilibrium constants cancel.
    temperatures = 273 + 26.7, 273 + 111.3
    fractions = [3.179 / density - 1 for density in (2.65, 1.65)]
    quotient = [x**2 / (t * (1 - x**2)) for x, t in zip(fractions, temperatures)]
    inverse_temperature_span = (1 / temperatures[0]) - (1 / temperatures[1])
    slope_heat = 2 * log(quotient[1] / quotient[0]) / inverse_temperature_span
    calorimetric_heat = (12620 - 2074 - 577) / (1 - 0.2015)
    assert abs(slope_heat - 12900) < 60
    assert abs(calorimetric_heat - 12500) < 20
    print(f"N2O4 heat from equilibrium and calorimetric reduction: {slope_heat:.1f}, {calorimetric_heat:.1f}")


def check_affinity():
    # 1884 pp. 188–190 and pp. 192–197. Same reference direction throughout.
    transition = 273 + 50.4
    for celsius, ferrous, magnesium, historical in (
        (40.2, 40.1, 46.3, 90), (50.4, 77, 77, 0), (60, 131.3, 122.5, -46)
    ):
        t = 273 + celsius
        tension_work = 2 * t * log(magnesium / ferrous)
        constant_q_work = 2860 * (1 - t / transition)
        assert round(tension_work) == historical
        assert (tension_work > 0) == (constant_q_work > 0)
        assert (tension_work < 0) == (constant_q_work < 0)
        assert isclose(2860 / (2860 - constant_q_work), transition / t)
        print(f"hydrate {celsius:4g} C, vapor-pressure and linear work: {tension_work:+.4f}, {constant_q_work:+.4f}")
    assert abs(tension_work - constant_q_work) > 38

    # Sulfur intersection from ratio and fusion points on p. 202.
    heat_ratio = 0.19 / 0.15
    rhombic_fusion, monoclinic_fusion = 273 + 114.5, 273 + 120
    transition = (heat_ratio - 1) / (heat_ratio / rhombic_fusion - 1 / monoclinic_fusion)
    assert round(transition - 273, 1) == 95.2
    print(f"sulfur transition from intersecting work lines: {transition - 273:.4f} C")


if __name__ == "__main__":
    check_titrations()
    check_temperature_fits()
    check_equilibrium_heat()
    check_affinity()
