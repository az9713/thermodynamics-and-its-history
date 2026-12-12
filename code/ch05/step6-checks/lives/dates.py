"""Calendar checks for the ch05 lives report. Run: python -X utf8 -I dates.py"""
from datetime import date
from dateutil.easter import easter, EASTER_WESTERN
D = lambda y, m, d: date(y, m, d)
assert easter(1775, EASTER_WESTERN) == D(1775, 4, 16)
assert easter(1774, EASTER_WESTERN) == D(1774, 4, 3)
print("Easter 1775 =", easter(1775), easter(1775).strftime("%A"))
print("Easter 1774 =", easter(1774))
for lbl, d in [("1 Nov 1772", D(1772,11,1)), ("11 Nov 1774", D(1774,11,11)), ("12 Nov 1774", D(1774,11,12)),
               ("30 Sep 1774", D(1774,9,30)), ("1 Aug 1774", D(1774,8,1)), ("14 Jul 1791", D(1791,7,14)),
               ("30 Mar 1775", D(1775,3,30)), ("16 Dec 1771", D(1771,12,16)), ("8 May 1794", D(1794,5,8))]:
    print(lbl, "=", d.strftime("%A"))
# ages (full years, months)
def age(b, d):
    y = d.year - b.year; m = d.month - b.month
    if d.day < b.day: m -= 1
    if m < 0: y -= 1; m += 12
    return y, m
print("Cavendish 10 Oct 1731 -> 24 Feb 1810:", age(D(1731,10,10), D(1810,2,24)))
print("Lavoisier 26 Aug 1743 -> 8 May 1794:", age(D(1743,8,26), D(1794,5,8)))
print("Priestley 24 Mar 1733 (Greg.) -> 6 Feb 1804:", age(D(1733,3,24), D(1804,2,6)))
print("Scheele 9 Dec 1742 -> 21 May 1786:", age(D(1742,12,9), D(1786,5,21)))
print("Bayen 7 Feb 1725 -> 15 Feb 1798:", age(D(1725,2,7), D(1798,2,15)))
# Lavoisier on 8 Dec 1773? marriage age
print("Lavoisier at marriage 16 Dec 1771:", age(D(1743,8,26), D(1771,12,16)))
print("Priestley at 1 Aug 1774 (Greg birth 24 Mar 1733):", age(D(1733,3,24), D(1774,8,1)))
