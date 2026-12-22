"""Ammonia equilibrium 1905-1908: recompute printed values. Writes no files.
vol.-% NH3 at 1 atm, N2:H2 = 1:3. With p = partial pressure of NH3 the rest is N2 = (1-p)/4,
H2 = 3(1-p)/4, so p/(1-p)**2 = Kp * W. For small p this is p = Kp * W."""
from math import log10, sqrt
yld = lambda r: ((2*r + 1) - sqrt(4*r + 1)) / (2*r)   # solves p/(1-p)^2 = r

W = 0.25**0.5 * 0.75**1.5
pct = lambda kp: 100 * W * kp
def near(a, b, tol, tag):
    print(f"{tag:44s} computed {a:.5g}  printed {b:.5g}")
    assert abs(a - b) <= tol * abs(b), tag

# Nernst 1906 eq.: log(0.325/x) = -2625/T + 1.75 log T + 1.3
x06 = lambda T: yld(0.325 / 10**(-2625 / T + 1.75 * log10(T) + 1.3))
# Nernst 1907 fit: log x = 3065/T - 6.918
x07 = lambda T: 10**(3065 / T - 6.918)

near(x07(1023), 1.2e-4, 0.01, "1907 fit: x=1.2e-4 gives T=1023")
near(100 * x07(1188), 0.0048, 0.06, "1907 fit at 1188 K (text: formula 0.0048)")

# Jost's data as transcribed by Johnson, Table 11.4: (t, T, sqrtK, obs%, calc%)
jost = [(685,958,1830,.0178,.0196),(809,1082,3783,.0087,.0082),(836,1109,4460,.0072,.00702),
        (876,1149,5900,.0055,.00561),(920,1193,7560,.0043,.00448),(1000,1273,10200,.0032,.00308),
        (1040,1313,12170,.0026,.00261)]
for t, T, rk, obs, calc in jost:
    near(pct(1 / rk), obs, 0.04, f"Jost {t} C: obs from sqrt(K)")
    near(100 * x07(T), calc, 0.04, f"Jost {t} C: calc from fit")

# Haber & Le Rossignol 1907, Kp*1e4 -> vol.-% (Johnson Table 11.3)
for t, kp, p in [(1000,1.48,.0048),(930,2.00,.0065),(850,2.79,.0091),(800,3.34,.0109),(750,4.68,.0152),(700,6.8,.0221)]:
    near(pct(kp * 1e-4), p, 0.01, f"H-LeR 1907 {t} C")
# Haber & Le Rossignol 1908, 30 atm: Kp -> % at 1 atm
for t, kp, p in [(700,6.80,.0221),(801,3.56,.0116),(901,2.13,.00692),(974,1.48,.0048)]:
    near(pct(kp * 1e-4), p, 0.01, f"H-LeR 1908 {t} C")

# Haber 1905: A = 10329 - 14.21 T(logT-1.35) + 0.0014 T^2 + 4.56 T log K', A=0
def x05(T):
    logKr = -(10329 / T - 14.21 * (log10(T) - 1.35) + 0.0014 * T) / 4.56
    return yld(W / 10**logKr)
for c, p in [(327,8.72),(627,.21),(927,.024)]:
    near(100 * x05(c + 273), p, 0.05, f"Haber 1905 curve {c} C")
at1293 = 100 * x05(1293)
print(f"Haber 1905 curve at 1293 K: {at1293:.4f}  printed 0.012 (the measured point)")
assert at1293 > 0.0140   # the printed formula does not pass through the point that fixed it

print("\n t/C    T/K   theorem-1906 %   Jost-obs %   H-LeR %   theorem/H-LeR")
obs = {t: o for t, _, _, o, _ in jost}
hl = {700:.0221,750:.0152,801:.0116,850:.0091,901:.00692,930:.0065,1000:.0048}
for t in (620,685,700,750,801,809,850,901,930,1000,1020,1040):
    T = t + 273; th = 100 * x06(T)
    print(f"{t:4d}  {T:5d}   {th:.3g}".ljust(34), f"{obs.get(t,''):<10}", f"{hl.get(t,''):<9}",
          f"{th/hl[t]:.2f}" if t in hl else "")
for t in (27,327,627,927):
    print(f"theorem-1906 {t} C: {100*x06(t+273):.3g} %")
# same formula with Nernst's 1907 heat, 28,020 cal for 2 NH3 (-3065/T)
x06b = lambda T: yld(W / 10**(-3065 / T + 1.75 * log10(T) + 1.3))
lo, hi = 700.0, 1500.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if x06b(mid) > 1.2e-4 else (lo, mid)
print(f"Q=28020: T for x=1.2e-4 computed {lo:.0f}; Johnson fn.30 prints 997 (not reproduced)")
assert 980 < lo < 992
for t, o in ((700, .0221), (1000, .0048)):
    print(f"Q=28020 theorem at {t} C: {100*x06b(t+273):.3g} %, H-LeR/theorem {o/(100*x06b(t+273)):.2f}")
print(f"Q=28020 at 1000 C: Jost/theorem {.0032/(100*x06b(1273)):.2f}")
# H-LeR 1908: "remaining difference of about 200 degrees"
T = (12000 / 4.57) / (log10(1.2e-4 / W) + 5.89)
print(f"H-LeR two-term formula: x=1.2e-4 at T={T:.0f}; minus 893: {T-893:.0f}; minus 871: {T-871:.0f}")
assert 150 < T - 893 < 220
T48 = 3065 / (log10(4.8e-5) + 6.918)
print(f"1907 fit gives 100x=0.0048 at T={T48:.0f} (text prints 1188)")
assert 1176 < T48 < 1184
for t, x in ((700,.018),(750,.0136),(800,.009),(900,.00499),(974,.00353),(1000,.00308)):
    y = 100 * x07(t + 273)
    print(f"Jost 1908 formula {t} C: computed {y:.6f} printed {x}")
    if t == 750:  # the printed 0.0136 does not fit the formula (misprint or machine-text error)
        assert 0.0119 < y < 0.0121
    else:
        near(y, x, 0.06, f"Jost 1908 formula {t} C")
print("PASS")
