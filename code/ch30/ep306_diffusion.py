"""Numbers of section 30.6 (Nernst, diffusion, 1888). Standard library only. Ends with PASS."""
import math
import random

R, F = 8.314462618, 96485.33212          # modern values
EPS0 = 8.8541878128e-12


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b, tol)


# ---- Constants printed in 1888 -------------------------------------------------
P0 = 23080.0                              # kg-weight/cm^2 at 0 C, concentration 1 mol/cm^3
near((22380 + 22320) / 2, 22350, 0.5)
near(22350 * 1.033, P0, 10)
near(P0 * 8.64e4 / 1e9, 1.99, 0.005)      # K = 1.99e9 (1+0.00367 t)/k
print("tab 1,2 friction (1e9 kg), recomputed against printed:")
for name, t, k, printed in (("urea", 7.5, .81, 2.5), ("chloral hydrate", 9, .55, 3.8), ("mannite", 10, .38, 5.5),
                            ("caramel", 10, .047, 44), ("albumin", 13, .063, 33), ("cane sugar", 9, .312, 6.7),
                            ("tannic acid", 10, .101, 20), ("gum arabic", 10, .130, 16)):
    K = 1.99 * (1 + .00367 * t) / k
    near(K / printed, 1, 0.025)
    print(f"  {name:16s} {K:6.2f} {printed}")
J1 = 1 / (1.063e-5 * 0.1037 * 981000 * 1.037e-4)
near(J1 / 1e4, 0.8917, 2e-4)
near(1 / J1 * 1e4, 1.121, 5e-4)
pref18 = 1.121e-4 * 8.64e4 * 2 * P0 * (1 + .00367 * 18)
near(pref18 / 1e7, 0.04768, 3e-5)
print("eq.(10) prefactor", pref18 / 1e7)
near(1216 / 1047, 1.16, 0.002)
# chlorine: friction per mole at 1 cm/s printed as 1.8e9 kg; J = 0.8917e4/u with u in mercury units
u_cl_k = 63e-7 / 1.16                    # Kohlrausch, before Nernst's factor
print("J(Cl) from unscaled u:", J1 / u_cl_k / 1e9, "scaled:", J1 / 63e-7 / 1e9, "(1e9 kg)")
near(J1 / u_cl_k / 1e9, 1.8, 0.2)        # the page does not print its u; order check only

# RT/F
for t in (0, 18):
    print(f"RT/F at {t} C = {1000 * R * (273.15 + t) / F:.3f} mV")
near(R * 273.15 / F, 0.02354, 1e-5)
near(1.037e-4 * 23100 * 981000 / 1e6, 2.35, 0.005)
near(R * 291.15 / F, 0.02509, 1e-5)

# ---- Flux, field, diffusion coefficient, junction ------------------------------
random.seed(1)
for _ in range(2000):
    Dp, Dm = random.uniform(.1, 10), random.uniform(.1, 10)
    zp, zm = random.choice((1, 2, 3)), random.choice((1, 2, 3))
    c, dc = random.uniform(.1, 5), random.uniform(-3, 3)      # salt concentration and its gradient
    nup, num = zm, zp                                          # nu+ z+ = nu- z-
    g = -(Dp - Dm) / (zp * Dp + zm * Dm) * dc / c              # F grad(phi)/RT
    Jp = -Dp * (nup * dc + zp * nup * c * g)
    Jm = -Dm * (num * dc - zm * num * c * g)
    near(zp * Jp - zm * Jm, 0, 1e-9)                           # no current
    D = Dp * Dm * (zp + zm) / (zp * Dp + zm * Dm)
    near(Jp / nup, -D * dc, 1e-9)
    near(Jm / num, -D * dc, 1e-9)
    w = zp / (zp + zm)                                         # weight on 1/D-
    near(1 / D, (1 - w) / Dp + w / Dm, 1e-9)
    assert min(Dp, Dm) - 1e-12 <= D <= max(Dp, Dm) + 1e-12
# limits: one ion much slower
near(1e-6 * 1 * 2 / (1e-6 + 1) / 1e-6, 2, 1e-5)                # 1:1, D+ -> 0 gives D -> 2 D+
# junction: integrate the field over an uneven layer, compare with end values only
Dp, Dm, zp, zm = 9.3, 2.0, 2, 1
cI, cII = 0.1, 0.01
prof = lambda s: math.exp(math.log(cI) + (math.log(cII) - math.log(cI)) * s**3 * (1 + 0.3 * math.sin(7 * s)) / (1 + 0.3 * math.sin(7)))
n, total = 20000, 0.0
for i in range(n):
    a, b = prof(i / n), prof((i + 1) / n)
    total += -(Dp - Dm) / (zp * Dp + zm * Dm) * (math.log(b) - math.log(a))
