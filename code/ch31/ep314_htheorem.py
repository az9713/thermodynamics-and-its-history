"""Numbers and checks of section 31.4. No network. Ends with PASS."""
import heapq
import itertools
import math
import random

import numpy as np
import sympy as sp

# 1. (x - y)(ln x - ln y) >= 0, zero only for x = y.
t = sp.symbols("t", positive=True)
phi = (t - 1) * sp.log(t)
assert phi.subs(t, 1) == 0 and sp.diff(phi, t).subs(t, 1) == 0
assert sp.simplify(sp.diff(phi, t, 2) - (t + 1) / t**2) == 0

# 2. Two kinds of molecule: factors 1/2 and 1/4 on a discrete velocity set.
V = [(x, y) for x in range(-1, 2) for y in range(-1, 2)]
COL = [
    (i, j, k, l)
    for i, j, k, l in itertools.product(range(len(V)), repeat=4)
    if (i, j) != (k, l)
    and all(V[i][a] + V[j][a] == V[k][a] + V[l][a] for a in (0, 1))
    and sum(q * q for q in V[i] + V[j]) == sum(q * q for q in V[k] + V[l])
]
assert COL
random.seed(3)
for _ in range(20):
    f = [random.uniform(0.05, 3) for _ in V]
    F = [random.uniform(0.05, 3) for _ in V]
    df, dF = [0.0] * 9, [0.0] * 9
    for i, j, k, l in COL:
        cross = f[k] * F[l] - f[i] * F[j]
        df[i] += cross + (f[k] * f[l] - f[i] * f[j])
        dF[j] += cross
        dF[i] += F[k] * F[l] - F[i] * F[j]
    assert abs(sum(df)) < 1e-9 and abs(sum(dF)) < 1e-9
    lhs = sum(math.log(f[i]) * df[i] + math.log(F[i]) * dF[i] for i in range(9))

    def term(a, b, i, j, k, l):
        x, y = a[k] * b[l], a[i] * b[j]
        return (math.log(x) - math.log(y)) * (x - y)

    rhs = sum(
        -0.5 * term(f, F, *c) - 0.25 * term(f, f, *c) - 0.25 * term(F, F, *c) for c in COL
    )
    assert abs(lhs - rhs) < 1e-8 and rhs <= 0

# 3. The collision map for equal masses is orthogonal and its own inverse.
rng = np.random.default_rng(5)
for _ in range(100):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    N = np.outer(n, n)
    Mx = np.block([[np.eye(3) - N, N], [N, np.eye(3) - N]])
    assert np.allclose(Mx @ Mx.T, np.eye(6)) and np.allclose(Mx @ Mx, np.eye(6))
    assert abs(abs(np.linalg.det(Mx)) - 1) < 1e-9
    v, w = rng.normal(size=3), rng.normal(size=3)
    out = Mx @ np.r_[v, w]
    assert np.isclose((out[:3] - out[3:]) @ n, -((v - w) @ n))

# unequal masses: the map is its own inverse, so |det| = 1; momentum and energy are kept
for _ in range(100):
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    N = np.outer(n, n)
    m, m1 = rng.uniform(0.1, 10, size=2)
    k, k1 = 2 * m1 / (m + m1), 2 * m / (m + m1)
    Mx = np.block([[np.eye(3) - k * N, k * N], [k1 * N, np.eye(3) - k1 * N]])
    assert np.allclose(Mx @ Mx, np.eye(6)) and abs(abs(np.linalg.det(Mx)) - 1) < 1e-9
    v, w = rng.normal(size=3), rng.normal(size=3)
    out = Mx @ np.r_[v, w]
    assert np.allclose(m * out[:3] + m1 * out[3:], m * v + m1 * w)
    assert np.isclose(m * out[:3] @ out[:3] + m1 * out[3:] @ out[3:], m * v @ v + m1 * w @ w)

