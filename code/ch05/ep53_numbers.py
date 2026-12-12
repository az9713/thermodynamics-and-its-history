# code/ch05/ep53_numbers.py -- every number printed in ch05/ep53.md (episode 5.3, Lavoisier 1743 to 1774).
# Data are typed inline from the page images read for this episode (Opuscules p. 57, 290, 294; Mem. 1774 p. 351)
# and from LIVES.md (Lavoisier sheet) and EVIDENCE.md REPORT 10.2. Exact arithmetic with fractions.Fraction.
# Decimal comma: the sources print "0,48"; this script writes the decimal point in the working.
# Run from ROOT:  python -X utf8 code/ch05/ep53_numbers.py      (prints PASS at the end)
import datetime
import math
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def age(b, d):
    y, m, dd = d.year - b.year, d.month - b.month, d.day - b.day
    if dd < 0:
        m -= 1
        dd += (d.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def wd(d):
    return d.strftime("%A")


D = date
GROS, ONCE = 72, 576          # poids de marc [assumption]: implied by the printed carries of Mem. 1774, tested in ep54_numbers.py section 1

# ---------------------------------------------------------------- 1. dates of the life and the intervals
birth = D(1743, 8, 26)
check(age(birth, D(1794, 5, 8)) == (50, 8, 12) and wd(D(1794, 5, 8)) == "Thursday", "8 May 1794: 50 y 8 m 12 d, a Thursday")
check(wd(D(1763, 9, 6)) == "Tuesday", "6 Sept 1763 a Tuesday")
check(age(birth, D(1766, 11, 13)) == (23, 2, 18) and age(birth, D(1766, 11, 6)) == (23, 2, 11),
      "Lavoisier at Cavendish's second and third readings (6 and 13 Nov 1766): 23 y 2 m 11 d and 23 y 2 m 18 d")
check(age(birth, D(1768, 5, 18)) == (24, 8, 22) and wd(D(1768, 5, 18)) == "Wednesday", "Academie 18 May 1768: 24 y 8 m 22 d, a Wednesday")
check(age(birth, D(1771, 12, 16)) == (28, 3, 20) and wd(D(1771, 12, 16)) == "Monday", "marriage 16 Dec 1771: 28 y 3 m 20 d, a Monday")
check(age(birth, D(1772, 11, 1)) == (29, 2, 6) and wd(D(1772, 11, 1)) == "Sunday", "sealed note 1 Nov 1772: 29 y 2 m 6 d, a Sunday")
check(wd(D(1772, 7, 14)) == "Tuesday", "14 July 1772 (Trudaine's letter) a Tuesday")
check(wd(D(1773, 12, 7)) == "Tuesday" and wd(D(1773, 12, 8)) == "Wednesday", "7 Dec 1773 a Tuesday, 8 Dec 1773 a Wednesday")
check(wd(D(1774, 2, 14)) == "Monday" and age(birth, D(1774, 2, 14)) == (30, 5, 19), "14 Feb 1774: a Monday, Lavoisier 30 y 5 m 19 d")
check(wd(D(1774, 4, 14)) == "Thursday", "14 Apr 1774 a Thursday")
check(wd(D(1775, 3, 30)) == "Thursday" and wd(D(1775, 6, 30)) == "Friday", "30 Mar 1775 a Thursday; 30 June 1775 a Friday")
check((D(1772, 11, 1) - D(1766, 11, 13)).days == 2180, "13 Nov 1766 to 1 Nov 1772: 2180 days")
check((D(1774, 2, 14) - D(1766, 11, 13)).days == 2650 and age(D(1766, 11, 13), D(1774, 2, 14)) == (7, 3, 1),
      "13 Nov 1766 (last reading of Cavendish's paper) to 14 Feb 1774: 2650 days = 7 y 3 m 1 d")
check((D(1774, 2, 14) - D(1772, 11, 1)).days == 470, "1 Nov 1772 to 14 Feb 1774: 470 days")
check((D(1774, 4, 14) - D(1773, 12, 8)).days == 127, "8 Dec 1773 to 14 Apr 1774: 127 days")
check((D(1774, 2, 14) - D(1774, 1, 1)).days == 44, "1 Jan 1774 to 14 Feb 1774: 44 days")
print("2650 days from 13 Nov 1766 to 14 Feb 1774;", (D(1774, 2, 14) - D(1766, 11, 13)).days / 365.25, "years")

# ---------------------------------------------------------------- 2. Opuscules, Part 2 Ch. VI, Exp. IV (pp. 289-290, page image of p. 290 seen)
V_air, V_abs = F(75), F(15, 4)                       # "75 pouces cubiques" and "3 pouces cubiques 3/4"
check(V_abs / V_air == F(1, 20), "(5.70) 3 3/4 of 75 is 1/20: 'precisement d'un vingtieme'")
lead0 = 3 * GROS                                     # "trois gros de plomb"
lead1 = 3 * GROS + 1 + F(3, 4)                       # "pefer 3 gros 1 grain 3/4"
vap = F(3, 4)                                        # "3/4 de grain environ" yellow vapours on the walls
gain = lead1 - lead0 + vap
check(lead0 == 216 and lead1 - lead0 == F(7, 4) and gain == F(5, 2), "lead 216 grains; found 217 3/4; plus 3/4 for the vapours: gain 2 1/2 grains")
check(gain / V_abs == F(2, 3), "(5.71) 2 1/2 / 3 3/4 = 2/3 grain per pouce cube (exact)")
check(close(gain / lead0, 0.011574, 1e-6), "(5.72) lead: gain / 216 = 1.157 per cent")
# method (d): half a unit of the last printed fraction on each number: 1/4 grain on the gain, 1/8 pouce on the volume
a_, b_ = sp.symbols("a b", positive=True)
g_ = a_ / b_
check(sp.diff(g_, a_).subs({a_: 1, b_: 1}) > 0 and sp.diff(g_, b_).subs({a_: 1, b_: 1}) < 0, "g = a/b rises with a and falls with b, so its extreme values are at the corners")
lo = (gain - F(1, 4)) / (V_abs + F(1, 8))
hi = (gain + F(1, 4)) / (V_abs - F(1, 8))
check(close(lo, 0.5806, 1e-4) and close(hi, 0.7586, 1e-4), "(5.71) method (d): 0.581 to 0.759 grain per pouce cube")
check(lo < F(2, 3) < hi, "2/3 lies inside the interval")
# geometry of p. 290: rise 2 lignes 1/2, diameter 4 pouces 8/10 -- [assumption] 12 lignes to the pouce
vol_geo = math.pi * (4.8 / 2) ** 2 * (2.5 / 12)
check(close(vol_geo, 3.7699, 1e-3) and close(vol_geo - 3.75, 0.0199, 1e-3), "cylinder of diameter 4.8 and height 2.5/12 pouce: 3.770 pouce cubes, 0.020 above the printed 3 3/4 [assumption: 12 lignes to the pouce]")
# the weight of the absorbed air at 0,48 grain per pouce cube (Mem. 1774 p. 364, section 4 of ep54_numbers.py)
RHO = F(48, 100)
air_abs = V_abs * RHO
check(air_abs == F(9, 5) and gain / air_abs == F(25, 18) and close(F(25, 18), 1.3889, 1e-4),
      "3 3/4 pouces of air at 0,48 weigh 1.8 grains; the gain 2 1/2 is 25/18 = 1.389 times that weight [comparison by this book]")
check(F(2, 3) / RHO == F(25, 18), "2/3 grain per pouce against 0,48 grain per pouce: 25/18")
# tin, Exp. II (p. 285): 2 gros, gain about 1/8 grain
check(2 * GROS == 144 and close(F(1, 8) / 144, 0.000868, 1e-6), "tin: 2 gros = 144 grains; gain 1/8 grain = 0.087 per cent")
check(close((gain / lead0) / (F(1, 8) / 144), 13.33, 0.01), "lead's per cent gain is 13.3 times the tin's (Exp. IV against Exp. II) [comparison]")

# ---------------------------------------------------------------- 3. Rey 1630, in Gobet 1777 (open vessel): tin 2 livres 6 onces to 2 livres 13 onces
LIV = 16                                              # [assumption] 16 onces to the livre
m0 = 2 * LIV + 6
m1 = 2 * LIV + 13
check((m0, m1, m1 - m0) == (38, 45, 7) and F(7, 38) == F(7, 38) and close(F(7, 38), 0.18421, 1e-5),
      "(5.75) Rey: 2 liv. 6 on. = 38 onces; 2 liv. 13 on. = 45 onces; gain 7 onces = 0.1842 of the tin [assumption: 16 onces to the livre]")
check(close(F(7, 38) * 100, 18.42, 0.01), "Rey's gain 18.42 per cent")

# ---------------------------------------------------------------- 4. weight of the tin of 5.4 (pointer)
check(8 * ONCE == 4608, "(5.74) 8 onces of tin = 4608 grains [assumption: 576 grains to the once, see (5.103)]")

# ---------------------------------------------------------------- 5. Opuscules p. 57: the summary of Cavendish against Cavendish's own fractions (ep52 / units.py section 2)
check(close(F(5, 12), 0.41667, 1e-5) and close(F(7, 12), 0.58333, 1e-5), "Opuscules p. 57: 5/12 = 0.4167 and 7/12 = 0.5833")
cav_alkali, cav_sal = F("0.423"), F(1, 2) * (F("0.528") + F("0.538"))            # Cavendish 1766: crystals of fixed alkali; volatile (0.5276 computed; 528 and 538 printed, mean 0.533)
check(cav_sal == F("0.533"), "Cavendish's two printed values for sal ammoniac: 528 and 538, mean 0.533")
check(close(F(5, 12) / cav_alkali, 0.985, 0.001) and close(F(7, 12) / cav_sal, 1.0945, 0.001),
      "[comparison by this book] 5/12 is 0.985 of Cavendish's 0.423; 7/12 is 1.094 times his 0.533")

print("PASS ep53_numbers.py: %d checks" % N)
print("PASS")
