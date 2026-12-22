"""Checks for section 36.8 (Bern, January 1909: the energy fluctuation). Writes no file."""
from math import exp, log, pi, sqrt, expm1

h_k = 4.866e-11          # h/k in s*deg, Planck's value used by Einstein's beta
c = 3e10                 # cm/s
k = 1.346e-16            # (34.361)
h = h_k * k

def close(a, b, rel=1e-6):
    assert abs(a - b) <= rel * max(abs(a), abs(b)), (a, b)

A = lambda nu: 8 * pi * h * nu**3 / c**3
planck = lambda nu, T: A(nu) / expm1(h_k * nu / T)
B = lambda nu, u: h * nu * u + c**3 * u**2 / (8 * pi * nu**2)
invT = lambda nu, u: (k / (h * nu)) * log(1 + A(nu) / u)

# 1. second derivative of the entropy, and kT^2 du/dT
for nu, T in [(6e14, 1700), (2.4e13, 1700), (1e12, 300), (6e14, 6000)]:
    u = planck(nu, T)
    d = u * 1e-5
    close((invT(nu, u + d) - invT(nu, u - d)) / (2 * d), -k / B(nu, u), 1e-6)
    close(1 / invT(nu, u), T)
    t = T * 1e-5
    close(k * T**2 * (planck(nu, T + t) - planck(nu, T - t)) / (2 * t), B(nu, u), 1e-6)

# 2. finite whole volume: 1/V + 1/(V0-V) gives the factor 1 - V/V0
for V, V0 in [(1.0, 2.0), (1.0, 1e3), (3.0, 4.0)]:
    close(1 / (1 / V + 1 / (V0 - V)), V * (1 - V / V0))

# 3. Wien's formula gives the first term only; the law (36.1) the second only
nu = 6e14
for u in [1e-20, 1e-15]:
    d = u * 1e-5
    wien = lambda w: (k / (h * nu)) * log(A(nu) / w)
    close((wien(u + d) - wien(u - d)) / (2 * d), -k / (h * nu * u), 1e-6)
    eq = lambda w: 8 * pi * nu**2 * k / (c**3 * w)
    close((eq(u + d) - eq(u - d)) / (2 * d), -8 * pi * nu**2 * k / (c**3 * u**2), 1e-6)

# 4. one mode with energies n h nu: mean q/(1-q), variance nbar + nbar^2
for q in [0.1, 0.5, 0.9]:
    p = [(1 - q) * q**n for n in range(2000)]
    m1 = sum(n * w for n, w in enumerate(p))
    m2 = sum(n * n * w for n, w in enumerate(p))
    close(m1, q / (1 - q))
    close(m2 - m1**2, m1 + m1**2)

# 5. Gaussian amplitudes: <x^4>=3s^4 gives variance of x^2+y^2 = mean^2
s2 = 1.7
mean, second = 2 * s2, 3 * s2**2 + 2 * s2 * s2 + 3 * s2**2
close(second - mean**2, mean**2)

# 6. a classical field (not Gaussian) with the same variance as (36.421), one mode:
#    energy 0 with probability 1-p, else exponential with mean m
for n in [1e-6, 0.3, 1.0, 40.0]:
    U, hv = n, 1.0
    p = 2 * n / (2 * n + 1)
    m = U / p
    assert 0 < p < 1
    close(p * 2 * m**2 - (p * m)**2, hv * U + U**2)

# 7. dimensions: sigma^a lambda^b V dlambda = energy^2 ; sigma = energy/length^4
a = 2                           # energy power
b = 4 * a - 3 - 1               # length power must cancel
assert (a, b) == (2, 4)
u, dnu, V = 1.3e-16, 6e12, 2.0
sig, lam, dlam = u * nu**2 / c, c / nu, c * dnu / nu**2
close(sig * dlam, u * dnu)
close(sig**2 * lam**4 * V * dlam, c**3 * u**2 * V * dnu / nu**2)

# 8. numbers of the text
x = h_k * 6e14 / 1700
ratio = expm1(x)
print("x", x, "ratio first/second", ratio)
close(x, 17.17, 1e-3); close(ratio, 2.87e7, 2e-3)
for T in (1700, 300):
    l = c * h_k / (T * log(2))
    print("equal terms at", T, "deg:", l * 1e4, "micron")
close(c * h_k / (1700 * log(2)) * 1e4, 12.4, 2e-3)
close(c * h_k / (300 * log(2)) * 1e4, 70.2, 2e-3)

V, nu0, dnu = 1e-3, 6e14, 6e12
Z = 8 * pi * nu0**2 * V * dnu / c**3
nbar = 1 / ratio
N = Z * nbar
print("modes", Z, "nbar", nbar, "quanta", N, "rms first", 1 / sqrt(N), "rms second", 1 / sqrt(Z))
close(Z, 2.0e9, 1e-2); close(N, 70, 1e-2); close(1 / sqrt(N), 0.12, 1e-2); close(1 / sqrt(Z), 2.2e-5, 2e-2)
close(sqrt(1 / N + 1 / Z), 1 / sqrt(N), 1e-6)
close(sqrt(Z / N), 5400, 1e-2)
close(1700 * log(2) / h_k, 2.42e13, 2e-3)
print("energy", N * h * nu0, "erg", "V/lambda^3", V / (c / nu0)**3, "V^(1/3) dnu/c", V**(1/3) * dnu / c)

# premise (v): V large against lambda^3 does not give small deviations. Data above, V = 0.01 mm^3.
small = 1e-5
assert abs(small / (c / nu0)**3 / 8e7 - 1) < 0.01
few = Z * (small / V) * nbar
assert few < 1 and 1 / sqrt(few) > 1   # root mean square deviation larger than the mean

# 9. the sign of the print: sigma'' < 0, so exp(-sigma''e^2/(2k)) grows
s2d = -k / (B(6e14, planck(6e14, 1700)) * V * dnu)
assert s2d < 0 and -0.5 * s2d / k > 0

# 10. the dimensional remark of p. 192
e2c = (4.69e-10)**2 / c
print("e^2/c", e2c, "h/(e^2/c) with printed values", 6e-27 / 7e-30)
close(e2c, 7.3e-30, 1e-2)

# 11. ratio first/second = 8 pi h nu^3/(c^3 u), unbounded as nu grows at fixed T
for nu in (1e13, 6e14, 1e15):
    u = planck(nu, 1700)
    close(h * nu * u / (c**3 * u**2 / (8 * pi * nu**2)), expm1(h_k * nu / 1700))
assert expm1(h_k * 1e16 / 1700) > 1e100

print("PASS")
