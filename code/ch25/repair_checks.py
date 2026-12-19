"""Recheck the Chapter 25 review repairs against the assembled manuscript."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
from statistics import mean, variance
import re


CHAPTER = Path(__file__).resolve().parents[2] / "ch25"


def prefixes(value, places):
    """Return a decimal prefix, without rounding to the last place."""
    units, decimals = divmod(int(value * 10**places), 10**places)
    return f"{units}.{decimals:0{places}d}"


def scatter(readings):
    values = [F(reading) for reading in readings.split()]
    sample_variance = variance(values)
    return mean(values), sample_variance, sample_variance / len(values)


def bounds(value, half_step):
    return F(value) - F(half_step), F(value) + F(half_step)


def quotient_bounds(numerator, denominator):
    return numerator[0] / denominator[1], numerator[1] / denominator[0]


def sulfate_bounds(oxide, sulfate, sulfate_half_step, scale, offset=0):
    low_oxide, high_oxide = bounds(oxide, ".00005")
    low_sulfate, high_sulfate = bounds(sulfate, sulfate_half_step)
    return (
        scale * low_oxide / (high_sulfate - low_oxide) - offset,
        scale * high_oxide / (low_sulfate - high_oxide) - offset,
    )


def check_outward(interval, low, high, step):
    first, last = interval
    assert F(low) <= first < F(low) + F(step)
    assert F(high) - F(step) < last <= F(high)


def check_tables(manuscript):
    for episode in (2, 4, 5):
        draft = (CHAPTER / f"ep25{episode}.md").read_text(encoding="utf-8")
        section = re.split(rf"^## 25\.{episode}\b.*$", manuscript, maxsplit=1, flags=re.M)[1]
        section = re.split(r"^## 25\.\d+\b", section, maxsplit=1, flags=re.M)[0]
        draft_rows = [line for line in draft.splitlines() if line.startswith("|")]
        final_rows = [line for line in section.splitlines() if line.startswith("|")]
        assert draft_rows == final_rows, episode


def main():
    manuscript = (CHAPTER / "chapter25.md").read_text(encoding="utf-8")
    check_tables(manuscript)

    expected_prefixes = {
        F("75.6") / F("7.42"): "10.1886",
        F(136, 39): "3.4871",
        F(72, 13): "5.5384",
        F(104, 22): "4.7272",
        F("150.5") / 78: "1.9294",
    }
    for value, prefix in expected_prefixes.items():
        assert prefixes(value, 4) == prefix
        assert prefix + r"\ldots" in manuscript or prefix + "…" in manuscript
    assert f"{float(F(3780, 371)):.4f}" == "10.1887"

    # Rounded spectral positions bound their separation, not the calibration.
    low_417, high_417 = bounds(417, ".5")
    low_404, high_404 = bounds(404, ".5")
    assert (low_417 - high_404, high_417 - low_404) == (12, 14)

    indium = quotient_bounds(bounds("113.4", ".15"), bounds("7.42", ".005"))
    assert [prefixes(value, 6) for value in indium] == ["15.252525", "15.313553"]
    water_mass = quotient_bounds(bounds(64, ".5"), bounds("4.7", ".05"))
    assert [f"{float(value):.4f}" for value in water_mass] == ["13.3684", "13.8710"]

    repeats = (
        ("5.90 5.97", "5.935", "0.04950", "0.03500"),
        ("30.14 30.16 30.14 30.15 30.16 30.16", F(18091, 600), "0.00983", "0.00401"),
        ("127.62 127.66", "127.64", "0.02828", "0.02000"),
        ("44.91 45.12", "45.015", "0.14849", "0.10500"),
        ("72.31 72.41 72.27 72.29", "72.32", "0.06218", "0.03109"),
    )
    for readings, expected_mean, expected_sd, expected_se in repeats:
        center, sample_variance, mean_variance = scatter(readings)
        assert center == F(expected_mean)
        assert f"{float(sample_variance)**.5:.5f}" == expected_sd
        assert f"{float(mean_variance)**.5:.5f}" == expected_se
    assert scatter(repeats[-1][0])[1] * 3 == F(".0116")

    samples = (
        (".3298", ".5791", ".00005", 80, 0, "105.7738", "105.8909"),
        (".5293", "1.451", ".0005", 120, 24, "44.8641", "44.9595"),
        (".4479", "1.2255", ".00005", 120, 24, "45.1037", "45.1370"),
    )
    for oxide, sulfate, half_step, scale, offset, low, high in samples:
        interval = sulfate_bounds(oxide, sulfate, half_step, scale, offset)
        check_outward(interval, low, high, ".0001")

    fractions = [
        (1 / observed - 1 / ytterbia) / (1 / scandia - 1 / ytterbia)
        for observed, ytterbia, scandia in product(
            bounds("105.83", ".005"), bounds(132, ".5"), bounds("45.94", ".005")
        )
    ]
    check_outward((min(fractions), max(fractions)), "0.13018", "0.13381", ".00001")

    for measured_ge in bounds("70.38", ".005"):
        assert 100 - measured_ge in bounds("29.62", ".005")
    assert F("70.38") - round(100 * F("72.32") / F("104.24"), 2) == 1
    print("Chapter 25 final tables, decimal prefixes, rounding bounds and repeatability: PASS")


if __name__ == "__main__":
    main()
