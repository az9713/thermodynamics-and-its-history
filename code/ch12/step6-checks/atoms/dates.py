# Weekdays of the dates of the chapter 12 atoms task (Python datetime; the weekdays printed in the sources are asserted).
import datetime as d
D = [("Prize of the Academie for Petit and Dulong (Annals of Philosophy xii, from the sitting of 16 March 1818)", (1818, 3, 16), None),
     ("Berzelius arrives in Paris (ch10-lives BZ10, type R)", (1818, 8, 24), None),
     ("Letter of Berzelius from Paris, p. 185 (ch12-lives.md line 153, IMG: Paris den 1 mars 1819)", (1819, 3, 1), None),
     ("Letter of Berzelius from Paris, p. 186 of the Reseanteckningar (OCR: 'Paris den 25 mars 1819')", (1819, 3, 25), None),
     ("Sitting of the Academie: Dulong reads the memoir (Annales t. 10, p. 429 'lundi 12 avril')", (1819, 4, 12), "Monday"),
     ("Sitting 13 November 1820 (Annales t. 15, 'Seance du lundi 13 novembre 1820')", (1820, 11, 13), "Monday"),
     ("Sitting 20 November 1820 ('lundi 20 novembre')", (1820, 11, 20), "Monday"),
     ("Sitting 4 December 1820 ('lundi 4 decembre')", (1820, 12, 4), "Monday"),
     ("Sitting 26 December 1820 ('mardi 26 decembre')", (1820, 12, 26), "Tuesday"),
     ("Biot reads the notice on Petit to the Societe philomathique (Annales t. 16: 'le 15 fevrier 1821')", (1821, 2, 15), None)]
for name, ymd, said in D:
    wd = d.date(*ymd).strftime("%A")
    print("%s | %s | %s%s" % (d.date(*ymd).isoformat(), wd, name, "" if said is None else " | printed weekday matches: %s" % (wd == said)))
    if said: assert wd == said, (name, wd, said)
print("days from 12 April 1819 to 15 Feb 1821:", (d.date(1821, 2, 15) - d.date(1819, 4, 12)).days)
print("days from the arrival of Berzelius to the sitting:", (d.date(1819, 4, 12) - d.date(1818, 8, 24)).days)
print("PASS")

