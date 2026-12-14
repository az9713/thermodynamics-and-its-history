"""Episode 21.5: Regnault's notices of 1840 and 1841, read against the letter of 12 March 1858.

Every printed number below was read on a page image of the Comptes rendus (archive.org items
comptesrendusheb10scie and comptesrendusheb12acad), except where the line says otherwise.
Run:  python -X utf8 code/ch21/ep215_regnault.py   (prints PASS at the end)
"""
import datetime as dt
from fractions import Fraction as Fr
from math import log

N = [0]


def chk(msg, cond):
    N[0] += 1
    if not cond:
        raise SystemExit("FAIL: " + msg)


def near(msg, value, expected, tol):
    N[0] += 1
    if abs(value - expected) > tol:
        raise SystemExit("FAIL: %s: %r against %r (tol %r)" % (msg, value, expected, tol))


D = dt.date
iv = lambda a, b: (b - a).days
WD = lambda d: d.strftime("%a")

# ---- §1 dates (New Style) -------------------------------------------------------------------
dp = D(1819, 4, 12)            # Dulong and Petit, chapter 12
sunto = D(1858, 3, 12)         # letter of Cannizzaro
n1_sean = D(1840, 4, 20)       # Comptes rendus 10, heading of the seance (OCR heading)
n1_head = D(1840, 4, 13)       # head of the Annales memoir (a search snippet, not opened)
n2_sean = D(1841, 1, 11)       # Comptes rendus 12, seance heading read as "A4 JANVIER 4844" (OCR)
prize_pub = D(1840, 7, 13)     # Comptes rendus 11 p. 65, "SEANCE PUBLIQUE DU LUNDI 13 JUILLET 1840" (OCR heading)
prize_t13 = D(1841, 12, 28)    # Comptes rendus 13 p. 1179, "SEANCE PUBLIQUE DU MARDI 28 DECEMBRE 4841" (OCR; year read 1841)
due = D(1841, 4, 1)            # memoirs due, Comptes rendus 11 p. 66
elect = D(1840, 7, 6)          # vote of Regnault, chapter 14 section 14.1

for d, w in ((dp, "Mon"), (sunto, "Fri"), (n1_sean, "Mon"), (n1_head, "Mon"), (n2_sean, "Mon"),
             (prize_pub, "Mon"), (prize_t13, "Tue"), (due, "Thu"), (elect, "Mon")):
    chk("weekday of %s is %s" % (d, w), WD(d) == w)
chk("14,214 days from 12 Apr 1819 to 12 Mar 1858", iv(dp, sunto) == 14214)
near("38.92 years", iv(dp, sunto) / 365.25, 38.92, 0.005)
chk("20 Apr 1840 to the letter: 6535", iv(n1_sean, sunto) == 6535)
chk("13 Apr 1840 to the letter: 6542", iv(n1_head, sunto) == 6542)
chk("11 Jan 1841 to the letter: 6269", iv(n2_sean, sunto) == 6269)
near("17.89 and 17.16 years", iv(n1_sean, sunto) / 365.25, 17.89, 0.005)
near("17.16 years", iv(n2_sean, sunto) / 365.25, 17.16, 0.005)
chk("20 Apr 1840 to 11 Jan 1841: 266", iv(n1_sean, n2_sean) == 266)
chk("13 Apr 1840 to 11 Jan 1841: 273", iv(n1_head, n2_sean) == 273)
chk("the two candidate dates are 7 days apart", iv(n1_head, n1_sean) == 7)
chk("6 Jul 1840 (vote) to 13 Jul 1840 (public seance with the prize text): 7", iv(elect, prize_pub) == 7)
chk("20 Apr 1840 to 13 Jul 1840: 84", iv(n1_sean, prize_pub) == 84)
chk("13 Jul 1840 to the date for the memoirs, 1 Apr 1841: 262", iv(prize_pub, due) == 262)
chk("11 Jan 1841 to 1 Apr 1841: 80", iv(n2_sean, due) == 80)
chk("1 Apr 1841 to 28 Dec 1841: 271", iv(due, prize_t13) == 271)
# The seances of Jan 1841 are Mondays 4, 11, 18, 25: the OCR "A4" is read 11 (4 is the first seance, No. 1).
chk("Mondays of Jan 1841 are 4, 11, 18, 25", [d for d in range(1, 32) if WD(D(1841, 1, d)) == "Mon"] == [4, 11, 18, 25])

