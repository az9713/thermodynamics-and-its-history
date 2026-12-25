"""Numbers of section 30.7 (concentration cells, Nernst 1889). Data copied from the printed pages."""
import math
import random

ln, ln10 = math.log, math.log(10)


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b, tol)


R, F = 8.314462618, 96485.33212
K = 0.860e-4                                   # Nernst's constant, volt per kelvin, p.142
rt = lambda T: R * T / F
near(R / F, 8.617e-5, 1e-8)
print(f"modern R/F {R/F:.5e}; Nernst lower by {100*(1-K*F/R):.2f}%")
near(100 * (1 - K * F / R), 0.2, 0.05)

# mobilities, p.133 (18 C)
u = dict(K=52, NH4=50, Na=32, Li=24, Ag=42, H=272)
v = dict(Cl=54, Br=55, I=55, NO3=48, ClO3=43, Ac=26, OH=143)

# largest junction, p.139: HCl-like limit, ratio 1000:1 ... recompute from the printed "0.15 volt"
# junction of 1:1 salt, (t+ - t-) RT/F ln
tp = lambda a, b: u[a] / (u[a] + v[b])

# p0 at 0 C and the p.139 ceiling (1 n against 1/1000 n, (u-v)/(u+v) = 1)
near(K * 273, .02347, 2e-5)
near(K * 273 * ln(1000), .162, 5e-4)
near(K * 291 * ln(1000), .173, 5e-4)
near(1000 * rt(291), 25.08, .005)
near(100 * .001 / .0069, 14, .5)
near(100 * .001 / .0027, 37, .1)
near(K * 291 * 2 * .527 * 2.302, .06072, 5e-6)

# liquid chains, pp.142-145: E = (RT/F)(2(n2 - n1)) ln(p1/p2) with anion transport numbers n
n1, n2 = 0.505, 0.346                           # AgClO3, AgO3SC6H5
for p1p2, obs, pred_print in ((10, .0146, .0183), (5, .0101, .0128)):
    pred = K * 291 * 2 * (n2 - n1) * ln(p1p2)
    print(f"liquid chain ratio {p1p2}: computed {pred:.4f}, observed -{obs}, obs/computed {obs/-pred:.2f}")
    near(-pred, pred_print, 1e-4)
near(.0146 / .0101, 1.45, .005)
near(ln10 / ln(5), 1.43, .005)
# quotients, p.144
near(.0522 / 670, .78e-4, 5e-7)
near(.0485 / 670, .72e-4, 5e-7)
near(291 * ln10, 670, 0.5)
near(ln(10.47 / 1.147) / ln10, .960, 5e-4)
near(100 * (1 - .81 / .860), 6, 0.3)
near(100 * (1 - .75 / .860), 13, 0.4)

# silver cell, pp.155-156
n = .527
E = K * 291 * 2 * n * ln10
Ecorr = K * 291 * 2 * n * ln(8.86 / 1.017)
print(f"silver: {E:.5f} (printed 0.0608), with conductivity ratio {Ecorr:.5f} (printed 0.0572), observed 0.055")
near(E, .0607362, 5e-8)
near(Ecorr, .0571, 5e-5)
near(ln(8.86 / 1.017) / ln10, .940, 5e-4)
near(100 * (.0572 / .055 - 1), 4, 0.1)
near(v["NO3"] / (u["Ag"] + v["NO3"]), .533, 1e-3)     # from p.133 speeds, not the .527 used

# Miesler, p.165
a = K * 291 * 2 * .527 * ln(2)
near(a, .0183, 5e-5)
b = K * 291 * 2 * v["Ac"] / (u["Ag"] + v["Ac"]) * ln(2)
print(f"Miesler: nitrate {a:.4f} (his 0.0162, {100*(.0162/a-1):+.0f}%), acetate with p.133 speeds {b:.4f} "
      f"(printed 0.0129; his 0.0107, {100*(.0107/.0129-1):+.0f}%)")
