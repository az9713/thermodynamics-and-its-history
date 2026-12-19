"""Check section 25.6 dates and numerical comparisons without rounding inputs."""

from datetime import date
from fractions import Fraction as F


def relative_difference(found, predicted):
    return (F(found) - F(predicted)) / F(predicted)


def main():
    observed = date(1875, 8, 27)
    entered = date(1875, 8, 30)
    opened = date(1875, 9, 20)
    assert (observed.weekday(), entered.weekday(), opened.weekday()) == (4, 0, 0)
    assert (entered - observed).days == 3 and (opened - entered).days == 21
    may = date(1876, 5, 1)
    september = date(1876, 9, 18)
    assert (september - may).days == 140 == 31 + 30 + 31 + 31 + 17
    may_density = F("4.7")
    september_density = (F("5.90") + F("5.97")) / 2
    assert 64 / may_density == F(640, 47)
    assert relative_difference(may_density, "4.8") == F(-1, 48)
    assert relative_difference(may_density, "6.0") == F(-13, 60)
    assert relative_difference(may_density, "5.9") == F(-12, 59)
    assert relative_difference(september_density, "6.0") == F(-13, 1200)
    assert relative_difference(september_density, "5.9") == F(7, 1180)
    assert -relative_difference(may_density, september_density) == F(247, 1187)
    assert september_density == F("5.935")
    assert F("5.97") - F("5.90") == F(".07")
    assert F("5.97") - september_density == F(".035")
    assert F("5.956") - september_density == F(".021")
    assert 580 / september_density == F(116000, 1187)
    assert F(580, 64) == F("9.0625")
    values = list(map(F, "30.14 30.16 30.14 30.15 30.16 30.16".split()))
    assert sum(values) == F("180.91")
    assert f"{float(sum(values) / len(values)):.2f}" == "30.15"
    assert max(values) - min(values) == F(".02")
    print("Section 25.6 calendar, density, and melting-point comparisons PASS")


if __name__ == "__main__":
    main()
