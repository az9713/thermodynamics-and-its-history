"""Episode 13.4: the weekdays, the day counts and the leaf offsets. Run: python -X utf8 -I code/ch13/ep134_dates.py  (prints PASS)."""
from datetime import date

FAILS, N = [], 0
def chk(label, got, want):
    global N
    N += 1
    print(f"{label}: {got}" + ("" if got == want else f"  <-- WANT {want}"))
    if got != want: FAILS.append(label)
DAY = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
def wd(d): return DAY[d.weekday()]

# A. the dates of 13.4 (Gregorian calendar; all are in 1824 or 1832)
bib, pres, verbal, hertz, nxt, rev_tue = date(1824, 6, 12), date(1824, 6, 14), date(1824, 7, 26), date(1824, 7, 28), date(1824, 8, 2), date(1824, 8, 3)
chk("A 12 June 1824, Bibliographie de la France no. 24", wd(bib), "Saturday")
chk("A 14 June 1824, the minutes: Girard presents", wd(pres), "Monday")
chk("A 26 July 1824, the minutes: compte verbal", wd(verbal), "Monday")
chk("A 28 July 1824, the date that Hertz gives (secondary)", wd(hertz), "Wednesday")
chk("A 2 August 1824, the next sitting (p. 119 prints 'LUNDI 2 AOUST')", wd(nxt), "Monday")
chk("A 3 August 1824, 'Académie française, séance du mardi 3 août' (Revue p. 504)", wd(rev_tue), "Tuesday")
chk("A 9 August 1824, 'séance du 9 août 1824' (Revue p. 415)", wd(date(1824, 8, 9)), "Monday")
chk("A (13.135) 12 June to 14 June: days", (pres - bib).days, 2)
chk("A (13.136) 14 June to 26 July: days", (verbal - pres).days, 42)
chk("A (13.137) 12 June to 26 July: days", (verbal - bib).days, 44)
chk("A (13.138) 26 July and 28 July: days apart", (hertz - verbal).days, 2)
chk("A 26 July to 2 August: days (the Navier line is before 'La Séance est levée' of 26 July)", (nxt - verbal).days, 7)
chk("A 42 days are 6 weeks", (verbal - pres).days / 7, 6.0)
chk("A 9 August 1824 (Revue p. 415) is days after 26 July", (date(1824, 8, 9) - verbal).days, 14)

# B. leaf = f(page): the scans (a printed page, the leaf of the image file)
chk("B Procès-verbaux t. VIII: p. 101 is leaf 100", 101 - 1, 100)
chk("B Procès-verbaux t. VIII: p. 118 is leaf 117", 118 - 1, 117)
chk("B Procès-verbaux t. VIII: p. 119 is leaf 118", 119 - 1, 118)
chk("B Revue encyclopédique t. XXIII: p. 411 is leaf 429", 411 + 18, 429)
chk("B Revue t. XXIII: the review runs p. 411 to p. 414, leaves 429 to 432", (411 + 18, 414 + 18), (429, 432))
chk("B Revue t. XXIII: p. 504 is leaf 522", 504 + 18, 522)
chk("B Revue t. XXIII: the four pages of the review", 414 - 411 + 1, 4)
chk("B Revue t. LV: p. 529 is leaf 543 and p. 530 is leaf 544 (offset 14)", (529 + 14, 530 + 14), (543, 544))
chk("B the folio printed on leaf 432 reads '412' (the image); by the sequence of leaves 429, 430, 431, 432 it is p. 414", 429 + 3, 432)

# C. the review and the 1832 note: intervals
chk("C 1824 to 1832: years between the book and the necrology of Robelin", 1832 - 1824, 8)
chk("C 1832 to 1878: years between the necrology and the Extrait", 1878 - 1832, 46)

# D. the review's numbers against 13.3 (energy and maximum from ep133_numbers.py section H: 7000 x 426.93 / 1000; efficiency 1 - 273.15/1273.15)
J = 426.93
energy = 7000 * J / 1000
maxw = energy * (1 - 273.15 / 1273.15)
chk("D 3920 / 22 (the print and the review say 180)", round(3920 / 22, 1), 178.2)
chk("D 3920 / 195", round(3920 / 195, 1), 20.1)
chk("D 7000 x 0.56 = 3920", round(7000 * 0.56), 3920)
chk("D first-law energy of 7000 units, units of 1000 kg m", round(energy, 1), 2988.5)
chk("D Carnot-efficiency maximum", round(maxw, 1), 2347.3)
chk("D 3920 / energy", round(3920 / energy, 3), 1.312)
chk("D 3920 / maximum", round(3920 / maxw, 3), 1.670)

if FAILS: raise SystemExit("FAIL: " + "; ".join(FAILS))
print("checks:", N); print("PASS")