tp = zp * Dp / (zp * Dp + zm * Dm)
near(total, (tp / zp - (1 - tp) / zm) * math.log(cI / cII), 1e-9)

# ---- Table 3, pp. 627-628 ------------------------------------------------------
U = dict(K=60, NH4=58, Na=37, Li=28, Ag=49, H=315)
V = dict(Cl=63, I=64, NO3=56, ClO3=49, Ac=30, OH=166, Br=64, HCOO=43, BzS=27)
# name, cation, anion, mean printed, theory printed, difference printed
T3 = [("HCl", "H", "Cl", 2.30, 2.49, -.26), ("HNO3", "H", "NO3", 2.22, 2.27, -.03), ("KOH", "K", "OH", 1.85, 2.10, -.25),
      ("NaOH", "Na", "OH", 1.40, 1.45, -.05), ("NaCl", "Na", "Cl", 1.08, 1.12, -.04), ("NaBr", "Na", "Br", 1.10, 1.13, -.02),
      ("NaI", "Na", "I", 1.05, 1.12, -.07), ("NaNO3", "Na", "NO3", 1.03, 1.06, -.03), ("Na formate", "Na", "HCOO", .95, .95, 0.0),
      ("Na acetate", "Na", "Ac", .78, .79, -.01), ("Na benzenesulfonate", "Na", "BzS", .74, .74, 0.0),
      ("KCl", "K", "Cl", 1.29, 1.47, -.18), ("KBr", "K", "Br", 1.40, 1.48, -.08), ("KI", "K", "I", 1.34, 1.48, -.14),
      ("KNO3", "K", "NO3", 1.22, 1.38, -.16), ("NH4Cl", "NH4", "Cl", 1.30, 1.44, -.143), ("LiCl", "Li", "Cl", .97, .92, .05),
      ("LiBr", "Li", "Br", 1.05, .93, .12), ("LiI", "Li", "I", .94, .93, .01), ("AgNO3", "Ag", "NO3", 1.27, 1.25, .02)]
assert len(T3) == 20
dev = []
for name, c, a, mean, th, diff in T3:
    u, v = U[c], V[a]
    calc = u * v / (u + v) * 0.04768
    if abs(calc - th) > .0075:
        print(f"theory {name}: printed {th}, computed {calc:.3f}")
    if abs((mean - th) - diff) > .0105:
        print(f"difference {name}: printed {diff}, mean-theory {mean - th:+.2f}")
    dev.append((name, c, mean / th - 1))
ms = sum(d for *_, d in dev) / 20
ma = sum(abs(d) for *_, d in dev) / 20
mx = max(dev, key=lambda x: abs(x[2]))
print(f"mean signed {100*ms:+.1f}%  mean abs {100*ma:.1f}%  largest {mx[0]} {100*mx[2]:+.1f}%")
print("negative", sum(d < -1e-9 for *_, d in dev), "positive", sum(d > 1e-9 for *_, d in dev),
      "zero", sum(abs(d) <= 1e-9 for *_, d in dev))
near(100 * ms, -3.5, 0.05)
near(100 * ma, 5.6, 0.05)
near(100 * mx[2], 12.9, 0.05)
assert all(d < 0 for _, c, d in dev if c == "K") and sum(c == "K" for _, c, _ in dev) == 5
for name, _, d in dev:
    if name in ("KCl", "LiBr", "KOH"):
        print(f"  {name} {100*d:+.1f}%")
print("within 5%:", sum(abs(d) <= .05 for *_, d in dev), "within 8%:", sum(abs(d) <= .08 for *_, d in dev))

# one particle per formula unit pushed, both frictions dragged: D = half the harmonic mean
half = sum(2 * mean / th - 1 for _, _, _, mean, th, _ in T3) / 20
print(f"halved theory: measured exceeds it by {100*half:.0f}% on the mean")
near(100 * half, 93, 0.5)
near(4 / (3 * math.sqrt(3)) / 2, 0.385, 5e-4)
# rivals (rule 3): other means of the two speeds, k = C * mean(u, v)
means = {"harmonic (theory)": lambda u, v: 2 * u * v / (u + v), "geometric": lambda u, v: math.sqrt(u * v),
         "arithmetic": lambda u, v: (u + v) / 2, "slower ion alone": lambda u, v: min(u, v)}
