"""Numbers of section 37.6 (grains in layers, Perrin 1908 to 1909). Writes no file. Last line: PASS.

Printed data: Perrin, Comptes rendus 146 and 147 (1908), Ann. chim. phys. (8) 18 (1909).
Every other number is computed here and called "this book's" in the text.
"""
from math import pi, log, sqrt, exp

R, g = 83.2e6, 981.0               # Perrin's R (erg/K); g (cm s^-2)
F = 29e13                          # N e in esu, as Perrin prints it
N_MOD, E_MOD = 6.02214076e23, 4.80320e-10


def vol(a_um):
    return 4 / 3 * pi * (a_um * 1e-4) ** 3


def fit(h_um, n):
    """Least-squares slope of ln n against height (1/cm) and its standard error."""
    x, y = [v * 1e-4 for v in h_um], [log(v) for v in n]
    k = len(x)
    xm, ym = sum(x) / k, sum(y) / k
    sxx = sum((a - xm) ** 2 for a in x)
    b = sum((a - xm) * (c - ym) for a, c in zip(x, y)) / sxx
    res = sum((c - ym - b * (a - xm)) ** 2 for a, c in zip(x, y))
    return abs(b), sqrt(res / (k - 2) / sxx)


def N_of(slope, a_um, dd, T):
    return R * T * slope / (vol(a_um) * g * dd)


def show(label, x, lo=None, hi=None):
    print(f"{label}: {x:.4g}")
    if lo is not None:
        assert lo <= x <= hi, (label, x)


# 1. The sixth series: a = 0.212 um, density excess 0.2067, T = 293 K --------------------
H, C = [5, 35, 65, 95], [100, 47, 22.6, 12]
s, se = fit(H, C)
N6 = N_of(s, .212, .2067, 293)
show("four-count fit, N/1e22", N6 / 1e22, 71.1, 71.3)
show("  +- (scatter of the four counts)", N6 * se / s / 1e22, 1.9, 2.1)
show("end planes alone, N/1e22", N_of(log(100 / 12) / 90e-4, .212, .2067, 293) / 1e22, 70.8, 71.0)
show("step 40 um of the note of 21 Sep, N/1e22", N_of(fit([0, 40, 80, 120], C)[0], .212, .2067, 293) / 1e22, 53, 54)
for i in range(3):
    show(f"  ratio of step {i+1}", C[i + 1] / C[i], .46, .54)
show("half height (um) at N = 70.5e22", log(2) * R * 293 / (70.5e22 * vol(.212) * g * .2067) * 1e4, 29.5, 30.3)
show("ratio per 30 um at 70.5e22", exp(-70.5e22 * vol(.212) * g * .2067 * 30e-4 / (R * 293)), .49, .51)
show("ratio per 40 um at 70.5e22", exp(-70.5e22 * vol(.212) * g * .2067 * 40e-4 / (R * 293)), .38, .40)
assert [100, 48, 23, 11.1] == [round(100 * .48 ** i, 1) for i in range(4)]
show("air: half height (km), M = 29, T = 293", log(2) * R * 293 / (29 * g) / 1e5, 5.7, 6.0)

# 2. Sensitivity to the radius and the two radius methods -------------------------------
show("radius +1 percent: change of N (percent)", 100 * (1.01 ** -3 - 1), -3.0, -2.9)
show("0.212 against 0.213 um: change of N (percent)", 100 * ((.213 / .212) ** -3 - 1), -1.45, -1.35)
show("largest radius disagreement, 15/14 (percent)", 100 * (15 / 14 - 1), 7.0, 7.3)
show("  same in mass (percent)", 100 * ((15 / 14) ** 3 - 1), 22.5, 23.5)

# 3. Counting noise (this book): counts Poisson and independent -------------------------
M = [13000 * c / sum(C) for c in C]
hw = sum(m * h for m, h in zip(M, H)) / sum(M)
sig = 1 / sqrt(sum(m * (h - hw) ** 2 for m, h in zip(M, H)))       # 1/um
show("grains per plane, lowest", M[0], 7100, 7200)
show("grains per plane, highest", M[3], 850, 870)
show("counting noise on the slope (percent)", 100 * sig / (s * 1e-4), 1.3, 1.45)
# independent check of the formula sig with the two end planes only
show("end planes only, noise (percent)", 100 * sqrt(1 / M[0] + 1 / M[3]) / log(100 / 12), 1.6, 1.8)