near(b, .0133, 5e-5)
near(100 * (.0162 / .0183 - 1), -11, 0.5)
near(100 * (.0107 / .0129 - 1), -17, 0.5)

# Tab. V, p.161: (electrolyte, cation, anion, mu1, mu2, obs, V, VI, bracketed)
T5 = [("HCl", "H", "Cl", .105, .0180, .0710, .0717, .0736, 0),
      ("HCl", "H", "Cl", .1, .01, .0926, .0939, .0962, 0),
      ("HBr", "H", "Br", .126, .0132, .0932, .0917, .0940, 0),
      ("KCl", "K", "Cl", .125, .0125, .0532, .0542, .0565, 0),
      ("NaCl", "Na", "Cl", .125, .0125, .0402, .0408, .0429, 0),
      ("LiCl", "Li", "Cl", .1, .01, .0354, .0336, .0355, 0),
      ("NH4Cl", "NH4", "Cl", .1, .01, .0546, .0531, .0554, 0),
      ("NaBr", "Na", "Br", .125, .0125, .0417, .0404, .0425, 0),
      ("NaC2H3O2", "Na", "Ac", .125, .0125, .066, .0604, .0636, 1),
      ("NaOH", "Na", "OH", .235, .030, .0178, .0183, .0188, 0),
      ("NH4OH", "NH4", "OH", .305, .032, .024, .0188, .0293, 1),
      ("KOH", "K", "OH", .1, .01, .0348, .0298, .0307, 1)]
dev = {}
for name, c, an, m1, m2, obs, V, VI, br in T5:
    calc = K * 291 * 2 * tp(c, an) * ln(m1 / m2)
    near(calc, VI, 1.5e-4)                                  # column VI reproduced
    d = 100 * (obs / V - 1)
    print(f"{name:9s} obs {obs:.4f} V {V:.4f} VI {VI:.4f}  dev V {d:+5.1f}  dev VI {100*(obs/VI-1):+5.1f}"
          f"  junction/electrodes {(u[c]-v[an])/(u[c]+v[an]):+.3f}")
    if not br:
        dev.setdefault("V", []).append(d)
        dev.setdefault("VI", []).append(100 * (obs / VI - 1))
        dev.setdefault("no junction", []).append(100 * (obs / (V / (2 * tp(c, an))) - 1))
        dev.setdefault("junction = electrodes", []).append(100 * (obs / (V / tp(c, an)) - 1))
for k, l in dev.items():
    mean = sum(map(abs, l)) / len(l)
    print(f"nine rows, {k}: mean |dev| {mean:.1f}%, largest {max(l, key=abs):+.1f}%, within 2%: "
          f"{sum(abs(x) <= 2 for x in l)}")
    dev[k] = (mean, max(l, key=abs), sum(abs(x) <= 2 for x in l))
near(dev["V"][0], 2.4, .05)
near(dev["V"][1], 5.4, .05)
assert dev["V"][2] == 5
near(dev["VI"][0], 3.2, .05)
near(dev["no junction"][0], 39.3, .05)
near(dev["junction = electrodes"][0], 47.6, .05)
# the two rows where the junction is small
for i in (3, 6):
    near(tp(T5[i][1], T5[i][2]) * 2, 1, .04)

# NH4OH column V from Kohlrausch's conductivities (Wied. Ann. 26, Tab. IV, NH3 rows),
# interpolated linearly in log concentration (this book's choice)
lam = {0.03: 50, 0.05: 43, 0.1: 31, 0.5: 12}
def itp(m):
    lo = max(k for k in lam if k <= m); hi = min(k for k in lam if k >= m)
    w = ln(m / lo) / ln(hi / lo)
    return lam[lo] + w * (lam[hi] - lam[lo])
corrected = K * 291 * 2 * tp("NH4", "OH") * ln(.305 * itp(.305) / (.032 * itp(.032)))
print(f"NH4OH column V recomputed {corrected:.4f} (printed 0.0188)")
near(corrected, .0161, 2e-4)

