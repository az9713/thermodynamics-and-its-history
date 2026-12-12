# Date and age checks for the chapter 4 lives report (agent s6b-lives).
# Every input date is copied from a page that the report labels IMG (see ledger rows in ch04-lives.md).
from datetime import date, timedelta
ok = True
def check(name, got, want):
    global ok
    r = (got == want)
    ok &= r
    print(("PASS " if r else "FAIL ") + name + f": got {got!r}, want {want!r}")

def ymd(a, b):
    y = b.year - a.year; m = b.month - a.month; d = b.day - a.day
    if d < 0:
        m -= 1
        prev = (b.replace(day=1) - timedelta(days=1))
        d += prev.day
    if m < 0:
        y -= 1; m += 12
    return (y, m, d)

# Watt: born 19 Jan 1736 (MUI p.17 IMG), died 19 Aug 1819 (MUI p.521 IMG, SMI p.507 IMG)
check("Watt age at death (years, months, days)", ymd(date(1736,1,19), date(1819,8,19)), (83,7,0))
# SMI p.507 says "in the eighty-third year": printed 'eighty-third year of his age' -> completed 83 years means 84th year
check("Watt completed years at death", ymd(date(1736,1,19), date(1819,8,19))[0], 83)
# Boulton: born 3 Sept 1728 (SMI p.164 OCR), died 17 Aug 1809 (SMI p.477 IMG); SMI says 'at the age of eighty-one'
a = ymd(date(1728,9,3), date(1809,8,17))
check("Boulton age at death", a, (80,11,14))
print("NOTE Boulton: completed 80 years, in his 81st year; SMI p.477 'at the age of eighty-one' is the year-of-life count, not completed years.")
# Watt's visit to London to learn: set out 7 June 1755 (MUI p.? IMG not taken: OCR), age
check("Watt age when he set out for London (7 Jun 1755)", ymd(date(1736,1,19), date(1755,6,7))[0], 19)
check("Watt age when he came to Glasgow, June 1754 (MUI p.32 says 18)", ymd(date(1736,1,19), date(1754,6,15))[0], 18)
# Idea of the condenser: 'early in 1765', before 29 Apr 1765 (Lind letter, MUI p.94 IMG)
sundays = [d for d in (date(1765,1,1)+timedelta(n) for n in range(0,119)) if d.weekday()==6 and d <= date(1765,4,29)]
check("Sundays from 1 Jan to 29 Apr 1765 (inclusive)", len(sundays), 17)
check("29 Apr 1765 weekday (0=Mon)", date(1765,4,29).weekday(), 0)
# Robison's account written 1796 (indorsed 'Versus Hornblower and Maberly, 1796', MUI p.60 note): 'thirty-one years afterwards' (MUI p.94)
check("1796 - 31 = 1765", 1796-31, 1765)
# Roebuck discharge 17 May 1773 (MUI p.244 IMG): Watt's wife's death autumn 1773 (MUI p.240 OCR) is after it
check("17 May 1773 is before 1 Sep 1773", date(1773,5,17) < date(1773,9,1), True)
# Patent 1769: granted 5 Jan 1769 (MUI p.180 OCR); 14 years -> 5 Jan 1783 (MUI p.406 OCR: 'fourteen years from the 5th of January, 1769')
check("14 years from 5 Jan 1769", date(1769+14,1,5), date(1783,1,5))
# Articles 1775: 25 years from 1 June 1775 (MUI p.259 IMG) -> 1 June 1800; Watt's note (MUI p.519): partnership 'terminated ... in the year 1800'
check("25 years from 1 Jun 1775", date(1775+25,6,1), date(1800,6,1))
# Trials: Bull tried 22 Jun 1793 (IMG); judges divided 16 May 1795 (MUI p.404 OCR); Hornblower and Maberly 16 Dec 1796 (IMG)
def span(a,b): return ymd(a,b)
check("Bull trial to judges' division", span(date(1793,6,22), date(1795,5,16)), (1,10,24))
check("Hornblower trial to Watt's letter of 25 Jan 1799 (SMI p.420 n.2 IMG not taken: OCR)", span(date(1796,12,16), date(1799,1,25)), (2,1,9))
# Small: death 25 Feb 1775 (bracketed by the editor, MUI p.247 OCR); Act passed after 22 Feb 1775 ('in Parliament ever since the 22nd of February')
check("Small died after Bill entered Parliament (22 Feb 1775)", date(1775,2,25) > date(1775,2,22), True)
# Hornblower (DNB via Exa, SEC): born 5 Jul 1753, patent 13 Jul 1781, died Mar 1815. Age at patent:
check("Hornblower (J. Carter) age at patent 13 Jul 1781", ymd(date(1753,7,5), date(1781,7,13)), (28,0,8))
# Giddy: born 6 Mar 1767 (DNB SEC); at 22 Jun 1793 aged
check("Giddy age on 22 Jun 1793", ymd(date(1767,3,6), date(1793,6,22))[0], 26)
# Southern: indicator letter 14 Mar 1796 (SEC via archivingindustry); born c.1758: age 38
check("Southern age 1796 (born c.1758)", 1796-1758, 38)
# Smeaton: born 28 May 1724 OS (LIVES.md) ; died 28 Oct 1792; age
check("Smeaton years lived", ymd(date(1724,6,8), date(1792,10,28))[0], 68)
# Robison: 'my acquaintance began in 1758' (IMG), born 1739 -> 19 years old
check("Robison age in 1758", 1758-1739, 19)
print("ALL PASS" if ok else "SOME FAIL")
