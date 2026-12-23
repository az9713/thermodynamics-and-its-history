"""Every number of section 26.1: Andrews's reduction and errors, the closed tube, Mendeleev.

Reads the transcription of Andrews's tables; writes no file. `--table` prints the manuscript table.
The carbonic-acid saturation values are from the NIST Chemistry WebBook, fluid C124389
(equation of state of Span and Wagner, 1996), https://webbook.nist.gov/cgi/fluid.cgi?ID=C124389
"""

import argparse
from collections import Counter
from csv import DictReader
from datetime import date
from fractions import Fraction as Q
from math import exp, log, pi
from pathlib import Path


CSV = Path(__file__).with_name("step6-checks") / "coexistence" / "andrews1869.csv"

# Misreadings in the transcription file, checked against the page images of 1869.
# (table, row index within table, column): (value in the file, value in the print)
CORRECTIONS = {
    ("I", 1, "delta_inverse"): ("48.75", "48.76"),     # p. 581
    ("I", 2, "epsilon_inverse"): ("80.96", "80.90"),   # p. 581
    ("II", 0, "delta_inverse"): ("48.76", "46.70"),    # p. 582
    ("II", 0, "epsilon_inverse"): ("67.25", "67.26"),  # p. 582
    ("V", 0, "delta_inverse"): ("56.90", "56.80"),     # p. 585
}

TC, PC, RHOC = 30.9782, 72.808, 467.600  # NIST: deg C, atm, kg/m3
# temperature deg C: (saturation pressure atm, liquid density, vapor density)
SAT = {0: (34.3957, 927.432, 97.6473), 5.45: (39.6287, 893.047, 116.307),
       11.45: (46.0524, 850.151, 141.965), 13.09: (47.9373, 837.183, 150.230),
       16.92: (52.5695, 804.017, 172.411), 21.46: (58.5055, 757.138, 206.263),
       22.22: (59.5496, 748.111, 213.111), 25.39: (64.0727, 704.452, 247.652),
       28.30: (68.4843, 648.146, 295.343), 30: (71.1936, 593.313, 345.102)}
# Rows that bracket the temperature at which a filling leaves the tube:
# (temperature, liquid density, vapor density)
NEAR = [(24.20, 722.220, 233.322), (24.25, 721.512, 233.886), (25.55, 701.898, 249.742),
        (25.60, 701.090, 250.404), (29.50, 613.268, 326.630), (29.55, 611.484, 328.266),
        (29.60, 609.660, 329.941), (29.65, 607.795, 331.657), (30.50, 565.293, 371.725),
        (30.55, 561.612, 375.289), (30.60, 557.658, 379.138), (30.920, 516.482, 420.652),
        (30.922, 515.959, 421.194), (30.926, 514.876, 422.318), (30.928, 514.315, 422.900)]


def read_rows():
    with CSV.open(encoding="utf-8", newline="") as handle:
        rows = list(DictReader(handle))
    seen = Counter()
    for row in rows:
        index = seen[row["table"]]
        seen[row["table"]] += 1
        for (table, at, column), (old, new) in CORRECTIONS.items():
            if (table, at) == (row["table"], index):
                assert row[column] in (old, new), (table, at, column, row[column])
                row[column] = new
    return rows


def print_table(rows):
    print("| Series | $1/\\delta$ | Air °C | $1/\\epsilon$ | CO₂ °C | $l$ |")
    print("|---|---:|---:|---:|---:|---:|")
    for row in rows:
        print("| " + " | ".join(value or "—" for value in row.values()) + " |")


def compare(value, target, places):
    assert round(float(value), places) == target, (float(value), target)


