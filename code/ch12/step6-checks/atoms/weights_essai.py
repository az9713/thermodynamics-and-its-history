# Memoir of 1819 (p. 403) against Berzelius, Essai sur la theorie des proportions chimiques (Paris, Mequignon-Marvis, 1819),
# section "Exposition de la maniere dont le poids de l'atome de chaque corps simple a ete determine" (paragraph numbers as printed;
# printed pages by IA b29298660, leaf = page + 20; OCR of the paragraphs; p. 142 Ni and Co compared with the image).
# Scale of the Essai: oxygen atom = 100 (the Essai prints e.g. "100 p. d'oxigene"); a division by 100 is arithmetic.
from fractions import Fraction as F
memoir = {"Soufre":"2.011","Bismuth":"13.30","Plomb":"12.95","Or":"12.43","Platine":"11.16","Etain":"7.35","Argent":"6.75",
          "Zinc":"4.03","Tellure":"4.03","Cuivre":"3.957","Nickel":"3.69","Fer":"3.392","Cobalt":"2.46"}
# (value printed in the Essai, paragraph, printed page, condition printed)
essai = {
 "Soufre":  ("201.166","2 (sulfur)","123-124 (OCR)","S + 3 O in sulphuric acid"),
 "Bismuth": ("1773.8","31","143","oxide with 2 atoms of oxygen"),
 "Plomb":   ("2589.00","33","144","oxides with 2, 3, 4 atoms of oxygen"),
 "Or":      ("2486.0","24","137","if three atoms of oxygen"),
 "Platine": ("1215.226","23","136","if the atoms are combined one to one (and 'moitie moins' if Davy's oxide is confirmed)"),
 "Etain":   ("1470.68","32","143-144","if 4 atoms of oxygen"),
 "Argent":  ("2703.21","26","138","two atoms of oxygen"),
 "Zinc":    ("806.45","36","145","two atoms of oxygen"),
 "Tellure": ("806.45","16","134","two atoms of oxygen"),
 "Cuivre":  ("791.39","28","140","oxide with 25.273 p. 100 O, counted as 2 atoms (the protoxide = one atom of each)"),
 "Nickel":  ("739.51","29","142","two atoms of oxygen (supposed)"),
 "Fer":     ("678.43","34","144","three atoms of oxygen in the red oxide"),
 "Cobalt":  ("738.00","30","142","two atoms of oxygen"),
}
print("%-8s %8s | %9s %8s | %7s | %-9s %s" % ("element","memoir","Essai","/100","m/E","nearest","note"))
cand = {"1":F(1),"1/2":F(1,2),"1/3":F(1,3),"1/4":F(1,4),"3/4":F(3,4)}
for k in memoir:
    m = F(memoir[k]); e = F(essai[k][0]) / 100
    r = m / e
    near = min(cand, key=lambda x: abs(r - cand[x]))
    d = float((r - cand[near]) / cand[near] * 100)
    # does the memoir value equal Essai x factor rounded to its printed decimals?
    dec = len(memoir[k].split(".")[1])
    pred = e * cand[near]
    rnd = round(pred * 10**dec) / 10**dec
    trn = int(pred * 10**dec) / 10**dec
    print("%-8s %8.3f | %9s %8.4f | %7.4f | %-4s %+.3f%% | Essai x factor = %.5f ; rounded %s ; truncated %s ; printed %s" % (
        k, float(m), essai[k][0], float(e), float(r), near, d, float(pred), rnd, trn, memoir[k]))
print()
print("Nickel with the Cobalt value 738.00 / 200 = %.5f (memoir 3.69)" % (738.0/200))
print("Platinum: Essai 1215.226/100 = 12.15226; memoir 11.16 (ratio %.4f) or 11.91 implied by the product (ratio %.4f)" % (11.16/12.15226, 11.9108/12.15226))
print("Zinc and tellurium both 806.45 in the Essai: 806.45/200 = %.5f -> printed 4.03 for both" % (806.45/200))
# hydrogen and water: Essai p. 128-129 (joint experiments with M. Dulong) and the letter of March 1819 (Runeberg OCR)
w = F("112.435")
print("water: 100 O give 112.435 water -> H per 100 O = %s ; H/(O+H) in water by weight: %.4f percent H, %.4f percent O" % (
    float(w - 100), float((w - 100) / w * 100), float(100 / w * 100)))
print("letter: 11.06 H against 88.94 O -> H/O = %.5f ; Essai 12.435/100 = %.5f" % (11.06/88.94, 0.12435))
print("hydrogen atom: if H2O is 2 H + 1 O: 12.435/2 = %.4f (Essai prints 6.2175; letter prints 6.25 'eller nagot ringare')" % (12.435/2))
# What would the products of table 1819 be with the weights of the Essai (divided by 100)?  (agent's test of the cross-over)
spec = {"Soufre":"0.1880","Bismuth":"0.0288","Plomb":"0.0293","Or":"0.0298","Platine":"0.0314","Etain":"0.0514","Argent":"0.0557",
        "Zinc":"0.0927","Tellure":"0.0912","Cuivre":"0.0949","Nickel":"0.1035","Fer":"0.1100","Cobalt":"0.1498"}
nE = {"Soufre":1,"Bismuth":2,"Plomb":2,"Or":3,"Platine":1,"Etain":4,"Argent":2,"Zinc":2,"Tellure":2,"Cuivre":2,"Nickel":2,"Fer":3,"Cobalt":2}  # oxygen atoms that the Essai counts (S: 3 O with 1 S, taken as 1 for the weight)
mean_memoir = F("0.3752846")
print()
print("%-8s %6s %9s | product c x W_Essai/100 | ratio to memoir mean | memoir weight / Essai weight | implied O atoms per metal atom (Essai n x ratio)" % ("element","c","W_Essai"))
prods = []
for k in memoir:
    c = F(spec[k]); e = F(essai[k][0]) / 100
    p = c * e; prods.append(p)
    r = F(memoir[k]) / e
    print("%-8s %6s %9.4f | %8.4f | %7.3f | %7.4f | %6.3f (Essai n=%d)" % (k, spec[k], float(e), float(p), float(p / mean_memoir), float(r), float(r * nE[k]) if k != "Soufre" else float(r), nE[k]))
print("with the Essai weights: max %.4f (%s), min %.4f (%s), max/min = %.2f ; with the memoir weights: max/min = 1.04218" % (
    float(max(prods)), [k for k in memoir if F(spec[k]) * F(essai[k][0]) / 100 == max(prods)][0],
    float(min(prods)), [k for k in memoir if F(spec[k]) * F(essai[k][0]) / 100 == min(prods)][0], float(max(prods) / min(prods))))
grp = [k for k in memoir if abs(float(F(spec[k]) * F(essai[k][0]) / 100) - 0.75) < 0.02]
print("rows whose product with the Essai weight lies within 0.02 of 0.75 (twice 0.375):", grp)
print("PASS")

