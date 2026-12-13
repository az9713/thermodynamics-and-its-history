"""Recompute Mayer's calculation of 1845 (Die organische Bewegung, Heilbronn 1845, pp. 14-15; first edition,
reprint 1893 pp. 55-56) from the PRINTED inputs only, with exact fractions.
Inputs (page 14 and 15 of the first edition, read on the images of MDZ bsb10134292):
  weight of 1 cm3 of air at 0 deg and 0.76 m barometer: 0.0013 g
  expansion at constant pressure per 1 deg C: 1/274 of the volume
  column of mercury 1 cm2 base, 76 cm high, weight 1033 g, lifted by 1/274 cm
  specific heat of air at constant pressure (water = 1): 0.267 (Delaroche and Berard)
  ratio of heat taken at constant volume to heat at constant pressure: 1 : 1.421 (Dulong)
Printed intermediate values: 0.000347, 0.000244, 0.000103 (degrees of heat of 1 g of water), result 367 m (1130 par. F.).
"""
from fractions import Fraction as F
import sympy as sp

w = F(13, 10000)        # 0,0013 g
cp = F(267, 1000)       # 0,267
k = F(1421, 1000)       # 1,421
h = F(1, 274)           # cm
P = F(1033)             # g
printed_result_m = 367

# Step 1: heat at constant pressure per 1 deg for 1 cm3 (in g of water per deg)
x_plus_y = w * cp
# Step 2: heat at constant volume = (x+y)/1.421
x = x_plus_y / k
# Step 3: difference y
y = x_plus_y - x
# Step 4: work P*h (g cm)
work_gcm = P * h
# Step 5: quotient: g-cm of work per (g of water x deg) -> cm of fall of 1 g for 1 g of water per deg
fall_cm = work_gcm / y
fall_m = fall_cm / 100

print("(x+y) exact =", x_plus_y, "=", float(x_plus_y), "(printed 0,000347)")
print("x exact     =", float(x), "(printed 0,000244)")
print("y exact     =", float(y), "(printed 0,000103)")
print("P*h         =", work_gcm, "=", float(work_gcm), "g cm")
print("fall (exact fractions from printed raw inputs) = %.4f m" % float(fall_m))
print("printed 367 m; difference = %.4f m = %.3f per cent" % (float(fall_m) - printed_result_m, 100 * (float(fall_m) - printed_result_m) / printed_result_m))

# Variant B: use the PRINTED rounded intermediates 0,000347 and 0,000244 and 0,000103
yB = F(103, 1000000)
fallB = work_gcm / yB / 100
print("fall using printed y = 0,000103: %.4f m; difference from 367 = %.4f m (%.3f per cent)" % (float(fallB), float(fallB) - 367, 100 * (float(fallB) - 367) / 367))
yC = F(347, 1000000) - F(244, 1000000)
print("fall using printed 0,000347 - 0,000244 =", float(yC), "same as variant B:", yC == yB)

# Variant C: printed 0,000347 divided by 1,421 exactly, then difference
xC = F(347, 1000000) / k
yD = F(347, 1000000) - xC
fallD = work_gcm / yD / 100
print("fall using printed 0,000347 and exact /1,421: %.4f m (y = %.7f)" % (float(fallD), float(yD)))

# In Paris feet: printed 1130 par. F. ; 1 m = 3.0784 par. F. is NOT printed: not used. Ratio 1130/367 only:
print("printed 1130 par. F. / printed 367 m = %.4f (a modern reader would need 1 m in par. F.; not printed; not used)" % (1130 / 367))

# FLAG rule (BRIEF-paper B): FLAG when the printed value differs by more than the author's stated precision,
# or by more than 1 per cent where he states none.  Mayer states none.
for name, v in (("exact", float(fall_m)), ("printed y", float(fallB)), ("printed 0,000347 and exact /1,421", float(fallD))):
    pct = abs(v - 367) / 367 * 100
    print("%-40s value %.3f m  diff %.3f%%  %s" % (name, v, pct, "FLAG" if pct > 1 else "ok (<= 1 per cent)"))

# SymPy: derive y/(x+y) = 1 - 1/k and fall = P h /(cp w (1-1/k)) in symbols
cp_, w_, k_, P_, h_ = sp.symbols("c_p w k P h", positive=True)
xy = cp_ * w_
xx = xy / k_
yy = sp.simplify(xy - xx)
assert sp.simplify(yy - cp_ * w_ * (k_ - 1) / k_) == 0
fall_sym = sp.simplify(P_ * h_ / yy)
print("symbolic: y = c_p w (k-1)/k ;  fall = P h k /(c_p w (k-1)) =", fall_sym)
val = fall_sym.subs({cp_: sp.Rational(267, 1000), w_: sp.Rational(13, 10000), k_: sp.Rational(1421, 1000), P_: 1033, h_: sp.Rational(1, 274)})
print("symbolic value (cm) =", sp.nsimplify(val), "=", float(val), "cm ->", float(val) / 100, "m")
assert abs(float(val) / 100 - float(fall_m)) < 1e-9

# Agent's comparison (kept apart from the record): Regnault's 0,2375 for c_p, Mayer's k = 1,421 kept
cpR = F(2375, 10000)
fallR = work_gcm / (w * cpR * (1 - 1 / k)) / 100
print("AGENT'S COMPARISON: with c_p = 0,2375 (Regnault, as printed in 1862: see ch14-gases.md) and k = 1,421, other inputs as Mayer's: %.3f m; difference from 367 = %+.2f per cent" % (float(fallR), 100 * (float(fallR) - 367) / 367))
print("PASS")
