"""Numbers of section 34.4 (Rubens and Kurlbaum, five formulas). Ends with PASS."""
from math import exp, expm1, sqrt, tanh, log
from statistics import median

ok = True


def show(name, value, target, tol):
    global ok
    good = abs(value - target) <= tol
    ok &= good
    print(f"{'ok  ' if good else 'FAIL'} {name}: {value:.6g}")


def true(name, cond):
    global ok
    ok &= bool(cond)
    print(f"{'ok  ' if cond else 'FAIL'} {name}")


LMT = 2890
C = {"Wien": 5 * LMT, "Thiesen": 4.5 * LMT, "Rayleigh": 4 * LMT, "LJ": 4 / 1.3 * LMT**1.3, "Planck": 4.965 * LMT}
F = {"Wien": lambda l, T, c: l**-5 * exp(-c / (l * T)),
     "Thiesen": lambda l, T, c: l**-5 * sqrt(l * T) * exp(-c / (l * T)),
     "Rayleigh": lambda l, T, c: l**-5 * (l * T) * exp(-c / (l * T)),
     "LJ": lambda l, T, c: l**-5 * (l * T) * exp(-c / (l * T)**1.3),
     "Planck": lambda l, T, c: l**-5 / expm1(c / (l * T))}
NAMES = list(F)
FLUOR, SALT = [(24.0, 1.0), (31.6, 2.0)], [(51.2, 1.0)]
TT = (85, 193, 523, 773, 1023, 1523, 1773)
# observed values, Tables I and II (p. 940, 941); identical in 1901
OBS_F = dict(zip(TT, (-15.5, -9.4, 30.3, 64.3, 98.3, 167, 201.5)))
OBS_S = dict(zip(TT, (-20.6, -11.8, 31.0, 64.5, 98.1, 164.5, 196.8)))


def col(name, waves, T, c=None):
    c = C[name] if c is None else c
    g = lambda t: 0.0 if t == 0 else sum(w * F[name](l, t, c) for l, w in waves)
    return 132 * (g(T) - g(293)) / (g(1273) - g(293))


show("c Wien", C["Wien"], 14450, 0)
show("c Thiesen", C["Thiesen"], 13005, 0)
show("c Rayleigh", C["Rayleigh"], 11560, 0)
show("c LJ", C["LJ"], 97100, 100)
show("c Planck", C["Planck"], 14349, 1)
show("strength of second band", 1.2**4, 2.07, .01)
show("largest lambda T, rock salt", 51.2 * 1773, 90778, 1)
show("over largest of Lummer and Pringsheim", 51.2 * 1773 / (17.9 * 1772), 2.86, .01)
show("straight line at 1773", 132 * 1480 / 980, 199.35, .01)

print("     computed table (rows T), Wien Thiesen Rayleigh LJ Planck")
for lab, waves in (("F", FLUOR), ("S", SALT)):
    for T in (0,) + TT:
        print(f"     {lab} {T:5d} " + " ".join(f"{col(n, waves, T):8.1f}" for n in NAMES))

# formula against observed values: root mean square and largest, scale of 132
stats = {}
for lab, waves, obs in (("fluorite", FLUOR, OBS_F), ("salt", SALT, OBS_S)):
    for n in NAMES:
        d = [col(n, waves, T) - obs[T] for T in TT]
        stats[lab, n] = (sqrt(sum(x * x for x in d) / len(d)), max(d, key=abs))
        print(f"     {lab:9s}{n:9s} rms {stats[lab, n][0]:6.2f}  largest {stats[lab, n][1]:+.1f}")
for lab, vals in (("fluorite", (26.7, 10.1, 4.5, 1.0, 1.5)), ("salt", (45.6, 13.8, 2.7, 1.9, 1.7))):
    for n, v in zip(NAMES, vals):
        show(f"rms {lab} {n}", stats[lab, n][0], v, .15)

# low temperatures: observed below computed, as a share of the computed value
for n, a, b in (("LJ", 18, 11), ("Planck", 8, 4)):
    for T, v in ((85, a), (193, b)):
        show(f"{n} rock salt {T}: observed short of computed, percent", 100 * (1 - OBS_S[T] / col(n, SALT, T)), v, 1.0)

# printed computed cells that do not recompute
show("fluorite Rayleigh 1523 (printed 174.5)", col("Rayleigh", FLUOR, 1523), 169.8, .1)
show("salt Wien 773 (printed 96)", col("Wien", SALT, 773), 98.3, .1)


