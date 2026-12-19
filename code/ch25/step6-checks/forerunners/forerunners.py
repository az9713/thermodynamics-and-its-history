"""Chapter 25, task forerunners: tables as printed, octave count, Meyer sums.
Run: python -X utf8 -I forerunners.py   (last line: PASS)
Numbers were copied from page images where the report says IMG (Newlands 1865-66, Odling pp.643-645, Meyer 1864 p.137,
Meyer 1870 table and In paragraph, Odling pairs of p.644). They come from OCR or a reprint where the report says OCR/REC
(Newlands 1863 and 1864, Odling p.646+, Meyer 1870 U and Ce figures, de Chancourtois counts partly).
FLAG = printed value differs from computed value (named, not corrected).
"""
from fractions import Fraction as F

flags = []
def flag(msg):
    flags.append(msg); print("FLAG", msg)

# ---------------------------------------------------------------- Newlands
# Each cell: (symbols, printed number). 8 columns x 7 rows, read per column, top to bottom.
N1866 = [  # Chemical News 13 p.113, issue 9 Mar 1866 (IMG)
 [(("H",),1),(("Li",),2),(("G",),3),(("Bo",),4),(("C",),5),(("N",),6),(("O",),7)],
 [(("F",),8),(("Na",),9),(("Mg",),10),(("Al",),11),(("Si",),12),(("P",),13),(("S",),14)],
 [(("Cl",),15),(("K",),16),(("Ca",),17),(("Cr",),19),(("Ti",),18),(("Mn",),20),(("Fe",),21)],
 [(("Co","Ni"),22),(("Cu",),23),(("Zn",),24),(("Y",),25),(("In",),26),(("As",),27),(("Se",),28)],
 [(("Br",),29),(("Rb",),30),(("Sr",),31),(("Ce","La"),33),(("Zr",),32),(("Di","Mo"),34),(("Ro","Ru"),35)],
 [(("Pd",),36),(("Ag",),37),(("Cd",),38),(("U",),40),(("Sn",),39),(("Sb",),41),(("Te",),43)],
 [(("I",),42),(("Cs",),44),(("Ba","V"),45),(("Ta",),46),(("W",),47),(("Nb",),48),(("Au",),49)],
 [(("Pt","Ir"),50),(("Os",),51),(("Hg",),52),(("Tl",),53),(("Pb",),54),(("Bi",),55),(("Th",),56)],
]
N1865 = [c[:] for c in N1866]  # Chemical News 12 p.83, 18 Aug 1865 (IMG): differs in col 4 and col 8
N1865[3] = [(("Co","Ni"),22),(("Cu",),23),(("Zn",),25),(("Y",),24),(("In",),26),(("As",),27),(("Se",),28)]
N1865[7] = [(("Pt","Ir"),50),(("Tl",),53),(("Pb",),54),(("Th",),56),(("Hg",),52),(("Bi",),55),(("Os",),51)]

def check_table(name, tab):
    nums = []
    for col in tab:
        assert len(col) == 7
        for sy, n in col: nums.append(n)
    assert sorted(set(nums)) == list(range(1, 57)), name
    nsym = sum(len(sy) for col in tab for sy, n in col)
    shared = sorted(n for col in tab for sy, n in col if len(sy) > 1)
    print(name, "cells", len(nums), "distinct numbers", len(set(nums)), "symbols", nsym, "shared-number cells", shared)
    return nsym, shared
ns66, sh66 = check_table("N1866", N1866)
ns65, sh65 = check_table("N1865", N1865)
assert (ns66, sh66) == (62, [22,33,34,35,45,50]) and (ns65, sh65) == (62, [22,33,34,35,45,50])

# rows in order, or the exception is named
def order_exceptions(tab):
    ex = []
    for c, col in enumerate(tab):
        for r, (sy, n) in enumerate(col):
            if n != 7*c + r + 1: ex.append(("/".join(sy), n, 7*c + r + 1))
    return ex
