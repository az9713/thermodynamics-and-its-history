"""Weekdays of the dates in ch12-lives.md. Prints each date and PASS if every asserted weekday holds."""
import datetime as d

# (y, m, d, label, weekday printed by a document or named by the task; None = no claim, print only)
ROWS = [
    (1785, 2, 12, "Dulong birth (usual statement 12 Feb; task says Saturday)", "Saturday"),
    (1791, 10, 2, "Petit birth (Biot 1821 p. 327)", "Sunday"),
    (1814, 11, 4, "Petit marriage (MacTutor, marriage certificate; SEC)", None),
    (1815, 5, 29, "paper on expansion read (task, to test)", None),
    (1817, 4, 5, "Petit's wife dies (Biot p. 335)", None),
    (1818, 2, 21, "Petit named member of the Societe philomathique (Biot p. 328, IMG)", "Saturday"),
    (1818, 3, 2,"prize report (AC7 p. 322: 'lundi 2 mars')", "Monday"),
    (1818, 3, 16, "prize awarded (AC7 p. 324)", "Monday"),
    (1818, 3, 23, "letter of Berzelius read (AC7 p. 324)", "Monday"),
    (1818, 10, 19, "Berzelius letter, Paris", None),
    (1819, 1, 15, "Berzelius letter, Paris", None),
    (1819, 3, 1, "Berzelius letter, Arcueil (p. 184)", None),
    (1819, 2, 6, "Berzelius letter, Arcueil", "Saturday"),
    (1819, 3, 25, "Berzelius letter, Paris", "Thursday"),
    (1819, 4, 16, "Berzelius letter, Paris", "Friday"),
    (1819, 5, 12, "Berzelius letter, Paris", "Wednesday"),
    (1819, 5, 13, "Jouy visit with Dulong", "Thursday"),
    (1819, 6, 12, "Berzelius leaves Paris", "Saturday"),
    (1814, 11, 4, "Petit marriage Friday (MacTutor)", "Friday"),
    (1817, 4, 5, "Petit wife death Saturday", "Saturday"),
    (1819, 1, 15, "Berzelius letter Friday", "Friday"),
    (1819, 5, 2, "Berzelius letter Sunday", "Sunday"),
    (1819, 3, 1, "Berzelius letter Monday", "Monday"),
    (1818, 10, 19, "Berzelius letter Monday", "Monday"),
    (1819, 4, 12,"Petit and Dulong memoir presented (Biot p. 333)", "Monday"),
    (1819, 4, 19, "Berzelius reads analyses at the Institut ('Nästa måndag')", "Monday"),
    (1819, 5, 2, "Berzelius letter, Paris (p. 190)", None),
    (1820, 6, 21, "Petit dies (Biot p. 335)", "Wednesday"),
    (1821, 2, 15, "Biot reads the notice at the Societe philomatique", None),
    (1823, 1, 20, "presentation of candidates (AC22, 'lundi 20 janvier')", "Monday"),
    (1823, 1, 27, "Dulong elected (AC22, 'lundi 27 janvier')", "Monday"),
    (1823, 3, 31, "ordinance confirming Dulong read (AC22, 'lundi 31 mars')", "Monday"),
    (1823, 9, 15, "Dulong and Thenard note read (AC23 p. 440)", "Monday"),
    (1838, 7, 19, "Dulong death (Wikipedia fr, SEC)", None),
    (1838, 7, 18, "Dulong death (usual statement; task says Wednesday)", "Wednesday"),
    (1838, 7, 20, "Dulong funeral (Arago p. 581 note)", "Friday"),
    (1838, 7, 23, "Academie seance after funeral (CR7)", "Monday"),
    (1838, 7, 30, "Minister asks for a Director (CR7)", "Monday"),
    (1838, 8, 20, "commission presents Coriolis (CR7)", "Monday"),
    (1838, 8, 27, "Coriolis elected (CR7)", "Monday"),
    (1838, 9, 17, "Arago on Dulong's papers (CR7)", "Monday"),
    (1838, 10, 22, "Demonville candidacy (CR7)", "Monday"),
    (1838, 12, 5, "CR7 header OCR 'LUNDI 5 DECEMBRE': 5 Dec is not a Monday (see next row)", "Wednesday"),
    (1838, 12, 3, "physics seat adjourned (CR7; header read '5' by OCR, Monday is 3 Dec)", "Monday"),
    (1838, 12, 10, "next seance 'LUNDI 10 DECEMBRE' (CR7)", "Monday"),
]

bad = []
for y, m, dd, label, claim in ROWS:
    wd = d.date(y, m, dd).strftime("%A")
    flag = "" if claim is None else ("ok" if wd == claim else "MISMATCH (claim %s)" % claim)
    print("%04d-%02d-%02d %-9s %s %s" % (y, m, dd, wd, label, flag))
    if flag.startswith("MISMATCH"):
        bad.append(label)
print("FAIL: " + "; ".join(bad) if bad else "PASS")
