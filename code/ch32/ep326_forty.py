"""Numbers of section 32.6. Run: python -X utf8 ep326_forty.py"""

A_CL, A_K = 35.5, 39.1          # table printed in the argon paper, p. 236
D_ALL, D_SEL = 19.900, 19.941   # density means, p. 238 (oxygen 16)


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    print(("ok   " if ok else "FAIL ") + f"{name}: {value:.5g} (text {target})")
    assert ok, name


def gamma_pairs(x):             # single atoms with a share x of rotating pairs
    return 1 + 1 / (1.5 + x)


def x_of_gamma(g):
    return (5 - 3 * g) / (2 * g - 2)


def weight(d, x):               # atomic weight from density and share of pairs
    return 2 * d / (1 + x)


check("2 x 19.900", 2 * D_ALL, 39.8, 1e-9)
check("2 x 19.941", 2 * D_SEL, 39.9, 0.05)

# scatter of the six densities, p. 238
import statistics as st
six = [19.904, 19.823, 19.816, 19.959, 19.969, 19.932]
check("mean of six", st.mean(six), 19.900, 0.001)
check("mean without 2 and 3", st.mean([six[i] for i in (0, 3, 4, 5)]), 19.941, 0.0005)
sd = st.stdev(six); se = sd / len(six) ** 0.5
check("sample sd", sd, 0.067, 0.0005)
check("standard error", se, 0.027, 0.0005)
check("standard error in M", 2 * se, 0.054, 0.0005)
check("margin over K", 2 * D_ALL - A_K, 0.70, 1e-9)
check("margin in standard errors", (2 * D_ALL - A_K) / (2 * se), 13, 0.5)

# pairs
x38 = D_ALL / 19.0 - 1
check("share for weight 38, per cent", 100 * x38, 4.74, 0.005)
check("weight at that share", weight(D_ALL, x38), 38.0, 1e-9)
check("ratio at that share", gamma_pairs(x38), 1.646, 0.0005)
check("Bevan 5 per cent", weight(D_ALL, 0.05), 37.9, 0.05)

lo, hi = 2 * D_ALL / A_K - 1, 2 * D_ALL / A_CL - 1
check("window low, per cent", 100 * lo, 1.8, 0.05)
check("window high, per cent", 100 * hi, 12.1, 0.05)
check("ratio at low share", gamma_pairs(lo), 1.659, 0.0005)
check("ratio at high share", gamma_pairs(hi), 1.617, 0.0005)
# proposition: for every share inside the window the weight is inside (Cl, K)
for i in range(1, 1000):
    x = lo + (hi - lo) * i / 1000
    assert A_CL < weight(D_ALL, x) < A_K
for x in (lo * 0.99, 0.0):
    assert weight(D_ALL, x) > A_K
assert weight(D_ALL, hi * 1.01) < A_CL
check("weight at ratio 1.61", weight(D_ALL, x_of_gamma(1.61)), 34.9, 0.05)
check("weight at ratio 1.659", weight(D_ALL, x_of_gamma(1.659)), 39.1, 0.05)
for g in (1.644, 1.641, 1.629):
    assert A_CL < weight(D_ALL, x_of_gamma(g)) < A_K

# nitrogen of three atoms, atomic weight 14
check("N3 density", 3 * 14 / 2, 21, 0)
check("share of N2 for density 20, per cent", 100 * (21 - 20) / 7, 14, 0.5)

# mixtures of two monatomic elements
check("37 and 82, per cent heavier", 100 * (40 - 37) / (82 - 37), 6.7, 0.05)
check("38 and 82, per cent heavier", 100 * (2 * D_ALL - 38) / (82 - 38), 4.1, 0.05)

# Ramsay 1898: differences from the first to the third member (as printed)
series = {"F-Mn": 55 - 19, "O-Cr": 52.3 - 16, "N-V": 51.4 - 14, "C-Ti": 48.1 - 12,
          "B-Sc": 44.1 - 11, "Be-Ca": 40.1 - 9.1, "Li-K": 39.1 - 7}
check("smallest difference", min(series.values()), 31.0, 0.05)
check("largest difference", max(series.values()), 37.4, 0.05)
check("He-Ar", 40 - 4, 36, 0)

check("Mendeleev 1902 scale: 19.94 to H = 1", 19.94 / 1.008, 19.8, 0.05)
check("18.8 below that, per cent", 100 * (1 - 18.8 / (19.94 / 1.008)), 5, 0.05)

# review: the density that belongs to weight 38 with H = 1.008, and the printed differences
check("38 / 2.016", 38 / 2.016, 18.85, 0.005)
assert sorted(round(v, 1) for v in series.values()) == [31.0, 32.1, 33.1, 36.0, 36.1, 36.3, 37.4]

# exercise 6
w = (21 - 19.9) / 7
check("exercise: share of N2, per cent", 100 * w, 15.7, 0.05)
check("exercise: straight rigid", 1 + 1 / (w * 2.5 + (1 - w) * 2.5), 1.4, 1e-12)
check("exercise: bent rigid", 1 + 1 / (w * 2.5 + (1 - w) * 3), 1.342, 0.0005)
print("PASS")
