"""Every computed number of section 32.7. No network. Ends with PASS."""
from math import sqrt

O_LITRE = 1.4296      # g/l, oxygen at 0 C 760 mm (memoir of 1901, p. 53)
D_AIR = 14.479        # density of air on the scale O = 16 (note of 1898, p. 407)
G_AIR = 1.408

def T(c): return 273 + c

def density(w_g, v_cc, p_mm, t_k):
    """(32.361): density on the scale with oxygen 16."""
    litre = w_g / (v_cc / 1000) * (760 / p_mm) * (t_k / 273)
    return 16 * litre / O_LITRE

def near(a, b, tol): assert abs(a - b) <= tol, (a, b)

print("== helium, 1895, globe 162.843 cc")
dB = density(.0652, 162.843, 757.6, T(21.1)); near(dB, 4.84, .01)
dC = density(.0510, 162.843, 704.7, T(17.62)); dC7 = density(.0510, 162.843, 704.7, T(7.62))
print(f"B {dB:.3f}; C as printed data {dC:.3f}, with 7.62 C {dC7:.3f}")
near(dC7, 3.89, .005)

print("== helium, 1896")
for name, w, p, t, printed in [("broggerite", .02320, 601.2, 17.00, 2.181),
                               ("samarskite HKSO4", .02860, 771.4, 18.60, 2.122)]:
    print(f"{name}: data give {density(w,162.843,p,T(t)):.3f}, printed {printed}")
sam = [2.121, 2.122, 2.117, 2.114]; fer = [2.147, 2.139, 2.134]
print("means", sum(sam)/4, sum(fer)/3, "| broggerite - samarskite mean", 2.181 - sum(sam)/4)
print(f"broggerite from data - samarskite mean {density(.02320,162.843,601.2,T(17.0)) - sum(sam)/4:.4f}")
dd = density(.0002, 162.843, 760, T(14.28))
print(f"0.2 mg in the globe: {dd:.4f} in d"); near(dd, .014, .001)
near(2.139 * .2 / 29.57, dd, .0002)
print("spread of samarskite", max(sam) - min(sam), "spread all", 2.181 - 2.114)
print("above 1.98:", 2.114 - 1.98, 2.181 - 1.98)
for a in (2.114, 2.181):
    print(f"  share of a gas of density 19.96 that lifts 1.98 to {a}: {(a-1.98)/(19.96-1.98)*100:.2f} %")

print("== sound, (28.365)")
def gamma(l_air, l_gas, d_gas, t_air=288.0, t_gas=288.0):
    return G_AIR * (l_gas / l_air) ** 2 * (d_gas / D_AIR) * (t_air / t_gas)
he = gamma(34.45, 69.33, 4.84, T(15), T(13.6))
he_noT = gamma(34.45, 69.33, 4.84)
he67 = gamma(34.45, 67, 4.84, T(15), T(13.6)); he71 = gamma(34.45, 71, 4.84, T(15), T(13.6))
print(f"helium 69.33: {he:.3f} (without temperatures {he_noT:.3f}); 67: {he67:.3f}; 71: {he71:.3f}")
l53 = 34.45 * sqrt(5/3 / G_AIR * D_AIR / 4.84 * T(13.6) / T(15))
d53 = 5/3 / G_AIR * D_AIR * (34.45 / 69.33) ** 2 * T(13.6) / T(15)
print(f"half wave for 5/3: {l53:.2f} mm; density for 5/3 at 69.33: {d53:.3f}")
print("printed/computed", 1.863 / he)

kr = gamma(34.33, 30, 22.47)
lo = gamma(34.57, 29.87, 22.47); hi = gamma(34.17, 30.13, 22.47)
print(f"krypton {kr:.3f} (printed 1.666), from the extreme half waves {lo:.3f} to {hi:.3f}")
met = gamma(34.18, 31.68, 19.87); print(f"metargon {met:.3f}"); near(met, 1.660, .001)

print("== helium sound, J. Chem. Soc. 1895, p. 696")
run1 = [98.6, 98.6, 97.6, 98.3, 100.0, 98.6, 97.9]; air = [36.00, 36.03, 36.11, 35.89, 36.16]
run2 = [102.7, 100.7, 101.6, 100.7, 102.6, 101.6, 100.9, 101.1]
m1, ma, m2 = sum(run1)/7, sum(air)/5, sum(run2)/8
r1 = gamma(36.04, m1, 2.218, T(20.1), T(18.9)); r1p = gamma(36.04, 98.8, 2.218, T(20.1), T(18.9))
r2 = gamma(36.04, m2, 2.133, T(20.1), T(18.9))
r2b = gamma(36.04, m2, 2.218, T(20.1), T(18.9))
print(f"means run1 {m1:.2f} air {ma:.2f} run2 {m2:.2f}; run1 {r1:.3f} (with 98.8: {r1p:.3f}, printed 1.632); run2 d=2.133: {r2:.3f}, d=2.218: {r2b:.3f}, printed 1.652")

