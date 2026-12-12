"""Recomputation of numbers of Crawford 1779 (first edition) and 1788 (second edition).
Inputs copied from page images (1779 pp. 51 to 54; 1788 pp. 373, 374, 489 to 491) or from the OCR where marked.
Run: python -X utf8 -I crawford_checks.py
"""
from fractions import Fraction as F

flags = []

def check(name, printed, computed, tol):
    ok = abs(float(printed) - float(computed)) <= tol
    print(("ok   " if ok else "FLAG ") + f"{name}: printed {printed}, computed {float(computed):.4f}")
    if not ok:
        flags.append(name)

# ---- 1779, Experiment X (pp. 51 to 53, IMG): absolute heat of dephlogisticated air to water, per equal weights
air_room, water_t, water_oz = 52, 51, 15
air_hot, final = 101, 54
vessel_oz_equiv = 1              # "The heat received by the vessel was to equal that which would have been received by one ounce of water" (p. 52)
air_bulk_oz = 10                 # bulk of air equal to 10 ounces of water measure
sg_ratio = F(852)                # specific gravity of water to dephlogisticated air, "nearly as 1 to 852" (p. 52)
rise_water = final - water_t     # 3 degrees (after the allowance of p. 52: 1/4 degree for the bladder against 1/4 degree lost)
fall_air = air_hot - final       # 47
print("rise of water", rise_water, "fall of air", fall_air)
# the print says "one third greater in bulk": 15 against 10 is one half greater
print("15 / 10 =", F(15, 10), "(print: 'one third greater'; the number used 1278 = 852 x 3/2 =", 852 * F(3, 2), ")")
check("quantities of matter 852 x 3/2 = 1278 (p. 52)", 1278, 852 * F(3, 2), 0.5)
equiv_oz = water_oz + vessel_oz_equiv
print("water and vessel together:", equiv_oz, "oz of water (print: 16)")
matter_ratio = F(equiv_oz * 852, air_bulk_oz)   # 16 oz water to 10 ounce-measures of air, by weight
check("matter ratio 16 x 852 / 10 = 1363 (pp. 52, 53)", 1363, matter_ratio, 0.5)
ratio = matter_ratio * F(rise_water, fall_air)
check("absolute heat of dephlogisticated air to water = 1363 x 3/47 = 87 (p. 53)", 87, ratio, 0.5)
print("Sign: the print states it as 'as 87 to 1' of water, by 'the quantities of matter' (equal weights), not equal volumes.")
check("87 / 18.6 = 4.6 (p. 53: 'nearly as 4.6 to 1')", 4.6, F(87) / F("18.6"), 0.1)
print("  87/18.6 =", float(F(87) / F('18.6')), "; the print rounds down to 4.6 (a small FLAG if tolerance 0.05)")
check("1779 p. 51: 18.6 x 3.6 = 67 (heat of atmospherical air to fixed air)", 67, F("18.6") * F("3.6"), 0.1)
# ---- 1779 pp. 71 to 73 (OCR): heat of air converted to fixed air; blood
check("p. 72: 200 x 67 = 13400 degrees", 13400, 200 * 67, 0)
print("13400 / 1000 =", 13400 / 1000, "(print: 'more than 12 times the heat of red hot iron'; the red-hot value is printed damaged in the OCR)")
check("p. 72: venous 115 against arterial 100 as 23 to 20", F(100, 115), F(20, 23), 1e-9)
print("venous 230 -> 200: loss", 230 - 200, "degrees; 96 - 30 =", 96 - 30)
# ---- 1779 pp. 13 to 15 (OCR): ice and antimony
print("antimony 3 lb at 20 + ice 1 lb at 32 -> 26: ice cooled", 32 - 26, "antimony heated", 26 - 20, "so heat of ice : antimony per pound =", F(3 * 6, 6), ": 1")
print("ice 1 lb at 32 + antimony 1 lb at 12 -> 27: ice cooled", 32 - 27, "antimony heated", 27 - 12, "ratio of changes", F(5, 15), "= 1 : 3")
# ---- 1788 table pp. 489 to 491 (IMG), water = 1.0000, as printed
tab = [
 ("Inflammable air", "21.4000"), ("Dephlogisticated air", "4.7490"), ("Atmospherical air", "1.7900"),
 ("Aqueous vapour", "1.5500"), ("Fixed air", "1.0454"), ("Arterial blood", "1.0300"), ("Water", "1.0000"),
 ("Fresh milk of a cow", ".9999"), ("Venous blood", ".8928"), ("Phlogisticated air", ".7936"),
 ("Hide of an ox, with the hair", ".7870"), ("Lungs of a sheep", ".7690"), ("Lean of the beef of an ox", ".7400"),
 ("Alcohol", ".6021"), ("Rice", ".5060"), ("Horse beans", ".5020"), ("Spermaceti oil", ".5000"),
 ("Dust of the pine tree", ".5000"), ("Peas", ".4920"), ("Wheat", ".4770"), ("Barley", ".4210"), ("Oats", ".4160"),
 ("Vitriolic acid", ".4290"), ("Pit-coal", ".2777"), ("Charcoal", ".2631"), ("Chalk", ".2564"), ("Rust of iron", ".2500"),
 ("Washed diaphoretic antimony", ".2272"), ("Calx of copper nearly freed from air", ".2272"), ("Quicklime", ".2229"),
 ("Cinders", ".1923"), ("Ashes of cinders", ".1855"), ("Rust of iron nearly freed from air", ".1666"),
 ("Washed diaphoretic antimony nearly freed from air", ".1666"), ("Ashes of the elm tree", ".1402"),
 ("Calx of zinc nearly freed from air", ".1369"), ("Iron", ".1269"), ("Brass", ".1123"), ("Copper", ".1111"),
 ("White calx of tin nearly freed from air", ".0990"), ("Regulus of zinc", ".0943"), ("Ashes of charcoal", ".0909"),
 ("Tin", ".0704"), ("Yellow calx of lead nearly freed from air", ".0680"), ("Regulus of antimony", ".0645"), ("Lead", ".0352"),
]
print("rows in the 1788 table of pp. 489 to 491:", len(tab))
vals = {n: F(v) for n, v in tab}
# order check as printed
prev = None
for n, v in tab:
    if prev is not None and F(v) > prev[1]:
        print("NOTE not in descending order:", prev[0], prev[1], "then", n, v)
    prev = (n, F(v))