# 4. The fifty readings on page 44 ------------------------------------------------------
low = "3203225312 3110334344 0313142213 1122301343 0221021324".replace(" ", "")
up = "2100113100 0200001220 2133100030 1021001010 1102410101".replace(" ", "")
assert len(low) == len(up) == 50
for name, row in (("lower", low), ("upper", up)):
    v = [int(c) for c in row]
    m = sum(v) / 50
    var = sum((c - m) ** 2 for c in v) / 49
    print(f"{name}: sum {sum(v)}, mean {m:.2f}, variance {var:.2f}, ratio {var/m:.2f}, zeros {v.count(0)} "
          f"(Poisson {50*exp(-m):.1f})")
    assert .6 < var / m < 1.4
ls, us = sum(map(int, low)), sum(map(int, up))
show("level ratio", ls / us, 2.29, 2.32)
show("  its one-sigma (percent)", 100 * sqrt(1 / ls + 1 / us), 17, 18.5)

# 5. The first note, May 1908 ------------------------------------------------------------
m1, rho1 = 9.80e-15, 1.35
a1 = (3 * m1 / (4 * pi * rho1)) ** (1 / 3)
show("May 1908: radius from the mass (um)", a1 * 1e4, .119, .121)
v1 = .097 / 86400                                  # 0.97 mm per day, in cm/s
show("May 1908: radius from the fall, eta = 0.01 (um)", sqrt(9 * .01 * v1 / (2 * g * (rho1 - 1))) * 1e4, .118, .123)
show("sum of the printed masses (g)", 49.299 + .287, 49.585, 49.587)
s1, _ = fit([0, 25, 50, 75, 100], [200, 170, 146, 116, 100])
show("May 1908: N from the five counts, T = 293 (1e22)", R * 293 * s1 / (m1 * g * (1 - 1 / rho1)) / 1e22, 66, 70)
kk = m1 * g * (1 - 1 / rho1) * 100e-4 / log(2)       # half per 100 um
show("May 1908: k from 'half per 100 um' (1e-16)", kk * 1e16, 358, 361)
T_imp = 343e-16 * 7e23 / R
show("May 1908: temperature implied by 343e-16 at N = 7e23 (K)", T_imp, 287, 290)
show("May 1908: N = RT/k (1e22)", R * T_imp / kk / 1e22, 66.5, 67.5)
show("counting noise on the top plane (percent)", 100 / sqrt(M[3]), 3.3, 3.5)
show("rounding of the printed 12 (percent)", 100 * .5 / 12, 4.1, 4.2)
for p, q in zip([100, 119, 142, 169, 201], [100 * 2.01 ** (i / 4) for i in range(5)]):
    assert abs(p - q) < 1.0, (p, q)

# 6. Duclaux's density and the corrected density ----------------------------------------
# k = (apparent weight) / (slope); radius from the Stokes fall a ~ (rho-1)^-1/2, weight ~ a^3 (rho-1)
for rho, label in ((1.24, "Duclaux's 1.24"), (1.207, "1.207")):
    show(f"k with density {label}, same fall and counts (1e-16)", 360 * sqrt(.35 / (rho - 1)))
assert abs(360 * sqrt(.35 / .24) - 430) < 7
k_dens = 360 * sqrt(.35 / .207)
show("  1.207 against the printed corrected 425 (percent)", 100 * (k_dens / 425 - 1), 9, 12)

# 7. The three values of 21 September: N = RT/k at 20 and 22 degrees ---------------------
for k, printed in ((42.5e-15, 5.7), (40.4e-15, 6.0), (44e-15, 5.4)):
    print(f"k = {k:.3g}: N/1e23 = {R*293/k/1e23:.2f} (20 C), {R*295/k/1e23:.2f} (22 C); printed {printed}")
assert abs(R * 293 / 44e-15 / 1e23 - 5.54) < .01

