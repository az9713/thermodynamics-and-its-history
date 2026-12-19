"""First print, Vienna II 76 pp. 379-385. Modern independent check of the urn."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

printed = dict(zip(
    "0000007 0000016 0000025 0000034 0000115 0000124 0000133 0000223 "
    "0001114 0001123 0001222 0011113 0011122 0111112 1111111".split(),
    [7, 42, 42, 42, 105, 210, 105, 105, 140, 420, 140, 105, 210, 42, 1]))
n = energy = cap = 7
alphabet = range(cap + 1)
J = comb(n + energy - 1, n - 1)  # cap >= energy
assert J == 1716
counts = Counter()
hist = Counter()
pruned = Counter()
prob = {}
for word in product(alphabet, repeat=n):
    if sum(word) != energy:
        continue
    row = "".join(map(str, sorted(word)))
    counts[row] += 1
    hist.update(word)
    r = energy
    raw = weighted = F(1)
    for k, digit in zip(range(n, 0, -1), word):
        possible = [d for d in alphabet if 0 <= r-d <= (k-1)*cap]
        assert digit in possible
        raw /= len(possible)
        if k > 1:
            completions = comb(r-digit+k-2, k-2)
            assert sum(comb(r-d+k-2, k-2) for d in possible) == comb(r+k-1, k-1)
            weighted *= F(completions, comb(r+k-1, k-1))
        else:
            assert possible == [r]
        r -= digit
    assert weighted == F(1, J)
    pruned[row] += raw
    prob["".join(map(str, word))] = raw
assert counts == printed and len(counts) == 15 and sum(counts.values()) == J
assert sum(pruned.values()) == 1 and sum(prob.values()) == 1
assert prob["7000000"] == F(1, 8) and prob["0000007"] == F(1, 8**6)
assert prob["7000000"] / prob["0000007"] == 32768
assert pruned["0000007"] == sum(F(1, 8**i) for i in range(1, 7)) + F(1, 8**6)
assert pruned["0000007"] > F(1, 8) > F(counts["0000007"], J)
assert pruned["0000007"] == F(18725,131072)
assert pruned.most_common(1) == [("0000016", F(367213323,2202927104))]
assert pruned["0001123"] == F(83788347827,995742720000)
assert counts.most_common(1) == [("0001123",420)]
means = [F(hist[j], J) for j in alphabet]
assert means == [F(n * comb(energy-j+n-2, n-2), J) for j in alphabet]
print("row       w0...w7  count     W   pruned probability")
for row, count in printed.items():
    w = [row.count(str(i)) for i in alphabet]
    assert sum(w) == n and sum(i*wi for i,wi in enumerate(w)) == energy
    assert count * prod(map(factorial, w)) == factorial(n)
    print(row, "".join(map(str,w)), count, F(count,J), pruned[row], float(pruned[row]))
print("Mean occupancies", *means)
print("Acceptance", F(J,8**7), "pruning mode", pruned.most_common(1))
# Distinct p. 384 digression. At the mean counts of a two-colour iid draw,
# 4! times the inverse of the displayed ratio gives the probability.
def meyer_ratio(a):
    b = 4-a
    return factorial(a)*factorial(b) / (F(a,4)**a * F(b,4)**b)
assert [24/meyer_ratio(a) for a in (1,2)] == [F(27,64), F(3,8)]
print("PASS: 15 rows, 1716 accepted words, conditional law, biased shortcut, repair, means, Meyer contrast")