# 4. Collision invariants. In one dimension equal masses only exchange velocities,
#    so every function is an invariant; in two dimensions v**4 is not.
a_, b_, x_, y_ = sp.symbols("a_ b_ x_ y_", real=True)
roots = sp.solve([x_ + y_ - a_ - b_, x_**2 + y_**2 - a_**2 - b_**2], [x_, y_])
assert set(roots) == {(a_, b_), (b_, a_)}  # nothing but no change or exchange
# October 1872 to September 1895
assert 22.5 < (1895 + 9 / 12) - (1872 + 10 / 12) < 23
v, w, v1, w1 = (1, 0), (-1, 0), (0, 1), (0, -1)  # head-on, turned by 90 degrees
assert sum(q * q for q in v + w) == sum(q * q for q in v1 + w1)
assert v[0] ** 4 + w[0] ** 4 + v[1] ** 4 + w[1] ** 4 == 2
assert v1[0] ** 4 + w1[0] ** 4 + v1[1] ** 4 + w1[1] ** 4 == 2  # |v|^4 is equal here
v, w = (2, 0), (0, 0)
v1, w1 = (1, 1), (1, -1)
s4 = lambda a, b: (a[0] ** 2 + a[1] ** 2) ** 2 + (b[0] ** 2 + b[1] ** 2) ** 2
assert (s4(v, w), s4(v1, w1)) == (16, 8)