E66 = order_exceptions(N1866)
print("N1866 cells whose number differs from 7*col+row+1 (symbol, printed, expected):", E66)
NAMED66 = {("Cr",19,18),("Ti",18,19),("Ce/La",33,32),("Zr",32,33),("U",40,39),("Sn",39,40),("Te",43,42),("I",42,43)}
# Di&Mo 34 and Ro&Ru 35 match; Co&Ni 22 matches
assert set(E66) == NAMED66, set(E66) ^ NAMED66
E65 = order_exceptions(N1865)
print("N1865 exceptions:", E65)
# Newlands's own count: adjacent cells in one row = the pairs at distance 7 (two neighbouring octaves)
def pairs(tab):
    out = []
    for r in range(7):
        for c in range(7):
            a, b = tab[c][r], tab[c+1][r]
            out.append((a, b, b[1]-a[1]))
    return out
# Family test: the AGENT's own classification of 1866 chemical families (not from a print). Changing it changes the count.
FAMILY = {}
for fam, syms in {"alkali":"Li Na K Rb Cs","magnesium-zinc":"G Mg Ca Sr Ba Zn Cd","halogen":"F Cl Br I","chalcogen":"O S Se Te",
    "nitrogen":"N P As Sb Bi","carbon-titanium":"C Si Ti Zr Sn Pb","boron":"Bo Al In","iron":"Cr Mn Fe Co Ni",
    "platinum":"Ro Ru Pd Os Ir Pt","vanadium-tungsten":"V Nb Ta Mo W","coinage":"Cu Ag Au","rare-earth":"Y Ce La Di Th U"}.items():
    for sy in syms.split(): FAMILY[sy] = fam
def classify(a, b):
    fa = {FAMILY.get(s) for s in a[0]}; fb = {FAMILY.get(s) for s in b[0]}
    if None in fa or None in fb:
        return "no family (H, Tl or Hg is alone)"
    return "alike (same family)" if fa & fb else "not alike"
for nm, tab in (("N1866", N1866), ("N1865", N1865)):
    P = pairs(tab)
    assert len(P) == 49
    d7 = [p for p in P if p[2] == 7]
    print(nm, "pairs", len(P), "number difference exactly 7:", len(d7),
          "other differences:", sorted({p[2] for p in P if p[2] != 7}))
    cls = {}
    for a, b, d in P: cls.setdefault(classify(a, b), []).append(("/".join(a[0]), "/".join(b[0]), d))
    for k, v in cls.items():
        print("  ", k, len(v))
        if nm == "N1866": print("     ", v)
    if nm == "N1866":
        P66 = P; C66 = cls
# print's counts for the nitrogen group, 1865 text: N->P 7, P->As 14, As->Sb 14, Sb->Bi 14 elements "between"
nit = {s: n for col in N1865 for sy, n in col for s in sy}
for a, b, said in (("N","P",7),("P","As",14),("As","Sb",14),("Sb","Bi",14)):
    d = nit[b] - nit[a]
    print("nitrogen group", a, b, "number difference", d, "printed text says", said, "elements between;", "OK" if d == said else "FLAG")
    if d != said: flag(f"Newlands 1865 text: {a}-{b} said {said} elements between; table difference {d} (a difference of {d} has {d-1} between)")
# 'between N and P there are 7 elements' : table difference 7 means 6 elements strictly between. Named, not corrected:
print("N 6, P 13: elements strictly between =", 13-6-1)

# Newlands 1863 (CN 7 p.70, via 1884 reprint, OCR): old equivalents
E63 = dict(Li=F(7), Na=F(23), K=F(39), Rb=F(85), Cs=F(123), Tl=F(204), Ca=F(20), Sr=F("43.8"), Ba=F("68.5"), Mg=F(12), Cd=F(56), Zn=F("32.6"))
assert 1*E63["Li"] + 4*E63["K"] == 163           # printed: "I of lithium + 4 of potassium = 163"
print("1863: Li + 4K =", E63["Li"] + 4*E63["K"])
mean_ca_ba = (E63["Ca"] + E63["Ba"]) / 2
print("1863: mean of Ca and Ba =", float(mean_ca_ba), "printed Sr", float(E63["Sr"]))
if mean_ca_ba != E63["Sr"]: flag(f"Newlands 1863 (reprint 1884, OCR): Sr printed 43.8, mean of Ca 20 and Ba 68.5 is {float(mean_ca_ba)}")
mean_mg_cd = (E63["Mg"] + E63["Cd"]) / 2
print("1863: mean of Mg and Cd =", float(mean_mg_cd), "printed Zn", float(E63["Zn"]))
if mean_mg_cd != E63["Zn"]: flag(f"Newlands 1863 (reprint 1884, OCR): Zn printed 32.6, mean of Mg 12 and Cd 56 is {float(mean_mg_cd)}")
# 1864 'missing element 73' (1884 reprint, OCR): (Si 28 + Sn 118)/2 = 73 ; (28+73)/2 = 50.5, Ti = 50
assert (28 + 118) / 2 == 73 and (28 + 73) / 2 == F("50.5")
print("1864 (reprint): (28+118)/2 = 73 ; (28+73)/2 = 50.5")