# the same, interpolated linearly in both logarithms (review repair)
def itp_loglog(m):
    lo = max(k for k in lam if k <= m); hi = min(k for k in lam if k >= m)
    w = ln(m / lo) / ln(hi / lo)
    return math.exp(ln(lam[lo]) + w * (ln(lam[hi]) - ln(lam[lo])))
loglog = K * 291 * 2 * tp("NH4", "OH") * ln(.305 * itp_loglog(.305) / (.032 * itp_loglog(.032)))
print(f"NH4OH column V, log-log {loglog:.4f}")
near(loglog, .0148, 5e-5)
assert v["Ac"] == 26 and u["Ag"] == 42

# junction/electrode ratios, pp.161-162
near((272 - 54) / 326, .67, .005)
near((143 - 24) / 167, .72, .01)
near((54 - 24) / 78, .385, .001)

# Helmholtz comparison, p.163
factor = 2 * .000933 * 8.314e7 * 293 / 18.015
print(f"2*0.000933*pi0V0 = {factor:.4g} cgs = {factor*1e-8:.4f} V; printed 0.02542")
near(factor * 1e-8, .0252, 5e-5)
near(.867e-4 * 293, .02540, 5e-5)
near(100 * (.867 / .860 - 1), .8, .05)

# Planck 1890: junction of two 1:1 salts, common ion, equal concentration
def planck(c1, c2, T=291):
    return rt(T) * ln((u[c1] + v["Cl"]) / (u[c2] + v["Cl"]))


obs_calc = {("H", "K"): (.0285, .0282), ("H", "Na"): (.035, .0334), ("H", "Li"): (.040, .0358),
            ("K", "Na"): (.0040, .0052), ("K", "Li"): (.0069, .0077), ("Na", "Li"): (.0027, .0024)}
for (c1, c2), (obs, pr) in obs_calc.items():
    e = planck(c1, c2)
    print(f"{c1}Cl|{c2}Cl observed {obs:.4f} Planck printed {pr:.4f} recomputed {e:.4f} obs/calc {obs/pr:.2f}")
    near(e, pr, 8e-5)

# Nernst Tab. VI (18 C), HCl 0.086 n against salts 0.1 n
T6 = {"KCl": .0215, "NaCl": .0265, "LiCl": .0299}

# steady junction: integrate with random mobilities and confirm zero current and uniform total
random.seed(7)
for _ in range(20):
    D1, D2, Da, c = (random.uniform(.2, 5) for _ in range(4))
    V = ln((D1 + Da) / (D2 + Da))
    if abs(V) < 1e-3:
        continue
    Kf = V                                                   # layer thickness 1
    J1 = D1 * Kf * c * math.exp(-V) / (1 - math.exp(-V))
    J2 = -D2 * Kf * c / (1 - math.exp(-V))
    Ja = Da * c * Kf
    near(J1 + J2, Ja, 1e-9 * (abs(Ja) + abs(J1)))
    # march c1 and c2 and check end values and c1+c2 = c
    c1, c2, N = c, 0.0, 4000
    for i in range(N):
        h = 1 / N
        f1 = lambda y: -J1 / D1 - Kf * y
        f2 = lambda y: -J2 / D2 - Kf * y
        k1 = f1(c1); c1n = c1 + h * f1(c1 + h / 2 * k1)
        k2 = f2(c2); c2n = c2 + h * f2(c2 + h / 2 * k2)
        c1, c2 = c1n, c2n
        if i % 500 == 0:
            near(c1 + c2, c, 1e-5 * c)
    near(c1, 0, 1e-5 * c)
    near(c2, c, 1e-5 * c)

