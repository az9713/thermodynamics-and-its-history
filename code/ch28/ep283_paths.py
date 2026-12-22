"""Check reversed path weights, the counting argument and a reversible gas with exact counts."""

from fractions import Fraction
from itertools import product
from math import comb, isclose, log2, log10

from scipy.integrate import quad


def pairing():
    # A finite analogue: the motion is a rotation and reversal changes its sign.
    states = set(range(12))
    region_a = {0, 1, 11}
    region_b = {2, 3, 4, 5, 6, 7, 8, 9, 10}
    evolve = {state: (state + 4) % 12 for state in states}
    reverse = {state: -state % 12 for state in states}
    replay = {state: reverse[evolve[state]] for state in states}
    assert all(replay[replay[state]] == state for state in states)
    ab = {state for state in region_a if evolve[state] in region_b}
    ba = {state for state in region_b if evolve[state] in region_a}
    assert {replay[state] for state in ab} == ba
    assert Fraction(len(ab), len(region_a)) * Fraction(len(region_a), len(states)) == (
        Fraction(len(ba), len(region_b)) * Fraction(len(region_b), len(states))
    )
    assert Fraction(3, 4) * Fraction(1, 10**6) / Fraction(9, 10) == Fraction(1, 1200000)
    heat_integral = quad(lambda t: (4 * t - 1) / (2 + t**2), 0, 1)[0]
    replay_integral = quad(lambda s: -(4 * (1 - s) - 1) / (2 + (1 - s)**2), 0, 1)[0]
    assert isclose(heat_integral, -replay_integral)


def ring():
    """One ball: 12 cells on a ring, velocity +-1..+-5. Left half = cells 0..5."""
    cells, speeds = range(12), [v for v in range(-5, 6) if v]
    single = [(x, v) for x in cells for v in speeds]
    step = lambda s, t: ((s[0] + s[1] * t) % 12, s[1])
    flip = lambda s: (s[0], -s[1])
    left = lambda s: s[0] < 6
    for t in range(13):
        assert sorted(step(s, t) for s in single) == single
        for s in single:
            assert step(flip(step(s, t)), t) == flip(s)
    stay = []
    for t in range(13):
        starts = [s for s in single if left(s)]
        forward = Fraction(sum(left(step(s, t)) for s in starts), len(starts))
        backward = Fraction(sum(left(step(s, -t)) for s in starts), len(starts))
        assert forward == backward
        stay.append(forward)
    assert stay[0] == stay[12] == 1

    n = 100
    def window(p):
        return sum(comb(n, k) * p**k * (1 - p)**(n - k) for k in range(40, 61))
    mu_even = window(Fraction(1, 2))
    print("ring: chance that one ball of the left half is in it at t:",
          [str(x) for x in stay])
    print("mu(40..60 of 100) =", float(mu_even), " outside =", float(1 - mu_even))
    mu_a = Fraction(1, 2**n)
    print("log10 mu(all left) =", -n * log10(2))
    for t in range(1, 13):
        p_even = window(stay[t])
        back = mu_a * p_even / mu_even
        print(f"  t={t:2d} stay={float(stay[t]):.6f} mean={float(n*stay[t]):.4f} "
              f"Pr(even|left)={float(p_even):.9f} Pr(left|even)={float(back):.4e}")
    print("bound mu(outside)/mu(even) =", float((1 - mu_even) / mu_even))
    print("log10 bound all-left given even =", float(log10(mu_a / mu_even)))
    # small complete check of (28.125) and of equal rises and falls, two balls
    pairs = list(product(single, repeat=2))
    count = lambda z: sum(map(left, z))
    for t in (1, 2, 3, 5):
        change = [count(tuple(step(s, t) for s in z)) - count(z) for z in pairs]
        assert all(change.count(d) == change.count(-d) for d in (1, 2))
        # conditional on both left, no rise is possible
        cond = [c for c, z in zip(change, pairs) if count(z) == 2]
        assert max(cond) == 0 and (min(cond) < 0)


def lotto():
    draws = comb(90, 5)
    print("five of ninety:", draws, "runs of five consecutive:", 86,
          "ratio", (draws - 86) / 86)
    assert draws == 43949268


def collision():
    # Impact along x between equal masses; one-particle laws with two values each.
    one = [(1, 0), (2, 1)]
    two = [(-1, 0), (-2, 1)]
    out = {}
    for a, b in product(one, two):
        after = ((b[0], a[1]), (a[0], b[1]))
        assert sum(c * c for v in (a, b) for c in v) == sum(c * c for v in after for c in v)
        out[after] = out.get(after, 0) + Fraction(1, 4)
    first, second = {}, {}
    for (a, b), w in out.items():
        first[a] = first.get(a, 0) + w
        second[b] = second.get(b, 0) + w
    assert len(first) == len(second) == 4 and set(first.values()) == {Fraction(1, 4)}
    pair = ((-1, 0), (1, 0))
    print("collision: joint", out[pair], "product", first[pair[0]] * second[pair[1]],
          "weight of the four true pairs under the product law",
          sum(first[a] * second[b] for a, b in out))
    print("outgoing pairs:", sorted(out))


def main():
    pairing()
    ring()
    lotto()
    collision()
    print("Involutive path pairing, conditional weights, reversible ring and replay heat sign: PASS")


if __name__ == "__main__":
    main()