# ---------------------------------------------------------------- Odling 1864 p.642-648 weights, as printed
OD = {"H":F(1),"L":F(7),"G":F(9),"B":F(11),"C":F(12),"N":F(14),"O":F(16),"F":F(19),"Na":F(23),"Mg":F(24),"Al":F("27.5"),"Si":F(28),
 "P":F(31),"S":F(32),"Cl":F("35.5"),"K":F(39),"Ca":F(40),"Ti":F(50),"Cr":F("52.5"),"Mn":F(55),"Fe":F(56),"Co":F(59),"Ni":F(59),
 "Cu":F("63.5"),"Zn":F(65),"As":F(75),"Se":F("79.5"),"Br":F(80),"Rb":F(85),"Sr":F("87.5"),"Zr":F("89.5"),"Ce":F(92),"Mo":F(96),
 "Ro":F(104),"Ru":F(104),"Pd":F("106.5"),"Ag":F(108),"Cd":F(112),"Sn":F(118),"U":F(120),"Sb":F(122),"I":F(127),"Te":F(129),
 "Cs":F(133),"Ba":F(137),"V":F(137),"Ta":F(138),"W":F(184),"Au":F("196.5"),"Pt":F(197),"Ir":F(197),"Os":F(199),"Hg":F(200),
 "Tl":F(203),"Pb":F(207),"Bi":F(210),"Th":F("231.5")}
# p.644 first table (IMG): (heavy, light, printed minuend, printed subtrahend, printed difference)
T1 = [("I","Cl","127","35.5","91.5"),("Au","Ag","296.5","108","88.5"),("Ag","Na","108","23","85"),("Cs","K","133","39","94"),
 ("Te","S","129","32","97"),("W","Mo","184","96","88"),("V","Cr","137","52.5","84.5"),("Hg","Cd","200","112","88"),
 ("Cd","Mg","112","24","88"),("Ba","Ca","137","40","97"),("Bi","Sb","210","122","88"),("Sb","P","122","31","91"),
 ("U","Al","120","27.5","92.5"),("Pb","Sn","207","118.5","88.5"),("Sn","Si","118.5","28","90.5"),("Ta","Ti","138","50","88"),
 ("Pt","Ro","197","104","93"),("Os","Pd","199","106.5","92.5")]
dif = []
for a_, b_, x, y, d in T1:
    comp = F(x) - F(y); dif.append(F(d))
    if comp != F(d): flag(f"Odling p.644 (IMG): {a_} - {b_}: {x} - {y} = {float(comp)}, printed {d}")
    if F(x) != OD[a_]: print("   note: printed minuend", a_, x, "differs from the p.643 table value", float(OD[a_]))
    if F(y) != OD[b_]: print("   note: printed subtrahend", b_, y, "differs from the p.643 table value", float(OD[b_]))
flag("Odling 1864: Sn is 118 in the p.643 table and 118.5 in the p.644 difference table (both IMG); Pb - Sn = 88.5 and Sn - Si = 90.5 use 118.5")
flag("Odling 1864 p.643 (IMG, full-size crop) prints 'Pt 106.5' in column 4 beside Ro and Ru; p.644 (IMG) has 'Os - Pd = 199 - 106.5'. Copied as printed.")
print("Odling p.644 first table: 18 rows; printed differences min", float(min(dif)), "max", float(max(dif)))
assert len(T1) == 18 and min(dif) == F("84.5") and max(dif) == 97   # text p.643: "ranging from 84.5 to 97"
# p.644 second table (IMG): minuend, subtrahend, difference printed, rounded difference printed
T2 = [("I","Br","127","80","47","48"),("Br","Cl","80","35.5","44.5","44"),("Cs","Rb","133","85","48","48"),("Rb","K","85","39","46","48"),
 ("Te","Se","129","80","49","48"),("Se","S","80","32","48","48"),("W","V","184","137","48","48"),("V","Mo","137","96","41","40"),
 ("Mo","Cr","96","52.5","43.5","44"),("Cd","Zn","112","65","47","48"),("Zn","Mg","65","24","41","40"),("Ba","Sr","137","87.5","49.5","48"),
 ("Sr","Ca","87.5","40","47.5","48"),("Sb","As","122","75","47","48"),("As","P","75","31","44","44"),("Ta","Zr","138","89.5","48.5","48"),
 ("Zr","Ti","89.5","50","39.5","40")]
