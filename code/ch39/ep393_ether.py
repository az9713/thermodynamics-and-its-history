"""Section 39.3: matter and ether as one system, Lorentz's free electron, Rayleigh, Jeans.
Every number of the text is computed here. Writes no file; prints PASS at the end."""
import numpy as np
from math import pi, exp, expm1, log, sin

rng = np.random.default_rng(393)


def close(a, b, rel=1e-6):
    assert abs(a - b) <= rel * max(abs(a), abs(b)), (a, b)


def gauss(a, b, n=400):
    x, w = np.polynomial.legendre.leggauss(n)
    return (a + b) / 2 + (b - a) / 2 * x, (b - a) / 2 * w


def integ(f, a, b, pieces=1, n=200):
    h = (b - a) / pieces
    total = 0.0
    for i in range(pieces):
        x, w = gauss(a + i * h, a + (i + 1) * h, n)
        total += float(np.sum(w * f(x)))
    return total


# ---- part 1: the shift of the momenta ----
# random positive definite kinetic matrix: 4 matter velocities, 6 field velocities with diagonal D
nm, nf = 4, 6
D = np.diag(rng.uniform(1.0, 2.0, nf))
B = rng.normal(size=(nm, nf)) * 0.3
C = rng.normal(size=(nm, nm))
S = C @ C.T + 0.5 * np.eye(nm)
A = S + B @ np.linalg.inv(D) @ B.T
M = np.block([[A, B], [B.T, D]])
w, v = rng.normal(size=nm), rng.normal(size=nf)
pw, p3 = A @ w + B @ v, B.T @ w + D @ v
P = pw - B @ np.linalg.inv(D) @ p3
T = 0.5 * np.concatenate([w, v]) @ M @ np.concatenate([w, v])
close(T, 0.5 * P @ np.linalg.solve(S, P) + 0.5 * p3 @ np.linalg.solve(D, p3), 1e-10)
close(np.linalg.det(M), np.linalg.det(S) * np.linalg.det(D), 1e-10)
Minv = np.linalg.inv(M)  # covariance of the momenta at kT = 1 is M, of the velocities M^-1
close(Minv[0, 0], np.linalg.inv(S)[0, 0], 1e-10)
assert all(Minv[nm + j, nm + j] * D[j, j] > 1 for j in range(nf))  # <D v^2> exceeds kT

# exercise: one electron coordinate x, one field coordinate q; kT = 0.8
kT, Mx, b0, Dq, a = 0.8, 2.0, 1.1, 1.5, 0.7
assert b0**2 < Mx * Dq
Sx = Mx - b0**2 / Dq
M2 = np.array([[Mx, b0], [b0, Dq]])
close(Sx * kT * np.linalg.inv(M2)[0, 0], kT, 1e-12)            # <S xdot^2> = kT
close(Dq * kT * np.linalg.inv(M2)[1, 1], kT * Mx / Sx, 1e-12)  # <D qdot^2> = kT M/S > kT
q, wq = gauss(-30, 30)
rho = np.exp(-a * q**2 / kT)
close(np.sum(wq * a * q**2 * rho) / np.sum(wq * rho), kT / 2, 1e-10)

# ---- part 2: the electron's inertia is the reduced form ----
# build B D^-1 B^T for one electron from the printed (17) and (18), c = e = R = 1, box edge L
def reduction_modes(L, lam0, pos):
    nmax = int(2 * L / lam0) + 1
    n = np.arange(1, nmax + 1)
    total = 0.0
    total_avg = 0.0
    V = L**3
    for u in n:
        vv, ww = np.meshgrid(n, n, indexing="ij")
        k2 = u * u + vv * vv + ww * ww
        sel = k2 <= (2 * L / lam0) ** 2
        k2, vv, ww = k2[sel], vv[sel], ww[sel]
        lam = 2 * L / np.sqrt(k2)
        alpha2 = 1 - u * u / k2  # alpha^2 + alpha'^2 for the two directions
        l2 = alpha2 * (lam**3 / (8 * pi**3) * np.sin(2 * pi / lam)) ** 2
        Dj = V * lam**2 / (32 * pi**2)
        total_avg += float(np.sum(l2 / Dj)) / 8  # mean of cos^2 sin^2 sin^2 over positions
        c2 = (np.cos(u * pi * pos[0] / L) * np.sin(vv * pi * pos[1] / L) * np.sin(ww * pi * pos[2] / L)) ** 2
        total += float(np.sum(l2 / Dj * c2))
    return total_avg, total


