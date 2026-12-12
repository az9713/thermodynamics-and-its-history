"""Delaroche and Berard 1813, Annales de chimie t.85, memoir pp. 72-110 and 113-182 (Gallica scan on Wikimedia Commons).
Data copied from the page images (the PDF text layer damages digits). Page rule: PDF index = printed page + 3 (pp. 72-114),
+5 (pp. 115-126), +7 (pp. 127-182); two fold-out tables: index 118 (printed 'pag. 114') and 132 (printed 'pag. 126').
Every derived figure is recomputed from printed inputs. FLAG = difference above 0.25 per cent of the printed value;
note = more than one unit of the last printed digit but under 0.25 per cent."""
import datetime
from math import log

ALPHA = 0.00375  # fitted below: litres at 0 C = litres / (1 + ALPHA*t); not printed by the authors (agent's fit)
flags = []


def cmp(label, printed, computed, unit):
    d = computed - printed
    if abs(d) <= unit * 1.0001:
        tag = "ok"
    elif abs(d) <= 0.0025 * abs(printed):
        tag = "note"
    else:
        tag = "FLAG"
        flags.append(label)
    print(f"  {tag:4s} {label}: printed {printed} computed {computed:.5g} diff {d:+.4g}")


print("== dates ==")
for lab, d in [("prize question proposed (p.72, IMG)", (1811, 1, 7)), ("first memoir deposited (p.81, IMG; OCR reads 5)", (1812, 2, 3)),
               ("the other reading 5 Feb 1812", (1812, 2, 5)), ("title leaf of t.85", (1813, 1, 31)), ("prize date 'commencement de 1813'", (1813, 1, 1))]:
    print(" ", lab, d, datetime.date(*d).strftime("%A"))

print("== TABLE 1 (printed 'pag. 114'; 11 columns) ==")
# name, litres, T thermometer, baro, litres at 0 (printed), Tin, Tcal stationary, Tair, lost, col9, col10, col11
T1 = [
    ("air 1", 36.91, 6.8, 0.7405, 35.99, 97.6, 25.185, 7.262, 72.415, 15.423, 15.423, 15.644),
    ("air 2", 30.55, 11.2, 0.7548, 29.30, 97.3, 25.067, 9.776, 72.233, 12.791, 15.753, 15.824),
    ("H2 1", 37.84, 8.9, 0.7494, 36.62, 95.8, 24.765, 8.040, 71.035, 14.225, 14.254, 14.388),
    ("H2 2", 31.50, 12.1, 0.7545, 30.14, 95.7, 25.807, 12.017, 69.893, 11.290, 13.972, 14.040),
    ("CO2 1", 36.11, 7.2, 0.7582, 35.16, 96.8, 27.548, 6.552, 69.278, 18.496, 19.791, 19.798),
    ("CO2 2", 30.95, 12.2, 0.7520, 29.60, 97.15, 29.598, 12.016, 67.552, 15.082, 19.662, 19.801),
    ("O2 1", 37.42, 9.0, 0.7484, 36.20, 97.71, 25.769, 8.158, 71.941, 15.111, 15.124, 15.281),
    ("O2 2", 31.30, 12.6, 0.7503, 29.89, 96.30, 27.764, 13.205, 68.536, 12.059, 15.344, 15.449),
    ("N2O", 30.31, 9.0, 0.7582, 29.32, 97.00, 27.924, 8.923, 69.076, 16.501, 21.235, 21.246),
    ("olefiant", 30.85, 10.0, 0.7500, 29.74, 97.35, 30.288, 9.258, 67.062, 18.530, 24.220, 24.435),
    ("CO", 30.85, 9.0, 0.7555, 29.84, 97.55, 24.505, 8.475, 73.045, 13.530, 16.177, 16.270),
]
ref = T1[0]
C_RATIO = (1.2396 - 1) / (1.3583 - 1)  # authors' proportion, p.142-143 (printed 'section V')
for n, L, t, p, L0, Tin, Tc, Ta, lost, c9, c10, c11 in T1:
    print(f" {n}")
    cmp(n + " col4 litres at 0", L0, L / (1 + ALPHA * t), 0.01)
    cmp(n + " col8 lost = Tin - Tcal", lost, Tin - Tc, 0.001)
    cmp(n + " col9 = Tcal - Tair - 2.5", c9, Tc - Ta - 2.5, 0.001)
    comp10 = c9 * (ref[4] / L0) * (ref[8] / lost)
    cmp(n + " col10 scaled to air-1 litres and fall", c10, comp10, 0.001)
    comp11 = c10 * (1 + C_RATIO * (0.76 / p - 1))
    cmp(n + " col11 brought to 0.76 m", c11, comp11, 0.001)
