# code/ch01/ep11_numbers.py -- every number that ch01/ep11.md (episode 1.1,
# Oxford, 1659 to 1660) prints, and the SymPy check of (1.3).
# Data typed inline from EVIDENCE.md REPORT 6.1 (chain R3, page map of
# Boyle 1660) and REPORT 6.3 / LIVES.md (life sheets of Boyle and Hooke).
# Run:  python -X utf8 code/ch01/ep11_numbers.py      (prints PASS at the end)
from fractions import Fraction as F
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert bool(cond), "FAILED: " + label
    N += 1


def age(by, bm, bd, y, m, d):
    """Whole years from the birth date to the date (one calendar for both)."""
    a = y - by
    if (m, d) < (bm, bd):
        a -= 1
    return a


# ---------------------------------------------------------------------------
print("== 1. Ages (dates as printed; Boyle's birth 1626/7 counted as 1627, frame note 10-9) ==")
BOYLE = (1627, 1, 25)
HOOKE = (1635, 7, 18)
a_ox = age(*BOYLE, 1654, 6, 30)        # "latter end of June, 1654"
a_letter = age(*BOYLE, 1659, 12, 20)   # letter dated 20 December 1659
a_1644 = age(*BOYLE, 1644, 6, 30)      # "towards the middle of the year 1644"
print("Boyle at Oxford, end of June 1654:", a_ox)
print("Boyle at the date of the letter, 20 December 1659:", a_letter)
print("Boyle in the middle of 1644:", a_1644)
check(a_ox == 27 and a_letter == 32 and a_1644 == 17, "Boyle ages")
h_1653 = (age(*HOOKE, 1653, 1, 1), age(*HOOKE, 1653, 12, 31))
h_1658 = (age(*HOOKE, 1658, 1, 1), age(*HOOKE, 1659, 12, 31))
print("Hooke in 1653: %d or %d; in 1658 or 1659: %d to %d" % (h_1653 + h_1658))
check(h_1653 == (17, 18) and h_1658 == (22, 24), "Hooke ages")
# difference of the two birth dates
from datetime import date
gap = (date(*HOOKE) - date(*BOYLE)).days
print("Hooke born %d days after Boyle (8 years, 5 months, 23 days)" % gap)
check((date(1635, 7, 18) - date(1627, 1, 25)).days == gap, "gap")
from datetime import timedelta
check(date(1635, 6, 25) + timedelta(days=23) == date(1635, 7, 18), "8 y 5 m 23 d")

# Eton at the age of 8 (Birch, OCR): the year in which Boyle turned 8
print("Boyle turned 8 on 25 January", BOYLE[0] + 8)
check(BOYLE[0] + 8 == 1635, "turned 8 in 1635")
# Oxford, June 1654 to April 1668
print("Oxford, June 1654 to April 1668: about", 1668 - 1654, "years")
check(1668 - 1654 == 14, "14 years")

# ---------------------------------------------------------------------------
print("\n== 2. Experiment 17, Boyle 1660, pp. 106 to 115 (as printed) ==")
first = (F(1) + F(3, 8), F(1) + F(5, 8))   # "an Inch and ?/8": 3/8 or 5/8 not resolved
second = F(1) + F(1, 8)
print("first suck: 1 3/8 = %s in or 1 5/8 = %s in; second suck: 1 1/8 = %s in" % (
    float(first[0]), float(first[1]), float(second)))
diffs = tuple(x - second for x in first)
print("second descent smaller than the first by %s in or %s in" % tuple(str(x) for x in diffs))
check(diffs == (F(1, 4), F(1, 2)), "first minus second")
# method (d): the descents are printed in eighths of an inch: half an eighth = 1/16 in
print("bound from the printed digits on each descent: +-1/16 in =", float(F(1, 16)), "in")
lo = [x - second - F(1, 8) for x in first]
print("first minus second, with +-1/16 on each: at least %s in and %s in" % tuple(str(x) for x in lo))
check(lo == [F(1, 8), F(3, 8)], "difference stays positive under method (d)")
# small receiver, p. 115
print("small receiver, p. 115: 18 1/2 and 19 1/2 in, difference", F(39, 2) - F(37, 2), "in")
check(F(39, 2) - F(37, 2) == 1, "one inch")

# ---------------------------------------------------------------------------
print("\n== 3. SymPy: (1.3) the Torricelli tube in the receiver ==")
p_top, p_R, h = sp.symbols("p_top p_R h", nonnegative=True)
# (M-) with the receiver air in the place of the atmosphere: the pressure at the top
# of the column is p_R - h. With no air above the mercury (U1), p_top = 0.
sol = sp.solve(sp.Eq(p_top, p_R - h), h)[0]
check(sp.simplify(sol - (p_R - p_top)) == 0, "h = p_R - p_top")
check(sp.simplify(sol.subs(p_top, 0) - p_R) == 0, "(1.3): h = p_R when p_top = 0")
# monotone: a smaller receiver pressure gives a lower column
check(sp.diff(sol.subs(p_top, 0), p_R) == 1, "dh/dp_R = 1")
print("(1.3): h = p_R")

print("\nPASS (%d checks)" % N)
