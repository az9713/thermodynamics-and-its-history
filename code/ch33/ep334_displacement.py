"""Section 33.4: Doppler shift at a moving mirror, the scaling of the cavity spectrum,
and every number of the text. Mirror speed v > 0: the mirror recedes (the cavity grows).
Units: c = 1."""
import numpy as np

rng = np.random.default_rng(334)
LN2 = np.log(2.0)


def alpha(mu, b):
    """nu'/nu at a mirror with speed b = v/c; mu = cos(angle of the ray with the normal)."""
    return (1 - 2 * b * mu + b * b) / (1 - b * b)


# 1. Exact shift from the phase match on the plane x = v t, solved numerically.
#    Unknowns nu', theta': time part and y part of the two phases must agree.
for b in (0.3, 0.01, 0.001):
    for th in (0.0, 0.4, 1.1):
        if np.cos(th) <= b:
            continue
        z = np.array([1.0, th])                       # start: nu'/nu, theta'
        for _ in range(40):                           # Newton
            F = lambda z: np.array([z[0] * (1 + b * np.cos(z[1])) - (1 - b * np.cos(th)),
                                    z[0] * np.sin(z[1]) - np.sin(th)])
            J = np.array([[1 + b * np.cos(z[1]), -z[0] * b * np.sin(z[1])],
                          [np.sin(z[1]), z[0] * np.cos(z[1])]])
            z = z - np.linalg.solve(J, F(z))
        a, th1 = z
        assert abs(a - alpha(np.cos(th), b)) < 1e-12
        assert abs(a - (1 - 2 * b * np.cos(th))) <= 2.5 * b * b / (1 - b * b)
        # momentum and energy of a packet: E - E' = b (E cos th + E' cos th')
        e1 = (1 - b * np.cos(th)) / (1 + b * np.cos(th1))
        assert abs(e1 - a) < 1e-12
b = 1e-3
assert abs((1 - b) / (1 + b) - (1 - 2 * b) - 2 * b * b / (1 + b)) < 1e-15


# 2. One dimension, exact reflections, length doubled. Start: the ray leaves the fixed wall
#    when the length is L0; count the hits at the mirror while the length is at most 2 L0.
def one_dim(b):
    L = 1 / (1 - b)          # length at the first hit
    n = 0
    while L <= 2:
        n += 1
        L *= (1 + b) / (1 - b)
    return n, ((1 - b) / (1 + b)) ** n


for b, n_text, r_text, d in ((0.01, 35, 0.4966, 4), (0.001, 347, 0.49957, 5), (0.0001, 3466, 0.49997, 5)):
    n, r = one_dim(b)
    print(f"v/c={b}: hits {n}, ratio {r:.5f}")
    assert n == n_text and round(r, d) == r_text

# 3. Mean of cos^2 over directions, and Wien's three-direction model: both 1/3.
x, w = np.polynomial.legendre.leggauss(40)
mu, wm = (x + 1) / 2, w / 2
assert abs(np.sum(wm * mu**2) - 1 / 3) < 1e-14
assert abs((1 + 0 + 0) / 3 - 1 / 3) < 1e-15
# rays that hit a wall are weighted by cos: mean cos = 2/3, mean shift per hit (4/3) b
assert abs(np.sum(wm * 2 * mu * mu) - 2 / 3) < 1e-14
assert abs((4 / 3) * (1 / 4) - 1 / 3) < 1e-15   # (4/3)(v/c) times c/4L = v/3L