print("  (the CO baro 0.7555 of table 1 gives col11 15.99 wrong; with 0.7535, as in table 2, col11 is:",
      round(16.177 * (1 + C_RATIO * (0.76 / 0.7535 - 1)), 3), "printed 16.270)")
means1 = {"air": ((15.644, 15.824), 15.734), "H2": ((14.388, 14.040), 14.214), "CO2": ((19.798, 19.801), 19.800), "O2": ((15.281, 15.449), 15.365)}
for k, (v, m) in means1.items():
    cmp("mean " + k, m, sum(v) / 2, 0.001)
vol = {"H2": (14.214, 0.9033), "CO2": (19.800, 1.2583), "O2": (15.365, 0.9765), "N2O": (21.246, 1.3503), "olefiant": (24.435, 1.5530), "CO": (16.270, 1.0340)}
print(" per equal volume, air = 1 (pp.116-117)")
for k, (m, pr) in vol.items():
    cmp("vol " + k, pr, m / 15.734, 0.0001)
dens = {"H2": (0.0732, 0.9033, 12.3401), "CO2": (1.5196, 1.2583, 0.8280), "O2": (1.1036, 0.9765, 0.8848), "N2": (0.9691, 1.0, 1.0318),
        "N2O": (1.5209, 1.3503, 0.8878), "olefiant": (0.9885, 1.5530, 1.5763), "CO": (0.9569, 1.0340, 1.0805)}
print(" per equal weight = per volume / specific gravity (table p.157)")
for k, (d, v, w) in dens.items():
    cmp("weight " + k, w, v / d, 0.0001)

print("== TABLE 2 (printed 'pag. 126'; Rumford-type, 4 deg and 2 deg rises) ==")
# gas: baro, Tin, lost, rows (litres, T, litres0, effect col9, effect col10, litres needed col11, rise), mean printed
T2 = {
    "air": (0.7580, 11, 85.662, [(81.4, 78.17, 3.705, 3.705, 85.04, 4), (40.2, 38.61, 1.852, 1.852, 84.24, 2), (79.9, 76.73, 3.705, 3.705, 83.48, 4), (38.2, 36.69, 1.852, 1.852, 80.04, 2)], 83.20),
    "H2": (0.7580, 12.5, 83.057, [(89.6, 86.04, 3.610, 3.610, 93.16, 4), (44.7, 42.93, 1.805, 1.805, 92.96, 2), (90.0, 86.43, 3.610, 3.610, 93.60, 4), (44.6, 42.85, 1.805, 1.805, 92.76, 2)], 93.12),
    "CO2": (0.7580, 10.8, 86.827, [(64.7, 62.14, 3.970, 3.970, 63.96, 4), (32.3, 31.02, 1.985, 1.985, 63.88, 2), (63.7, 61.18, 3.970, 3.970, 62.96, 4), (31.8, 30.54, 1.985, 1.985, 62.88, 2)], 63.42),
    "O2": (0.7503, 12.6, 83.633, [(82.9, 79.16, 3.646, 3.671, 84.88, 4), (41.3, 39.44, 1.823, 1.835, 84.60, 2), (84.0, 80.21, 3.646, 3.671, 86.00, 4), (41.95, 40.06, 1.823, 1.835, 85.92, 2)], 85.35),
    "N2O": (0.7582, 9.0, 88.135, [(59.6, 57.66, 3.800, 3.800, 62.92, 4), (59.7, 57.75, 3.800, 3.800, 63.04, 4), (30.2, 29.22, 1.900, 1.900, 63.76, 2)], 63.24),
    "olefiant": (0.7500, 10.0, 87.881, [(49.8, 48.00, 3.886, 3.920, 50.64, 4), (23.8, 23.00, 1.943, 1.960, 48.40, 2), (50.0, 48.19, 3.886, 3.920, 50.84, 4), (23.7, 22.84, 1.943, 1.960, 48.20, 2)], 49.52),
    "CO": (0.7535, 9.0, 89.080, [(77.6, 75.07, 3.705, 3.726, 84.48, 4), (38.2, 36.95, 1.852, 1.863, 83.16, 2), (78.0, 75.45, 3.705, 3.726, 84.88, 4), (39.5, 38.21, 1.852, 1.863, 85.96, 2)], 84.62),
}
means2 = {}
for g, (p, t, lost, rows, pm) in T2.items():
    print(f" {g} (baro {p}, T {t}, fall {lost})")
    vals = []
    for (L, L0, e9, e10, need, rise) in rows:
        cmp(f"{g} litres0 {L}", L0, L / (1 + ALPHA * t), 0.01)
        c10 = e9 * (1 + C_RATIO * (0.76 / p - 1))
        if abs(c10 - e10) > 0.0015:
            print(f"  note {g} col10 {e10} vs col9 corrected to 0.76 m by the authors' proportion {c10:.3f} (the printed col10 differs; pressure correction apparently not applied when |p-0.76|<=0.002)")
        cmp(f"{g} litres needed for 4 deg at 85 deg", need, L0 * (4 / e10) * (lost / 85), 0.01)
        vals.append(need)
    cmp(f"{g} mean", pm, sum(vals) / len(vals), 0.01)
    means2[g] = pm
