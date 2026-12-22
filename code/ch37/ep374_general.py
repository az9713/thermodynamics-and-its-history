"""Numbers and checks of section 37.4 (one law for every parameter). Writes no file."""
from math import pi, sqrt, exp, erfc, degrees, cos, sin

def near(a, b, rel=1e-3):
    assert abs(a - b) <= rel * abs(b), (a, b)

R = 8.31e7                      # erg/K, as printed on p. 378
N = 4e23                        # as printed on p. 378
k = R / N

# 1. flux balance: n2 - n3 = -(1/2) F'(a0) <D^2> for an even step law (Gaussian test)
s = 1e-3                        # width of the thermal step
F = lambda a: exp(-1.7 * a)     # equilibrium density, slope -1.7 F
chi = lambda d: 0.5 * erfc(d / (s * sqrt(2)))   # tail of the step law
a0, n, top = 0.3, 4000, 8 * s
h = top / n
diff = sum((F(a0 - (i + .5) * h) - F(a0 + (i + .5) * h)) * chi((i + .5) * h) for i in range(n)) * h
near(diff, -0.5 * (-1.7 * F(a0)) * s * s, 1e-4)

# 1b. first term left out of n2 - n3: minus the third derivative of F at a0, times <D^4>/24 (Gaussian step, <D^4> = 3 s^4)
s1b = 0.1
chi1 = lambda d: 0.5 * erfc(d / (s1b * sqrt(2)))
top1 = 10 * s1b; h1 = top1 / n
diff1 = sum((F(a0 - (i + .5) * h1) - F(a0 + (i + .5) * h1)) * chi1((i + .5) * h1) for i in range(n)) * h1
rest = diff1 - (-0.5 * (-1.7 * F(a0)) * s1b ** 2)
near(rest, -((-1.7) ** 3 * F(a0)) * 3 * s1b ** 4 / 24, 1e-2)

