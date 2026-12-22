"""Section 32.5: the numbers of the sound measurement on argon (Rayleigh and Ramsay, 1895)."""
from math import sqrt
from statistics import mean, stdev

G_AIR = 1.408                       # assumed in the paper, p. 229
D_AIR = 16 * 1.29340 / 1.42961      # air on the scale O = 16 (this book)


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    print(f"{'ok ' if ok else 'BAD'} {name}: {value:.5g} (text {target})")
    assert ok, name


def gamma(l_gas, l_air, d_gas, t_air=17.5, t_gas=17.5, d_air=D_AIR, g_air=G_AIR):
    return g_air * (l_gas / l_air) ** 2 * (d_gas / d_air) * (273 + t_air) / (273 + t_gas)


def beta(g):
    return 1.5 * (g - 1)


def pairs(g):
    return (5 - 3 * g) / (2 * g - 2)


def mix(x):
    """ratio of a mixture: share x of rigid pairs among single atoms"""
    return (5 + 2 * x) / (3 + 2 * x)


check("mean of four air values", mean([1.4053, 1.4053, 1.4106, 1.41]), 1.408, 5e-4)
check("air density", D_AIR, 14.476, 6e-4)

# frequency estimate, narrow tube
v_air = sqrt(G_AIR * 8.314 * 290.5 / (2 * D_AIR / 1000))
check("speed in air", v_air, 343, 1)
check("frequency kHz", v_air / (2 * 0.01960) / 1000, 8.7, 0.1)

# controls, p. 229
check("CO2 with 14.476", gamma(15.11, 19.60, 22), 1.2718, 1e-4)
check("H2 with 14.476", gamma(73.6, 19.60, 1), 1.3715, 1e-4)
check("CO2 with 14.43", gamma(15.11, 19.60, 22, d_air=14.43), 1.276, 5e-4)
check("H2 with 14.43", gamma(73.6, 19.60, 1, d_air=14.43), 1.376, 5e-4)
check("H2 x 1.01", 1.376 * 1.01, 1.390, 5e-4)
check("expected H2 half wave", 73.6 * sqrt(1.402 / 1.376), 74.3, 0.05)
check("H2 half wave from ratio 1.402 and 14.43", 19.60 * sqrt(1.402 / G_AIR * 14.43 / 1), 74.3, 0.05)

# argon, pp. 230-231
readings = [18.16, 18.14, 18.02, 18.04, 18.03]
check("narrow mean", mean(readings), 18.08, 0.005)
check("density mean", mean([19.82, 19.90]), 19.86, 1e-9)
g_n = gamma(18.08, 19.60, 19.86)
g_w = gamma(31.64, 34.62, 19.82)
check("narrow", g_n, 1.644, 5e-4)
check("wide", g_w, 1.610, 5e-4)
check("narrow/wide per cent", 100 * (g_n / g_w - 1), 2.1, 0.05)
check("narrow with 14.43", gamma(18.08, 19.60, 19.86, d_air=14.43), 1.649, 5e-4)
check("abstract air 1.41", gamma(18.08, 19.60, 19.86, g_air=1.41), 1.646, 5e-4)
check("air 1.405 lowers per cent", 100 * (1 - 1.405 / 1.408), 0.21, 0.005)

# runs of p. 239
runs = {"Dec 6": (19.92, 19.59, 18.08, 17.5, 17.5, 1.644),
        "Feb 15": (19.96, 33.73, 31.00, 6.7, 6.5, 1.641),
        "Feb 20": (19.97, 34.10, 31.31, 7.22, 8.64, 1.629),
        "Mar 19": (19.94, 34.23, 31.68, 11.20, 11.49, 1.659)}
rec = {k: gamma(v[2], v[1], v[0], v[3], v[4]) for k, v in runs.items()}
check("Dec 6 row recomputed", rec["Dec 6"], 1.650, 5e-4)
check("Feb 15", rec["Feb 15"], 1.641, 1e-3)
check("Feb 20", rec["Feb 20"], 1.629, 1e-3)
check("Mar 19", rec["Mar 19"], 1.660, 5e-4)
printed = [v[5] for v in runs.values()]
check("mean of four", mean(printed), 1.643, 5e-4)
check("mean without (3)", mean([1.644, 1.641, 1.659]), 1.648, 5e-4)

