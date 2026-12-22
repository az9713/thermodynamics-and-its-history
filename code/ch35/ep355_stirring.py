"""Checks for section 35.5: fine and coarse mean index under stirring. Last line PASS."""
import numpy as np

PI = np.pi
LOG4 = np.log(4)


def share(n_s, n_a, t, shift=None, n_q=4000):
    """Black share of each polar cell (s = r^2 uniform, omega = s), sector [0, pi/2] at t = 0.
    shift: if given, every radius turns by the same angle (oscillator)."""
    out = np.empty((n_s, n_a))
    a = 2 * PI * np.arange(n_a) / n_a
    b = a + 2 * PI / n_a
    for i in range(n_s):
        if shift is None:
            s = (i + (np.arange(n_q) + 0.5) / n_q) / n_s
            u = np.mod(s * t, 2 * PI)[:, None]
        else:
            u = np.array([[shift % (2 * PI)]])
        ov = sum(np.clip(np.minimum(b, u + PI / 2 + 2 * PI * k) - np.maximum(a, u + 2 * PI * k), 0, None)
                 for k in (-1, 0, 1))
        out[i] = ov.mean(axis=0) / (2 * PI / n_a)
    return out


def coarse(sh):
    p = 4 * sh
    return float(np.sum(np.where(p > 0, p * np.log(np.where(p > 0, p, 1)), 0)) / p.size)


# 1. A quarter of measure 1 with density 4, then mixed evenly
fine = 0.25 * 4 * LOG4
assert abs(fine - LOG4) < 1e-15 and abs(LOG4 - 1.386) < 1e-3
print("fine %.6f mixed 0 drop %.3f" % (fine, LOG4))

# exercise (c): quarter turned by an eighth, four cells
assert abs(coarse(share(1, 4, 0, shift=PI / 4)) - np.log(2)) < 1e-12

# 2. Cylinder, fixed cells 4 x 8, forward and backward
for t in (0, 10, 100, 1000):
    for sign in ((1,) if t == 0 else (1, -1)):
        sh = share(4, 8, sign * t)
        c = coarse(sh)
        dev = np.abs(sh - 0.25).max()
        assert abs(sh.mean() - 0.25) < 1e-6 and c <= LOG4 + 1e-12
        if t:
            assert dev <= 3 * PI / (8 * t * 0.25) + 1e-3
        print("t %6d coarse %.6f maxdev %.4f" % (sign * t, c, dev))
for T in (10, 100, 1000):
    # a single time can fall near a whole number of turns, so take the largest value in a window of 8 pi
    hi = max(coarse(share(4, 8, t, n_q=8000)) for t in np.linspace(T, T + 8 * PI, 101))
    hib = max(coarse(share(4, 8, -t, n_q=8000)) for t in np.linspace(T, T + 8 * PI, 101))
    print("window from %5d largest coarse %.6f backward %.6f" % (T, hi, hib))
assert abs(coarse(share(4, 8, 0)) - LOG4) < 1e-12
assert coarse(share(4, 8, 1000)) < 1e-3 and coarse(share(4, 8, -1000)) < 1e-3

# 3. Fixed t = 10, cells made small: the fine value comes back
seq = [coarse(share(n, 2 * n, 10, n_q=n_q)) for n, n_q in ((4, 4000), (16, 400), (64, 100), (256, 32))]
print("t=10 cells refined", ["%.4f" % v for v in seq])
assert all(x < y for x, y in zip(seq, seq[1:])) and LOG4 - seq[-1] < 0.03

# 4. Equal periods (harmonic oscillator): the coarse value falls and rises again
vals = [coarse(share(4, 8, 0, shift=d)) for d in (0, PI / 8, PI / 4, 2 * PI)]
print("oscillator", ["%.6f" % v for v in vals])
assert abs(vals[1] - 1.5 * np.log(2)) < 1e-12 and abs(vals[2] - LOG4) < 1e-12 and abs(vals[3] - LOG4) < 1e-12


# 5. Pendulum H = p^2/2 - cos q: period 4K(k), k^2 = (1+E)/2, against a direct integration
def period_K(E, n=2000):
    k2 = (1 + E) / 2
    phi = (np.arange(n) + 0.5) * (PI / 2) / n
    return 4 * float(np.sum(1 / np.sqrt(1 - k2 * np.sin(phi) ** 2)) * (PI / 2) / n)


