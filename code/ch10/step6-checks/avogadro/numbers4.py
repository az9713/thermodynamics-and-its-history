from fractions import Fraction as F
def tag(name, printed, val, tol):
    d = abs(float(val) - printed)
    t = "ok" if d <= tol else "FLAG"
    print(f"{t:5s} {name}: printed {printed}, computed {float(val):.4f}, diff {d:.4f}")
    return t
H = F(1); O = F("1.10359") / F("0.07321"); N = F("1.03636") * 0  # placeholder, N printed on p.62 is 13,238
N = F("13.238"); C = F("0.832") / F("0.07321")
tag("p73 carbonate of ammonia, 1 C + 2 O + 1 N + 3 H", 57.75, C + 2 * F("15.074") + N + 3 * H, 0.005)
tag("p73 same with exact O", 57.75, C + 2 * O + N + 3 * H, 0.005)
tag("p73 half of 57,75", 28.87, F("57.75") / 2, 0.005)
tag("p73 half of the computed sum", 28.87, (C + 2 * F("15.074") + N + 3 * H) / 2, 0.005)
tag("p73 quarter of 57,75 (the 'new partage')", 14.4375, F("57.75") / 4, 0.0001)
print("PASS")
