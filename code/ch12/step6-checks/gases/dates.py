"""Weekdays of the dates of the gases task. Prints PASS on the last line."""
import datetime as d

DATES = [
    ("Dulong reading, Academie, seance du 18 mai 1828 (head of memoir, p. 113 IMG)", d.date(1828, 5, 18)),
    ("Monday after the printed 18 May 1828", d.date(1828, 5, 19)),
    ("Arago and Dulong 1830 p. 75 note (1): ordinance, as printed 'Le 9 octobre 1823' (IMG); OCR had read 7 octobre 1828", d.date(1823, 10, 9)),
    ("Same ordinance if the print omits a digit: 29 octobre 1823 (recollection, NO)", d.date(1823, 10, 29)),
    ("Petit 1818 cahier: Thenard paper read at the Academie 27 juillet 1818 (p. 306 OCR)", d.date(1818, 7, 27)),
    ("Serullas, read at the Academie 7 decembre 1829 (tome 43 p. 113, same volume as the steam report)", d.date(1829, 12, 7)),
    ("Dulong death, usual date 18 July 1838 (task lives; NO)", d.date(1838, 7, 18)),
    ("Comptes rendus 7 p. 128 or 129 (OCR): funeral of Dulong, 'le 20' (month July, sitting of 23 July 1838)", d.date(1838, 7, 20)),
    ("Comptes rendus 7: sitting of 23 July 1838 (OCR header 'LUNDI 23 JUILLET 1838')", d.date(1838, 7, 23)),
    ("Comptes rendus 7 pp. 601-604: Arago on Dulong's unpublished work, sitting 17 September 1838 (OCR header)", d.date(1838, 9, 17)),
    ("Hess letter says 'Compte rendu du 13 septembre 1838' (OCR p. 871)", d.date(1838, 9, 13)),
    ("Hess letter dated 'Petersbourg, le 12 octobre 1838' (OCR p. 871); Julian date would be 24 Oct Gregorian (recollection, NO)", d.date(1838, 10, 12)),
    ("Comptes rendus 7 pp. 871-877: Arago's note with Dulong's combustion table, sitting 19 November 1838 (OCR header)", d.date(1838, 11, 19)),
    ("Dulong manuscript on animal heat presented to the Academie, 2 December 1822 (CR 7 p. 603 OCR)", d.date(1822, 12, 2)),
    ("Commission report on it, 23 December 1822 (CR 7 p. 603 OCR)", d.date(1822, 12, 23)),
]
for label, dt in DATES:
    print(dt.strftime("%A"), dt.isoformat(), label)
print("PASS")