# 1c. A(r) for the distance r: the radial shift X -> X (1 + s/r) keeps no volume element
def jac(f, X, e=1e-6):
    m_ = []
    for j in range(3):
        P = list(X); M_ = list(X); P[j] += e; M_[j] -= e
        m_.append([(p_ - q_) / (2 * e) for p_, q_ in zip(f(P), f(M_))])
    (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = m_
    return a1 * (b2 * c3 - b3 * c2) - a2 * (b1 * c3 - b3 * c1) + a3 * (b1 * c2 - b2 * c1)
X0, sh = (0.4, -1.1, 0.7), 0.3
r0 = sqrt(sum(c * c for c in X0))
near(jac(lambda P: [c * (1 + sh / sqrt(sum(d * d for d in P))) for c in P], X0), (1 + sh / r0) ** 2, 1e-7)
near(jac(lambda P: [c + d for c, d in zip(P, (sh, 0.2, -0.5))], X0), 1.0, 1e-7)

# 2. body on a spring, p. 374: stiffness for rms 1e-4 cm at T = 300
for NN in (4e23, 5e23, 6e23):
    print("spring stiffness, N=%.0e: %.2e dyn/cm" % (NN, R / NN * 300 / 1e-8))
near(R / 4e23 * 300 / 1e-8, 6.23e-6)
near(R / 6e23 * 300 / 1e-8, 4.16e-6, 3e-3)

# 3. height scale, this book's example: a = 0.5 um, excess density 0.1 g/cm^3, T = 290
a, drho, g, T = 5e-5, 0.1, 981.0, 290.0
h0 = k * T / (4 / 3 * pi * a**3 * drho * g)
print("height scale: %.2f um (a = 0.5 um)" % (h0 * 1e4))
near(h0 * 1e4, 11.73, 1e-3)
near(k * T / (4 / 3 * pi * (10 * a)**3 * drho * g), h0 / 1000)

# 4. rotating sphere: torque from the traction -3 eta w sin(theta), radius a
eta, w, m = 0.0135, 1.0, 2000
q = pi / m
torque = sum((a * sin((i + .5) * q)) * (3 * eta * w * sin((i + .5) * q)) *
             2 * pi * a * a * sin((i + .5) * q) for i in range(m)) * q
near(torque, 8 * pi * eta * a**3 * w, 1e-5)
# the velocity u = w x r a^3/r^3 is harmonic and free of divergence (finite differences)
def u(x, y, z):
    r3 = (x * x + y * y + z * z) ** 1.5
    return (-y / r3, x / r3, 0.0)
p, e = (1.1, 0.7, -0.4), 1e-3
def shift(i, d):
    q_ = list(p); q_[i] += d; return u(*q_)
for c in range(3):
    lap = sum(shift(i, e)[c] - 2 * u(*p)[c] + shift(i, -e)[c] for i in range(3)) / e**2
    assert abs(lap) < 1e-5, lap
assert abs(sum((shift(i, e)[i] - shift(i, -e)[i]) / (2 * e) for i in range(3))) < 1e-5

# 5. rotation angles
def rot(a, t, eta):
    return sqrt(k * T * t / (4 * pi * eta * a**3))
print("0.5 um, 1 s: %.1f deg (eta .0135), %.1f deg (eta .011)" %
      (degrees(rot(5e-5, 1, .0135)), degrees(rot(5e-5, 1, .011))))
print("0.5 mm, 1 s: %.2f arcsec; 1 h: %.2f arcmin" %
      (degrees(rot(.05, 1, .0135)) * 3600, degrees(rot(.05, 3600, .0135)) * 60))
near(degrees(rot(5e-5, 1, .0135)), 96.6, 2e-3)
near(degrees(rot(5e-5, 1, .011)), 107.0, 2e-3)
near(degrees(rot(.05, 1, .0135)) * 3600, 11.0, 2e-2)
near(degrees(rot(.05, 3600, .0135)) * 60, 11.0, 2e-2)

# 6. relaxation time m/Gamma, sphere alone, a = 0.5 um, density 1, eta = 0.01
mass = 4 / 3 * pi * a**3
Gam = 6 * pi * 0.01 * a
tau = mass / Gam
print("m/Gamma = %.3e s; Gamma = %.3e g/s; mass = %.3e g" % (tau, Gam, mass))
near(tau, 2 * a * a / (9 * 0.01))
near(tau, 5.56e-8, 2e-3)

# 7. friction and random force: <x^2> against the long-time law
ratio = lambda s_: 1 - (1 - exp(-s_)) / s_          # s_ = t/(m/Gamma)
print("ratio at 10 and 100 relaxation times: %.4f %.4f" % (ratio(10), ratio(100)))
near(ratio(10), 0.9000, 1e-4)
near(ratio(100), 0.99, 1e-4)
near(ratio(1e-4), 1e-4 / 2, 1e-4)      # ballistic limit (kT/m) t^2
# double integral of the velocity correlation exp(-|s-s'|) over (0,t)^2
t, n = 3.0, 600
h = t / n
dbl = sum((n - abs(d)) * exp(-abs(d) * h) for d in range(-n + 1, n)) * h * h
near(dbl, 2 * (t - 1 + exp(-t)), 1e-5)
# stationarity of the velocity: strength 2 Gamma kT keeps <v^2> = kT/m
v2 = lambda s_, q_: exp(-2 * s_) + q_ / 2 * (1 - exp(-2 * s_))   # units m = Gamma = kT = 1
near(v2(1.3, 2.0), 1.0)
assert v2(5, 1.0) < 0.6 and v2(5, 4.0) > 1.9
vth = sqrt(1.380649e-16 * T / mass)
print("thermal speed along one line (modern k): %.3f cm/s" % vth)
near(vth, 0.277, 3e-3)

# 8. exercise: charge through 1 megohm in 1 s at 290 K (SI, modern k and e)
q2 = 2 * 1.380649e-23 * 290 * 1.0 / 1e6
print("<q^2> = %.3e C^2, rms = %.3e C = %.2e electrons" % (q2, sqrt(q2), sqrt(q2) / 1.602e-19))
near(q2, 8.008e-27, 1e-3)
near(sqrt(q2) / 1.602e-19, 5.59e5, 2e-3)
print("PASS")