# 5. Lower bound: a two-stream f against the Maxwell law M with the same number,
#    momentum and energy. Unit of speed: the spread s of one stream; streams at +-2 s.
x = np.linspace(-14, 14, 280001)
dx = x[1] - x[0]
g = lambda y, s: np.exp(-y * y / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
p = 0.5 * (g(x - 2, 1) + g(x + 2, 1))
q = g(x, math.sqrt(5))
assert np.isclose(p.sum() * dx, 1) and np.isclose((x * x * p).sum() * dx, 5)
# f = p(x) G(y) G(z); M is isotropic with the same energy: 3 sigma^2 = 5 + 1 + 1.
Hf3 = (p * np.log(p)).sum() * dx - math.log(2 * math.pi * math.e)
HM3 = -1.5 * math.log(2 * math.pi * math.e * 7 / 3)
gap = Hf3 - HM3
aniso = (p * np.log(p / q)).sum() * dx  # distance to the Gaussian with spreads sqrt5, 1, 1
assert aniso > 0 and np.isclose(gap, aniso - 0.5 * math.log(5) + 1.5 * math.log(7 / 3))
assert gap > aniso
print(f"H(f)-H(M) per molecule, two streams: {gap:.4f}")

# A decreasing, bounded function need not reach its bound: H_M + d + exp(-t).
hm, d = 0.0, 0.1
seq = [hm + d + math.exp(-t_) for t_ in range(60)]
assert all(a > b for a, b in zip(seq, seq[1:])) or seq[-1] - seq[-2] == 0
assert abs(seq[-1] - (hm + d)) < 1e-12 and seq[-1] - hm >= d - 1e-12

# 6. (31.197): -k V H has the T and V derivatives of the monatomic ideal gas entropy.
T, Vol, Nm, k, c0 = sp.symbols("T V N k c0", positive=True)
H = (Nm / Vol) * (sp.log(Nm / Vol) - sp.Rational(3, 2) * sp.log(T) + c0)
S = -k * Vol * H
assert sp.simplify(sp.diff(S, T) - sp.Rational(3, 2) * Nm * k / T) == 0
assert sp.simplify(sp.diff(S, Vol) - Nm * k / Vol) == 0
# Maxwell state: integral of f ln f = n (ln a - 3/2).
a, b, c = sp.symbols("a b c", positive=True)
fm = a * sp.exp(-b * c**2)
nn = sp.integrate(4 * sp.pi * c**2 * fm, (c, 0, sp.oo))
hv = sp.integrate(sp.expand(4 * sp.pi * c**2 * fm * (sp.log(a) - b * c**2)), (c, 0, sp.oo))
assert sp.simplify(hv - nn * (sp.log(a) - sp.Rational(3, 2))) == 0

# 7. E of 1872 against H of 1896: E = H + n (ln(4 pi sqrt2 m^-3/2) - 1).
m = 1.7
c = np.linspace(1e-9, 12, 600001)
fv = np.exp(-c * c) * (1 + 0.8 * c * c)  # an isotropic f, not Maxwell's
en = m * c * c / 2
fx = 4 * math.pi * c * fv / m
E = np.trapezoid(fx * (np.log(fx / np.sqrt(en)) - 1), en)
Hc = np.trapezoid(4 * math.pi * c * c * fv * np.log(fv), c)
nc = np.trapezoid(4 * math.pi * c * c * fv, c)
assert np.isclose(E - Hc, nc * (math.log(4 * math.pi * math.sqrt(2) * m**-1.5) - 1), rtol=1e-6)

# 8. Gas of four velocities (worked exercise). One reaction (1,2) <-> (3,4).
stoich = sp.Matrix([-1, -1, 1, 1])
assert len(stoich.T.nullspace()) == 3  # number, x momentum, y momentum
n_, p_, q_ = sp.symbols("n p q")
s = n_ / 2 + (p_**2 - q_**2) / (2 * n_)
r = n_ - s
f1, f2, f3, f4 = (s + p_) / 2, (s - p_) / 2, (r + q_) / 2, (r - q_) / 2
assert sp.simplify(f1 * f2 - f3 * f4) == 0
assert sp.factor(s - p_ - ((n_ - p_) ** 2 - q_**2) / (2 * n_)) == 0
kap = 1.0


def rhs(y):
    D = y[2] * y[3] - y[0] * y[1]
    return kap * np.array([D, D, -D, -D])


y0 = np.array([0.55, 0.25, 0.15, 0.05])


def run(y, tend, steps=4000):
    h = tend / steps
    hist = [y.copy()]
    for _ in range(steps):
        k1 = rhs(y)
        k2 = rhs(y + h * k1 / 2)
        k3 = rhs(y + h * k2 / 2)
        k4 = rhs(y + h * k3)
        y = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        hist.append(y.copy())
    return np.array(hist)


Hf = lambda y: float(np.sum(y * np.log(y)))
tr = run(y0, 3.0)
Hs = [Hf(y) for y in tr]
assert all(b_ <= a_ + 1e-15 for a_, b_ in zip(Hs, Hs[1:]))
D0 = y0[2] * y0[3] - y0[0] * y0[1]
nt = y0.sum()
exact = y0 + D0 * (1 - math.exp(-kap * nt * 3.0)) / nt * np.array([1, 1, -1, -1])
assert np.allclose(tr[-1], exact)
swap = lambda y: y[[1, 0, 3, 2]]  # reverse every velocity
back = run(swap(tr[-1]), 3.0)
assert np.allclose(back[-1], swap(run(tr[-1], 3.0)[-1]))
assert Hf(back[-1]) < Hf(swap(tr[-1])) < Hf(y0)
print(f"four velocities: D0={D0:.4f} H0={Hs[0]:.4f} H(3)={Hs[-1]:.4f} end={tr[-1].round(4)}")
# steady states with zeros: one zero in each pair
assert np.allclose(rhs(np.array([0.0, 0.7, 0.0, 0.3])), 0)


# 9. Hard disks in a square box with smooth elastic walls (this book's computation).
#    N disks, side 1, all speeds 1, event by event. H = sum p ln p over equal-area
#    velocity cells: annuli in e = v^2 of width 2/9, so that e = 1 is the center of ring 4.
RING = 2 / 9


class Disks:
    def __init__(self, x, v, r):
        self.x, self.v, self.r = x.copy(), v.copy(), r
        self.t, self.ncol = 0.0, 0
        self.stamp = np.zeros(len(x), dtype=int)
        self.q = []
        for i in range(len(x)):
            self.predict(i)

    def predict(self, i, skip=-1):
        x, v, r, t = self.x, self.v, self.r, self.t
        for ax in (0, 1):
            if v[i, ax] > 0:
                heapq.heappush(self.q, (t + (1 - r - x[i, ax]) / v[i, ax], i, -1 - ax, self.stamp[i], 0))
            elif v[i, ax] < 0:
                heapq.heappush(self.q, (t + (r - x[i, ax]) / v[i, ax], i, -1 - ax, self.stamp[i], 0))
        dx_, dv = x - x[i], v - v[i]
        B = (dx_ * dv).sum(1)
        A = (dv * dv).sum(1)
        C = (dx_ * dx_).sum(1) - 4 * r * r
        disc = B * B - A * C
        for j in np.nonzero((B < 0) & (disc > 0))[0]:
            if j != i and j != skip:
                tau = (-B[j] - math.sqrt(disc[j])) / A[j]
                heapq.heappush(self.q, (t + max(tau, 0.0), i, int(j), self.stamp[i], self.stamp[j]))

    def advance(self, tend):
        while self.q and self.q[0][0] <= tend:
            tc, i, j, si, sj = heapq.heappop(self.q)
            if si != self.stamp[i] or (j >= 0 and sj != self.stamp[j]):
                continue
            self.x += self.v * (tc - self.t)
            self.t = tc
            if j < 0:
                self.v[i, -1 - j] *= -1
                self.stamp[i] += 1
                self.predict(i)
            else:
                nvec = self.x[j] - self.x[i]
                nvec /= np.linalg.norm(nvec)
                dvn = (self.v[j] - self.v[i]) @ nvec
                self.v[i] += dvn * nvec
                self.v[j] -= dvn * nvec
                self.ncol += 1
                self.stamp[i] += 1
                self.stamp[j] += 1
                self.predict(i, j)
                self.predict(j, i)
        self.x += self.v * (tend - self.t)
        self.t = tend


def Hcells(vel):
    e = (vel**2).sum(1)
    cnt = np.bincount((e / RING).astype(int))
    pr = cnt[cnt > 0] / len(e)
    return float((pr * np.log(pr)).sum())


NDISK, R, T1 = 400, 0.0063, 0.20
rng = np.random.default_rng(314)
side = np.linspace(0.025, 0.975, 20)
X0 = np.array([(a_, b_) for a_ in side for b_ in side]) + rng.uniform(-0.012, 0.012, (NDISK, 2))
ang = rng.uniform(0, 2 * math.pi, NDISK)
V0 = np.c_[np.cos(ang), np.sin(ang)]

fw = Disks(X0, V0, R)
forward = [Hcells(fw.v)]
for step in range(1, 5):
    fw.advance(T1 * step / 4)
    forward.append(Hcells(fw.v))
colls = 2 * fw.ncol / NDISK
bw = Disks(fw.x, -fw.v, R)
backward = [Hcells(bw.v)]
for step in range(1, 9):
    bw.advance(T1 * step / 4)
    backward.append(Hcells(bw.v))
    if step == 4:
        err_x = float(np.abs(bw.x - X0).max())
        err_v = float(np.abs(bw.v + V0).max())
# the same reversal with every direction turned by a random angle of about 0.01 rad
th = rng.normal(0, 0.01, NDISK)
u = -fw.v
up = np.c_[u[:, 0] * np.cos(th) - u[:, 1] * np.sin(th), u[:, 0] * np.sin(th) + u[:, 1] * np.cos(th)]
pb = Disks(fw.x, up, R)
pb.advance(T1)
H_disturbed = Hcells(pb.v)
# value for the Maxwell law with mean e = 1: p_k = (1 - q) q^k
qq = math.exp(-RING)
H_maxwell = math.log(1 - qq) + qq * math.log(qq) / (1 - qq)
print(f"disks: Maxwell value of sum p ln p {H_maxwell:.4f}")
assert -2.6 < H_maxwell < -2.4
print(f"disks: collisions per disk up to T1: {colls:.2f}")
print("disks H forward :", [round(h, 3) for h in forward])
print("disks H reversed:", [round(h, 3) for h in backward])
print(f"disks return error position {err_x:.1e} velocity {err_v:.1e}; disturbed H at T1 {H_disturbed:.3f}")
assert abs(forward[0]) < 1e-12 and forward[-1] < -1.5
assert abs(backward[4]) < 1e-12 and err_v < 1e-5
assert backward[-1] < -1.5 and H_disturbed < -1.5
assert np.isclose((V0**2).sum(), (fw.v**2).sum())
print("PASS")
