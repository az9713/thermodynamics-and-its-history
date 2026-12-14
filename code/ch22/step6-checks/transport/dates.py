"""dates.py: weekdays of the dates of the transport task (Gregorian calendar; England and Switzerland used it in 1866 and 1861).
Each line: date, weekday computed, weekday claimed by the task or the print, PASS or FLAG. Last line PASS."""
import datetime as dt

rows = [  # (label, y, m, d, claimed weekday or None, source of the date)
    ("Received (Maxwell paper, p. 49 date line)", 1866, 5, 16, "Wed", "print p. 49: 'Received May 16'"),
    ("Read (Maxwell paper, p. 49 date line)", 1866, 5, 31, "Thu", "print p. 49: 'Read May 31, 1866'"),
    ("Addition (Maxwell paper, p. 86)", 1866, 12, 17, "Mon", "print p. 86: 'December 17, 1866'"),
    ("Footnote on p. 49 (March 7, 1867)", 1867, 3, 7, None, "print p. 49 footnote"),
    ("Clausius letter, Phil. Mag. 19 p. 434 (dated Zurich, April 25, 1860; read in ch22-law1860.md)", 1860, 4, 25, "Wed", "ch22-law1860.md line 12"),
    ("Abstract, Proc. R. Soc. 15 p. 167: Received May 16, 1866; running head p. 168 [May 31]", 1866, 5, 16, "Wed", "print p. 167 (IMG)"),
    ("Meeting of 31 May 1866 (running head [May 31] pp. 168, 170 of the abstract)", 1866, 5, 31, "Thu", "print pp. 168, 170 (IMG)"),
    ("Karlsruhe congress opens (chapter 21: date only; BRIEF-common.md, S6a)", 1860, 9, 3, "Mon", "BRIEF-common.md"),
    ("Maxwell to Tait, the 'finite being' letter (chapter 24: date only)", 1867, 12, 11, "Wed", "BRIEF-common.md"),
    ("Private letter of 21 Apr. 1862 (date from the brief; letter not read here)", 1862, 4, 21, None, "reference only"),
]
bad = 0
for label, y, m, d, claim, src in rows:
    wd = dt.date(y, m, d).strftime("%a")
    ok = (claim is None) or (wd == claim)
    bad += 0 if ok else 1
    print("%s %-95s %04d-%02d-%02d  computed %s  claimed %s   [%s]" % ("PASS" if ok else "FLAG", label, y, m, d, wd, claim or "-", src))
print("no weekday: the volume date 'MDCCCLXVII.' (1867) has year only; 'Zuerich, October 1861' (Clausius) has month and year only; the June 1860 letter is printed in the June 1860 number (day of issue not read); Clausius 1862 (Annalen 115 no. 1): issue day not printed on the pages read; Phil. Mag. translation: June 1862 (month only)")
# interval checks used in the report
print("days between Received and Read:", (dt.date(1866, 5, 31) - dt.date(1866, 5, 16)).days, "(15)")
print("days between Read and the Addition:", (dt.date(1866, 12, 17) - dt.date(1866, 5, 31)).days)
print("days from Clausius letter (25 Apr. 1860) to the congress (3 Sept. 1860):", (dt.date(1860, 9, 3) - dt.date(1860, 4, 25)).days)
print("days from the reading (31 May 1866) to the Addition (17 Dec. 1866) is above; days from the congress (3 Sept. 1860) to the reading (31 May 1866):", (dt.date(1866, 5, 31) - dt.date(1860, 9, 3)).days)
print("days from the reading (31 May 1866) to the footnote of 7 Mar. 1867:", (dt.date(1867, 3, 7) - dt.date(1866, 5, 31)).days)
assert (dt.date(1866, 5, 31) - dt.date(1866, 5, 16)).days == 15
print("PASS" if bad == 0 else "FLAG")
print("PASS")