# ---- §2 the scale, silver, the products of 1840 ---------------------------------------------
F = Fr(16, 100)                # this book's factor: oxygen 100 -> oxygen 16 (no print gives it)
chk("the factor is 0.16", F == Fr(4, 25) and float(F) == 0.16)
near("silver 1351 halved is 675.5", float(Fr(1351, 2)), 675.5, 1e-12)
near("675.5 x 0.16 = 108.08", float(Fr(1351, 2) * F), 108.08, 1e-9)
near("108.08 against the Sunto's 108: +0.074 per cent", (108.08 / 108 - 1) * 100, 0.0741, 0.0005)
lo, hi = Fr(38), Fr(42)        # products 38 to 42 (p. 659, read on the image)
near("38 x 0.16 = 6.08", float(lo * F), 6.08, 1e-9)
near("42 x 0.16 = 6.72", float(hi * F), 6.72, 1e-9)
near("ratio 42/38 = 1.1053", float(hi / lo), 1.1053, 0.00005)
wlo, whi = 200, 1400           # weights, p. 659
chk("weight ratio is 7", Fr(whi, wlo) == 7)

# the Sunto's 14 simple bodies (ep214_heats.py §4): lowest Cu = 63 x 0.09515, highest I = 127 x 0.05412
cu = Fr(63) * Fr("0.09515")
io = Fr(127) * Fr("0.05412")
chk("Cu product 5.99445 and I product 6.87324", cu == Fr("5.99445") and io == Fr("6.87324"))
near("Sunto simple bodies 5.99445 to 6.87324: ratio 1.1466", float(io / cu), 1.1466, 0.00005)
near("lower end of the Sunto's range against 6.08: -1.4 per cent", (float(cu) / 6.08 - 1) * 100, -1.4, 0.05)
near("upper end against 6.72: +2.3 per cent", (float(io) / 6.72 - 1) * 100, 2.3, 0.05)
# the other weights of the first notice (p. 662, read on the image): uranium 2711 to 677,84 "au quart"
near("uranium 2711 / 4 = 677.75; the print has 677,84 (machine text: 657,84)", 2711 / 4, 677.75, 1e-9)
near("677.84 against 2711/4: +0.013 per cent", (677.84 / 677.75 - 1) * 100, 0.0133, 0.0005)
near("uranium 2711 against the highest simple weight 1400: ratio 1.94 (print: 'deux fois plus grand')", 2711 / 1400, 1.94, 0.005)
near("bismuth 887 / 1330 = 0.667 (two thirds)", 887 / 1330, 2 / 3, 0.001)
chk("bismuth 1330 x 2/3 = 886.67 against the printed 887", abs(1330 * 2 / 3 - 887) < 0.34)
# carbon: the print doubles the weight; the three formulae CO2, CO3, CO4 are the old CO, C2O3, CO2 with the carbon count halved
old = {"oxide de carbone": (1, 1), "acide oxalique": (2, 3), "acide carbonique": (1, 2)}   # (C, O) in the older formulae
def double_carbon(c, o):
    """Premise: the weight of carbon is doubled, so the carbon count is halved. A half count is cleared by doubling the formula."""
    c2 = Fr(c, 2)
    k = 2 if c2.denominator == 2 else 1
    return (int(c2 * k), o * k)


chk("old CO -> CO2 (print: oxide de carbone CO2)", double_carbon(*old["oxide de carbone"]) == (1, 2))
chk("old C2O3 -> CO3 (print: acide oxalique CO3)", double_carbon(*old["acide oxalique"]) == (1, 3))
chk("old CO2 -> CO4 (print: acide carbonique CO4)", double_carbon(*old["acide carbonique"]) == (1, 4))
# the 13 products of 1819 (chapter 12, 12.183): factors 0.9799 and 1.0212 about the mean
near("1819: 1.0212 / 0.9799 = 1.0421", 1.0212 / 0.9799, 1.0421, 0.0002)

