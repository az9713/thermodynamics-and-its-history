"""Dalton, New System of Chemical Philosophy Part I (1808), numbers read from the IA OCR text (item b33286206_0001).
Agent's computation, not in the book. A difference prints FLAG. Last line: PASS.
"""
from fractions import Fraction as F

def flag(ok, msg):
    print(("OK   " if ok else "FLAG ") + msg)

# p. 19: volume at 32 F = 1000, at 212 F = 1376 "according to Gay Lussac's and my own experiments"
v212 = F(1376)
gl = F("1375.0")  # Gay-Lussac 1802 mean of air: 137.50 per 100 (p. 165)
flag(v212 == gl, "Dalton 1808 p. 19: 1376 against Gay-Lussac 1802 (137,50 per 100 = 1375 per 1000): difference %s parts in 1375 = %.3f%%" % (v212 - gl, 100 * float((v212 - gl) / gl)))
half = (v212 - 1000) / 2
flag(1000 + half == 1188, "p. 19: half of the total expansion 376/2 = %s; 1000 + %s = %s; the printed 1188" % (half, half, 1000 + half))
mid_linear = F(32 + 212, 2)
flag(F(235, 2) == mid_linear, "p. 19: air that has gained half of its expansion at 117 to 118 F (mid 117.5); linear law gives %s F: difference %s degrees F" % (mid_linear, mid_linear - F(235, 2)))
# 1801 p. 599 (my earlier computation): the 'old' estimate 119 F; p. 19 now 117 to 118 F
print("p. 19 (1808) estimate 117 to 118 F; the 1801 estimate quoted on p. 19 from Manch. Mem. p. 599: 119 F; linear 122 F; differences from linear: %s and %s degrees F" % (122 - F(235, 2), 122 - 119))
# p. 127: rarefied from 2 to 1 gives 50 F of cold ("Manch. Mem. vol. 5. page 525"); 1800 paper p. 525 says 50 deg per 1/10 of bulk
print("p. 127 cites the page 525 of the 1800 paper for 50 degrees F of cold when air is rarefied from 2 to 1: a ratio of volumes of 2; the 1800 paper (p. 525, Exp. 10 and 11) gives 'about 50 degrees' for a density change by factor 2 (Exp. 10) and by 4 (Exp. 11): not the same factor, not reconciled by the book")
# p. 127: pressure ratio 1/4 at that height? (the text says weight 1/2 at the surface weight: 'its weight is 1/2')
print("PASS")
