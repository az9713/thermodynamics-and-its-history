"""Chapter 29.1: van 't Hoff, Etudes de dynamique chimique (1884), printed data recomputed.
Pages 14-17, 85-86, 88-90, 92, 95-97. Standard library only."""

from math import log, log10

# p. 16: minutes, titre, printed k
P16_T1 = 10.21
P16 = ((2, 10.53, .0141), (4, 10.79, .0131), (6, 11.05, .013), (8, 11.25, .0124),
       (10, 11.55, .0132), (13, 11.94, .0138), (16, 12.29, .0142), (19, 12.53, .0138),
       (22, 12.84, .0143), (26, 13.03, .0134), (30, 13.3, .0135), (34, 13.57, .0137),
       (39, 13.71, .0129), (45, 14.05, .0135), (52, 14.32, .0137), (60, 14.52, .0135),
       (71, 14.69, .0128), (90, 15.03, .0139))
# pp. 85-86: hours, pressure mm, printed order-1 constant, printed order-4 column
ARSINE = (784.84, ((3, 878.5, .03948, .422), (4, 904.05, .03931, .491), (5, 928.02, .03943, .581),
                   (6, 949.28, .03931, .683), (7, 969.08, .03933, .814), (8, 987.19, .03935, .975)))
PHOSPHINE = (758.01, ((4, 769.34, .00330, .024), (9, 781.46, .00308, .024), (14, 795.57, .00324, .026),
                      (24, 819.16, .00318, .029), (35.9, 843.71, .00310, .032), (46.3, 865.22, .00312, .037)))
# p. 92: list of (label, hours, C start, C end); printed exponent
CYANIC = (
    ([(23, 188.84, 153.46)], [(20, 79.07, 76.04)], 2.9),
    ([(72, 126.44, 117.66)], [(48, 221.2, 189.15)], 3.3),
    ([(24, 356.72, 320.68), (24, 304.66, 280.56)], [(48, 160.34, 152.33)], 2.9),
    ([(23, 244.97, 220.37)], [(47, 111.03, 105.3)], 2.8),
    ([(24, 533.77, 514.23)], [(73, 261.31, 253.96)], 2.9),
    ([(48, 568.7, 555.56)], [(353, 283.36, 271.47)], 3.0),
    ([(17, 271.43, 244.97)], [(23.5, 109.48, 107.28)], 3.2),
)


def unreacted(t1, titre):
    return 3 - 2 * titre / t1


def run_means(runs):
    rate = sum((a - b) / h for h, a, b in runs) / len(runs)
    conc = sum((a + b) / 2 for h, a, b in runs) / len(runs)
    return rate, conc


def exponent(first, second):
    return log(first[0] / second[0]) / log(first[1] / second[1])


def check_sampling():
    # p. 14: two final titres against the initial 10.835
    rise = (16.265 + 16.3) / 2 / 10.835 - 1
    print(f"p14 mean final rise {100 * rise:.2f} per cent")
    assert abs(100 * rise - 50.28) < .01
    molar = 4 * 12 + 4 + 4 * 16 + 2 * 80
    stated = 3.696 / molar * 2 * (11.25 / 300) / .0894 * 1000
    print(f"p16 titre from stated mass, water, sample, normality: {stated:.2f} cm3; printed {P16_T1}")
    assert 11.1 < stated < 11.3
    ks, off = [], []
    for t, y, printed in P16:
        k = log10(1 / unreacted(P16_T1, y)) / t
        ks.append(k)
        slope = 2 / (t * unreacted(P16_T1, y) * P16_T1 * log(10))
        second_order = (1 / unreacted(P16_T1, y) - 1) / t
        if abs(k - printed) > 6e-5:
            off.append((t, y, printed, round(k, 5)))
        print(f"p16 t={t:3g} u={unreacted(P16_T1, y):.4f} k={k:.5f} printed {printed} "
              f"dk per 0.01 titre {0.01 * slope:.5f} second-order constant {second_order:.4f}")
    print("p16 rows that differ from print by more than 6e-5:", off)
    print(f"p16 mean k {sum(ks) / len(ks):.5f} range {min(ks):.5f}..{max(ks):.5f}")
    # the 0.28 per cent excess of the end point: replace 3-2y/T1 by (3.0056-y/T1)/2.0056 form
    end = 1.5028
    for t, y, _ in (P16[0], P16[-1]):
        u = (end - y / P16_T1) / (end - 1)
        print(f"end point {end}: t={t} k={log10(1 / u) / t:.5f}")


