# -*- coding: utf-8 -*-
"""Numbers of section 32.1 (Terling, 24 September 1892). Every number of the text
is computed or checked here. Inputs are the printed values with their pages.
Ends with PASS."""
import math

def near(got, want, tol, label):
    ok = abs(got - want) <= tol
    print(f"{'ok ' if ok else 'BAD'} {label}: {got:.7g} (text {want:.7g})")
    assert ok, label

# --- D93 p.141: water content of globe No. 14 (weighing of February 1882)
w_water_app = 1834.1701 - 0.1822                 # g
near(w_water_app, 1833.988, 0.001, "water less displaced air")
w_water0 = 1833.988 + 2.314
near(w_water0, 1836.30, 0.005, "water at 0 deg")
V = 1836.30 / 0.99988                            # cm^3 if water at 4 deg is 1 g/cm^3
near(V, 1836.52, 0.005, "globe volume")

# --- D93 p.143: air runs
air_res = [2.37686, 2.37651, 2.37653, 2.37646, 2.37668, 2.37679, 2.37647]
m_air = sum(air_res) / len(air_res)
near(m_air, 2.37661, 0.000006, "air mean")
near((max(air_res) - min(air_res)) * 1000, 0.4, 0.005, "air extreme difference, mg")
near(m_air / ((max(air_res) - min(air_res))), 6000, 100, "1 part in")

# first air row recomputed from the table (D93 p.142)
e24, e28, f27, c27 = 2.90941, 2.90867, 0.53327, -0.00112
near((e24 + e28) / 2 - 0.53219, 2.37686, 0.000015, "row 27 Sept with 0.53219")
near(f27 + c27, 0.53215, 0.000001, "0.53327-0.00112 (print 0.53219)")

# --- D93 p.145: nitrogen by hot copper
aug = [2.31035, 2.31026, 2.31024]
sep = [2.31012, 2.31027]
five = aug + sep
near(sum(aug) / 3, 2.31028, 0.000006, "August mean")
near(sum(sep) / 2, 2.31020, 0.000006, "September mean")
mean5 = sum(five) / 5
near(mean5, 2.310248, 0.0000005, "mean of five")
mean2 = (2.31028 + 2.31020) / 2
near(mean2, 2.31024, 0.0000005, "mean of the two means")
adopted = 2.31026
near((adopted - mean5) * 1000, 0.012, 0.001, "adopted minus five-run mean, mg")
near((adopted - mean2) * 1000, 0.020, 0.001, "adopted minus two-means mean, mg")
sd = math.sqrt(sum((x - mean5) ** 2 for x in five) / 4)
se = sd / math.sqrt(5)
rng = max(five) - min(five)
near(sd * 1000, 0.083, 0.0005, "sd of five, mg")
near(se * 1000, 0.037, 0.0005, "standard error, mg")
near(rng * 1000, 0.23, 0.0005, "range of five, mg")
near(adopted / rng, 10000, 100, "range is 1 part in")

# --- the difference of 1/1000
d1000 = adopted / 1000
near(d1000 * 1000, 2.31, 0.001, "1/1000 of the globe weight, mg")
near(d1000 / rng, 10, 0.05, "difference / range")
near(d1000 / sd, 28, 0.5, "difference / sd")

# --- corrected weights and densities, D93 pp.143-147
c = 0.00056
air, o2, n2 = 2.37661 + c, 2.62704 + c, 2.31026 + c
near(air, 2.37717, 0.000005, "air corrected")
near(o2, 2.62760, 0.000005, "oxygen corrected")
near(n2, 2.31082, 0.000005, "nitrogen corrected")
g = lambda lat: 980.6056 - 2.5028 * math.cos(math.radians(2 * lat))
g_lab, g_paris = g(51 + 47 / 60), g(48 + 50 / 60)
near(g_lab, 981.193, 0.001, "g laboratory")
near(g_paris, 980.939, 0.001, "g Paris (48 deg 50' is this book's latitude)")
k_len = 760 / 762.511
k_temp = 1 + 0.0001818 * 14.85 + 0.00000000017 * 14.85 ** 2
k_g = 980.939 / 981.193
near(k_len, 0.996707, 0.000001, "length factor")
near(k_temp, 1.002700, 0.000001, "temperature factor")
near(k_g, 0.99974, 0.000005, "gravity factor")
k = k_len * k_temp * k_g
near(k, 0.99914, 0.000005, "product factor")
for name, m, red, rho in [("air", air, 2.37512, 1.29327),
                          ("oxygen", o2, 2.62534, 1.42952),
                          ("nitrogen", n2, 2.30883, 1.25718)]:
    near(0.99914 * m, red, 0.000006, name + " reduced weight")
    near(red / 1836.52 * 1000, rho, 0.000006, name + " density g/l")
