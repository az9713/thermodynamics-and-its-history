# Side by side: weights of the memoir of 1819 (p. 403, oxygen = 1), Berzelius's table of May 1814
# (Annals of Philosophy 3, pp. 362-363, weight of a volume, oxygen = 100; rows copied by chapter 10,
# ch10-later.md 3.4, IMG), Dalton 1808 (New System, Plate IV p. 219, hydrogen = 1, oxygen = 7; ch09-table.md 2.3, IMG).
# A division by 100 (Berzelius: oxygen = 100 on its page) and by 7 (Dalton: oxygen printed as 7) is arithmetic.
from fractions import Fraction as F
memoir = {"Bismuth":"13.30","Plomb":"12.95","Or":"12.43","Platine":"11.16","Etain":"7.35","Argent":"6.75",
          "Zinc":"4.03","Tellure":"4.03","Cuivre":"3.957","Nickel":"3.69","Fer":"3.392","Cobalt":"2.46","Soufre":"2.011"}
berz1814 = {"Bismuth":"1774","Plomb":"2597.4","Or":"2483.8","Platine":"1206.7","Etain":"1470.59","Argent":"2688.17",
            "Zinc":"806.45","Tellure":"806.48","Cuivre":"806.48","Nickel":"733.8","Fer":"693.64","Cobalt":"732.61","Soufre":"201.00"}
dalton1808 = {"Plomb":"95","Or":"140","Platine":"100","Argent":"100","Zinc":"56","Cuivre":"56","Fer":"38","Soufre":"13"}
# Dalton 1808 has no row for bismuth, tin, tellurium, nickel, cobalt in Plate IV (20 names read by chapter 9)
print("%-8s %8s | %9s %8s %7s %6s | %7s %8s %7s" % ("element","memoir","Berz1814","/100","m/B","B/m","Dalton","/7","m/D"))
fr = {"1/2":F(1,2),"1/3":F(1,3),"1/4":F(1,4),"3/4":F(3,4),"1":F(1)}
for k, m in memoir.items():
    m = F(m); b = F(berz1814[k]) / 100
    s = "%-8s %8.3f | %9s %8.4f %7.4f %6.3f |" % (k, float(m), berz1814[k], float(b), float(m / b), float(b / m))
    if k in dalton1808:
        d = F(dalton1808[k]) / 7
        s += " %7s %8.4f %7.4f" % (dalton1808[k], float(d), float(m / d))
    else:
        s += " not in Plate IV"
    # nearest simple fraction
    r = m / b
    near = min(fr, key=lambda x: abs(r - fr[x]))
    dev = float((r - fr[near]) / fr[near] * 100)
    s += "   nearest of 1/4,1/3,1/2,3/4,1: %s (%+.2f%%)" % (near, dev)
    print(s)
# platinum: the product printed (0.3740) with the specific heat printed (0.0314) implies a weight of
w = F("0.3740") / F("0.0314")
print("platinum: weight implied by the printed product and specific heat: %.4f (printed 11.16; 11.91 gives product %.4f)" % (float(w), float(F("0.0314")*F("11.91"))))
print("FLAG platinum: printed weight 11.16 x printed specific heat 0.0314 = %.4f, printed product 0.3740" % float(F("11.16")*F("0.0314")))
print("platinum 11.91 against Berzelius 1814 (12.067): ratio %.4f" % float(F("11.91")/F("12.067")))
print("PASS")