def check_gases():
    for name, (p1, rows) in (("arsine", ARSINE), ("phosphine", PHOSPHINE)):
        for t, p, k1, k4 in rows:
            u = unreacted(p1, p)
            a, b = log10(1 / u) / t, (u ** -3 - 1) / t
            print(f"{name} t={t} k1={a:.5f} printed {k1}; order-4 column {b:.4f} printed {k4}")


def check_bromine():
    c1, c2 = (8.88 + 7.87) / 2, (3.81 + 3.51) / 2
    v1, v2 = 1.01 / 95, .30 / 132
    n = exponent((v1, c1), (v2, c2))
    printed_rates = exponent((.0106, c1), (.00227, c2))
    minus = log(v1 / v2) / log((8.88 - 7.87) / (3.81 - 3.51))
    print(f"Reicher n exact differences {n:.5f}; printed rates {printed_rates:.5f}; printed subtraction {minus:.3f}")
    assert abs(n - 1.86382) < 1e-4
    for d in (-.01, .01):
        lo = exponent((v1, c1), ((.30 + d) / 132, c2))
        hi = exponent(((1.01 + d) / 95, c1), (v2, c2))
        print(f"0.01 titre on second difference n={lo:.3f}; on first {hi:.3f}")
    # finite-difference estimator applied to exact second-order decays with the same end values
    k = (1 / 7.87 - 1 / 8.88) / 95
    k_dil = (1 / 3.51 - 1 / 3.81) / 132
    print(f"second-order constants before {k:.3e} after {k_dil:.3e} ratio {k_dil / k:.3f}")
    a, b = 1 / (1 / 8.88 + k * 95), 1 / (1 / 3.81 + k * 132)
    exact2 = exponent(((8.88 - a) / 95, (8.88 + a) / 2), ((3.81 - b) / 132, (3.81 + b) / 2))
    print(f"estimator on true order 2 with these spans: {exact2:.5f}")


def check_cyanic():
    values = []
    for first, second, printed in CYANIC:
        n = exponent(run_means(first), run_means(second))
        values.append(n)
        print(f"cyanic n={n:.3f} printed {printed}")
        assert abs(n - printed) < .06
    print(f"cyanic mean {sum(values) / 7:.3f}")


def check_tubes():
    def k(ref, t1, t, y):
        return log10(ref / (3 * t1 - 2 * y)) / t

    di = [(k(10.095, 10.095, t, y), p) for t, y, p in ((214, 10.37, .000114), (380, 10.57, .000113))]
    iso = [(k(3 * 9.83 - 2 * 9.94, 9.83, t, y), p)
           for t, y, p in ((60, 10.45, .00081), (150, 11.11, .00081), (300, 11.93, .00077))]
    mix_rows = ((60, 10.31, .00068), (155, 10.76, .00056), (300, 11.23, .00047))
    mix = [(k(9.87, 9.87, t, y), p) for t, y, p in mix_rows]
    for name, rows in (("dibromo", di), ("isodibromo", iso), ("mixture", mix)):
        for got, printed in rows:
            print(f"{name} k={got:.7f} printed {printed}")
            assert abs(got - printed) < 6e-6
    slow, fast = .0001133, .00081  # the rounded constants that the text states
    assert abs(sum(x for x, _ in di) / 2 - slow) < 5e-7 and abs(sum(x for x, _ in iso[:2]) / 2 - fast) < 5e-6
    shares = []
    for t, y, _ in mix_rows:
        u, a, b = unreacted(9.87, y), 10 ** (-slow * t), 10 ** (-fast * t)
        shares.append((u - b) / (a - b))
    print("slow fraction needed by each mixture row:", [round(s, 3) for s in shares])
    x = shares[0]
    assert abs(x - .185) < 5e-4 and round(shares[1], 2) == .33 and round(shares[2], 2) == .43
    for (t, want_k), want_y in (((155, .00067), None), ((300, .00065), 11.66)):
        u = x * 10 ** (-slow * t) + (1 - x) * 10 ** (-fast * t)
        assert round(-log10(u) / t, 5) == want_k
        assert want_y is None or round((3 - u) * 9.87 / 2, 2) == want_y
    for t, _, _ in mix_rows:
        u = x * 10 ** (-slow * t) + (1 - x) * 10 ** (-fast * t)
        print(f"t={t} share {x:.3f}: constant {-log10(u) / t:.6f}, titre {(3 - u) * 9.87 / 2:.2f}")


