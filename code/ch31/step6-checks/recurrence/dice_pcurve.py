"""Boltzmann 1895, Nature 51, 415: the P-curve. Also the insurance numbers of Ann. 60, 393."""
from fractions import Fraction as F
from math import comb, log, log10
def expect_after(n, v):
    # given A=2n ones in a window of 6n; shift by 6v: drop 6v (hypergeometric), add 6v new fair dice
    L, A, m = 6*n, 2*n, 6*v
    drop = sum(F(j*comb(A, j)*comb(L-A, m-j), comb(L, m)) for j in range(min(A, m)+1))
    return A - drop + F(m, 6)
for n, v in ((10, 1), (50, 3), (200, 5)):
    assert expect_after(n, v) == 2*n - v
    dy = (F(2*n - v, n) - 1)**2 - 1
    print(n, v, "slope from E[A]:", float(dy/F(6*v, n)), "(limit -1/3)")
kl = lambda p, q: p*log(p/q) + (1-p)*log((1-p)/(1-q))
print("rate P(A=2n) = %.3f n ; rate P(A=0) = %.3f n" % (6*kl(1/3, 1/6), 6*log(6/5)))
# insurance model (own): independent, 0.001 per object and year
all_day = 100000*log10(0.001/365); none_year = 100000*log10(0.999)
print("log10 P(all burn one day) = %.0f ; log10 P(none in a year) = %.1f" % (all_day, none_year))
assert all_day > -10**10 and none_year > -10**10
print("PASS")
