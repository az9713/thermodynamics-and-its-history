"""Checks on Clausius 1870, van der Waals 1873, and Maxwell 1874."""

from datetime import date
from fractions import Fraction as Q

import sympy as sp


def show(label, printed, computed):
    print(f"{label}: printed {printed}, computed {float(computed):.9g}, "
          f"difference {float(computed) - float(printed):+.5g}")


time, mass = sp.symbols("t m", positive=True)
x = sp.Function("x")(time)
force = mass * sp.diff(x, time, 2)
assert sp.simplify(
    mass * sp.diff(x, time) ** 2 / 2
    + force * x / 2
    - mass * sp.diff(x ** 2, time, 2) / 4
) == 0
x_1, x_2, radial_force, separation = sp.symbols("x_1 x_2 phi r")
assert sp.simplify(
    radial_force * (x_2 - x_1) / separation * x_1
    + radial_force * (x_1 - x_2) / separation * x_2
    + radial_force * (x_2 - x_1) ** 2 / separation
) == 0

a, b, v, thermal = sp.symbols("a b v C", positive=True)
pressure = thermal / (v - b) - a / v ** 2
critical = {v: 3*b, thermal: 8*a/(27*b)}
assert sp.simplify(pressure.subs(critical) - a/(27*b**2)) == 0
assert sp.simplify(sp.diff(pressure, v).subs(critical)) == 0
assert sp.simplify(sp.diff(pressure, v, 2).subs(critical)) == 0
p_c = a / (27*b**2)
cubic = (v-b)*(p_c*v**2+a) - 8*a*v**2/(27*b)
assert sp.expand(cubic/p_c - (v-3*b)**3) == 0

alpha = Q('0.00366')
a_num, b_num = Q('0.00874'), Q('0.0023')
coefficient = (1+a_num)*(1-b_num)
critical_pressure = a_num/(27*b_num**2)
critical_temperature = (8*a_num/(27*b_num*coefficient)-1)/alpha
show("p. 76 normalized prefactor", 1.00646, coefficient)
show("p. 86 CO2 critical temperature, alpha 0.00366", 32.5, critical_temperature)
show("p. 86 CO2 critical pressure, atm", 61, critical_pressure)
assert round(critical_pressure) == 61
assert abs(critical_temperature - Q('32.5')) < Q('0.1')
volume_from_andrews = (1+Q('31.1')*alpha)/169
show("p. 86 Andrews reference volume", 0.0066, volume_from_andrews)
show("p. 86 inferred b", 0.0022, volume_from_andrews/3)
assert round(float(volume_from_andrews/3), 4) == 0.0022

co2_temperature = Q('13.2')
v_co2 = (1+co2_temperature*Q('0.00368'))/Q('76.16')
repulsive_pressure = coefficient*(1+co2_temperature*Q('0.00368'))/(v_co2-b_num)
attractive_pressure = a_num/v_co2**2
show("pp. 78–79 worked CO2 v", 0.013767, v_co2)
show("pp. 78–79 worked CO2 p+a/v²", 91.9, repulsive_pressure)
show("pp. 78–79 worked CO2 a/v²", 46, attractive_pressure)
show("pp. 78–79 worked CO2 p, atm", 45.9, repulsive_pressure-attractive_pressure)
assert abs(repulsive_pressure-attractive_pressure-Q('45.9')) < Q('0.1')

packing = sp.symbols("eta")
maxwell = 1 - 2 * sp.log(1 - 8*packing + 17*packing**2)
assert sp.series(maxwell, packing, 0, 3).removeO() == 1 + 16*packing + 30*packing**2
assert sp.series(1/(1-4*packing), packing, 0, 3).removeO() == (
    1 + 4*packing + 16*packing**2
)

for day, weekday in (
    (date(1870, 6, 13), "Monday"),
    (date(1873, 6, 14), "Saturday"),
    (date(1874, 10, 15), "Thursday"),
):
    assert day.strftime("%A") == weekday
    print(day, weekday)

print("PASS")
