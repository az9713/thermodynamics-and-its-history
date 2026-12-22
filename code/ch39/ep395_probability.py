"""Checks for section 39.5. Writes no file. Last line PASS."""
import math
import random

h, k, c = 6.62607e-27, 1.380649e-16, 2.99792458e10   # erg s, erg/K, cm/s
e_el, m_el = 4.80320e-10, 9.10938e-28                # esu, g


def near(a, b, tol=1e-9):
    assert abs(a - b) <= tol * max(1.0, abs(b)), (a, b)


# 1. area between the ellipses E and E+eps in the (q,p) plane is eps/nu
K, L = 3.0, 0.7
nu = math.sqrt(K / L) / (2 * math.pi)
area = lambda E: math.pi * math.sqrt(2 * E / K) * math.sqrt(2 * E * L)
near(area(2.5 + 1.3) - area(2.5), 1.3 / nu)

# 2. the report's ways of computing give one mean: x = eps/kT
for x in (0.2, 1.0, 4.0):
    beta = 1 / math.expm1(x)                          # (13) in units of eps
    z = sum(math.exp(-n * x) for n in range(2000))
    near(sum(n * math.exp(-n * x) for n in range(2000)) / z, beta)   # sums
    N = 1.0
    P = beta * N
    for n in range(6):
        n14 = N * N * P**n / (N + P)**(n + 1)         # (14)
        nernst = N * (math.exp(-n * x) - math.exp(-(n + 1) * x))
        near(n14, nernst)
        eta = 1 / (1 + beta)
        near(n14, eta * (1 - eta)**n)                 # July law
    # count (12) per oscillator against its large-N form
    Nb = 200000
    Pb = round(beta * Nb)
    lw = (math.lgamma(Nb + Pb + 1) - math.lgamma(Nb + 1) - math.lgamma(Pb + 1)) / Nb
    b = Pb / Nb
    near(lw, (1 + b) * math.log(1 + b) - b * math.log(b), 1e-3)
    print(f"x={x}: mean/eps={beta:.4f}")

# 3. accumulation time t = (e^x-1)/(2 sigma nu)
t = lambda x, snu: math.expm1(x) / (2 * snu)
print(f"snu=1e8: t(2)={t(2, 1e8):.3g} s, t(20)={t(20, 1e8):.3g} s, "
      f"x(1 s)={math.log1p(2e8):.3f}")
near(t(math.log1p(2e8), 1e8), 1.0)
lam, T = 5.89e-5, 1500.0
nuNa = c / lam
x = h * nuNa / (k * T)
xr = 6.626e-27 * 5.09e14 / (1.381e-16 * T)        # with the rounded values that the text lists
assert f"{xr:.2f}" == "16.28" and f"{math.exp(16.28):.2e}" == "1.18e+07"
sigma = 4 * math.pi**2 * e_el**2 * nuNa / (3 * m_el * c**3)
rate = 2 * sigma * nuNa
near(rate, 8 * math.pi**2 * e_el**2 * nuNa**2 / (3 * m_el * c**3))
print(f"Na: nu={nuNa:.4g} x={x:.3f} sigma={sigma:.3g} 2 sigma nu={rate:.3g} "
      f"e^x-1={math.expm1(x):.3g} t={t(x, sigma * nuNa):.3f} s, "
      f"periods={t(x, sigma * nuNa) * nuNa:.2g}")
# the absorption rate from (15) and (33.424): 3c^3 sigma J/(16 pi^2 nu) = 2 sigma nu Ubar
Ubar = h * nuNa / math.expm1(x)
u = 8 * math.pi * nuNa**2 * Ubar / c**3
J = 32 * math.pi**2 * nuNa**2 * Ubar / (3 * c**3)    # steady state of (33.424)
near(3 * c**3 * sigma * J / (16 * math.pi**2 * nuNa), rate * Ubar)

# 4. July law: joint time fraction of two independent oscillators
random.seed(1)


def july(eta, passages, phase):
    """n of one oscillator sampled once per period at a fixed phase."""
    n = 0
    for _ in range(passages):
        n += 1
        if random.random() < eta:
            n = 0
        yield n


