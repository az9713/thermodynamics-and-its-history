"""Dates and counts of section 39.1 (the invitation). Writes no file."""
from datetime import date

wd = lambda d: d.strftime("%A")
assert wd(date(1911, 10, 29)) == "Sunday" and wd(date(1911, 11, 4)) == "Saturday"
assert wd(date(1911, 10, 30)) == "Monday" and wd(date(1911, 11, 3)) == "Friday"
assert (date(1911, 11, 3) - date(1911, 10, 30)).days + 1 == 5  # five days of sessions
assert (date(1911, 11, 16) - date(1911, 11, 3)).days == 13
assert (date(1911, 11, 16) - date(1911, 11, 3)).days < 14  # "within two weeks"
assert 1910 - 1900 == 10
# sixteen months before the end of October 1911
y, m = divmod(1911 * 12 + (10 - 1) - 16, 12)
assert (y, m + 1) == (1910, 6)
assert date(1910, 6, 11) < date(1910, 7, 1) < date(1910, 7, 26)

present = """Lorentz Nernst Planck Rubens Sommerfeld Wien Warburg Jeans Rutherford Brillouin Curie
Langevin Perrin Poincare Einstein Hasenoehrl Onnes Knudsen""".split()
invited = """Lorentz Jeans Larmor Rayleigh Rutherford Schuster Thomson Nernst Planck Rubens Sommerfeld
Warburg Wien Brillouin Curie Langevin Perrin Poincare Einstein Hasenoehrl Onnes Waals Knudsen""".split()
assert len(present) == 18 == len(set(present)) and len(invited) == 23 == len(set(invited))
assert set(present) <= set(invited)
assert set(invited) - set(present) == {"Larmor", "Rayleigh", "Schuster", "Thomson", "Waals"}
# printed groups of leaf 15: president + Germany + England + France + Austria + two more
assert 1 + 6 + 2 + 5 + 2 + 2 == 18
# Planck's count in the letter of 11 June 1910: four named, with Planck and Nernst
assert len(["Einstein", "Lorentz", "Wien", "Larmor"]) + 2 == 6
assert 1911 - 1860 == 51 and 1864 > 1860  # "almost exactly half a century"; Nernst born after
assert 120 <= 140 <= 150  # counts of section 21.8
print("PASS")
