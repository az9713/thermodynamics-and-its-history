# ponytail: numbers of episode 23.2 (Stoney, Dublin, 14 July 1868). Run from the book root: python -X utf8 code/ch23/ep232_stoney.py ; prints PASS.
import math
from datetime import date

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.61) dates
d_st, d_lo, d_th, d_df = date(1868, 7, 14), date(1865, 10, 12), date(1870, 3, 31), date(1870, 3, 10)
assert d_st.weekday() == 1 and d_th.weekday() == 3 and d_df.weekday() == 3
assert (d_st - d_lo).days == 1006 and (d_df - d_st).days == 604 and (d_th - d_st).days == 625

# (23.63) the mean path
vis_pair = (5.7 + 10.6) / 2
assert near(vis_pair, 8.15, 1e-9)
l_mean = (vis_pair + 6.5) / 2
assert near(l_mean, 7.325, 1e-9) and round(l_mean, 1) == 7.3
assert near((5.7 + 6.5 + 10.6) / 3, 7.6, 5e-3) and near((5.7 + 6.5) / 2, 6.1, 5e-3)           # the two other means, not Stoney's

# (23.65) the spacing from d = l/60
l = 7.3e-8
d = l / 60
assert near(d, 1.2167e-9, 1e-3)
N_cube_m3 = 1 / d**3
N_cube_mm3 = N_cube_m3 * 1e-9
assert near(N_cube_mm3, 5.55e17, 5e-3) and near(1e18 / N_cube_mm3, 1.80, 5e-3)
assert near(1 / (7e-8 / 60) ** 3 * 1e-9, 6.3e17, 0.01)                                         # with l = 7 eighth-metres

# (23.66) the number per volume that the print gives, in the units of the other prints
N_print_cm3 = 1e18 * 1e3
assert N_print_cm3 == 1e21
N_abs_mm3 = 1e18 / 1155
assert near(1e18 / N_abs_mm3, 1155, 1e-12)

# (23.68) Clausius's speed, the excursions
v = 485 * math.sqrt(288 / 273)
assert round(v, 1) == 498.1
assert near(v / 7e-8, 7.1e9, 0.01) and near(7e-8 / v, 14.05e-11, 0.01)                         # 7 unit-nines per second; 14 eleventh-seconds
assert near(v / l, 6.82e9, 5e-3) and near(l / v * 1e11, 14.65, 5e-3)

# (23.69) the number against the others
N_max_cm3, N_modern_cm3, N_thomson_cm3 = 19e18, 2.68678e19, 6e21
assert near(1e21 / N_max_cm3, 52.6, 1e-3) and near(1e21 / N_modern_cm3, 37.2, 2e-3) and near(N_thomson_cm3 / 1e21, 6.0, 1e-12)

# (23.71) the diameter that d/l = 1/60 and the relation of p. 397 imply (this book; Stoney prints no diameter)
r = 60
s_over_d_cl = math.sqrt(3 / (4 * math.pi * r))                    # from l = 3/(4 pi N s^2), N = 1/d^3
s_over_d_mx = math.sqrt(1 / (math.sqrt(2) * math.pi * r))         # from l = 1/(sqrt2 pi N s^2)
assert near(s_over_d_cl, 0.0631, 2e-3) and near(s_over_d_mx, 0.0612, 5e-3)
s_cl, s_mx = s_over_d_cl * d, s_over_d_mx * d
assert near(s_cl / 1e-10, 0.767, 5e-3) and near(s_mx / 1e-10, 0.745, 5e-3)
eps_cl = math.pi / 6 * s_over_d_cl**3
assert near(eps_cl, 1.31e-4, 0.01) and near(1 / eps_cl, 7610, 0.002)
assert near(1155 / (1 / eps_cl), 1 / 6.6, 0.01) and near((1 / eps_cl) / 1155, 6.6, 0.01)
# check by the direct route: N s^2 from l, s from N, d from N
N = 1 / d**3
assert near(3 / (4 * math.pi * N * s_cl**2), l / 1, 1e-9)

# (23.72) the ratio d/l that Loschmidt's epsilon = 1/1155 implies with the same relation
eps_lo = 1 / 1155
s_over_d_lo = (6 * eps_lo / math.pi) ** (1 / 3)
dl_lo = 4 * math.pi / 3 * s_over_d_lo**2
assert near(s_over_d_lo, 0.1183, 2e-3) and near(dl_lo, 0.0586, 5e-3) and near(1 / dl_lo, 17.1, 5e-3)
assert near(dl_lo * 60, 3.52, 0.01)

# (23.73) the same ratio today
KB, P0 = 1.380649e-23, 101325.0
n15 = P0 / (KB * 288.15)
lam = 6.6317e-8
d_mod = n15 ** (-1 / 3)
assert near(d_mod, 3.40e-9, 5e-3) and near(d_mod / lam, 0.0513, 5e-3) and near(lam / d_mod, 19.5, 5e-3)
assert near((lam / d_mod) / 60, 0.325, 0.01)                                                    # 1/60 is 0.325 of 1/19.5
assert near(d_mod / d, 2.79, 5e-3)

# (23.74) the footnote of p. 141: 1e15 per mm3
N15_mm3 = 1e15
sp = (1 / N15_mm3) ** (1 / 3)                                    # mm
assert near(sp, 1e-5, 1e-9)                                      # 1e-5 mm = 1e-8 m = one eighth-metre
assert near(6e-7 / (sp * 1e-3), 60, 1e-9)                        # sixty spacings in a wavelength of 6e-7 m (orange)
assert near(N15_mm3 / 8.66e14, 1.155, 1e-3) and near(N15_mm3 / N_abs_mm3, 1.155, 1e-3)   # 1e15 per mm3 is 1.155 times the 866 Billionen
assert near(N15_mm3 * 1e3 / N_modern_cm3, 0.0372, 5e-3)

# (23.62) the unit words
assert near(1e-9 / 1e-3, 1e-6, 1e-12)                            # a ninth-metre is one millionth of a millimetre
print("PASS")