# ---- §3 Layer 2: how close to constant (exponent bound) -----------------------------------
# Premise P1: over the table the heat is c = A p^(-a), so the product p c = A p^(1-a).
# Premise P2: the products at the weights 200 and 1400 lie in [38, 42].  Then 7^|1-a| <= 42/38.
b = log(42 / 38) / log(7)
near("|1 - a| <= ln(42/38)/ln 7 = 0.0514", b, 0.0514, 0.00005)
chk("a = 0 (heat independent of weight) would give the product ratio 7, not 1.1053", Fr(7) > hi / lo)
# a = 0.9486 and a = 1.0514 reproduce the ends of the band
near("7^0.0514 is about 1.1053", 7 ** b, 42 / 38, 1e-9)

# ---- §4 the rows of the second memoir read on the images (p. 60, 61, 62) --------------------
# (name, mean c, weight (oxygen 100), printed product)
ROWS = {
    "NaCl": ("0.21401", "733.5", "156.97"), "KCl": ("0.17295", "932.5", "161.19"),
    "Hg2Cl2": ("0.05205", "2974.2", "154.80"), "Cu2Cl2": ("0.13827", "1234.0", "156.83"),
    "AgCl": ("0.09109", "1794.2", "163.42"), "BaCl2": ("0.08957", "1299.5", "116.44"),
    "KBr": ("0.11322", "1468.2", "166.21"), "AgBr": ("0.07391", "2330.0", "173.31"),
    "KI": ("0.08191", "2068.2", "169.38"), "NaI": ("0.08684", "1869.2", "162.30"),
    "AgI": ("0.06159", "2929.9", "180.45"),
}
exc = {}
for k, (c, w, pr) in ROWS.items():
    d = float(Fr(c) * Fr(w) - Fr(pr))
    if abs(d) > 0.09:
        exc[k] = d
chk("exactly two rows do not close to 0.09: Cu2Cl2 and AgBr", sorted(exc) == ["AgBr", "Cu2Cl2"])
near("Cu2Cl2: 1234.0 x 0.13827 = 170.62518, printed 156.83", float(Fr("0.13827") * Fr("1234.0")), 170.62518, 0.000005)
near("Cu2Cl2: the weight that closes the row is 1134.2", 156.83 / 0.13827, 1134.2, 0.05)
near("AgBr: 2330.0 x 0.07391 = 172.21, printed 173.31", float(Fr("0.07391") * Fr("2330.0")), 172.2103, 0.0005)
near("KCl: 932.5 x 0.17295 = 161.28, printed 161.19", float(Fr("0.17295") * Fr("932.5")), 161.2759, 0.0005)
mA = sum(Fr(x) for x in ("156.97", "161.19", "154.80", "156.83", "163.42")) / 5
near("mean of series A = 158.64 as printed", float(mA), 158.64, 0.005)
cu_rec = Fr("0.13827") * Fr("1234.0")
mA2 = (mA * 5 - Fr("156.83") + cu_rec) / 5
near("with weight x heat for Cu2Cl2 the mean of series A would be 161.40", float(mA2), 161.4, 0.005)
near("Cu2Cl2 recomputed per atom 170.625/4 = 42.66, 1.6 per cent above 42", float(cu_rec / 4), 42.656, 0.0005)
near("...1.6 per cent above 42", (float(cu_rec / 4) / 42 - 1) * 100, 1.56, 0.005)
near("series A as printed spans 154.80 to 163.42: ratio 1.0557", 163.42 / 154.80, 1.0557, 0.00005)
near("with 170.625: span 154.80 to 170.625, ratio 1.1022", float(cu_rec) / 154.80, 1.1022, 0.00005)
# p. 76: the oxides RO (71.9) and the sulfides R2O3 (169.7) against R2S3 (191): the print's "not above 1/9"
near("p. 76: (191 - 169.7)/191 = 0.1115, close to 1/9 = 0.1111", (191 - 169.7) / 191, 1 / 9, 0.0005)
near("p. 76: (191 - 169.7)/169.7 = 0.1255, close to 1/8", (191 - 169.7) / 169.7, 1 / 8, 0.001)

