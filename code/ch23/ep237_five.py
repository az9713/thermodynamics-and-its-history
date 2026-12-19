# ponytail: numbers of episode 23.7 (the printed values of the number of molecules per volume, 1865 to 1873). Run from the book root: python -X utf8 code/ch23/ep237_five.py ; prints PASS.
import math
from datetime import date

def near(a, b, rel): return abs(a - b) <= rel * abs(b)

# dates and weekdays of the five prints
D = {"abstract": date(1865, 10, 12), "stoney": date(1868, 7, 14), "thomson": date(1870, 3, 31),
     "maxwell_paper": date(1873, 8, 14), "maxwell_lecture": date(1873, 9, 25)}
assert [D[k].weekday() for k in D] == [3, 1, 3, 3, 3]                 # Thu Tue Thu Thu Thu
gap = lambda a, b: (D[b] - D[a]).days
assert gap("abstract", "stoney") == 1006 and gap("stoney", "thomson") == 625
assert gap("thomson", "maxwell_paper") == 1232 and gap("abstract", "maxwell_paper") == 2863
assert gap("maxwell_paper", "maxwell_lecture") == 42

# the printed values, per cm3
n_abs = 866e12 * 1e3            # 866 Billionen per mm3 (long scale: Billion = 1e12) -> 8.66e17 per cm3
n_st = 1e18 * 1e3               # "not fewer than something like a unit-eighteen" per mm3 -> 1e21 per cm3
n_th = 6e21                     # "not ... greater than" 6e21 per cm3 (gas)
n_mx = 19e18                    # "19 x 10^18" (paper) and "about nineteen million million million" (lecture)
n_hb = 21e18                    # Handbuch der Physik 1896: "etwa N = 21 Trillionen" (Trillion = 1e18); OCR of a search result
n0 = 101325 / (1.380649e-23 * 273.15) * 1e-6                          # modern, per cm3
assert near(n0, 2.68678e19, 1e-5)
assert near(n_abs, 8.66e17, 1e-12) and near(n_st, 1e21, 1e-12)

# (23.362) ratios between the printed numbers
r = {"st/abs": n_st / n_abs, "mx/abs": n_mx / n_abs, "st/mx": n_st / n_mx, "th/mx": n_th / n_mx,
     "th/st": n_th / n_st, "th/abs": n_th / n_abs}
assert near(r["st/abs"], 1155, 2e-3) and near(r["mx/abs"], 21.94, 2e-3) and near(r["st/mx"], 52.63, 2e-3)
assert near(r["th/mx"], 315.8, 2e-3) and near(r["th/st"], 6.0, 1e-12) and near(r["th/abs"], 6928, 2e-3)
# the abstract's own liquid number: 1 Trillion per mm3 = 1e21 per cm3 = Stoney's number for a gas
assert near(1e18 * 1e3, n_st, 1e-12)

# (23.363) modern value against each
assert near(n0 / n_abs, 31.03, 2e-3) and near(n0 / n_mx, 1.414, 2e-3) and near(n_st / n0, 37.22, 2e-3) and near(n_th / n0, 223.3, 2e-3)
assert near(n_abs / n0, 0.0322, 5e-3) and near(n_mx / n0, 0.707, 2e-3) and near(n_st / n0, 37.2, 5e-3)
assert n_abs < n_mx < n0 < n_st < n_th
# order of the numbers by size is not the order of the dates
order_dates = ["abstract", "stoney", "thomson", "maxwell_paper"]
vals = {"abstract": n_abs, "stoney": n_st, "thomson": n_th, "maxwell_paper": n_mx}
assert sorted(vals, key=vals.get) == ["abstract", "maxwell_paper", "stoney", "thomson"]

# (23.364) Handbuch 1896 against the others (OCR; flagged)
assert near(n_hb / n_abs, 24.2, 5e-3) and near(n_hb / n_mx, 1.105, 5e-3) and near(n0 / n_hb, 1.279, 5e-3)
# the Britannica mass of 1875: N from 5e-24 g and the density of hydrogen of p. 438 of the lecture
rho_H = 0.00008954
n_br = rho_H / 5e-24
assert near(n_br, 1.79e19, 5e-3) and near(n_br / n_mx, 0.942, 5e-3)
# Maxwell's own table of 25 Sept 1873 contains 6.9e18 (episode 23.6); the printed text 19e18
n_tab = 6.88e18
assert near(n_mx / n_tab, 2.76, 5e-3) and near(n0 / n_tab, 3.90, 5e-3)

# the number per volume cannot be below the abstract's or above Thomson's bound if the bound is a bound
assert n_abs < n_th and n_mx < n_th

# (23.365) the five condensation numbers of Loschmidt p. 400 and the ratios used in 23.1 are not repeated here;
# the one number of that table that enters the 1/1155: 1/(770 x 1.5)
assert 770 * 1.5 == 1155

print("PASS")
