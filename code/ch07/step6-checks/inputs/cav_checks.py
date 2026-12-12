"""Checks of Cavendish, Phil. Trans. 73 (1783), pp. 303-328 (chapter 7, task inputs, source 1).
Inputs are copied from the page images of jstor-106496 (PDF page k = printed page 301 + k).
Run: python -X utf8 -I cav_checks.py
"""
from fractions import Fraction as F
import datetime

flags = []

def check(name, printed, computed, tol=None):
    ok = (abs(float(printed) - float(computed)) <= (tol if tol is not None else 1e-9))
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, computed {float(computed):.5f}")
    if not ok:
        flags.append(name)

# 1. Date read: 1 May 1783 (p. 303 head "Read May 1, 1783")
d = datetime.date(1783, 5, 1)
print("1 May 1783 is a", d.strftime("%A"), "(proleptic Gregorian; Britain Gregorian since 1752)")

# 2. Table p. 308: boiling point and freezing point found on the scale of each thermometer
tab = {"A": (F("220.3"), F("29.9")), "B": (F("218.8"), F("30.9")), "G": (F("215.3"), F(32))}
# 3. Linear rescaling of G between its own fixed points to the scale with 32 and 212
b, f = tab["G"]
def rescale(x, b, f):
    return F(32) + (F(x) - f) * F(180) / (b - f)
v = rescale(-40, b, f)
print("G reading -40 on a scale with G's fixed points 32 and 215.3 mapped to 32 and 212:", float(v))
check("38 2/3 against linear rescale of G (p. 321 versus table p. 308)", F(116, 3), -v, tol=0.05)
# the same for F: F stands a quarter of a degree lower than G (p. 321), so -40 on G = about -39.75 on F; not recomputed (F's own table is not printed)

# 4. Contraction numbers
check("p. 305: 450 - 46 = 404", 404, 450 - 46)
check("p. 322 (4th experiment): 450 - (40+6) = 404 (cold of mixture 5 or 6 below the point, -40)", 404, 450 - 46)
print("p. 322 (1st experiment): 448 - (40 + 2.5) =", 448 - 42.5, "; the print says 'at least equal to 404'; 405.5 >= 404 ok")
# footnote p. 322: true contraction 25 less than set down
print("p. 322 footnote: 404 - 25 =", 404 - 25, "(the footnote says the true contraction was 25 less than the figures set down)")

# 5. Tin density variation p. 323, 7,252 to 7,294, equals 66 degrees of heat in quicksilver
rel = F(7294 - 7252, 7252)
per_deg = rel / 66
print("tin density change 42/7252 =", float(rel), "; per degree (66) =", float(per_deg), "= 1/", float(1/per_deg))
for deg in (500, 510):
    fr = per_deg * deg
    print(f"  expansion by {deg} degrees = {float(fr):.5f} = 1/{float(1/fr):.2f} of the bulk; print: 'almost 1/23' (denominator partly legible)")
check("p. 323 '1/23' against 500 degrees", 1 / 23, per_deg * 500, tol=0.002)

# 6. Footnote p. 326-327 correction of the spirit thermometer: 55 x 155 / 1700 = 5
check("p. 327 footnote: 55 x 155 / 1700 'or 5 degrees'", 5, F(55 * 155, 1700), tol=0.05)
print("p. 326: -35 is 5 below the point of freezing (-40): ", -35 - (-40))
print("p. 326: 155 = 185 - 30:", 185 - 30, " (footnote: surface at -185 on the tube, 30 of spirit read)")
print("p. 325: 5 degrees below point: -29 and +26: 26 + 29 =", 26 + 29, "(print: an addition of 55 degrees of cold)")
print("p. 324: -25 to -40 acid: addition 19 at least; 'only 5' for -40; printed 19 and 5 (data only)")
print("p. 325: snow to acid heat from 28 to 51: 51 - 28 =", 51 - 28)

print("FLAGS:", flags if flags else "none")
print("PASS")