def check_reduction(rows):
    assert date(1869, 6, 17).weekday() == 3
    air_ref = (Q("0.3124") + Q("0.3122")) / 2
    co2_ref = (Q("0.3096") + Q("0.3094")) / 2
    air_volume, co2_volume = Q("0.006757"), Q("0.004211")
    r_air = air_ref * Q("1.0394") / air_volume
    r = r_air - Q(178, 760)
    co2_ratio = co2_ref * Q("1.0489") / co2_volume
    ordinate = 17_000 * co2_volume / co2_ref
    compare(r_air, 48.03975, 5)
    compare(r, 47.80554, 5)
    compare(co2_ratio, 77.09203, 5)
    compare(ordinate, 231.3, 1)
    compare(1 + Q("0.00366") * Q("10.76"), 1.0394, 4)
    compare(1 + Q("0.0037") * Q("13.22"), 1.0489, 4)
    print(f"worked example: air {float(r_air):.5f}, corrected {float(r):.5f}, "
          f"CO2 {float(co2_ratio):.5f}, l {float(ordinate):.3f}")

    # Contributions to 1/delta
    air_reading = Q("0.05") * Q("0.00002477")
    co2_reading = Q("0.05") * Q("0.00003376")
    reading = r_air * air_reading / (air_volume - air_reading)
    reference = r_air * Q("0.0001") / air_ref
    thousandth = r_air / 1000
    temperature = r_air * Q("0.00366") / Q("1.0394") * Q("0.1")
    alpha = r_air * Q("0.000005") * Q("10.76") / (1 + Q("0.00366") * Q("10.76"))
    mercury = Q("0.05") / 760
    capillary = Q(7, 760)
    for number, target, places in [(air_reading * 10**6, 1.24, 2), (co2_reading * 10**6, 1.69, 2),
                                   (reading, 0.0088, 4), (reference, 0.0154, 4),
                                   (thousandth, 0.048, 3), (temperature, 0.0169, 4),
                                   (alpha, 0.0025, 4), (mercury, 0.000066, 6),
                                   (capillary, 0.0092, 4)]:
        compare(number, target, places)
    print(f"contributions: reading {float(reading):.4f}, reference {float(reference):.4f}, "
          f"1/1000 {float(thousandth):.4f}, 0.1 K {float(temperature):.4f}, "
          f"alpha {float(alpha):.4f}, mercury {float(mercury):.6f}, capillary {float(capillary):.4f}")

    # finite-difference test of the four derivatives
    def f(cap=0.3123, height=752.0, alpha_=0.00366, t=10.76, t0=8.0, vol=0.006757, dh=178.0):
        return cap * height * (1 + alpha_ * t) / (760 * vol * (1 + alpha_ * t0)) - dh / 760

    base = dict(cap=0.3123, height=752.0, alpha_=0.00366, t=10.76, t0=8.0, vol=0.006757, dh=178.0)
    a = f() + 178 / 760
    exact = dict(vol=-a / base["vol"], cap=a / base["cap"], t=a * 0.00366 / (1 + 0.00366 * 10.76),
                 dh=-1 / 760, alpha_=a * (10.76 / (1 + 0.00366 * 10.76) - 8 / (1 + 0.00366 * 8)))
    for name, value in exact.items():
        h = base[name] * 1e-6
        numeric = (f(**{name: base[name] + h}) - f(**{name: base[name] - h})) / (2 * h)
        assert abs(numeric - value) < 1e-5 * abs(value), (name, numeric, value)


def check_tables(rows):
    counts = {"I": 14, "II": 7, "III": 19, "IV": 8, "V": 13, "VI": 6, "Appendix": 16}
    assert Counter(row["table"] for row in rows) == counts and len(rows) == 83
    assert sum(bool(row["l"]) for row in rows) == 67
    flags = []
    for row in rows:
        if row["l"]:
            value = 17000 * (1 + Q("0.0037") * Q(row["co2_C"])) / Q(row["epsilon_inverse"])
            if abs(value - Q(row["l"])) > Q("0.1"):
                flags.append((row["table"], row["delta_inverse"], round(float(value), 2), row["l"]))
    assert flags == [("I", "49.00", 168.3, "168.2")], flags
    compare(17000 * (1 + 0.0037 * 13.09) / 80.90, 220.31, 2)
    compare(17000 * (1 + 0.0037 * 13.09) / 80.96, 220.15, 2)
    print("ordinates: one of 67 differs by more than 0.1:", flags)

    temps = [Q(row["co2_C"]) for row in rows if row["table"] == "III"]
    assert (min(temps), max(temps)) == (Q("31.03"), Q("31.22"))
    fahrenheit = Q("30.92") * Q(9, 5) + 32
    compare(fahrenheit, 87.656, 3)
    compare((88 - 32) * Q(5, 9), 31.11, 2)
    compare(100 * (Q("108.7") - Q("60.9")) / Q("108.7"), 44, 0)

    smallest = {}
    for table in ("I", "II", "III", "IV", "V", "VI"):
        data = [(float(row["delta_inverse"]), float(row["l"])) for row in rows
                if row["table"] == table]
        smallest[table] = min((p2 - p1) / log(l1 / l2) for (p1, l1), (p2, l2) in zip(data, data[1:]))
    expected = {"I": 0.23, "II": 0.57, "III": 2.71, "IV": 4.67, "V": 12.2, "VI": 35.0}
    for table, target in expected.items():
        compare(smallest[table], target, 2 if target < 10 else 1)
    compare((75.40 - 73.83) / log(108.7 / 60.9), 2.71, 2)
    compare(73.83 / (75.40 - 73.83), 47, 0)
    print("smallest secant -dp/dln l:", {k: round(v, 3) for k, v in smallest.items()})


