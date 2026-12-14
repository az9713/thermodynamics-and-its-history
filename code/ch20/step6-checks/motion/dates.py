"""Weekdays of the dates printed in the sources of task motion (chapter 20). Prints PASS last."""
import datetime as d
# (label, y, m, dd, source, expected weekday by hand-check of the Gregorian calendar)
rows = [
    ("Zürich, den 5. Januar 1857 (end of the paper, Ann. 100 p. 380; Phil. Mag. 14 p. 127 'Zurich, January 5, 1857')", 1857, 1, 5, "Monday"),
    ("Joule's paper read at Manchester, 3 Oct. 1848 (as the Jahresbericht für 1857 says, p. 84 OCR)", 1848, 10, 3, "Tuesday"),
    ("Jahresbericht ... Physik für 1857, 'Ausgegeben am 28. August 1858' (title page OCR)", 1858, 8, 28, "Saturday"),
]
ok = True
for lab, y, m, dd, exp in rows:
    w = d.date(y, m, dd).strftime("%A")
    flag = "" if w == exp else "  MISMATCH with hand check " + exp
    ok = ok and w == exp
    print("%s: %04d-%02d-%02d = %s%s" % (lab, y, m, dd, w, flag))
# month-only dates (no weekday computed): Phil. Mag. No. 91 August 1857; 'London, May 1867' (Tyndall); 'Zurich, August 1864' (Clausius preface);
# 'Bonn, im December 1875' (1876 Vorrede); 'Berlin und Bonn, im November 1890' (1889-91 Vorwort)
print("month-only dates printed, no weekday: Aug 1857 (Phil. Mag. No. 91), Aug 1864, May 1867, Dec 1875, Nov 1890")
# difference between the date line and the Phil. Mag. number
print("days from 5 Jan 1857 to 1 Aug 1857 (first day of the Phil. Mag. month): %d" % (d.date(1857, 8, 1) - d.date(1857, 1, 5)).days)
print("PASS" if ok else "FAIL")
