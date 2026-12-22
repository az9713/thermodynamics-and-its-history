"""Section 31.8: the urn from a given number, the improbable start, the printed chances."""
from fractions import Fraction as F
from math import comb, log10, isclose


def chain(N):
    """One-step matrix of the Ehrenfest urn, (31.364)."""
    P = [[F(0)] * (N + 1) for _ in range(N + 1)]
    for k in range(N + 1):
        if k > 0:
            P[k][k - 1] = F(k, N)
        if k < N:
            P[k][k + 1] = F(N - k, N)
    return P


def mul(A, B):
    return [[sum(a * B[j][c] for j, a in enumerate(row) if a) for c in range(len(B[0]))] for row in A]


# (31.421): both directions, exactly, in the steady chain; k on both sides of N/2
for N in (2, 3, 4, 7, 10):
    P = chain(N)
    pi = [F(comb(N, k), 2 ** N) for k in range(N + 1)]
    Pm = [[F(int(i == j)) for j in range(N + 1)] for i in range(N + 1)]
    for m in range(0, 7):
        for k in range(N + 1):
            want = F(N, 2) + (1 - F(2, N)) ** m * (k - F(N, 2))
            forward = sum(Pm[k][j] * j for j in range(N + 1))
            backward = sum(pi[j] * Pm[j][k] * j for j in range(N + 1)) / pi[k]
            assert forward == want and backward == want, (N, m, k)
        Pm = mul(Pm, P)

N, k = 100, 75
E = lambda m: N / 2 + (1 - 2 / N) ** m * (k - N / 2)
print("E(10) = %.2f, E(100) = %.2f" % (E(10), E(100)))
assert round(E(10), 1) == 70.4 and round(E(100), 1) == 53.3

# shapes around a visit to 75 (31.367)
top, bottom, through = F(k, N) ** 2, F(N - k, N) ** 2, F(k, N) * F(N - k, N)
assert (top, bottom, through) == (F(9, 16), F(1, 16), F(3, 16)) and top + bottom + 2 * through == 1

# (31.423): chain started with all balls in one urn
for n in (4, 7):
    P = chain(n)
    row = [F(int(j == n)) for j in range(n + 1)]
    for t in range(8):
        assert sum(p * j for j, p in enumerate(row)) == F(n, 2) * (1 + (1 - F(2, n)) ** t)
        row = mul([row], P)[0]
start100 = 50 * (1 + 0.98 ** 100)
print("from all balls in one urn, t=100: %.2f" % start100)
assert round(start100, 1) == 56.6

# (31.422) in the urn: the set with |k-50| >= 25
rare = sum(comb(100, j) for j in range(101) if abs(j - 50) >= 25) / 2 ** 100
print("pi(set) = %.2e" % rare)
assert 5.6e-7 < rare < 5.7e-7

# mean return time 2^N to k = N, and yet a return in two steps with chance 1/N
for n in (2, 4, 8):
    # h[j] = mean steps to reach n from j; h[n] = 0; solve by the birth-death recursion
    d = [F(0)] * (n + 1)          # d[j] = mean time from j to j+1
    d[0] = F(1)
    for j in range(1, n):
        d[j] = (1 + F(j, n) * d[j - 1]) / F(n - j, n)
    assert 1 + d[n - 1] == 2 ** n
    P = chain(n)
    assert P[n][n - 1] * P[n - 1][n] == F(1, n)

# Boltzmann's insurance figures, Ann. 60, p. 393; model of this book:
# 100000 independent objects, each burning with chance 1/1000 in a year, 1/365 of that per day
objects, p_year, days = 100000, 0.001, 365
p_day = p_year / days
all_one_day = objects * log10(p_day)
none_in_year = objects * days * log10(1 - p_day)
print("log10 all on one day = %.0f, log10 none in a year = %.2f" % (all_one_day, none_in_year))
assert round(all_one_day) == -556229 and round(none_in_year, 1) == -43.4
assert p_year * objects == 100
log10_years = 10 ** 10                      # 10^(10^10) years
exp_days = log10_years + log10(days) + all_one_day     # log10 of expected number of such days
exp_years = log10_years + none_in_year                 # log10 of expected number of quiet years
print("expected such days: 10^%.0f; expected quiet years: 10^%.0f" % (exp_days, exp_years))
assert round(exp_days) == 9999443773 and exp_years > 9.99e9

# (31.424): Boltzmann's equation 156 against van der Waals to second order in b/v
x = 0.01                                    # b/v; series of 1/(1-x) = 1 + x + x^2 + ...
assert isclose((1 / (1 - x) - 1 - x) / x ** 2, 1, rel_tol=0.02)
gap = (1 - 5 / 8) * 0.1 ** 2
print("coefficient gap 3/8; at v = 10 b it is %.5f of the leading term" % gap)
assert isclose(gap, 0.00375)

# (31.425): kappa = 1 + 2/(mu + 3 eps)
kappa = lambda mu, eps=F(0): 1 + F(2) / (mu + 3 * eps)
assert (kappa(3), kappa(5), kappa(6)) == (F(5, 3), F(7, 5), F(4, 3))
assert kappa(6, F(1, 3)) == F(9, 7)

# dates
from datetime import date
assert (date(1897, 2, 4) - date(1896, 12, 16)).days == 50

# the exercise: N = 10, k = 8
N, k = 10, 8
pi = [F(comb(N, j), 2 ** N) for j in range(N + 1)]
P = chain(N)
assert P[8][9] == F(1, 5) and P[8][7] == F(4, 5)
assert pi[7] * P[7][8] / pi[8] == F(4, 5) and pi[9] * P[9][8] / pi[8] == F(1, 5)
assert (pi[7] * P[7][8], pi[9] * P[9][8], pi[8]) == (F(36, 1024), F(9, 1024), F(45, 1024))
e1 = 5 + F(4, 5) * 3
e2 = 5 + F(4, 5) ** 2 * 3
assert (e1, e2) == (F(37, 5), F(173, 25))
print("exercise: %.2f, %.2f" % (e1, e2))
print("PASS")
