# code/ch02/ep25_numbers.py -- every number of ch02/ep25.md (episode 2.5, Savery,
# London 1698 to 1702) that is not a printed number of a source, checked by assertion.
# Exact arithmetic with fractions.Fraction; SymPy for the two lemmas (2.91a), (2.91b).
# Data typed inline from EVIDENCE.md REPORT 7.2 (sections 5e, 5f; ledger E1 to E17,
# E58) and from the page images of The Miners Friend pp. 29, 30, 64 seen for this
# episode (archive.org bim_eighteenth-century_the-miners-friend-or-a_savery-thomas_1702,
# images n41, n42, n76: page = image - 12 on these leaves).
# Run from ROOT:  python -X utf8 code/ch02/ep25_numbers.py      (prints PASS at the end)
from fractions import Fraction as F
from datetime import date, timedelta
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


# ---------------------------------------------------------------------------
print("== A. Dates ==")
# Savery's model: 14 June 1699 (England, Old Style); Paris New Style; 10 days in the 17th century
ns = date(1699, 6, 14) + timedelta(days=10)
check(ns == date(1699, 6, 24), "14 June 1699 OS = 24 June 1699 NS")
check((ns - date(1699, 6, 20)).days == 4, "Amontons 20 June NS is 4 days before 24 June NS")
print("14 June 1699 OS =", ns, "NS; Amontons read 20 June 1699 NS, 4 days earlier")
# Patent 25 July 1698 (DNB, Farey, SEC) to the model 14 June 1699 (both OS)
check((date(1699, 6, 14) - date(1698, 7, 25)).days == 324, "patent to model: 324 days")
# Address to the Adventurers 22 Sept 1701 (MF p. 10), book dated 1702
# Switzer 1729: 'sometime since deceased'; Savery died May 1715: 14 years
check(1729 - 1715 == 14, "1729 - 1715 = 14")
# Desaguliers 1744 writes 29 years after Savery's death
check(1744 - 1715 == 29, "1744 - 1715 = 29")
check(1698 - 1695 == 3, "1695 to 1698: 3 years")
check(1729 - 1702 == 27, "the book 1702 to Switzer 1729: 27 years")

# ---------------------------------------------------------------------------
print("\n== B. (2.90) Horses kept and horses working, MF pp. 29-30 ==")
check(F(10, 2) == 5 and F(12, 2) == 6, "10 or 12 kept for 2 working: 5 to 6")
# the larger engines of p. 30: 'eight, ten, fifteen, or twenty Horses' kept
for k in (8, 10, 15, 20):
    print(f"  {k} horses kept = {F(k, F(10, 2))} to {F(k, 6)} horses working at Savery's ratio")
check(F(20, 5) == 4 and F(20, 6) == F(10, 3), "20 kept = 4 or 3 1/3 working")

# ---------------------------------------------------------------------------
print("\n== C. (2.91a), (2.91b) The two lemmas of the receiver (SymPy) ==")
# Heights in feet of water. H_w = water column that the outside air bears.
Hw, pr, z, p = sp.symbols("H_w p_r z p", positive=True)
# (2.91a) suction: water at rest in a pipe from the well surface (open to the air, pressure 1 air)
# to a receiver with residual pressure p_r airs: 1*Hw = p_r*Hw + z_s  (balance of the column, (1.33))
zs = sp.solve(sp.Eq(Hw, pr * Hw + z), z)[0]
check(sp.simplify(zs - Hw * (1 - pr)) == 0, "suction height z_s = H_w (1 - p_r)")
# (2.91b) forcing: steam at p airs on the receiver surface, column z above it, open to the air at the top:
# p*Hw = 1*Hw + z  ->  p = 1 + z/H_w
pf = sp.solve(sp.Eq(p * Hw, Hw + z), p)[0]
check(sp.simplify(pf - (1 + z / Hw)) == 0, "forcing pressure p = 1 + z/H_w")
# 1 atm = 33.90 ft of water [assumption; units.py section 0]
ATM_FT = F(101325) / (F("999.972") * F("9.80665")) / F("0.3048")
check(close(ATM_FT, 33.90, 0.005), "1 atm = 33.90 ft")
rows = {}
for ft in (60, 70, 500, 1000):
    above = ft / ATM_FT
    rows[ft] = (float(above), float(1 + above))
    print(f"  head {ft} ft: {float(above):.2f} airs above the air; steam at {float(1 + above):.2f} airs")