printed_ratio2 = {"H2": 0.893, "CO2": 1.311, "O2": 0.974, "N2": 1.000, "N2O": 1.315, "olefiant": 1.680, "CO": 0.983}
print(" second procedure per volume, air = 1 (p.126, left column; right column = first procedure) against first procedure (p.116-117)")
first = {"H2": 0.9033, "CO2": 1.2583, "O2": 0.9765, "N2": 1.0, "N2O": 1.3503, "olefiant": 1.5530, "CO": 1.0340}
for g in ["H2", "CO2", "O2", "N2O", "olefiant", "CO"]:
    c = means2["air"] / means2[g]
    cmp(f"2nd-procedure ratio {g}", printed_ratio2[g], c, 0.001)
    print(f"        first {first[g]} second {c:.4f} difference {100*(c/first[g]-1):+.1f} per cent")

print("== SECTION IV water vapour (pp.129-131) ==")
moist = 41.3 - 29.8 - 2.0
dry_raw = 40.4 - 29.8 - 2.0
dry = dry_raw * 56 / 56.9
print(f"  moist effect {moist:.2f} (printed 9.5), fall 97.3-41.3 = {97.3-41.3:.1f} (printed 56); dry effect {dry_raw:.2f} (text layer 5.6; IMG 8.6), scaled to 56 deg: {dry:.3f} (printed 8.4)")
ratio_vol = 0.7596 / 0.0505
print(f"  volume ratio 0.7596/0.0505 = {ratio_vol:.2f} (printed 15.0 to 1)")
for lab, dr in [("as printed (8.4)", 8.4), ("unrounded (8.464)", dry)]:
    vap = (moist - dr) * ratio_vol
    spec_vol = vap / dr
    print(f"  {lab}: vapour effect {moist-dr:.3f}; equal-volume vapour effect {vap:.2f} (printed 16.5); per volume {spec_vol:.3f} (printed 1.96); per weight /0.625 = {spec_vol/0.625:.3f} (printed 3.136)")
for rounding in (0.05, -0.05):
    dr = 8.4 + rounding
    vap = (9.5 - dr) * 15.0
    print(f"  sensitivity: dry effect {dr:.2f}: per volume {vap/dr:.2f}")
cmp("vapour per weight x air 0.2669 = water-referred (printed 0.8470, p.165)", 0.8470, 3.136 * 0.2669, 0.0001)

print("== SECTION V compression experiment (pp.135-137) ==")
L0c = 31.10 / (1 + ALPHA * 5)
print(f"  litres at 0: {L0c:.3f}; pressure 0.7527 + 3.44/13.6 = {0.7527 + 3.44/13.6:.4f} (printed 0.2531 -> 1.0058; water 3.44 m / 0.2531 = {3.44/0.2531:.2f})")
print(f"  fall 96.90 - 22.832 = {96.90-22.832:.3f} (printed 74.63: differs by {74.63-(96.90-22.832):+.3f})")
for fall in (74.63, 96.90 - 22.832):
    e = 16.117 * (35.99 / L0c) * (72.415 / fall)
    print(f"  scaled effect with fall {fall:.3f}: {e:.3f} (printed 18.703) ratio to 15.423: {e/15.423:.4f} (printed 1.2127)")
    if abs(e - 18.703) > 0.0025 * 18.703:
        flags.append("compression scaled effect")
