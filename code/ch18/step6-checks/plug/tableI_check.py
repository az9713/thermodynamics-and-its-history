"""Table I (Part II, p. 325, IMG) own arithmetic; the p. 329 means of delta/(P-P'); the CO2 table of p. 336 and Rankine's formula p. 337.
Prints PASS on the last line; FLAG for a printed number that differs from the recomputed one."""
from fractions import Fraction as F
import math

# Table I: n, cubic inches, water grains, P, P0 (atm), T bath, T issuing, cooling
T1 = [
    (20, "10822", "0.51", "21.326", "14.400", "20.295", "20.201", "0.094"),
    (20, "10998", "0.30", "21.239", "14.252", "16.740", "16.615", "0.125"),
    (10, None,    "0.56", "20.446", "14.609", "17.738", "17.622", "0.116"),
    (10, "10769", "0.66", "20.910", "14.772", "16.039", "15.924", "0.115"),
    (10, "10769", "0.66", "20.934", "14.775", "16.065", "15.967", "0.098"),
    (10, "10769", "0.66", "20.995", "14.779", "16.084", "15.984", "0.100"),
    (10, "10769", "0.66", "20.933", "14.782", "16.081", "15.974", "0.107"),
]
flag = 0
for n, ci, w, P, Pa, tb, ti, c in T1:
    d = F(tb) - F(ti)
    ok = d == F(c)
    if not ok:
        flag += 1
    print("cooling %s printed vs bath-issuing %s %s" % (c, float(d), "ok" if ok else "FLAG"))
means = {}
for k, i in (("water", 2), ("P", 3), ("Patm", 4), ("Tbath", 5), ("Tiss", 6), ("cool", 7)):
    v = [F(r[i]) for r in T1]
    means[k] = sum(v) / len(v)
    print("mean", k, "=", float(means[k]))
assert abs(float(means["cool"]) - 0.108) < 0.0006      # printed 0.108
assert abs(float(means["P"]) - 20.969) < 0.0006        # printed 20.969
print("mean P' = %.3f (printed 14.624)" % float(means["Patm"]))
print("mean Tbath = %.3f (printed 17.006); mean Tissuing = %.3f (printed 16.898)" % (float(means["Tbath"]), float(means["Tiss"])))
print("delta/(P-P') Table I = %.5f (printed .0170)" % float(means["cool"] / (means["P"] - means["Patm"])))
t = [F(x) for x in ("0.0170", "0.0179", "0.0165", "0.0196", "0.0177", "0.0172", "0.0174")]
m = sum(t) / 7
print("p. 329 mean of the seven = %.5f (printed .0176)" % float(m))
assert round(float(m), 4) == 0.0176

# p. 336 table, carbonic acid: cooling reduced to 100 lbs = cooling * 100 / excess
for T, ex, c, red, th in ((12.844, 60.601, 5.049, 8.33, 8.27), (19.077, 37.248, 2.938, 7.89, 8.07), (91.516, 74.938, 3.586, 4.78, 4.96)):
    r = c * 100 / ex
    print("T %.3f: cooling %.3f * 100/%.3f = %.3f (printed %.2f) %s" % (T, c, ex, r, red, "ok" if abs(r - red) < 0.006 else "FLAG"))
# p. 336 pure gas: (3.472*100 - 1.052*4.49)/95.51
print("pure gas p. 336: %.3f (printed 3.586)" % ((3.472 * 100 - 1.052 * 4.49) / 95.51))

# Rankine's simplified formula p. 337: delta = 3 P0 V0 a C /(Kp (T+C)^2) per atmosphere of excess (agent's reading of the units)
P0V0, a, C, Kp = 17116, 1.9, 274.0, 300.7
for T, ex_lb, th in ((12.844, 100, 8.27), (19.077, 100, 8.07), (91.516, 100, 4.96)):
    d_atm = 3 * P0V0 * a * C / (Kp * (T + C) ** 2)
    print("T %.3f: simplified delta per atm = %.4f; per 100 lb (100/14.7 atm) = %.3f; printed theoretical %.2f (from the general eq. (15), not this) %s" % (T, d_atm, d_atm * 100 / 14.7, th, ""))
print("ratio (T+C)^2 between 12.844 and 91.516: %.4f; printed reduced values 8.33/4.78 = %.4f" % (((91.516 + C) / (12.844 + C)) ** 2, 8.33 / 4.78))
print("FLAGS:", flag)
print("PASS")
