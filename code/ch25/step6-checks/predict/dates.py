"""ch25 S6b task "predict": OS (Julian), NS (Gregorian) and weekday of each date used.
Russian prints use OS (12 days behind NS in 1800-1900); Western prints use NS.
Run: python -X utf8 -I dates.py   (last line must be PASS)
"""
from datetime import date

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def os_to_ns(y, m, d):
    a = (14 - m) // 12
    yy = y + 4800 - a
    mm = m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083
    return date.fromordinal(jdn - 1721425)

def show(label, y, m, d, cal="NS", expect=None):
    ns = os_to_ns(y, m, d) if cal == "OS" else date(y, m, d)
    wd = DAYS[ns.weekday()]
    print(f"{label}: printed {d}.{m}.{y} {cal} -> NS {ns.isoformat()} {wd}")
    if expect:
        assert wd == expect, (label, wd, expect)
    return ns

# Gallium (Comptes rendus 81-83; French print, NS)
a = show("Lecoq: sealed note, 'vendredi 27 aout 1875' (CR 81 p. 493, IMG)", 1875, 8, 27, expect="Friday")
b = show("Lecoq: 'avant-hier' = two days after 27 Aug (day of writing, agent's step)", 1875, 8, 29, expect="Sunday")
c = show("Sealed note entered at the session of 30 Aug 1875, no. 2942 (CR 81 p. 493)", 1875, 8, 30, expect="Monday")
d = show("Sealed note opened; CR 81 no. 12 (issue date from archive id)", 1875, 9, 20, expect="Monday")
e = show("Mendeleev note, CR 81 pp. 969-972 (issue date from archive id)", 1875, 11, 22, expect="Monday")
f = show("Lecoq reply, CR 81 pp. 1100-1105 (issue date from archive id)", 1875, 12, 6, expect="Monday")
g = show("Lecoq sealed note deposited 6 March 1876 (CR 82 p. 1037, IMG)", 1876, 3, 6, expect="Monday")
h = show("CR 82 no. 18: density 4.7 (issue date from archive id)", 1876, 5, 1, expect="Monday")
i = show("CR 83 no. 12: density 5.935 (issue date from archive id)", 1876, 9, 18, expect="Monday")
# Scandium
j = show("Nilson, CR 88 p. 645; Cleve says 'seance du 24 mars 1879' (CR 89 p. 419, IMG)", 1879, 3, 24, expect="Monday")
k = show("Cleve, CR 89 pp. 419-422 (issue date from archive id)", 1879, 8, 18, expect="Monday")
# Germanium: Mendeleev letter printed '(14.) 26. Febr. 1886' (J. prakt. Chem. 34 p. 183, IMG)
l = show("Mendeleev letter, OS 14 Feb 1886", 1886, 2, 14, "OS")
m = show("Mendeleev letter, NS 26 Feb 1886 as printed", 1886, 2, 26, expect="Friday")
assert l == m, "OS 14 Feb 1886 must equal NS 26 Feb 1886"
n = show("V. v. Richter letter, Breslau, 25 Feb 1886 (p. 182 footnote, OCR)", 1886, 2, 25, expect="Thursday")
o = show("Lothar Meyer letter, Tubingen, 27 Feb 1886 (p. 183, IMG)", 1886, 2, 27, expect="Saturday")
p = show("Newlands at Chemical Society, 20 May 1886 (J. prakt. Chem. 34 p. 196 fn, OCR)", 1886, 5, 20, expect="Thursday")
q = show("Faraday Lecture (JCS 55 p. 634: 'Tuesday, June 4th, 1889', read in task table)", 1889, 6, 4, expect="Tuesday")
# intervals
print("days 27 Aug 1875 -> 1 May 1876 (first note to density 4.7):", (h - a).days)
print("days 1 May 1876 -> 18 Sep 1876 (density 4.7 to 5.935):", (i - h).days)
print("days 22 Nov 1875 (Mendeleev) -> 1 May 1876:", (h - e).days)
print("days 24 Mar 1879 -> 18 Aug 1879 (Nilson to Cleve):", (k - j).days)
assert (n - date(1886, 2, 14)).days == 11 and (m - n).days == 1
print("years, 1871 paper to gallium 1875, scandium 1879, germanium 1886:", 1875 - 1871, 1879 - 1871, 1886 - 1871)
assert 1886 - 1871 == 15  # Winkler p. 182: 'vor fuenfzehn Jahren'
print("FLAG: CR issue dates are taken from the archive.org identifiers; the session date on the first page of each issue was not viewed.")
print("PASS")