print(f"  pressure ratio 1.0058/0.7405 = {1.0058/0.7405:.4f} (printed 1.3583); mean of 1.2127 and 1.2665 = {(1.2127+1.2665)/2:.4f} (printed 1.2396)")
print(f"  per mass: 1.2396/1.3583 = {1.2396/1.3583:.4f} (printed 0.9126)")
print(f"  authors' proportion (1.3583-1):(1.2396-1) -> slope {C_RATIO:.5f}")

print("== SECTION VI means of the three ways (pp.144-153) ==")
w1 = 20.713 * (46.860 / 37.750) * (72.415 / 29.072)
print(f"  1st way: water current 37.750 g, fall 29.072, effect 20.713 -> {w1:.3f} (printed 64.045)")
cmp("1st way 15.734/64.045 (printed 0.2460, 0.2536 mean 0.2498)", 0.2460, 15.734 / 64.045, 0.0001)
cmp("1st way mean of 0.2460 and 0.2536", 0.2498, (0.2460 + 0.2536) / 2, 0.0001)
air_obs = (7.772 + 7.759) / 2
cal_obs = (28.543 + 28.613) / 2
print(f"  water-current observations: mean air {air_obs:.4f}, mean calorimeter {cal_obs:.4f}, excess {cal_obs-air_obs:.4f} (printed 20.713); with printed entry 57.55 the fall is {57.55-cal_obs:.3f} (printed 29.072)")
print(f"  printed effect 20.713 and fall 29.072 fit a calorimeter reading of {air_obs+20.713:.3f} and {57.55-29.072:.3f}: both 0.100 below the mean {cal_obs:.3f}")
print(f"  entry: no.1 reading 60.53 and 60.42 minus 2.7 = {60.53-2.7:.2f} and {60.42-2.7:.2f} (printed 57.55)")
print(f"  thermometer steps nos 2,3,1 (66.27,63.19,60.53): {66.27-63.19:.2f}, {63.19-60.53:.2f}")
tube = 3.1 * 72 / 80
print(f"  tube correction (Note 1, p.178): 3.1 deg at 80 deg difference -> at 72 deg by proportion {tube:.2f} (printed 2.5; used in every col9)")
flags.append("tube correction 2.5 printed vs 2.79 by the stated proportion")
print(f"    air-1 col9 with {tube:.2f}: {25.185-7.262-tube:.3f} against {25.185-7.262-2.5:.3f} (-{100*(tube-2.5)/15.423:.1f} per cent)")
alt = (cal_obs - air_obs) * (46.860 / 37.750) * (72.415 / (57.55 - cal_obs))
print(f"  with the two printed observations as they stand: effect {cal_obs-air_obs:.4f}, fall {57.55-cal_obs:.3f} -> scaled {alt:.3f}; air/water {15.734/alt:.4f} (printed 0.2460; mean of the two experiments 0.2498)")
print(f"  olefiant row 'litres0 23.8 -> 23.00' (col 4): 23.8/1.0375 = {23.8/1.0375:.2f}; col 11 48.40 fits litres0 22.94: {22.94*(4/1.960)*(87.881/85):.2f}")
print(f"  H2 rows: 89.6/86.04 = {89.6/86.04:.4f} = 1 + 0.00375*{(89.6/86.04-1)/0.00375:.1f} (printed T 12.5)")
if abs((cal_obs - air_obs) - 20.713) > 0.05:
    flags.append("water-current effect 20.713 vs 20.813 from the two printed observations")