near(1.42952 / 15.882, 0.090009, 0.0000006, "hydrogen density g/l")
near(1.25718 - 1.25709, 0.00009, 0.000001, "Rayleigh minus Leduc")
near(1.25718 / (1.25718 - 1.25709), 14000, 100, "agreement 1 part in")
near(762.248 * 1.0003454, 762.511, 0.0006, "rod length")

# --- buoyancy
rho_a_h92 = 1.22            # g/l, H92 p.461
dV_h92 = 0.524 - 0.000047 * 1837
near(dV_h92, 0.437, 0.001, "H92 yield of globe, cm^3 (print subtracts the rounded 0.087)")
near(0.437 * 0.00122, 0.000533, 0.0000005, "H92 shrinkage term, g")
near((c - 0.000533) * 1000, 0.027, 0.0005, "0.56-0.533 mg")
near(2310 / ((c - 0.000533) * 1000), 85500, 500, "0.027 mg is 1 part in")
# without dummy: external volume at least V
for pct in (1,):
    dm = V / 1000 * 1.2 * pct / 100          # g
    near(dm * 1000, 22, 0.1, "1 per cent of air density on 1837 cm^3, mg")
    near(dm / d1000, 9.5, 0.05, "ratio to the 2.3 mg difference")
near(V / 1000 * 1.2, 2.2, 0.01, "buoyancy of 1837 cm^3, g")
near(c * 1000 * 0.03, 0.017, 0.0005, "shrinkage term times 3 per cent, mg")
near(c / d1000, 0.24, 0.005, "shrinkage / difference")

near(760 * 0.01, 7.6, 1e-9, "1 per cent of 760 mm")
near(288 * 0.01, 3, 0.15, "1 per cent of 288 K")

# exercise 1
dV = c / 1.20 * 1000      # cm^3
near(dV, 0.467, 0.0005, "exercise: change of volume, cm^3")
near(V / dV, 3930, 10, "exercise: 1 part in")

# --- ammonia share
x_o = 0.21                                  # 1 - 0.79 (argon paper p.221)
new_n2 = 2 / 3
f_am = new_n2 / (new_n2 + (1 - x_o) / x_o)
near(f_am, 14 / 93, 1e-9, "f_am = 14/93")
near(f_am, 0.1505, 0.00005, "f_am")
near(1 / f_am, 6.64, 0.005, "1/f_am")
near((1 - x_o) / x_o, 3.762, 0.0005, "N2 per O2 in air")
delta_pure = 0.001 / f_am
near(delta_pure * 100, 0.66, 0.005, "pure-ammonia deficiency implied, per cent")
# same with one seventh
near(0.001 * 7 * 100, 0.7, 1e-9, "with f=1/7, per cent")

# --- oxygen and hydrogen tests
n2_free = n2 / 1.001                       # a nitrogen without oxygen, lighter by 1/1000
near(n2_free, 2.30851, 0.000005, "nitrogen without oxygen, g")
y = 0.001 / (o2 / n2_free - 1)
near((o2 / n2_free - 1), 0.1382, 0.00005, "oxygen excess over nitrogen without oxygen")
near(y * 100, 0.72, 0.005, "oxygen share needed, per cent")
near(y * 0.79 / (1 - y) / 0.21 * 100, 2.7, 0.05, "residue as per cent of the oxygen that entered")
near(0.000533 * 1000 * 0.03, 0.016, 0.0005, "shrinkage term of 1892 times 3 per cent, mg")
ratio_h = 0.090009 / 1.25718
near(ratio_h, 0.0716, 0.00005, "H2 weight / N2 weight")
for h, want in [(0.001, 2.1), (0.002, 4.3)]:
    near(h * (1 - ratio_h) * n2 * 1000, want, 0.05, f"hydrogen {h}: weight loss mg")
h_need = 0.001 / (1 - ratio_h)
near(h_need * 1000, 1.08, 0.005, "hydrogen share needed, per thousand")

# --- time to fill
near(V / 1000 / (2 / 3), 2.75, 0.005, "filling time at 2/3 litre per hour, h")

print("PASS")
