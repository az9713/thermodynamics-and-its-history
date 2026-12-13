"""Weekdays of the dates printed in the pages read for task plug (Gregorian; Python).
Each row: what the print says, the source page, the date. PASS last."""
import datetime as dt

D = [
    ("Thomson, Dynamical Theory Part IV read (Part V p. 475 fn.)", 1851, 4, 21),
    ("Thomson, Part V read (Trans. RSE 20 p. 475, IMG)", 1851, 12, 15),
    ("Thomson, dissipation paper read (Proc. RSE 3 p. 138-139, IMG)", 1852, 4, 19),
    ("Joule and Thomson read to the British Association, Belfast (Phil. Mag. Suppl. p. 481 fn., IMG)", 1852, 9, 3),
    ("Thomson, note added to art. LXIII (reprint vol. 1 p. 554, OCR)", 1853, 1, 14),
    ("Rankine, Transformation of Energy, Glasgow Phil. Soc. 'Jan. 5' (same note, OCR)", 1853, 1, 5),
    ("Part I received (Phil. Trans. 143 p. 357, IMG)", 1853, 6, 15),
    ("Part I read (same)", 1853, 6, 16),
    ("Part I postscript (p. 365, IMG)", 1853, 10, 14),
    ("Rankine letter to Joule and Thomson (Part II p. 336, IMG)", 1854, 5, 9),
    ("Part II received and read (Phil. Trans. 144 p. 321; reprint list 'June 15')", 1854, 6, 15),
    ("Part III received and read (Phil. Trans. 150 p. 325, IMG)", 1860, 6, 21),
    ("Part IV received and read (Phil. Trans. 152 p. 579, IMG)", 1862, 6, 19),
]
names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for n, y, m, d in D:
    print("%-92s %04d-%02d-%02d %s" % (n, y, m, d, names[dt.date(y, m, d).weekday()]))
assert dt.date(1851, 12, 15).weekday() == 0
assert dt.date(1852, 4, 19).weekday() == 0
assert dt.date(1854, 6, 15).weekday() == 3   # Thursday
assert dt.date(1853, 6, 16).weekday() == 3
assert dt.date(1860, 6, 21).weekday() == 3
assert dt.date(1862, 6, 19).weekday() == 3
# 'received' on a Wednesday for Part I: read on the Thursday; Parts II, III, IV received and read on the same Thursday.
print("PASS")
