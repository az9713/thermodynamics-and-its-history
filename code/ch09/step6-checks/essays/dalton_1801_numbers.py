"""Dalton 1801 (Manchester Memoirs vol. 5 part 2, 1802), Essay IV pp. 598 to 601: arithmetic of the printed numbers.
Inputs (printed, IMG): p. 599 1321 parts + 4 parts for the glass = 325 parts increase on 1000 from 55 to 212 deg F ("157 deg"),
77 1/2 deg above 55 gives 167 parts, the next 77 1/2 deg gives 158 parts; p. 572 1370 or 1380 parts by 180 deg;
p. 601 cube roots of 1000 and 1325 (10 : 11, nearly); zero of heat 1547 deg below the freezing point of water;
Crawford p. 267 = 1532 (as Dalton prints it).
Everything computed here is the agent's computation, not in the paper. A difference from a printed number prints FLAG.
"""
from fractions import Fraction as F
import math

def flag(cond, msg):
    print(("OK   " if cond else "FLAG ") + msg)

# 1. the numbers of p. 599
flag(1321 + 4 == 1325, "1321 + 4 = %d (printed 1325 as 'we have 325 parts increase upon 1000')" % (1321 + 4))
flag(212 - 55 == 157, "212 - 55 = %d (printed 157)" % (212 - 55))
flag(F(167) + F(158) == 325, "167 + 158 = %s (printed whole 325)" % (167 + 158))
span = F(155, 2) * 2
flag(span == 157, "77 1/2 + 77 1/2 = %s degrees, the two intervals printed on p. 599 sum to %s, not 157 (55 + 155 = 210, not 212)" % (span, span))
print("per degree: first 77 1/2 deg: %s parts per deg = %.4f; next 77 1/2 deg: %s = %.4f; ratio second/first = %.4f"
      % (F(167) / F(155, 2), float(F(167) / F(155, 2)), F(158) / F(155, 2), float(F(158) / F(155, 2)), 158 / 167))
whole = F(325, 157)
print("whole: 325/157 = %.4f parts per degree F on 1000 at 55 deg" % float(whole))
print("scaled to 180 deg: 325 x 180/157 = %.2f parts on 1000 (p. 572 prints 370 or 380 for 180 deg from 32 to 212; the base 1000 is at 55 deg here)" % float(whole * 180))
flag(370 <= float(whole * 180) <= 380, "scaled 325 x 180/157 is inside Dalton's 370 to 380 of p. 572")

# 2. the zero of heat (p. 601)
cr1325 = 1325 ** (1 / 3)
print("cube root of 1000 = 10 exactly; cube root of 1325 = %.6f (1325 = 5^2 x 53 is not a cube: exact form 1325^(1/3))" % cr1325)
print("ratio 10 : %.4f ; Dalton prints '10 : 11, nearly'" % cr1325)

# 2a. with the ratio exactly 10:11 (what the printed 1547 needs)
# (55 + z) : (212 + z) = 10 : 11, z = distance of the zero below 0 deg F
z = F(10 * 212 - 11 * 55, 11 - 10)
print("10:11 exactly: z = %s deg below 0 F; below the freezing point 32 F: %s deg (printed 1547)" % (z, z + 32))
flag(z + 32 == 1547, "with 10:11 exactly the zero is %s deg below freezing = printed 1547" % (z + 32))

# 2b. with the exact cube root of 1325
def zero_from_ratio(r, t1, t2):
    # (t1 + z) * r = t2 + z  ->  z = (t2 - t1 r) / (r - 1)
    return (t2 - t1 * r) / (r - 1)

zc = zero_from_ratio(cr1325 / 10, 55, 212)
print("exact cube root: z = %.2f deg below 0 F; below freezing: %.2f" % (zc, zc + 32))
flag(abs(zc + 32 - 1547) < 1, "zero with the exact cube root of 1325 is %.1f below freezing (printed 1547): the rounding of 10.983 to 11 moves the zero by %.1f degrees" % (zc + 32, zc + 32 - 1547))
print("10 : 11 exactly needs a volume at 212 of 1000 x (11/10)^3 = %s = %.0f, not 1325" % (F(11, 10) ** 3 * 1000, float(F(11, 10) ** 3 * 1000)))

# 2c. without the glass correction (1321) and with the stated spread 6 or 8 parts on 325
print("sensitivity of the zero to the printed uncertainty (agent's computation): 'differences never exceeded 6 or 8 parts on the whole 325' p. 600")
for tot in (1325 - 8, 1325 - 6, 1321, 1325, 1325 + 6, 1325 + 8):
    r = (tot / 1000) ** (1 / 3)
    zz = zero_from_ratio(r, 55, 212)
    print("  volume at 212 = %d: ratio 10 : %.4f ; zero %.0f below 0 F, %.0f below freezing" % (tot, 10 * r, zz, zz + 32))

# 2d. with p. 572's 1000 -> 1370 / 1380 for 32 -> 212
for tot in (1370, 1380):
    r = (tot / 1000) ** (1 / 3)
    zz = zero_from_ratio(r, 32, 212)
    print("  p. 572 base: 1000 at 32 -> %d at 212: zero %.0f below 0 F, %.0f below freezing" % (tot, zz, zz + 32))

# 2e. what V proportional to T (no cube) gives with the same data (not computed in the paper)
zl = F(1325 * 55 - 1000 * 212, 1000 - 1325 + 0) if False else None
# 1325 (55+z) = 1000 (212 + z)  ->  z = (1000*212 - 1325*55)/(1325 - 1000)
zl = F(1000 * 212 - 1325 * 55, 1325 - 1000)
print("linear (V proportional to T from the zero) with the same two volumes: z = %s = %.1f deg below 0 F, %.1f below freezing (the paper does not compute this)" % (zl, float(zl), float(zl) + 32))

# 2f. Crawford and Irvine, as printed in the earlier reports and by Dalton
print("Dalton p. 601 prints Crawford's zero as 1532 deg; Dalton 1547; difference %d deg (%.2f%% of 1547)" % (1547 - 1532, 100 * 15 / 1547))
print("Crawford 1788 p. 264 (ch07-inputs.md 2.4, OCR): 1333 below the common temperature of the atmosphere; 1551 for the whole heat of the airs; 1333 + 218 = %d" % (1333 + 218))
print("Irvine 1805 pp. 106-107 (ch03-black.md): total privation 1260 deg below 32 by the capacity of water, 1400 by that of ice")
print("PASS")
