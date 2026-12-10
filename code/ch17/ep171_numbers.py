"""Episode 17.1 (Rankine, read 4 February 1850): every number printed in ch17/ep171.md.

Inputs are the numbers printed in the first printings, as the page maps of
EVIDENCE.md REPORT 5.3 give them (Rankine, Trans. RSE XX, Part I, art. VII,
p. 147-190; Rankine, Edinburgh New Phil. Journal 47 (July 1849), p. 28-42).
Each block asserts; the script ends with PASS. Output is ASCII only.
Run: python code/ch17/ep171_numbers.py
"""
from math import log10, log, exp

LN10 = 2.3025851          # Rankine p. 170: alpha' = alpha x 2.3025851
FT = 0.3048               # m per ft (conversion by this book)
results = []


def chk(name, value, target, tol):
    ok = abs(value - target) <= tol
    results.append(ok)
    print("%-60s %14.6f  target %12.6f  tol %-8g %s" % (name, value, target, tol, "ok" if ok else "FAIL"))
    return value


print("1. Rankine's C (p. 152)")
chk("1/0.00364166", 1 / 0.00364166, 274.600, 0.0005)
chk("274.6 x 1.8 (F scale)", 274.6 * 1.8, 494.28, 1e-9)

print("\n2. gamma from the speed of sound, eq. (23.), p. 167")
g23 = 340.89 ** 2 / (9.80896 * 10513 * 0.76 * (1 + 0.003665 * 15.9))
chk("a^2 Delta / (g m h (1+ET))", g23, 1.401, 0.0005)

print("\n3. Real specific heat of air (27.), p. 169, and K_W (28.), p. 170")
chk("7990 m / (274.6 x 0.4)", 7990 / (274.6 * 0.4), 72.74, 0.005)
chk("26214 ft / (274.6 x 0.4)", 26214 / (274.6 * 0.4), 238.66, 0.005)
chk("0.2669 x 1.0/1.4", 0.2669 / 1.4, 0.1906, 0.00005)
chk("72.74 / 0.1906 (m)", 72.74 / 0.1906, 381.64, 0.005)
chk("238.66 / 0.1906 (ft)", 238.66 / 0.1906, 1252.15, 0.005)
chk("1252 / 1.8 (ft per deg F)", 1252 / 1.8, 695.56, 0.005)
chk("72.742 / (0.2669/1.4) unrounded (m)", (7990 / (274.6 * 0.4)) / (0.2669 / 1.4), 381.56, 0.005)

print("\n4. Steam numbers, p. 174-177")
chk("0.305 x 381.64 m", 0.305 * 381.64, 116.40, 0.005)
chk("0.305 x 1252 ft", 0.305 * 1252, 381.86, 0.005)
chk("382 - 153 = real specific heat of steam (ft)", 382 - 153, 229, 0)
chk("153/229 = N of steam", 153 / 229, 0.668, 0.0005)
chk("229/1252 (K_W x .183)", 229 / 1252, 0.183, 0.0005)
chk("(40.) 1696 x 0.016 x 2117 / 374.6 (ft)", 1696 * 0.016 * 2117 / 374.6, 153.35, 0.01)
R_S = chk("(41.) 1696 x 1033.3 / 374.6 / 100 (m)", 1696 * 1033.3 / 374.6 / 100, 46.78, 0.005)
R_S = 46.78   # the printed value is used below

print("\n5. Sign of K_S, eq. (30.), with the constants of p. 155 (water, mm, deg C)")
BETA = 10 ** 3.1851091
GAMMA = 10 ** 5.0827176
ALPHA = 7.831247


def x_fit(T):
    """x = (T/p) dp/dT = beta'/T + 2 gamma'/T^2, eq. (29.)."""
    return LN10 * BETA / T + 2 * LN10 * GAMMA / T ** 2


KR, R_FT, KW = 229.0, 153.0, 1252.0     # p. 175 and (28.)
N_STEAM = R_FT / KR
print("   1 + 1/N =", round(1 + 1 / N_STEAM, 4))
chk("1 + 1/N with N = 153/229", 1 + 1 / N_STEAM, 2.497, 0.0005)
table = {0: (20.23, -2.167), 50: (16.15, -1.669), 100: (13.38, -1.330),
         150: (11.40, -1.087), 200: (9.90, -0.905)}
