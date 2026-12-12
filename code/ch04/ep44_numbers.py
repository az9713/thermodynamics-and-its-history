# code/ch04/ep44_numbers.py -- every printed number of episode 4.4 (Birmingham, 1774 to 1777: the Act, the partnership, the measure of a saving).
# Run from ROOT:  python -X utf8 code/ch04/ep44_numbers.py      (prints PASS at the end)
# Data are typed inline from: Smeaton, Reports (1812) vol. 2 pp. 77 to 78 (page images read in this stage); Muirhead 1858 pp. 258, and
# Muirhead 1854 vol. 2 letters 140, 141, 142, 170 (pp. 81, 111, 112, page images read in this stage); Robison 1822 vol. II pp. 144 to 145 (IMG);
# Farey 1827 pp. 174 to 182, 336 to 339 (OCR); EVIDENCE.md REPORT 9.2, 9.3, 9.4. It does not import units.py.
# Modern or book-adopted values are labelled [assumption]: water 62.5 lb/ft^3, bushel of coal 84 lb (Farey), chaldron 36 bushels (Smeaton's own pp. 77 to 78, and Farey's note).
import datetime
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def ymd(a, b):
    y, m, d = b.year - a.year, b.month - a.month, b.day - a.day
    if d < 0:
        m -= 1
        d += (b.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return (y, m, d)


D = datetime.date
RHO_W = F(125, 2)      # [assumption] lb per cubic foot
BUSHEL_LB = 84         # [assumption] Farey 1827
CHALDRON_BU = 36       # Smeaton's own pp. 77 to 78: 6 chaldrons = 216 bushels, 7 = 252 (image); also Farey's note
CWT = 112
HP = 33000             # ft lb per minute, defined in section 4.7

# ------------------------------------------------------------------------------------------------
section("A. Dates, weekdays and spans of 1775 to 1776 (all after 1752: New Style)")
d_140, d_141, d_142 = D(1775, 1, 31), D(1775, 2, 2), D(1775, 2, 25)
d_bill, d_act = D(1775, 2, 22), D(1775, 5, 8)
d_art = D(1775, 6, 1)
d_art_end = D(1775 + 25, 6, 1)
d_ch = D(1775, 2, 14)     # Smeaton's estimate, Austhorpe
d_boswell = D(1776, 3, 22)
d_redruth = D(1778, 12, 12)
d_sm_est = d_ch
for nm, d, wd in (("letter 140", d_140, "Tuesday"), ("letter 141", d_141, "Thursday"), ("Small's death, letter 142", d_142, "Saturday"),
                  ("Bill before Parliament", d_bill, "Wednesday"), ("8 May", d_act, "Monday"), ("articles", d_art, "Thursday"),
                  ("end of articles", d_art_end, "Sunday"), ("Smeaton's estimate", d_ch, "Tuesday"), ("Boswell", d_boswell, "Friday"),
                  ("Redruth letter", d_redruth, "Saturday")):
    check(d.strftime("%A") == wd, "A1: %s %s is a %s" % (nm, d, wd))
check((d_act - d_bill).days == 75, "A2: 22 Feb. to 8 May 1775: 75 days")
check((d_bill - d_ch).days == 8, "A2b: Smeaton's estimate of 14 Feb. 1775 is 8 days before the Bill was before Parliament (22 Feb.)")
check((d_ch - D(1775, 1, 1)).days + 1 == 45, "A3: 14 Feb. 1775 is day 45 of the year")
check((d_142 - d_ch).days == 11 and (d_art - d_142).days == 96, "A4: Smeaton's estimate to Small's death 11 days; Small's death to the articles 96 days")
check((d_art_end - d_art).days == 9131 and d_art_end == D(1800, 6, 1), "A5: 1 June 1775 + 25 years = 1 June 1800; 9131 days")
check(ymd(D(1728, 9, 3), D(1775, 6, 1)) == (46, 8, 29), "A6: Boulton at 1 June 1775 (born 3 Sept. 1728): 46 y 8 m 29 d")
check(ymd(D(1736, 1, 19), D(1775, 6, 1)) == (39, 4, 13), "A7: Watt at 1 June 1775 (born 19 Jan. 1736): 39 y 4 m 13 d")
check(ymd(D(1728, 9, 3), D(1809, 8, 17)) == (80, 11, 14), "A8: Boulton at 17 Aug. 1809: 80 y 11 m 14 d (Smiles prints 'eighty-one')")
check(D(1724, 5, 28) + datetime.timedelta(days=11) == D(1724, 6, 8) and ymd(D(1724, 6, 8), D(1792, 10, 28)) == (68, 4, 20), "A9: Smeaton, born 28 May 1724 Old Style = 8 June New Style; at 28 Oct. 1792: 68 y 4 m 20 d")
check(ymd(D(1724, 6, 8), D(1775, 2, 14)) == (50, 8, 6), "A10: Smeaton at 14 Feb. 1775: 50 y 8 m 6 d")
check(ymd(D(1736, 1, 19), d_redruth)[0] == 42, "A11: Watt at 12 Dec. 1778: 42 years")
# regnal year of George III begins on 25 October (accession 25 Oct. 1760)
def regnal(d):
    y = d.year - 1760 + (1 if (d.month, d.day) >= (10, 25) else 0)
    return y
check(regnal(d_act) == 15 and regnal(D(1774, 10, 25)) == 15 and regnal(D(1774, 10, 24)) == 14 and regnal(D(1775, 10, 24)) == 15 and regnal(D(1775, 10, 25)) == 16, "A12: the 15th regnal year runs 25 Oct. 1774 to 24 Oct. 1775; the Act (on or before 8 May 1775) is 15 Geo. III")
check((d_act - D(1769, 1, 5)).days == 2314, "A14: 5 Jan. 1769 to 8 May 1775: 2314 days")
check(D(1769 + 14, 1, 5) == D(1783, 1, 5) and (D(1783, 1, 5) - d_act).days == 2799, "A15: the 14 years of 1769 end on 5 Jan. 1783, 2799 days after 8 May 1775; 25 years from the Act end in 1800")
check((d_art_end - D(1800, 5, 8)).days == 24 and D(1775 + 25, 5, 8) == D(1800, 5, 8), "A15b: if the Act passed on 8 May 1775 (the latest day) its 25 years end on 8 May 1800, 24 days before the articles end on 1 June 1800")
check(ymd(D(1775, 1, 31), D(1783, 1, 5)) == (7, 11, 5), "A11b: from 31 Jan. 1775 to 5 Jan. 1783: 7 y 11 m 5 d (Watt wrote 'eight years still to run')")
check(F(d_art_end.year - 1783) == 17, "A16: the 25 years of the Act outlast the 14 of the patent by 17 years")
print("A: Redruth letter weekday", d_redruth.strftime("%A"), "; Boswell", d_boswell.strftime("%A"))

# ------------------------------------------------------------------------------------------------
section("B. Smeaton's estimate of 14 Feb. 1775 for Chacewater (Reports vol. 2 pp. 77 to 78, IMG); [second-hand figure]")
# page 77: new engine expected 9 strokes a minute, 880 hogsheads (wine measure) an hour, 13 bushels an hour; old engines eleven chaldrons in 24 h.
old_h = F(11 * CHALDRON_BU, 24)
check(old_h == F(33, 2) and 11 * CHALDRON_BU == 396, "B1: eleven chaldrons = 396 bushels in 24 hours = 16 1/2 bushels an hour [Smeaton's own page gives the chaldron: 'six London chaldrons per day, or 216 bushels']")
check(6 * CHALDRON_BU == 216, "B2: six chaldrons = 216 bushels (printed 216 on p. 77)")
# page 78: smaller bore 17 1/2 in, 6 ft stroke, 10 strokes a minute gives 710 hogsheads an hour; the new engine 880: less by 170
check(880 - 710 == 170 and 880 - 798 == 82, "B3: 880 - 710 = 170 and 880 - 798 = 82 hogsheads an hour (printed 'by 170' and 'eighty-two')")
h_new = F(24 * 710, 880)
check(close(float(h_new), 19.3636, 0.0001) and (int(h_new), round(float((h_new - int(h_new)) * 60))) == (19, 22), "B4: 24 x 710 / 880 = 19.36 hours = 19 h 22 min (printed 'about nineteen hours twenty-two minutes')")
h_big = F(24 * 798, 880)
check(close(float(h_big), 21.7636, 0.0001) and abs(float(h_big) - (21 + F(48, 60))) < 0.04, "B5: 24 x 798 / 880 = 21.76 h = 21 h 46 min; Smeaton prints 21 h 48 min (2 minutes more)")
check(close(F(710, 880), 0.8068, 0.0001) and abs(float(F(710, 880)) - 0.8) < 0.01, "B6: 710/880 = 0.807, 'four to five nearly'")
per_day = 13 * (F(19) + F(22, 60))
check(close(float(per_day), 251.77, 0.01) and 7 * CHALDRON_BU == 252, "B7: 13 bushels an hour for 19 h 22 min = 251.8 bushels, printed 'only 252 bushels, equal to seven chaldrons'")
check(F(252, 24) == F(21, 2), "B8: 252/24 = 10 1/2 bushels an hour (printed '10 1/2')")
check(close(F(252 * 9, 10), 226.8, 0.001) and 6 * CHALDRON_BU + 11 == 227, "B9: 252 x 9/10 = 226.8; printed '227, equal to six chaldrons eleven bushels'")
check(close(F(227, 24), 9.4583, 0.0001), "B10: 227/24 = 9.458 bushels an hour (printed '9 1/2')")
r_ch = F(33, 2) / F(19, 2)
check(close(r_ch, 1.7368, 0.0001) and abs(float(r_ch) - 1.75) < 0.02, "B11 (4.91): 16 1/2 : 9 1/2 = 1.737; Smeaton 'nearly as seven to four' = 1.75")
r_exact = F(33, 2) / F(227, 24)
check(close(r_exact, 1.7445, 0.0001), "B12: 16 1/2 against the unrounded 227/24: 1.7445")
sav = 1 - F(19, 2) / F(33, 2)
check(close(sav, 0.4242, 0.0001), "B13 (4.92): 1 - 9.5/16.5 = 0.424 of the fuel [comparison by this book]")
check(close(1 - F(227, 24) / F(33, 2), 0.4267, 0.0001), "B14: with 227/24 the saving is 0.427")
check(close(F(1, 1) - F(4, 7), 0.4286, 0.0001) and close(1 - F(4, 7), sav, 0.005), "B15: 'as seven to four' gives a saving of 3/7 = 0.429")
check(F(13) / F(33, 2) == F(26, 33) and close(F(26, 33), 0.7879, 0.0001), "B16: 13 bushels an hour (full load, winter rate) against 16 1/2 is 0.788; the 9 1/2 follows from the mean of the year")
# SymPy: the 9.5 as a function of the winter figure: 13 x (19 h 22 min / 24 h) x (9/10)
x = sp.Rational(13) * (sp.Rational(19) + sp.Rational(22, 60)) / 24 * sp.Rational(9, 10)
check(close(x, 9.4413, 0.0001) and abs(float(x) - 9.5) < 0.06, "B17 (SymPy): 13 x (19 h 22 min / 24 h) x 9/10 = %.3f, within 0.06 of the printed 9 1/2" % float(x))

# ------------------------------------------------------------------------------------------------
section("C. Watt to Black, 12 Dec. 1778 (letter 170, p. 111 to 112, IMG); [second-hand figure]")
check(close(F(128, 24), 5.3333, 0.0001), "C1 (4.93): 128 bushels in 24 hours = 5.333 an hour")
check(close(F(128 * BUSHEL_LB, 24), 448.0, 0.001) and 128 * 84 == 10752, "C2: 128 bushels of 84 lb = 10,752 lb in 24 h = 448 lb an hour [bushel is an assumption; Welsh coal]")
check(F(9) * 11 == 99, "C3: 9-foot stroke, 11 strokes a minute: 99 ft of piston travel a minute")
import math
area = math.pi * 63 ** 2 / 4
check(close(area, 3117.2, 0.1), "C4: area of a 63-inch piston: 3117 square inches")
check(close(53 * 6, 318, 0), "C5: 53 fathoms of 6 feet = 318 feet of pump rod depth")
check(F(700, 1) * 3 == 2100, "C6: if 700 pounds a year were one third of a saving, the saving is 2100 pounds a year [conditional: the letter does not state a third]")
check(F(3, 4) == F(75, 100) and close(1 - F(3, 4), 0.25, 0), "C7: 'saving three-fourths of the fuel' is 75 per cent, one fourth of the fuel of the old engines remains (the claim; no measure is printed)")
# the two numbers 16 1/2 (Smeaton's old engines, 1775, Newcastle coals) and 5.333 (Watt's engine, 1778, Welsh coals) are not on one footing
r_cw = F(128, 24) / F(33, 2)
check(close(r_cw, 0.3232, 0.0001) and close(1 - r_cw, 0.6768, 0.0001), "C8: 5.333 / 16.5 = 0.323 (a saving of 0.677 if the figures were comparable: they are not: coal, load and water lifted differ)")

# ------------------------------------------------------------------------------------------------
section("D. The duty [definition by this book]: D_u = (lb of water) x (ft) / (bushels)")
duty_w = F(500000) * RHO_W * F(BUSHEL_LB, CWT)
check(duty_w == F(93750000, 4) and close(float(duty_w) / 1e6, 23.4375, 1e-9), "D1 (4.94): 500,000 x 62.5 x 84/112 = 23,437,500")
Dw, V, rho, Bb, Cw, Hh = sp.symbols("D_w V rho B C H", positive=True)
duty_sym = (V * rho * Hh) / (Cw / Bb)   # V cubic feet of water, one foot high, per Cw lb of coal, bushel weight Bb
check(sp.simplify(duty_sym - V * rho * Hh * Bb / Cw) == 0, "D2 (SymPy): D_u = V rho H B / C for V cubic feet per C lb of coal")
check(duty_sym.subs({V: 500000, rho: sp.Rational(125, 2), Hh: 1, Bb: 84, Cw: 112}) == sp.Rational(23437500), "D3 (SymPy): the substitution 500,000, 62.5, 1, 84, 112 gives 23,437,500")
# dependence on the bushel weight: a bushel of 82.5 lb (Watt 1787 implies, section 4.7 of this book) gives
d825 = F(500000) * RHO_W * F(165, 2) / CWT
check(close(float(d825) / 1e6, 23.01897, 0.0001), "D4: with a bushel of 82.5 lb the same proposal is 23.02 million")
check(close(float(duty_w) / 1e6 / 24, 0.9766, 0.0001) and close(float(duty_w) / 1e6 / 32, 0.7324, 0.0001), "D5: 23.44 million is 0.977 of 24 million and 0.732 of 32 million (the range of the 1822 volume, p. 145)")
work = F(232937)
check(close(work / HP, 7.0587, 0.0001) and abs(float(work / HP) - 7.06) < 0.005, "D6 (4.95): 232,937 lb ft a minute = 7.06 hp")
d_sm = work * 60 / 65 * BUSHEL_LB
check(close(float(d_sm) / 1e6, 18.0616, 0.0001), "D7 (4.95): 232,937 x 60 / 65 x 84 = 18.06 million")
check(close(float(d_sm / (work * 60)), float(F(BUSHEL_LB, 65)), 1e-12), "D8: the ratio of duty to work per hour is the bushel weight over the coal per hour")
d_hull = F(10) * HP * 60 / 90 * BUSHEL_LB
check(close(float(d_hull) / 1e6, 18.48, 0.0001), "D9 (4.96): 10 hp, 90 lb an hour: 18.48 million (printed 18 1/2)")
d_haw = F(406000) * RHO_W * F(BUSHEL_LB, CWT)
check(close(float(d_haw) / 1e6, 19.03125, 1e-4), "D10 (4.97): 406,000 x 62.5 x 84/112 = 19.03 million (printed 'about 19')")
d_lb = F(40) * HP * 60 / F(756, 100)
check(close(float(d_lb) / 1e6, 10.4762, 0.0001) and close(F(756 * BUSHEL_LB, 100), 635.04, 0.001) and close(F(756 * BUSHEL_LB, 100) / 40, 15.876, 0.0001), "D11 (4.98): 7.56 bushels = 635.04 lb; 15.876 lb per horse-hour (printed 15.87); 10.476 million (printed '10 1/2')")
# forms of the duty with a work rate P (lb ft per minute) and coal c (lb per hour): D_u = 60 P B / c
P, c_, n_ = sp.symbols("P c n", positive=True)
Du_P = 60 * P * Bb / c_
check(sp.simplify(Du_P - (60 * P) / (c_ / Bb)) == 0, "D11a (SymPy): D_u = 60 P B / c is (work per hour) / (bushels per hour)")
check(sp.simplify(Du_P.subs(P, n_ * 33000) - 1980000 * Bb / (c_ / n_)) == 0, "D11b (SymPy): with P = 33,000 n hp, D_u = 1,980,000 B / (lb per hp-hour)")
check(close(F(1980000 * BUSHEL_LB) / F(15876, 1000) / 1e6, 10.4762, 0.0001), "D11c: 1,980,000 x 84 / 15.876 = 10.476 million (Long Benton)")
rr = sp.symbols("r", positive=True)
check(sp.simplify((1 - 1 / rr).subs(rr, sp.Rational(33, 19)) - sp.Rational(14, 33)) == 0 and close(F(14, 33), 0.4242, 0.0001), "B13a (SymPy): s = 1 - 1/r with r = 33/19 is 14/33 = 0.424")
check(F(36 * CWT, 12) / BUSHEL_LB == 4 and F(36 * CWT, 12) == 336, "D12 (4.99): 36 cwt in 12 h = 336 lb an hour = 4 bushels an hour")
check(close(float(duty_w) / float(d_lb), 2.2372, 0.0001) and close(float(d_sm) / float(d_lb), 1.7240, 0.0001), "D13: 23.44 / 10.48 = 2.24 and 18.06 / 10.48 = 1.72 (comparison by this book; coal, date and measure differ)")
check(close(float(d_haw) / float(d_sm), 1.0537, 0.0001), "D14: Hawkesbury 19.03 against Smeaton 18.06: 1.054")
check(close(float(d_hull) / float(d_sm), 1.0232, 0.0001), "D15: Hull 18.48 against Birmingham 18.06: 1.023")
check(F(40) * HP == 1320000, "D16: 40 hp is 1,320,000 lb ft a minute")
# the proposal of 1822 p. 145 paragraph 73: 24 to 32 million, 'Cornish mines': no year, no bushel weight; the 40-horse engine of p. 145: 4 bushels an hour
d_40 = F(40) * HP * 60 / 4
check(close(float(d_40) / 1e6, 19.8, 0.0001), "D18: the 40-horse engine of p. 145 at 4 bushels an hour: 40 x 33,000 x 60 / 4 = 19.8 million (this book's arithmetic, not a printed duty)")
check(F(400, 4) == 100, "D19: p. 145: 4 bushels of Newcastle an hour is called 400 weight of Wednesbury: 100 lb for 1 bushel by that equation (a different weight from Farey's 84 lb)")

# ------------------------------------------------------------------------------------------------
section("E. The three thirds, kept apart; the shares")
check(130 - 110 == 20, "D0 (section A text): a patent cost 130 pounds and an Act 110 pounds (letter 140): the Act 20 pounds less")
check(F(1, 3) + F(2, 3) == 1, "E1: head 4 of the articles: Watt one third, Boulton two thirds of the profits; 1 + 2 = 3 parts")
check(F(1, 2) * F(2, 3) == F(1, 3), "E2: Roebuck's offer of 28 Nov. 1769: one half of his two thirds = one third of the whole patent")
S = sp.symbols("S", positive=True)
check(sp.simplify(S / 3 + 2 * S / 3 - S) == 0, "E3 (SymPy): if the owners pay one third of the annual saving S, they keep 2S/3 (the rule of Robison p. 144, para. 72; a third of the savings is not a third of profit)")
check(d_boswell.strftime("%d %b %Y") == "22 Mar 1776", "E5: Boswell at Soho, 22 Mar. 1776")
print("\nPASS  ep44_numbers.py  (%d checks)" % N)
