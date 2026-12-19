# ponytail: numbers of episode 24.1 (the letter of 11 Dec. 1867 and the print of 1871). Run from the book root:
#   python -X utf8 -I code/ch24/ep241_being.py   ; prints PASS on the last line.
# Sections: 1 dates and day counts; 2 the case of the letter; 3 the case of the print; 4 what the rule leaves undefined (three outcomes);
# 5 exhaustive check of the rule over small vessels; 6 the numbers of the ties.
from datetime import date
from fractions import Fraction as F
from itertools import product

WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
D = date
iv = lambda a, b: (D(*b) - D(*a)).days
# ---------------------------------------------------------------- 1 dates
for ymd, w in [((1867, 12, 11), "Wed"), ((1873, 9, 22), "Mon"), ((1873, 9, 25), "Thu"), ((1868, 10, 8), "Thu"), ((1866, 2, 8), "Thu"), ((1874, 4, 9), "Thu"),
               ((1873, 12, 1), "Mon")]:
    assert WD[D(*ymd).weekday()] == w, ymd
assert iv((1867, 12, 11), (1873, 9, 22)) == 2112
assert iv((1867, 12, 11), (1868, 10, 8)) == 302
assert iv((1866, 2, 8), (1867, 12, 11)) == 671
assert iv((1873, 9, 25), (1874, 4, 9)) == 196
assert iv((1867, 12, 11), (1874, 4, 9)) == 2311 == 2112 + 3 + 196           # letter to the print of 9 April 1874 = letter to 22 Sept + 3 + 196
assert iv((1867, 12, 11), (1873, 12, 1)) == 2182
print("1 dates: 2112, 302, 671, 196, 2311 and 2182 days asserted")

# ---------------------------------------------------------------- 2 the case of the letter (Knott 1911 p. 214)
def mean(xs): return F(sum(xs), len(xs))
def total(a, b): return sum(a) + sum(b)

def letter_pass(A, B):
    """One use of the rule of the letter with the two means FIXED at the start.
    From A to B: every molecule of A whose v^2 is less than the mean v^2 of B.
    From B to A: every molecule of B whose v^2 is greater than the mean v^2 of A."""
    mA, mB = mean(A), mean(B)
    a_out = [v for v in A if v < mB]
    b_out = [v for v in B if v > mA]
    A2 = [v for v in A if v >= mB] + b_out
    B2 = [v for v in B if v <= mA] + a_out
    return A2, B2, a_out, b_out

A, B = [2, 6], [1, 5]                      # v^2 of the molecules: two in each vessel
assert (mean(A), mean(B)) == (4, 3) and total(A, B) == 14
A2, B2, a_out, b_out = letter_pass(A, B)
assert a_out == [2] and b_out == [5]
assert sorted(A2) == [5, 6] and sorted(B2) == [1, 2]
assert (mean(A2), mean(B2)) == (F(11, 2), F(3, 2))
assert len(A2) == len(B2) == 2 and total(A2, B2) == 14         # the numbers and the total are as before: no work
assert mean(A2) - mean(B2) == 4 > mean(A) - mean(B) == 1      # the difference of the means grows from 1 to 4
print("2 letter: A [2,6] B [1,5] -> A [5,6] B [1,2]; means 4, 3 -> 11/2, 3/2; the difference 1 -> 4")

# ---------------------------------------------------------------- 3 the case of the print (Theory of Heat p. 308)
A, B = [1, 5], [2, 4]
mu = mean(A)
assert mean(A) == mean(B) == mu == 3
a_out = [v for v in A if v > mu]            # the swifter ones may go from A to B
b_out = [v for v in B if v < mu]            # the slower ones may go from B to A
A3 = [v for v in A if v <= mu] + b_out
B3 = [v for v in B if v >= mu] + a_out
assert sorted(A3) == [1, 2] and sorted(B3) == [4, 5]
assert (mean(A3), mean(B3)) == (F(3, 2), F(9, 2)) and total(A3, B3) == total(A, B) == 12
print("3 print: A [1,5] B [2,4] (equal means 3) -> A [1,2] B [4,5]; means 3/2 and 9/2; total 12 kept")
# the rule of the letter applied to the same equal start sends the slower of A to B and the swifter of B to A: A becomes the hot vessel (the roles are exchanged)
A, B = [1, 5], [2, 4]
A5, B5, ao, bo = letter_pass(A, B)
assert ao == [1] and bo == [4] and sorted(A5) == [4, 5] and sorted(B5) == [1, 2] and (mean(A5), mean(B5)) == (F(9, 2), F(3, 2))
print("3b letter's rule on the equal start A [1,5] B [2,4] gives A [4,5] B [1,2]: means 9/2 and 3/2 (the print's case with A and B exchanged)")