# combined cell, pp.168-169
e1 = K * 291 * ln(.103 / .0091)
near(e1, .0607, 5e-5)
s_print = .0613 + .0394 + .0215
near(s_print, .1222, 1e-9)
print(f"combined: part 1 {e1:.4f} (printed 0.0613); sum printed {s_print:.4f} {100*(s_print/.118-1):+.1f}%, "
      f"with 0.0607: {e1+.0394+.0215:.4f} {100*((e1+.0394+.0215)/.118-1):+.1f}%")
near(100 * (s_print / .118 - 1), 3.6, .1)
near(100 * ((e1 + .0394 + .0215) / .118 - 1), 3.1, .05)
r = .0394 / (K * 291 * (272 - 54) / 326)
near(r, 2.354, .005)
print(f"junction part uses ln p1/p2 = {r:.3f} against ln of concentration ratio {ln(.103/.0091):.3f}")

# electrode + junction = whole cell = reversible-work result, any valence
for _ in range(200):
    zp, zm = random.randint(1, 3), random.randint(1, 3)
    g_ = math.gcd(zp, zm)
    nup, num = zm // g_, zp // g_
    up, um = random.uniform(1, 10), random.uniform(1, 10)
    Dp, Dm = up / zp, um / zm
    t = zp * Dp / (zp * Dp + zm * Dm)
    near(t, up / (up + um), 1e-12)
    L = ln(random.uniform(1.1, 100))                         # ln(cI/cII)
    junction = (t / zp - (1 - t) / zm) * L
    anion_cell = L / zm + junction
    cation_cell = -L / zp + junction
    g = nup + num
    near(anion_cell, t * g / (nup * zp) * L, 1e-12)
    near(cation_cell, -(1 - t) * g / (num * zm) * L, 1e-12)

# exercise: silver cell AgNO3 0.1 / 0.01 at 18 C with t- = 0.527
L = ln10
tm = .527
el = -rt(291) * L
jn = rt(291) * (2 * (1 - tm) - 1) * L * 1
print(f"silver cell: electrodes II-I {1000*el:.2f} mV, junction {1000*jn:.2f} mV, sum {1000*(el+jn):.2f} mV")
near(1000 * el, -57.74, .02)
near(1000 * jn, -3.12, .02)
near(1000 * (el + jn), -60.86, .02)
near(el + jn, -2 * tm * rt(291) * L, 1e-12)

# calomel HCl cell, 10:1
t_H = tp("H", "Cl")
el_c = rt(291) * ln10
jn_c = rt(291) * (2 * t_H - 1) * ln10
print(f"calomel HCl 10:1: electrodes {1000*el_c:.1f}, junction {1000*jn_c:.1f}, cell {1000*(el_c+jn_c):.1f} mV")
near(1000 * el_c, 57.74, .05)
near(1000 * jn_c, 38.6, .1)
near(1000 * (el_c + jn_c), 96.4, .1)

# work per faraday for the HCl 10:1 cell
w = F * (el_c + jn_c)
near(w, -t_H * 2 * R * 291 * ln(0.1), 1e-6)
print(f"free energy per faraday {w/1000:.2f} kJ")
near(w / 1000, 9.30, .02)

# Grid of the ions: fraction moved
print(f"t_H {t_H:.3f} t_Cl {1-t_H:.3f}")
near(t_H, .834, .001)
# combined cell with the junction of equal splitting, (30.370) at 0.0091 (review repair)
j3 = planck("H", "K")
total = e1 + .0394 + j3
print(f"combined with (30.370): {e1:.4f} + 0.0394 + {j3:.4f} = {total:.4f}, {100*(total/.118-1):+.1f}%")
near(j3, .0282, 5e-5)
near(round(e1, 4) + .0394 + round(j3, 4), .1283, 5e-5)
near(total, .128, 5e-4)
near(100 * (total / .118 - 1), 9, 0.5)
assert T6["KCl"] == .0215
# anion transport numbers of the liquid chains, read in (30.362) with 1 = chlorate, 2 = benzenesulfonate
near(-rt(291) * ((1 - 2 * n1) - (1 - 2 * n2)) * ln10, .0183, 1e-4)
print("PASS")