# series B, RCl2, p. 60 and p. 61 (IMG); the print excludes MnCl2 (112.51) from its mean
ROWS_B = {"BaCl2": ("0.08957", "1299.5", "116.44"), "SrCl2": ("0.11990", "989.9", "118.70"),
          "CaCl2": ("0.16420", "698.6", "114.72"), "MgCl2": ("0.19460", "601.0", "118.54"),
          "PbCl2": ("0.06641", "1737.1", "115.35"), "HgCl2": ("0.06889", "1708.4", "117.68"),
          "ZnCl2": ("0.13618", "845.8", "115.21"), "SnCl2": ("0.10161", "1177.9", "119.59")}
excB = [k for k, (c, w, pr) in ROWS_B.items() if abs(float(Fr(c) * Fr(w) - Fr(pr))) >= 0.5]
chk("series B: exactly one row (MgCl2) does not close to 0.5; the other seven close to 0.1", excB == ["MgCl2"] and
    all(abs(float(Fr(c) * Fr(w) - Fr(pr))) < 0.1 for k, (c, w, pr) in ROWS_B.items() if k != "MgCl2"))
near("SnCl2: 1177.9 x 0.10161 = 119.686, printed 119,59 (0.096 apart)", float(Fr("0.10161") * Fr("1177.9")), 119.6864, 0.00005)
near("MgCl2: 601.0 x 0.19460 = 116.95, printed 118,54", float(Fr("0.19460") * Fr("601.0")), 116.9546, 0.00005)
near("MgCl2: the difference is +1.59, 1.4 per cent of 116.95", 118.54 - 116.9546, 1.5854, 0.0001)
near("MgCl2: the weight that closes the row is 609.2", 118.54 / 0.19460, 609.15, 0.05)
near("the mean of the eight with 116.95 for MgCl2 would be 116.83", (936.23 - 118.54 + 116.9546) / 8, 116.83, 0.005)
mB = sum(Fr(v[2]) for v in ROWS_B.values()) / 8
near("mean of the eight chlorides RCl2 = 117.03 as printed", float(mB), 117.03, 0.005)
near("MnCl2 788.5 x 0.14255 = 112.40, printed 112.51 (excluded by the print)", 788.5 * 0.14255, 112.40, 0.005)
near("printed 117,00 of p. 77 is 0.03 below the 117,03 of p. 61", 117.03 - 117.00, 0.03, 1e-9)
near("series B spans 114.72 to 119.59: ratio 1.0425", 119.59 / 114.72, 1.0425, 0.00005)
near("series B spread about its mean: -2.0 and +2.2 per cent", (114.72 / 117.03 - 1) * 100, -1.97, 0.01)
near("...+2.2", (119.59 / 117.03 - 1) * 100, 2.19, 0.01)
# per-atom numbers of the bromides and iodides (printed products / 4): above 42 for AgBr, KI, AgI
near("AgBr 173.31/4 = 43.33", 173.31 / 4, 43.3275, 0.0005)
near("KI 169.38/4 = 42.35", 169.38 / 4, 42.345, 0.0005)
near("AgI 180.45/4 = 45.11", 180.45 / 4, 45.1125, 0.0005)
near("AgI per atom is 7.4 per cent above 42", (180.45 / 4 / 42 - 1) * 100, 7.41, 0.01)
# the print's own statements of the spread of the chlorides (p. 73): 155 to 163 for weights 733 to 2974; 115 to 119,5 for 601 to 1737
near("p. 73: weights 733 to 2974 are in the ratio 4.06", 2974.2 / 733.5, 4.0549, 0.0005)
near("p. 73: weights 601 to 1737 are in the ratio 2.89", 1737.1 / 601.0, 2.8903, 0.0005)

