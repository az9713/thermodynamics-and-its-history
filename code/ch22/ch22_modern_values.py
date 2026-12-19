# ponytail: modern values for chapter 22, each from one cited table; prints PASS. Run from the book root: python -X utf8 code/ch22/ch22_modern_values.py
# Table (read 2026-12-18 by the author of this file): the physical properties of the ICAO Standard Atmosphere at sea level, as listed in the Wikipedia article "International Standard Atmosphere"
#   (https://en.wikipedia.org/wiki/International_Standard_Atmosphere, section "Physical properties of the ICAO Standard Atmosphere"; the page cites R. M. Tennent, Science Data Book, Oliver & Boyd, Harlow, 1971, p. 79).
#   The table is for dry air at 288.15 K (15 C), 101 325 Pa. Values used: density 1.225 kg/m^3; dynamic viscosity 1.7894e-5 kg/(m s); mean free path 6.6317e-8 m; collision frequency 6.9204e9 /s; particle speed 4.5894e2 m/s.
# Not read: the book of Tennent itself (the values are from the Wikipedia list; label: SEC). No second table is used.
# Sutherland's formula and any viscosity at another temperature are NOT used: the comparison is made at 15 C, 59 F, by moving Maxwell's number with his own law mu ~ (461 + theta) over three degrees.
# What this file computes: (a) Maxwell's viscosity of air, as printed and with the Leahy factor, against the table; (b) Part I's mean path, speed and collision count against the table; (c) the factor of Prop. XIII
#   (mu = (1/3) rho l v) against the same table; (d) Meyer's value against the table. Each is a [comparison by this book]. A modern value is never used to correct a print.
import math
# the table
RHO, MU, LAM, FREQ, VBAR = 1.225, 1.7894e-5, 6.6317e-8, 6.9204e9, 458.94
assert abs(VBAR / LAM - FREQ) / FREQ < 5e-4                                    # the table is self-consistent: speed over mean path is the collision frequency (ratio 1.0003)
print("table: v/lambda = %.4e against %.4e (ratio %.4f)" % (VBAR / LAM, FREQ, VBAR / LAM / FREQ))
# units
GR_KG = 0.45359237 / 7000                                                       # 1 grain in kg (the pound is exactly 0.45359237 kg and 7000 grains)
FT_M = 0.3048
# (a) Maxwell's mu: .007802 (inch, grain, second) at 62 F (Phil. Trans. 156 p. 264/267), x 12 = .093624 (foot, grain, second) as in Phil. Trans. 157 p. 83 (0.0936)
mu_62F_ftgr = 0.007802 * 12
mu_62F_SI = mu_62F_ftgr * GR_KG / FT_M                                          # kg/(m s)
# move it to 59 F (15 C) with the print's own law: mu proportional to 461 + theta (theta in degrees Fahrenheit)
mu_59F_SI = mu_62F_SI * (461 + 59) / (461 + 62)
print("Maxwell mu at 62 F: %.4e kg/(m s); at 59 F by his law: %.4e; table at 15 C: %.4e; ratio %.3f" % (mu_62F_SI, mu_59F_SI, MU, mu_59F_SI / MU))
r_print = mu_59F_SI / MU
assert 1.10 < r_print < 1.115, r_print                                          # printed value 10.7 per cent above the table
# the Leahy correction: a refit with the corrected (pi/2) r^4 gives mu smaller by 8.6 per cent (unweighted) or 8.1 per cent (weighted) (viscosity report 7.7, 4.3): ratio 0.9144 or 0.9191
for fac in (0.9144, 0.9191):
    rr = r_print * fac
    print("  with the Leahy factor %.4f: %.4f of the table value" % (fac, rr))
    assert 1.010 < rr < 1.020, rr
# the metric form of the lecture: .01878 (1 + .00365 theta), theta in C, gram per metre per second (TEST: the unit; p. 267 and Meyer's .0360 in the same unit)
mu_met_15C = 0.01878 * (1 + 0.00365 * 15) / 1000                                # kg/(m s)
assert abs(mu_met_15C / mu_59F_SI - 1) < 0.005, (mu_met_15C, mu_59F_SI)         # the two forms of the print agree to 0.5 per cent at 15 C
# Meyer: .0360 (same unit) at 18 C against the table scaled by Maxwell's law to 18 C (64.4 F)
mu_met_18C_table = MU * (461 + 64.4) / (461 + 59)
r_meyer = (0.0360 / 1000) / mu_met_18C_table
print("Meyer .0360 at 18 C against the table moved to 18 C by Maxwell's law: ratio %.3f" % r_meyer)
assert 1.9 < r_meyer < 2.1
# (b) Part I: l = 1/447000 inch; v = 1505 ft/s; 8,077,200,000 collisions per second
l_P = 0.0254 / 447000; v_P = 1505 * FT_M; f_P = 8077200000
print("Part I: l %.4e m against the table %.4e (ratio %.3f); v %.2f m/s against %.2f (ratio %.4f); collisions %.4e against %.4e (ratio %.3f)" % (l_P, LAM, l_P / LAM, v_P, VBAR, v_P / VBAR, f_P, FREQ, f_P / FREQ))
assert abs(l_P / LAM - 0.857) < 0.002 and abs(v_P / VBAR - 0.9995) < 0.0005 and abs(f_P / FREQ - 1.167) < 0.002
# (c) the factor of Prop. XIII: mu = c rho l v with c = 1/3 in the print; the table gives c = mu/(rho l v)
c_tab = MU / (RHO * LAM * VBAR)
print("table: mu/(rho lambda v) = %.4f (Maxwell: 1/3 = 0.3333)" % c_tab)
assert abs(c_tab - 0.4799) < 5e-4
# the mean path that the formula (1/3) gives from the table's mu, rho and v: l = 3 mu/(rho v)
l_f = 3 * MU / (RHO * VBAR)
print("l = 3 mu/(rho v) = %.4e m = %.3f times the table's mean path" % (l_f, l_f / LAM))
assert abs(l_f / LAM - 1.4395) < 0.002
# the pressure of the paper of 1867: p = 477 360 000 (grain, foot, second) in pascal (TEST: pound and foot)
p_Pa = 477360000 * GR_KG / FT_M                                                 # grain ft/s^2 per ft^2 = grain/(ft s^2): convert grain to kg and foot to metre
print("p of the paper of 1867: %.0f Pa against 101 325 Pa (ratio %.4f)" % (p_Pa, p_Pa / 101325))
assert abs(p_Pa / 101325 - 1.0016) < 0.0005
# mu of 1867: 0.0936 (foot, grain, second) at 62 F in SI
assert abs(0.0936 * GR_KG / FT_M - mu_62F_SI) / mu_62F_SI < 3e-4
print("PASS")
