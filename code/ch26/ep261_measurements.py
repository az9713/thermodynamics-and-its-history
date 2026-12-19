"""Reproduce Andrews's and Mendeleev's measurements in episode 26.1."""

import argparse
from collections import Counter
from csv import DictReader
from datetime import date
from fractions import Fraction as Q
from math import pi
from pathlib import Path


CSV = Path(__file__).with_name("step6-checks") / "coexistence" / "andrews1869.csv"


def read_rows():
    with CSV.open(encoding="utf-8", newline="") as handle:
        return list(DictReader(handle))


def print_table(rows):
    print("| Series | $1/\\delta$ | Air °C | $1/\\epsilon$ | CO₂ °C | $l$ |")
    print("|---|---:|---:|---:|---:|---:|")
    for row in rows:
        print("| " + " | ".join(value or "—" for value in row.values()) + " |")


def compare(value, target, places):
    assert round(float(value), places) == target, (float(value), target)


def check_andrews(rows):
    assert date(1869, 6, 17).weekday() == 3
    assert (date(1869, 6, 17) - date(1869, 6, 14)).days == 3
    air_ref = (Q("0.3124") + Q("0.3122")) / 2
    co2_ref = (Q("0.3096") + Q("0.3094")) / 2
    air_volume = Q("0.006757")
    co2_volume = Q("0.004211")
    air_pr = air_ref * Q("1.0394") / air_volume
    corrected_pr = air_pr - Q(178, 760)
    co2_ratio = co2_ref * Q("1.0489") / co2_volume
    ordinate = 17_000 * co2_volume / co2_ref
    for number, target, places in [
        (air_pr, 48.03975, 5),
        (corrected_pr, 47.80554, 5),
        (co2_ratio, 77.09203, 5),
        (ordinate, 231.3, 1),
    ]:
        compare(number, target, places)
    print(f"Air ratio {float(air_pr):.8f}; corrected {float(corrected_pr):.8f}; "
          f"CO2 inverse volume ratio {float(co2_ratio):.8f}; ordinate {float(ordinate):.8f}")

    air_reading = Q("0.05") * Q("0.00002477")
    co2_reading = Q("0.05") * Q("0.00003376")
    volume_sensitivity = air_pr * air_reading / (air_volume - air_reading)
    reference_sensitivity = air_pr * Q("0.0001") / air_ref
    compare(air_reading * 10**6, 1.24, 2)
    compare(co2_reading * 10**6, 1.69, 2)
    compare(volume_sensitivity, 0.0088, 4)
    compare(reference_sensitivity, 0.0154, 4)
    assert Q(rows[0]["delta_inverse"]) == Q("47.50")
    assert Q(rows[0]["epsilon_inverse"]) == Q("76.16")
    expected_counts = {"I": 14, "II": 7, "III": 19, "IV": 8, "V": 13, "VI": 6, "Appendix": 16}
    assert Counter(row["table"] for row in rows) == expected_counts
    series_i = {Q(row["delta_inverse"]): Q(row["l"]) for row in rows if row["table"] == "I"}
    assert series_i[Q("48.89")] == Q("220.3")
    assert series_i[Q("49.15")] == Q("92.7")
    series_iii = {Q(row["delta_inverse"]): row for row in rows if row["table"] == "III"}
    start, end = series_iii[Q("73.83")], series_iii[Q("75.40")]
    assert (Q(start["l"]), Q(end["l"])) == (Q("108.7"), Q("60.9"))
    assert (Q(start["co2_C"]), Q(end["co2_C"])) == (Q("31.08"), Q("31.06"))
    compare(100 * (Q(start["l"]) - Q(end["l"])) / Q(start["l"]), 44, 0)
    fahrenheit = Q("30.92") * Q(9, 5) + 32
    compare(fahrenheit, 87.656, 3)
    compare(fahrenheit, 87.7, 1)
    flags = []
    for row in rows:
        if row["l"]:
            reduced = 17000 * (1 + Q(".0037") * Q(row["co2_C"])) / Q(row["epsilon_inverse"])
            if abs(reduced - Q(row["l"])) > Q("0.1"):
                flags.append((row["table"], row["delta_inverse"]))
    assert flags == [("I", "48.89"), ("I", "49.00")], flags
    print(f"{len(rows)} original rows; roundoff checks retain two printed ordinate discrepancies")


def check_mendeleev():
    meniscus = pi * 0.1942**2 * 0.143 / 3
    assert Q("21.43") - Q("11.46") == Q("9.97")
    raw = 1.8493 + 9.97 * 0.01183 + meniscus
    reduced = raw * (1 + .0000277 * (130.8 - 15.2)) * (1 + 1.74 * .00004)
    rho_1 = (1.6364 - .0011) / 2.6873
    rho_2 = (1.0813 - .0156) / 1.7523
    for number, target, places in [
        (meniscus, .00565, 5),
        (raw, 1.9729, 4),
        (reduced, 1.9793, 4),
        (rho_1, .60853, 5),
        (rho_2, .60817, 5),
        (rho_1 - rho_2, .00036, 5),
    ]:
        compare(number, target, places)
    print(f"Water {raw:.7f} -> {reduced:.7f} cm3; ether {rho_1:.7f} and {rho_2:.7f} g/cm3")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true", help="print the manuscript table")
    args = parser.parse_args()
    observations = read_rows()
    if args.table:
        print_table(observations)
    else:
        check_andrews(observations)
        check_mendeleev()
        print("PASS")
