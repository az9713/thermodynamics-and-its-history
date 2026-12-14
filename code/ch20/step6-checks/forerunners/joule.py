"""Checks of Joule 1848 (Manchester Memoirs 2nd ser. vol. 9, pp. 107-114; printed 1851). Exact fractions; FLAG lines are findings. Prints PASS last."""
from fractions import Fraction as F
import math
g = F(32) + F(1, 6)  # "32 1/6" feet per second squared, p. 111-112 (IMG)
w_cubic_foot = F(36927, 1000)       # grains, p. 111
w_particle = F(12309, 1000)         # grains, p. 111
P = F(14831712)                     # grains on each side, p. 111
assert w_cubic_foot / 3 == w_particle
force_printed = F(395938, 1000)
force_calc = w_particle * g
print("12.309 x 32 1/6 =", float(force_calc), "printed 395.938, diff", float(force_calc - force_printed))
assert abs(force_calc - force_printed) < F(2, 1000)
# v = sqrt(P / 395.938) * 32 1/6
v_printed_form = math.sqrt(float(P / force_printed)) * float(g)
v_exact = math.sqrt(float(P / force_calc)) * float(g)
print("v (printed arithmetic, 395.938) =", v_printed_form, " v (exact product) =", v_exact, " printed 6225")
print("FLAG-test: printed 6225, computed %.2f, diff %.2f ft/s" % (v_printed_form, v_printed_form - 6225))
assert abs(v_printed_form - 6225) < 1.0
# the same by the modern form p = rho v^2 / (3 g)  (rho = weight per cubic foot)
v_modern = math.sqrt(float(3 * g * P / w_cubic_foot))
print("v from p = rho v^2/(3 g):", v_modern)
assert abs(v_modern - v_exact) < 1e-6
# pressure on a wall from one particle between two opposite walls at distance 1 ft: m v^2 / L with m = w/g
# so the particle count does not matter: three particles, one per axis, give p = (n/3) m v^2 per unit... checked above.
# 32 degrees: sqrt(491/519)
v32 = 6225 * math.sqrt(491 / 519)
print("v at 32 F:", v32, " printed 6055")
assert abs(v32 - 6055) < 1.0
# p. 113: heights
h60 = 6225**2 / (2 * float(g))
print("fall for 6225 ft/s:", h60, "printed 602,342")
v61 = 6225 * math.sqrt(520 / 519)
print("v at 61:", v61, "printed 6230.93;  fall:", v61**2 / (2 * float(g)), "printed 603,502")
diff = v61**2 / (2 * float(g)) - h60
print("difference of falls:", diff, "printed 1160; 1160/770 =", 1160 / 770, "printed 1.506")
assert abs(1160 / 770 - 1.506) < 0.0005
# with the printed falls
print("printed falls: 603502 - 602342 =", 603502 - 602342)
assert 603502 - 602342 == 1160
# p. 113: the zero: 519 : 491 -> 491 degrees below the freezing point (p. 113, IMG) ; 1845 letter: 480
print("519 - 28 =", 519 - 28, " (60 F is 28 above 32 F; absolute T = t + 459 -> 459 + 32 = 491)")
# the table p. 114
th1 = {"H": 1.506, "O": 0.094, "N": 0.107, "CO": 0.068}
for gas, s in (("O", 16), ("N", 14), ("CO(as printed carbonic oxide: CO = 14)", 14), ("CO2 = 22", 22)):
    print(gas, "1.506/s =", round(1.506 / s, 4))
th2 = {"H": 3.012, "O": 0.188, "N": 0.214, "CO": 0.136}
for k in th1:
    assert abs(2 * th1[k] - th2[k]) < 0.0015, k
print("FLAG the second table is exactly twice the first (vis viva x2 when v x sqrt 2)")
print("FLAG theoretical value of 'Carbonic oxide' 0.068 = 1.506/22 (specific gravity 22, carbonic acid), not 1.506/14 = 0.1076 (carbonic oxide)")
# ratios experimental / theoretical (first table)
exp = {"H": 2.352, "O": 0.168, "N": 0.195, "CO": 0.158}
for k in exp:
    print(k, "exp/theory table 1:", round(exp[k] / th1[k], 3), " table 2:", round(exp[k] / th2[k], 3))

# ---- the abstract of August 1848 (Scientific Papers vol. 1, p. 289, IMG): 6225.54 ft/s, 14.714 lb on the square inch, 781.45
p_ba = F(14714, 1000) * 144 * 7000
print('14.714 lb/in2 x 144 x 7000 =', float(p_ba), ' (the paper of 1851 prints 14,831,712 grs)')
assert p_ba == P
v_ba = 6225.54
print('v^2/(2g) for 6225.54:', v_ba**2/(2*float(g)), ' /771 =', v_ba**2/(2*float(g))/771, ' /770 =', v_ba**2/(2*float(g))/770, ' printed 781.45 (degrees of heat of 1 lb of H)')
print('v from p = rho v^2/(3g) with 36.927 grs:', math.sqrt(float(3*g*P/w_cubic_foot)), ' abstract 6225.54 diff', math.sqrt(float(3*g*P/w_cubic_foot))-6225.54)
print('FLAG abstract 6225.54 against 6225.69 computed from the printed inputs of the paper (difference 0.15 ft/s)')
print('781.45 / 519 =', 781.45/519, ' abstract (p. 290 OCR) 1.5157 ; paper 1160/770 = 1.5065')
print('PASS')