# ---- §5 Layer 2: what the heat says about the number of atoms -------------------------------
# P3: the weight of the unit (932.5 for the chloride of potassium) is fixed by analysis.
# P4: the heat per atom of a compound lies in the band 38 to 42 of the simple bodies.
# Then n = (p c)/Q lies in [pc/42, pc/38].
pcKCl = Fr("161.19")
nlo, nhi = pcKCl / hi, pcKCl / lo
near("KCl: n between 3.84 and 4.24", float(nlo), 3.8379, 0.0005)
near("KCl: n upper 4.24", float(nhi), 4.2418, 0.0005)
chk("n = 4 is inside, n = 3 and n = 5 outside", nlo <= 4 <= nhi and not (nlo <= 3 <= nhi) and not (nlo <= 5 <= nhi))
near("n = 3 needs a heat per atom of 53.73", float(pcKCl / 3), 53.73, 0.005)
near("53.73 is 27.9 per cent above 42", (float(pcKCl / 3) / 42 - 1) * 100, 27.93, 0.05)
# the wider band of the oxides (34 to 46): n = 3 is still out, since 161.19/46 = 3.50 > 3
chk("with 34 to 46, n = 3 is still out", pcKCl / 46 > 3)
near("161.19/46 = 3.504", float(pcKCl / 46), 3.5041, 0.0005)
# series A: n = 4 (R2Cl2); series B: n = 3 (RCl2), the 13 chlorides read on the images
A = ["156.97", "161.19", "154.80", "156.83", "163.42"]
B = ["116.44", "118.70", "114.72", "118.54", "115.35", "117.68", "115.21", "119.59"]
a4 = [float(Fr(x) / 4) for x in A]
a3 = [float(Fr(x) / 3) for x in A]
b3 = [float(Fr(x) / 3) for x in B]
near("series A per atom, n=4: lowest 38.70", min(a4), 38.70, 0.005)
near("series A per atom, n=4: highest 40.86", max(a4), 40.855, 0.005)
near("series B per atom, n=3: lowest 38.24", min(b3), 38.24, 0.005)
near("series B per atom, n=3: highest 39.86", max(b3), 39.863, 0.005)
chk("all 13 per-atom numbers are inside 38 to 42", all(38 <= x <= 42 for x in a4 + b3) and len(a4 + b3) == 13)
near("series A with n=3: lowest 51.60", min(a3), 51.60, 0.005)
near("series A with n=3: highest 54.47", max(a3), 54.473, 0.005)
chk("with n=3 all five of series A are outside the band, 23 to 30 per cent above 42",
    all(x > 42 for x in a3) and 22.8 < (min(a3) / 42 - 1) * 100 < 23.0 and 29.6 < (max(a3) / 42 - 1) * 100 < 29.8)
near("the mean 158.64 / 4 = 39.66", 158.64 / 4, 39.66, 0.005)
near("the mean 117.03 / 3 = 39.01", 117.03 / 3, 39.01, 0.005)
near("the printed text 117,00 / 3 = 39.00", 117.00 / 3, 39.00, 0.005)
# the doubling: (kp)c/(kn) = pc/n
for k in (2, 3, Fr(1, 2)):
    chk("per-atom heat is unchanged when p and n are multiplied by k = %s" % k,
        (Fr(k) * Fr("932.5") * Fr("0.17295")) / (Fr(k) * 4) == Fr("932.5") * Fr("0.17295") / 4)
# the Sunto's KCl: p = 74.5, n = 2; Regnault's unit 932.5 x 0.16 = 149.2 = twice 74.6
near("Sunto KCl per atom 74.5 x 0.17295 / 2 = 6.442", 74.5 * 0.17295 / 2, 6.4424, 0.0005)
near("Regnault KCl per atom 161.19/4 x 0.16 = 6.448", 161.19 / 4 * 0.16, 6.4476, 0.0005)
near("932.5 x 0.16 / 2 = 74.6", 932.5 * 0.16 / 2, 74.6, 1e-9)

# widest band of the per-atom numbers computed from printed class means and rows: 33.94 (R2O3) to 47.84 (SnCl4)
lo_w, hi_w = Fr("169.7") / 5, Fr("239.18") / 5
near("widest band lower end 33.94", float(lo_w), 33.94, 0.005)
near("widest band upper end 47.84", float(hi_w), 47.836, 0.005)
near("KCl: n between 3.37 and 4.75 over the widest band", float(pcKCl / hi_w), 3.3698, 0.0005)
near("KCl: upper 4.75", float(pcKCl / lo_w), 4.7494, 0.0005)
chk("only n = 4 is an integer in 3.37 to 4.75", [n for n in range(1, 10) if pcKCl / hi_w <= n <= pcKCl / lo_w] == [4])

