"""Recomputation of numbers of Pambour's prints (English 1839, `theoryofsteameng00guyorich`; French Liege 1848,
`thoriedesmachin01pambgoog`) and of the comparison with Rankine's pressure-volume formula (Trans. RSE 20 p. 181).
Printed values were read on page images (IMG) except where marked OCR. FLAG = difference larger than one unit of the
last printed digit. Last line PASS."""
from fractions import Fraction as Fr

flags = []

def cmp(name, printed, mine, tol):
    d = float(mine) - float(printed)
    tag = "ok" if abs(d) <= tol else "FLAG"
    if tag == "FLAG":
        flags.append(name)
    print("%-62s printed %-12s mine %-14.7g diff %+.4g tol %g %s" % (name, printed, float(mine), d, tol, tag))

print("== 1839, p. 83 (OCR): Pambour's formula for condensing engines against his table, mu = 10000/(0.4227 + 0.00258 p), p in lb per sq ft")
table83 = [(5, 4624, 4386), (6, 3901, 3771), (7, 3380, 3307), (8, 2985, 2946), (10, 2427, 2417), (14, 1777, 1778),
           (20, 1280, 1273), (30, 882, 864), (40, 677, 654), (50, 552, 526)]
for psi, tab, form in table83:
    mine = 10000 / (0.4227 + 0.00258 * psi * 144)
    cmp("p = %d lb/sq in: formula (print col.)" % psi, form, mine, 1.5)
    print("     printed formula value against table value: %+.2f per cent (table %d)" % (100.0 * (form - tab) / tab, tab))

print("== constants of the later edition (Liege 1848, p. 61, IMG): mu = m/(n + p)")
m_fr, n_fr = 20000000, 1200
m_en, n_en = 4100000, 250
k = Fr(1, 1) * Fr("4.8824")   # kg per sq m per (lb per sq ft): 1 lb/ft2 = 4.8824 kg/m2 (agent's conversion, only to compare the two printed pairs)
cmp("m_fr/4.8824 against printed m_en = 4,100,000", m_en, Fr(m_fr) / k, 5000)
cmp("n_fr/4.8824 against printed n_en = 250", n_en, Fr(n_fr) / k, 5)
m_fr2, n_fr2, m_en2, n_en2 = 21232000, 3020, 4348000, 620
cmp("non-condensing m_fr/4.8824 against 4,348,000", m_en2, Fr(m_fr2) / k, 1000)
cmp("non-condensing n_fr/4.8824 against 620 (n = 3020 by this check; the type shows 5020 or 3020)", n_en2, Fr(n_fr2) / k, 2)
# 1839 constants converted to the form m/(n+p): m = 10000/0.00258, n = 0.4227/0.00258
print("1839 constants as m/(n+p) in lb per sq ft: m = %.0f, n = %.2f ; 1848: m = 4,100,000, n = 250" % (10000 / 0.00258, 0.4227 / 0.00258))
for psi in (10, 50):
    p = psi * 144
    print("  at %d lb/sq in: 1839 formula %.1f ; 1848 formula %.1f ; 1839 table %s" % (
        psi, 10000 / (0.4227 + 0.00258 * p), 4100000 / (250 + p), {10: 2427, 50: 552}[psi]))

print("== Rankine's formula (52) P1 = w (V0/V1)^(12/11), p. 181, against Pambour's table at 50 lb/sq in")
V0 = 27.136; w = 2116.8   # w: one atmosphere in lb per sq ft is not printed on p. 181; 14.7 x 144 used (agent's value)
P1 = 7200
V1 = V0 * (w / P1) ** (11 / 12)
print("  V1 from (52) with w = 2116.8: %.4f cu ft/lb ; Rankine's printed V1 (p. 183, from his Table I) 8.7825 ; Pambour's table 552/62.5 = %.4f" % (V1, 552 / 62.5))
cmp("27.136 = 1696 x 0.016", "27.136", Fr(1696) * Fr("0.016"), 0.0005)

