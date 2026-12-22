"""Numbers and test examples of section 31.5 (energetics, 1895-96). Ends with PASS."""
import math, datetime as dt

R = 8.314462618          # J/(mol K)
G = 9.80665              # m/s^2
def close(a, b, tol): assert abs(a - b) <= tol, (a, b)

def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))

# dates and counts
assert 71 - 39 + 1 == 33 and 78 - 72 + 1 == 7          # pages of Boltzmann's and Planck's papers
assert 1944 - 1895 == 49 and 1945 - 1895 == 50         # recollections
assert dt.date(1895, 9, 17).weekday() == 1             # Tuesday
assert dt.date(1895, 9, 19).weekday() == 3             # Thursday
assert dt.date(1895, 9, 20).weekday() == 4             # Friday

# (31.241): Carnot cycle, integrated leg by leg; adiabats by RK4, also for C_V that depends on T
def adiabat_end(cv, T_a, V_a, T_b, n=4000):
    """V at T_b on the adiabat: d(ln V)/dT = -C_V/(R T). Returns V_b."""
    f = lambda T: -cv(T) / (R * T)
    return V_a * math.exp(simpson(f, T_a, T_b, n))

def carnot(cv, T2, T1, r, V1=1e-2):
    V2 = r * V1
    V3 = adiabat_end(cv, T2, V2, T1)
    V4 = adiabat_end(cv, T2, V1, T1)
    close(V3 / V4, r, 1e-9)
    iso2 = simpson(lambda V: R * T2 / V, V1, V2)
    ad1 = simpson(cv, T1, T2)                          # p dV = -C_V dT, T2 -> T1
    iso1 = simpson(lambda V: R * T1 / V, V3, V4)
    ad2 = -simpson(cv, T1, T2)
    return iso2 + ad1 + iso1 + ad2

T2, T1, r = 373.15, 273.15, 2.0
W = R * (T2 - T1) * math.log(r)
for cv in (lambda T: 1.5 * R, lambda T: 2.5 * R + 0.004 * T):
    close(carnot(cv, T2, T1, r), W, 1e-6)
close(W, 576.3, 0.05)
# (31.242): Schwarz test fails
p = lambda T, V: R * T / V
close((p(300 + 1e-3, 0.02) - p(300 - 1e-3, 0.02)) / 2e-3, R / 0.02, 1e-6)
assert R / 0.02 != 0
# Heat around the same cycle: oint dQ = oint p dV (U is a function of state)
Q_in, Q_out = R * T2 * math.log(r), R * T1 * math.log(r)
close(Q_in - Q_out, W, 1e-9)

# (31.243): two paths between (300 K, V) and (300 K, 2V), one mole monatomic
T, cv = 300.0, 1.5 * R
W_iso = R * T * math.log(2)
T_ad = T * 2 ** (-R / cv)
W_ad = cv * (T - T_ad)                                 # adiabat, then isochore (no work)
close(W_iso, 1728.9, 0.05); close(T_ad, 188.99, 0.005); close(W_ad, 1384.5, 0.05)
close(W_iso - W_ad, 344, 0.5)
F = lambda T, V: cv * T - T * (cv * math.log(T) + R * math.log(V))
close(-(F(T, 2) - F(T, 1)), W_iso, 1e-6)               # isothermal work = -dF
close(-cv * (T_ad - T), W_ad, 1e-9)                    # adiabatic work = -dU
# (31.244): E_vol = C - R T ln(v/v0)
Ev = lambda T, v: 100.0 - R * T * math.log(v)
close(Ev(T, 2) - Ev(T, 1), -W_iso, 1e-9)               # same on both paths, = -work only on the isotherm
assert abs(-(Ev(T, 2) - Ev(T, 1)) - W_ad) > 300
h, T0, v0 = 1e-5, 310.0, 1.7
close((Ev(T0 + h, v0) - Ev(T0 - h, v0)) / (2 * h), -R * math.log(v0), 1e-5)
close((Ev(T0, v0 + h) - Ev(T0, v0 - h)) / (2 * h), -R * T0 / v0, 1e-4)

# (31.245): reversal test on a nonlinear force, and failure with a velocity-dependent force
def rk4(f, y, h, n):
    for _ in range(n):
        k1 = f(y); k2 = f([a + h / 2 * k for a, k in zip(y, k1)])
        k3 = f([a + h / 2 * k for a, k in zip(y, k2)]); k4 = f([a + h * k for a, k in zip(y, k3)])
        y = [a + h / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(y, k1, k2, k3, k4)]
    return y

