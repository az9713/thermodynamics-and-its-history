"""Comptes rendus tome 7 (1838), pp. 871-877 (IA ComptesRendusAcademieDesSciences0007, OCR only, not compared with images).
Check the arithmetic inside the table: hydrogen 2 H2 + O2: heat per litre of O2 = 2 x heat per litre of H2;
marsh gas CH4 + 2 O2: heat per litre of O2 = heat per litre of gas / 2.
Pairs are (litre of gas, litre of oxygen) as OCR prints them; a digit that OCR reads badly is flagged."""
H = [(3120, 6240), (3118, 6236), (3108.6, 6211.2), (3111.3, 6022.6), (3075.3, 6150.6)]
M = [(9481.5, 4740.7), (9604.2, 4802.1), (9317, 4658.5), (9948, 4974)]
bad = 0
for g, o in H:
    c = 2 * g
    f = abs(c - o) > 1.0
    bad += f
    print(("FLAG " if f else "ok   ") + f"H2 {g} -> O2 printed {o}, 2xH2 {c:.1f}, diff {o - c:+.1f}")
for g, o in M:
    c = g / 2
    f = abs(c - o) > 1.0
    bad += f
    print(("FLAG " if f else "ok   ") + f"CH4 {g} -> O2 printed {o}, CH4/2 {c:.2f}, diff {o - c:+.2f}")
print("equal volumes (Hess law 2): H2 3120 per litre; CO 3069, 3120, 3202 per litre (printed)")
print("mean CO %.0f ; mean H2 %.0f ; CO/H2 %.3f" % (sum([3069, 3120, 3202]) / 3, sum(g for g, o in H) / 5, (sum([3069, 3120, 3202]) / 3) / (sum(g for g, o in H) / 5)))
print("FLAGS", bad)
print("PASS" if bad == 0 else "DONE with FLAGs (OCR digit errors; see report)")
