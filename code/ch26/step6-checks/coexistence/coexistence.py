"""Checks of Andrews's numbers and Maxwell's construction."""

from collections import Counter
from csv import DictReader
from datetime import date
from fractions import Fraction as Q
from pathlib import Path

import sympy as sp


air_reference = Q('0.3123')
air_compressed = Q('0.006757')
co2_reference = Q('0.3095')
co2_compressed = Q('0.004211')
raw_air_pressure = air_reference * Q('1.0394') / air_compressed
corrected_pressure = raw_air_pressure - Q(178, 760)
co2_inverse_volume_fraction = co2_reference * Q('1.0489') / co2_compressed
co2_graph_length = 17000 * co2_compressed / co2_reference
for title, result, printed, digits in (
    ('Air proxy raw', raw_air_pressure, 48.04, 2),
    ('Air proxy corrected', corrected_pressure, 47.81, 2),
    ('CO2 inverse ratio', co2_inverse_volume_fraction, 77.09, 2),
    ('CO2 ordinate', co2_graph_length, 231.3, 1),
):
    print(f"{title}: {float(result):.8f}; printed {printed}")
    assert round(float(result), digits) == printed

data_file = Path(__file__).with_name('andrews1869.csv')
with data_file.open(newline='', encoding='utf-8') as file:
    data = list(DictReader(file))
assert Counter(row['table'] for row in data) == {
    'I': 14, 'II': 7, 'III': 19, 'IV': 8, 'V': 13, 'VI': 6, 'Appendix': 16,
}
flag_count = 0
for line, row in enumerate(data, start=2):
    if not row['l']:
        continue
    expected = 17000 * (1+Q('0.0037')*Q(row['co2_C'])) / Q(row['epsilon_inverse'])
    discrepancy = Q(row['l']) - expected
    if abs(discrepancy) > Q('0.1'):
        flag_count += 1
        print(f"FLAG CSV line {line} table {row['table']}: "
              f"printed l {row['l']}, computed {float(expected):.5f}, "
              f"printed minus computed {float(discrepancy):+.5f}")
print(f'{len(data)} isotherm rows, {flag_count} values differ by >0.1 from reduction')

# Use reduced variables, with both areas determined by one antiderivative.
v = sp.symbols('v', positive=True)
temperature = sp.Rational(9, 10)
pressure = 8*temperature/(3*v-1)-3/v**2
primitive = 8*temperature*sp.log(3*v-1)/3+3/v
assert sp.simplify(sp.diff(primitive, v)-pressure) == 0
liquid, vapour, pressure_s = sp.symbols('v_l v_g p_s', positive=True)
v_l, v_g, p_s = sp.nsolve(
    (
        pressure.subs(v, liquid)-pressure_s,
        pressure.subs(v, vapour)-pressure_s,
        primitive.subs(v, vapour)-primitive.subs(v, liquid)-pressure_s*(vapour-liquid),
    ),
    (liquid, vapour, pressure_s), (0.60, 2.35, 0.647), prec=40,
)
v_middle = sp.nsolve(pressure-p_s, v, 1.1, prec=40)
assert v_l < v_middle < v_g
slope = sp.diff(pressure, v)
assert slope.subs(v, v_l) < 0
assert slope.subs(v, v_middle) > 0
assert slope.subs(v, v_g) < 0
left_area = p_s*(v_middle-v_l)-primitive.subs(v, v_middle)+primitive.subs(v, v_l)
right_area = primitive.subs(v, v_g)-primitive.subs(v, v_middle)-p_s*(v_g-v_middle)
assert left_area > 0 and right_area > 0 and abs(left_area-right_area) < sp.Float('1e-30')
print(f"Reduced T=0.9: v_l={v_l:.8f}, v_mid={v_middle:.8f}, v_g={v_g:.8f}, "
      f"p_s={p_s:.8f}, equal areas={left_area:.8f}")

for day, weekday in (
    (date(1869, 6, 14), 'Monday'),
    (date(1869, 6, 17), 'Thursday'),
    (date(1870, 8, 4), 'Thursday'),
    (date(1871, 8, 3), 'Thursday'),
    (date(1871, 11, 29), 'Wednesday'),
    (date(1875, 2, 18), 'Thursday'),
    (date(1875, 3, 4), 'Thursday'),
    (date(1875, 3, 11), 'Thursday'),
):
    assert day.strftime('%A') == weekday
    print(day, weekday)

print('PASS')
