"""Recompute every printed number of Nernst, ZPC 4 (1889) 129-181, that carries an argument.
Data are typed from the page images. No network. Ends with PASS."""
from math import log

def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)

# p.138, the constant
p0 = 23080 * 981000 * 1.037e-4
near(p0 / 1e8, 0.02347, 2e-5)
near(p0 / 1e8 / 273, 0.860e-4, 2e-8)
K = 0.860e-4
R_F = 8.314462618 / 96485.33212
print("R/F modern", R_F, "diff %", 100 * (K / R_F - 1))
print("p.139 limit 0,18 deg, ratio 1000:", R_F * 273.15 * log(1000), R_F * 291.15 * log(1000))

# p.133 mobilities at 18 deg
u = dict(K=52, NH4=50, Na=32, Li=24, Ag=42, H=272)
v = dict(Cl=54, Br=55, J=55, NO3=48, ClO3=43, Ac=26, OH=143)
f = lambda a, b: (a - b) / (a + b)

# Tab. I, p.142
near(log(10) / log(5), 1.43, 0.005)
near(0.0146 / 0.0101, 1.45, 0.005)
d = (1 - 2 * 0.505) - (1 - 2 * 0.346)
for r, obs in ((10, 0.0146), (5, 0.0101)):
    pred = K * 291 * abs(d) * log(r)
    print("Tab I predicted", round(pred, 4), "obs/pred", round(obs / pred, 3))

# Tab. II, p.143
kcl = f(52, 54)
rows = [("KCl,NaCl", kcl - f(32, 54), 0.237, 0.0111, 0.0469),
        ("KCl,LiCl", kcl - f(24, 54), 0.366, 0.0183, 0.0500),
        ("KCl,NH4Cl", kcl - f(50, 54), 0.019, 0.0004, 0.0211),
        ("NH4Cl,NaCl", f(50, 54) - f(32, 54), 0.218, 0.0098, 0.0450),
        ("KCl,HCl", kcl - f(272, 54), -0.688, -0.0357, 0.0519),
        ("KCl,HNO3", kcl - f(272, 48), -0.719, -0.0378, 0.0526),
        ("KCl,HC9", kcl - f(272, 16.9), -0.902, -0.0469, 0.0520)]
near(0.287 / 0.713 * 42, 16.9, 0.05)
for name, calc, pr, e, q in rows:
    near(calc, pr, 0.0012)
    near(e / pr, q, 7e-5)
    if round(e / pr, 4) != q: print("Tab II", name, "quotient", e / pr, "printed", q)
# p.144
near((273 + 18) * log(10), 670, 0.1)
acids = (0.0519 + 0.0526 + 0.0520) / 3
other = (0.0469 + 0.0500) / 2
near(acids, 0.0522, 5e-5); near(other, 0.0485, 6e-5)
near(acids / 670, 0.78e-4, 5e-7); near(other / 670, 0.72e-4, 5e-7)
near(log(10.47 / 1.147) / log(10), 0.960, 5e-4)
near(100 * (0.860 / 0.81 - 1), 6, 0.5); near(100 * (1 - 0.75 / 0.860), 13, 0.5)

# Tab. III, IV, p.145
n = dict(ClO3=0.505, NO3=0.527, ClO4=0.516, C9=0.287, C6=0.346)
for an, e, col, q in (("NO3", 0.0026, 0.044, 0.0591), ("ClO4", 0.0016, 0.022, 0.0727),
                      ("C9", -0.0214, -0.436, 0.0491), ("C6", -0.0146, -0.318, 0.0460)):
    near(2 * (n[an] - n["ClO3"]), col, 1e-9)
    print("Tab IV", an, "quotient", round(e / col, 5), "printed", q, "K", round(e / col / 670 * 1e4, 3))

# pp.155-156 silver cell
prod = K * 291 * 2 * 0.527 * 2.302
print("silver product", prod, "printed 0.0608")
near(prod, 0.06072, 5e-6)
near(log(8.86 / 1.017) / 2.302, 0.940, 5e-4)
print("silver corrected", prod * 0.940, "printed 0.0572; observed 0.055")

# pp.157-158 resistance readings
for seq, m1, m2 in (([308, 314, 328, 329, 322], 320, 323.2),
                    ([319, 326, 338, 332, 325], 328, 330.2),
                    ([362, 351, 334, 334, 315], 339, 333.5)):
    near(sum(seq) / 5, m1, 0.3); near(sum(seq[1:]) / 4, m2, 0.3)

# Tab. V, p.161: column VI = eq.(11) with concentration ratio
tabV = [("HCl", 272, 54, .105, .0180, .0710, .0717, .0736),
        ("HCl", 272, 54, .1, .01, .0926, .0939, .0962),
        ("HBr", 272, 55, .126, .0132, .0932, .0917, .0940),
        ("KCl", 52, 54, .125, .0125, .0532, .0542, .0565),
        ("NaCl", 32, 54, .125, .0125, .0402, .0408, .0429),
        ("LiCl", 24, 54, .1, .01, .0354, .0336, .0355),
        ("NH4Cl", 50, 54, .1, .01, .0546, .0531, .0554),
        ("NaBr", 32, 55, .125, .0125, .0417, .0404, .0425),
        ("NaAc", 32, 26, .125, .0125, .066, .0604, .0636),
        ("NaOH", 32, 143, .235, .030, .0178, .0183, .0188),
        ("NH4OH", 50, 143, .305, .032, .024, .0188, .0293),
        ("KOH", 52, 143, .1, .01, .0348, .0298, .0307)]