def lim(waves):
    g = lambda t: sum(w * F["Wien"](l, t, C["Wien"]) for l, w in waves)
    ginf = sum(w * l**-5 for l, w in waves)
    return 132 * (ginf - g(293)) / (g(1273) - g(293))


show("Wien limit rock salt (printed 194)", lim(SALT), 194.6, .2)
show("Wien limit fluorite (printed 226)", lim(FLUOR), 226.2, .2)

# one band or two: the authors say under 1 mm above 0 degrees
for n in ("Wien", "Thiesen", "Rayleigh", "LJ", "Planck"):
    d = max(abs(col(n, FLUOR, T) - col(n, [(24.0, 1)], T)) for T in range(273, 1774, 10))
    print(f"     one band against two, {n}: largest {d:.2f}")

# Wien with a free constant: the constant that fits each observed rock-salt value
def solve(T, value, lam, name):
    def f(c):
        return col(name, [(lam, 1)], T, c) - value
    lo, hi = 100.0, 300000.0
    s = f(lo) > 0
    true(f"{name} sign change at {T}", (f(hi) > 0) != s)
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == s else (lo, m)
    return lo


cs = {T: solve(T, OBS_S[T], 51.2, "Wien") for T in (523, 773, 1023, 1773)}
for T, v in cs.items():
    half = .05 if T != 1773 else .05
    a, b = solve(T, OBS_S[T] - half, 51.2, "Wien"), solve(T, OBS_S[T] + half, 51.2, "Wien")
    print(f"     Wien constant from T={T}: {v:.0f}  (rounding {min(a, b):.0f} to {max(a, b):.0f})")
# R(c) = observed-type ratio is monotone in c: falls below 1273, rises above, so each solution is unique
for T in (523, 773, 1023, 1773):
    r = [col("Wien", [(51.2, 1)], T, c) for c in range(500, 200001, 500)]
    step = [b - a for a, b in zip(r, r[1:])]
    true(f"Wien column monotone in c at {T}", all(d < 0 for d in step) if T < 1273 else all(d > 0 for d in step))
for T, v in zip(cs, (59279, 69177, 77435, 91614)):
    show(f"Wien constant at {T}", cs[T], v, 2)
# Wien ratio at 1773 for c -> 0
show("Wien, ratio 1773/1273 in the limit c -> 0", (1 / 293 - 1 / 1773) / (1 / 293 - 1 / 1273), 1.0845, .001)

# long waves: bounds 1/x - 1/2 < 1/(e^x - 1) < 1/x - 1/2 + x/12 and 1 - x < e^-x < 1 - x + x^2/2
for i in range(1, 2000):
    x = i / 100
    a = 1 / expm1(x)
    assert 1 / x - .5 < a < 1 / x - .5 + x / 12, x
    assert 1 - x < exp(-x) < 1 - x + x * x / 2, x
true("bounds hold for x from 0.01 to 20", True)
lam = 51.2
show("offset Planck c/2 lambda", C["Planck"] / 2 / lam, 140.1, .2)
show("offset Rayleigh c/lambda", C["Rayleigh"] / lam, 225.8, .2)
show("bound on next term, Planck, 1773", (C["Planck"] / lam)**2 / 12 / 1773, 3.69, .02)
show("same at 523", (C["Planck"] / lam)**2 / 12 / 523, 12.5, .1)
show("same at 293", (C["Planck"] / lam)**2 / 12 / 293, 22.3, .1)
show("x at 1773", C["Planck"] / lam / 1773, .158, .001)
show("x at 293", C["Planck"] / lam / 293, .956, .002)
# exercise (plan): c2 = 14455
show("exercise: offset over T at 1500 K", 14455 / 2 / 51.2 / 1500, .0941, .0001)
show("exercise: c/2 lambda", 14455 / 102.4, 141.16, .01)
show("exercise: next term", (14455 / 51.2)**2 / 12 / 1500, 4.43, .01)
show("exercise: value", (14455 / 51.2) / expm1(14455 / 51.2 / 1500), 1363.2, .1)
show("exercise: two terms", 1500 - 14455 / 102.4, 1358.84, .01)

# Lummer and Pringsheim's Table III against Planck's form, one free scale
LAM = (12.3, 13.25, 15, 16.5, 17.9)
T3 = {287: (.040, .038, .030, .023, .020), 373: (.099, .088, .066, .050, .041), 700: (.49, .40, .26, .18, .14),
      1095: (1.11, .87, .52, .37, .27), 1200: (1.29, 1.00, .59, .42, .31), 1492: (1.78, 1.35, .80, .56, .41),
      1650: (1.96, 1.52, .92, .63, .46)}