# the weights of the atoms from the printed weights of the units (Layer 2; premise: the formulae of the headings, and that a unit's weight is the sum of its atoms)
hg = Fr("2974.2") - Fr("1708.4")             # Hg2Cl2 minus HgCl2 = one Hg atom
cl2 = Fr("1708.4") - hg                      # HgCl2 minus Hg = two Cl
chk("Hg 1265.8 and Cl2 442.6 from the two printed weights", hg == Fr("1265.8") and cl2 == Fr("442.6"))
k1, na1, ag1 = Fr("932.5") - cl2, Fr("733.5") - cl2, Fr("1794.2") - cl2
chk("K 489.9, Na 290.9, Ag 1351.6 as single atoms", (k1, na1, ag1) == (Fr("489.9"), Fr("290.9"), Fr("1351.6")))
near("Ag 1351.6 against the 1351 printed on p. 661: +0.044 per cent", float(ag1 / 1351 - 1) * 100, 0.0444, 0.0005)
br_k, br_ag = (Fr("1468.2") - k1) / 2, (Fr("2330.0") - ag1) / 2
i_k, i_na, i_ag = (Fr("2068.2") - k1) / 2, (Fr("1869.2") - na1) / 2, (Fr("2929.9") - ag1) / 2
near("Br from KBr 489.15 and from AgBr 489.2", float(br_k), 489.15, 1e-9)
near("Br from AgBr", float(br_ag), 489.2, 1e-9)
chk("I from KI, NaI and AgI is 789.15 in all three", i_k == i_na == i_ag == Fr("789.15"))
SC = {"K": (k1 / 2, 39), "Na": (na1 / 2, 23), "Ag": (ag1 / 2, 108), "Cl": (cl2 / 2, Fr("35.5")), "Br": (br_k, 80), "I": (i_k, 127)}
EXPECT = {"K": 39.192, "Na": 23.272, "Ag": 108.128, "Cl": 35.408, "Br": 78.264, "I": 126.264}
PCT = {"K": 0.49, "Na": 1.18, "Ag": 0.12, "Cl": -0.26, "Br": -2.17, "I": -0.58}
for el, (w, s) in SC.items():
    v = float(w * F)
    near("%s on the letter's scale: %.3f" % (el, EXPECT[el]), v, EXPECT[el], 0.0005)
    near("%s against the letter: %+.2f per cent" % (el, PCT[el]), (v / float(s) - 1) * 100, PCT[el], 0.006)
near("NaCl 156.97/40 = 3.92 and AgCl 163.42/40 = 4.09", 156.97 / 40, 3.924, 0.0005)
near("AgCl 163.42/40", 163.42 / 40, 4.0855, 0.0005)
near("33.94 is 10.7 per cent below 38", (33.94 / 38 - 1) * 100, -10.68, 0.01)
near("47.84 is 13.9 per cent above 42", (47.836 / 42 - 1) * 100, 13.90, 0.01)
chk("the four other rows of series A: n = 4 is the only whole number over 33.94 to 47.84",
    all([n for n in range(1, 10) if Fr(x) / hi_w <= n <= Fr(x) / lo_w] == [4] for x in ("156.97", "161.19", "154.80", "163.42")))
chk("recomputed Cu2Cl2 170.625: no whole number in 4.06 to 4.49 (band 38 to 42), and 4 and 5 in 3.57 to 5.03 (widest band)",
    [n for n in range(1, 10) if cu_rec / 42 <= n <= cu_rec / 38] == [] and
    [n for n in range(1, 10) if cu_rec / hi_w <= n <= cu_rec / lo_w] == [4, 5])
near("170.625/42 = 4.063", float(cu_rec / 42), 4.0625, 0.0005)
near("170.625/38 = 4.490", float(cu_rec / 38), 4.4901, 0.0005)
cu1 = (Fr("1234.0") - cl2) / 2
near("Cu from Cu2Cl2: 395.7, 63.31 on the letter's scale (the weight 1234,0 is consistent; the product is not)", float(cu1), 395.7, 1e-9)
near("Cu on the letter's scale 63.31", float(cu1 * F), 63.312, 0.0005)
near("p. 74: (74.5 - 71.9)/71.9 = 0.036", (74.5 - 71.9) / 71.9, 0.0362, 0.00005)

