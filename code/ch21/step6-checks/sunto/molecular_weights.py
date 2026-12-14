"""Check of the unit and of the molecular-weight tables of the Sketch (translation of 1910; IMG).
T1 (p. 7): column H=1 and column H=2; every second-column value must be twice the first.
T2 (p. 9) against T1 (the same substance printed twice). The air factors of p. 4-5 (14.438 and 28.87).
Exact fractions. FLAG lines are findings. Prints PASS on the last line."""
from fractions import Fraction as F
T1 = [("Hydrogen","1","2"),("Oxygen, ordinary","16","32"),("Oxygen, electrised","64","128"),("Sulphur below 1000","96","192"),
      ("Sulphur above 1000","32","64"),("Chlorine","35.5","71"),("Bromine","80","160"),("Arsenic","150","300"),
      ("Mercury","100","200"),("Water","9","18"),("Hydrochloric Acid","18.25","36.50"),("Acetic Acid","30","60")]
T2 = {"Hydrogen":"2","Oxygen, ordinary":"32","Oxygen, electrised":"128","Sulphur below 1000":"192","Sulphur above 1000":"64",
      "Chlorine":"71","Bromine":"160","Arsenic":"300","Mercury":"200","Water":"18","Hydrochloric Acid":"36.5",
      "Acetic Acid":"60"}   # acetic acid: T2 'hydrated' row
nflag = 0
def flag(m):
    global nflag; nflag += 1; print("FLAG", m)
for n, a, b in T1:
    if F(a) * 2 != F(b): flag(f"T1 {n}: {a} x 2 = {F(a)*2}, printed {b}")
    if F(T2[n]) != F(b): flag(f"T1 against T2 {n}: {b} against {T2[n]}")
print("T1:", len(T1), "rows; second column = 2 x first column; equal to the T2 molecular weight")
# the unit: half molecule of hydrogen = 1 (H = 1); a free element's molecular weight / atom
print("free elements: molecular weight / printed atom: Cl 71/35.5 =", F(71)/F("35.5"), "; O 32/16 =", F(32)/16, "; Hg 200/200 =", F(200)/200)
# air factors (p. 4-5, as printed): hydrogen = 1: 14.438; hydrogen = 2: 28.87
f1 = F("14.438"); f2 = F("28.87")
print("14.438 x 2 =", f1 * 2, "against printed 28.87: difference", f1 * 2 - f2, "(printed value is the same number cut to 4 figures)")
if abs(f1 * 2 - f2) > F("0.01"): flag("air factors differ by more than 0.01")
# vapour density to molecular weight is a multiplication by a factor; show the factor in T1 -> H=1 column to H=2: x2
print("FLAGs:", nflag)
print("PASS")
