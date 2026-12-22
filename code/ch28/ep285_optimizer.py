"""Independent numerical checks for Chapter 28, §28.5."""

from collections import Counter
from math import comb, erf, exp, factorial, fsum, isclose, lgamma, log, log1p, pi, prod, sqrt


def sorted_assignments(count, total, minimum=0):
    """Enumerate nondecreasing assignments with a prescribed digit sum."""
    if count == 0:
        if total == 0:
            yield ()
        return
    for value in range(minimum, total // count + 1):
        for rest in sorted_assignments(count - 1, total - value, value):
            yield (value, *rest)


def multiplicity(row):
    return factorial(len(row)) // prod(factorial(w) for w in Counter(row).values())


def finite_geometric(cap, ratio):
    weights = [ratio**j for j in range(cap + 1)]
    normalization = fsum(weights)
    return tuple(weight / normalization for weight in weights)


def mean_digit(frequencies):
    return fsum(j * fraction for j, fraction in enumerate(frequencies))


def ratio_for_mean(cap, target):
    low, high = 0.0, 2.0
    assert 0 < target < cap and target < mean_digit(finite_geometric(cap, high))
    for _ in range(70):
        mid = (low + high) / 2
        if mean_digit(finite_geometric(cap, mid)) < target:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def check_historical_examples():
    x = ratio_for_mean(7, 1.0)
    q_star = finite_geometric(7, x)
    assert isclose(x, 0.508873367694, abs_tol=5e-13)
    assert isclose(mean_digit(q_star), 1.0)
    assert isclose(6 * x**9 - 7 * x**8 + 2 * x - 1, 0.0, abs_tol=1e-13)
    assert mean_digit(finite_geometric(7, 1.0)) == 3.5
    assert isclose(q_star[0], (1 - x) / (1 - x**8))
    assert not isclose(q_star[0], (1 - x) / (1 - x)**8)
    occupations = [round(7 * q) for q in q_star]
    assert (sum(occupations), sum(j * w for j, w in enumerate(occupations))) == (6, 4)
    occupations[3] += 1
    assert (sum(occupations), sum(j * w for j, w in enumerate(occupations))) == (7, 7)

    for count, total, expected, types, top_weight in (
        (7, 7, (0, 0, 0, 1, 1, 2, 3), 15, 420),
        (13, 19, (0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 3, 4, 5), 471, 4324320),
    ):
        ranked = sorted((multiplicity(row), row) for row in sorted_assignments(count, total))
        assert len(ranked) == types
        assert ranked[-1] == (top_weight, expected)
        assert ranked[-2][0] < top_weight
        assert sum(weight for weight, _ in ranked) == comb(count + total - 1, count - 1)
    assert isclose((169 / 32) * (19 / 32)**2, 1.861846923828125)
    print(f"p. 393 root: {x:.12f}, real occupations: {[round(7 * q, 6) for q in q_star]}")
    print("Exact modes and all multiplicity totals agree for both sample sizes.")


def entropy(frequencies, weights):
    return -fsum(q * log(q / g) for q, g in zip(frequencies, weights) if q)


def fixed_grid_type(count, q_star, total):
    counts = [0, 0] + [int(count * q) for q in q_star[2:]]
    counts[1] = total - sum(j * w for j, w in enumerate(counts))
    counts[0] = count - sum(counts)
    return counts


def check_fixed_grid():
    x = ratio_for_mean(7, 1.0)
    reference = finite_geometric(7, x)
    errors = []
    for count in (20, 100, 500, 5000):
        counts = fixed_grid_type(count, reference, count)
        assert min(counts) >= 0
        assert sum(counts) == count and sum(j * w for j, w in enumerate(counts)) == count
        fractions = [w / count for w in counts]
        log_weight = lgamma(count + 1) - fsum(lgamma(w + 1) for w in counts)
        gap = entropy(reference, [1] * 8) - entropy(fractions, [1] * 8)
        divergence = fsum(q * log(q / r) for q, r in zip(fractions, reference) if q)
        assert isclose(gap, divergence, abs_tol=1e-15)
        errors.append(entropy(reference, [1] * 8) - log_weight / count)
    assert all(left > right > 0 for left, right in zip(errors, errors[1:]))

    # Energies 0, 1, 2 with weights 1, 4, 1 have mean 1 at beta=0.
    optimum, alternate = (1 / 6, 4 / 6, 1 / 6), (1 / 3, 1 / 3, 1 / 3)
    weights = (1, 4, 1)
    assert mean_digit(optimum) == mean_digit(alternate)
    gap = entropy(optimum, weights) - entropy(alternate, weights)
    divergence = fsum(q * log(q / r) for q, r in zip(alternate, optimum))
    assert gap > 0 and isclose(gap, divergence)
    print("Fixed-grid errors:", [round(error, 7) for error in errors])


def fit_velocity_grid_mean(box_radius, bins, target):
    # Isotropic 3-D Cartesian grid, factorized into three identical sums.
    width = 2 * box_radius / bins
    centers = [-box_radius + (i + 0.5) * width for i in range(bins)]

    def mean(beta):
        one_component_energies = [center**2 / 2 for center in centers]
        weights = [exp(-beta * e) for e in one_component_energies]
        return 3 * fsum(e * w for e, w in zip(one_component_energies, weights)) / fsum(weights)

    low, high = 0.125, 4.0
    assert mean(low) > target > mean(high)
    for _ in range(70):
        mid = (low + high) / 2
        if mean(mid) > target:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def check_continuum():
    mu, energy = 2.0, 1.0
    limit = exp(-energy / mu) / mu
    errors = []
    for cells_per_unit in (10, 100, 1000, 10000):
        width = 1 / cells_per_unit
        density = exp(-cells_per_unit * log1p(width / mu)) / (mu + width)
        errors.append(abs(density - limit))
    assert all(left > right > 0 for left, right in zip(errors, errors[1:]))

    beta, mass = 3 / (2 * mu), 4.0
    speed = sqrt(2 * energy / mass)
    velocity_density = (beta * mass / (2 * pi))**1.5 * exp(-beta * energy)
    radial_jacobian = 4 * pi * speed**2 / (mass * speed)
    shell_density = (2 / sqrt(pi)) * beta**1.5 * sqrt(energy) * exp(-beta * energy)
    assert isclose(velocity_density * radial_jacobian, shell_density)
    fitted = [fit_velocity_grid_mean(radius, 32 * radius, mu) for radius in (3, 4, 6, 9)]
    assert all(abs(left - beta) > abs(right - beta) for left, right in zip(fitted, fitted[1:]))
    assert abs(fitted[-1] - beta) < 1e-10
    print("Geometric-density errors:", [round(error, 9) for error in errors])
    print("Velocity multiplier by expanding box:", [round(value, 10) for value in fitted])


def check_stirling_bounds():
    """0 >= ln W - nH >= -K(1 + ln(n)/2), used with every type of a small sample."""
    def rest(k):
        return lgamma(k + 1) - (k * log(k) - k if k else 0)
    assert rest(0) == 0
    assert all(0 < rest(k) <= 1 + 0.5 * log(k) + 1e-13 for k in range(1, 20000))
    worst = 0.0
    for row in sorted_assignments(13, 19):
        counts = [Counter(row).get(j, 0) for j in range(20)]
        gap = log(multiplicity(row)) - 13 * entropy([w / 13 for w in counts], [1] * 20)
        assert -20 * (1 + 0.5 * log(13)) <= gap <= 1e-12
        worst = min(worst, gap)
    # the inequality used for the squared distance
    for i in range(1, 4000):
        z = i / 400
        assert (2 * z + 4) * (z * log(z) - z + 1) - 3 * (z - 1)**2 >= -1e-12
    print("Largest deficit ln W - nH among the 471 types:", round(worst, 6))


def check_thirteen():
    ranked = sorted(((multiplicity(r), r) for r in sorted_assignments(13, 19)), reverse=True)
    total = comb(31, 12)
    print("13 places, sum 19: words", total, "top fraction", ranked[0][0] / total)
    for weight, row in ranked[:5]:
        print("  ", "".join(map(str, row)), weight)
    # Boltzmann's competitors on p. 395
    for row in ("0000011122345", "0000111222334", "0000111122335", "0000111122344"):
        digits = tuple(map(int, row))
        assert (len(digits), sum(digits)) == (13, 19)
        print("   p. 395", row, multiplicity(digits))
    print("   occupations", [round(169 / 32 * (19 / 32)**j, 5) for j in range(7)])
    print("   seven places: first iterate", 0.5 + 3.5 * 0.5**8 - 3 * 0.5**9,
          "w4..w7 at 0.5088742:", [round(7 * (1 - x) / (1 - x**8) * x**j, 4)
                                  for x in (0.5088742,) for j in range(4, 8)])


def check_word_number():
    """Boltzmann's asymptotic number of words, pp. 391-392."""
    for n, lam in ((7, 7), (7, 7000), (100, 10**6), (1000, 10**8)):
        exact = lgamma(lam + n) - lgamma(lam + 1) - lgamma(n)
        printed_j = -0.5 * log(2 * pi) + (n - 1) * log(lam) + n - 1 - (n - 0.5) * log(n - 1)
        without = n * log(lam / n) + n - log(lam) + 0.5 * log(n) - 0.5 * log(2 * pi)
        print(f"ln J n={n} lambda={lam}: exact {exact:.6f}, from J {printed_j:.6f}, "
              f"printed log {without - 1:.6f}, without -1 {without:.6f}, "
              f"bound n(n-1)/(2 lam) {n*(n-1)/(2*lam):.2e}")
    assert abs(exact - without) < 0.006 and abs(exact - (without - 1)) > 0.99


def check_uneven_energies():
    """Unequal energies: all words with mean within K*D/n of mu (full enumeration)."""
    e, mu, delta = (0.5, 0.5, 4.5, 12.5), 3.0, 0.3
    K, D = len(e), max(e) - min(e)
    low, high = -5.0, 5.0
    for _ in range(100):
        beta = (low + high) / 2
        w = [exp(-beta * x) for x in e]
        low, high = (beta, high) if sum(a * x for a, x in zip(w, e)) / sum(w) > mu else (low, beta)
    q = [a / sum(w) for a in w]
    bound_const = (K - 1)**2 / q[0] + fsum(1 / x for x in q[1:])
    shares = []
    for n in (20, 60, 120):
        row = [int(n * x) for x in q[1:]]
        row = [n - sum(row)] + row
        assert abs(sum(a * x for a, x in zip(row, e)) / n - mu) <= (K - 1) * D / n
        assert sum((a / n - x)**2 / x for a, x in zip(row, q)) <= bound_const / n**2
        total = far = 0
        for i in range(n + 1):
            for j in range(n + 1 - i):
                for k in range(n + 1 - i - j):
                    t = (i, j, k, n - i - j - k)
                    if abs(sum(a * x for a, x in zip(t, e)) / n - mu) > K * D / n:
                        continue
                    weight = comb(n, i) * comb(n - i, j) * comb(n - i - j, k)
                    total += weight
                    if sum(abs(a / n - x) for a, x in zip(t, q)) >= delta:
                        far += weight
        share = far / total
        exponent = ((K - 1) * log(n + 1) + K * (1 + 0.5 * log(n)) + 2 * abs(beta) * K * D
                    + bound_const / n - n * delta**2 / 2)
        assert log(share) <= exponent
        shares.append(share)
        print(f"  unequal energies n={n}: Pr(distance>={delta}) = {share:.4f}")
    assert shares[0] > shares[1] > shares[2] and shares[2] < 0.01


def check_concentration():
    cap, delta = 7, 0.1
    reference = finite_geometric(cap, ratio_for_mean(cap, 1.0))
    # rounding errors: theta_j in [0,1) for j>=2
    bound1, bound0 = cap * (cap + 1) / 2 - 1, cap * (cap - 1) / 2
    constant = bound0**2 / reference[0] + bound1**2 / reference[1] + fsum(
        1 / q for q in reference[2:])
    print("rounding constant B =", round(constant, 1))
    cells = cap + 1
    for n in (10**4, 10**5, 10**6):
        exponent = ((cells - 2) * log(n + 1) + cells * (1 + 0.5 * log(n))
                    + constant / n - n * delta**2 / 2)
        print(f"  n={n}: exponent {exponent:.2f}, log10 {exponent / log(10):.2f}")

    check_uneven_energies()

    # exact distribution of the number of zeros, cap 7, total = n
    def words_without_zero(places, total):
        if places == 0:
            return int(total == 0)
        return sum((-1)**i * comb(places, i) * comb(total - cap * i - 1, places - 1)
                   for i in range(places + 1) if total - cap * i >= places)
    for n in (20, 100, 500, 1000):
        weights = [comb(n, k) * words_without_zero(n - k, n) for k in range(n + 1)]
        total = sum(weights)
        far = sum(w for k, w in enumerate(weights) if abs(k / n - reference[0]) >= 0.05)
        top = max(weights)
        print(f"  n={n}: Pr(|w0/n-q0*|>=0.05) = {far / total:.6e}, "
              f"largest single value of w0 {weights.index(top)} prob {top / total:.4f}")


def check_limits():
    # E = 1, mu = 2: ratio of cell density to limit lies between the two bounds
    for width in (0.1, 0.01):
        ratio = exp(-(1 / width + 1) * log1p(width / 2) + 0.5)
        assert exp(-width / 2) <= ratio <= exp(width / 8)
    # all molecules alone in their cells: ln n! against n ln n
    for n in (10, 1000, 10**6):
        print(f"  singletons n={n}: (n ln n - ln n!)/n = {1 - lgamma(n + 1) / n / 1 + log(n) - 1:.6f}")
    # Gaussian with unit variance per component: grid entropy against (3/2) ln(2 pi e)
    target = 1.5 * log(2 * pi * exp(1))
    for radius, width in ((4, 1.0), (4, 0.5), (6, 1.0), (6, 0.5), (6, 0.25)):
        cells = round(2 * radius / width)
        x = [-radius + (i + 0.5) * width for i in range(cells)]
        # multiplier fixing the mean square per component at one
        low, high = 0.2, 4.0
        for _ in range(80):
            b = (low + high) / 2
            z = fsum(exp(-b * u * u / 2) for u in x)
            if fsum(u * u * exp(-b * u * u / 2) for u in x) / z > 1:
                low = b
            else:
                high = b
        grid = 3 * (log(width * z) + b / 2)
        count = cells**3
        print(f"  radius {radius} width {width}: K={count}, beta={b:.8f}, grid-limit={grid - target:+.3e},",
              "K(1+ln n/2)/n at n=1e6,1e9,1e12:",
              [f"{count * (1 + 0.5 * log(n)) / n:.2e}" for n in (1e6, 1e9, 1e12)])
        # the one-dimensional bounds with c = b/2
        c = b / 2
        i0 = width * fsum(exp(-c * u * u) for u in x)
        i2 = width * fsum(u * u * exp(-c * u * u) for u in x)
        tail = exp(-c * radius**2)
        assert abs(i0 - sqrt(pi / c)) <= 2 * width + tail / (c * radius)
        assert abs(i2 - sqrt(pi) / (2 * c**1.5)) <= (
            4 * width / (exp(1) * c) + (radius / c + 1 / (2 * c * c * radius)) * tail)
    print("  target (3/2)ln(2 pi e) =", round(target, 6))
    # molecules with less than a tenth of the mean energy: energy slips, velocity slips
    slow = erf(sqrt(0.15)) - 2 * sqrt(0.15 / pi) * exp(-0.15)
    print("  below mu/10: energy slips", round(1 - exp(-0.1), 4), "velocity slips", round(slow, 4))


if __name__ == "__main__":
    check_historical_examples()
    check_fixed_grid()
    check_continuum()
    check_stirling_bounds()
    check_thirteen()
    check_word_number()
    check_concentration()
    check_limits()
    print("PASS: finite modes, entropy gap, explicit rates, concentration, and velocity-shell limit")