def check_trace_air():
    l_liq, l_start, p_start, eps_inverse = 37.8, 220.3, 48.89, 80.90
    table = {168.2: (0.715, 49.00, 48.95, 48.92), 125.5: (0.481, 49.08, 49.06, 48.98),
             92.7: (0.301, 49.15, 49.27, 49.08), 66.3: (0.156, 49.28, 49.76, 49.33),
             52.0: (0.078, 49.45, 50.81, 49.85), 46.3: (0.047, 49.63, 52.20, 50.55)}
    for l, (x_print, _, p500, p1000) in table.items():
        x = (l - l_liq) / (l_start - l_liq)
        rise = lambda y: y * eps_inverse * (1 / x - 1)
        compare(x, x_print, 3)
        computed = (round(p_start + rise(1 / 500), 2), round(p_start + rise(1 / 1000), 2))
        assert computed == (p500, p1000), (l, computed)
        print(f"trace of air: l {l}: x {x:.3f}, y=1/500 {computed[0]:.2f}, y=1/1000 {computed[1]:.2f}")
    compare(eps_inverse / 500, 0.162, 3)
    compare((52.20 - 48.89) / (49.63 - 48.89), 4.5, 1)
    for x, targets in [(0.715, (0.06, 0.03)), (0.301, (0.38, 0.19))]:
        assert tuple(round(eps_inverse * y * (1 / x - 1), 2) for y in (1 / 500, 1 / 1000)) == targets


def check_air_gauge():
    assert round(1 - 0.25 / 20, 4) == 0.9875
    z_low_end = 1 - (0.25 / 20) * (31.67 - 1) / 19  # fall continues at the mean rate from 1 to 20 atm
    z_high_end = 1 - 0.25 / 20               # no further fall after 20 atm
    compare(z_low_end, 0.980, 3)
    pv = {31.67: 26968, 45.92: 26908, 59.53: 26791, 73.03: 26789, 84.21: 26778,
          94.94: 26792, 110.82: 26840}
    ratios = [value / pv[31.67] for p, value in pv.items() if p > 31.67]
    compare(max(ratios), 0.998, 3)
    compare(min(ratios), 0.993, 3)
    low, high = z_low_end * min(ratios), z_high_end * max(ratios)
    compare(low, 0.973, 3)
    compare(high, 0.985, 3)
    compare(75 * low, 73.0, 1)
    compare(75 * high, 73.9, 1)
    compare(107 / 106, 1.009, 3)
    print(f"air gauge: Z from {low:.4f} to {high:.4f}; 75 atm means {75*low:.2f} to {75*high:.2f}")

    # this book's test: equation-of-state saturation pressure over the air-gauge reading
    readings = {("1869", 13.09): 48.89, ("1869", 21.46): 60.05, ("1875", 0): 35.04,
                ("1875", 5.45): 40.44, ("1875", 11.45): 47.04, ("1875", 16.92): 53.77,
                ("1875", 22.22): 61.13, ("1875", 25.39): 65.78, ("1875", 28.30): 70.39}
    ratio = {key: SAT[key[1]][0] / reading for key, reading in readings.items()}
    for key, value in ratio.items():
        print(f"  {key[0]} {key[1]:>5} C: reading {readings[key]:.2f}, saturation "
              f"{SAT[key[1]][0]:.2f}, ratio {value:.4f}")
    assert round(min(ratio.values()), 3) == 0.973 and round(max(ratio.values()), 3) == 0.982
    assert all(low - 0.0005 < value < high for value in ratio.values())

    # Andrews's 1875 pressures, ln p linear in 1/T, at the temperatures of 1869
    def interpolate(t, t1, p1, t2, p2):
        u, u1, u2 = (1 / (x + 273.15) for x in (t, t1, t2))
        return exp(log(p1) + (log(p2) - log(p1)) * (u - u1) / (u2 - u1))

    compare(interpolate(13.09, 11.45, 47.04, 16.92, 53.77), 48.99, 2)
    compare(interpolate(21.46, 16.92, 53.77, 22.22, 61.13), 60.03, 2)


def phi(mean, liquid, vapor):
    return (mean - vapor) / (liquid - vapor)