# ---------------------------------------------------------------- 4 what the rule leaves undefined: three outcomes from one start
A, B = [2, 6], [1, 5]
# (a) means fixed at the start (the sentence of the letter): both molecules pass: counted in section 2.
# (b) means recomputed after each single pass, A to B first
def run_sequential(A, B, first):
    A, B = list(A), list(B)
    moves = []
    side = first
    for _ in range(10):
        moved = False
        for s in (side, "B" if side == "A" else "A"):
            if s == "A":
                m = mean(B)
                c = [v for v in A if v < m]
                if c and len(A) > 1:
                    v = min(c); A.remove(v); B.append(v); moves.append(("A->B", v)); moved = True; break
            else:
                m = mean(A)
                c = [v for v in B if v > m]
                if c and len(B) > 1:
                    v = max(c); B.remove(v); A.append(v); moves.append(("B->A", v)); moved = True; break
        if not moved:
            break
        side = "B" if side == "A" else "A"
    return A, B, moves
Ab, Bb, mv = run_sequential(A, B, "A")
assert sorted(Ab) == [6] and sorted(Bb) == [1, 2, 5] and mv == [("A->B", 2)]           # A 1 molecule, B 3: the numbers are NOT as at first
assert (mean(Ab), mean(Bb)) == (6, F(8, 3)) and total(Ab, Bb) == 14
Ac, Bc, mv = run_sequential(A, B, "B")
assert sorted(Ac) == [2, 5, 6] and sorted(Bc) == [1] and mv == [("B->A", 5)]           # A 3 molecules, B 1
assert (mean(Ac), mean(Bc)) == (F(13, 3), 1) and total(Ac, Bc) == 14
# nothing more passes in (b) and (c): after (b) the swifter molecule of B (5) is less than the mean of A (6); after (c) the slower of A (2) is not less than 1
assert not [v for v in Bb if v > mean(Ab)] and not [v for v in Ac if v < mean(Bc)]
# a second pair in the same vessels: with the means fixed and a count that differs the numbers are not kept
A, B = [1, 9], [2, 2]
A4, B4, ao, bo = letter_pass(A, B)
assert ao == [1] and bo == [] and (len(A4), len(B4)) == (1, 3)                       # one passes one way and none the other
print("4 undefined: from A [2,6] B [1,5]: fixed means -> A [5,6] B [1,2]; recomputed, A first -> A [6] B [1,2,5]; recomputed, B first -> A [2,5,6] B [1]")

# ---------------------------------------------------------------- 5 exhaustive check of the rule with k passes each way
def multisets(n, lo, hi):
    from itertools import combinations_with_replacement
    return list(combinations_with_replacement(range(lo, hi + 1), n))
cases = 0
paired = 0
for n in (2, 3):
    for A in multisets(n, 0, 6):
        for B in multisets(n, 0, 6):
            A, B = list(A), list(B)
            if not mean(A) > mean(B):
                continue
            A2, B2, ao, bo = letter_pass(A, B)
            cases += 1
            assert total(A2, B2) == total(A, B)                                         # nothing is added or taken away
            if len(ao) == len(bo):                                                      # k passes each way: the numbers are kept
                paired += 1
                assert len(A2) == len(A) and len(B2) == len(B)
                assert mean(A2) - mean(B2) >= mean(A) - mean(B)
                if len(ao) > 0:
                    assert mean(A2) > mean(A) and mean(B2) < mean(B)                    # the hotter becomes hotter
print("5 rule checked on %d pairs of vessels (%d with equal numbers of passes): the total is kept; with k >= 1 passes each way the hotter vessel gets hotter" % (cases, paired))

# ---------------------------------------------------------------- 6 the proof of 5 in one line (checked on numbers): every molecule that enters A exceeds the mean of A,
# every molecule that leaves A is below the mean of B, which is below the mean of A; so the sum of A rises by more than zero for each pair.
A, B = [2, 6], [1, 5]
A2, B2, ao, bo = letter_pass(A, B)
assert sum(A2) - sum(A) == sum(bo) - sum(ao) == 3 > 0 and F(sum(A2) - sum(A), len(A)) == F(3, 2) == mean(A2) - mean(A) - 0
assert mean(A2) - mean(A) == F(3, 2) and mean(B) - mean(B2) == F(3, 2)
print("6 sums: A gains 5 - 2 = 3 in v^2 and B loses 3; each mean moves by 3/2")
print("PASS")