for t, (xs, ks) in table.items():
    T = t + 274.6
    chk("x at %3d C" % t, x_fit(T), xs, 0.005)
    chk("K_S/K_W at %3d C" % t, (KR + R_FT * (1 - x_fit(T))) / KW, ks, 0.0005)
chk("x at 230 C", x_fit(504.6), 9.18, 0.005)
# K_S = 0 where x = 1 + 1/N: solve by bisection on T
lo, hi = 600.0, 3000.0
for _ in range(200):
    mid = (lo + hi) / 2
    if x_fit(mid) > 1 + 1 / N_STEAM:
        lo = mid
    else:
        hi = mid
chk("t at which K_S = 0 (deg C)", lo - 274.6, 1281.2, 0.05)
assert all(KR + R_FT * (1 - x_fit(t + 274.6)) < 0 for t in range(-30, 231)), "K_S not negative"
print("   K_S < 0 at every whole degree from -30 to 230 C: ok")

print("\n6. Liquefied fraction 1 - m, integration of dm/m = -(K_S/L) dT (p. 177, 185)")


def frac(t1, t2, n=20000):
    lm, h = 0.0, (t2 - t1) / n
    for i in range(n):
        t = t1 + (i + 0.5) * h
        T = t + 274.6
        ks = KR + R_FT * (1 - x_fit(T))
        L = KW * (606.5 - 0.695 * t)
        lm += -(ks / L) * h
    return 1 - exp(lm)


chk("1 - m, 144.1 -> 81.7 C (paper .14)", frac(144.1, 81.7), 0.1388, 0.0005)
chk("1 - m, 170.9 -> 100 C (paper .148)", frac(170.9, 100), 0.1477, 0.0005)
chk("92.3/568.7 (p. 185)", 92.3 / 568.7, 0.1623, 0.00005)
chk("95.8/558.6 (p. 186)", 95.8 / 558.6, 0.1715, 0.00005)

print("\n7. (17.16): h = dlambda/dt - A (s - sigma) dp/dt, no molecular hypothesis")
# Regnault's pressures (mm of mercury), Rankine 1849, Table I, column (4.), p. 31
REG = {-30: 0.34, -20: 0.91, -10: 2.08, 0: 4.60, 10: 9.16, 20: 17.39, 30: 31.55,
       40: 54.91, 50: 91.98, 60: 148.79, 70: 233.09, 80: 354.64, 90: 525.45,
       100: 760.00, 110: 1073.70, 120: 1489.0, 130: 2029.0, 140: 2713.0,
       150: 3572.0, 160: 4647.0, 170: 5960.0, 180: 7545.0, 190: 9428.0,
       200: 11660.0, 210: 14308.0, 220: 17390.0, 230: 20915.0}
MM = 10333 / 760.0        # kg/m^2 per mm of mercury (1 atm = 1.0333 kg/cm^2, p. 156)
SIGMA = 0.001             # m^3/kg, "1 cubic centimetre per gramme", p. 177
DLAM = 0.305              # D14.2
J_JOULE = 772 * 1.8 * FT  # D15.4 in kg.m per heat unit
chk("Joule 772 ft per F -> kg.m", J_JOULE, 423.55, 0.005)


def h_value(t, J, mode):
    T = t + 274.6
    if mode == "fit":
        p = 10 ** (ALPHA - BETA / T - GAMMA / T ** 2) * MM
        dp = p * x_fit(T) / T
    else:
        p = REG[t] * MM
        dp = (REG[t + 10] - REG[t - 10]) * MM / 20.0
    s = R_S * T / p
    return DLAM - (s - SIGMA) * dp / J, (s - SIGMA) * dp / DLAM, SIGMA * dp / J


expect_fit = {0: -1.929, 50: -1.479, 100: -1.172, 150: -0.951, 200: -0.781}
expect_reg = {0: -2.029, 50: -1.524, 100: -1.186, 150: -0.961, 200: -0.784}
for t in (0, 50, 100, 150, 200):
    hf, _, sg = h_value(t, J_JOULE, "fit")
    hr, j0, _ = h_value(t, J_JOULE, "reg")
    chk("h at %3d C, J = 423.55, dp/dt from (29.)" % t, hf, expect_fit[t], 0.0005)
    chk("h at %3d C, J = 423.55, dp/dt from Regnault" % t, hr, expect_reg[t], 0.0005)
    print("      sigma term A sigma dp/dt at %3d C = %.5f; J at which h = 0: %.0f" % (t, sg, j0))