for a_, b_, x, y, d, r in T2:
    comp = F(x) - F(y)
    if comp != F(d): flag(f"Odling p.644 (IMG): {a_} - {b_}: {x} - {y} = {float(comp)}, printed {d}")
print("Odling p.644 second table: 17 rows checked")
# Odling p.643 table (IMG), columns top to bottom, dittos omitted: columns 1-3 'perfect', 4 and 5 'very few and trivial' irregularities
C = [[("H",1),("L",7),("G",9),("B",11),("C",12),("N",14),("O",16),("F",19),("Na",23),("Mg",24)],
     [("Al",F("27.5")),("Si",28),("P",31),("S",32),("Cl",F("35.5")),("K",39),("Ca",40),("Ti",50),("Cr",F("52.5")),("Mn",55),("Fe",56),("Co",59),("Ni",59),("Cu",F("63.5"))],
     [("Zn",65),("As",75),("Se",F("79.5")),("Br",80),("Rb",85),("Sr",F("87.5")),("Zr",F("89.5")),("Ce",92),("Mo",96)],
     [("Ro",104),("Ru",104),("Pt(106.5)",F("106.5")),("Ag",108),("Cd",112),("U",120),("Sn",118),("Sb",122),("Te",129),("I",127),("Cs",133),("Ba",137),("Ta",138),("V",137),("W",184)],
     [("Pt",197),("Ir",197),("Os",199),("Au",F("196.5")),("Hg",200),("Tl",203),("Pb",207),("Bi",210),("Th",F("231.5"))]]
irr = [[C[k][i][0] for i in range(1, len(C[k])) if C[k][i][1] < C[k][i-1][1]] for k in range(5)]
print("Odling p.643 cells lower than the cell above:", irr)
assert irr[:3] == [[], [], []] and irr[3] == ["Sn","I","V"] and irr[4] == ["Au"]
# sixteens, p.645 table (IMG). Printed subtrahends: Se is 80 here (96 - 80 = 16); the p.643 table prints Se 79.5.
SUB = {"Se": F(80)}
for a, b, said in (("Cl","F","16.5"),("K","Na","16"),("Na","L","16"),("Mo","Se","16"),("S","O","16"),("Ca","Mg","16"),("Mg","G","15"),("P","N","17"),("Al","B","16.5"),("Si","C","16")):
    d = OD[a] - SUB.get(b, OD[b])
    assert d == F(said), (a, b, d)
    print("  16-step", a, b, float(d), "printed", said, "OK (p.645 IMG)")
print("  Mo - Se with the p.643 table value Se 79.5:", float(OD["Mo"] - OD["Se"]))
flag("Odling 1864: Se is 79.5 in the p.643 table and 80 in the p.644 and p.645 difference tables (IMG). With 79.5, Mo - Se = 16.5, not 16.")

# ---------------------------------------------------------------- Meyer 1864 p.137 (IMG)
M = {"Li":F("7.03"),"Be":F("9.3"),"C":F("12.0"),"N":F("14.04"),"O":F("16.00"),"Fl":F("19.0"),"Na":F("23.05"),"Mg":F("24.0"),
 "Si":F("28.5"),"P":F("31.0"),"S":F("32.07"),"Cl":F("35.46"),"K":F("39.13"),"Ca":F("40.0"),
 "As":F("75.0"),"Se":F("78.8"),"Br":F("79.97"),"Rb":F("85.4"),"Sr":F("87.6"),
 "Sn":F("117.6"),"Sb":F("120.6"),"Te":F("128.3"),"J":F("126.8"),"Cs":F("133.0"),"Ba":F("137.1"),"Tl":F("204"),"Pb":F("207.0"),"Bi":F("208.0")}