# class means whose numbers are read on page 76 and 77 (n = atoms in the formula)
CL = {"R2Cl2": ("158.6", 4), "R2Br2": ("169.76", 4), "R2I2": ("167.4", 4), "RCl2": ("117.00", 3),
      "RBr2": ("121.00", 3), "RI2": ("120.95", 3), "RO": ("71.9", 2), "RS": ("74.5", 2),
      "R2O3": ("169.7", 5), "R2S3": ("191", 5)}
per = {k: float(Fr(v) / n) for k, (v, n) in CL.items()}
near("R2Br2 per atom 42.44", per["R2Br2"], 42.44, 0.005)
near("(166.21 + 173.31)/2 = 169.76 as printed", (166.21 + 173.31) / 2, 169.76, 0.0051)
near("R2I2 per atom 41.85", per["R2I2"], 41.85, 0.005)
near("RBr2 per atom 40.33", per["RBr2"], 40.333, 0.005)
near("RI2 per atom 40.32", per["RI2"], 40.317, 0.005)
near("RO per atom 35.95", per["RO"], 35.95, 0.005)
near("RS per atom 37.25", per["RS"], 37.25, 0.005)
near("R2O3 per atom 33.94", per["R2O3"], 33.94, 0.005)
near("R2S3 per atom 38.2", per["R2S3"], 38.2, 0.005)
near("RO is 5.4 per cent below 38", (per["RO"] / 38 - 1) * 100, -5.4, 0.05)
near("R2O3 is 10.7 per cent below 38", (per["R2O3"] / 38 - 1) * 100, -10.7, 0.05)
near("R2Br2 is 1.0 per cent above 42", (per["R2Br2"] / 42 - 1) * 100, 1.05, 0.05)
# the volatile chlorides RCl4: 239.18 and 227.63, n = 5
near("SnCl4 per atom 47.84", 239.18 / 5, 47.836, 0.005)
near("TiCl4 per atom 45.53", 227.63 / 5, 45.526, 0.005)
near("239.1/227.6 = 1.0505 (printed: about 1/20)", 239.1 / 227.6, 1.0505, 0.0005)

# ---- §6 the six salts against the Sunto (p. 77 text and the rows of pp. 60 to 62) ----------
SU = {"KCl": ("74.5", "0.17295"), "AgCl": ("143.5", "0.09109"), "KBr": ("119", "0.11321"),
      "AgBr": ("188", "0.07391"), "KI": ("166", "0.08191"), "AgI": ("235", "0.06159")}
TX = {"KCl": "161.2", "AgCl": "163.4", "KBr": "166.2", "AgBr": "173.3", "KI": "169.4", "AgI": "180.4"}
EX = {"KCl": -0.09, "AgCl": -0.00, "KBr": 1.32, "AgBr": 0.22, "KI": 0.33, "AgI": 0.29}
for k in SU:
    p, c = Fr(SU[k][0]), Fr(SU[k][1])
    conv = 2 * p * c / F
    dif = float(conv / Fr(TX[k]) - 1) * 100
    near("six salts, %s: %+.2f per cent" % (k, EX[k]), dif, EX[k], 0.005)
    cr, wr, pr = Fr(ROWS[k][0]), Fr(ROWS[k][1]), Fr(ROWS[k][2])
    # identity: conv/P = (weight factor) x (heat factor) x (closure factor)
    wf = p / (wr * F / 2)
    cf = c / cr
    clo = wr * cr / pr
    chk("%s: identity of the three factors" % k, conv / pr == wf * cf * clo)
    if k != "KBr":
        chk("%s: the Sunto's heat equals Regnault's mean to five decimals" % k, c == cr)
