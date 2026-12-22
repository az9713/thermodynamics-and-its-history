# Recompute the argon-paper tables (Phil. Trans. A 186, 1895). No network. Ends with PASS.
from statistics import mean, stdev

# --- nitrogen percentages of p.192 and atmolysis pp.207-208
for D in (2.0, 1.5):
    print("p192 x per cent, D=%s: %.2f" % (D, 100 * (1.2572 / 1.2511 - 1) / (D - 1)))
atm = [(2.81789, .50286, .00487), (2.81345, .50191, .00138), (2.82320, .51031, .00273),
       (2.82306, .51140, .00150), (2.82313, .50930, .00367), (2.82355, .51011, .00328)]
ex = [e - f - 2.31016 for e, f, _ in atm]
assert all(abs(x - p) < 6e-6 for x, (_, _, p) in zip(ex, atm))
print("atmolysis mean4 %.5f, mean3 %.5f, mean eight-pipe %.5f" % (mean(ex[:4]), mean(ex[1:4]), mean(ex[4:])))

# --- first residue pp.201-206
air_ratio = 14.476
print("p201 density", (0.0520 / 0.0506) * 1.29347 * 16 / 1.42961)
d_other = (19.086 - 0.154 * 14.014) / 0.846
print("p206 other gas", round(d_other, 3))
assert abs(d_other - 20.009) < .001

# --- yields
print("yield %.3f %.3f" % (100 * 921 / 93400, 100 * 1040 / 93400))
print("p216 ratio: 7925/(9137+500)*96 =", round(7925 / 9637 * 96, 2))

# --- section 9
al = 65 / (0.79 * 7925)
d = 2.2990 + (2.3102 - 2.2990) / al
print("Sep alpha %.5f d %.4f dens %.3f" % (al, d, 14 * d / 2.2990))
al2 = 75.0 / 7308
print("Jan alpha %.5f dens %.3f" % (al2, 14 * (2.2990 + .0112 / al2) / 2.2990))
g = 2.6270 + 0.1045 / 0.1845
print("mixture %.4f dens %.3f" % (g, 16 * g / 2.6270))
for x in (0.04, 0.05):
    print("  N2 %.0f%% -> %.3f" % (100 * x, (16 * g / 2.6270 - x * 14) / (1 - x)))

# --- section 10 and addendum densities: litre weight and density (O=16)
def litre(w, p, t, v=0.162843):
    return w / v * 760 / p * (1 + t / 273)

rows = {"a": (.2683, 757.7, 16.81, 1.7543, 19.63), "b": (.2735, 745.4, 17.25, 1.8206, 20.38),
        "c": (.27705, 758.1, 17.09, 1.8124, 20.28), "d": (.2703, 767.6, 16.31, 1.742, 19.49),
        "e": (.2773, 767.7, 15.00, 1.7784, 19.90), "f": (.2757, 769.0, 16.00, 1.7713, 19.82),
        "g": (.26915, 750, 15.62, 1.7707, 19.82),
        "1": (.2773, 767.7, 15.00, 1.7784, 19.904), "2": (.2757, 769.0, 16.00, 1.7717, 19.823),
        "3": (.26915, 750.1, 15.62, 1.7704, 19.816), "4": (.2818, 771.1, 13.45, 1.7834, 19.959),
        "5": (.2789, 768.2, 14.47, 1.7842, 19.969), "6": (.2738, 764.4, 17.85, 1.7810, 19.932)}
for k, (w, p, t, L, D) in rows.items():
    lc = litre(w, p, t)
    print(k, "litre %.4f (printed %s)  density %.3f (printed %s)" % (lc, L, lc * 16 / 1.42961, D))
    if k == "4":
        # p.238 row (4): the printed weight 0.2818 does not give the printed litre weight
        assert abs(lc - 1.7896) < 2e-4 and abs(litre(.2808, p, t) - L) < 2e-4, k
        continue
    assert abs(lc - L) < 0.0016 and abs(L * 16 / 1.42961 - D) < 0.012, k
print("mean e,f,g %.4f (printed 19.88)" % mean([19.90, 19.82, 19.82]))
assert round(mean([19.90, 19.82, 19.82]), 2) == 19.85
t = [rows[k][4] for k in "123456"]
print("mean all six %.4f, without 2 and 3 %.4f" % (mean(t), mean([t[0], t[3], t[4], t[5]])))
assert abs(mean(t) - 19.900) < .001 and abs(mean([t[0], t[3], t[4], t[5]]) - 19.941) < .001

# --- section 14: gamma = 1.408 (L'/L)^2 (d'/dair) (T/T')
def gam(la, lg, dg, da=air_ratio, ta=17.5, tg=17.5, g0=1.408):
    return g0 * (lg / la) ** 2 * (dg / da) * (273 + ta) / (273 + tg)

print("narrow air19.60: %.4f ; air19.59: %.4f" % (gam(19.60, 18.08, 19.86), gam(19.59, 18.08, 19.86)))
print("narrow air19.59 d19.92: %.4f" % gam(19.59, 18.08, 19.92))
print("wide p230: %.4f" % gam(34.62, 31.64, 19.82, ta=18, tg=18))
assert round(mean([18.16, 18.14, 18.02, 18.04, 18.03]), 2) == 18.08
for name, a, b, dg, ta, tg, pr in [("Feb15", 33.73, 31.00, 19.96, 6.7, 6.5, 1.641),
                                  ("Feb20", 34.10, 31.31, 19.97, 7.22, 8.64, 1.629),
                                  ("Mar19", 34.23, 31.68, 19.94, 11.20, 11.49, 1.659)]:
    for da in (14.47, 14.476):
        v = gam(a, b, dg, da, ta, tg)
        print(name, da, "%.4f" % v, "printed", pr)
    assert abs(gam(a, b, dg, 14.47, ta, tg) - pr) < .0016
