"""Weekday and age checks for part 3 to 6 of ch07-lives.md. Prints PASS last.
Each assert fails if a date or an age printed in the report is wrong."""
from datetime import date
from dateutil.relativedelta import relativedelta as rd


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


checks = [
    ((1749, 3, 23), "Sunday"),    # Laplace birth, Fourier p. c
    ((1827, 3, 5), "Monday"),     # Laplace death, corrected month
    ((1827, 5, 5), "Saturday"),   # Fourier's printed "5 mai"
    ((1783, 6, 18), "Wednesday"), # memoir of heat, margin date
    ((1783, 6, 24), "Tuesday"),
    ((1783, 6, 28), "Saturday"),  # Crawford 1788 prints 28 June (flag)
    ((1783, 5, 1), "Thursday"),   # Cavendish read
    ((1784, 5, 28), "Friday"),    # Black to Watt
    ((1780, 1, 27), "Thursday"),  # Irvine letter in Crawford 1788 (OCR)
    ((1795, 7, 29), "Wednesday"), # Crawford death (helper, to re-check)
    ((1812, 6, 22), "Monday"),    # Kirwan death, Annual Register
    ((1812, 6, 1), "Monday"),     # Kirwan death, RS catalogue
    ((1790, 2, 7), "Sunday"),     # Magellan death
    ((1722, 11, 4), "Wednesday"), # Magellan birth (SEC)
    ((1732, 9, 6), "Saturday"),   # Wilcke birth (SEC; Julian or Gregorian not known)
    ((1782, 11, 30), "Saturday"), # Copley medal, GM
    ((1784, 2, 5), "Thursday"),   # Kirwan paper read
    ((1794, 5, 9), "Friday"),     # day after execution
    ((1793, 8, 8), "Thursday"),   # decree suppressing the learned societies (GRX)
    ((1790, 7, 5), "Monday"),     # Lavoisier to Black
    ((1829, 6, 15), "Monday"),    # Fourier reads the Eloge
    ((1791, 3, 19), "Saturday"),  # weights report (GRX p. 221)
    ((1792, 7, 11), "Wednesday"), # weights report signed Borda, Lagrange, Condorcet, Laplace
]
for (y, m, d), w in checks:
    got = wd(y, m, d)
    print(f"{y}-{m:02d}-{d:02d} {got}", "" if got == w else f"FLAG expected {w}")
    assert got == w, (y, m, d, got, w)

# Laplace: 78th year of age means age 77 completed
for end in (date(1827, 3, 5), date(1827, 5, 5)):
    r = rd(end, date(1749, 3, 23))
    print("Laplace to", end, f"{r.years}y {r.months}m {r.days}d -> year of age", r.years + 1)
assert rd(date(1827, 3, 5), date(1749, 3, 23)).years == 77   # "78me annee" fits 5 March
assert rd(date(1827, 5, 5), date(1749, 3, 23)).years == 78   # 5 May would be the 79th year
# Lavoisier at death, 8 May 1794, born 26 Aug 1743
r = rd(date(1794, 5, 8), date(1743, 8, 26))
print("Lavoisier", f"{r.years}y {r.months}m {r.days}d")
assert (r.years, r.months, r.days) == (50, 8, 12)
# Laplace in 1783 and 1794
print("Laplace age 18 June 1783:", rd(date(1783, 6, 18), date(1749, 3, 23)).years)
print("Laplace age 8 May 1794:", rd(date(1794, 5, 8), date(1749, 3, 23)).years)
# Crawford, Kirwan, Wilcke, Magellan: ages with the printed years only (year differences)
print("Crawford 1748-1795:", 1795 - 1748, "years (year difference)")
print("Kirwan 1733-1812:", 1812 - 1733, "years (year difference)")
print("Wilcke 1732-1796:", 1796 - 1732, "years (year difference)")
r = rd(date(1790, 2, 7), date(1722, 11, 4))
print("Magellan", f"{r.years}y {r.months}m {r.days}d")
print("PASS")