C_TH = 0.04768 / 2
for lab, f in means.items():
    x = [f(U[c], V[a]) for _, c, a, *_ in T3]
    y = [t[3] for t in T3]
    fixed = sum(abs(yy / (C_TH * xx) - 1) for xx, yy in zip(x, y)) / 20
    # best single factor, least sum of squared relative deviations
    r = [xx / yy for xx, yy in zip(x, y)]
    Cf = sum(r) / sum(q * q for q in r)
    fit = sum(abs(yy / (Cf * xx) - 1) for xx, yy in zip(x, y)) / 20
    if lab == "slower ion alone":
        near(100 * fixed, 25, 0.5)
    print(f"  {lab:20s} fixed factor {100*fixed:5.1f}%   fitted factor {100*fit:5.1f}% (C/C_th {Cf/C_TH:.3f})")

# potassium salts and the other printed slips
near(0.65 / (1 + .026 * (5.4 - 18)), 0.97, 0.005)        # LiCl first row
near(0.76 / (1 + .026 * (8.8 - 18)), 1.00, 0.005)
near(2.30 - 2.49, -.19, 1e-9)
near(2.22 - 2.27, -.05, 1e-9)

# ---- Mixtures, Tables 4 and 5 --------------------------------------------------
for a, b, pr in ((V["Cl"], V["NO3"], 1.12), (V["Br"], V["NO3"], 1.14), (U["K"], U["NH4"], 1.03), (U["Ag"], U["Na"], 1.32),
                 (U["K"], U["Na"], 1.62), (U["NH4"], U["Na"], 1.57), (U["H"], U["K"], 5.3)):
    near(a / b, pr, .06)

# ---- Junction numbers, 1888 mobilities ----------------------------------------
for name, c, a in (("HCl", "H", "Cl"), ("KCl", "K", "Cl"), ("NaCl", "Na", "Cl")):
    u, v = U[c], V[a]
    td = (u - v) / (u + v)
    print(f"{name}: (u-v)/(u+v) = {td:+.3f}; 10:1 junction at 0 C {1000*0.0235*td*math.log(10):+.1f} mV; "
          f"at 18 C {1000*R*291.15/F*td*math.log(10):+.1f} mV; D/(mean of D+,D-) = {4*u*v/(u+v)**2:.3f}")
print("H/Cl speed ratio", U["H"] / V["Cl"])
# share of the two ions in HCl
print("D_HCl / D_H =", 2 * V["Cl"] / (U["H"] + V["Cl"]), " D_HCl / D_Cl =", 2 * U["H"] / (U["H"] + V["Cl"]))
# pure water: the junction grows without limit
for ratio in (10, 1e3, 1e6, 1e9):
    print(f"  ratio {ratio:.0e}: HCl junction {1000*R*291.15/F*(315-63)/378*math.log(ratio):.0f} mV")

# ---- How good is neutrality ----------------------------------------------------
eps = 80 * EPS0            # water, rounded modern value
T = 291.15
cII = 10.0                 # mol/m^3 (0.01 mol/L)
cI = 100.0
ell = 1e-3                 # m
td = (315 - 63) / 378
# ln c = mean - (delta/2) tanh(x/ell); phi' = -(RT/F) td dln c/dx
delta = math.log(cI / cII)
d2_max = (delta / 2) * (4 / (3 * math.sqrt(3))) / ell**2          # max |d2 ln c/dx2|
d2_num = max(abs((delta / 2) * 2 * math.tanh(s) / math.cosh(s)**2) / ell**2 for s in [i / 1000 for i in range(4000)])
near(d2_num / d2_max, 1, 1e-4)
rho_max = eps * (R * T / F) * td * d2_max
field_max = (R * T / F) * td * delta / (2 * ell)
ratio = rho_max / (F * cII)
lam = math.sqrt(eps * R * T / (2 * F**2 * cII))
print(f"field max {field_max:.1f} V/m, charge {rho_max:.2e} C/m^3, charge/(F c) {ratio:.1e}, screening length {lam*1e9:.2f} nm")
bound = 2 * td * d2_max * lam**2
near(ratio / bound, 1, 1e-9)
assert ratio < 1e-9
print("layer 10 nm:", f"{ratio * (ell / 1e-8)**2:.2f}")

# ---- Exercise: MgCl2/BaCl2 type, Kohlrausch 1885 speeds (half Ba 30, Cl 54) ----
up, um = 30, 54
Dp, Dm = up / 2, um / 1
D = Dp * Dm * 3 / (2 * Dp + Dm)
tp = 2 * Dp / (2 * Dp + Dm)
near(tp, up / (up + um), 1e-12)
jv = R * 291.15 / F * (tp / 2 - (1 - tp) / 1) * math.log(10)
print(f"exercise: D/D- = {D/Dm:.3f}, D+/D- = {Dp/Dm:.3f}, t+ = {tp:.3f}, junction {1000*jv:.1f} mV")
print(f"naive z=1 error: D/D- {2*up*um/(up+um)/um:.3f}")
print("PASS")
