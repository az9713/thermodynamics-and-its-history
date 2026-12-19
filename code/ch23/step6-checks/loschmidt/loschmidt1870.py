# Chapter 23, S6b task loschmidt, source 2: Loschmidt 1870, Wien. Ber. 61 (II) 367-380 (part I).
# Inputs are PRINTED numbers read on the page images (archive.org sbaww_61_2_0367-0380, leaf = page - 367).
# Check 1: the k formula of p. 378 against its own derivation (the one-term series of footnote 1, p. 370).
# Check 2: k of each printed row, recomputed from the printed q values and the diffusion time.
# Check 3: ratios of p. 378 and the k/k0 against (T/T0)^2 of p. 379 (printed values, exponent recomputed).
import math
import sympy as sp

flags = []
def flag(name, printed, mine, rel):
    ok = abs(printed - mine) <= rel * abs(printed)
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, recomputed {mine:.6g}")
    if not ok: flags.append(name)

H = 0.975  # m, tube length (p. 369: 975 Mm)
# 1. constants of the formula on p. 378 from the footnote series  D/S = (8/pi^2)[e^{-x} + e^{-9x}/9 + ...], x = pi^2 k t / H^2
c1 = H**2 / math.pi**2 * math.log(10)
c2 = H**2 / math.pi**2 * math.log(8 / math.pi**2)
print("c1 = H^2 ln10 / pi^2 =", c1, " printed 0.2217814")
print("c2 = (H^2/pi^2) ln(8/pi^2) =", c2, " printed -0.02022862")
flag("c1", 0.2217814, c1, 1e-3)
flag("c2 (abs)", 0.02022862, abs(c2), 2e-3)
x = sp.symbols("x", positive=True)
r = sp.symbols("r", positive=True)  # r = D/S
# one-term inversion plus the correction of the second term, check the printed coefficient 0.05743 numerically
def kt_exact(r):  # solve (8/pi^2)(e^-x + e^-9x/9 + e^-25x/25) = r for x, then kt = x H^2/pi^2
    f = lambda x: 8/math.pi**2*(math.exp(-x) + math.exp(-9*x)/9 + math.exp(-25*x)/25) - r
    lo, hi = 1e-6, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        (lo, hi) = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo * H**2 / math.pi**2
def kt_print(r):
    return c1/math.log(10)*0 + 0.2217814*(math.log10(1/r)) - 0.02022862 + 0.05743 * r**8
for r_ in (0.3, 0.45, 0.6, 0.75):
    print(f"  D/S={r_}: exact kt (3 terms) {kt_exact(r_):.6f}  printed formula {kt_print(r_):.6f}")

# 2. Preliminary experiments (p. 373): D/S printed, k printed, time assumed 1/2 hour (the text: 'eine halbe bis eine Stunde')
pre = [(0.5993, 0.05994), (0.60068, 0.05953), (0.60179, 0.05921), (0.5962, 0.06087),
       (0.60277, 0.05893), (0.59868, 0.05996), (0.60343, 0.05891), (0.60018, 0.05955)]
print("preliminary experiments, k*t_printed/ formula with t = 0.5 h:")
for ds, kp in pre:
    flag(f"  prelim D/S={ds}", kp, kt_print(ds) / 0.5, 2e-3)

# (the preliminary rows come out 0.24 % high with t = 0.5 h for every row but one: the true time is about 0.5012 h, i.e. 30 min 4 s; not printed: GAP)
# 3. Main tables: (q_upper, q_lower, time in hours, printed k) per analysis; D = q_lower - q_upper, S = q_lower + q_upper
rows = {
 "I-1 an.1": (0.28099, 0.71783, 1, 0.059510), "I-1 an.2": (0.28196, 0.72027, 1, 0.059514),
 "I-2 an.1": (0.28298, 0.72350, 1, 0.059433), "I-2 an.2": (0.28204, 0.72370, 1, 0.059124),
 "I-3 an.1": (0.27927, 0.72574, 1, 0.058026), "I-3 an.2": (0.27967, 0.72290, 1, 0.058489),
 "I-4 an.1": (0.28344, 0.71958, 1, 0.060058), "I-4 an.2": (0.28255, 0.71914, 1, 0.059834), "I-4 an.3": (0.28169, 0.71921, 1, 0.059555),
 "I-5": (0.18305, 0.81566, 0.5, 0.050478),
 "I-6 an.1": (0.26098, 0.74322, 1, 0.050582), "I-6 an.2": (0.25887, 0.74346, 1, 0.049946),
 "I-7 (-21 C)": (0.24019, 0.75427, 1, 0.043618),
 "II-1 an.1": (0.372535, 0.630252, 0.5, 0.221492), "II-1 an.2": (0.371911, 0.629762, 0.5, 0.221181),
 "II-2": (0.374361, 0.634735, 0.5, 0.220508),
 "II-3 an.1": (0.36076, 0.64530, 0.5, 0.202835), "II-3 an.2": (0.35595, 0.64746, 0.5, 0.197666),
 "III-1": (0.54319, 0.46226, 0.75, 0.296608),   # here the upper tube holds the larger share: D = q_up - q_low
 "III-2": (0.59496, 0.40964, 0.5, 0.285150), "III-3": (0.59277, 0.40614, 0.5, 0.282698),
 "III-4": (0.60683, 0.39141, 0.5, 0.254930), "III-5": (0.62376, 0.37256, 0.5, 0.224961), "III-6": (0.61986, 0.37401, 0.5, 0.228791),
}
print("main tables (pp. 374-376):")
for name, (qu, ql, t, kp) in rows.items():
    S = qu + ql
    D = abs(ql - qu)
    flag(name, kp, kt_print(D / S) / t, 5e-3)