def reduction_printed(lam0, R=1.0):
    # e^2/(6 pi^3 c^2 R^2) int_{lam0}^inf sin^2(2 pi R/lambda) dlambda, with x = 2 pi R/lambda
    top = 2 * pi * R / lam0
    val = 2 * pi * R * integ(lambda x: (np.sin(x) / x) ** 2, 0, top, pieces=int(top) + 1)
    return val / (6 * pi**3 * R**2)


lam0 = 4.0
printed = reduction_printed(lam0)
small = reduction_modes(120.0, lam0, (0.37 * 120, 0.53 * 120, 0.41 * 120))
large = reduction_modes(240.0, lam0, (0.37 * 240, 0.53 * 240, 0.41 * 240))
# the box sum misses a wall term that goes as ln N/N with N = 2 L/lambda0: extrapolate with that rate
r = (log(120) / 120) / (log(60) / 60)
avg = (large[0] - r * small[0]) / (1 - r)
at_point = (large[1] - r * small[1]) / (1 - r)
assert abs(large[0] - printed) < 0.6 * abs(small[0] - printed)
close(avg, printed, 0.005)
close(at_point, printed, 0.005)  # one electron position far from the walls
mass = 1 / (6 * pi)
X = 2000.0
full = 2 * pi * (integ(lambda x: (np.sin(x) / x) ** 2, 0, X, pieces=700) + 0.5 / X)
close(full, pi**2, 1e-6)
close(full / (6 * pi**3), mass, 1e-6)          # lambda0 -> 0: the whole mass, m' = 0
for l0 in (100.0, 10.0, 1.0, 0.1):
    assert 0 < mass - reduction_printed(l0) < mass  # m' > 0 for lambda0 > 0
close(reduction_printed(100.0), 2 / (3 * pi * 100.0), 1e-2)  # 2 e^2/(3 pi c^2 lambda0)
close(reduction_printed(100.0) / mass, 0.04, 1e-2)           # 4R/lambda0

# mode count 8 pi V/(3 lambda0^3) grows without bound
counts = [8 * pi / (3 * l**3) for l in (1.0, 0.1, 0.01)]
close(counts[1] / counts[0], 1000, 1e-12)
assert counts[2] > counts[1] > counts[0]

# ---- part 3: numbers of the other arguments ----
x = 5.0
for _ in range(60):
    x = 5 * (1 - exp(-x))
close(1 / x, 0.2014, 3e-4)
assert abs(1 / x - 0.201) < 0.0005
h, k, e, c = 6.55e-27, 1.346e-16, 4.69e-10, 3.0e10
ratio_h = h / (e**2 / c)
assert 890 < ratio_h < 895
assert abs(288 / 1473 - 0.196) < 0.0005 and abs(273 / 1473 - 0.185) < 0.0005
assert abs(1 / (288 / 1473 / 10) - 51.1) < 0.1

# ---- part 4: the free electron ----
# (a) gradient force: full force e(r.grad)E + (e/c) v x H on the displaced charge, averaged over one period,
#     against -grad <E^2>/(2 w^2); two waves of one frequency, e = m = c = 1
om = 1.3


def frame(th, ph):
    n = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
    e1 = np.array([np.cos(th) * np.cos(ph), np.cos(th) * np.sin(ph), -np.sin(th)])
    e2 = np.array([-np.sin(ph), np.cos(ph), 0.0])
    return n, e1, e2


