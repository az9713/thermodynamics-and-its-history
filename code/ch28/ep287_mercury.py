"""Recompute every number of section 28.7 (Kundt and Warburg, mercury vapour, 1876).

Input rows: step6-checks/heats/mercury.csv (Annalen 157, p. 367).
The Q column (p. 365) and the two node lists (p. 363) are typed below from the page images.
Output is ASCII only. The last line is PASS or the script stops at an assert.
"""

import csv
from fractions import Fraction
from itertools import product
from math import isclose, sqrt
from pathlib import Path
from statistics import mean, stdev

CSV = Path(__file__).resolve().parent / "step6-checks" / "heats" / "mercury.csv"
D_HG = 6.9783  # Dumas, p. 360
ROENTGEN = 1.405

# p. 365: mercury-thermometer reading Q for trials 1..16
Q = [286.0, 290.2, 295.5, 333.5, 335.0, 330.5, 342.0, 342.5,
     338.8, 350.5, 341.5, 328.3, 338.5, 338.0, 346.5, 340.5]
LQ365 = [-10.6, 2.9, 4.8, -3.1, 2.8, 9.9, -1.0, 0.4,
         4.6, 5.8, -8.5, 6.1, -2.6, -0.4, -2.2, -0.2]
K365 = [1.685, 1.668, 1.653, 1.664, 1.669, 1.651, 1.671, 1.673,
        1.662, 1.675, 1.678, 1.644, 1.664, 1.665, 1.681, 1.667]

# p. 363: half wavelengths in mercury vapour, mm
NODES_A = [21.0, 20.8, 20.9, 20.9, 21.6, 21.2, 21.4, 20.6, 21.6, 21.2, 20.9, 21.0, 20.9,
           21.4, 21.2, 20.4, 21.9, 21.3, 21.4, 21.6, 20.8, 20.6, 21.1, 21.3, 21.0]
NODES_B = [18.3, 20.8, 19.9, 19.5, 20.4, 19.9, 20.9, 19.7,
           20.9, 20.0, 19.1, 19.9, 20.4, 19.6, 19.7, 18.8]


def ratio(t, l, th, lh, logd):
    return (lh / l) ** 2 * D_HG / 10 ** (logd - 10) * (273 + t) / (273 + th)


def pct(x):
    return 100 * x


def stats(label, xs):
    s = stdev(xs)
    print(f"  {label:<14} n={len(xs):2d} mean={mean(xs):.7f} SD={s:.7f} SE={s / sqrt(len(xs)):.7f}")
    return mean(xs), s