check(close(rows[60][0], 1.77, 0.005) and close(rows[60][1], 2.77, 0.005), "60 ft: 1.77, 2.77")
check(close(rows[70][0], 2.06, 0.005) and close(rows[70][1], 3.06, 0.005), "70 ft: 2.06, 3.06")
check(close(rows[500][0], 14.75, 0.005) and close(rows[500][1], 15.75, 0.005), "500 ft: 14.75, 15.75")
check(close(rows[1000][0], 29.50, 0.005) and close(rows[1000][1], 30.50, 0.005), "1000 ft: 29.50, 30.50")
for n in (8, 10):
    print(f"  steam {n} airs lifts {(n - 1) * float(ATM_FT):.1f} ft above the receiver")
check(close(7 * ATM_FT, 237.3, 0.05) and close(9 * ATM_FT, 305.1, 0.05), "8 to 10 airs: 237.3 to 305.1 ft")
check(close(7 * ATM_FT / 70, 3.39, 0.005) and close(9 * ATM_FT / 70, 4.36, 0.005), "237.3/70 = 3.4; 305.1/70 = 4.4")
# suction height with a perfect void: one H_w
check(close(ATM_FT, 33.9, 0.05), "suction limit with p_r = 0: 33.9 ft")

# ---------------------------------------------------------------------------
print("\n== D. (2.92) Eight pence against a shilling, MF pp. 76-77 ==")
check(1 - F(8, 12) == F(1, 3), "8 d / 12 d saves 1/3")
third = F(100, 3)              # pounds
s = (third - 33) * 20          # shillings
d = (s - 6) * 12               # pence
check(third == 33 + F(1, 3) and s == 6 + F(2, 3) and d == 8, "1/3 of 100 l = 33 l 6 s 8 d")

# ---------------------------------------------------------------------------
print("\n== E. (2.93) Cornwall labour, MF p. 64 (image n76) ==")
shifts = F(24, 8)              # 'twenty four hours the day', men 'working eight hours'
check(shifts == 3, "24/8 = 3 shifts (computed, not printed)")
pence = 3 * 4 * shifts * 14    # 3 lifts (one pump each), 4 men, 3 shifts, 14 d a man
check(pence == 504 and pence / 12 == 42, "3 x 4 x 3 x 14 d = 504 d = 42 s")
# without the shifts: 3 x 4 x 14 = 168 d = 14 s, not the printed 42 s
check(3 * 4 * 14 == 168 and F(168, 12) == 14, "one shift only: 14 s (not 42)")
check(F(168, 504) == F(1, 3), "14 s is a third of 42 s")
# 'obliged to Rest at least 1/3 part of that time'
work_h = 8 * (1 - F(1, 3))
check(work_h == F(16, 3), "8 h less 1/3 = 5 1/3 h pumping")
# head: 3 lifts of about 18 ft
check(3 * 18 == 54, "3 x 18 = 54 ft")

# ---------------------------------------------------------------------------
print("\n== F. (2.94), (2.95) Switzer 1729 pp. 327-328, 342 ==")
check(4 * 13 == 52 and 52 * 60 == 3120, "4 x 13 = 52; 52 x 60 = 3120 (printed 3110)")
check(F(3120, 60) == 52 and F(3110, 60) == F(311, 6), "52 hhd from 3120; 3110 gives 51 5/6")
check(52 * 24 == 1248, "52 x 24 = 1248 hhd")
check(2 * 3120 == 6240 and F(6240, 60) == 104 and 104 * 24 == 2496, "6240; 104; 2496")
check(1715 * 24 == 41160, "1715 x 24 = 41160 (printed 45160)")
check(F(14400, 3600) == 4, "14400 hhd / 3600 tuns = 4")
# boiler 'three times that Quantity' of the 13-gallon receiver (p. 327, OCR)
check(3 * 13 == 39, "boiler 39 gallons")

# ---------------------------------------------------------------------------
print("\n== G. (2.96) Coal ==")
# MF pp. 35-36: grate 'not above twenty Inches deep, and about fourteen or fifteen Inches wide'
check(20 * 14 == 280 and 20 * 15 == 300, "grate 280 to 300 square inches")
# Switzer p. 328: half a peck renewed 6 or 8 times in 24 hours, 'a Bushel at most'
lo, hi = 6 * F(1, 2), 8 * F(1, 2)
check(lo == 3 and hi == 4, "6 to 8 half-pecks = 3 to 4 pecks")
PECKS_PER_BUSHEL = 4           # [assumption: Winchester measure, 4 pecks a bushel; not printed]
check(hi / PECKS_PER_BUSHEL == 1 and lo / PECKS_PER_BUSHEL == F(3, 4), "3 to 4 pecks = 3/4 to 1 bushel")
# water a day for that coal: 1248 hogsheads of 60 gallons
check(1248 * 60 == 74880, "1248 hhd = 74880 gallons a day")

print(f"\n{N} checks. PASS")
