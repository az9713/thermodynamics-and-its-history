# Gains in Boyle 1673 (Fire and Flame; Perviousness of Glass). Weights as printed.
# ASSUMPTION: 1 ounce = 480 grains, 1 drachm = 60 grains (troy/apothecary); Boyle does not state the system.
from fractions import Fraction as F
OZ, DR = 480, 60
rows = [  # (label, start grains, gain grains as printed, sealed?)
 ("FF Exp I tin open vial 1/2 h", 8*OZ, F(18), "no"),
 ("FF Exp II same tin, 2 h (after losing 3 gr)", 8*OZ+15, F(9), "no"),
 ("FF Exp IV tin 8 oz sealed bolt-head", 8*OZ, F(23), "yes ('twenty-three Grains and better')"),
 ("FF Exp V tin filings 2 oz sealed apex", 2*OZ, F(12), "yes"),
 ("FF Exp VI zinc 1 oz neck drawn out", 1*OZ, F(5), "not sealed ('unstopt Apex', OCR)"),
 ("FF Exp VII lead 4 oz sealed after 2 h", 4*OZ, F(13), "yes ('somewhat above')"),
 ("FF Exp VIII coral 2 drachms sealed", 2*DR, F(7,2), "yes"),
 ("PG Exp I tin 2 oz sulphur flame", 2*OZ, F(9,2), "yes"),
 ("PG Exp I repeat tin 2 oz", 2*OZ, F(23,2), "yes ('and somewhat better')"),
 ("PG Exp II tin 1 oz spirit flame", 1*OZ, F(5), "yes (4 1/2 + about 1/2 dust)"),
 ("PG Exp III lead 1 oz spirit of wine", 1*OZ, F(6), "yes ('very near, if not full')"),
]
for lab, w0, g, s in rows:
    r = g / w0
    print(f"{lab:48s} start {w0} gr  gain {g} gr  ratio {r} = {float(r)*100:.3f} %  sealed: {s}")
# check Exp I+II arithmetic: 8 oz +18 -3 +9 = 8 oz 24 gr (printed)
assert 8*OZ + 18 - 3 + 9 == 8*OZ + 24
