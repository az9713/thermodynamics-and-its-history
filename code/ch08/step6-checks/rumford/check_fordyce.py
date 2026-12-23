"""Fordyce 1785 (Phil. Trans. 75, pp. 361-365) figures read on images (IMG) and tested. Exact fractions. PASS on last line."""
import re
from fractions import Fraction as F
W = F(2150) + F(31, 32)   # read 2150 31/32 (small print; the numerator digits read as 3 1 over 3 2)
print("weight of the filled globe (agent's reading 2150 31/32):", float(W), "grains")
g = F(3, 16)
print("gain at the end of freezing: 3/16 grain + 4 divisions; division = 1/1600 grain ->", float(g + F(4, 1600)))
after = g + F(4, 1600) - (F(1, 8) + F(5, 1600))
print("after the return to 32 F: 3/16 + 4 div - (1/8 + 5 div) =", after, "= 1/16 - 1 division =", F(1, 16) - F(1, 1600), "(printed: 'all but one division' of 1/16)")
assert after == F(1, 16) - F(1, 1600)
print("fraction of weight: 3/16 grain / W = 1 /", float(W / g), "; 1/16 grain / W = 1 /", float(W / F(1, 16)))
print("Rumford's apparent gain (1799): 1/35904 of 4811.23 gr; Fordyce 1/16 gr of W = 1/%.0f ; ratio of the two denominators %.4f" % (W / F(1, 16), (W / F(1, 16)) / 35904))
print("Fordyce 'one second in 28000' -> seconds per day:", 86400 / 28000, " (printed: almost three seconds a day)")
print("1/28000 of W =", float(W / 28000), "grain (Fordyce's gain 1/16 grain =", 1/16, "; no derivation printed)")
t = open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/106764_djvu.txt"), encoding="utf-8", errors="replace").read()
for w in ["latent", "caloric", "capacity", "heat", "motion", "Rumford", "Black", "Crawford", "Roy"]:
    print("OCR count", w, len(re.findall(w, t)))
print("PASS")
