"""Bracket the three branches and saturation pressure at reduced T = 0.9."""

import math


TEMPERATURE = 0.9


def pressure(volume):
    return 8 * TEMPERATURE / (3 * volume - 1) - 3 / volume**2


def pressure_slope(volume):
    return -24 * TEMPERATURE / (3 * volume - 1)**2 + 6 / volume**3


def primitive(volume):
    return (8 * TEMPERATURE / 3) * math.log(3 * volume - 1) + 3 / volume


def bisect(function, left, right):
    low_value, high_value = function(left), function(right)
    assert low_value * high_value < 0
    for _ in range(60):
        middle = (left + right) / 2
        if middle in (left, right):
            return middle
        value = function(middle)
        if value == 0:
            return middle
        if value * low_value > 0:
            left, low_value = middle, value
        else:
            right = middle
    return (left + right) / 2


def main():
    small_turn = bisect(pressure_slope, 0.4, 1)
    large_turn = bisect(pressure_slope, 1, 3)
    assert [round(value, 8) for value in (small_turn, pressure(small_turn), large_turn, pressure(large_turn))] == [
        0.71859719, 0.41984347, 1.52850496, 0.72401320
    ]

    def roots(level):
        def residual(volume):
            return pressure(volume) - level

        return (
            bisect(residual, 0.4, small_turn),
            bisect(residual, small_turn, large_turn),
            bisect(residual, large_turn, 5),
        )

    def signed_area(level):
        liquid, _, gas = roots(level)
        return (primitive(gas) - primitive(liquid)) - level * (gas - liquid)

    assert round(signed_area(0.64), 8) == 0.01240233
    assert round(signed_area(0.65), 8) == -0.00520474
    saturated = bisect(signed_area, 0.64, 0.65)
    liquid, middle, gas = roots(saturated)
    assert [round(value, 8) for value in (saturated, liquid, middle, gas)] == [
        0.64699835, 0.60340190, 1.09052663, 2.34884238
    ]
    assert pressure_slope(liquid) < 0 < pressure_slope(middle)
    assert pressure_slope(gas) < 0
    lower_lobe = saturated * (middle - liquid) - (primitive(middle) - primitive(liquid))
    upper_lobe = (primitive(gas) - primitive(middle)) - saturated * (gas - middle)
    assert abs(lower_lobe - upper_lobe) < 1e-13
    assert round(lower_lobe, 8) == 0.06175265
    print("Chapter 26.7 pressure bracket, stable branches and equal areas: PASS")


if __name__ == "__main__":
    main()
