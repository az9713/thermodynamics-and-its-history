"""Numbers of section 35.3. Run: python -X utf8 ep353_spread.py"""
import numpy as np
from math import exp, lgamma, log, sqrt


def near(value, expected, tolerance):
    assert abs(value - expected) <= tolerance, (value, expected)
    return value


def integral(f, x):
    return float((f.sum() - 0.5 * (f[0] + f[-1])) * (x[1] - x[0]))


x = np.linspace(-30.0, 30.0, 600001)


def anharmonic(theta):
    """epsilon = p^2/2 + q^4: mean and mean square of the deviation, each by its own quadrature."""
    fp, fq = np.exp(-x**2 / (2 * theta)), np.exp(-x**4 / theta)
    fp, fq = fp / integral(fp, x), fq / integral(fq, x)
    ep, eq = 0.5 * x**2, x**4
    mp, mq = integral(ep * fp, x), integral(eq * fq, x)
    var = integral((ep - mp) ** 2 * fp, x) + integral((eq - mq) ** 2 * fq, x)
    return mp + mq, var


# (35.121) for a system that is not harmonic
th, h = 1.3, 1e-4
mean, var = anharmonic(th)
near(mean, 0.75 * th, 1e-8)
near(var, 0.75 * th**2, 1e-8)
near(var, th**2 * (anharmonic(th + h)[0] - anharmonic(th - h)[0]) / (2 * h), 1e-6)

# moments of the kinetic energy of n squares (a gamma distribution of shape n/2)
e = np.linspace(0.0, 400.0, 2000001)
for n in (3, 6, 40):
    k = n / 2
    f = np.zeros_like(e)
    f[1:] = np.exp((k - 1) * np.log(e[1:]) - e[1:] - lgamma(k))
    m1 = integral(e * f, e)
    near(m1, k, 1e-5)
    rel = [integral((e - m1) ** h_ * f, e) / m1**h_ for h_ in (2, 3, 4)]
    for got, want in zip(rel, (2 / n, 8 / n**2, 48 / n**3 + 12 / n**2)):
        near(got, want, 1e-4 * want + 1e-6)

# one atom, three squares: share of systems with the kinetic energy within 10 per cent of its mean
f = np.zeros_like(e)
f[1:] = np.exp(0.5 * np.log(e[1:]) - e[1:] - lgamma(1.5))
inside = (e >= 1.35) & (e <= 1.65)
share = integral(f[inside], e[inside])
near(share, 0.0925, 0.0005)
print("one atom, share within 10 per cent: %.3f" % share)

# one gram-molecule of point atoms (N is a later number)
N = 6.02214076e23
rms_mole = near(sqrt(2 / (3 * N)), 1.052e-12, 1e-15)
near(sqrt(2 / 3), 0.816, 1e-3)
near((rms_mole / 1e-6) ** 2, 1.107e-12, 1e-15)
near(sqrt(2 / 20000), 0.01, 1e-15)  # exercise

# the model with two regions of configuration: e1 = 0, e2 = 1, volumes in the ratio exp(n)
def two(n, theta):
    w2 = 1 / (1 + exp(n * (1 / theta - 1)))
    mean = n * theta / 2 + n * w2
    var = n * theta**2 / 2 + n**2 * w2 * (1 - w2)
    return mean, var


def log_z(n, beta):
    return -0.5 * n * log(beta) + np.logaddexp(0.0, n * (1 - beta))


for n, th in ((20, 1.0), (20, 1.1), (50, 0.95)):
    b, h = 1 / th, 1e-4
    mean, var = two(n, th)
    near(-(log_z(n, b + h) - log_z(n, b - h)) / (2 * h), mean, 1e-4)
    near((log_z(n, b + h) - 2 * log_z(n, b) + log_z(n, b - h)) / h**2, var, 1e-2)
ratios = [two(n, 1.0)[1] / two(n, 1.0)[0] ** 2 for n in (100, 10000, 1000000)]
near(ratios[0], 0.255, 1e-12)
near(ratios[2], 0.25, 1e-5)
for th in (0.9, 1.1):
    seq = [two(n, th)[1] / two(n, th)[0] ** 2 for n in (100, 1000, 6000)]
    assert seq[0] > seq[1] > seq[2] and seq[2] < 1e-3, seq

# ratios of the two specific heats for f squares
near(1 + 2 / 6, 4 / 3, 1e-15)
near(1 + 2 / 5, 1.4, 1e-15)
near(1 + 2 / 7, 1.2857, 1e-4)
near(1 + 2 / 3, 1.6667, 1e-4)

# Einstein's form: theta = 2 kappa T, mean energy c T^3 as a test function
kappa, T, h = 0.7, 2.0, 1e-5
E = lambda T: T**3
theta_form = (2 * kappa * T) ** 2 * (E(T + h) - E(T - h)) / (2 * kappa * 2 * h)
near(theta_form, 2 * kappa * T**2 * 3 * T**2, 1e-6)

# force on a soft wall, one particle: energy wall part (q/a)^s
for s in (2, 8, 40):
    theta, a = 1.3, 1.5
    q = np.linspace(-4 * a, 4 * a, 800001)
    with np.errstate(over="ignore"):
        f = np.exp(-((q / a) ** s) / theta)
    f = f / integral(f, q)
    A = s * np.where(f > 0, (q / a) ** s, 0) / a
    mA = integral(A * f, q)
    varA = integral((A - mA) ** 2 * f, q)
    near(mA, theta / a, 1e-4)
    near(varA, s * theta**2 / a**2, 2e-3 * s)

# density in energy of n squares: shares within 10 per cent of the mean, and the normal limit
def gdens(k, t):
    return np.exp((k - 1) * np.log(t) - t - lgamma(k))


shares = {}
for n in (3, 30, 300, 3000):
    k = n / 2
    t = np.linspace(0.9 * k, 1.1 * k, 200001)
    shares[n] = integral(gdens(k, t), t)
print("within 10 per cent:", {n: round(v, 4) for n, v in shares.items()})
near(shares[30], 0.301, 0.001)
near(shares[300], 0.780, 0.001)
near(shares[3000], 0.9999, 0.0001)
for x0 in (-1.0, 0.0, 2.0):
    errs = []
    for k in (1e2, 1e4, 1e6):
        t0 = k + x0 * sqrt(k)
        val = sqrt(k) * exp((k - 1) * log(t0) - t0 - lgamma(k))
        errs.append(abs(val - exp(-x0**2 / 2) / sqrt(2 * np.pi)))
    assert errs[0] > errs[1] > errs[2] and errs[2] < 1e-3, errs

print("PASS")
