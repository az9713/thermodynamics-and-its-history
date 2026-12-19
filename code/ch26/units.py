"""Check Chapter 26 reference units, amounts, equation blocks and joins."""

from datetime import date, timedelta
from fractions import Fraction as F
from pathlib import Path
import re


FRAME = Path(__file__).resolve().parents[2] / "ch26" / "CH26-FRAME.md"


def check_units():
    pascals_per_atmosphere = 101325
    pascals_per_mm_hg = F("133.322")
    cubic_metres_per_litre = F(1, 1000)
    cubic_metres_per_cc = F(1, 1_000_000)
    standard_gravity = F("9.80665")

    assert cubic_metres_per_litre / cubic_metres_per_cc == 1000
    assert abs(760 * pascals_per_mm_hg - pascals_per_atmosphere) < F("0.3")
    assert F("30.92") + F("273.15") == F("304.07")
    assert round(float(F("30.92") * F(9, 5) + 32), 1) == 87.7

    # Energy per degree and per kilomole becomes energy per degree and per mole.
    physics_society_r = 62 * 1000 * pascals_per_mm_hg * cubic_metres_per_litre / 1000
    nature_r = 845 * standard_gravity / 1000
    assert round(float(physics_society_r), 3) == 8.266
    assert round(float(nature_r), 3) == 8.287

    # The critical model's dimensionless compressibility factor.
    v_c_over_b = F(3)
    p_c_b_squared_over_a = F(1, 27)
    critical_coefficient = F(8, 27)  # R T_c b / a
    assert p_c_b_squared_over_a * v_c_over_b / critical_coefficient == F(3, 8)

    assert date(1874, 9, 12) + timedelta(days=12) == date(1874, 9, 24)
    assert date(1874, 9, 17) + timedelta(days=12) == date(1874, 9, 29)


def check_frame():
    text = FRAME.read_text(encoding="utf-8")
    ranges = re.findall(r"^\| 26\.(\d) \| \(26\.(\d+)\)–\(26\.(\d+)\)", text, re.M)
    assert [tuple(map(int, row)) for row in ranges] == [
        (episode, 60 * (episode - 1) + 1, 60 * episode)
        for episode in range(1, 9)
    ]
    heads = re.findall(r"^\[\^260-(\d+)\]:", text, re.M)
    assert heads == ["1", "2", "3", "4"]
    pairs = re.findall(r"^\| (\d+\.\d) \| (\d+\.\d) \|", text, re.M)
    chain = ["25.8", *(f"26.{episode}" for episode in range(1, 9)), "27.1"]
    assert pairs == list(zip(chain, chain[1:]))
    assert not any(ord(character) < 32 and character != "\n" for character in text)


if __name__ == "__main__":
    check_units()
    check_frame()
    print("Reference units, calendar, eight equation ranges, and nine joins: PASS")
