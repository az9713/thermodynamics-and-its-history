"""Checks for Ch38 task coldmeasure. Reads values.csv, writes nothing. Last line PASS."""
import csv, math, os

R = 1.985  # cal/(mol K), Nernst's value
ROWS = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "values.csv"), encoding="utf-8")))


def num(s):
    try:
        return float(s)
    except ValueError:
        return None  # interval such as 42.7-66.2


def pts(el, src):
    out = []
    for r in ROWS:
        t = num(r["T"])
        if r["element"] == el and r["source"] == src and t is not None:
            out.append((t + 273 if r["unit"] == "C" else t, float(r["atomic_heat"])))
    return out


def ein(bv, t):
    x = bv / t
    if x > 500:
        return 0.0
    return 3 * R * x * x * math.exp(-x) / (-math.expm1(-x)) ** 2


def nl(bv, t):  # Nernst-Lindemann two-term
    return 0.5 * (ein(bv, t) + ein(bv / 2, t))


def fit(f, data, lo, hi, rel=False):
    def cost(b):
        return sum(((f(b, t) - c) / (c if rel else 1)) ** 2 for t, c in data)
    best = min((lo + 0.5 * i for i in range(int((hi - lo) / 0.5) + 1)), key=cost)
    rms = math.sqrt(sum((f(best, t) - c) ** 2 for t, c in data) / len(data))
    return best, rms


print("1. Recompute the calculated columns of paper V (printed, recomputed)")
# (label, function, {T: printed calc}, tolerance)
V = [
    ("I Cu Einstein 240", lambda t: ein(240, t), {88: 3.31, 33.4: .234, 23.5: .023}),
    ("II KCl Einstein 217.8", lambda t: ein(217.8, t), {86: 3.54, 52.8: 1.70, 30.1: .235, 22.8: .039}),
    ("II KCl Einstein 168", lambda t: ein(168, t), {86: 4.37, 52.8: 2.72, 30.1: .70, 22.8: .20}),
    ("III Cu 320", lambda t: nl(320, t), {88: 3.37, 87: 3.35, 33.4: .600, 27.7: .313, 23.5: .155}),
    ("IV Al 405", lambda t: nl(405, t), {88.3: 2.61, 86: 2.52, 83: 2.42, 35.1: .314, 32.4: .228}),
    ("V Ag 222", lambda t: nl(222, t), {77: 4.06, 53.8: 2.95, 51.4: 2.79, 45.5: 2.41, 42.9: 2.21, 39.1: 1.91, 35: 1.58}),
    ("VI Pb 92", lambda t: nl(92, t), {90.2: 5.65, 85.5: 5.61, 38.1: 4.51, 36.8: 4.43, 28.3: 3.72, 23: 3.06}),
    ("VII C 1940", lambda t: nl(1940, t), {1169: 5.19, 413: 2.53, 358: 2.07, 331: 1.82, 306: 1.59, 284: 1.37, 262: 1.16,
                                           232: .87, 222: .78, 220: .74, 209: .65, 205: .62, 92: .009, 88: .006, 42: 0, 30: 0}),
    ("VIII KCl 232.4+203.2", lambda t: (nl(232.4, t) + nl(203.2, t)) / 2,
     {86: 4.40, 76.6: 4.10, 70: 3.85, 63.2: 3.57, 57.6: 3.25, 52.8: 2.96, 48.3: 2.67, 39: 1.98, 33.7: 1.53, 30.1: 1.23, 26.9: .70, 22.8: .61}),
    ("IX NaCl 265.2+309.3", lambda t: (nl(265.2, t) + nl(309.3, t)) / 2,
     {83.4: 3.61, 81.4: 3.47, 69: 2.94, 67.5: 2.87, 28: .48, 25.5: .34, 25: .32}),
]
bad = []
for label, f, tab in V:
    off = [(t, p, round(f(t), 3)) for t, p in tab.items() if abs(f(t) - p) > max(0.03, 0.015 * p)]
    worst = max(abs(f(t) - p) for t, p in tab.items())
    print(f"   {label:24s} rows {len(tab):2d} worst |diff| {worst:.3f}  off: {off}")
    bad += [(label, t) for t, _, _ in off]
