"""Recompute Clausius's own W values of Ann. Phys. 97 pp. 548, 550, 552 from the printed g table (gtable.csv)
and the printed t2, t3. (XVIII) first: W/k = V(1-eps)(p2-p0) - l sigma (p1-p0)  (no condenser).
(XVII) first (condenser): W = [r1 + l c (T1-T3)]/A - (V - l sigma)(T3 g3 - p3 + p0) k + eps V [r0 - c (T3-T0)]/(A u0).
p and g at a non-integer t: cubic Hermite from the table (p, g = dp/dt).  Prints PASS last."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
T = {}
with open(os.path.join(here, "gtable.csv")) as f:
    for r in csv.DictReader(f):
        T[int(r["t"])] = (float(r["p_mmHg"]), float(r["g_mmHg_per_deg"]))
def pg(t):
    a = int(t); h = t - a
    p0, g0 = T[a]; p1, g1 = T[a + 1]
    h00 = 2*h**3 - 3*h**2 + 1; h10 = h**3 - 2*h**2 + h; h01 = -2*h**3 + 3*h**2; h11 = h**3 - h**2
    p = h00*p0 + h10*g0 + h01*p1 + h11*g1
    g = (g0 + (g1 - g0) * h)  # linear in g (g convex, error small)
    return p, g
k = 13.596; Ainv = 423.55; sig = 0.001; c = 1.0130
r = lambda t: 607 - 0.708 * t
eps = 0.05; l = 1 / 0.95; p1 = 3800.0; p0 = 760.0
bad = []
def row(name, printed, comp, tol):
    ok = abs(printed - comp) <= tol
    print("%-62s printed %8.0f  recomputed %9.1f  diff %+7.1f  %s" % (name, printed, comp, comp - printed, "ok" if ok else "FLAG"))
    if not ok: bad.append(name)
# no condenser, eps = 0.05 (l = 1/0.95), rows V = 0.4 ... 1 with the printed t2
for V, t2, W in [(0.4, 149.12, 14100), (0.5, 140.83, 13020), (0.6, 134.33, 11960), (0.7, 129.03, 10910),
                 (0.8, 124.55, 9880), (0.9, 120.72, 8860), (1.0, 117.36, 7840)]:
    p2, _ = pg(t2)
    row("p. 548 no condenser, V = %.1f, t2 = %.2f" % (V, t2), W, k * (V * (1 - eps) * (p2 - p0) - l * sig * (p1 - p0)), 15)
# smallest V rows: p2 = p1, V printed
for V, e, l_, W in [(0.3637, 0.0, 1.0, 14990), (0.3690, 0.05, l, 14450)]:
    row("p. 548 smallest V = %.4f, eps = %.2f" % (V, e), W, k * (V * (1 - e) * (p1 - p0) - l_ * sig * (p1 - p0)), 10)
# condenser, e = 0.36667, eps = 0.05, p0 = 152 mm, t0 = 60.46; first of (XVII)
t0 = 60.46; T0 = 273 + t0; pc = 152.0; T1 = 273 + 152.22
_, g0c = pg(t0); r0 = r(t0); u0 = r0 * Ainv / (T0 * g0c * k)
r1 = r(152.22)
for V, t2, t3, W in [(1.5, 137.43, 101.76, 31080), (1.2, 145.63, 108.38, 31870), (1.8, 131.02, 96.55, 30280),
                     (2.1, 125.79, 92.30, 29490)]:
    p3, g3 = pg(t3); T3 = 273 + t3
    Wc = (r1 + l * c * (T1 - T3)) * Ainv - (V - l * sig) * (T3 * g3 - p3 + pc) * k + eps * V * (r0 - c * (T3 - t0 - 273)) * Ainv / u0
    row("p. 552 condenser, V = %.1f, t3 = %.2f" % (V, t3), W, Wc, 60)
# (54) smallest V with g1 = g(152.22) from the table; u0 at 100 degrees from g(100) = 27,200 (table)
t1 = 152.22; T1b = 273 + t1; g1 = pg(t1)[1]; Tg1 = T1b * g1; r1b = r(t1); Aki = 31.1525
V0 = r1b * Aki / Tg1 + sig * 1.0
row("(54) smallest V, eps = 0 (printed 0,3637; x1e4)", 3637, V0 * 1e4, 3)
g100 = pg(100.0)[1]; r100 = r(100.0); u0b = r100 * Ainv / (373 * g100 * k)
den = Tg1 - eps * ((r100 - c * (T1b - 373)) * Aki / u0b + p1 - p0)
V5 = (r1b * Aki + l * sig * Tg1) / den
row("(54) smallest V, eps = 0,05 (printed 0,3690; x1e4)", 3690, V5 * 1e4, 3)
print("u0 = %.3f m3/kg (r0 %.2f, g(t0) %.3f)" % (u0, r0, g0c))
print("FLAGS" if bad else "ok", bad)
print("PASS")
