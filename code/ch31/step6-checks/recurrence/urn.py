"""Ehrenfest urn (P. and T. Ehrenfest 1907: LATER than the dispute, not Boltzmann's).
N balls in two urns; each step one ball, chosen uniformly, changes urn. k = balls in urn A."""
from fractions import Fraction as F
from itertools import product
from math import comb

for N in (4, 10, 50):
    P = lambda i, j: F(i, N) if j == i - 1 else (F(N - i, N) if j == i + 1 else F(0))
    pi = [F(comb(N, k), 2**N) for k in range(N + 1)]
    assert sum(pi) == 1
    # stationary and time-reversible (detailed balance)
    for i in range(N):
        assert pi[i] * P(i, i + 1) == pi[i + 1] * P(i + 1, i)
    for j in range(N + 1):
        assert sum(pi[i] * P(i, j) for i in range(N + 1)) == pi[j]
    for k in range(1, N):
        down, up = F(k, N), F(N - k, N)
        # backward step probability in equilibrium equals forward one
        back_down = pi[k - 1] * P(k - 1, k) / pi[k]
        assert back_down == down
        peak, trough, slope = down**2, up**2, 2 * down * up
        assert peak + trough + slope == 1
        if 2 * k > N:
            assert peak > trough and down > up          # falls both ways more often than rises
    # mean return time to k is 1/pi_k (Kac, later); solve hitting times exactly
    for k in (0, N // 2, N):
        # h[i] = mean steps from i to k; birth-death recursion
        def down_time(i):  # mean time i -> i-1, i > k
            t = F(1)  # at i = N
            for m in range(N - 1, i - 1, -1):
                t = (1 + F(N - m, N) * t) / F(m, N)
            return t
        def up_time(i):    # mean time i -> i+1, i < k
            t = F(1)  # at i = 0
            for m in range(1, i + 1):
                t = (1 + F(m, N) * t) / F(N - m, N)
            return t
        r = F(1)
        if k < N:
            r += F(N - k, N) * down_time(k + 1)
        if k > 0:
            r += F(k, N) * up_time(k - 1)
        assert r == 1 / pi[k], (N, k, r, 1 / pi[k])
# reversal symmetry of paths: in equilibrium each path and its reverse have equal probability
N = 5
for steps in product((-1, 1), repeat=4):
    for k0 in range(N + 1):
        path = [k0]
        for s in steps:
            path.append(path[-1] + s)
        if min(path) < 0 or max(path) > N:
            continue
        def prob(p):
            q = F(comb(N, p[0]), 2**N)
            for a, b in zip(p, p[1:]):
                q *= F(a, N) if b < a else F(N - a, N)
            return q
        assert prob(path) == prob(path[::-1])
print("N=100, k=100: mean return steps 2^100 =", float(2**100))
print("N=100, k=75 : P(peak)=9/16, P(trough)=1/16, P(slope)=6/16")
# mean return to the macrostate N/2 (= 2^N / C(N, N/2)) is close to sqrt(pi N / 2)
from math import comb, pi, sqrt
assert abs(2**100 / comb(100, 50) - sqrt(pi * 100 / 2)) < 0.05
print("PASS")
