# Weekdays of every dated act named in ch18-lives.md. Run: python -X utf8 -I dates.py
# Each row: (y, m, d, expected weekday, what). A wrong expected weekday fails the run.
import datetime as dt

ROWS = [
 (1850, 8,15,"Thu","Thomson to Rankine on Clausius's paper in Poggendorff (Thompson vol.1 p.223, OCR; the year follows the book's order of entries)"),
 (1851,12,15,"Mon","Thomson, mechanical theory of electric currents, RSE (footnote in reprint 1882 p.233)"),
 (1852, 7,13,"Tue","Thomson to his sister: Margaret Crum has consented (Thompson vol.1 p.232, IMG)"),
 (1854, 9,14,"Thu","Tait appointed Professor of Mathematics, Queen's College Belfast (Knott p.12, OCR)"),
 (1831, 4,28,"Thu","Tait born at Dalkeith (Knott, OCR)"),
 (1852, 9, 3,"Fri","Joule and Thomson paper read at the British Association, Belfast"),
 (1852,12,11,"Sat","Rankine to Joule (B4)"),
 (1852,12,24,"Fri","second date of the Rankine letter group (B4)"),
 (1853, 1, 5,"Wed","date in Annalen/Phil.Mag. group (part1)"),
 (1853, 1,17,"Mon","date in Annalen/Phil.Mag. group (part1)"),
 (1853, 6, 2,"Thu","Rankine elected FRS"),
 (1853, 6,15,"Wed","Part I received"),
 (1853, 6,16,"Thu","Part I read"),
 (1853,10,14,"Fri","Part I postscript"),
 (1853,12, 5,"Mon","date in part1 (Helmholtz/Clausius exchange)"),
 (1853,12,29,"Thu","close of the Annalen group with the Erwiederung (OCR order)"),
 (1854, 1,19,"Thu","date in part1"),
 (1854, 6,15,"Thu","Part II received and read"),
 (1855, 7,24,"Tue","Thomson to Helmholtz, Creuznach (Thompson vol.1 p.309)"),
 (1855, 8, 6,"Mon","Helmholtz to his wife on meeting Thomson (Thompson p.310)"),
 (1855, 9,12,"Wed","British Association meeting, Glasgow"),
 (1856, 3,20,"Thu","Clausius letter, Zurich (B1)"),
 (1856, 5,12,"Mon","Thomson letter, Oakfield (B1)"),
 (1856,10,20,"Mon","Joule note, Oakfield (B8)"),
 (1856,11,16,"Sun","Clausius reply, Zurich (B8)"),
 (1860, 6,21,"Thu","Part III received and read"),
 (1862, 6,19,"Thu","Part IV received and read"),
 (1862, 1,27,"Mon","Clausius reads at Zurich (ch18-entropy L-S18-5)"),
 (1863, 8,25,"Tue","Clausius reads at Samaden (ch18-entropy L-S18-6)"),
 (1865, 4,24,"Mon","Clausius reads at Zurich the paper of Annalen 125 (ch18-entropy L-S18-1)"),
 (1865, 8,22,"Tue","Clausius reads at Geneva (B2)"),
 (1865, 9, 4,"Mon","Rankine 'entropie' footnote date (B2)"),
 (1865,11,15,"Wed","Rankine writes to the editors (B2)"),
 (1901, 7,13,"Sat","Thomson to Chrystal on Tait (Thompson vol.1 p.452)"),
]

def main():
    bad = 0
    for y, m, d, exp, what in ROWS:
        got = dt.date(y, m, d).strftime("%a")
        ok = got == exp
        bad += not ok
        print(f"{y}-{m:02d}-{d:02d} {got} {'ok' if ok else 'WRONG (expected '+exp+')'}  {what}")
    d1, d2 = dt.date(1856, 3, 20), dt.date(1856, 5, 12)
    assert (d2 - d1).days == 53 and (dt.date(1856, 11, 16) - dt.date(1856, 10, 20)).days == 27
    print("PASS" if not bad else "FAIL")
    raise SystemExit(bad)

main()
