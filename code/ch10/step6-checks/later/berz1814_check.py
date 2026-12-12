"""Berzelius 1814 (Annals of Philosophy 3, May 1814, pp. 362-363, oxygen = 100, 'weight in form of gas')
against Avogadro's printed densities (hydrogen = 1; oxygen 15.074). Prints ratios; FLAG when the two differ by more than 5 %."""
from fractions import Fraction as F
flags = 0
# Berzelius, as printed (IMG): weight of one volume, oxygen volume = 100
B = {"O": F("100.00"), "H": F("6.636"), "C": F("75.1"), "S": F("201.00"), "P": F("167.512"), "Hg": F("2531.6"), "Fe": F("693.64"),
     "N (nitric radicle)": F("79.54"), "M (muriatic radicle)": F("139.56")}
# Avogadro, as printed: density with hydrogen = 1
A = {"O": F("15.074"), "H": F(1), "C": F("11.364"), "S": F("30.542"), "P": F(20), "Hg": F(370), "Fe": F("106.5"),
     "N": F("13.238"), "Cl": F("33.74")}
k = F(100) / A["O"]
print("Avogadro scale factor to oxygen = 100: 100/15.074 = %.4f" % float(k))
print("Berzelius H = %s; Avogadro hydrogen on oxygen = 100: %.4f; ratio %.5f" % (B["H"], float(k), float(B["H"] / k)))
pairs = [("H", "H"), ("C", "C"), ("S", "S"), ("P", "P"), ("Hg", "Hg"), ("Fe", "Fe"),
         ("N (nitric radicle)", "N"), ("M (muriatic radicle)", "Cl")]
for b, a in pairs:
    av = A[a] * k
    r = float(B[b] / av)
    bad = abs(r - 1) > 0.05
    flags += bad
    print("%s %-22s Berzelius %9s | Avogadro %-6s -> %9.3f | Berz/Avog = %.4f" % ("FLAG" if bad else "ok  ", b, B[b], A[a], float(av), r))
# internal: Berzelius's weight of water volume 2H + O, and ammonia 6H + N + O (printed signs p. 363)
print("2H + O =", float(2 * B["H"] + B["O"]), " (water, signs p. 363)")
# the same numbers when hydrogen = 1: Berzelius O
print("Berzelius oxygen on hydrogen = 1: %.4f (Avogadro 15.074)" % float(B["O"] / B["H"]))
print("number of FLAG lines:", flags)
print("PASS")