print("   rows outside max(0.03, 1.5%):", bad)
assert bad == [("VIII KCl 232.4+203.2", 26.9), ("IX NaCl 265.2+309.3", 83.4)], bad

print("2. Einstein with ONE frequency against the data (Annalen; diamond from V)")
for el, src, lo, hi in [("Cu", "A", 100, 500), ("Al", "A", 150, 600), ("Ag", "A", 80, 400), ("Pb", "A", 30, 200),
                        ("KCl", "A", 80, 400), ("NaCl", "A", 100, 500), ("Zn", "A", 80, 400), ("C", "V", 900, 2500)]:
    d = pts(el, src)
    if el in ("Ag", "Pb", "Zn", "KCl", "Cu", "Al", "NaCl"):
        d = [(t, c) for t, c in d if t < 100]  # low range: C_p - C_v is small there
    for name, f in (("Einstein", ein), ("two-term", nl)):
        b, rms = fit(f, d, lo, hi)
        over = sum(1 for t, c in d if c >= 0.1 and abs(f(b, t) - c) / c > 0.05)
        print(f"   {el:4s} n={len(d):2d} {name:8s} fit bv={b:7.1f} rms={rms:.3f} cal  points off by >5%: {over}")

print("3. Einstein anchored at the point nearest 4.4 cal; deviation at the coldest point")
ratios = {}
for el, src in [("Cu", "A"), ("Al", "A"), ("Ag", "A"), ("Pb", "A"), ("KCl", "A"), ("NaCl", "A")]:
    d = [(t, c) for t, c in pts(el, src) if t < 95]
    t1, c1 = min(d, key=lambda p: abs(p[1] - 4.4))
    t0, c0 = min(d)
    bv, _ = fit(ein, [(t1, c1)], 20, 900)
    ratios[el] = c0 / ein(bv, t0)
    print(f"   {el:4s} anchor {t1} K {c1} -> bv={bv}; at {t0} K observed {c0}, Einstein {ein(bv, t0):.3f}, ratio obs/E {ratios[el]:.2f}")
assert all(ratios[e] > 1.2 for e in ("Cu", "Al", "Ag", "KCl", "NaCl"))  # outside the stated few percent
assert 1.0 < ratios["Pb"] < 1.10  # lead: only 7 percent above Einstein at 23 K, the weakest case
print("4. Two-term fits, unweighted and relative")
for el, src, lo, hi in [("Cu", "A", 100, 500), ("C", "V", 900, 2500)]:
    d = pts(el, src)
    if el == "Cu":
        for rel in (False, True):
            print(f"   Cu two-term bv={fit(nl, d, lo, hi, rel)[0]}  Einstein bv={fit(ein, d, lo, hi, rel)[0]} relative={rel}")
    else:
        d = [(t, c) for t, c in d if t < 500]
        print(f"   C (T<500 K) two-term {fit(nl, d, lo, hi)}  Einstein {fit(ein, d, lo, hi)}")

print("5. Lindemann frequencies, III Tabelle I: nu = k*sqrt(Ts/(M V^(2/3)))")
LIN = {"Pb": (208, 600, 18.3, 1.4), "Ag": (108, 1234, 10.3, 3.3), "Zn": (65.4, 691, 9.2, 3.3), "Cu": (63.6, 1357, 7.1, 5.1),
       "Al": (27.1, 930, 10.0, 5.8), "J": (126.9, 386, 25.6, 1.4), "KCl/2": (37.2, 1051, 18.9, 4.2)}
off = []
for el, (M, Ts, Vol, printed) in LIN.items():
    nu = 2.12 * math.sqrt(Ts / (M * Vol ** (2 / 3)))
    print(f"   {el:6s} recomputed {nu:.3f}  printed {printed}")
    if abs(nu - printed) > 0.07:
        off.append(el)
assert off == ["J"], off