waves = []
for _ in range(2):
    n, e1, e2 = frame(rng.uniform(0, pi), rng.uniform(0, 2 * pi))
    waves.append((n, e1 if rng.random() < 0.5 else e2, rng.uniform(0.5, 1.5), rng.uniform(0, 2 * pi)))
ts = np.arange(64) / 64 * 2 * pi / om


def fields(pos, t):
    E = H = dE = 0
    grad = np.zeros((3, 3, len(t)))
    for n, ev, amp, ph in waves:
        arg = om * (n @ pos) - om * t + ph
        E = E + amp * np.outer(ev, np.cos(arg))
        H = H + amp * np.outer(np.cross(n, ev), np.cos(arg))
        dE = dE + amp * om * np.outer(ev, np.sin(arg))
        grad += -amp * om * np.einsum("i,j,t->ijt", n, ev, np.sin(arg))  # d E_j / d x_i
    return E, H, dE, grad


pos = rng.uniform(-3, 3, 3)
E, H, dE, grad = fields(pos, ts)
r1 = -E / om**2
v1 = -dE / om**2
F = np.einsum("it,ijt->j", r1, grad) / len(ts) + np.cross(v1.T, H.T).mean(axis=0)


def phi(p):
    Ev = fields(p, ts)[0]
    return float((Ev**2).sum(axis=0).mean()) / (2 * om**2)


d = 1e-5
gradphi = np.array([(phi(pos + d * u) - phi(pos - d * u)) / (2 * d) for u in np.eye(3)])
np.testing.assert_allclose(F, -gradphi, rtol=1e-6, atol=1e-10)

# (b) the time integral of one beating pair: mean square over the phase, integrated over the difference
tau = 3.0
W = 4000.0
pair = integ(lambda dw: 2 * np.sin(dw * tau / 2) ** 2 / dw**2, 1e-12, W, pieces=2000, n=40)
close(2 * pair + 2 / W, pi * tau, 1e-4)  # both signs of the difference, plus the tail

# (c) the angular mean 2/9 from raw directions and polarization vectors
mu, wmu = gauss(-1, 1, 8)
ph = np.arange(16) / 16 * 2 * pi
dirs, weights = [], []
for m_, wm in zip(mu, wmu):
    for p in ph:
        dirs.append(frame(np.arccos(m_), p))
        weights.append(wm / 2 / 16)
weights = np.array(weights)
nn = np.array([d_[0] for d_ in dirs])
e1s = np.array([d_[1] for d_ in dirs])
e2s = np.array([d_[2] for d_ in dirs])
pol = sum((a_ @ b_.T) ** 2 for a_ in (e1s, e2s) for b_ in (e1s, e2s))
g = nn @ nn.T
np.testing.assert_allclose(pol, 1 + g**2, atol=1e-12)  # sum over the four pairs = 1 + cos^2
dnx = (nn[:, 0][:, None] - nn[:, 0][None, :]) ** 2
mean29 = float(weights @ (pol / 4 * dnx) @ weights)
close(mean29, 2 / 9, 1e-10)
# second route: share scattered (3/4)(1+mu^2) relative to uniform, mean of (n_x - n'_x)^2 = (2/3)(1-mu)
mu, wmu = gauss(-1, 1, 20)
A2 = float(np.sum(wmu * 3 / 8 * (1 + mu**2) * 2 / 3 * (1 - mu)))
close(A2, 2 / 3, 1e-12)
np.testing.assert_allclose(float(np.sum(wmu * 3 / 8 * (1 + mu**2))), 1.0)

