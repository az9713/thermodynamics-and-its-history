# ponytail: numbers of episode 23.8 (Boltzmann 1895 and 1899, the name). Run from the book root: python -X utf8 code/ch23/ep238_boltzmann.py ; prints PASS.
import math
from datetime import date

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.421) dates, weekdays, intervals
d_abs, d_disc = date(1865, 10, 12), date(1873, 9, 25)
d_death, d_s1, d_stefan = date(1895, 7, 8), date(1895, 10, 29), date(1895, 12, 8)
d_munich, d_s2 = date(1899, 9, 22), date(1899, 11, 5)
assert [d.weekday() for d in (d_death, d_s1, d_stefan, d_munich, d_s2)] == [0, 1, 6, 4, 6]   # Mon Tue Sun Fri Sun
assert (d_s1 - d_death).days == 113 and (d_stefan - d_s1).days == 40 and (d_stefan - d_death).days == 153
assert (d_s2 - d_munich).days == 44 and (d_s2 - d_stefan).days == 1428
assert (d_s2 - d_abs).days == 12442 and near((d_s2 - d_abs).days / 365.2425, 34.07, 1e-3)
assert (d_s2 - d_disc).days == 9537 and near((d_s2 - d_disc).days / 365.2425, 26.11, 1e-3)
assert d_s2.year - d_abs.year == 34 and d_s2.year - 1873 == 26
assert (1895 - 1821) == 74 and (1891 - 1821) == 70                    # p. 237 "1891 vollendete er sein 70. Lebensjahr", p. 228 death "im 74. Lebensjahre"

# (23.423) the number of the name, per cm3 (Trillion = 1e18; "rund gleich 100 Trillionen")
n_bz = 100 * 1e18
n0 = 101325 / (1.380649e-23 * 273.15) * 1e-6
n_abs, n_st, n_th, n_mx, n_tab = 866e12 * 1e3, 1e21, 6e21, 19e18, 6.88e18
assert near(n_bz, 1e20, 1e-12) and near(n0, 2.68678e19, 1e-5)
assert near(n_bz / n_abs, 115.5, 2e-3) and near(n_bz / n0, 3.722, 2e-3)
assert near(n_bz / n_st, 0.1, 1e-12) and near(n_th / n_bz, 60, 1e-12)
assert near(n_bz / n_mx, 5.26, 2e-3) and near(n_bz / n_tab, 14.5, 5e-3)
# the three numbers that the quantities of Loschmidt's paper give (23.23 of episode 23.1), per cm3
s_l, l_l, eps = 0.969e-6, 140e-6, 1 / 1155                           # mm
n_cube = 1e18 / 1155 * 1e3                                          # per cm3: one Trillion per mm3 of liquid, 1155 times less in the gas
assert near(n_cube / 1e3, 8.66e14, 2e-3)
n_c1 = 3 / (4 * math.pi * 170e-6 * 1.17e-6 ** 2) * 1e3               # abstract inputs (per cm3)
n_c2 = 3 / (4 * math.pi * l_l * s_l ** 2) * 1e3                      # paper inputs
assert near(n_c1, 1.03e18, 1e-2) and near(n_c2, 1.82e18, 1e-2)
assert 50 < n_bz / n_c2 < 60 and 90 < n_bz / n_c1 < 100 and 110 < n_bz / (n_cube) < 120
assert near(n_bz / n_c2, 54.9, 1e-2)

# (23.429) the page's own numbers: path "etwa dem zehntausendsten Teil eines Millimeters" and "5000 Millionen Zusammenstoesse" per s
l_b, z_b = 1e-4 * 1e-3, 5000e6                                       # m ; per s
v_b = l_b * z_b
assert near(v_b, 500.0, 1e-12)
v_co_rms = 497.0                                                     # Maxwell's table (carbonic oxide, as N2: weight 28): m/s
v_co_mean = math.sqrt(8 / (3 * math.pi)) * v_co_rms
assert near(v_co_mean, 457.9, 2e-3) and near(v_b / v_co_mean, 1.092, 3e-3)

# (23.430) the diameter that N, l of the page give through the relation of Loschmidt 1 = (4/3) N pi l s^2 and through Maxwell's l = 1/(sqrt2 pi N s^2)
l_cm = l_b * 100
s_cl = math.sqrt(3 / (4 * math.pi * (n_bz) * l_cm))                  # cm
s_mx = math.sqrt(1 / (math.sqrt(2) * math.pi * n_bz * l_cm))
assert near(s_cl, 1.545e-8, 5e-3) and near(s_mx, 1.50e-8, 5e-3)
assert near(9.69e-8 / s_cl, 6.27, 1e-2) and near(s_cl / 3.65e-8, 0.423, 1e-2)
# with the modern n0 and the same path the relation gives
s_mod = math.sqrt(1 / (math.sqrt(2) * math.pi * n0 * l_cm))
assert near(s_mod, 2.9e-8, 2e-2)

# (23.431) the water drop: 1 mm3 divided into "eine Trillion" equal parts; the modern count of molecules of water in 1 mm3
NA, M_w, rho_w = 6.02214076e23, 18.015, 1.000                        # SEC, one source each: exact N_A; atomic weights; density of water near 4 C
n_water_mm3 = rho_w * 1e-3 / M_w * NA
assert near(n_water_mm3, 3.343e19, 2e-3)
assert near(n_water_mm3 / 1e18, 33.4, 3e-3)
# the speech's two numbers together: liquid 1e18 per mm3 against gas 1e20 per cm3 = 1e17 per mm3
assert near(1e18 / (n_bz * 1e-3), 10.0, 1e-12)
assert near(1155 / 10, 115.5, 1e-12)                                 # Loschmidt's liquid-to-gas ratio for air divided by that ratio of the speech
# the abstract's liquid number "eine Trillion" per mm3 is the same number

print("PASS")