def med(f):
    r = [f(l, T) / o for T, row in T3.items() for l, o in zip(LAM, row)]
    s = exp(median(map(log, r)))
    return 100 * median(abs(x / s - 1) for x in r)


planck = lambda c: (lambda l, T: l**-5 / expm1(c / (l * T)))
show("LJ on Table III", med(lambda l, T: T * l**-4 * exp(-4 / 1.3 * 2940**1.3 / (l * T)**1.3)), 2.99, .05)
for c, v in ((14700, 6.13), (4.965 * 2940, 5.44), (4.965 * 2890, 4.39), (14000, 3.85)):
    show(f"Planck on Table III, c = {c:.0f}", med(planck(c)), v, .05)

# change of the wavelength number from 2890 to 2940 in Planck's rock-salt column
d = max(abs(col("Planck", SALT, T, 4.965 * 2940) - col("Planck", SALT, T)) for T in TT)
show("2940 for 2890: largest change in Planck's column", d, .2, .1)
# LJ offset T*y, y = c/(lambda T)^1.3, at 51.2
for T, v, t in ((293, 106, 1), (1773, 62, 1)):
    show(f"LJ offset at {T}", T * C["LJ"] / (51.2 * T)**1.3, v, t)
for T, v in ((293, 89), (1773, 61)):
    show(f"LJ exact offset at {T}", T * -expm1(-C["LJ"] / (51.2 * T)**1.3), v, .6)
show("y at 293", C["LJ"] / (51.2 * 293)**1.3, .361, .005)
# quartz (1901 only), one wavelength 8.85: observed values of Table III of 1901 against the formulas
OBS_Q = {100: -1.6, 200: -1.5, 373: 3.4, 500: 13.5, 800: 53.5, 1100: 102, 1400: 154, 1700: 212.5}
QUARTZ = [(8.85, 1.0)]
for n, v in (("Planck", 1.5), ("LJ", 0.0)):
    d = [col(n, QUARTZ, T) - o for T, o in OBS_Q.items()]
    r = sqrt(sum(x * x for x in d) / len(d))
    print(f"     quartz {n}: rms {r:.2f}, at 800: {col(n, QUARTZ, 800) - 53.5:+.1f}, at 1100: {col(n, QUARTZ, 1100) - 102:+.1f}")
    if n == "Planck":
        show("quartz Planck rms", r, v, .2)
show("quartz Thiesen 800 (printed 53,4)", col("Thiesen", QUARTZ, 800), 52.1, .1)
# added at the repair pass: Wien on Table III, the factors, free constants, printed quartz cells
wien = lambda l, T: l**-5 * exp(-14700 / (l * T))
show("Wien on Table III, c = 14700", med(wien), 22.2, .05)
for c, v in ((14700, 3.6), (4.965 * 2940, 4.1), (14000, 5.8)):
    show(f"Wien median over Planck median, c = {c:.0f}", med(wien) / med(planck(c)), v, .05)
fits = {c: med(planck(c)) for c in range(11000, 18001, 10)}
best = min(fits, key=fits.get)
show("Planck, constant of the smallest median", best, 13370, 0)
show("Planck, smallest median", fits[best], 2.2, .05)
show("lambda_m T of that constant", best / 4.965, 2690, 5)
true("Planck median is above 3.0 percent for some c between 13,135 and 13,291, so no single range 13,000 to 13,800 holds",
     any(v > 3.0 for c, v in fits.items() if 13135 < c < 13291) and fits[13040] < 3.0 and fits[13800] < 3.0)
lj = lambda c: (lambda l, T: T * l**-4 * exp(-c / (l * T)**1.3))
show("LJ, smallest median with a free constant", min(med(lj(c)) for c in range(60000, 160001, 100)), 2.0, .05)
show("quartz 800, printed observed minus printed Planck", OBS_Q[800] - 50.3, 3.2, 1e-9)
show("quartz 1100, printed observed minus printed Planck", OBS_Q[1100] - 99.8, 2.2, 1e-9)
show("quartz 800, observed minus recomputed Planck", OBS_Q[800] - col("Planck", QUARTZ, 800), 2.8, .05)
show("quartz 1100, observed minus recomputed Planck", OBS_Q[1100] - col("Planck", QUARTZ, 1100), 1.4, .05)
print("PASS" if ok else "FAIL")
