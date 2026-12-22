"""Numbers and checks of section 35.1 (the density that does not change). Ends with PASS."""
import math


def rk4(f, z, t, dt):
    k1 = f(z, t)
    k2 = f([a + 0.5 * dt * b for a, b in zip(z, k1)], t + 0.5 * dt)
    k3 = f([a + 0.5 * dt * b for a, b in zip(z, k2)], t + 0.5 * dt)
    k4 = f([a + dt * b for a, b in zip(z, k3)], t + dt)
    return [a + dt / 6 * (b + 2 * c + 2 * d + e)
            for a, b, c, d, e in zip(z, k1, k2, k3, k4)]


def flow(f, z, t1, dt=0.02, t0=0.0):
    n = max(1, int(round((t1 - t0) / dt)))
    h = (t1 - t0) / n
    for i in range(n):
        z = rk4(f, z, t0 + i * h, h)
    return z


# Pendulum, m = l = g = 1: state (q, p), energy p^2/2 - cos q.
def pend(gamma=0.0, drive=0.0):
    return lambda z, t: [z[1], -math.sin(z[0]) - gamma * z[1] + drive * math.cos(1.3 * t)]


def square(m):
    """Boundary of the cell 1.25<q<1.75, -0.25<p<0.25, m points per side, counterclockwise."""
    c = [(1.25, -0.25), (1.75, -0.25), (1.75, 0.25), (1.25, 0.25)]
    pts = []
    for k in range(4):
        a, b = c[k], c[(k + 1) % 4]
        for i in range(m):
            s = i / m
            pts.append([a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])])
    return pts


def area(p):
    return 0.5 * sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))


def length(p):
    return sum(math.dist(p[i - 1], p[i]) for i in range(len(p)))


def cell(f, times, m=300):
    pts, t0, out = square(m), 0.0, []
    for t in times:
        pts = [flow(f, z, t, 0.02, t0) for z in pts] if t > t0 else pts
        t0 = t
        out.append((t, area(pts), length(pts)))
    return out


A0 = 0.25
times = [0, 5, 10, 20]
print("cell of the pendulum (t, area, boundary length)")
for t, a, ln in cell(pend(), times):
    print(f"  free     {t:3d} {a:.6f} {ln:.3f}")
    assert abs(a / A0 - 1) < 2e-3
for t, a, ln in cell(pend(gamma=0.1), times):
    print(f"  friction {t:3d} {a:.6f}  a/A0={a / A0:.4f}  exp(-0.1t)={math.exp(-0.1 * t):.4f}")
    assert abs(a / A0 - math.exp(-0.1 * t)) < 2e-3
# Driven pendulum: the boundary soon folds too much for this polygon, so stop at t = 5.
for t, a, ln in cell(pend(drive=0.5), [0, 5]):
    print(f"  driven   {t:3d} {a:.6f} {ln:.3f}")
    assert abs(a / A0 - 1) < 2e-3


def period(amp):
    a, b = 1.0, math.cos(amp / 2)
    while abs(a - b) > 1e-14:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 2 * math.pi / a


emin = -math.cos(1.25)
emax = 0.25 ** 2 / 2 - math.cos(1.75)
amin, amax = math.acos(-emin), math.acos(-emax)
print(f"energies in the cell {emin:.3f} .. {emax:.3f}; periods {period(amin):.3f} .. {period(amax):.3f}")


def det(m):
    m = [r[:] for r in m]
    n, d = len(m), 1.0
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        if p != i:
            m[i], m[p], d = m[p], m[i], -d
        d *= m[i][i]
        for r in range(i + 1, n):
            c = m[r][i] / m[i][i]
            m[r] = [x - c * y for x, y in zip(m[r], m[i])]
    return d


def jac(f, z, t, e=1e-5):
    cols = []
    for j in range(len(z)):
        up, dn = z[:], z[:]
        up[j] += e
        dn[j] -= e
        a, b = flow(f, up, t, 0.005), flow(f, dn, t, 0.005)
        cols.append([(x - y) / (2 * e) for x, y in zip(a, b)])
    return det([list(r) for r in zip(*cols)])