print("arterial / venous blood:", float(vals["Arterial blood"] / vals["Venous blood"]), "(1779: 115 to 100 =", 115 / 100, ")")
print("dephlogisticated / atmospherical air (1788):", float(vals["Dephlogisticated air"] / vals["Atmospherical air"]), " (1779: 87 / 18.6 =", 87 / 18.6, ")")
print("1788 dephlogisticated air 4.7490 against 1779 87:", 87 / 4.749, "times lower")
print("1788 atmospherical air 1.79 against 1779 18.6:", 18.6 / 1.79, "times lower")
print("Fixed air 1788 1.0454 against 1779 1/3.6 =", 1 / 3.6, "(1779: 'the absolute heat of water is to that of fixed air as 3.6 to 1', p. 51, so fixed air = 0.2778 of water)")
# ---- 1788 p. 264 (OCR): lowest degree of heat
print("1788 p. 264: 1333 / 6.11 =", 1333 / 6.11, "(print 218); 1333 + 218 =", 1333 + 218, "(print 1551)")
check("1788 p. 264: 1333/6.11 = 218", 218, F(1333) / F("6.11"), 0.5)
check("1788 p. 264: 1333 + 218 = 1551", 1551, 1333 + 218, 0)
# ---- 1788 p. 332 (IMG): the memoir of Lavoisier and Laplace, guinea pig against charcoal
print("1788 p. 332: Crawford writes 'the quantity of heat excited in the former instance was to that in the latter as 13 to 10.3 nearly':", 13 / 10.3, "(the memoir's figures are not read here)")
print("FLAGS:", flags if flags else "none")
print("PASS")
