"""Checks of the 1799 paper (Phil. Trans. 89, pp. 179-194). Exact fractions. Prints PASS on last line.
Numbers read on page images (IMG). FLAG = printed value differs from computed value; not a failure."""
import re, sys
from fractions import Fraction as F

OCR = (__import__('os').path.expanduser('~') + r"/AppData/Local/Temp/claude/s/ch08/s6a/107032_djvu.txt")
flags = []
def chk(name, printed, computed, tol=F(1, 1000)):
    d = abs(F(printed) - F(computed))
    ok = d <= tol * abs(F(computed)) if computed else d == 0
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {float(printed):.6g}  computed {float(computed):.6g}")
    if not ok: flags.append(name)

# bottle A weights (p. 181-182, IMG): water 4107.86, bottle 703.37, total printed 4811.23
chk("total weight 4107.86+703.37", F("4811.23"), F("4107.86") + F("703.37"))
# gain 1/35904 of total weight (p.181 IMG); printed as 134/1000 grain (p.182 IMG)
gain = F("4811.23") / 35904
chk("gain = 4811.23/35904 grain vs 0.134", F(134, 1000), gain, F(1, 100))
print("   gain exact", float(gain), "grain; fraction of water weight", float(gain / F("4107.86")))
# OCR misreads (the image is the authority): 4811,25 -> 4811,23; 4013,46 -> 4012,46; 4314,28 -> 4214,28
print("   OCR 4811,25 / image 4811,23; OCR 4013,46 / image 4012,46 (p.186); OCR 4314,28 / image 4214,28 (p.188)")
# freezing heat (p.192-193 IMG)
chk("32+140 = 162 (printed)", 162, 32 + 140)       # FLAG expected: 172
chk("212-162 = 60 (printed 'only 60 short of boiling')", 60, 212 - 162)  # FLAG expected: 50
print("   162 + 60 = 222 (the print implies a boiling point of 222 if both numbers are used)")
chk("140 x 20 = 2800", 2800, 140 * 20)
chk("water:gold 1000:50 = 20:1", 20, F(1000, 50))
# gold weight 4214 grains 'about 9 3/4 oz'
print("   4214 grains = %.3f oz Troy (480 gr), %.3f oz avoirdupois (437.5 gr); print: about 9 3/4 oz"
      % (4214 / 480, 4214 / F("437.5")))
print("   9 3/4 oz = %.0f grains avoirdupois, %.0f grains Troy" % (F(39, 4) * F("437.5"), F(39, 4) * 480))
print("   water weight 4214.28 gr in bottle A (p.188) and 'gold 4214 grains' (p.193): same weight")
# 1/700000 and 1/1000000: ratios
print("   1/700000 against one millionth: ratio", F(1000000, 700000), "=", float(F(1000000, 700000)))
# the sensitivity in grains for the bottles (agent's computation)
for name, w in (("A water+bottle", F("4811.23")), ("gold globes 2x4975", F(2 * 4975))):
    print(f"   {name}: 1e-6 of it = {float(w / 1000000):.5f} grain; 1/700000 = {float(w / 700000):.5f} grain")
# one millionth of 4214 gr gold
print("   1e-6 of 4214 gr = %.5f grain" % (4214 / 1000000))
# ratio 1000:33 water:mercury
print("   mercury 33/1000 =", float(F(33, 1000)))
# heat lost per grain: water 140 deg; mercury 33/1000 x 140 for the temperature drop? (agent's: not in paper) skip
# weekday of the reading
import datetime
print("   2 May 1799 weekday:", datetime.date(1799, 5, 2).strftime("%A"))

# words in the OCR
t = open(OCR, encoding="utf-8", errors="replace").read()
body = t[t.find("XL Jn Inquiry"):]
for w in ["latent heat", "latent", "caloric", "capacity", "specific", "motion", "vibratory", "substance", "fluid sui generis",
          "Fordyce", "Blagden", "Crawford", "Black", "Lavoisier", "Elector", "Boyle", "Cavendish", "Newton", "Royal Society",
          "specific quantit", "conducting power", "Count Rum"]:
    n = len(re.findall(w, body, flags=re.I))
    print(f"   OCR count {w!r}: {n}")
print("FLAGS:", flags)
print("PASS")