# (heavy, light, divisor, printed difference)
M_DIFF = [("Na","Li",1,"16.02"),("Mg","Be",1,"14.7"),("Si","C",1,"16.5"),("P","N",1,"16.96"),("S","O",1,"16.07"),
 ("Cl","Fl",1,"16.46"),("K","Na",1,"16.08"),("Ca","Mg",1,"16.0")]
M_DIFF += [("As","P",1,"44.0"),("Se","S",1,"46.7"),("Br","Cl",1,"44.51"),("Rb","K",1,"46.3"),("Sr","Ca",1,"47.6"),
           ("Sn","Si",2,"44.55"),   # 89.1 / 2, printed twice: 'Differenz = 89,1/2 = 44,55'
           ("Sb","As",1,"45.6"),("Te","Se",1,"49.5"),("J","Br",1,"46.8"),("Cs","Rb",1,"47.6"),("Ba","Sr",1,"49.5"),
           ("Pb","Sn",2,"44.7"),    # 89.4 = 2 x 44.7
           ("Bi","Sb",2,"43.7"),    # 87.4 = 2 x 43.7
           ("Tl","Cs",2,"35.5")]    # 71 = 2 x 35.5
for a, b, div, said in M_DIFF:
    d = (M[a] - M[b]) / div
    ok = abs(d - F(said)) <= F("0.05")
    print("Meyer 1864", a, "-", b, "/", div, "=", round(float(d), 3), "printed", said, "OK" if ok else "differs")
    if not ok: flag(f"Meyer 1864 p.137 (IMG): {a}-{b} computed {float(d):.3f}, printed {said}")
# whole differences printed in the table: 89.1, 89.4 = 2.44.7, 87.4 = 2.43.7, 71 = 2.35.5
assert M["Sn"] - M["Si"] == F("89.1") and M["Pb"] - M["Sn"] == F("89.4") and M["Bi"] - M["Sb"] == F("87.4") and M["Tl"] - M["Cs"] == 71
assert F("89.1")/2 == F("44.55") and 2*F("44.7") == F("89.4") and 2*F("43.7") == F("87.4") and 2*F("35.5") == 71

# agent's arithmetic, not a printed number: the empty 4-werthig place between Si and Sn (print gives no weight)
print("Meyer 1864: Si 28.5 + 44.55 =", float(M["Si"] + F("44.55")), "(not printed; the print leaves '-')")
# Meyer 1870 table (IMG K68 p.11): vertical columns I-IX, top to bottom; weights rise except where Meyer names the swaps
V = {"II":[("B","11.0"),("C","11.97"),("N","14.01"),("O","15.96"),("F","19.1"),("Na","22.99"),("Mg","23.9")],
     "III":[("Al","27.3"),("Si","28"),("P","30.9"),("S","31.98"),("Cl","35.38"),("K","39.04"),("Ca","39.9")],
     "IV":[("Ti","48"),("V","51.2"),("Cr","52.4"),("Mn","54.8"),("Fe","55.9"),("Ni","58.6"),("Cu","63.3"),("Zn","64.9")],
     "V":[("As","74.9"),("Se","78"),("Br","79.75"),("Rb","85.2"),("Sr","87.0")],
     "VI":[("Zr","89.7"),("Nb","93.7"),("Mo","95.6"),("Ru","103.5"),("Rh","104.1"),("Pd","106.2"),("Ag","107.66"),("Cd","111.6")],
     "VII":[("In","113.4"),("Sn","117.8"),("Sb","122.1"),("Te","128"),("J","126.5"),("Cs","132.7"),("Ba","136.8")],
     "VIII":[("Ta","182.2"),("W","183.5"),("Os","198.6"),("Ir","196.7"),("Pt","196.7"),("Au","196.2"),("Hg","199.8")],
     "IX":[("Tl","202.7"),("Pb","206.4"),("Bi","207.5")]}
down = [(c, v[i][0]) for c, v in V.items() for i in range(1, len(v)) if F(v[i][1]) < F(v[i-1][1])]
print("Meyer 1870 cells lower than the cell above:", down)
# Meyer's text (p.12): 'das Tellur vor das Jod, das Osmium vor das Iridium und Platin und diese vor das Gold'
assert down == [("VII","J"),("VIII","Ir"),("VIII","Au")], down

