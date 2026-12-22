"""Boltzmann 1896, Ann. 57, 782-784: every printed input and result."""
from math import pi, log10, lgamma, log, gamma, isclose, sqrt, e
n = 10**18                      # 'eine Trillion', German long scale
assert n * 4*10**9 // 2 == 2*10**27                 # b
assert 500 * 10**9 == 500 * int(sqrt(n))            # a: all energy on one molecule
assert isclose((1e-18)**(1/3), 1e-6)                # neighbour distance in cm
# printed formulas against the ball volume, small n
def ball(D, a): return pi**(D/2) * a**D / gamma(D/2 + 1)
for k in (3, 5, 7):      # n odd
    fact = 1
    for j in range(2, 3*(k-1)//2 + 1): fact *= j
    assert isclose(pi**((3*k-3)/2) * 2.0**(3*(k-1)) / fact, ball(3*(k-1), 2.0))
for k in (2, 4, 6):      # n even
    df = 1
    for j in range(3, 3*(k-1) + 1, 2): df *= j
    assert isclose(2*(2*pi)**((3*k-4)/2) * 2.0**(3*(k-1)) / df, ball(3*(k-1), 2.0))
D = 3*(n - 1); a = 500e9
log10N = D/2*log10(pi) + D*log10(a) - lgamma(D/2 + 1)/log(10)
print("log10 N = %.4e" % log10N, " log10 b = %.2f" % log10(2e27))
assert 9.2e18 < log10N < 9.3e18
# Maxwell-entropy form of the same count: 1.5 ln(2 pi e sigma^2) per molecule, sigma^2 = 500^2/3
per = 1.5*log(2*pi*e*500**2/3)/log(10)
print("digits per molecule (entropy form) = %.4f" % per)
assert abs(per - log10N/n) < 0.01
pos = n * log10(1/1e-21)        # own estimate: 1 cm^3 in cells (1e-7 cm)^3
print("position digits = %.2e, ratio %.2f" % (pos, pos/log10N))
stars, planets, people, years = 1e9, 10, 1.5e9, 1e18   # first three are OWN values
s = stars*planets*people*years*3.156e7
print("comparison: %.1e s, %d digits" % (s, int(log10(s)) + 1))
assert s < 1e50
assert isclose(4e9*1e-8, 40)    # collisions per molecule in 1e-8 s
print("PASS")
