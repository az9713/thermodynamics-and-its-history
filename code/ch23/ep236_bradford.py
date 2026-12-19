# ponytail: numbers of episode 23.6 (Maxwell, "Molecules", Bradford 22 Sept 1873, Nature 8 pp. 437-441). Run from the book root: python -X utf8 code/ch23/ep236_bradford.py ; prints PASS.
import math
from datetime import date

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# (23.301) dates
d65, d14, d17, d22, d25 = date(1865, 10, 12), date(1873, 8, 14), date(1873, 9, 17), date(1873, 9, 22), date(1873, 9, 25)
assert (d17.weekday(), d22.weekday(), d25.weekday()) == (2, 0, 3)                 # Wednesday, Monday, Thursday
assert (d17 - d14).days == 34 and (d22 - d17).days == 5 and (d25 - d14).days == 42 and (d25 - d22).days == 3
assert (d22 - d65).days == 2902
assert date(1873, 9, 19).weekday() == 4 and (d22 - date(1873, 9, 19)).days == 3      # the jar "It has been standing here since Friday" (Nature 8 p. 439)

# (23.310) the speed of hydrogen, p. 438
rho0 = 0.00008954                                            # g/cm3 as printed
p_atm = 1.01325e6                                            # dyn/cm2 (76 cm of mercury, standard gravity; modern value)
v_calc = math.sqrt(3 * p_atm / rho0) / 100                   # m/s
assert near(v_calc, 1842.5, 5e-4) and near(1859 / v_calc, 1.0090, 5e-4)
assert near((1859 / v_calc) ** 2, 1.018, 2e-3)               # the density or pressure that would give 1859 differs by 1.8 per cent
w = {"H": 1, "O": 16, "CO": 14, "CO2": 22}
assert near(1859 / math.sqrt(w["O"]) * 60 / 1609.344, 17.3, 3e-3)       # "about seventeen miles in a minute", for the speed of oxygen
assert near(1859 / math.sqrt(17 / 2), 637.6, 1e-4)           # ammonia, molecular weight 17 -> w = 8.5 ("six hundred metres per second")

# (23.311) Table of Molecular Data
delta = {"H": 1.739, "O": 2.283, "CO": 2.461, "CO2": 2.775}
v_pr = {"H": 1859, "O": 465, "CO": 497, "CO2": 396}
l_pr = {"H": 965, "O": 560, "CO": 482, "CO2": 379}
c_pr = {"H": 17750, "O": 7646, "CO": 9489, "CO2": 9720}
s_pr = {"H": 5.8, "O": 7.6, "CO": 8.3, "CO2": 9.3}
m_pr = {"H": 46, "O": 736, "CO": 644, "CO2": 1012}           # CO is damaged on the scan ("64?"); 644 from the reprint text
for n in w:
    assert near(1859 / math.sqrt(w[n]), v_pr[n], 1e-3)                                  # velocity
    assert near(965 * (delta["H"] / delta[n]) ** 2, l_pr[n], 1e-3)                      # path from delta
    vbar = math.sqrt(8 / (3 * math.pi)) * v_pr[n]
    assert near(vbar / (l_pr[n] * 1e-10) / 1e6, c_pr[n], 1.1e-2)                        # collisions in millions
    assert 46 * w[n] == m_pr[n]                                                         # mass 46 w (CO: 644 from the reprint text; the scan shows 64 and a damaged digit)
assert 46 * 14 == 644
# path from (7) with V = 185900 and 0.6 delta, as in episode 23.5
V = 185900.0
l7 = lambda d: math.sqrt(12) / (math.sqrt(math.pi) * V * (0.6 * d) ** 2) * 1e8
for n in w: assert near(l7(delta[n]), l_pr[n], 1.1e-3)
# the table is consistent with (7); the first printing of 14 Aug (500, 430) was not
assert near(l7(delta["O"]) / 500, 1.1206, 1e-3) and near(l7(delta["CO2"]) / 430, 0.882, 1e-3)

