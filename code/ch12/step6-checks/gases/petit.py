"""Recompute the numbers of Petit 1818 (Ann. chim. phys. 8, pp. 293-294, heat passage; IMG pp. 293, 294).
Printed: 1 g steam at 100 C = about 1700 cm3, pressure of a 10 m water column;
work 10 m x 1700 cm3 water = 17 kg x 1 m. Latent heat = heat for 666 g water x 1 degree.
Air: c = 0.267 (Laroche and Berard) -> 666/0.267 g of air for the same heat, printed 2500 g.
Elasticity rises by 0.0375 m; volume of the 2500 g of air printed 1925 dm3; work 72.2 kg x 1 m;
'plus que quadruple'."""
vap_cm3, col_m = 1700, 10.0
w_vap = vap_cm3 / 1000 * col_m           # kg x m (1 cm3 water = 1 g)
print("steam work kg*m: %.2f  (printed 17)" % w_vap)
m_air = 666 / 0.267
print("air mass g: %.1f  (printed 2500)" % m_air)
dp = col_m / 267
print("elasticity rise m: %.5f  (printed 0.0375; 10 m / 267)" % dp)
vol = 1925                                # dm3 printed
print("air work kg*m with printed 1925 dm3 and 10 m/267: %.2f" % (vol * dp))
w_air = vol * 0.0375
print("air work with printed 0.0375 m: %.2f  (printed 72.2)" % w_air)
print("air volume 2500 g x 770 cm3/g = %.0f dm3 (printed 1925; 1925/2500 = %.3f dm3/g)" % (2.5 * 770, 1925 / 2500))
print("ratio air/steam: %.2f  (printed: 'plus que quadruple')" % (w_air / w_vap))
bad = []
if abs(w_vap - 17) > 0.05: bad.append("steam")
if abs(m_air - 2500) > 10: bad.append("air mass")
if abs(w_air - 72.2) > 0.1: bad.append("air work")
if w_air / w_vap < 4: bad.append("ratio")
print(("FLAG " + ", ".join(bad)) if bad else "PASS")
# paddle wheel: Mu^2 - Mx^2 - M(u-x)^2 is maximal at x = u/2, value Mu^2/2
best = max((1 - x * x - (1 - x) ** 2, x) for x in [i / 100000 for i in range(100001)])
print("paddle wheel: max at x = %.4f u, value %.4f u^2" % (best[1], best[0]))