print("== composition by (32.121)")
a_kr = (22.47 - 19.96) / (40.78 - 19.96)
print(f"krypton share if only argon beside it: {a_kr:.4f}")
near(22.47, 19.96 + a_kr * (40.78 - 19.96), 1e-9)
print("xenon weight in krypton units", (64.0 - 19.96) / (40.78 - 19.96))
def g_mix(a, c_other=2.5): return 1 + 1 / ((1 - a) * 1.5 + a * c_other)
g12 = g_mix(a_kr); print(f"ratio if that share were rigid pairs (f=5): {g12:.4f}"); assert g12 < lo
a_co = 1 / (1.660 - 1) - 1.5
print(f"rigid pair share allowed by 1.660: {a_co*100:.2f} %"); near(g_mix(a_co), 1.660, 1e-9)
g3 = g_mix(.03); print(f"3 per cent rigid pairs: {g3:.4f}"); assert lo < g3 < hi
for f in (3, 4, 5, 6, 7, 20):
    assert 1 + 2 / f <= 5/3 + 1e-12
print("shift of 5/3 per unit share of rigid pairs", (5/3 - g_mix(.001)) / .001, "(4/9 =", 4/9, ")")
print("share that gives a shift of 0.015:", (1/(5/3 - .015 - 1)) - 1.5)

print("== neon, 1898")
s10 = (20 - 14.67) / (20 - 10); s11 = (20 - 14.67) / (20 - 11)
print(f"share for pure neon 10: {s10*100:.1f} %, 11: {s11*100:.1f} %")
near(s10, .533, .0005); near(s11, .592, .0005)
print("Bristol: share of argon (20) that lifts 9.6 to 9.76:", (9.76 - 9.6) / (20 - 9.6))

print("== neon, 1901")
wr = density(.01100, 32.038, 306.5, 292.05); mwt = density(.01120, 32.038, 313.8, 292.2)
print(f"data give {wr:.2f} and {mwt:.2f}; printed 9.99, 9.94; ratios {9.99/wr:.4f} {9.94/mwt:.4f}; mean {(wr+mwt)/2:.2f}, twice {wr+mwt:.2f}")

print("== krypton and xenon, 1901")
k34 = density(.01515, 7.152, 470.6, T(18.1)); k35 = density(.01521, 7.152, 474.0, T(18.4))
xe = density(.01224, 7.152, 245.4, T(21.6))
print(f"krypton {k34:.2f} {k35:.2f}, xenon {xe:.2f}")
near(k34, 40.82, .03); near(k35, 40.73, .03); near(xe, 64.0, .05)

print("== the five gases")
dens = {"He": 1.98, "Ne": 9.96, "Ar": 19.96, "Kr": 40.78, "Xe": 64.0}
weights = [2 * v for v in dens.values()]
print("twice:", [round(x, 2) for x in weights])
printed = [4, 20, 40, 82, 128]
assert all(abs(x - y) < .5 for x, y in zip(weights, printed))
def diffs(row): return [round(b - a, 1) for a, b in zip(row, row[1:])]
print("gases  ", diffs(printed))
print("halogens", diffs([19, 35.5, 80, 127]))
print("alkalis ", diffs([7, 23, 39, 85, 133]))
print("alkali - gas:", [b - a for a, b in zip(printed, [7, 23, 39, 85, 133])])

print("== review checks")
he_c = gamma(34.45, 69.33, 4.84, T(15), T(13.6))
near(100 * (1 - 1.863 / he_c), 2.7, .05)                      # printed helium ratio below the computed one
sam2 = [2.121, 2.069, 2.117, 2.114]
near(max(sam2) - min(sam2), .052, 1e-9)
assert max(sam2) - min(sam2) > 3 * dd
near(gamma(34.45, 34.45, D_AIR), G_AIR, 1e-9)
near(G_AIR * (30 / 34.35) ** 2 * 22.47 / D_AIR, 1.6667, 5e-5)  # mean of air readings, rounded
assert 4 > 1 and 4 < 7                                          # helium between hydrogen 1 and lithium 7
assert 19 < 20 < 23 and 80 < 82 < 85 and 127 < 128 < 133 and not 35.5 < 40 < 39

near(100 * (1.644 / 1.61 - 1), 2.1, .05)                          # argon in the two tubes (32.5)

print("== exercise")
print(f"gamma {kr:.3f}; 0.2 mg -> {dd:.4f}")
print("PASS")
