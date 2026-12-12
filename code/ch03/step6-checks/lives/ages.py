# Ages at death from printed dates (each date in the style the source prints; same style on both ends).
from datetime import date
from fractions import Fraction
def age(b, d):
    y = d.year - b.year - ((d.month, d.day) < (b.month, b.day))
    m = (d.year - b.year) * 12 + d.month - b.month - (d.day < b.day)
    return y, m - 12 * y
cases = {
 "Cullen: b. 15 Apr 1710 (Thomson 1832 p.46) d. 5 Feb 1790 (Thomson/Craigie 1859 p.660), printed 'seventy-nine years and eleven months'": (date(1710,4,15), date(1790,2,5)),
 "Taylor: b. 18 Aug 1685, d. 29 Dec 1731 (Young 1793), printed 'in the 46th year of his age'": (date(1685,8,18), date(1731,12,29)),
 "Richmann: b. 11 Jul 1711, d. 26 Jul 1753 (Phil. Trans. 49, both OS), no age printed": (date(1711,7,11), date(1753,7,26)),
}
for k, (b, d) in cases.items():
    print(k, "->", "%d years %d months" % age(b, d))
# Black: Robison p. lxxiv 'in the seventy-first year of his age', d. 26 Nov 1799; birth year 1728 (Robison p. xvii), no day printed.
# In the 71st year = 70 completed years -> birth after 26 Nov 1728 if the count is exact.
print("Black: 1799-1728 =", 1799-1728, "; 71st year means 70 completed years -> exact count needs birth between 27 Nov and 31 Dec 1728")
# Ferguson p.104 (OCR): chalk loses 41 parts in 100 -> fraction
print("chalk loss", Fraction(41,100))
