"""Source 8: the numbers side by side, with the checks the agent could run. Python -X utf8 -I table8.py"""
from fractions import Fraction as F

# Holtzmann 1845, p. 12 and p. 13 (IMG, MDZ bsb10135208, page = image - 2)
p, rho, alpha = F(10333), F(1299, 1000), F(3668, 1000000)
k = p / rho                                   # printed 7955
c = F(267, 1000); ratio = F(1415, 1000)       # c = 0,267 (Delaroche, Berard), c/c1 = 1,415 (from the speed of sound)
c1 = c / ratio                                # printed 0,189
d = F(78, 1000)                               # printed (c - c1) = 0,078
assert abs(float(k) - 7955) < 1 and abs(float(c1) - 0.189) < 0.001 and abs(float(c - c1) - 0.078) < 0.001
a = F(7955) * alpha / d                       # the printed formula a = 7955 x 0,003668 / 0,078
print("Holtzmann a from printed inputs: %.2f (printed 374)" % float(a))
assert round(float(a)) == 374
# limits: b = 0,290 / 0,250 (Delaroche, Berard) with c/c1 = 1,415 / 1,372 (Gay-Lussac, Welter) -- agent's reconstruction of the pairing
def a_of(cc, rr):
    return float(F(7955) * alpha / (F(cc) - F(cc) / F(rr)))
lo, hi = a_of(F(290, 1000), F(1415, 1000)), a_of(F(250, 1000), F(1372, 1000))
print("limits by reconstruction: %.1f and %.1f (printed 343 and 429)" % (lo, hi))
assert abs(lo - 343) < 1 and abs(hi - 429) < 3

# Carnot's notes: 2,70 for 1000 kg.m (ch13 record) -> 1000/2,70
print("Carnot notes: 1000/2.70 = %.2f kg.m per unit (ch13 record: 370,37)" % (1000 / 2.70))
assert abs(1000 / 2.70 - 370.37) < 0.01

# Mayer 1842/1845
print("Mayer 1842: 365 m printed; 1845: 367 m printed, 366,612 m recomputed (calc1845.py)")

rows = [
 # author, issue date (document), value as printed, unit, page, label, note
 ("Carnot (notes, posthumous)", "not issued with a date in my sources (1878 by the ch13 record)", "2,70 per 1000 kg.m = 370,37", "kg.m per unit of heat as the note states", "ch13 record", "reuse", "not reopened"),
 ("Seguin 1839", "1839 (Liege/Bruxelles edition; no date of day)", "no value found in the scan", "-", "pp. 255, 270 (OCR)", "OCR", "449 kg.m (395 to 529) is of 1847 per Weyrauch (R)"),
 ("Mayer 1842", "31 May 1842 (Tuesday, printed on p. 240)", "circa 365", "m for 0 to 1 deg C, per part by weight", "p. 240", "IMG", "no calculation printed"),
 ("Mayer 1845", "before 17 Sept. 1845 (Wednesday, Griesinger); 'um die Mitte 1845' (Weyrauch)", "367 (and 1130 par. Fuss)", "m", "first ed. p. 15", "IMG", "recomputed 366,612 (calc1845.py); +12,3 per cent with c_p 0,2375"),
 ("Holtzmann 1845", "1845, Mannheim (day not found)", "a = 374; limits 343 and 429", "kg.m per kg water per deg C", "pp. 12, 13", "IMG", "recomputed 374,1; limits by reconstruction 343 and 430"),
 ("Colding 1851", "Skrifter 5. Raekke 2. Bind (1851); a first treatise sent 1 Nov. 1843 (Wednesday)", "about 350 [R]", "kg.m", "p. 131 for the 1843 letter (IMG)", "IMG (letter) / R (value)", "value not read in the Danish scan"),
 ("Joule 1843", "do not convert here", "Clausius's 460 kg.m (chapter 17 record)", "kg.m", "EVIDENCE.md 3852; CH17-PLAN.md 47", "reuse", "task joule has the page of Joule"),
 ("Joule (letter to the Academy, 1855)", "5 Feb. 1855 (Monday)", "423,5", "m (French), deg C", "CR 40 p. 312", "IMG", "772 ft.lb per deg F; 1389,5 ft per deg C"),
 ("Mayer 1851 on Joule", "1851 (Heilbronn, Landherr)", "423 'Kilogrammeter' (Joule's number as Mayer prints it)", "kg.m", "p. 52 (OCR)", "OCR", "Mayer repeats 365 Meter on pp. 21 to 22"),
]
for r in rows:
    print(" | ".join(r))
print("PASS")