eta, M = 0.5, 400000
count = {}
for pair in zip(july(eta, M, 0.0), july(eta, M, 0.37)):
    count[pair] = count.get(pair, 0) + 1
for pair in ((0, 0), (1, 0), (1, 1), (2, 0), (0, 2), (2, 1), (3, 0)):
    want = eta**2 * (1 - eta)**sum(pair)
    near(count[pair] / M, want, 0.004)
print("July pair fractions at eta=.5:",
      [round(count[p] / M, 4) for p in ((1, 1), (2, 0), (0, 2))])

# the February law at eta*tau = 1: product formula for the law of n
X = 1.0
dist = [0.0] * 12
S = 400
for i in range(S):                                    # average over the phase s
    ph = (i + 0.5) / S
    d = [1.0]
    for j in range(40):
        p = math.exp(-X * (ph + j))                   # quantum of age (s+j)tau
        d = [(d[n] if n < len(d) else 0) * (1 - p) + (d[n - 1] * p if n else 0)
             for n in range(min(len(d) + 1, 12))]
    for n, w in enumerate(d):
        dist[n] += w / S
near(dist[0], 0.2618, 1e-3)                           # the values of section 39.2
near(dist[1], 0.5044, 1e-3)
near(dist[2], 0.2069, 1e-3)
print(f"February: P0={dist[0]:.4f} P1={dist[1]:.4f} P2={dist[2]:.4f} "
      f"P(1,1)={dist[1]**2:.4f} P(2,0)={dist[2] * dist[0]:.4f}")
assert abs(dist[1]**2 - dist[2] * dist[0]) > 0.1
assert f"{dist[1]**2:.4f} {dist[2] * dist[0]:.4f}" == "0.2544 0.0542"


def law(s):
    """law of n = 0, 1, 2 at the phase s"""
    d = [1.0]
    for j in range(40):
        p = math.exp(-X * (s + j))
        d = [(d[n] if n < len(d) else 0) * (1 - p) + (d[n - 1] * p if n else 0)
             for n in range(min(len(d) + 1, 4))]
    return d[:3]


# fixed difference k/S of the two rests, ordered states (1,1) and (2,0)
phases = [law((i + 0.5) / S) for i in range(S)]
pairs = [(sum(phases[i][1] * phases[(i + d) % S][1] for i in range(S)) / S,
          sum(phases[i][2] * phases[(i + d) % S][0] for i in range(S)) / S)
         for d in range(0, S, 2)]
for i, lo, hi in ((0, "0.253", "0.256"), (1, "0.040", "0.061")):
    values = [p[i] for p in pairs]
    assert (f"{min(values):.3f}", f"{max(values):.3f}") == (lo, hi), (min(values), max(values))
assert min(p[0] for p in pairs) > max(p[1] for p in pairs)

# the count (34.241) and the form printed in the report
count_1900 = lambda N_, P_: math.comb(N_ + P_ - 1, P_)
printed_12 = lambda N_, P_: math.comb(N_ + P_, P_)
assert (count_1900(2, 1), printed_12(2, 1)) == (2, 3)
for N_, P_ in ((2, 1), (5, 7), (40, 12)):
    near(printed_12(N_, P_) / count_1900(N_, P_), (N_ + P_) / N_)

# 5. heats: (13) and (18) differ by a constant
E13 = lambda T_: 1 / math.expm1(1 / T_)
E18 = lambda T_: 0.5 / math.tanh(0.5 / T_)
for T_ in (0.1, 0.5, 2.0, 30.0):
    d = 1e-5 * T_
    near(E18(T_) - E13(T_), 0.5)
    near((E18(T_ + d) - E18(T_ - d)) / (2 * d), (E13(T_ + d) - E13(T_ - d)) / (2 * d), 1e-6)