def period_rk(E, h=1e-3):
    q, p, t = 0.0, np.sqrt(2 * (E + 1)), 0.0
    f = lambda q, p: (p, -np.sin(q))
    while True:
        k1 = f(q, p)
        k2 = f(q + h / 2 * k1[0], p + h / 2 * k1[1])
        k3 = f(q + h / 2 * k2[0], p + h / 2 * k2[1])
        k4 = f(q + h * k3[0], p + h * k3[1])
        qn = q + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        pn = p + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += h
        if p < 0 <= pn:  # lowest turning point reached, a quarter period remains
            return (t - h * pn / (pn - p)) * 4 / 3
        q, p = qn, pn


Ts = [period_K(E) for E in (-0.5, 0.0, 0.5)]
print("periods", ["%.4f" % v for v in Ts])


def dT_dE(E, n=20000):
    """4 * (1/2) sin^2 (1-k^2 sin^2)^(-3/2) * dk^2/dE, with dk^2/dE = 1/2."""
    phi = (np.arange(n) + 0.5) * (PI / 2) / n
    return float(np.sum(np.sin(phi) ** 2 * (1 - (1 + E) / 2 * np.sin(phi) ** 2) ** -1.5) * (PI / 2) / n)


for E in (-0.95, -0.5, 0.0, 0.5, 0.95):
    fd = (period_K(E + 1e-5, 20000) - period_K(E - 1e-5, 20000)) / 2e-5
    assert dT_dE(E) > 0 and abs(dT_dE(E) / fd - 1) < 1e-5
assert Ts[0] < Ts[1] < Ts[2]
assert all(abs(period_rk(E) - period_K(E)) < 1e-3 for E in (-0.5, 0.0, 0.5))

# 6. Two oscillators, independent at first (moduli 2 and 1), coupled by a spring of constant 0.6
K = np.array([[1.6, -0.6], [-0.6, 1.6]])
A = np.block([[np.zeros((2, 2)), np.eye(2)], [-K, np.zeros((2, 2))]])  # (q1,q2,p1,p2)
w, V = np.linalg.eig(A)
Vi = np.linalg.inv(V)
th = (2.0, 1.0)
C0 = np.diag([th[0], th[1], th[0], th[1]])


def parts(t):
    M = ((V * np.exp(w * t)) @ Vi).real
    C = M @ C0 @ M.T
    eta, en = [], []
    for i in (0, 1):
        S = C[np.ix_([i, i + 2], [i, i + 2])]
        eta.append(-0.5 * np.log(np.linalg.det(2 * PI * np.e * S)))
        en.append(0.5 * np.trace(S))
    return eta, en, np.linalg.det(C)


e0, E0, d0 = parts(0)
tot = []
for t in np.linspace(0, 40, 801):
    eta, en, d = parts(t)
    assert abs(d - d0) < 1e-8
    assert sum(eta) <= sum(e0) + 1e-10
    assert sum((en[i] - E0[i]) / th[i] for i in (0, 1)) >= -1e-10
    tot.append(sum(eta))
tot = np.array(tot)
print("contact: sum of indices initial %.4f least %.4f, rises between some times: %s"
      % (sum(e0), tot.min(), bool(np.any(np.diff(tot) > 1e-6))))
assert tot.min() < sum(e0) - 1e-3 and np.any(np.diff(tot) > 1e-6)
d = np.diff(tot)
rise = int(np.argmax(d > 1e-6))
assert d[0] <= 0 and rise > 0 and np.any(d[rise:] < -1e-6)          # falls, rises, falls again
assert np.allclose(K, np.eye(2) + 0.6 * np.array([[1, -1], [-1, 1]]))  # added energy (3/10)(q1-q2)^2

# 7. Frequency of one canonical oscillator halved at one instant: phases and indices unchanged
for Th1, Th2 in ((1.0, 0.5), (2.0, 1.0)):
    qq, pp = Th1 / 1.0 ** 2, Th1                       # <q^2>, <p^2> at frequency 1
    before, after = 0.5 * (pp + qq), 0.5 * (pp + 0.5 ** 2 * qq)
    change = after - before
    assert abs(change + 3 * Th1 / 8) < 1e-12 and abs(change / Th1 + 3 / 8) < 1e-12
    work = -change                                     # the other part is left alone
    assert work > (Th1 - Th2) / Th1 * (before - after) > 0   # the bound on the work fails
print("halved frequency: left side of (35.249) = -3/8")

print("PASS")
