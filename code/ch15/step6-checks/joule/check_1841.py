"""Joule 1841 (Phil. Mag. 19, pp.260-277): Exp. 1-3 (p.263, IMG leaf 279) and the table of para. 15 (p.264, IMG leaf 280). FLAG where printed and recomputed differ."""
flags = []
def cmp(label, a, b, tol):
    d = b - a; tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: first {a:.4f}  second {b:.4f}  diff {d:+.4f} ({100*d/a:+.1f} %){tag}")
# Exp.1: thin wire 3.4 deg, thick 1.3 deg (OCR '30,4' and '10,3' read as 3.4 and 1.3); resistance ratio 3.4 : 1.27 by 3 ft thin = 8 ft thick
cmp("Exp.1 heat ratio (3.4/1.3) against resistance ratio (3.4/1.27)", 3.4 / 1.3, 3.4 / 1.27, 0.0)
print("  resistance of 2 yd by '3 ft thin = 8 ft thick':", 6 / 3, "thin :", 6 / 8, "thick ->", (6 / 3) / (6 / 8), " (printed 3.4/1.27 = %.3f)" % (3.4 / 1.27))
cmp("Exp.2 heat ratio iron/copper (6/5.5) against resistance ratio (6/5.51)", 6 / 5.5, 6 / 5.51, 0.0)
cmp("Exp.3 heat ratio (4.4/2.9) against resistance ratio (4.4/3)", 4.4 / 2.9, 4.4 / 3, 0.0)
# Table of para.15: Q (degrees), heat in half an hour, heat in one hour
Q = [0.43, 0.92, 2.35, 2.61, 2.73]; half = [None, 3, 19.4, 23, 25]; col4 = [None, 2.9, 18.8, 23.2, 25.4]
hour = {0: 1.2, 1: 4.7, 4: 39.6}; col6 = {0: 1, 1: 4.55, 4: 40.0}
print("Q^2 ratios to the first row:", [round((q / Q[0]) ** 2, 2) for q in Q])
print("half hour: heat / Q^2:", [round(h / q ** 2, 3) for h, q in zip(half[1:], Q[1:])], " (constant if heat ~ Q^2)")
print("half hour: column 4 (printed ratio of squares) against Q^2 relative to the 2nd row:", [round((q / Q[1]) ** 2 * 2.9, 1) for q in Q[1:]], "printed", col4[1:])
print("hour: heat / Q^2:", {Q[i]: round(h / Q[i] ** 2, 3) for i, h in hour.items()})
print("hour: printed ratios of squares", col6, " against (Q/0.43)^2:", {Q[i]: round((Q[i] / Q[0]) ** 2, 2) for i in hour})
for i in (1, 4):
    cmp(f"hour heat ratio to row 1 against Q^2 ratio, Q = {Q[i]}", (Q[i] / Q[0]) ** 2, hour[i] / hour[0], 0.5)
cmp("hour: 39.6/4.7 against (2.73/0.92)^2", (2.73 / 0.92) ** 2, 39.6 / 4.7, 1.0)
print("  heat resolution: the rows 1.2 and 4.7 have one decimal; +-0.05 on 1.2 is +-4 per cent")
print("FLAGS:", flags)
print("PASS")
