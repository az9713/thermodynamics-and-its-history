"""Checks for section 36.9 (Salzburg, 21 September 1909: the mirror). Writes no file."""
from math import exp, pi, sqrt, expm1

h_k = 4.866e-11
c = 3e10
k = 1.346e-16
h = h_k * k

def close(a, b, rel=1e-6):
    assert abs(a - b) <= rel * max(abs(a), abs(b)), (a, b)

A = lambda nu: 8 * pi * h * nu**3 / c**3
planck = lambda nu, T: A(nu) / expm1(h_k * nu / T)
wien = lambda nu, T: A(nu) * exp(-h_k * nu / T)
equal = lambda nu, T: 8 * pi * nu**2 * k * T / c**3
cube = lambda nu, T: 1e-55 * nu**3

def force_per_area_dnu(u, nu, beta, n=4000):
    """momentum per unit area, time and band on a moving mirror, plate frame,
    exact relativistic Doppler and I/nu^3 invariant; midpoint rule in mu'."""
    g = 1 / sqrt(1 - beta**2)
    tot = 0.0
    for i in range(n):
        mu = -1 + (i + 0.5) * 2 / n
        D = g * (1 + beta * mu)                 # nu_lab = D * nu'
        I = c / (4 * pi) * u(nu * D) / D**3
        tot += 2 * I / c * mu * abs(mu) * 2 * pi * (2 / n)
    return tot

def gamma_formula(u, nu):
    d = nu * 1e-6
    du = (u(nu + d) - u(nu - d)) / (2 * d)
    return 3 / (2 * c) * (u(nu) - nu / 3 * du)

# 1. angular integrals
n = 200000
I1 = sum(2 * pi * m**2 * abs(m) * (2 / n) for m in (-1 + (i + 0.5) * 2 / n for i in range(n)))
I2 = sum(2 * pi * m**3 * (1 / n) for m in ((i + 0.5) / n for i in range(n)))
close(I1, pi); close(I2, pi / 2)

# 2. friction formula against the direct force, three thermal spectra
T, beta = 1700.0, 1e-4
for nu in (1e13, 1e14, 6e14):
    for f in (planck, wien, equal):
        u = lambda x, f=f: f(x, T)
        F = force_per_area_dnu(u, nu, beta)
        close(-F / (beta * c), gamma_formula(u, nu), 1e-3)

# 3. spectrum ~ nu^3: no force at any speed
u3 = lambda x: cube(x, T)
for b in (1e-4, 0.3, 0.9):
    F = force_per_area_dnu(u3, 6e14, b)
    scale = u3(6e14)
    assert abs(F) < 1e-8 * scale, (b, F / scale)

# 4. 2 Gamma k T gives (1/c)[h nu u + c^3 u^2/(8 pi nu^2)]; Wien first term, equal shares second
for nu in (1e13, 6e14):
    B1 = lambda u: h * nu * u / c
    B2 = lambda u: c**2 * u**2 / (8 * pi * nu**2)
    for f, want in ((planck, lambda u: B1(u) + B2(u)), (wien, B1), (equal, B2)):
        g = gamma_formula(lambda x, f=f: f(x, T), nu)
        close(2 * g * k * T, want(f(nu, T)), 1e-5)
    # waves alone against the friction of Planck's law
    u = planck(nu, T)
    close(B2(u) / (B1(u) + B2(u)), exp(-h_k * nu / T))

# 5. stationary mean square: p' = (1-a)p + D
for a in (0.5, 0.01):
    p2, D2 = 0.0, 1.0
    for _ in range(100000):
        p2 = (1 - a)**2 * p2 + D2
    close(D2, p2 * (2 * a - a * a))
    close(D2 / (2 * a * p2), 1 - a / 2)

# 6. second proof: modes on both faces
for nbar in (1e-7, 1.0, 50.0):
    nu, area, tau, dnu = 6e14, 2.0, 3.0, 1e12
    m = 20000
    var = 0.0
    for i in range(m):
        mu = (i + 0.5) / m
        modes_per_mu = 2 * nu**2 / c**3 * 2 * pi * dnu * c * mu * area * tau
        var += 2 * modes_per_mu * (2 * h * nu * mu / c)**2 * (nbar + nbar**2) / m
    u = 8 * pi * h * nu**3 * nbar / c**3
    close(var, (h * nu * u + c**3 * u**2 / (8 * pi * nu**2)) * area * tau * dnu / c, 1e-6)

# 7. numbers
nu = c / 5e-5
x = h_k * nu / 1700
print("ratio", expm1(x), "printed/recomputed", 6.5e7 / expm1(x))
close(expm1(x), 2.87e7, 2e-3)
x_mod = 6.626e-34 / 1.3807e-23 * (2.998e8 / 0.5e-6) / 1700
print("ratio, modern constants", expm1(x_mod)); close(expm1(x_mod), 2.26e7, 1e-2)
q = h * nu / c
print("h", h, "momentum of one quantum", q, "waves 1e5:", 1e5 * 5e-5, "cm")
close(q, 1.3e-22, 1e-2)
print("waves-alone share", exp(-x)); close(exp(-x), 3.5e-8, 1e-2)

# 8. Planck friction is positive: u/nu^3 decreases
for nu in (1e12, 1e13, 1e14, 1e15):
    assert gamma_formula(lambda s: planck(s, 1700), nu) > 0

# 9. a spectrum rising faster than nu^3 gives a negative coefficient
assert gamma_formula(lambda s: 1e-70 * s**4, 1e14) < 0

print("PASS")
