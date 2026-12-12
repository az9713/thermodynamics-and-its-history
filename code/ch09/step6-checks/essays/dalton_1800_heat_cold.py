"""Dalton, "Experiments and Observations on the Heat and Cold produced by the mechanical Condensation and Rarefaction of Air"
(Manchester Memoirs vol. 5 part 2, 1802, pp. 515-526, read 27 June 1800). Arithmetic of the printed numbers.
Everything computed here is the agent's computation, not in the paper. A difference prints FLAG. Last line: PASS.
Printed numbers are read from the page images (IMG). Two small fractions are not legible: p. 520 "1/16 or 1/10 of a degree in a minute"
(not used below) and p. 523 "1/60 or 1/80 of its weight" (read 1/60: the only reading that gives the printed 1/100).
"""
from fractions import Fraction as F

def flag(ok, msg):
    print(("OK   " if ok else "FLAG ") + msg)

# Exp 1 (p. 517)
room, low, high = F("36.8"), F("34.7"), F("38.9")
print("Exp 1: fall %s, rise %s, total swing %s (degrees as printed)" % (room - low, high - room, high - low))
flag(room - low == high - room, "fall and rise equal: %s and %s" % (room - low, high - room))

# Exp 2 (p. 518)
d_small, d_large = F("0.35"), F("0.65")
v_small, v_large = F("2.8"), F("2.2")
print("Exp 2: bulb diameters .35 and .65 in: ratio %s = %.4f; volume ratio %s = %.4f; surface ratio %s = %.4f"
      % (d_small / d_large, float(d_small / d_large), (d_small / d_large) ** 3, float((d_small / d_large) ** 3),
         (d_small / d_large) ** 2, float((d_small / d_large) ** 2)))
print("       variations 2.8 and 2.2: ratio small/large = %s = %.4f; inverse diameter ratio (surface/volume, if rate of heat transfer per unit heat capacity) = %s = %.4f"
      % (v_small / v_large, float(v_small / v_large), d_large / d_small, float(d_large / d_small)))
print("       the observed ratio 1.27 is %.0f%% of 1.857: the page states no expected size of the effect, only 'the smaller bulb ought to give the greater variation'" % (100 * float((v_small / v_large) / (d_large / d_small))))

# Exp 3 (p. 518)
red = [F("2.45"), F("2.15"), F("1.2")]
rai = [F("4.05"), F("2.25"), F("2.8")]
for i, (a, b) in enumerate(zip(red, rai), 1):
    print("Exp 3 case %d: reduced %s, raised %s, ratio raised/reduced %.3f" % (i, a, b, float(b / a)))
flag(abs(red[0] - v_small) < F("0.1"), "Exp 3 case 1 (small thermometer, bulb in the centre) fall %s against Exp 2 small bulb 'variation' %s: difference %s (the page does not say that the small thermometers are the same instrument, or whether 'variation' means the fall, the rise or the mean of both: mean of fall and rise in Exp 3 case 1 is %s)"
     % (red[0], v_small, abs(red[0] - v_small), (red[0] + rai[0]) / 2))

# Exp 5 and 6 (p. 519-520)
rate = F(1) / F(7, 2)
print("Exp 5: greatest velocity of the rising mercury 1 degree in 3 1/2 seconds = %s degree per second = %.4f; Exp 6: thermometer 50 above the air falls at 1 degree in 3 1/2 seconds (same rate)" % (rate, float(rate)))
print("       the paper's step (not written on the page): equal rate of the same thermometer at equal difference -> medium is 50 degrees different from the thermometer; premise: the rate of change of the reading depends only on the difference, as in a cooling thermometer")
print("       3/4 of the effect in the first 10 seconds of a rise of 30 to 40 seconds: 3/4 of the total rise is reached after 10/30 = %s to 10/40 = %s of the rising time" % (F(10, 30), F(10, 40)))

# Exp 7-9 (pp. 521-522)
print("Exp 7: fall 3 to 3.5 (spread %s); Exp 8 (cold, 20 deg): mean of 5 trials 3.3; Exp 9 (dyer's stove, about 100 deg): mean of 5 trials 3" % (F("3.5") - F(3)))
diff = F("3.3") - F(3)
flag(diff > F("3.5") - F(3), "difference between Exp 8 and Exp 9 is %s degree; the printed spread of Exp 7 alone is %s: the difference is inside the spread (Dalton's conclusion 'the greater the quantity of vapour condensed the less is the change of temperature' rests on %s degree = %.1f%% of 3.3)"
     % (diff, F("3.5") - F(3), diff, 100 * float(diff / F("3.3"))))

# p. 523: the vapour estimate
frac_v, frac_c = F(1, 60), F(3, 5)
print("p. 523: (1/60) x (3/5) = %s; printed 1/100" % (frac_v * frac_c))
flag(frac_v * frac_c == F(1, 100), "the printed 1/100 follows from 1/60 and 3/5 exactly; with 1/80 it would be %s" % (F(1, 80) * frac_c))
for h in (6, 8):
    print("       6 to 8 degrees from 1/100 of the mass: %d degrees per 1/100 = %d degrees of the air per unit mass of vapour condensed (heat units not printed)" % (h, 100 * h))
print("       observed difference Exp 8 minus Exp 9: 0.3 degree; 6 to 8 divided by 0.3 = %.1f to %.1f; thermometer reading 3.3 against a real change of about 50 (p. 525) is %.3f, which turns 6 to 8 into %.2f to %.2f on the thermometer (agent's consistency check, assumes the reading is proportional to the real change)"
      % (6 / 0.3, 8 / 0.3, 3.3 / 50, 6 * 3.3 / 50, 8 * 3.3 / 50))

# Exp 10-11 and p. 525
print("p. 525: a change of 50 degrees changes the bulk of air by 1/10 nearly: %s per degree = 1/%d" % (F(1, 10) / 50, 500))
for tot, deg, src in ((325, 157, "Essay IV p. 599 (325 parts on 1000 over 157 degrees)"), (375, 180, "Essay II p. 572 (1370 or 1380 over 180: 370 to 380, mid 375)")):
    parts = F(tot, deg) * 50
    print("       %s: 50 degrees gives %s = %.1f parts on 1000, %.4f of the bulk (1/10 is 100 parts)" % (src, parts, float(parts), float(parts / 1000)))
flag(abs(F(325, 157) * 50 - 100) < 5, "Essay IV's expansion gives %.1f parts per 1000 for 50 degrees against the 100 parts of 'nearly 1/10'" % float(F(325, 157) * 50))
print("Exp 11: column let down to 1/4 of the tube from the sealed end; exhausting 3/4 of the air: the manometer air then expands to the top of the tube: 4 times its length (pressure 1/4) = %s" % (F(1, 4) ** -1))
print("p. 523 tube: 1/15 inch internal diameter, 10 inches long: volume pi x (1/30)^2 x 10 = %.4f cubic inch (agent's computation)" % (3.141592653589793 * (1 / 30) ** 2 * 10))
print("Exp 1: 120 cubic inches of air 'only equal to 40 grains in weight': %s grain per cubic inch" % F(40, 120))
print("PASS")
