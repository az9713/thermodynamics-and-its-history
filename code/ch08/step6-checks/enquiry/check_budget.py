"""Recompute the printed numbers of the heat budgets in Rumford 1804 (Phil. Trans. 94), pp. 98-101, 137-146, 162-163.
Each line: label, printed value, computed value. FLAG when they differ by more than the rounding of the printed digits. PASS printed last."""
import math

flags = []
def chk(label, printed, computed, tol):
    ok = abs(printed - computed) <= tol
    print(("ok   " if ok else "FLAG ") + f"{label}: printed {printed}, computed {computed:.6g}")
    if not ok: flags.append(label)

# pp. 98-99 (varnish and ends budget)
chk("p.99 5885 x 55.5 / 45.5 (printed 7015)", 7015, 5885 * 55.5 / 45.5, 1)
chk("p.99 10000 - 7015 (printed 2985)", 2985, 10000 - 7015, 0.5)
chk("p.100 2985 x 36.125 / 55.5 (printed 1942; time is 36 1/8 on the image)", 1942, 2985 * 36.125 / 55.5, 1)
chk("p.100 8058 x 55.5 / 7015 (printed 63 3/4)", 63.75, 8058 * 55.5 / 7015, 0.05)
chk("p.100 8373 x 55.5 / 7015 (printed 66 1/4)", 66.25, 8373 * 55.5 / 7015, 0.05)
chk("p.100 10000 - 1942 (printed 8058)", 8058, 10000 - 1942, 0.5)
chk("p.100 36 1/8 : 63 3/4 as ? : 10000 (printed 5654)", 5654, 36.125 / 63.75 * 10000, 1)
chk("p.100 10000 - 1627 (printed 8373)", 8373, 10000 - 1627, 0.5)
chk("p.100 30.25/66.25 x 10000 (printed 4566)", 4566, 30.25 / 66.25 * 10000, 1)
# surface numbers p. 140
chk("p.140 4 x 3.14159 (printed 12.4263)", 12.4263, 4 * 3.14159, 0.0001)
chk("p.140 74.5581 / 12.4263 (printed 6)", 6, 74.5581 / 12.4263, 0.001)
chk("p.140 74.5581 / (4 x 3.14159) (printed 6)", 6, 74.5581 / (4 * 3.14159), 0.01)
print("note: cylinder total surface 4 in dia x 4 in high: side", 4 * math.pi * 4, "+ bottom", math.pi * 4, "+ top", math.pi * 4, "=", 4 * math.pi * 4 + 2 * math.pi * 4)
chk("p.140 23.5 / 3 min -> 7 min 50 s", 7 + 50 / 60, 23.5 / 3, 0.001)
chk("p.141 6 x 7 min 50 s (printed 47 min)", 47, 6 * (7 + 50 / 60), 0.001)
chk("p.141 39.5/47 x 10000 (printed 8404)", 8404, 39.5 / 47 * 10000, 0.5)
chk("p.141 10000 - 8404 (printed 1396)", 1396, 10000 - 8404, 0.5)
chk("p.139 1995 s / 2370 s (printed 0.84177)", 0.84177, 1995 / 2370, 0.000005)
chk("p.139 33 min 15 s in seconds (printed 1995)", 1995, 33 * 60 + 15, 0)
chk("p.139 39 min 30 s in seconds (printed 2370)", 2370, 39 * 60 + 30, 0)
# p. 141-142
chk("p.141/142 1396 x 33.25/39.5 (printed 1175)", 1175, 1396 * 33.25 / 39.5, 1)
chk("p.142 10000 - 1175 (printed 8825)", 8825, 10000 - 1175, 0.5)
v = 8825 / 8404 * 39.5 / 33.25
chk("p.142 (8825/8404) x (39.5/33.25) vs 10000/8025 (printed ratio)", 10000 / 8025, v, 0.002)
print(f"     (compound ratio computed {v:.4f}; 5 to 4 is 1.25; 10000/8025 is {10000/8025:.4f})")
# p. 145-146 (air share)
chk("p.145 10000 - 1081 (printed 9199)", 9199, 10000 - 1081, 0.5)
chk("p.145 10000 - 1046 (printed 9954)", 9954, 10000 - 1046, 0.5)
chk("p.145 line 'it is 38.5 min to 9919 as 37.25 min to 9597': 9919 x 37.25/38.5", 9597, 9919 * 37.25 / 38.5, 1)
chk("p.146 9954 - 9597 (printed 357)", 357, 9954 - 9597, 0.5)
chk("p.146 9597/357 (printed 27)", 27, 9597 / 357, 0.5)
# pp. 162-163 sphere
chk("p.162 18^2 / 9^2 (printed 4)", 4, 18**2 / 9**2, 0)
chk("p.162 324/81", 4, 324 / 81, 0)
print("FLAGS:", len(flags))
for f in flags: print("  -", f)
print("PASS")

