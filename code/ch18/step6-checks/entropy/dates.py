"""Weekdays of the dates in the entropy task (chapter 18). Each date is printed with its weekday (Gregorian).
Expected weekdays are those that the heads or the brief name; a mismatch prints FLAG (not a failure)."""
import datetime as dt

# (label, date, expected weekday or None, where the date comes from)
rows = [
    ("Clausius reads at Zurich (head of Annalen 125 p. 353)", dt.date(1865, 4, 24), "Monday", "Annalen 125 p. 353, IMG"),
    ("Clausius reads at Geneva (brief, recollection)", dt.date(1865, 8, 22), "Tuesday", "brief, recollection"),
    ("Clausius reads disgregation paper at Zurich (Abhandlungen 1864 head, OCR)", dt.date(1862, 1, 27), "Monday", "Abh. I p. 242, OCR"),
    ("Thomson reads the Earth paper (head, IMG p. 157)", dt.date(1862, 4, 28), "Monday", "Trans. RSE 23 p. 157, IMG"),
    ("Clausius reads at Samaden (head of Annalen 120 p. 426)", dt.date(1863, 8, 25), None, "Annalen 120 p. 426, IMG; no weekday in print"),
    ("Clausius lecture at Frankfurt a. M. (title page of 'Ueber den zweiten Hauptsatz', OCR)", dt.date(1867, 9, 23), None, "berdenzweitenha00claugoog OCR line 158"),
]
bad = 0
for label, d, exp, src in rows:
    wd = d.strftime("%A")
    flag = "" if exp is None or wd == exp else "  FLAG expected " + exp
    print("%s | %s | %s | %s%s" % (d.isoformat(), wd, label, src, flag))
    bad += 1 if flag else 0
# extra dates are added by later parts through EXTRA
EXTRA = []
for label, y, m, dd in EXTRA:
    d = dt.date(y, m, dd)
    print("%s | %s | %s" % (d.isoformat(), d.strftime("%A"), label))
print("flags:", bad)
print("PASS")
