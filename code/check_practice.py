"""Recompute selected numerical results and check their presence in the lessons."""
import math
from collections import Counter
from itertools import product
from fractions import Fraction
from statistics import pvariance

from teaching import load

lessons = load()


def check(n, quantity, unit='', digits=0, field=-1):
    value = f'{quantity:,.{digits}f}' + unit
    if value not in lessons[n][field]:
        raise ValueError(f'Chapter {n} expected {value!r}')


check(1, 600 / (200 + 100), ' L')
check(2, (100 - 50) * .1, ' kN')
check(3, 20 - 5010 / 334, ' g')
check(4, 5 * (40 - 4) / 6, ' kW')
check(5, (81.2 - 80) / 2, ' g/L', 2)
check(6, 9 - 8.75 - .1, ' g', 2)
check(7, (24 - 2 * 3) * 334, ' J')
check(8, 100 * 5 * 60 / 1000, ' kJ')
check(9, .2 / 2, '.', 2)
check(11, (350 / 280)**2, '.', 4)
check(12, 96 * .25, ' J/(mol·K)')
check(13, (100 - 25) - (100 - 30), ' J')
check(14, (106 - 100) * 2 / 8, ' ±', 1)
check(15, 50 * 2 - 500 * .16, ' J')
check(16, 800 * (1 - 400 / 500), ' J')
check(17, 100 - 45, ' J')
check(18, abs(60 / 400 - 60 / 300), ' J/K', 2)
check(19, (2 * 5 - 2) / 40 * 100, '%')
check(20, 1.2 * 600**2 / 3, ' Pa')
check(22, .2 * 10, ' mm')
check(23, 100 * (1 - 1 / 1.1**2), '%', 1)
check(24, 100 - (50 + 50 - 40), ' slow')
check(25, 100 * (1 - 4 / 5), '%')
check(26, (20 * 2 - 10 * 3) / 5, ' kPa')
check(29, (3.696 * 2 / 276) / .0894 * 1000 * 11.25 / 300, ' cm³', 2, field=2)
check(31, 2**10 / 2, '.')
check(32, (28.06 - 28) * 100 / (40 - 28), '%', 1)
check(33, (450**4 - 300**4) / (600**4 - 300**4), '.', 3)
allocations = Counter(a for a, b, c in product(range(4), repeat=3) if a + b + c == 3)
check(34, allocations[0], '/' + str(sum(allocations.values())))
upper_weight = 5 * Fraction(1, 4)
probability = upper_weight / (1 + upper_weight)
check(35, probability.numerator, '/' + str(probability.denominator))
check(36, 3 - 2, ' eV')
variance = pvariance([-2, -1, -1, -1, 0, 0, 1, 1, 1, 2])
check(37, variance * 100)
check(37, math.sqrt(variance * 100), ' length units', 2)
check(38, math.exp(-5), '.', 5)
for exponent in (1, 3):
    check(39, 100 * (1 - 1.01**-exponent), '%', 2)
print('Practice arithmetic passed')
