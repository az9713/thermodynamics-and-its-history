"""Thomson 1854, section 101, eq. (1): the chain of engines of p. 126, in the agent's symbols.
Convention (agent's, read from the page): H_k = heat taken in by the given system S at temperature t_k (signed);
the print writes +-H_k. An engine of the chain is a reversible machine; Law II with the definition of section 99
gives, for a system that exchanges heat at two temperatures only, Q_hi / Q_lo = - t_hi / t_lo (one is taken in, one given out).
Checks: (A) symbolic: S + chain exchanges heat at t_{n-1}, t_n only; Law II on it gives sum H_k/t_k = 0.
        (B) exact fractions: random cases built to satisfy (1); the chain's net heats at intermediate temperatures vanish.
        (C) the printed line 'H_t(n) = t(n)/t(n-1) - [ ... ]' read as the product with a sign (the multiplication sign is not printed).
        (D) Carnot cycle of two temperatures: H/t - H'/t' = 0 from section 99.
"""
import sympy as sp
from fractions import Fraction as Fr
import random

n = 5  # temperatures t_0..t_n, n+1 localities
t = sp.symbols("t0:%d" % (n + 1), positive=True)
H = sp.symbols("H0:%d" % (n + 1))

# chain: engine j (j=1..n-1) takes in at t_j the amount t_j * S_{j-1}, where S_{j-1} = sum_{k<j} H_k/t_k,
# and emits at t_{j-1} ... the print: engine 1 emits H_0 at t_0 and takes in (t_1/t_0)H_0 at t_1;
# engine 2 emits (t_1/t_0)H_0 + H_1 at t_1 and takes in t_2 (H_0/t_0 + H_1/t_1) at t_2; etc.
S = lambda j: sum(H[k] / t[k] for k in range(j + 1))  # S(j) = sum_{k<=j} H_k/t_k
# heat taken in by the engines at t_j (j = 1..n-1): t_j * S(j-1);  heat emitted by engine j at t_{j-1}: ... (net bookkeeping below)
absorbed_engines = {j: t[j] * S(j - 1) for j in range(1, n)}      # engine j takes in at t_j
emitted_engines = {0: H[0]}                                       # engine 1 emits H_0 at t_0
for j in range(1, n - 1):                                         # engine j+1 emits at t_j: (t_j S(j-1)) + H_j
    emitted_engines[j] = t[j] * S(j - 1) + H[j]
# net heat taken in by (S + engines) at t_k:  H_k (by S) + taken in by engines - emitted by engines
net = {}
for k in range(0, n + 1):
    net[k] = H[k] + absorbed_engines.get(k, 0) - emitted_engines.get(k, 0)
res = {k: sp.simplify(v) for k, v in net.items()}
print("net heat at each locality (S + engines):")
for k in range(n + 1):
    print(" t%d:" % k, res[k])
assert all(res[k] == 0 for k in range(0, n - 1)), "intermediate temperatures must cancel"
Qlo = res[n - 1]   # at t_{n-1}
Qhi = res[n]       # at t_n
# Law II (agent's formalisation of sections 98 and 99): Q_n / t_n + Q_{n-1} / t_{n-1} = 0
lawII = sp.simplify(Qhi / t[n] + Qlo / t[n - 1])
total = sum(H[k] / t[k] for k in range(n + 1))
print("Law II on the net two-temperature system:", sp.simplify(lawII - total) == 0, "(equals sum H_k/t_k)")
assert sp.simplify(lawII - total) == 0

# (B) exact fractions
random.seed(1854)
for trial in range(200):
    tv = [Fr(random.randint(200, 600), random.randint(1, 3)) for _ in range(n + 1)]
    hv = [Fr(random.randint(-50, 50), random.randint(1, 5)) for _ in range(n)]
    # last heat fixed by (1)
    hn = -tv[n] * sum(hv[k] / tv[k] for k in range(n))
    hv = hv + [hn]
    R = lambda x: sp.Rational(x.numerator, x.denominator)
    subs = {**{t[k]: R(tv[k]) for k in range(n + 1)}, **{H[k]: R(hv[k]) for k in range(n + 1)}}
    vals = [net[k].subs(subs) for k in range(n + 1)]
    assert all(v == 0 for v in vals[: n - 1])
    # S+engines at the last two localities satisfy Law II
    assert vals[n] / R(tv[n]) + vals[n - 1] / R(tv[n - 1]) == 0
print("exact-fraction trials: 200 passed")

# (C) printed formula: H_{t(n)} = (t(n)/t(n-1)) * ( - [ t(n-1) * S(n-2) + H_{t(n-1)} ] )
a, b = sp.symbols("a b", positive=True)  # t(n), t(n-1)
Sn2, Hn1, Hn = sp.symbols("Sn2 Hn1 Hn")
printed_as_product_with_sign = sp.Eq(Hn, -(a / b) * (b * Sn2 + Hn1))
sol = sp.solve(printed_as_product_with_sign, Hn)[0]
eq1 = sp.simplify(sol / a + Sn2 + Hn1 / b)
print("(C) product-with-sign reading gives eq. (1):", eq1 == 0)
assert eq1 == 0
printed_as_difference = sp.Eq(Hn, a / b - (b * Sn2 + Hn1))
print("(C) literal difference 'fraction minus bracket' is dimensionally inconsistent (fraction is a number, bracket is heat): FLAG")

# (D) Carnot cycle, two temperatures
t1, t2, h1, h2 = sp.symbols("t1 t2 h1 h2", positive=True)
# section 99: h_in / h_out = t1 / t2 ; heat taken in at t1 is +h1, heat given out at t2 is h2 (positive number)
carnot = sp.simplify(sp.solve(sp.Eq(h1 / h2, t1 / t2), h1)[0] / t1 - h2 / t2)
print("(D) Carnot cycle: H/t - H'/t' =", carnot)
assert carnot == 0
print("PASS")