# (d) from the angular mean to the coefficient, factor by factor (c = 1)
R = 0.7
sigma = 6 * pi * R**2                     # e^4/(6 pi m^2 c^4) with m = e^2/(6 pi c^2 R), e = 1
close(sigma, 1 / (6 * pi * (1 / (6 * pi * R)) ** 2), 1e-12)
G = 4 * mean29                            # sum over the four polarization pairs
per_w = 0.5 * pi * (1 / (4 * (1 / (6 * pi * R)) ** 2)) * G   # times tau * int u_w^2/w^2 dw
close(per_w, 2 * pi**2 / 3 * sigma, 1e-12)
# u_w = F l^2/(2 pi), w = 2 pi/l, |dw| = 2 pi dl/l^2: int u^2/w^2 dw -> int l^4 F^2 dl/(8 pi^3)
F_, lam = 1.9, 2.3
u_w, om_l = F_ * lam**2 / (2 * pi), 2 * pi / lam
close(u_w**2 / om_l**2 * 2 * pi / lam**2, lam**4 * F_**2 / (8 * pi**3), 1e-12)
coef = per_w / (8 * pi**3) / R**2         # <X^2> = coef (R^2 tau/c) int l^4 F^2 dl
close(coef, 0.5, 1e-12)

# (e) balance (36.483), frequency by frequency. c = 1, kT = 1, h = 1; X^2/tau per unit frequency
def resistance(u, nu):
    d_ = 1e-6 * nu
    return sigma * (u(nu) - nu * (u(nu + d_) - u(nu - d_)) / (2 * d_) / 3)


def push_wave(u_, nu, coeff):
    lam_ = 1 / nu
    F_l = u_ * nu**2                       # F dl = u dnu
    return coeff * R**2 * lam_**4 * F_l**2 / nu**2


rj = lambda nu: 8 * pi * nu**2
for nu in (0.1, 1.0, 7.0):
    close(push_wave(rj(nu), nu, 0.5), 2 * resistance(rj, nu), 1e-6)
    close(push_wave(rj(nu), nu, 2.5), 5 * 2 * resistance(rj, nu), 1e-6)
planck = lambda nu: 8 * pi * nu**3 / expm1(nu)
for nu in (0.05, 0.5, 2.0, 8.0):
    u_ = planck(nu)
    particle = 2 * sigma / 3 * nu * u_
    close(push_wave(u_, nu, 0.5) + particle, 2 * resistance(planck, nu), 1e-5)

# friction of a slow free charge: isotropic intensity c u/(4 pi), I'(nu') = I + beta cos (nu I' - 3 I)
mu, wmu = gauss(-1, 1, 20)
close(float(np.sum(wmu * 2 * pi * mu**2)) / (4 * pi), 1 / 3, 1e-12)

# (f) the cut spectrum: whole resistance 4/3 int u, part inside the band 1/3 int u
nu0 = 2.0
U_tot = 8 * pi * nu0**3 / 3
inside = integ(lambda n: rj(n) - n * (16 * pi * n) / 3, 0, nu0)
step = nu0 * rj(nu0) / 3                  # -(nu/3) du/dnu at the step of height u(nu0)
close(inside, U_tot / 3, 1e-12)
close(inside + step, 4 * U_tot / 3, 1e-12)
push = integ(lambda n: push_wave(rj(n), n, 0.5), 0, nu0)
close(push / (4 * sigma * (inside + step)) * 3, 3 / 8, 1e-12)   # (41) with 1/2
close(push / (4 * sigma * inside) * 3, 3 / 2, 1e-12)            # without the step: equal shares
close(5 * 3 / 8, 15 / 8, 1e-15)                                 # printed (41)
close(15 / 8 / 1.5, 5 / 4, 1e-15)

# (g) Planck's law in (39), (40)
I3 = integ(lambda x: x**3 / np.expm1(x), 1e-12, 80, pieces=40)
I4 = integ(lambda x: x**4 * np.exp(-2 * x) / np.expm1(-x) ** 2, 1e-12, 80, pieces=40)
close(I3, pi**4 / 15, 1e-10)
ratio = I4 / I3
assert abs(ratio - 0.168) < 0.0005
assert abs(15 / 8 * ratio - 0.315) < 0.0005
fixed = 3 / 8 * ratio
assert abs(fixed - 0.063) < 0.0005
assert 23.5 < 1.5 / fixed < 24.5 and 4.7 < 1.5 / (15 / 8 * ratio) < 4.8