# the heats of all 23 compounds of the letter (ep214_heats.py) against the mean heats of the notice (pp. 60 to 62, IMG)
LET = {"HgCl": "0.05205", "HgI": "0.03949", "HgCl2": "0.06889", "HgI2": "0.04197", "CuCl": "0.13827", "CuI": "0.06869",
       "KCl": "0.17295", "NaCl": "0.21401", "AgCl": "0.09109", "KBr": "0.11321", "NaBr": "0.13842", "AgBr": "0.07391",
       "KI": "0.08191", "NaI": "0.08684", "AgI": "0.06159", "ZnCl2": "0.13618", "SnCl2": "0.10161", "MnCl2": "0.14255",
       "PbCl2": "0.06641", "MgCl2": "0.1946", "CaCl2": "0.1642", "BaCl2": "0.08957", "PbI2": "0.04267"}
REG = {"HgCl": "0.05205", "HgI": "0.03949", "HgCl2": "0.06889", "HgI2": "0.04197", "CuCl": "0.13827", "CuI": "0.06869",
       "KCl": "0.17295", "NaCl": "0.21401", "AgCl": "0.09109", "KBr": "0.11322", "NaBr": "0.13842", "AgBr": "0.07391",
       "KI": "0.08191", "NaI": "0.08684", "AgI": "0.06159", "ZnCl2": "0.13618", "SnCl2": "0.10161", "MnCl2": "0.14255",
       "PbCl2": "0.06641", "MgCl2": "0.19460", "CaCl2": "0.16420", "BaCl2": "0.08957", "PbI2": "0.04267"}
chk("23 compounds in the letter's tables", len(LET) == 23 and set(LET) == set(REG))
diff_rows = [k for k in LET if Fr(LET[k]) != Fr(REG[k])]
chk("22 of 23 heats of the letter equal the notice's mean to the digits printed; only KBr differs, by 0.00001", diff_rows == ["KBr"]
    and Fr(REG["KBr"]) - Fr(LET["KBr"]) == Fr("0.00001"))
chk("KBr: the Sunto 0.11321 against Regnault 0.11322 (last digit)", Fr("0.11321") != Fr("0.11322"))
# the iodide class mean 167,45 is the mean of FIVE rows (p. 62): KI, NaI, Hg2I2, AgI, Cu2I2
near("R2I2 mean 167.45 = mean of five printed products 169.38, 162.30, 162.34, 180.45, 162.81", (169.38 + 162.30 + 162.34 + 180.45 + 162.81) / 5, 167.456, 0.0051)
near("RI2 mean 120.95 = mean of 122.54 and 119.36", (122.54 + 119.36) / 2, 120.95, 0.0051)
chk("KBr: the Sunto's printed product 13.47318 is 119 x 0.11322", Fr(119) * Fr("0.11322") == Fr("13.47318"))
chk("KBr: 119 x 0.11321 = 13.47199 (the product the Sunto's own heat gives)", Fr(119) * Fr("0.11321") == Fr("13.47199"))
wfac = {k: float(Fr(SU[k][0]) / (Fr(ROWS[k][1]) * F / 2)) for k in SU}
near("weight factor KBr 1.0131", wfac["KBr"], 1.0131, 0.00005)
near("weight factor AgBr 1.0086", wfac["AgBr"], 1.0086, 0.00005)
near("weight factor KI 1.0033", wfac["KI"], 1.0033, 0.00005)
near("weight factor AgI 1.0026", wfac["AgI"], 1.0026, 0.00005)
near("weight factor KCl 0.9987", wfac["KCl"], 0.9987, 0.00005)
near("weight factor AgCl 0.9997", wfac["AgCl"], 0.9997, 0.00005)
near("KBr: 1468.2 x 0.16 / 2 = 117.46 against the Sunto's 119", 1468.2 * 0.16 / 2, 117.456, 0.0005)
near("AgBr against the printed product 173.31: closure factor 0.9937", float(Fr("0.07391") * Fr("2330.0") / Fr("173.31")), 0.99366, 0.00005)
near("AgBr: the Sunto against weight x heat (172.21): +0.86 per cent",
     float(2 * Fr("188") * Fr("0.07391") / F / (Fr("0.07391") * Fr("2330.0")) - 1) * 100, 0.86, 0.005)
chk("the largest of the six is +1.32 per cent (KBr)", max(abs(v) for v in EX.values()) == 1.32)

print("PASS (%d checks)" % N[0])