# cooling
print(" cooling series 1: t=40 min Tcal 23.425, air 5.057; t=60: 20.507, air 4.937")
print(f"   excess over air+2.5 at t=40: {23.425-5.057-2.5:.3f}; cooling 23.425-20.507 = {23.425-20.507:.3f} (printed 2.918)")
cmp("cooling proportional to 15.734 (printed 2.887)", 2.887, 2.918 * 15.734 / (23.425 - 5.057 - 2.5), 0.001)
B = 15.734 - 2.887
cmp("B = 15.734 - 2.887", 12.847, B, 0.001)
S1 = 15.734 * log(15.734 / 12.847)
cmp("S = A ln(A/B) series 1", 3.1895, S1, 0.0001)
cmp("S mean of 3.1895 and 3.2089", 3.1992, (3.1895 + 3.2089) / 2, 0.0001)
cmp("S/2 = 1.5996", 1.5996, 3.1992 / 2, 0.0001)
mass = 556 + 328 * 0.112 + 107 * 0.038
cmp("calorimeter water equivalent 556+36.7+4.06 (printed 596.8)", 596.8, mass, 0.05)
cmp("13.183 = 596.8*1.5996/72.415", 13.183, 596.8 * 1.5996 / 72.415, 0.001)
cmp("2nd way 13.183/46.860 (printed 0.2813)", 0.2813, 13.183 / 46.860, 0.0001)
mass3 = 580 + 328 * 0.112 + 107 * 0.038
cmp("3rd way: 580 + 40.76 = 620.8", 620.8, mass3, 0.05)
cmp("3rd way 620.8*4/85 = 29.214", 29.214, 620.8 * 4 / 85, 0.001)
cmp("3rd way 29.214/108.320 (printed 0.2697)", 0.2697, 29.214 / 108.320, 0.0001)
cmp("mean of 0.2498, 0.2813, 0.2697 (printed 0.2669)", 0.2669, (0.2498 + 0.2813 + 0.2697) / 3, 0.0001)
print(f"  mass of air per litre implied: 46.860/35.99 = {46.860/35.99:.4f} g/l (35.99 l measured at 0.7405 m); 108.320/83.20 = {108.32/83.20:.4f} g/l (83.20 l at 0.76 m)")
print(f"  mass of 35.99 l at 0.7405 m if 1.3019 g/l holds at 0.76 m: {35.99*1.3019*0.7405/0.76:.3f} g (printed 46.860; ratio {46.860/(35.99*1.3019*0.7405/0.76):.4f})")

print("== table vs water (p.155 and p.165) = per-weight x 0.2669 ==")
w = {"H2": (12.3401, 3.2936), "CO2": (0.8280, 0.2210), "O2": (0.8848, 0.2361), "N2": (1.0318, 0.2754), "N2O": (0.8878, 0.2369), "olefiant": (1.5763, 0.4207), "CO": (1.0805, 0.2884)}
for g, (pw, pr) in w.items():
    cmp("water-referred " + g, pr, pw * 0.2669, 0.0001)

print("== SECTION VII absolute zero (pp.160-163) ==")
print("  Poisson: compression by 1/116 heats 1 degree (p.161, image); the authors' 30.5 is taken as printed (not derived here)")
print(f"  x = 30.5 b/(a-b) with a=1, b=0.9126: {30.5*0.9126/(1-0.9126):.1f} (printed 318.4); minus 12 = {30.5*0.9126/(1-0.9126)-12:.1f} (printed 306.4)")
for b in (0.9126, 1.2127 / 1.3583, 1.2665 / 1.3583):
    print(f"   b = {b:.4f}: x = {30.5*b/(1-b):.0f}")
print("  The two compression determinations 1.2127 and 1.2665 give zero points of", f"{30.5*(1.2127/1.3583)/(1-1.2127/1.3583)-12:.0f} and {30.5*(1.2665/1.3583)/(1-1.2665/1.3583)-12:.0f} degrees below ice")

print("== compounds (pp.171-172), weight fractions as printed ==")
cmp("N2O: 0.633*0.2754+0.367*0.2361 (printed calc. 0.2404)", 0.2404, 0.633 * 0.2754 + 0.367 * 0.2361, 0.0001)
cmp("CO2: 0.634*0.2884+0.366*0.2361 (printed 0.2692)", 0.2692, 0.634 * 0.2884 + 0.366 * 0.2361, 0.0001)
cmp("red lead: 0.9*0.0282+0.1*0.2361 (printed 0.0490)", 0.0490, 0.9 * 0.0282 + 0.1 * 0.2361, 0.0001)
cmp("red mercury oxide: 0.85*0.029+0.15*0.2361 (printed 0.0600)", 0.0600, 0.85 * 0.029 + 0.15 * 0.2361, 0.0001)
cmp("water: 0.87*0.2361+0.13*3.2936 (printed 0.6335)", 0.6335, 0.87 * 0.2361 + 0.13 * 3.2936, 0.0001)
print("  Irvine zero from ice: -760 (printed 760.0)")
print(f"\nFLAG count {len(flags)}:")
for f in flags:
    print("  FLAG", f)
print("PASS")