rr = [1.644, 1.641, 1.629, 1.659]
print("mean %.4f, without (3) %.4f" % (mean(rr), mean([1.644, 1.641, 1.659])))
# asserts against the printed ratios of section 14
assert abs(gam(19.60, 18.08, 19.86) - 1.644) < .001
assert abs(gam(34.62, 31.64, 19.82, ta=18, tg=18) - 1.61) < .001
assert abs(gam(19.59, 18.08, 19.92) - 1.650) < .001  # addendum row prints 1.644
assert abs(mean(rr_ := [1.644, 1.641, 1.629, 1.659]) - 1.643) < .001
assert abs(mean([1.644, 1.641, 1.659]) - 1.648) < .001
# controls: printed CO2 and H2 need an air density of 14.43, not 14.476
assert abs(1.408 * (15.11 / 19.60) ** 2 * 22 / 14.43 - 1.276) < .0006
assert abs(1.408 * (73.6 / 19.60) ** 2 / 14.43 - 1.376) < .0006
assert abs(1.376 * 1.01 - 1.390) < .001  # print: 1.399
# Abstract: the narrow-tube run with air 1.41 gives its printed 1.65
assert abs(gam(19.60, 18.08, 19.86, g0=1.41) - 1.65) < .005
# controls p229
for nm, l, dg, pr in [("CO2", 15.11, 22, 1.276), ("H2", 73.6, 1, 1.376)]:
    v = 1.408 * (l / 19.60) ** 2 * dg / air_ratio
    print(nm, "%.4f printed %s ; d_air needed %.3f" % (v, pr, 1.408 * (l / 19.60) ** 2 * dg / pr))
print("H2 with 1.01: from printed %.4f, from recomputed %.4f (printed 1.399)" % (1.376 * 1.01, 1.01 * gam(19.60, 73.6, 1, ta=0, tg=0)))
import math
print("expected H2 half wave for 1.402:", 19.60 * math.sqrt(1.402 / 1.408 * 14.476))

# March 19 raw readings p.240
air = [34.67, 34.06, 34.27, 34.39, 34.00, 34.00, 34.13, 34.20, 34.20, 34.33, 34.33]
arg = [31.5, 31.5, 31.66, 31.55, 31.83, 31.77, 31.81, 31.83, 31.83, 31.50, 31.66]
tair = [11.25, 11.00, 10.80, 10.8, 10.0, 11.0, 11.3, 11.4, 11.4, 11.6, 11.6]
targ = [11.8, 11.8, 11.20, 11.40, 11.60, 11.40, 11.40, 11.4, 11.5, 11.5, 11.4]
print("means air %.3f arg %.3f Tair %.3f Targ %.3f" % (mean(air), mean(arg), mean(tair), mean(targ)))
assert abs(mean(air) - 34.23) < .006 and abs(mean(arg) - 31.68) < .006
assert abs(mean(tair) - 11.105) < .001 and abs(mean(targ) - 11.49) < .006
sa, sg = stdev(air) / 11 ** .5, stdev(arg) / 11 ** .5
se = 2 * math.hypot(sa / mean(air), sg / mean(arg))
print("sd air %.3f arg %.3f; rel se of gamma %.4f -> %.4f" % (stdev(air), stdev(arg), se, se * 1.659))

# thermometers p238-239: R = p V / (273 + t)
H = [(13.04, 763.6, 1.00036, 2.6705), (99.84, 992.6, 1.00280, 2.6697), (130.62, 1073.8, 1.00364, 2.6701),
     (185.46, 1218.5, 1.00518, 2.6716), (248.66, 1385.1, 1.00703, 2.6737), (-87.92, 497.3, .99756, 2.6804)]
A = [(14.15, 701.7, 1.000396, 2.4446), (14.27, 699.7, 1.000401, 2.4366), (14.40, 702.6, 1.000404, 2.4462),
     (99.96, 906.5, 1.00280, 2.4379), (100.06, 904.8, 1.00280, 2.4322), (-87.92, 455.6, .99756, 2.4556),
     (130.58, 1060.0, 1.0037, 2.6363), (185.46, 1200.3, 1.0052, 2.6317), (12.05, 760.9, 1.00034, 2.6698),
     (12.61, 761.3, 1.00034, 2.6728), (248.66, 1384.0, 1.0070, 2.6717), (248.66, 1376.9, 1.0070, 2.6580),
     (-87.92, 495.7, .99756, 2.6718)]
for t, p, v, R in H + A:
    c = p * v / (273 + t)
    if abs(c - R) > 0.0006:
        print("R differs", t, p, v, R, round(c, 4))
    assert abs(c - R) / R < 0.004, (t, p, v, R)
for nm, s in (("I", A[:6]), ("III", A[8:])):
    r = [x[3] for x in s]
    print("series", nm, "spread per cent %.2f" % (100 * (max(r) - min(r)) / mean(r)))
print("PASS")