# 19 March readings, p. 240
air = [34.67, 34.06, 34.27, 34.39, 34.00, 34.00, 34.13, 34.20, 34.20, 34.33, 34.33]
ta = [11.25, 11.00, 10.80, 10.8, 10.0, 11.0, 11.3, 11.4, 11.4, 11.6, 11.6]
ar = [31.5, 31.5, 31.66, 31.55, 31.83, 31.77, 31.81, 31.83, 31.83, 31.50, 31.66]
tg = [11.8, 11.8, 11.20, 11.40, 11.60, 11.40, 11.40, 11.4, 11.5, 11.5, 11.4]
assert len(air) == len(ta) == len(ar) == len(tg) == 11
check("air mean", mean(air), 34.23, 0.006)
check("argon mean", mean(ar), 31.68, 0.006)
check("air T mean", mean(ta), 11.10, 0.01)
check("argon T mean", mean(tg), 11.49, 0.005)
check("sd air", stdev(air), 0.197, 5e-4)
check("sd argon", stdev(ar), 0.144, 5e-4)
se = 1.659 * 2 * sqrt((stdev(air) / sqrt(11) / mean(air)) ** 2 + (stdev(ar) / sqrt(11) / mean(ar)) ** 2)
check("standard error of gamma", se, 0.0074, 1e-4)
check("5/3 - 1.659 in errors", (5 / 3 - 1.659) / se, 1.0, 0.1)
check("effect of air T", (mean(ta) - 11.20) / 284.2 * 1.659, -0.0006, 1e-4)

# share of heat and pairs
for g, b in [(1.408, 0.612), (1.61, 0.915), (1.629, 0.944), (1.641, 0.962), (1.644, 0.966), (1.659, 0.989)]:
    check(f"beta {g}", beta(g), b, 6e-4)
for g, x in [(1.61, 13.9), (1.629, 9.0), (1.641, 6.0), (1.644, 5.3), (1.659, 1.7), (1.643, 5.5), (1.648, 4.3)]:
    check(f"pairs per cent {g}", 100 * pairs(g), x, 0.05)
    assert abs(mix(pairs(g)) - g) < 1e-12
check("5 per cent pairs", mix(0.05), 1.645, 3e-4)
check("Bevan average", 0.95 * 5 / 3 + 0.05 * 1.4, 1.653, 4e-4)
check("x that gives 1.648", 100 * pairs(1.648), 4.3, 0.05)

# premise P: f >= 5 gives gamma <= 7/5 (limit sentence tested over f)
assert all(1 + 2 / f <= 1.4 + 1e-12 for f in [5 + 0.5 * k for k in range(1000)])
assert max(mix(k / 1000) for k in range(1001)) == 5 / 3 and abs(mix(1) - 1.4) < 1e-12

# gas law, p. 239
s1 = [2.4446, 2.4366, 2.4462, 2.4379, 2.4322, 2.4556]
s3 = [2.6698, 2.6728, 2.6717, 2.6580, 2.6718]
spread = lambda s: 100 * (max(s) - min(s)) / mean(s)
check("spread I", spread(s1), 0.96, 0.005)
check("spread III", spread(s3), 0.55, 0.005)
check("two readings at 248.66", 100 * (2.6717 - 2.6580) / 2.6649, 0.51, 0.01)
check("5 per cent against 0.96", 5 / spread(s1), 5.2, 0.05)
check("tube difference in errors", (g_n - g_w) / se, 4.6, 0.1)
check("1.61 below 5/3 in errors", (5 / 3 - g_w) / se, 7.7, 0.1)

# review: straight average of the two ratios with 5 per cent pairs; 1.41 is the diatomic ratio
check("straight average 1.66 and 1.41", 0.95 * 1.66 + 0.05 * 1.41, 1.6475, 1e-9)

# exercise 5
check("exercise beta 1.408", beta(1.408), 0.612, 1e-9)
print("PASS")