print("6. Arithmetic of runs and tables")
E = (0.1510 - 0.0066) * 1.586 * 0.2388 * 240
assert abs(E - 13.13) < 0.01
for dT, Eleads, printed in [(1.195, 0.14, 5.61), (1.219, 0.14, 5.50)]:
    aw = ((13.13 - Eleads) / dT - 0.13) / (396.3 / 206.9)
    print(f"   lead run: dT={dT} -> atomic heat {aw:.3f} (printed {printed})")
    assert abs(aw - printed) < 0.015
print(f"   II p.266 lead-wire term as printed 13.13*0.15/11 = {13.13 * .15 / 11:.3f} (printed 0.14); Annalen 0.12*13/11 = {.12 * 13 / 11:.3f}")
# II pp.268-269 and III p.307: MW = WC_korr / (mass/atomic weight)
BLOCKS = [(362.6, 206.9, [(10.99, 6.27), (10.65, 6.07)]),
          (327.65, 206.9, [(9.86, 6.23), (9.94, 6.27), (9.10, 5.75), (9.05, 5.72), (9.17, 5.79), (9.18, 5.80)]),
          (396.3, 206.9, [(10.71, 5.66), (10.87, 5.67), (10.98, 5.73), (10.90, 5.70), (10.84, 5.67), (10.82, 5.65), (10.74, 5.61)]),
          (293.4, 107.9, [(16.09, 5.92), (15.57, 5.73), (11.65, 4.29), (11.96, 4.40), (12.04, 4.43)]),
          (276.6, 107.9, [(9.61, 3.75), (9.54, 3.72)]),
          (392.25, 207.1, [(5.60, 2.96), (7.45, 3.93), (7.83, 4.13), (8.84, 4.67), (8.43, 4.45), (10.04, 5.30), (10.65, 5.62), (10.61, 5.61)])]
off = []
for m, aw, rows in BLOCKS:
    for wc, mw in rows:
        if abs(wc / (m / aw) - mw) / mw > 0.004:
            off.append((m, wc, mw, round(wc / (m / aw), 3)))
print(f"   II/III molar heats that do not follow from WC_korr and block mass: {off}")
assert off == [(396.3, 10.71, 5.66, 5.591)], off  # II p.269, -191 C row
# Annalen p.410 reprints the same runs (same E) with new WC_korr
for m, aw, wc, mw in [(396.3, 206.9, 10.83, 5.66), (396.3, 206.9, 10.73, 5.60), (396.3, 206.9, 10.61, 5.54),
                      (396.3, 206.9, 10.53, 5.50), (276.6, 107.9, 9.37, 3.66), (276.6, 107.9, 9.30, 3.63)]:
    assert abs(wc / (m / aw) - mw) / mw < 0.004, (m, wc, mw)
print("   Annalen re-evaluated rows: all follow from WC_korr; the 82 K row has WC_korr 10.83 where II prints 10.71")
print("7. Same Pb/Ag runs, 1910 (II) against August 1911 (Annalen)")
for el in ("Pb", "Ag"):
    old = [c for t, c in pts(el, "II")]
    new = [c for t, c in pts(el, "A")][: len(old)]
    changed = [(a, b) for a, b in zip(old, new) if a != b]
    print(f"   {el}: {len(old)} runs, changed {changed}")
assert [c for _, c in pts("Pb", "A")][:12] == [c for _, c in pts("Pb", "II")][:12]

print("8. III p.307 difference column at 36.5 K")
print(f"   (4.38-4.13)/4.13 = {100 * (4.38 - 4.13) / 4.13:+.1f}% (printed +4)")

print("9. Cp - Cv term of the Annalen, C^2*T*A, size in cal")
for el, bv, A, t in [("Cu", 321, 1.4e-5, 88), ("Cu", 321, 1.4e-5, 273), ("Pb", 95, 3.2e-5, 90), ("Pb", 95, 3.2e-5, 273)]:
    c = nl(bv, t)
    print(f"   {el} {t} K: Cv={c:.3f}  Cp-Cv={c * c * t * A:.3f}")

print("10. Every paper's values in values.csv")
for src in ("II", "III", "V", "A"):
    print(f"   {src:3s} rows: {sum(r['source'] == src for r in ROWS)}")
assert all(0 <= float(r["atomic_heat"]) <= 7 for r in ROWS)
print("PASS")