# ---------------------------------------------------------------- Meyer 1870, K68 pp.15-17 (In: IMG, U and Ce: OCR)
print("Meyer 1870 atomic volumes (weight / density):")
IN_EQ, IN_D = F("37.8"), F("7.42")
assert 3*IN_EQ == F("113.4")                 # printed: In = 3 x 37,8 = 113,4
vols = [("In (equivalent 37.8)", IN_EQ, IN_D, "5.1", "IMG"),
        ("In (75.6, divalent)", 2*IN_EQ, IN_D, "10.2", "IMG"),
        ("In (113.4)", 3*IN_EQ, IN_D, "15.3", "IMG"),
        ("U (180)", F(180), F("18.4"), "9.8", "OCR value 9,8; density 18,4 IMG")]
for nm, w, d, said, lab in vols:
    v = w / d
    ok = round(float(v), 1) == float(said)
    print("  ", nm, "=", round(float(v), 4), "printed", said, lab, "OK" if ok else "differs")
    if not ok: flag(f"Meyer 1870 {nm}: computed {float(v):.3f}, printed {said}")
# Ce: density not printed in the text read; the two printed volumes imply one density
lo = max(F(46)/F("8.45"), F(92)/F("16.75")); hi = min(F(46)/F("8.35"), F(92)/F("16.65"))
print("   Ce 46 -> 8.4 and Ce 92 -> 16.7 (OCR): density range that gives both:", round(float(lo),3), "to", round(float(hi),3))
assert lo < hi
# Meyer 1870 periods: 16, about 46, 88 to 92 (text p.13, OCR); Mendeleev table differences in K68 p.11 (IMG)
print("Meyer 1870 table K68 p.11 (IMG): Na - Li =", float(F("22.99") - F("7.01")), "; K - Na =", float(F("39.04") - F("22.99")),
      "; Rb - K =", float(F("85.2") - F("39.04")), "; Cs - Rb =", float(F("132.7") - F("85.2")), "; Tl - Cs =", float(F("202.7") - F("132.7")))
assert F("22.99") - F("7.01") == F("15.98") and F("39.04") - F("22.99") == F("16.05")
# Meyer 1870 table K68 p.11 (IMG): last difference "VI zu VIII, von VII zu IX = 88 bis 92" -- recompute the pairs
T = {"Ta":F("182.2"),"Nb":F("93.7"),"W":F("183.5"),"Mo":F("95.6"),"Pt":F("196.7"),"Pd":F("106.2"),"Ir":F("196.7"),"Rh":F("104.1"),
     "Os":F("198.6"),"Ru":F("103.5"),"Au":F("196.2"),"Ag":F("107.66"),"Hg":F("199.8"),"Cd":F("111.6"),
     "Tl":F("202.7"),"In":F("113.4"),"Pb":F("206.4"),"Sn":F("117.8"),"Bi":F("207.5"),"Sb":F("122.1")}
for a, b in (("Ta","Nb"),("W","Mo"),("Pt","Pd"),("Ir","Rh"),("Os","Ru"),("Au","Ag"),("Hg","Cd"),("Tl","In"),("Pb","Sn"),("Bi","Sb")):
    d = T[a] - T[b]; print("   Meyer 1870 VI-VIII / VII-IX:", a, "-", b, "=", float(d))
    if not (88 <= d <= 92): flag(f"Meyer 1870 K68 p.11 (IMG): {a} - {b} = {float(d)}, outside the printed range 88 to 92")

# ---------------------------------------------------------------- de Chancourtois 1862 (counts, no weights printed in pp.757-761)
HALVED = ["hydrogen","nitrogen","fluorine","chlorine","bromine","iodine","phosphorus","arsenic","potassium","sodium","silver"]
assert len(HALVED) == 11                   # p.757-758 (IMG): 'hydrogène, azote, fluor, chlore, brome, iode, phosphore, arsenic, potassium, sodium et argent'
assert F(1, 16) * 16 == 1                  # 1/16 of the spire (7 Apr, p.758 IMG); 16 equal parts of the base (5 May, p.967 IMG)
print("de Chancourtois: halved elements", len(HALVED), "; 1/16 spire in 7 Apr print; '16 parties egales' in 5 May print")

print("FLAGS:", len(flags))
print("PASS")
