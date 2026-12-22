"""Numbers of section 31.2: collision of equal spheres, Kirchhoff's product, reversal, cycles."""
import numpy as np

rng = np.random.default_rng(312)


def collide(v, v1, e):
    ge = np.dot(v - v1, e)
    return v - ge * e, v1 + ge * e


def unit():
    x = rng.normal(size=3)
    return x / np.linalg.norm(x)


# (31.63), (31.64): conservation, inverse collision, volume
for _ in range(1000):
    v, v1, e = rng.normal(size=3), rng.normal(size=3), unit()
    if np.dot(v - v1, e) < 0:
        e = -e
    a, b = collide(v, v1, e)
    assert np.allclose(a + b, v + v1)
    assert np.isclose(a @ a + b @ b, v @ v + v1 @ v1)
    assert np.isclose((a - b) @ (-e), (v - v1) @ e)          # inverse approaches, same g cos
    c, d = collide(a, b, -e)
    assert np.allclose(c, v) and np.allclose(d, v1)
    x, y = collide(-a, -b, e)                                 # reversed collision, same e
    assert np.allclose(x, -v) and np.allclose(y, -v1) and (-a + b) @ e > 0
    M = np.column_stack([np.concatenate(collide(r[:3], r[3:], e)) for r in np.eye(6)])
    assert np.isclose(abs(np.linalg.det(M)), 1) and np.allclose(M @ M.T, np.eye(6))
    # central collision: exchange of velocities
    g = (v - v1) / np.linalg.norm(v - v1)
    p, q = collide(v, v1, g)
    assert np.allclose(p, v1) and np.allclose(q, v)
    # drifting Maxwell law satisfies (31.62)
    u, beta = np.array([0.7, -0.2, 0.4]), 0.8
    lf = lambda w: -beta * (w - u) @ (w - u)
    assert np.isclose(lf(v) + lf(v1), lf(a) + lf(b))

# (31.71): text example
v, v1 = np.array([2., 0, 0]), np.zeros(3)
e = np.array([1., 1, 0]) / 2 ** .5
a, b = collide(v, v1, e)
assert np.allclose(a, [1, -1, 0]) and np.allclose(b, [1, 1, 0])
theta = np.degrees(np.arccos((v - v1) @ e / np.linalg.norm(v - v1)))
q2 = lambda w: w @ w
q4 = lambda w: (w @ w) ** 2
ratio = np.exp(-0.25 * (q4(a) + q4(b) - q4(v) - q4(v1)))
print("theta", theta, "squares", q2(v) + q2(v1), q2(a) + q2(b), "fourth", q4(v) + q4(v1), q4(a) + q4(b), "ratio", ratio)
assert np.isclose(theta, 45) and np.isclose(ratio, np.e ** 2) and round(ratio, 2) == 7.39

# exercise
v, v1 = np.array([3., 0, 0]), np.array([-1., 0, 0])
e = np.array([.5, 3 ** .5 / 2, 0])
a, b = collide(v, v1, e)
r = np.exp(-0.1 * (q4(a) + q4(b) - q4(v) - q4(v1)))
print("exercise", a, b, q2(a), q2(b), q4(a) + q4(b), q4(v) + q4(v1), r)
assert np.isclose(q2(a), 7) and np.isclose(q2(b), 3) and np.isclose(r, np.exp(2.4)) and round(r, 2) == 11.02

# Kirchhoff's normalisation (31.69): radial integral of A exp(-v^2/alpha^2)
alpha = 1.3
x = np.linspace(0, 20, 200001)
I = np.sum(4 * np.pi * x ** 2 * np.exp(-x ** 2 / alpha ** 2)) * (x[1] - x[0])
assert np.isclose(I * (alpha * np.pi ** .5) ** -3, 1)

# (31.77), (31.78): cycles with shared states, one coefficient per cycle
n = 7
cycles = [([(0, 1), (2, 3), (4, 5)], 1.0), ([(0, 2), (1, 4)], 0.6), ([(3, 6), (5, 0), (2, 4), (1, 6)], 1.7)]


def rate(w):
    d = np.zeros(n)
    bound = 0.0
    for pairs, C in cycles:
        W = [w[i] * w[j] for i, j in pairs]
        for k, (i, j) in enumerate(pairs):
            i2, j2 = pairs[(k + 1) % len(pairs)]
            r = C * W[k]
            for s in (i, j):
                d[s] -= r
            for s in (i2, j2):
                d[s] += r
    return d


def dH_formula(w):
    out = 0.0
    for pairs, C in cycles:
        W = [w[i] * w[j] for i, j in pairs]
        term = C * sum(W[k] * np.log(W[(k + 1) % len(W)] / W[k]) for k in range(len(W)))
        assert term <= 1e-12
        out += term
    return out


for _ in range(200):
    w = rng.uniform(0.01, 3, n)
    assert np.isclose(rate(w) @ (np.log(w) + 1), dH_formula(w))
w = rng.uniform(0.2, 2, n)
H0 = prev = w @ np.log(w)
for step in range(200000):
    w = w + 0.002 * rate(w)
    H = w @ np.log(w)
    assert H <= prev + 1e-9
    prev = H
spread = [np.ptp([w[i] * w[j] for i, j in p]) for p, _ in cycles]
print("H", H0, "->", prev, "spread of products in each cycle", max(spread))
assert max(spread) < 1e-8 and np.abs(rate(w)).max() < 1e-8

# a cycle of three: steady with all products equal, one-way traffic
w = np.array([2., .5, 1., 1., .25, 4.])
W = [w[0] * w[1], w[2] * w[3], w[4] * w[5]]
assert np.allclose(W, 1)

# premise (c) at one instant only: even non-Maxwell law, forward and backward rates differ by 7.39
f = lambda w: np.exp(-0.25 * q4(w))
v, v1, e = np.array([2., 0, 0]), np.zeros(3), np.array([1., 1, 0]) / 2 ** .5
a, b = collide(v, v1, e)
assert np.isclose(f(a) * f(b) / (f(v) * f(v1)), np.e ** 2)
# the reversal proof without even velocities: a drifting Maxwell law is steady, not even, and obeys (31.62)
g = lambda w: np.exp(-np.sum((w - np.array([.7, -.2, .4])) ** 2))
x, y = collide(v, v1, e)
assert not np.isclose(g(v), g(-v)) and np.isclose(g(x) * g(y), g(v) * g(v1))
assert np.isclose(g(-(-x)) * g(-(-y)), g(v) * g(v1))          # (31.73) with f_rev(u) = f(-u)
print("PASS")
