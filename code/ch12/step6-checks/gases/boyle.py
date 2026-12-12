"""Boyle table, Arago and Dulong 1830, p. 89, IIIe serie (IA s3id13208120 leaf 93, rotated).
p in cm Hg, V observed, V calculated, all as printed. Temperature 13 C ('id.' for the rest).
Recompute: Vcalc = 501.3*76/p (first row is the reference), and the spread of p*V."""
B3 = [(76, 501.3, None), (361.248, 105.247, 105.47), (375.718, 101.216, 101.412), (381.228, 99.692, 99.946),
      (462.518, 82.286, 82.380), (500.078, 76.095, 76.198), (573.738, 66.216, 66.417), (859.624, 44.308, 44.325),
      (999.236, 37.851, 38.132), (1262.000, 30.119, 30.192), (1324.506, 28.664, 28.770), (1466.736, 25.885, 25.978),
      (1653.49, 22.968, 23.044), (1658.44, 22.879, 22.972), (1843.85, 20.547, 20.665), (2023.666, 18.833, 18.872),
      (2049.868, 18.525, 18.588)]
pv = [p * v for p, v, c in B3]
print("p*V min %.0f max %.0f ratio max/min %.4f" % (min(pv), max(pv), max(pv) / min(pv)))
nb = 0
for p, v, c in B3[1:]:
    cc = 501.3 * 76 / p
    bad = abs(cc - c) > 0.01 + 0.0005 * c
    nb += bad
    print(("FLAG " if bad else "ok   ") + f"p={p}: Vcalc printed {c} recomputed {cc:.3f}; Vobs {v}; pV {p*v:.0f}")
print("FLAGS", nb)
print("PASS" if nb == 0 else "DONE with FLAGs")