def slope_and_r(xs, ys):
    mx, my = mean(xs), mean(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sxy / sxx, sxy / sqrt(sxx * syy)


def main():
    with CSV.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert [int(r["trial"]) for r in rows] == list(range(1, 17))
    cols = ("air_c", "air_half_mm", "mercury_c", "mercury_half_mm", "printed_log_d")
    inputs = [tuple(float(r[c]) for c in cols) for r in rows]
    printed = [float(r["printed_gamma_ratio"]) for r in rows]
    kprime = [float(r["printed_gamma_hg"]) for r in rows]
    starred = [r["preliminary"] == "1" for r in rows]

    print("1. Maxwell and the classical counts")
    nplus = 2 / (1.408 - 1)
    print(f"  n+e from 1.408: {nplus:.5f}")
    for total in (3, 6):
        print(f"  n+e={total}: ratio={1 + 2 / total:.4f}")
    cases = [1 + Fraction(2, f) for f in (3, 5, 7, 6)]
    print("  5/3, 7/5, 9/7, 4/3:", ", ".join(str(c) for c in cases))
    assert cases == [Fraction(5, 3), Fraction(7, 5), Fraction(9, 7), Fraction(4, 3)]
    assert Fraction(6) * (1 + Fraction(1, 6)) == 7
    print(f"  9/7={9 / 7:.3f}")

    print("2. Kundt-Warburg formula (3), n atoms, eps=(1/R) dphi/dtau")
    for n, eps in ((2, Fraction(0)), (2, Fraction(1)), (3, Fraction(1, 2))):
        dh_over_dk = n + Fraction(2, 3) * eps
        k = 1 + Fraction(2, 3) / dh_over_dk
        with2 = Fraction(2 + 3 * n + 2 * eps, 1) / (3 * n + 2 * eps)
        asprinted = Fraction(2 + 3 * n + eps, 1) / (3 * n + eps)
        assert k == with2 and (k == asprinted) == (eps == 0)
        print(f"  n={n} eps={eps}: from (1a) k={k}; printed form k={asprinted}")

    print("3. Row 1 and the air density")
    t, l, th, lh, logd = inputs[0]
    print(f"  T={273 + t:.1f} T'={273 + th:.1f} d={10 ** (logd - 10):.6f} "
          f"l'/l={lh / l:.6f} (l'/l)^2={(lh / l) ** 2:.6f} d'/d={D_HG / 10 ** (logd - 10):.5f} "
          f"T/T'={(273 + t) / (273 + th):.6f} ratio={ratio(*inputs[0]):.6f}")
    humid = [1 - 10 ** (v[4] - 10) for v in inputs]
    print(f"  1-d over the 16 rows: {pct(min(humid)):.2f}% to {pct(max(humid)):.2f}%")

    print("4. Row recomputation (check 1) and printed digits (check 2)")
    steps = (0.05, 0.005, 0.05, 0.005, 0.000005)
    residual, ok, half = [], [], []
    for i, (v, p) in enumerate(zip(inputs, printed), 1):
        rc = ratio(*v)
        ends = [ratio(*(a + s * h for a, s, h in zip(v, signs, steps)))
                for signs in product((-1, 1), repeat=5)]
        lo, hi = min(ends), max(ends)
        residual.append(rc - p)
        half.append((hi - lo) / 2)
        if hi >= p - 0.00005 and lo <= p + 0.00005:
            ok.append(i)
        print(f"  {i:2d} printed={p:.4f} recomputed={rc:.6f} diff={rc - p:+.6f} "
              f"interval={lo:.6f}..{hi:.6f}")
    print(f"  half width of the digit interval: {min(half):.4f} to {max(half):.4f}")
    print(f"  row 13 l' digit range: {inputs[12][3] - 0.005:.3f} to {inputs[12][3] + 0.005:.3f}")
    others = max(abs(x) for i, x in enumerate(residual) if i != 12)
    print(f"  row 13 diff={residual[12]:+.6f}; largest other |diff|={others:.6f}")
    need = inputs[12][3] * sqrt(printed[12] / ratio(*inputs[12]))
    print(f"  row 13: l' alone would have to be {need:.3f} mm")
    print(f"  rows whose digit interval admits the printed value: {len(ok)} of 16")
    wlo, whi = (kprime[12] - 0.00005) / ROENTGEN, (kprime[12] + 0.00005) / ROENTGEN
    print(f"  row 13 witness: k'={kprime[12]:.4f} / 1.405 gives {wlo:.5f}..{whi:.5f}; 1.405*{printed[12]}={ROENTGEN * printed[12]:.5f}")
    assert not wlo <= ratio(*inputs[12]) <= whi
    assert len(ok) == 16 and others < 0.0001 and isclose(residual[12], 0.000973, abs_tol=2e-6)

    print("5. Scatter between runs (check 3)")
    m1 = stats("apparatus I", printed[:10])[0]
    m2 = stats("apparatus II", printed[10:15])[0]
    ma, sa = stats("all 16", printed)
    s_st = stats("starred", [p for p, s in zip(printed, starred) if s])[1]
    s_un = stats("unstarred", [p for p, s in zip(printed, starred) if not s])[1]
    print(f"  range {min(printed):.4f}..{max(printed):.4f}; SD/mean={pct(sa / ma):.2f}%; "
          f"SE/mean={pct(sa / 4 / ma):.2f}%")
    assert s_un > s_st and sum(starred) == 7
    assert round(m1, 4) == 1.1865 and round(m2, 4) == 1.1860 and round(ma, 3) == 1.186
    diffk = [abs(k - ROENTGEN * p) for k, p in zip(kprime, printed)]
    print(f"  largest |k' - 1.405*ratio| = {max(diffk):.6f}")
    print(f"  k' means: I={mean(kprime[:10]):.5f} II={mean(kprime[10:15]):.5f} all={mean(kprime):.5f}")
    assert max(diffk) < 0.00015
    assert all(abs(a - b) <= 0.00051 for a, b in zip(K365, kprime))

    print("6. The authors' error sizes")
    print(f"  l off by 1/3%: ratio off by {pct((1 + 1 / 300) ** 2 - 1):.2f}%")
    print(f"  l' and l both 1/3%, quadrature: {pct(2 * sqrt(2) / 300):.2f}%")
    for dt in (1, 2):
        e = [dt / (273 + v[0]) for v in inputs]
        print(f"  air temperature off by {dt} K: {pct(min(e)):.3f}% to {pct(max(e)):.3f}%")
    five = [5 / (273 + v[2] + 5) for v in inputs]
    print(f"  mercury temperature +5 K: -{pct(min(five)):.3f}% to -{pct(max(five)):.3f}%")

    print("7. Two thermometers in the box (p. 365)")
    lq = [round(v[2] - q, 1) for v, q in zip(inputs, Q)]
    for i, (v, q, d, k) in enumerate(zip(inputs, Q, lq, K365), 1):
        print(f"  {i:2d} Q={q:.1f} L={v[2]:.1f} L-Q={d:+.1f} k'={k:.3f}")
    print(f"  |L-Q|>=8 trials: {[i for i, d in enumerate(lq, 1) if abs(d) >= 8]}; "
          f"mean |L-Q|={mean(map(abs, lq)):.2f}")
    assert lq == LQ365  # the printed L-Q column equals L minus Q
    slope, r = slope_and_r(lq, printed)
    expected = -mean(p / (273 + v[2]) for p, v in zip(printed, inputs))
    print(f"  slope of ratio on L-Q: {slope:.6f} per K; r={r:.3f}; "
          f"slope if L-Q were all error in L: {expected:.6f} per K")
    with_q = [p * (273 + v[2]) / (273 + q) for p, v, q in zip(printed, inputs, Q)]
    mq, sq = stats("ratios with Q", with_q)
    print(f"  k' with Q and 1.405: {ROENTGEN * mq:.4f}")

    print("8. Saturation pressures by Gay-Lussac (p. 361)")
    for label, p0, t0, temps in (("I", 159, 281, (300, 350)), ("II", 369, 320, (333, 346))):
        ps = [p0 * (273 + x) / (273 + t0) for x in temps]
        print(f"  apparatus {label}: {ps[0]:.1f} to {ps[1]:.1f} mm at {temps[0]} to {temps[1]} C")

    print("9. The two node lists (p. 363)")
    for label, xs, pm in (("list 1", NODES_A, 21.12), ("list 2", NODES_B, 19.84)):
        m, s = mean(xs), stdev(xs)
        print(f"  {label}: n={len(xs)} mean={m:.4f} (printed {pm}) SD={s:.3f} mm "
              f"SE={s / sqrt(len(xs)):.3f} mm = {pct(s / sqrt(len(xs)) / m):.2f}%")
    b = NODES_B[1:]
    print(f"  list 2 without 18.3: mean={mean(b):.4f} SD={stdev(b):.3f}")
    assert len(NODES_A) == 25 and len(NODES_B) == 16 and round(mean(NODES_A), 2) == 21.12

    print("10. From the ratio to mercury (p. 368)")
    spans = []
    for name, kair, kp in (("Regnault", 1.3945, 1.655), ("Moll/van Beek", 1.4130, 1.676),
                           ("Roentgen", 1.405, 1.666)):
        lo, hi = (kp - 0.0005) / kair, (kp + 0.0005) / kair
        spans.append((lo, hi))
        print(f"  {name}: 1.186*{kair}={1.186 * kair:.6f} (printed {kp}); "
              f"working ratio {lo:.5f}..{hi:.5f}")
    assert spans[0][0] > spans[2][1]
    print(f"  5/3-1.666={5 / 3 - 1.666:.5f}, relative {pct((5 / 3 - 1.666) / (5 / 3)):.3f}%")
    for kp in (1.666, 1.6663):
        print(f"  c_Hg from k'={kp}: {0.1690 * (1.405 - 1) / (kp - 1):.5f}")
    print(f"  ratio needed for 7/5 with k=1.405: {1.4 / 1.405:.4f}")
    for g in (1.655, 1.666, 1.676):
        print(f"  gamma={g}: m(1+kappa)=2/(gamma-1)={2 / (g - 1):.3f}")

    print("11. Air-thermometer formula, round trip")
    alpha, g = 0.003665, 0.0000256  # alpha is a trial value; p. 364 prints only g
    p1, t1, t2, V, v, tprime = 760.0, 20.0, 25.0, 346.0, 3.69, 340.0
    P = (p1 * (V + v) / (1 + alpha * t1)) / (V * (1 + g * tprime) / (1 + alpha * tprime)
                                             + v / (1 + alpha * t2))
    brace = P / (1 + alpha * t2) - p1 / (1 + alpha * t1)
    back = (P - p1 / (1 + alpha * t1) + v / V * brace) / (
        alpha * (p1 / (1 + alpha * t1) - v / V * brace) - g * P)
    print(f"  chosen t'={tprime}, formula returns {back:.6f}")
    assert isclose(back, tprime)
    print(f"  v/V: {pct(3.69 / 346):.2f}% and {pct(5.31 / 340):.2f}%")

    print("12. Rounded forms used in the text")
    print(f"  1.186*1.3945={1.186 * 1.3945:.3f}; 9/7={9 / 7:.2f}; starred SD={s_st:.4f}; SD with Q={sq:.5f}")
    print(f"  slope={slope:.5f}; r={r:.3f}; full-error slope={expected:.5f}; 2/T max={pct(max(2 / (273 + v[0]) for v in inputs)):.2f}%")
    print(f"  1.186*1.405={1.186 * ROENTGEN:.5f}")

    print("PASS")


if __name__ == "__main__":
    main()