# Force without a force-function, F = 0.3(-q2, q1): state (q1,q2,p1,p2).
circ = lambda z, t: [z[2], z[3], -z[0] - 0.3 * z[1], -z[1] + 0.3 * z[0]]
# Kinetic energy that depends on q: eps_p = p^2 / (2(1+q^2)), eps_q = q^2/2.
vark = lambda z, t: [z[1] / (1 + z[0] ** 2), z[1] ** 2 * z[0] / (1 + z[0] ** 2) ** 2 - z[0]]
# Force that depends on velocity but keeps volume: charge in a unit field, v x B.
magn = lambda z, t: [z[2], z[3], -z[0] + 2 * z[3], -z[1] - 2 * z[2]]
for name, f, z in [("circulatory", circ, [1.0, 0.0, 0.0, 0.5]),
                   ("q-dependent kinetic", vark, [0.8, 0.6]),
                   ("magnetic", magn, [1.0, 0.0, 0.0, 0.5])]:
    d = jac(f, z, 6.0)
    print(f"det of flow, {name}: {d:.8f}")
    assert abs(d - 1) < 1e-6
e0 = 0.5 * (0.5 ** 2) + 0.5
z = flow(circ, [1.0, 0.0, 0.0, 0.5], 6.0)
e1 = sum(x * x for x in z) / 2
print(f"circulatory force: energy {e0:.3f} -> {e1:.3f}")
assert abs(e1 - e0) > 0.1

# Friction on both momenta of two degrees of freedom: J = exp(-2 gamma t).
fr2 = lambda z, t: [z[2], z[3], -z[0] - 0.1 * z[2], -z[1] - 0.1 * z[3]]
d = jac(fr2, [1.0, 0.3, 0.0, 0.5], 6.0)
print(f"friction, n=2: det={d:.6f} exp(-1.2)={math.exp(-1.2):.6f}")
assert abs(d - math.exp(-1.2)) < 1e-6

# Oscillator with q'' = -k(t) q: D is carried, but f(energy now) is not D.
k = lambda t: 1 + 0.5 * math.sin(t)
osc = lambda z, t: [z[1], -k(t) * z[0]]
z0 = [1.0, 0.0]
zt = flow(osc, z0, 4.0, 0.005)
E = lambda z, t: z[1] ** 2 / 2 + k(t) * z[0] ** 2 / 2
print(f"k(t): exp(-eps) at start {math.exp(-E(z0, 0)):.4f}, at the moved phase later {math.exp(-E(zt, 4.0)):.4f}")
assert abs(math.exp(-E(z0, 0)) - math.exp(-E(zt, 4.0))) > 0.05
assert abs(jac(osc, z0, 4.0) - 1) < 1e-6

# Two oscillators: f = exp(-e1 - 2 e2) is steady and not a function of e1+e2.
two = lambda z, t: [z[2], 2 * z[3], -z[0], -2 * z[1]]
e_i = lambda z: ((z[0] ** 2 + z[2] ** 2) / 2, (z[1] ** 2 + z[3] ** 2))
a = [1.0, 0.0, 0.0, 0.0]
b = [0.0, math.sqrt(0.5), 0.0, 0.0]
assert abs(sum(e_i(a)) - sum(e_i(b))) < 1e-12
D = lambda z: math.exp(-e_i(z)[0] - 2 * e_i(z)[1])
assert abs(D(a) - D(b)) > 0.1
w = [0.7, -0.4, 0.2, 0.9]
assert abs(D(flow(two, w, 5.0, 0.005)) - D(w)) < 1e-8

# Exercise: divergence of (dH/dp, -dH/dq + F - gamma p) for n = 3 is -3 gamma.
print("exercise: J = exp(-n gamma t); n=3, gamma=0.2, t=5:", round(math.exp(-3), 4))
print("PASS")
