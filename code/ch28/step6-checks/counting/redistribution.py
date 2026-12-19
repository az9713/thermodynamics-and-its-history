"""A different urn in Vienna II 76, pp. 424-426. Compare n != lambda."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial as fac, prod

for n, energy in ((3,2), (2,4), (7,7)):
    counts = Counter(tuple(sorted(draws.count(j) for j in range(n)))
                     for draws in product(range(n),repeat=energy))
    total_as_printed = 0
    for row, count in counts.items():
        w = Counter(row)
        den = prod(fac(v) for v in w.values()) * prod(fac(k)**v for k,v in w.items())
        assert count * den == fac(n)*fac(energy)
        total_as_printed += Fraction(fac(energy)**2,den*n**energy)
    assert total_as_printed == Fraction(fac(energy),fac(n))
    print(n,energy,"sum printed",total_as_printed,"sum corrected",sum(counts.values())/n**energy)
print("PASS: independent assignment of energy units, p. 426 needs n! lambda!")