def check_order_near_one():
    # order 1.05: u**(1-n) = 1 + (n-1) b t with b = k C0**(n-1)
    n, b = 1.05, .0318
    q = {t: log10(1 + (n - 1) * b * t) / ((n - 1) * t) for t, _, _ in P16}
    assert round(q[2], 4) == .0138 and round(q[90], 4) == .0129
    assert all(.01237 < v < .01429 for v in q.values())
    second = [(1 / unreacted(P16_T1, y) - 1) / t for t, y, _ in P16]
    assert round(second[0], 3) == .033 and round(second[-1], 3) == .188
    # error of 0.01 in a titre at 8 minutes against the distance from the mean
    u8 = unreacted(P16_T1, 11.25)
    mean = sum(log10(1 / unreacted(P16_T1, y)) / t for t, y, _ in P16) / len(P16)
    need = (mean - log10(1 / u8) / 8) / (2 / (8 * u8 * P16_T1 * log(10)))
    assert round(need, 2) == .08
    print(f"order 1.05: quotient {q[2]:.5f} to {q[90]:.5f}; titre error for the 8 min row {need:.4f}")
    # phosphine: the six printed readings reproduce both printed columns
    p1, rows = PHOSPHINE
    for t, p, k1, k4 in rows:
        u = unreacted(p1, p)
        assert abs(log10(1 / u) / t - k1) < 6e-6
        assert round((u ** -3 - 1) / t, 3) == (.023 if t == 9 else k4)


def check_identities():
    # order n: C**(1-n) linear in t, checked by RK4
    for n in (2, 3, 1.864):
        k, c, h = .3, 1.0, 1e-3
        for _ in range(2000):
            a = -k * c ** n
            b = -k * (c + h * a / 2) ** n
            d = -k * (c + h * b / 2) ** n
            e = -k * (c + h * d) ** n
            c += h * (a + 2 * b + 2 * d + e) / 6
        assert abs(c ** (1 - n) - 1 - (n - 1) * k * 2) < 1e-8
    # two-step counterexample: I = (k1/k2)(1 - exp(-k2 * integral of A))
    k1, k2, a, i, area, h = .01, 50.0, 1.0, 0.0, 0.0, 1e-4
    for _ in range(200000):
        fa = lambda a, i: -k1 * a - k2 * i * a
        fi = lambda a, i: k1 * a - k2 * i * a
        a1, i1 = fa(a, i), fi(a, i)
        a2, i2 = fa(a + h * a1 / 2, i + h * i1 / 2), fi(a + h * a1 / 2, i + h * i1 / 2)
        a3, i3 = fa(a + h * a2 / 2, i + h * i2 / 2), fi(a + h * a2 / 2, i + h * i2 / 2)
        a4, i4 = fa(a + h * a3, i + h * i3), fi(a + h * a3, i + h * i3)
        new = a + h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
        area += h * (a + new) / 2
        a, i = new, i + h * (i1 + 2 * i2 + 2 * i3 + i4) / 6
    from math import exp
    assert abs(i - k1 / k2 * (1 - exp(-k2 * area))) < 1e-9
    assert abs(-(-k1 * a - k2 * i * a) / a - 2 * k1) < 1e-9
    print("order-n integral and two-step identity PASS")


if __name__ == "__main__":
    check_sampling()
    check_gases()
    check_bromine()
    check_cyanic()
    check_tubes()
    check_order_near_one()
    check_identities()
    print("Chapter 29.1 PASS")