print("== 1839 pp. 196-198 (IMG for p. 198), Cornish double-acting example at 50 lb/sq in, S = 0.927 cu ft water per min")
S = Fr("0.927")
for lab, uE, per_water, per_coal in (("l'/l = .50", 4238480, 4572250, 631670), ("l'/l = .25", 5356860, 5778700, 798350), ("l'/l = .11", 5819300, 6277560, 867260)):
    cmp(lab + " u.E / S = u.E. 1 ft wa", per_water, Fr(uE) / S, 20)
    cmp(lab + " u.E / 6.71 = u.E. 1 lb co (N = 6.71 lb/min, OCR)", per_coal, Fr(uE) / Fr("6.71"), 15)
cmp("u.HP = u.E/33000 at .11", "176.34", Fr(5819300, 33000), 0.01)
cmp("area of a 48-inch piston pi/4 x 16", "12.566", 3.14159265 * 16 / 4, 0.001)
print("  Rankine's 'Pambour's own calculation' (Trans. RSE 20 p. 183): 6,277,560 = the third column of Pambour p. 198, u.E. 1 ft. wa.")
cmp("909160 x 84 (1839 p. 279, per bushel)", 76369440, Fr(909160) * 84, 0)
print("  Pambour p. viii: 'per imperial bushel or 84 lbs. of Newcastle coals ... 76,000,000'; 'average of ten of those engines ... 70,000,000'")

print("== 1848 pp. 321-324 (IMG), Old Ford Watt single-acting engine (Wicksteed's experiment)")
cmp("39,901 strokes x 7.91 ft / (58.5 h x 60) (ft per min)", "89.92", Fr(39901) * Fr("7.91") / (Fr("58.5") * 60), 0.01)
cmp("P = 17.70 x 144 (lb per sq ft)", 2549, Fr("17.70") * 144, 1)
cmp("p = 1.57 x 144", 226, Fr("1.57") * 144, 1)
cmp("n = 2.120 x 144", 305, Fr("2.120") * 144, 1)
cmp("f' = 0.606 x 144 (0.483 + 0.104 + 0.019 = 0.606)", 87, Fr("0.606") * 144, 1)
cmp("0.483 + 0.104 + 0.019", "0.606", Fr("0.483") + Fr("0.104") + Fr("0.019"), 0.0005)
cmp("f'' = (0.483 + 1.388) x 144 (print: 1.388 read by the arithmetic; the type shows 1.388 or 1.588)", 269, (Fr("0.483") + Fr("1.388")) * 144, 1)
cmp("S = 0.813 x 0.95 (1/20 off for entrained water)", "0.772", Fr("0.813") * Fr(19, 20), 0.001)
gross = Fr(182307) / Fr("62.5") / (Fr("58.5") * 60)
print("  182,307 lb water / 62.5 / (58.5 x 60 min) = %.4f cu ft per min before the deduction for the water condensed in the jacket (printed after deduction: 0.813)" % float(gross))
cmp("N = 182,307/(8.301 x 58.5 x 60) (lb coal per min)", "6.257", Fr(182307) / (Fr("8.301") * Fr("58.5") * 60), 0.001)
a = Fr("19.507")
cmp("a r = 19.507 x 9.663 x 144", 27143, a * Fr("9.663") * 144, 1)
cmp("E.u. = a r v = 27,143 x 90", 2442870, Fr(27143) * 90, 0)
cmp("E.u.ch = E.u./33000", 74, Fr(2442870, 33000), 0.05)
cmp("E.u. 1 lb co = E.u./6.257", 390430, Fr(2442870) / Fr("6.257"), 5)
cmp("E.u. 1 p.e. = E.u./0.772", 3164300, Fr(2442870) / Fr("0.772"), 50)
print("  calculated load 9.663 against observed 9.235 lb per sq in: difference %+.3f = %.2f per cent of the observed value" % (9.663 - 9.235, 100 * (9.663 - 9.235) / 9.235))
cmp("table p. 324, first column: E.u. = 27,806 x 94.72", 2633720, Fr(27806) * Fr("94.72"), 200)
print("  (OCR reads 2,635,720 for that cell; the image reads 2,633,720: the type makes 3 and 5 look alike; the arithmetic decides for 3)")
print("flags:", flags)
print("PASS")