# (23.312) the diameters of the table are proportional to delta: s = kappa * delta
ratios = {n: s_pr[n] / delta[n] for n in w}
assert [round(x, 3) for x in ratios.values()] == [3.335, 3.329, 3.373, 3.351]
kappa = sum(ratios.values()) / 4
assert near(kappa, 3.347, 1e-3) and max(ratios.values()) / min(ratios.values()) < 1.014
# one number N for all four rows: N = 1/(sqrt2 pi s^2 l) with the table's own s and l
Nrow = {n: 1 / (math.sqrt(2) * math.pi * (s_pr[n] * 1e-8) ** 2 * (l_pr[n] * 1e-8)) for n in w}
assert [round(x / 1e18, 2) for x in Nrow.values()] == [6.93, 6.96, 6.78, 6.87]
assert max(Nrow.values()) / min(Nrow.values()) < 1.027
N_tab = sum(Nrow.values()) / 4
assert near(N_tab, 6.88e18, 3e-3)
# a = s/(0.6 delta) from s = a delta and a^2 = V/(2 sqrt(6 pi) N): the N that kappa implies
a = kappa * 1e-8 / 0.6
assert near(V / (2 * math.sqrt(6 * math.pi) * a ** 2), 6.9e18, 1.5e-2)
# against the printed number
N_print = 19e18
assert near(N_print / N_tab, 2.76, 5e-3) and near(math.sqrt(N_print / N_tab), 1.66, 5e-3)
assert near(kappa * math.sqrt(N_tab / N_print), 2.0, 1e-2)       # kappa the printed N would give: about 2.0
# the mass that the table's N implies
assert near(rho0 / N_tab, 1.30e-23, 5e-3) and near(rho0 / N_tab / 4.6e-24, 2.83, 5e-3)
# the text of p. 440
assert near(1e-3 / 5.8e-10, 1.724e6, 1e-3)                  # molecules in a row in 1 mm
assert near(1e24 * 4.6e-24, 4.6, 1e-12)
assert near(N_print * 4.6e-24, 8.74e-5, 1e-3) and near(rho0 / (N_print * 4.6e-24), 1.0245, 1e-3)
# with the table's N, 1 mm row and the weight of 1e24 molecules
assert near(1e24 * rho0 / N_tab, 12.99, 3e-3)

# (23.313) the sentences of p. 439
assert near(482 / 4861, 0.0992, 1e-3)                        # "about the tenth part of the length of a wave of light" (carbonic oxide, ray F)
assert near(0.00000365 * 86400, 0.3154, 1e-3) and near(0.3144 / 0.3154, 0.9968, 1e-3)
Dgas = (0.7214, 0.6422, 0.5558, 0.1802, 0.1409, 0.1406)
assert near(min(Dgas) / 0.3144, 0.447, 2e-3) and near(max(Dgas) / 0.3144, 2.295, 2e-3)
# the observed and calculated columns of the diffusion table
Dc = (0.7086, 0.6519, 0.5575, 0.1807, 0.1427, 0.1386)
assert max(abs(o / c - 1) for c, o in zip(Dc, Dgas)) < 0.0181
mom_calc = {n: math.sqrt(2 / w[n]) / (0.6 * delta[n]) ** 2 for n in w}               # mu/rho, cm2/s
assert [round(mom_calc[n], 4) for n in w] == [1.2990, 0.1884, 0.1734, 0.1088]
assert near(0.1748 / mom_calc["CO"], 1.0083, 1e-3)

# (23.314) the proportion attributed to Loschmidt and the form of the paper of 14 Aug
assert near(6 * math.sqrt(2) / 8, 1.0607, 1e-4)
# the Britannica of 1875 (transcription): 2e20 molecules weigh a milligram
assert near(1e-3 / 2e20, 5e-24, 1e-12) and near(rho0 / 5e-24, 1.79e19, 2e-3) and near(5e-24 / 4.6e-24, 1.087, 1e-3)

# (23.315) the priority ratios of the table of the five numbers, in cm3 (used again in 23.7)
n_abs = 1e18 / 1155 * 1e3 / 1e3                              # abstract: 8.66e14 per mm3
assert near(8.66e14 * 1e3, 8.66e17, 1e-12)
assert near(N_print / 8.66e17, 21.94, 1e-3) and near(1.0e21 / N_print, 52.6, 1e-3)
print("PASS")