def round_trip(f):
    y0 = [1.0, 0.2, -0.3, 0.7]                         # x, y, vx, vy
    y1 = rk4(f, y0, 1e-3, 3000)
    y2 = rk4(f, [y1[0], y1[1], -y1[2], -y1[3]], 1e-3, 3000)
    return max(abs(y2[0] - y0[0]), abs(y2[1] - y0[1]), abs(y2[2] + y0[2]), abs(y2[3] + y0[3]))

force = lambda x, y: (-x - x ** 3 - 0.5 * y, -y - 0.5 * x)
assert round_trip(lambda s: [s[2], s[3], *force(s[0], s[1])]) < 1e-8
mag = lambda s: [s[2], s[3], force(s[0], s[1])[0] + s[3], force(s[0], s[1])[1] - s[2]]
assert round_trip(mag) > 0.1                           # the premise is needed
# Z = m x.v for a free particle rises in every motion (odd in v)
for x, v in ((-5.0, 2.0), (3.0, -1.0), (0.0, 0.5)):
    Z = lambda t: (x + v * t) * v
    assert Z(1) > Z(0) and Z(-1) < Z(0)

# friction: -kinetic energy is even in v and rises, so the force premise is needed
damped = rk4(lambda s: [s[1], -0.7 * s[1]], [0.0, 2.0], 1e-3, 1000)
assert -0.5 * damped[1] ** 2 > -0.5 * 2.0 ** 2

# (31.246): U-tube and two bodies
close(2 * math.pi * math.sqrt(1.0 / (2 * G)), 1.419, 0.0005)
C, K = 500.0, 2.0
def bodies(s):
    q = K * (s[0] - s[1]); return [-q / C, q / C]
a = [400.0, 300.0]; t = 200.0
b = rk4(bodies, a, t / 2000, 2000)
close(b[0] - b[1], 100 * math.exp(-2 * K * t / C), 1e-6)
close(b[0] + b[1], 700, 1e-9)
dS = lambda s: K * (s[0] - s[1]) ** 2 / (s[0] * s[1])  # (31.247)
S = lambda s: C * (math.log(s[0]) + math.log(s[1]))
e = 1e-3
close((S(rk4(bodies, a, e, 1)) - S(a)) / e, dS(a), 1e-3)
close(100 / 300 - 100 / 400, 0.0833, 5e-5)

# (31.248): b x v does no work
def dot(u, v): return sum(i * j for i, j in zip(u, v))
def cross(u, v): return (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0])
assert dot(cross((1.0, 2.0, 3.0), (-4.0, 5.0, 0.5)), (-4.0, 5.0, 0.5)) == 0
# circle at constant speed with F = 0 keeps the energy
for t in (0.0, 1.0, 2.5):
    close(math.hypot(-math.sin(t), math.cos(t)), 1.0, 1e-12)
# (31.249): rest in a uniform field satisfies the per-coordinate balance, not Newton
m, xd, xdd, X = 1.0, 0.0, 0.0, G
assert xd * (m * xdd - X) == 0 and m * xdd - X != 0

# (31.251): free expansion, one mole doubling at 300 K
TdS = T * R * math.log(2)
close(TdS, 1728.9, 0.05)
assert 0 <= TdS - 0.0                                  # right side with p_ext = 0 (dU = 0), strict
assert 0 < TdS
close(TdS - W_iso, 0, 1e-9)                            # with the gas pressure

# (31.252): drum
tot = math.comb(100, 50)
close(tot / 1e29, 1.009, 0.0005)
P = lambda k: math.comb(50, k) * math.comb(50, 50 - k) / tot
close(sum(P(k) for k in range(51)), 1, 1e-12)
close(sum(P(k) for k in range(20, 31)), 0.973, 0.0005)
assert math.comb(50, 50) * math.comb(50, 0) == 1

# exercise: two isotherms and two constant-volume lines
W_st = simpson(lambda V: R * T2 / V, 1, r) + simpson(lambda V: R * T1 / V, r, 1)
close(W_st, W, 1e-9)
q_c, q_s = Q_in, Q_in + 1.5 * R * (T2 - T1)
close(q_c, 2150.5, 0.05); close(q_s, 3397.7, 0.05)
close(W / q_c, 0.268, 0.0005); close(W / q_c, 1 - T1 / T2, 1e-12); close(W / q_s, 0.170, 0.0005)

print(f"Wcycle {W:.2f}  Wiso {W_iso:.2f}  Wad {W_ad:.2f}  Tad {T_ad:.3f}  C(100,50) {tot:.4e}  "
      f"P20-30 {sum(P(k) for k in range(20, 31)):.5f}  qs {q_s:.2f}")
print("PASS")