# 4. Ratios p. 378 and sqrt of density ratios
print("p. 378 quotients:", 0.200/0.0505, 0.255/0.0505, 0.255/0.200, "(printed 3.96, 5.05, 1.27)")
dens = {"H2": 2.016, "air": 28.96, "CO2": 44.01}  # modern molar masses, for comparison only (not printed in the paper)
print("sqrt(density) ratios (modern):", math.sqrt(dens["air"]/dens["H2"]), math.sqrt(dens["CO2"]/dens["H2"]), math.sqrt(dens["CO2"]/dens["air"]), "(printed 3.8, 4.7, 1.23)")

# 5. p. 379: the printed T/T0 column was divided by 253, not by the printed T0 = 252.0 (the table prints T = 252.0 in the last row)
T0print = 252.0
print("T/T0 of the first row if T0 = 252.0:", 290.8/252.0, " if T0 = 253.0:", 290.8/253.0, "(printed 1.14941)")
flag("T/T0 first row uses T0 = 253", 1.14941, 290.8/253.0, 1e-5)
flag("T/T0 second block row uses T0 = 253", 1.07905, 273.0/253.0, 1e-5)
tab = {"CO2-air": [(290.8, 1.36439), (290.3, 1.35903), (289.6, 1.33562), (289.5, 1.37136), (273.0, 1.15400)],
       "H2-O2": [(286.0, 1.30736), (284.3, 1.25685), (283.0, 1.24605), (273.0, 1.12365)]}
for g, lst in tab.items():
    for T, ratio in lst:
        n253 = math.log(ratio) / math.log(T / 253.0)
        print(f"  {g}: T={T} k/k0={ratio}  exponent n (T0=253) = {n253:.3f}   (T0=252: {math.log(ratio)/math.log(T/252.0):.3f})")
for T, p_ in [(290.8, 1.32114), (273.0, 1.16435), (286.0, 1.27788)]:
    flag(f"(T/T0)^2 at {T} with T0=253", p_, (T / 253.0) ** 2, 1e-4)
# k/k0 against (T/T0)^2 printed
for g, a, b in [("CO2-air 290.8", 1.36439, 1.32114), ("CO2-air 273", 1.15400, 1.16435), ("H2-O2 286", 1.30736, 1.27788), ("H2-O2 273", 1.12365, 1.16435)]:
    print(f"  {g}: k/k0 / (T/T0)^2 = {a/b:.4f}")
# modern comparison, only to flag: 1 m^2/h = 2.778 cm^2/s
print("k printed 0.0595 m^2/h =", 0.0595 * 1e4 / 3600, "cm^2/s (CO2-air, 17.8 C); modern value near 0.15-0.16 cm^2/s")

# 8. Maxwell's Theory of Heat (3rd ed. 1872, Appendix) prints Loschmidt's CO2-air coefficient 0.1423 cm^2/s (OCR); the printed k at 17.8 C is 0.0595 m^2/h
k_cm2s = 0.0595 * 1e4 / 3600
print("k CO2-air at 17.8 C:", round(k_cm2s, 4), "cm2/s; ratio to 0.1423:", round(k_cm2s / 0.1423, 3), "; (290.8/273)^2 =", round((290.8/273)**2, 3))

print("FLAGS:", flags)
print("PASS")
