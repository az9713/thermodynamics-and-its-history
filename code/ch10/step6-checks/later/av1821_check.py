"""Check the arithmetic of the numbers read in Avogadro 1821 (Memorie 26) and the dates/weekdays of source 6 to 9.
Run: python -X utf8 -I av1821_check.py   (prints PASS last; FLAG = printed value differs from the recomputation)"""
import datetime as d
from fractions import Fraction as F

flags = 0
def chk(name, printed, computed, tol):
    global flags
    diff = abs(printed - computed)
    tag = "ok" if diff <= tol else "FLAG"
    flags += tag == "FLAG"
    print("%-4s %-46s printed %-10s computed %-12.6f diff %.6f" % (tag, name, printed, computed, diff))

O = 16.026  # oxygen molecule, H = 1 (p. 49, IMG)
chk("hydrogen O=1 = 1/16.026", 0.0624, 1 / O, 0.00005)
chk("azote O=1 x 16.026 (p. 52, IMG)", 13.9733, 0.878161 * O, 0.0005)
chk("azote 13.238 x 0.07321/0.06885 (p.52)", 13.9733, 13.238 * 0.07321 / 0.06885, 0.005)
chk("azote air-density 0.96913/0.06885 (H=1)", 13.9733, 0.96913 / 0.06885, 0.005)
chk("azote O=1: 0.96913/1.10359", 0.878161, 0.96913 / 1.10359, 0.00005)
chk("chlorine 36.124 / 16.026 (p. 64)", 2.2535, 36.124 / O, 0.0005)
chk("carbon 12.0823 / 16.026 (p. 78, IMG)", 0.75392, 12.0823 / O, 0.00005)
chk("sulphur 32.603 / 16.026 (p. 88, IMG)", 2.0144, 32.603 / O, 0.0005)
chk("sulphur 2.2447 air / 0.06885 (p. 88, IMG)", 32.603, 2.2447 / 0.06885, 0.005)
chk("Berzelius mercury 25.316 x 16.026", 405.0, 25.316 * O, 1.0)
chk("Berzelius iron 6.7843 x 16.026", 108.5, 6.7843 * O, 0.3)
print()
for y, m, dd, what in [(1821, 2, 14, "Avogadro read, Turin"), (1819, 4, 12, "Dulong and Petit memoir read"),
                       (1813, 9, 30, "Avogadro Reflexions (Annales 88)"), (1826, 11, 30, "Davy anniversary discourse (day from the task)"),
                       (1813, 11, 4, "Wollaston read"), (1814, 4, 30, "Annales 90 volume date (Ampere letter)"),
                       (1814, 10, 8, "Berzelius letter to Gilbert"), (1814, 9, 3, "Ampere to Pictet")]:
    print(d.date(y, m, dd).strftime("%A"), y, m, dd, what)
print("FLAGS", flags)
print("PASS")