grid = [t for t in REG if -20 <= t <= 220]
for J in (374.0, 381.64, 423.55, 425.0, 438.0, 460.0):
    assert all(h_value(t, J, "reg")[0] < 0 for t in grid), J
    assert all(h_value(t, J, "fit")[0] < 0 for t in grid), J
print("   h < 0 at every grid point -20..220 C for J = 374, 381.64, 423.55, 425, 438, 460: ok")
j0_min = min(h_value(t, 1.0, "reg")[1] for t in grid)
t_min = min(grid, key=lambda t: h_value(t, 1.0, "reg")[1])
print("   grid point of the smallest J at which h = 0:", t_min)
assert t_min == 220
chk("smallest J at which h = 0 on the grid (Regnault differences)", j0_min, 1426.4, 0.05)
j0_100 = h_value(100, 1.0, "reg")[1]
chk("J at which h = 0, at 100 C", j0_100, 2071.1, 0.05)
chk("largest sigma term on the grid (heat units)", max(h_value(t, J_JOULE, "fit")[2] for t in grid), 0.0106, 0.00005)
chk("sigma term at 100 C", h_value(100, J_JOULE, "fit")[2], 0.00087, 0.00001)

chk("17390 mm / 760 (atmospheres at 220 C)", 17390 / 760, 22.88, 0.005)
chk("row difference at 200 C (fit - Regnault)", h_value(200, J_JOULE, "fit")[0] - h_value(200, J_JOULE, "reg")[0], 0.003, 0.0005)
chk("row difference at 0 C (fit - Regnault)", h_value(0, J_JOULE, "fit")[0] - h_value(0, J_JOULE, "reg")[0], 0.100, 0.0005)
chk("1426.4 / 460 (ratio to the largest J of the record)", j0_min / 460, 3.10, 0.005)

grid0 = [t for t in REG if 0 <= t <= 200]  # range of Regnault's 0.305 (p. 174)
j0_min0 = min(h_value(t, 1.0, "reg")[1] for t in grid0)
chk("smallest J at which h = 0, 0..200 C (Regnault differences)", j0_min0, 1512, 0.6)
assert min(grid0, key=lambda t: h_value(t, 1.0, "reg")[1]) == 200
chk("1512 / 460", j0_min0 / 460, 3.29, 0.005)
chk("largest sigma term 0..200 C (heat units)", max(h_value(t, J_JOULE, "fit")[2] for t in grid0), 0.0078, 0.00005)
chk("11660 mm / 760 (atmospheres at 200 C)", 11660 / 760, 15.34, 0.005)
chk("606.5 - 0.695 * 81.7 (p. 185 prints 549.7)", 606.5 - 0.695 * 81.7, 549.72, 0.005)
chk("606.5 - 0.695 * 100 (p. 185 prints 537)", 606.5 - 0.695 * 100, 537.0, 0.005)

print("\n8. Two printed numbers (proof 9, part)")
chk("229/1.8 (p. 175 prints 127.4)", 229 / 1.8, 127.22, 0.005)
chk("127.4 - 229/1.8 (slip, ft)", 127.4 - 229 / 1.8, 0.18, 0.005)
chk("8.276025 - log 144", 8.276025 - log10(144), 6.117663, 0.0000005)
chk("7.831247 - log(760/14.7)", 7.831247 - log10(760 / 14.7), 6.117751, 0.0000005)
chk("6.117817 - 6.117662", 6.117817 - 6.117662, 0.000155, 1e-9)
chk("pressure ratio 10^0.000155 - 1 (per cent)", (10 ** 0.000155 - 1) * 100, 0.0357, 0.00005)

print()
if all(results):
    print("PASS (%d checks)" % len(results))
else:
    print("FAIL: %d of %d checks" % (results.count(False), len(results)))
    raise SystemExit(1)
