"""Dates of the Helmholtz 1847 pamphlet and of the texts that name it, with weekdays (Gregorian).
Each date has its source in the comment. Prints PASS when the check agrees."""
import datetime as dt

def d(y, m, day):
    return dt.date(y, m, day)

rows = [
    # (label, date, source)
    ("lecture to the Berlin Physical Society, 'am 23sten Juli 1847'", d(1847, 7, 23), "title page, leaf 9, IMG"),
    ("Matteucci issue cited on p. 70, 'Biblioth. univ. de Geneve Suppl. No. 16. 1847. 15. Mai'", d(1847, 5, 15), "p. 70, leaf 82, IMG"),
    ("Thomson saw the pamphlet first, 20 January 1852", d(1852, 1, 20), "EVIDENCE.md 7047, 7366 (note of Thomson, OCR, reprint)"),
    ("Thomson note dated 20 March 1852", d(1852, 3, 20), "EVIDENCE.md 7047"),
]
for label, date, src in rows:
    print(f"{date.isoformat()}  {date.strftime('%A'):9s}  {label}  [{src}]")

# checks
assert d(1847, 7, 23).strftime("%A") == "Friday"
print("PASS 23 July 1847 was a Friday (Gregorian)")
gap = (d(1847, 7, 23) - d(1847, 5, 15)).days
print(f"PASS days from the Matteucci issue (15 May 1847) to the lecture (23 July 1847): {gap}")
assert gap == 69
gap2 = (d(1852, 1, 20) - d(1847, 7, 23)).days
print(f"days from the lecture to Thomson's first sight of the pamphlet: {gap2} ({gap2/365.25:.2f} years)")
# years printed inside the pamphlet footnotes (IMG): London 1802 (p. 28), Mannheim 1845 (p. 33), Philos. Magazine 1844 (p. 30)
for y, where in [(1802, "p. 28 W. Henry, Mem. of the Society of Manchester"), (1845, "p. 33 Holtzmann, Mannheim"), (1844, "p. 30 Joule, Philos. Magazine"), (1847, "p. 70 Matteucci issue; title page")]:
    print("year printed in the pamphlet:", y, where)
print("PASS dates.py")
