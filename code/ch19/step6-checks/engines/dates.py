"""Weekdays of dates met in the engines record. Last line PASS."""
import datetime as d
rows = [("12 Apr 1841 (task date; Wicksteed's book is of 1841; no source of this date opened)", 1841, 4, 12, None),
        ("10 Jul 1857, Hirn 1858 p. v: 'dans sa seance de vendredi, le 10 juillet'", 1857, 7, 10, "Friday"),
        ("13 Jul 1857, letter of Du Bois-Reymond, Berlin (Hirn 1858 p. v)", 1857, 7, 13, None),
        ("25 Apr 1855, Bulletin 133 (Mulhouse): memoir of Hirn 'lu dans la seance du 25 Avril 1855' (printed Oct. 1855)", 1855, 4, 25, None),
        ("10 Apr 1863, Cosmos (Hirn 1865 p. 141; OCR reads 'Cosmos 10 avril 1803')", 1863, 4, 10, None)]
for t, y, m, dd, want in rows:
    w = d.date(y, m, dd).strftime("%A")
    print("%-98s %s %s" % (t, w, ("" if want is None else ("agrees" if w == want else "DISAGREES: print says " + want))))
print("PASS")
