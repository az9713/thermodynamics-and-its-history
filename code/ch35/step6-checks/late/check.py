"""Ch35 late task: test Boltzmann's Holode and Ergode relations dQ = 2L dlog s numerically
for one oscillator with chi = k*x**4 (g = 1, N = 1, Delta = const), and the 1904 numbers. Writes no file."""
import math

M = 20000

def holode(h, k):
    X = (60.0 / (h * k)) ** 0.25
    dx = 2 * X / M
    Z = A = B = 0.0
    for i in range(M):
        x = -X + (i + 0.5) * dx
        w = math.exp(-h * k * x**4)
        Z += w; A += k * x**4 * w; B += x**4 * w
    Z *= dx; A *= dx; B *= dx
    L, Phi = 1 / (2 * h), A / Z                      # p. 77: L = N g / 2h, Phi = N mean(chi)
    logs = -0.5 * math.log(h) + math.log(Z) + h * Phi  # p. 78, s
    return L, Phi, B / Z, logs

def ergode(E, k):
    xm = (E / k) ** 0.25
    I_plus = I_minus = C = D = 0.0
    for i in range(M):
        t = -math.pi / 2 + (i + 0.5) * math.pi / M
        x, w = xm * math.sin(t), xm * math.cos(t) * math.pi / M
        psi = E - k * x**4
        I_plus += psi**0.5 * w; I_minus += psi**-0.5 * w
        C += k * x**4 * psi**-0.5 * w; D += x**4 * psi**-0.5 * w
    L, Phi = I_plus / I_minus, C / I_minus            # p. 79
    return L, Phi, D / I_minus, 2 * math.log(I_plus)  # p. 79, entropy log(int psi^{g/2})^{2/g}

def check_holode():
    h, k, dh, dk = 0.7, 1.3, 1e-5, 2e-5
    a, b, m = holode(h - dh, k - dk), holode(h + dh, k + dk), holode(h, k)
    dQ = (b[0] + b[1]) - (a[0] + a[1]) - m[2] * 2 * dk
    return dQ / m[0], 2 * (b[3] - a[3])

def check_ergode():
    E, k, dE, dk = 2.0, 1.3, 1e-4, 2e-4
    a, b, m = ergode(E - dE, k - dk), ergode(E + dE, k + dk), ergode(E, k)
    dQ = (b[0] + b[1]) - (a[0] + a[1]) - m[2] * 2 * dk
    return dQ / m[0], b[3] - a[3]                     # dQ/L = d(entropy)

for name, (lhs, rhs) in (("holode", check_holode()), ("ergode", check_ergode())):
    print(name, lhs, rhs)
    assert abs(lhs - rhs) < 1e-4 * abs(rhs), name
# 1904: 0.42/T against 0.293/T; other printed values, cm degree
print("ratios", 0.42 / 0.293, 0.293 / 0.294 - 1, 0.293 / 0.2898 - 1)
assert abs(2930 * 1e-4 - 0.293) < 1e-12 and abs(2940 * 1e-4 - 0.294) < 1e-12
print("PASS")