for name, a, b, m1, m2, obs, corr, unc in tabV:
    calc = K * 291 * 2 * a / (a + b) * log(m1 / m2)
    print(f"{name:6s} VI {calc:.4f} ({unc})  V/VI {corr/unc:.3f}  (obs-V)/V {100*(obs/corr-1):+.1f}%")

# pp.161-162 junction/electrode ratio
near(f(272, 54), 0.67, 0.005)
print("LiOH ratio", -f(24, 143), "printed 0.72")

# p.163 eq.(12)-(14)
RT20 = 8.314e7 * 293
factor = 2 * 0.000933 * RT20 / 18.015
print("2*0.000933*pi0V0 (cgs)", factor, "-> volt", factor * 1e-8, "printed 0.02542e-8 (exponent)")
near(0.867e-4 * 293, 0.02542, 3e-5)

# p.165 Miesler
near(K * 291 * 2 * 0.527 * log(2), 0.0183, 5e-5)
print("AgAc with p.133 mobilities", K * 291 * 2 * 26 / 68 * log(2), "printed 0.0129; needs n =",
      0.0129 / (2 * K * 291 * log(2)))

# pp.168-169 combined cell
e1 = K * 291 * log(0.103 / 0.0091)
ratio_k = 0.0394 / (K * 291 * f(272, 54))
print("part1", e1, "printed 0.0613; ln k1/k2", ratio_k, "part1 with k", K * 291 * ratio_k)
near(e1, 0.0607, 5e-5)
near(0.0613 + 0.0394 + 0.0215, 0.1222, 1e-9)
print("sum recomputed", e1 + 0.0394 + 0.0215, "sum one ratio", K * 291 * ratio_k + 0.0394 + 0.0215, "obs 0.118")

# Tab. VII-IX, pp.172-173
th = {"HCl": [(.2, .1, 30, .0104, .0132, 1.3), (.2, .01, 14, .0050, .0085, .83),
              (.1, .01, 30, .0132, .0179, .69), (.1, .01, 19, .0082, .0115, .76)],
      "NaOH": [(.24, .06, 37, .0154, .0192, .91), (.24, .015, 17, .0072, .0099, .58),
               (.06, .015, 37, .0192, .0223, .60)],
      "LiCl": [(.1, .01, 30, .0195, .0254, .86), (.1, .01, 14, .0094, .0126, .99)]}
pm, rm = [], []
for name, rows_ in th.items():
    calc = [(e2 - e1_) / (dt * log(m1 / m2)) * 1e4 for m1, m2, dt, e1_, e2, p in rows_]
    for c, r in zip(calc, rows_):
        print(name, "printed", r[5], "recomputed", round(c, 3))
    pm.append(sum(r[5] for r in rows_) / len(rows_)); rm.append(sum(calc) / len(calc))
print("means printed rows", pm, sum(pm) / 3, "recomputed", rm, sum(rm) / 3)
near(sum(pm) / 3, 0.84, 0.005)
print("PASS")

# Tab. V column V with conductivities of Kohlrausch, Wied. Ann. 26 (1885), Tab. IV, pp.195-197
# (10^8 k/m; page images read). Interpolation linear in log m (agent's choice; the paper states none).
LAM = {"HCl": {0.01: 3416, 0.03: 3369, 0.1: 3244, 0.5: 3017},
       "KCl": {0.01: 1147, 0.03: 1107, 0.1: 1047, 0.5: 958},
       "NaCl": {0.01: 962, 0.03: 920, 0.1: 865, 0.5: 757},
       "LiCl": {0.01: 875, 0.1: 775},
       "NH4Cl": {0.01: 1142, 0.1: 1035},
       "KAc": {0.01: 879, 0.03: 841, 0.1: 784, 0.5: 671},
       "NaOH": {0.03: 1800, 0.05: 1740, 0.1: 1700, 0.5: 1630},
       "KOH": {0.01: 2124, 0.1: 1986},
       "NH3": {0.03: 50, 0.05: 43, 0.1: 31, 0.5: 12}}

def lam(name, m):
    t = LAM[name]
    ks = sorted(t)
    if m in t:
        return t[m]
    lo = max(k for k in ks if k < m); hi = min(k for k in ks if k > m)
    w = (log(m) - log(lo)) / (log(hi) - log(lo))
    return t[lo] + w * (t[hi] - t[lo])

table_for = {"HBr": "HCl", "NaBr": "NaCl", "NaAc": "KAc", "NH4OH": "NH3"}
print("-- column V")
for name, a, b, m1, m2, obs, corr, unc in tabV:
    tn = table_for.get(name, name)
    ratio = m1 * lam(tn, m1) / (m2 * lam(tn, m2))
    calc = K * 291 * 2 * a / (a + b) * log(ratio)
    print(f"{name:6s} V recomputed {calc:.4f} printed {corr:.4f} table {tn}")
near(log(10.47 / 1.147), log(0.1 * lam("KCl", 0.1) / (0.01 * lam("KCl", 0.01))), 1e-9)
print("PASS")
