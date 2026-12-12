"""Weekdays (Gregorian) for the dates of the cooling task. A printed 'lundi' (Monday) is checked against the computed weekday."""
import datetime
D = [
    ("Reading of the paper at the Institut (German translation, OCR 'Q9. Mai 1815')", (1815, 5, 29), None),
    ("Bulletin Societe philomathique report, side note 'Juin 1815' (day not printed): 1 June 1815 for the weekday only", (1815, 6, 1), None),
    ("Seance of the Academie, report on the prize read (Annales de chimie et de physique 7, p. 322)", (1818, 3, 2), "lundi"),
    ("Seance of the Academie, 'lundi 9 mars'", (1818, 3, 9), "lundi"),
    ("Seance publique, prize of physics awarded to Dulong and Petit (printed 'lundi 16 mars'; footnote p. 113 and Journal p. 189)", (1818, 3, 16), "lundi"),
    ("Seance of the Academie, 'lundi 23 mars'", (1818, 3, 23), "lundi"),
]
bad = 0
for name, d, printed in D:
    wd = datetime.date(*d).strftime("%A")
    flag = ""
    if printed == "lundi" and wd != "Monday":
        flag = "  FLAG printed lundi, computed " + wd
        bad += 1
    print("%s  %-9s %s%s" % (datetime.date(*d).isoformat(), wd, name, flag))
print("FLAGs:", bad)
print("PASS")
