"""Section 37.5: coin game, persistent walk, the quotient 64/27, printed numbers."""
import math
import random
from math import comb, pi, sqrt

# 1. coin game: exact mean excess, mean square, large-n form
for n in (2, 10, 100, 200):
    mean_abs = sum(comb(n, m) * abs(2 * m - n) for m in range(n + 1)) / 2**n
    assert abs(mean_abs - n * comb(n, n // 2) / 2**n) < 1e-9
    assert sum(comb(n, m) * (2 * m - n) ** 2 for m in range(n + 1)) == n * 2**n
    if n == 100:
        print("n=100 exact", round(mean_abs, 3), "asymptotic", round(sqrt(2 * n / pi), 3))
for n, printed in ((1e16, 1e8), (1e20, 1e10)):
    v = sqrt(2 * n / pi)
    assert 0.5 < v / printed < 1.5
    print(f"excess for n={n:.0e}: {v:.2e}")


# 2. persistent walk: N segments, p = cos(eps)
def closed(N, p):
    return N * (1 + p) / (1 - p) - 2 * p * (1 - p**N) / (1 - p) ** 2


def paper_8(n, p):  # the paper's (8): n + 1 segments
    return n * (1 + p) / (1 - p) + (1 - 2 * p - p * p + 2 * p ** (n + 2)) / (1 - p) ** 2


def paper_9(n, d):
    return 2 * n / d + 1 - n - 2 * ((1 - d) ** 2 - (1 - d) ** (n + 2)) / d**2


for p in (-0.5, 0.0, 0.3, 0.9, 0.99):
    for N in (1, 2, 5, 40):
        direct = sum(p ** abs(i - j) for i in range(N) for j in range(N))
        assert abs(direct - closed(N, p)) < 1e-7
        assert abs(paper_8(N - 1, p) - closed(N, p)) < 1e-7
        assert abs(paper_9(N - 1, 1 - p) - closed(N, p)) < 1e-6
        if N > 1:
            step = 1 + 2 * p * (1 - p ** (N - 1)) / (1 - p)
            assert abs(closed(N, p) - closed(N - 1, p) - step) < 1e-7

# Monte Carlo in three dimensions, free azimuth
random.seed(1906)


def walk(N, eps):
    ux, uy, uz = 0.0, 0.0, 1.0
    x = y = z = 0.0
    ce, se = math.cos(eps), math.sin(eps)
    for _ in range(N):
        x, y, z = x + ux, y + uy, z + uz
        # two unit vectors perpendicular to u
        if abs(uz) < 0.9:
            ax, ay, az = -uy, ux, 0.0
        else:
            ax, ay, az = 0.0, -uz, uy
        r = sqrt(ax * ax + ay * ay + az * az)
        ax, ay, az = ax / r, ay / r, az / r
        bx, by, bz = uy * az - uz * ay, uz * ax - ux * az, ux * ay - uy * ax
        f = random.uniform(0, 2 * pi)
        cf, sf = math.cos(f), math.sin(f)
        ux, uy, uz = (ce * ux + se * (cf * ax + sf * bx),
                      ce * uy + se * (cf * ay + sf * by),
                      ce * uz + se * (cf * az + sf * bz))
    return x * x + y * y + z * z


N, eps, T = 40, 0.5, 20000
mc = sum(walk(N, eps) for _ in range(T)) / T
exact = closed(N, math.cos(eps))
print("walk N=40 eps=0.5: simulated", round(mc, 1), "exact", round(exact, 1))
assert abs(mc / exact - 1) < 0.03

# limits
N, d = 1000, 1e-5
assert abs(sqrt(closed(N, 1 - d)) / (N * (1 - N * d / 6)) - 1) < 1e-4
N, d = 10**7, 1e-3
assert abs(closed(N, 1 - d) / (2 * N / d) - 1) < 1e-2

# 3. the quotient of the two frictions, per collision, in units of m/M
d_walk, d_s15 = 9 / 32, 2 / 3
assert abs((3 / 4) ** 2 / 2 - d_walk) < 1e-15
assert abs(d_s15 / d_walk - 64 / 27) < 1e-12
assert abs((4 / 3) ** 3 - 64 / 27) < 1e-12
assert abs((8 / 3) / sqrt(3) - sqrt(64 / 27)) < 1e-12          # (15) over (21)
assert abs(8 * sqrt(2) / (3 * sqrt(3)) / sqrt(2) - sqrt(64 / 27)) < 1e-12  # (23) over (18)
assert abs(8 * sqrt(2) / (3 * sqrt(3)) / sqrt(6 * pi) - 8 / (9 * sqrt(pi))) < 1e-12
# p. 778: D = (32/243) m c^2/(pi mu R); Einstein D = m c^2/(18 pi mu R)
assert abs((32 / 243) / (1 / 18) - 64 / 27) < 1e-12
print("64/27 =", round(64 / 27, 3), " root", round(sqrt(64 / 27), 3), " inverse root", round(sqrt(27 / 64), 3))
print("sqrt(3pi/8) =", round(sqrt(3 * pi / 8), 4), " sqrt(2pi/8) =", round(sqrt(2 * pi / 8), 4))

# 4. modern count: drag on a heavy mirror sphere, F = pi a^2 N m <|u-V|(u-V)>
#    Maxwell velocities with unit variance per axis; expected -(4/3) cbar V
V, ds = 1e-4, 0.01
nodes = [-0.906179845938664, -0.538469310105683, 0.0, 0.538469310105683, 0.906179845938664]
wts = [0.236926885056189, 0.478628670499366, 0.568888888888889, 0.478628670499366, 0.236926885056189]
F = 0.0
for i in range(1200):
    s = (i + 0.5) * ds
    weight = 4 * pi * s * s * math.exp(-s * s / 2) / (2 * pi) ** 1.5 * ds
    for mu, w in zip(nodes, wts):
        rel = sqrt(s * s - 2 * s * mu * V + V * V)
        F += weight * w / 2 * rel * (s * mu - V)
cbar = sqrt(8 / pi)
print("drag coefficient over cbar:", round(-F / V / cbar, 4))
assert abs(-F / V / cbar - 4 / 3) < 1e-3

# 5. numbers of the paper
k = 1.380649e-16
m_w, M = 3.0e-23, pi / 6 * 1e-12          # water molecule; sphere of diameter 1e-4 cm, density 1
C = sqrt(3 * k * 293 / M)
print("equipartition speed cm/s:", round(C, 3), " over 3e-4:", round(C / 3e-4))
assert 0.4 < C < 0.55
kT, mu = k * 293, 0.0100
L = lambda R: sqrt(64 / 27 * kT / (pi * mu * R))
print(f"(25), R=0.5e-4: {L(0.5e-4):.3e}; R=1e-4: {L(1e-4):.3e}; Einstein R=0.5e-4: {sqrt(kT / (pi * mu * 0.5e-4)):.3e}; print 1.8e-4")
div = pi * sqrt(10) / 4
print("divisor", round(div, 3), "Exner/divisor:", [f"{v / div:.2e}" for v in (2.7e-4, 3.3e-4, 3.8e-4)])
ratio_T = sqrt((344 / 293) * (1.002 / 0.40))
print("71 C over 20 C from (25):", round(ratio_T, 2))
# The divisor of section 18: sqrt(10) from the time steps, pi/4 from the projection (p. 764, 4/pi)
assert abs(pi * sqrt(10) / 4 - sqrt(10) / (4 / pi)) < 1e-12 and 2.47 < pi * sqrt(10) / 4 < 2.49

print("PASS")