# 8. Six series and the adopted value ----------------------------------------------------
show("mean of series 2 to 5 and the middle of series 1 (1e22)", (65 + 75 + 65 + 72 + 70) / 5, 69.3, 69.5)
for label, val, printed in (("e/1e-10", F / 70.5e22 * 1e10, 4.11), ("n/1e19", 70.5e22 / 22400 / 1e19, 3.15),
                            ("alpha/1e-16", 3 * R / 2 / 70.5e22 * 1e16, 1.77),
                            ("w/1e-13", 3 * R / 2 / 70.5e22 * 273 * 1e13, .48),
                            ("O2/1e-24", 32 / 70.5e22 * 1e24, 45.4), ("H/1e-24", 1.008 / 70.5e22 * 1e24, 1.43)):
    show(f"{label} (printed {printed})", val, printed * .99, printed * 1.01)
show("70.5e22 over modern, percent", 100 * (70.5e22 / N_MOD - 1), 17.0, 17.2)
show("e: 4.11e-10 under modern, percent", 100 * (1 - 4.11e-10 / E_MOD), 14, 15)

# 9. Tables of the fitted other series (this book) ----------------------------------------
for name, h, n, a, dd, printed in (("third series", [5, 15, 25, 35], [100, 43, 22, 10], .29, .30, 65),
                                   ("mastic", [0, 6, 12, 18], [1880, 940, 530, 305], .52, .063, 70)):
    sl, sle = fit(h, n)
    nn = N_of(sl, a, dd, 293) / 1e22
    print(f"{name}: N/1e22 = {nn:.1f} +- {nn*sle/sl:.1f}; printed {printed}")

# 10. The grain as a molecule -------------------------------------------------------------
mass45 = vol(.45) * 1.207
show("mass of a grain of radius 0.45 um (g)", mass45, 4.5e-13, 4.7e-13)
show("gram-molecule of such grains (tonnes)", mass45 * 70.5e22 / 1e6, 3.0e5, 3.4e5)
show("volume ratio 0.45 to 0.14", (.45 / .14) ** 3, 31, 35)

# 11. Exercise: weighted fit of the four counts (weights = counts) ------------------------
y = [log(c) for c in C]
ym = sum(m * v for m, v in zip(M, y)) / sum(M)
bw = -sum(m * (h - hw) * (v - ym) for m, h, v in zip(M, H, y)) / sum(m * (h - hw) ** 2 for m, h in zip(M, H))
show("weighted slope (1/cm)", bw * 1e4, 240, 243)
show("weighted N/1e22", N_of(bw * 1e4, .212, .2067, 293) / 1e22, 72.5, 73.1)
# maximum likelihood for independent grains: mean height of the counted grains = mean height of the law
lo_, hi_ = .01, .05                                  # 1/um
for _ in range(60):
    mid = (lo_ + hi_) / 2
    mean = sum(h * exp(-mid * h) for h in H) / sum(exp(-mid * h) for h in H)
    lo_, hi_ = (mid, hi_) if mean > hw else (lo_, mid)
show("likelihood N/1e22", N_of(mid * 1e4, .212, .2067, 293) / 1e22, 71.5, 73.5)
model = [13000 * exp(-mid * h) / sum(exp(-mid * k) for k in H) for h in H]
show("Pearson chi-square of the likelihood fit, 2 d.o.f.", sum((m - e) ** 2 / e for m, e in zip(M, model)), 0, 15)
chi = sum(m * (v - ym + bw * (h - hw)) ** 2 for m, h, v in zip(M, H, y))
show("weighted residual sum, 2 degrees of freedom", chi, 0, 15)
show("unweighted slope (1/cm)", s, 232, 242)

# 12. The molecular weight of May 1908: mass of a grain times the note's own N ------------
M_note = 9.80e-15 * 6.7e23
show("May 1908: mass times N (1e9)", M_note / 1e9, 6.55, 6.6)
show("  over the printed 3,3e9", M_note / 3.3e9, 1.95, 2.05)
show("May 1908: grain mass over the mass of one H2 molecule (1e9)", 9.80e-15 / (2.016 / 6.7e23) / 1e9, 3.2, 3.3)

# 13. The gram-molecule of the largest grains, N = 70.5e22 (tonnes) -----------------------
show("mastic, a = 0.52 um, density 1.063", vol(.52) * 1.063 * 70.5e22 / 1e6, 4.35e5, 4.45e5)
show("gamboge, a = 0.45 um, density 1.207", vol(.45) * 1.207 * 70.5e22 / 1e6, 3.2e5, 3.3e5)

print("PASS")