# 6. Poincare: energy h nu along x, axes turned by 45 degrees (units h nu, 2 pi nu = 1)
for s in (0.0, 0.3, 1.1, 2.7):
    A = math.sqrt(2.0)                                # amplitude for energy 1
    xx, vx = A * math.cos(s), -A * math.sin(s)
    yy, vy = 0.0, 0.0
    for sgn in (1, -1):
        q = (xx + sgn * yy) / math.sqrt(2)
        v = (vx + sgn * vy) / math.sqrt(2)
        near((q * q + v * v) / 2, 0.5)
# general: Ux' = (Ux+Uy)/2 + sqrt(Ux Uy) cos(delta)
Ux, Uy, dlt, s = 3.0, 1.0, 0.8, 0.4
a, b = math.sqrt(2 * Ux), math.sqrt(2 * Uy)
q = (a * math.cos(s) + b * math.cos(s + dlt)) / math.sqrt(2)
v = -(a * math.sin(s) + b * math.sin(s + dlt)) / math.sqrt(2)
near((q * q + v * v) / 2, (Ux + Uy) / 2 + math.sqrt(Ux * Uy) * math.cos(dlt))

# 7. product cells and shells of equal volume h^3 (energies in h nu)
for n in range(0, 6):
    states = sum(1 for i in range(n + 1) for j in range(n + 1 - i))
    assert states == (n + 1) * (n + 2) // 2
    assert sum((m + 1) * (m + 2) // 2 for m in range(n + 1)) == (n + 1) * (n + 2) * (n + 3) // 6
bounds = [(6 * j)**(1 / 3) for j in (1, 2, 3, 4)]
print("product states at n=1,2:", 3, 6, "| shell bounds in h nu:",
      [round(v_, 3) for v_ in bounds])
assert all(abs(v_ - round(v_)) > 0.1 for v_ in bounds[:3])

# 8. exchange m h nu = n h nu1
hit = lambda r: [(m, n) for n in range(1, 2001) for m in [round(n * r)]
                 if m >= 1 and abs(m - n * r) < 1e-9]
assert hit(2.0)[0] == (2, 1) and hit(1.5)[0] == (3, 2) and hit(math.sqrt(2)) == []

# 9. Lorentz's z' = z^2: an interval keeps its probability, the density does not
P_ = 2.0                                              # P/kT
F = lambda z_: -math.expm1(-P_ * z_)                  # time fraction below z
za, dz = 0.8, 1e-6
W = (F(za + dz) - F(za)) / dz
Wp = (F(za + dz) - F(za)) / ((za + dz)**2 - za**2)
near(Wp, W / (2 * za), 1e-5)
near(math.log(Wp) - math.log(W), -math.log(2 * za), 1e-5)

# 10. Einstein's box: W = (V1/V)^(E/h nu) is not unchanged when E -> alpha^2 E
assert 0.5**10 != 0.5**40
print(f"box: {0.5**10:.3g} at E=10 h nu, {0.5**40:.3g} at E=40 h nu")

# 11. constant energy: A = U + T dA/dT keeps its form under (A,U) -> (A+c,U+c)
A_ = lambda T_: -3.0 * T_**2 + 5.0
U_ = lambda T_: A_(T_) - T_ * (-6.0 * T_)
for T_ in (0.3, 1.7):
    near((A_(T_) + 2.0) - (U_(T_) + 2.0), T_ * (-6.0 * T_))
# vapor: ln p = const - integral of lambda/(k T^2), lambda -> lambda0 > 0
lnp = lambda T_: -5.0 / T_
assert lnp(0.1) > lnp(0.01) > lnp(0.001)

# 12. Kamerlingh Onnes: beta nu = 200 K
# (h nu / k = 200 K): kT = h nu/2, then (3/2)kT = h nu/2, then (3/2)kT = 3 h nu/2
print(f"KO: {200 / 2:.0f} K, {200 / 2 / 1.5:.1f} K, {3 * 200 / 2 / 1.5:.0f} K")

# 13. Lorentz's e^2/V against h
r = h / (e_el**2 / c)
print(f"e^2/c={e_el**2 / c:.3g} erg s, h/(e^2/c)={r:.1f}, /2pi={r / (2 * math.pi):.2f}")
near(r, 2 * math.pi * 137.036, 1e-4)

print("PASS")