def leaving_temperature(mean):
    column = 1 if mean > RHOC else 2
    rows = [(t, row[1], row[2]) for t, row in SAT.items()] + NEAR
    rows = sorted(rows) + [(TC, RHOC, RHOC)]
    for a, b in zip(rows, rows[1:]):
        if (a[column] - mean) * (b[column] - mean) <= 0:
            assert b[0] - a[0] < 0.11, (mean, a, b)
            return a[0] + (b[0] - a[0]) * (mean - a[column]) / (b[column] - a[column])
    raise ValueError(mean)


def check_closed_tube():
    lower = {}
    for part in (0.1, 0.2, 0.3, 0.5):
        lower[part] = [TC - leaving_temperature(RHOC * (1 + s * part)) for s in (1, -1)]
        print(f"filling {part:.0%} off the critical density: lower by {lower[part][0]:.3f} K "
              f"(denser), {lower[part][1]:.3f} K (lighter)")
    for part, (dense, light), places in [(0.1, (0.05, 0.06), 2), (0.2, (0.42, 0.45), 2),
                                         (0.3, (1.33, 1.46), 2), (0.5, (5.4, 6.7), 1)]:
        compare(lower[part][0], dense, places)
        compare(lower[part][1], light, places)
    # "never too high": every filling leaves at or below TC, and phi tends to 0 or 1
    assert all(value > 0 for pair in lower.values() for value in pair)
    values = sorted(SAT.values(), key=lambda row: -row[1])
    assert all(a[1] > b[1] and a[2] < b[2] for a, b in zip(values, values[1:]))
    # half filled: (liquid + vapor)/2 approaches the critical density
    drift = [((SAT[t][1] + SAT[t][2]) / 2 - RHOC) / (SAT[t][1] - SAT[t][2]) for t in (0, 21.46, 30)]
    assert drift[0] > drift[1] > drift[2] > 0
    print("half-filling drift at 0, 21.46, 30 C:", [round(d, 4) for d in drift])
    compare(phi(RHOC, SAT[30][1], SAT[30][2]), 0.494, 3)

    # Thilorier 1835: volumes 20 to 29 between 0 and 30 C; two thirds full fills the tube
    compare(SAT[0][1] / SAT[30][1], 1.56, 2)
    compare(29 / 20, 1.45, 2)
    mean = SAT[0][1] * 2 / 3 + SAT[0][2] / 3
    compare(mean, 650.8, 1)
    assert SAT[30][1] < mean < SAT[25.39][1]
    assert SAT[28.30][1] < mean  # full before 28.3 C
    assert mean < SAT[25.39][1]
    compare(TC - 30.92, 0.06, 2)
    compare(304.18 - 273.15, 31.03, 2)
    compare(31.03 - 30.92, 0.11, 2)
    compare(31.35 - 30.92, 0.43, 2)


def check_forerunners():
    for reaumur, celsius in [(160, 200), (150, 187.5), (207, 258.75), (220, 275)]:
        assert reaumur * Q(5, 4) == Q(str(celsius))
    compare((369.5 - 32) * Q(5, 9), 187.5, 1)
    compare((90 - 32) * Q(5, 9), 32.2, 1)
    compare((86 - 32) * Q(5, 9), 30.0, 1)
    assert 1869 - 1845 == 24
    assert (200 - 187.5, 500 * 0.76) == (12.5, 380)
    assert sum(p > 46 for p in (35.04, 40.44, 47.04, 48.89, 53.77, 60.05, 61.13, 65.78, 70.39)) == 7


def check_mendeleev():
    meniscus = pi * 0.1942**2 * 0.143 / 3
    assert Q("21.43") - Q("11.46") == Q("9.97")
    raw = 1.8493 + 9.97 * 0.01183 + meniscus
    reduced = raw * (1 + .0000277 * (130.8 - 15.2)) * (1 + 1.74 * .00004)
    rho_1 = (1.6364 - .0011) / 2.6873
    rho_2 = (1.0813 - .0156) / 1.7523
    for number, target, places in [(meniscus, .00564759, 8), (raw, 1.97289269, 8),
                                   (reduced, 1.9793, 4), (rho_1, .60853, 5),
                                   (rho_2, .60817, 5), (rho_1 - rho_2, .00036, 5)]:
        compare(number, target, places)
    compare(2.74 - 1, 1.74, 2)
    print(f"water {raw:.8f} -> {reduced:.7f} cm3; ether {rho_1:.7f} and {rho_2:.7f} g/cm3")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true", help="print the manuscript table")
    args = parser.parse_args()
    observations = read_rows()
    if args.table:
        print_table(observations)
    else:
        check_reduction(observations)
        check_tables(observations)
        check_trace_air()
        check_air_gauge()
        check_closed_tube()
        check_forerunners()
        check_mendeleev()
        print("PASS")
