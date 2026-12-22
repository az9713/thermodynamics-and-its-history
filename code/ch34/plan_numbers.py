"""Numbers of CH34-PLAN.md that the four source scripts do not print. Ends with PASS."""
from math import comb, exp, log, pi, expm1
from statistics import median

ok = True


def show(name, value, target, tol):
    global ok
    good = abs(value - target) <= tol
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} {name}: {value:.6g}")


c = 3e10
# 34.1: Rayleigh's objection at 60 mu and 1000 degrees; lattice points in one octant against the volume
show("limit over value, 60 mu, 1000", exp(14455 / 60 / 1000), 1.27, .005)
def octant(r):
    n = int(r)
    return sum(int((r*r - p*p - q*q)**.5) for p in range(1, n+1) for q in range(1, n+1) if p*p + q*q < r*r)
for r, target in ((20, 1 - 9/80), (100, 1 - 9/400)):
    show(f"lattice points over volume, radius {r}", octant(r + 1e-9) / (pi * r**3 / 6), target, .001)
# 34.2: apparent constant at 12.3 mu from the observed 1.29 (1200) and 1.96 (1650)
show("apparent c, 12.3 mu", 12.3 * log(1.96/1.29) / (1/1200 - 1/1650), 22640, 30)
# 34.4: rock salt 51.2 mu, lambda_m T = 2890, scale 132 at 1273, zero at 293
forms = {"Wien": (5, lambda x, T: exp(-x)), "Thiesen": (4.5, lambda x, T: T**.5 * exp(-x)),
         "Rayleigh": (4, lambda x, T: T * exp(-x)), "Planck": (4.9651142, lambda x, T: 1/expm1(x))}
for (name, (m, f)), target in zip(forms.items(), (147.5, 175, 202, 200)):
    g = lambda T: f(m*2890/51.2/T, T)
    show(f"{name} at 1773", 132*(g(1773)-g(293))/(g(1273)-g(293)), target, 1.5)
lam = 51.2
show("offset of Planck's line, c2/2 lambda", 4.9651142*2890/2/lam, 140, .5)
show("offset of Rayleigh's line, c2/lambda", 4*2890/lam, 226, .5)
# 34.5: counts
show("N=3, P=4", comb(6, 4), 15, 0)
show("N=10, P=100", comb(109, 9), 4.2634e12, 1e8)
show("short form over count", exp(110*log(110)-10*log(10)-100*log(100))/comb(109, 9), 83.8, .1)
# 34.7: constants with no rounding between the steps
z = pi**4/90
def hk(flux, lmt):
    X = 4*flux/(c*(373**4-273**4)) * c**3 / (48*pi*z)
    r = 4.9651142*lmt/c
    return X, r, X*r**4, X*r**3
X, r, h, k = hk(7.31e5, .294)
show("k^4/h^3 /1e15", X/1e15, 1.1682, .0001)
show("h/k /1e-11", r*1e11, 4.866, .0005)
show("h /1e-27", h*1e27, 6.5485, .0005)
show("k /1e-16", k*1e16, 1.3458, .0002)
show("R/k /1e23", 8.31e7/k/1e23, 6.1747, .0006)
flux = 5.32e-5*(373**4-273**4)
show("flux from 5.32, W/cm2", flux/1e7, .07343, .00001)
_, _, h2, k2 = hk(flux, .294)
show("k with 5.32 /1e-16", k2*1e16, 1.352, .0005)
show("R/k with 5.32 /1e23", 8.31e7/k2/1e23, 6.147, .001)
fac = (1/z, 7.31e5/(.01763*419e5), (4.9651142*2940/14455)**4)
for name, f, t in zip(("law", "flux", "wavelength"), fac, (.9239, .9896, 1.0400)):
    show("factor " + name, f, t, .0001)
show("product", fac[0]*fac[1]*fac[2], .9509, .0001)
show("h over b", h/6.8867e-27, .9509, .0002)
# 34.8: atoms
w = k/8.31e7
show("H atom /1e-24 g", 1.01*w*1e24, 1.636, .001)
show("molecules per cm3 /1e19", 1013200/(8.31e7*273*w)/1e19, 2.758, .001)
show("alpha /1e-16", 1.5*k*1e16, 2.019, .001)
show("charge of a gram ion /1e14 esu implied by 4.69", 4.69e-10/w/1e14, 2.896, .001)
show("same in emu", 4.69e-10/w/c, 9653, 1)
show("Meyer per gram-molecule of H2 /1e24", 6.4e23*2.016/1e24, 1.29, .001)
show("R/k: relative change for +1 % in lambda_m T", (1.01**-3-1)*100, -2.94, .01)
# worked exercises
show("ex 2: Wien's formula, factor 1200 to 1650 at 12.3 mu, c = 14455", exp(14455/12.3*(1/1200-1/1650)), 1.306, .001)
show("ex 3: n Phi(nU)/Phi(U) for n = 10, U = beta", 2/11, .1818, .0001)
show("ex 4: next term, share of c2/2 lambda in 1500 degrees at 51.2 mu", 14455/2/51.2/1500, .0941, .0001)
show("ex 5: largest row for N = 3, P = 4", max(6, 3, 3, 3), 6, 0)
show("ex 6: U/kT for h nu = kT", 1/expm1(1), .5820, .0001)
show("ex 6: U/kT for h nu = 5 kT", 5/expm1(5), .03392, .00001)
_, _, h3, k3 = hk(5.45e-5*(373**4-273**4), .294)
show("ex 7: k with 5.45 /1e-16", k3*1e16, 1.385, .0005)
show("ex 7: h with 5.45 /1e-27", h3*1e27, 6.739, .001)
_, _, _, k4 = hk(flux, .2898)
show("ex 8: k with 5.32 and 2898 /1e-16", k4*1e16, 1.2948, .0005)
show("ex 8: R/k with 5.32 and 2898 /1e23", 8.31e7/k4/1e23, 6.418, .002)
# 34.2 and 34.4: formulas against the observed values of Table III (Lummer and Pringsheim, p. 178), one free scale each
LAM = (12.3, 13.25, 15, 16.5, 17.9)
OBS = {287: (.040, .038, .030, .023, .020), 373: (.099, .088, .066, .050, .041), 700: (.49, .40, .26, .18, .14),
       1095: (1.11, .87, .52, .37, .27), 1200: (1.29, 1.00, .59, .42, .31), 1492: (1.78, 1.35, .80, .56, .41),
       1650: (1.96, 1.52, .92, .63, .46)}
def med(f):
    r = [f(l, T) / o for T, row in OBS.items() for l, o in zip(LAM, row)]
    s = exp(median(map(log, r)))
    return 100 * median(abs(x / s - 1) for x in r)
def fam(m, n):
    return lambda l, T: T**(5 - m) * l**-m * exp(-m / n * (2940 / (l * T))**n)
for name, f, t in (("Lummer-Jahnke", fam(4, 1.3), 2.99), ("Thiesen", fam(4.5, 1), 3.72), ("Wien", fam(5, 1), 22.2),
                   ("Planck 14000", lambda l, T: l**-5 / expm1(14000 / (l * T)), 3.85),
                   ("Planck 14700", lambda l, T: l**-5 / expm1(14700 / (l * T)), 6.13)):
    show("Table III, median deviation, " + name, med(f), t, .05)
print("PASS" if ok else "FAIL")
