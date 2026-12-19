"""Recalculate Kundt and Warburg's Annalen 157 (1876), p. 367 table."""

import csv
from itertools import product
from math import sqrt
from pathlib import Path
from statistics import mean, stdev


def predict_ratio(air_temp, air_length, hg_temp, hg_length, air_log):
    normal_density_air = 10 ** (air_log - 10)
    normal_density_hg = 6.9783  # Published value attributed to Dumas, p. 361.
    return (
        (hg_length / air_length) ** 2
        * (normal_density_hg / normal_density_air)
        * (273 + air_temp) / (273 + hg_temp)
    )


def rounded_input_interval(values):
    steps = (0.05, 0.005, 0.05, 0.005, 0.000005)
    endpoints = [
        predict_ratio(*(value + sign * step for value, step, sign in zip(values, steps, signs)))
        for signs in product((-1, 1), repeat=len(steps))
    ]
    return min(endpoints), max(endpoints)


def main():
    with Path(__file__).with_name("mercury.csv").open(newline="", encoding="utf-8") as data:
        rows = list(csv.DictReader(data))
    assert [int(row["trial"]) for row in rows] == list(range(1, 17))
    columns = ("air_c", "air_half_mm", "mercury_c", "mercury_half_mm", "printed_log_d")
    errors = []
    compatible_trials = []
    ratios = []
    sensitivities = []
    for row in rows:
        values = tuple(float(row[column]) for column in columns)
        printed_ratio = float(row["printed_gamma_ratio"])
        reconstructed = predict_ratio(*values)
        errors.append(reconstructed - printed_ratio)
        ratios.append(printed_ratio)
        low, high = rounded_input_interval(values)
        if low - 0.00005 <= printed_ratio <= high + 0.00005:
            compatible_trials.append(int(row["trial"]))
        values_biased = list(values)
        values_biased[2] += 5
        sensitivities.append(1 - predict_ratio(*values_biased) / reconstructed)
        print(f"{row['trial']:>2}  {printed_ratio:.4f}  {reconstructed:.6f}  {errors[-1]:+.6f}  "
              f"{low:.6f}–{high:.6f}")

    for label, subset in (
        ("apparatus I", ratios[:10]),
        ("apparatus II", ratios[10:15]),
        ("preliminary", [ratio for ratio, row in zip(ratios, rows) if row["preliminary"] == "1"]),
        ("all trials", ratios),
    ):
        print(f"{label:>13}  mean={mean(subset):.7f}  sample SD={stdev(subset):.7f}  "
              f"SD/sqrt(n)={stdev(subset)/sqrt(len(subset)):.7f}")
    print(f"Compatible with input rounding: {compatible_trials}")
    print(f"Maximum absolute ratio residual: {max(map(abs, errors)):.7f}")
    print(f"Inferred gamma_Hg for three gamma_air values: {[round(1.186*x, 7) for x in (1.3945, 1.405, 1.413)]}")
    print(f"+5 C mercury bias changes inferred ratio by -{min(sensitivities)*100:.3f}% to "
          f"-{max(sensitivities)*100:.3f}%")
    assert round(mean(ratios), 3) == 1.186
    assert max(map(abs, errors)) < 0.002
    assert all(0.0078 < sensitivity < 0.0092 for sensitivity in sensitivities)
    print("Mercury sound ratios, rounding and temperature sensitivity: PASS")


if __name__ == "__main__":
    main()