# 4. Ray tracing in a box: cross-section 1 x 1, fixed wall x = 0, moving mirror x = L(t).
#    Fixed walls scatter by the cosine law (diffuse=True) or reflect specularly.
def trace(b, diffuse, N=4000, L1=2.0):
    p = rng.random((N, 3))                                   # x, y, z
    d = rng.normal(size=(N, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    t = np.zeros(N)
    lnr = np.zeros(N)
    Tend = (L1 - 1) / b
    live = np.arange(N)
    while live.size:
        q, e, s = p[live], d[live].copy(), t[live]
        L = 1 + b * s
        with np.errstate(divide="ignore", invalid="ignore"):
            tm = np.where(e[:, 0] > b, (L - q[:, 0]) / (e[:, 0] - b), np.inf)
            t0 = np.where(e[:, 0] < 0, -q[:, 0] / e[:, 0], np.inf)
            ty = np.where(e[:, 1] > 0, (1 - q[:, 1]) / e[:, 1], np.where(e[:, 1] < 0, -q[:, 1] / e[:, 1], np.inf))
            tz = np.where(e[:, 2] > 0, (1 - q[:, 2]) / e[:, 2], np.where(e[:, 2] < 0, -q[:, 2] / e[:, 2], np.inf))
        ts = np.stack([tm, t0, ty, tz], axis=1)
        ts = np.maximum(ts, 0.0)
        wall = np.argmin(ts, axis=1)
        dt = ts[np.arange(live.size), wall]
        done = s + dt >= Tend
        dt = np.where(done, Tend - s, dt)
        q = q + e * dt[:, None]
        s = s + dt
        hit = ~done
        m = hit & (wall == 0)                                # moving mirror
        if m.any():
            c0 = e[m, 0]
            a = alpha(c0, b)
            c1 = (1 - a - b * c0) / (a * b)                  # cos of the reflected angle
            e[m, 0] = -c1
            e[m, 1:] /= a[:, None]
            e[m] /= np.linalg.norm(e[m], axis=1)[:, None]
            lnr[live[m]] += np.log(a)
        for w_id, axis in ((1, 0), (2, 1), (3, 2)):
            m = hit & (wall == w_id)
            if not m.any():
                continue
            if diffuse:
                k = int(m.sum())
                inward = np.where(q[m, axis] < 0.5, 1.0, -1.0)
                cz = np.sqrt(rng.random(k))
                ph = 2 * np.pi * rng.random(k)
                sn = np.sqrt(1 - cz**2)
                new = np.empty((k, 3))
                new[:, axis] = inward * cz
                new[:, (axis + 1) % 3] = sn * np.cos(ph)
                new[:, (axis + 2) % 3] = sn * np.sin(ph)
                e[m] = new
            else:
                e[m, axis] *= -1
        p[live], d[live], t[live] = q, e, s
        live = live[hit]
    return lnr.mean(), lnr.std()


res = {}
for b in (0.01, 0.001):
    res[b] = trace(b, True)
    print(f"diffuse  v/c={b}: mean ln ratio {res[b][0]:.4f} (limit {-LN2/3:.4f}), spread {res[b][1]:.4f}")
    assert abs(res[b][0] + LN2 / 3) < 0.006
assert 2.5 < res[0.01][1] / res[0.001][1] < 4.0              # sqrt(10) = 3.16
spec = {b: trace(b, False) for b in (0.01, 0.001)}
# Specular walls: the normal part of the wave vector falls as 1/L, the rest stays, so
# nu1/nu0 = sqrt(mu^2/4 + 1 - mu^2), from 1/2 (normal ray) to 1 (grazing ray).
m_ = (np.arange(100000) + 0.5) / 100000
lim = 0.5 * np.log(1 - 0.75 * m_**2)
for b in spec:
    print(f"specular v/c={b}: mean {spec[b][0]:.4f}, spread {spec[b][1]:.4f}")
    assert abs(spec[b][1] - lim.std()) < 0.012               # does not go to zero
print(f"specular limit: mean {lim.mean():.4f}, spread {lim.std():.4f}")
assert abs(spec[0.001][0] - lim.mean()) < 0.01

# 5. Balance equation for the whole spectrum, two arbitrary shapes, cavity grown 8 times.
#    du/dlnV = -u + (1/b) int_b^1 (mu - b)[u(nu/alpha) - u(nu)] dmu/2, solved exactly in
#    Fourier space in y = ln nu. The claim: u1(nu) -> k^3 u0(nu/k), k = 1/2, as b -> 0.
n = 4096
y = np.linspace(-12, 12, n, endpoint=False)
kk = 2 * np.pi * np.fft.fftfreq(n, d=y[1] - y[0])
shapes = (lambda y: np.exp(-((y - 0.3) / 0.6) ** 2) + 0.4 * np.exp(-((y + 1.5) / 0.3) ** 2),
          lambda y: np.exp(-((y + 0.2) / 0.8) ** 2) * (1 + 0.5 * np.sin(4 * y)))
X = np.log(8.0)
for f in shapes:
    errs = []
    for b in (0.01, 0.001, 0.0001):
        m_, w_ = b + (1 - b) * mu, (1 - b) * wm
        M = np.zeros(n, complex)
        for m1, w1 in zip(m_, w_):
            M += w1 * (m1 - b) * (np.exp(-1j * kk * np.log(alpha(m1, b))) - 1) / (2 * b)
        u1 = np.fft.ifft(np.fft.fft(f(y)) * np.exp(X * (M - 1))).real
        scaled = f(y + LN2) / 8                               # k^3 u0(nu/k)
        errs.append(np.max(np.abs(u1 - scaled)) / scaled.max())
    print("balance equation, relative error:", " ".join(f"{e:.2e}" for e in errs))
    assert errs[1] < errs[0] / 7 and errs[2] < errs[1] / 7 and errs[2] < 1e-3

# 6. Scaling, the wavelength form, the fourth power, the maximum.
c = 1.0
for g in (lambda x: np.exp(-x**2) * (1 + x), lambda x: 1 / (1 + x**6)):
    u_nu = lambda nu, T: nu**3 * g(nu / T)
    u_la = lambda la, T: c / la**2 * u_nu(c / la, T)
    psi = lambda s: c**4 * s**-5 * g(c / s)
    for la in (0.3, 1.0, 2.7):
        for T in (0.5, 1.0, 2.0):
            assert abs(u_la(la, T) / (T**5 * psi(la * T)) - 1) < 1e-12
            assert abs(u_nu(T * 1.7, T) / (T**3 * u_nu(1.7, 1.0)) - 1) < 1e-12
    la = np.geomspace(0.02, 50, 200001)
    tops = [la[np.argmax(u_la(la, T))] * T for T in (0.5, 1.0, 2.0)]
    assert np.ptp(tops) / tops[0] < 2e-4
    nu = np.linspace(0, 400, 1000001)
    tot = [np.trapezoid(u_nu(nu, T), nu) / T**4 for T in (0.5, 1.0, 2.0)]
    assert np.ptp(tot) / tot[0] < 1e-3
# Second law: u_nu does not fall when T rises, so y^5 psi(y) does not fall (g does not rise).
# psi = exp(-y) breaks this; psi = (1+y)^-5 keeps it, has a finite total (1/4) and no maximum.
s = np.linspace(1e-3, 30, 30000)
assert np.any(np.diff(s**5 * np.exp(-s)) < 0)
psi1 = (1 + s) ** -5
assert np.all(np.diff(s**5 * psi1) > 0) and np.all(np.diff(psi1) < 0)
yy = np.linspace(0, 2000, 2000001)
assert abs(np.trapezoid((1 + yy) ** -5, yy) - 0.25) < 1e-5

# 7. Standing waves: a slowly changed oscillator keeps E/omega.
def osc(eps):
    T = np.log(2) / eps
    N = int(T / 0.02) + 1
    h = T / N
    om = lambda t: np.exp(-eps * t)
    f = lambda t, z: np.array([z[1], -om(t) ** 2 * z[0]])
    z, t = np.array([1.0, 0.3]), 0.0
    I0 = 0.5 * (z[1] ** 2 + om(0) ** 2 * z[0] ** 2) / om(0)
    for _ in range(N):
        k1 = f(t, z); k2 = f(t + h / 2, z + h / 2 * k1); k3 = f(t + h / 2, z + h / 2 * k2); k4 = f(t + h, z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    return abs(0.5 * (z[1] ** 2 + om(t) ** 2 * z[0] ** 2) / om(t) / I0 - 1)


e1, e2 = osc(0.02), osc(0.002)
print(f"oscillator E/omega: relative change {e1:.2e} and {e2:.2e}")
assert e2 < e1 / 3 and e2 < 3e-3

# 8. Wien's printed steps of 1893.
a_, x0 = 1.0, 0.6
m = 200000
h = x0 / m
xs = (np.arange(m) + 0.5) * h
lam = np.exp(np.sum(-h / (3 * (a_ - xs))))
psi_ = np.exp(np.sum(4 * h / (3 * (a_ - xs))))
assert abs(lam - ((a_ - x0) / a_) ** (1 / 3)) < 1e-8 and abs(psi_ - lam**-4) < 1e-7
phi = lambda l: np.exp(-(l - 1) ** 2 / 0.02)
l = np.linspace(0.5, 1.5, 100001)
nh = -0.03                                  # as printed on p. 60: nh negative
assert l[np.argmax(phi(l + nh / 3))] > 1.0  # the maximum moves to longer waves: wrong way
assert l[np.argmax(phi(l - nh / 3))] < 1.0

# 9. Exercise: volume times 8.
k = 8 ** (-1 / 3)
T_, lam_, u_, U_ = k, 1 / k, k**4, k**4 * 8
assert np.allclose([T_, lam_, u_, U_], [0.5, 2, 1 / 16, 0.5])
assert abs((k**5) - 1 / 32) < 1e-15          # u_lambda at the moved wavelength
print("exercise: T, lambda, u, U =", T_, lam_, u_, U_)
print("PASS")
