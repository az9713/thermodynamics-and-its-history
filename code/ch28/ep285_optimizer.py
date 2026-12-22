"""Independent numerical checks for Chapter 28, §28.5."""

from collections import Counter
from math import comb, exp, factorial, fsum, isclose, lgamma, log, log1p, pi, prod, sqrt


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


if __name__ == "__main__":
    check_historical_examples()
    check_fixed_grid()
    check_continuum()
    print("PASS: finite modes, entropy gap, fixed-grid rate, and velocity-shell limit")
