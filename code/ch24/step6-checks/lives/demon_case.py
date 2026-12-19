# Smallest case of Maxwell's finite being: two chambers A and B, two molecules each.
# Exact fractions. Mass 1, energy of a molecule = v2/2, "temperature" = mean energy.
from fractions import Fraction as F
def mean(xs): return F(sum(xs), len(xs))
def energy(xs): return F(sum(xs), 2)

# Letter of 11 Dec 1867 (Knott p. 214): A hotter than B; the being passes a molecule of A
# with v2 < mean v2 of B into B, and a molecule of B with v2 > mean v2 of A into A.
A, B = [2, 6], [1, 5]
mA, mB = mean(A), mean(B)          # means taken at the start: 4 and 3
assert (mA, mB) == (4, 3) and mA > mB
tot0 = energy(A) + energy(B)
a_out = [v for v in A if v < mB]   # [2]
b_out = [v for v in B if v > mA]   # [5]
assert a_out == [2] and b_out == [5]
A2 = [v for v in A if v not in a_out] + b_out
B2 = [v for v in B if v not in b_out] + a_out
assert len(A2) == len(A) and len(B2) == len(B)           # "numbers ... the same as at first"
assert energy(A2) + energy(B2) == tot0                    # no work, total energy kept
assert mean(A2) == F(11, 2) and mean(B2) == F(3, 2)       # hot 4 -> 11/2, cold 3 -> 3/2
assert mean(A2) > mA and mean(B2) < mB                    # "hot ... hotter and the cold colder"
print("letter case: A", A, "->", A2, "mean", mA, "->", mean(A2), "; B", B, "->", B2, "mean", mB, "->", mean(B2))

# The same rule with the means re-computed after the first pass: the letter does not say which.
A3, B3 = [6], [1, 5, 2]            # after the first pass only
assert not [v for v in B3 if v > mean(A3)]               # nothing in B exceeds mean(A3)=6
print("rule with updated means: second pass finds no molecule (mean of A is now", mean(A3), ")")

# Print of 1871/1872 (Theory of Heat p. 308): equal temperature at the start; the being lets
# only the swifter pass A -> B and only the slower pass B -> A.
A, B = [1, 5], [2, 4]
assert mean(A) == mean(B) == 3
fast = max(A); slow = min(B)       # one swifter molecule of A, one slower molecule of B
A2 = [v for v in A if v != fast] + [slow]
B2 = [v for v in B if v != slow] + [fast]
assert energy(A2) + energy(B2) == energy(A) + energy(B)
assert mean(A2) == F(3, 2) and mean(B2) == F(9, 2) and mean(B2) > mean(A2)
print("print case: A", A, "->", A2, "mean 3 ->", mean(A2), "; B", B, "->", B2, "mean 3 ->", mean(B2))

# What the print does not calculate (stated in the report): the work or energy to see a molecule,
# the rate of passes, the number of passes for a given temperature difference, the being's own
# entropy. The letter and the print give no number for any of them.
print("PASS")