# ---- part 5: the bond of a molecule ----
for kappa in (1.0, 1e4, 1e8):
    s_ = (1 / kappa) ** 0.5
    x, wx = gauss(-12 * s_, 12 * s_)
    r = np.exp(-kappa * x**2 / 2)
    x2 = float(np.sum(wx * x**2 * r) / np.sum(wx * r))
    close(x2, 1 / kappa, 1e-10)
    close(kappa * x2 / 2 + 0.5, 1.0, 1e-10)  # mean energy stays kT for every stiffness

# Nernst's two times; the precision 1 percent and the times 3 ms and 3 min are this book's choice
t1, t2, delta = 3e-3, 180.0, 0.01
fast, slow = t1 / log(1 / delta), t2 / delta
assert exp(-t1 / fast) <= delta * 1.0000001
assert 1 - exp(-t2 / slow) <= delta
assert abs(fast - 6.5e-4) < 1e-5 and slow == 18000.0
assert abs(400e6 * 3.156e7 - 1.26e16) < 0.01e16
# the two shares differ by at most delta at the two bounds; between them they differ by more
diff = lambda t0_: exp(-t1 / t0_) - exp(-t2 / t0_)
assert diff(fast) <= delta and diff(slow) <= delta
assert diff(1.05 * fast) > delta and diff(0.99 * 99.5 * t2) > delta
lo, hi = t2, 200 * t2                                  # exact upper bound
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if diff(mid) > delta else (lo, mid)
assert abs(lo / t2 - 99.5) < 0.05
# with the part (2 sigma tau / 3c) int h nu u dnu added to (39.132), the pushes equal 2 Gamma tau kT
# frequency by frequency (units sigma = tau = c = h = kT = 1, so x = nu)
u_P = lambda v: 8 * pi * v**3 / expm1(v)
for v in (0.05, 0.5, 1.0, 3.0, 10.0):
    du = (u_P(v * (1 + 1e-6)) - u_P(v * (1 - 1e-6))) / (2e-6 * v)
    friction = u_P(v) - v / 3 * du                     # integrand of (39.129)
    waves = 2 * pi**2 / 3 * (u_P(v) / (2 * pi))**2 / (2 * pi * v)**2 * 2 * pi  # integrand of (39.132)
    quanta = 2 / 3 * v * u_P(v)
    close(waves + quanta, 2 * friction, 1e-6)

# ---- part 6: Jeans ----
for r_ in (0.001, 0.01, 0.1):
    share = 1 - exp(-r_)
    assert 0 <= r_ - share <= r_**2 / 2  # share t/t0 for t << t0
# two tanks: inflow (H - h)/t0, leak h/t1
for t0_, t1_ in ((1e-3, 1.0), (1.0, 1.0), (1e3, 1.0)):
    hgt, dt = 0.0, min(t0_, t1_) / 200
    for _ in range(int(20 / (1 / t0_ + 1 / t1_) / dt)):
        hgt += dt * ((1 - hgt) / t0_ - hgt / t1_)
    close(hgt, t1_ / (t0_ + t1_), 1e-6)
for share in (0.001, 0.3, 0.999):
    t0_ = 1 / share - 1
    close(1 / (1 + t0_), share, 1e-12)  # any level can be reached
assert abs(2 * 5.95 / 1.985 - 6.0) < 0.01  # s = 2C/R

print("m' check: modes %.6f, at one point %.6f, printed (27) %.6f" % (avg, at_point, printed))
print("h/(e^2/c) %.0f; angular mean %.6f; coefficient %.6f" % (ratio_h, mean29, coef))
print("ratio %.5f; (45) printed %.4f, from premises %.4f" % (ratio, 15 / 8 * ratio, fixed))
print("PASS")
