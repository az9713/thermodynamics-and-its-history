"""Weekday of every date used in ch19-lives.md. Run: python -X utf8 -I dates.py
A row with an expected weekday must match, or the script stops with an error.
A row with None only prints (the report does not claim a weekday for it)."""
import datetime as dt

D = [  # (y, m, d, expected weekday or None, what)
    (1821, 9, 12, "Wed", "Napier born, Camlachie (MacLehose, Royal Society record)"),
    (1853, 6, 2, "Thu", "Rankine FRS (DNB day; Proc. R. S. 1873 gives year only)"),
    (1853, 6, 9, "Thu", "patent No. 1416 Napier and Rankine, air engine"),
    (1854, 12, 2, "Sat", "patent No. 2535 of 1854 (abridgment); No. 2547 lies between this and 5 Dec"),
    (1854, 12, 5, "Tue", "patent No. 2555 of 1854 (abridgment)"),
    (1855, 2, 23, "Fri", "patent No. 401 Rankine and John Thomson (cable laying)"),
    (1855, 4, 25, "Wed", "Hirn reads Bulletin 133, steam jackets"),
    (1855, 11, 7, "Wed", "Rankine commission as Regius Professor (Gordon obituary)"),
    (1855, 12, 10, "Mon", "Rankine inaugural discourse (Tait)"),
    (1856, 3, 20, "Thu", "Clausius letter to Thomson (ch18-lives B1)"),
    (1856, 5, 12, "Mon", "Thomson answer to Clausius (ch18-lives B1)"),
    (1856, 10, 20, "Mon", "Joule note on Clausius (ch18-lives B8)"),
    (1856, 11, 16, "Sun", "Clausius reply to Joule (ch18-lives B8)"),
    (1815, 8, 21, None, "Hirn born, Logelbach"),
    (1890, 1, 14, None, "Hirn dies, Colmar"),
    (1828, 11, 30, None, "Zeuner born, Chemnitz"),
    (1907, 10, 17, None, "Zeuner dies, Dresden"),
    (1855, 8, 29, None, "Clausius called to Zurich (LIVES.md)"),
    (1854, 6, 28, None, "Hirn submits friction memoir to Societe industrielle (Caneva)"),
    (1857, 3, 22, "Sun", "Clausius signs his report on Hirn's essay, Zurich (Hirn 1858 p. 138, IMG)"),
    (1857, 5, 1, "Fri", "general meeting, Institution of Engineers in Scotland"),
    (1857, 7, 10, "Fri", "Berlin Physical Society hears the report on the prize essays"),
    (1857, 7, 13, "Mon", "du Bois-Reymond letter to Hirn, Berlin"),
    (1857, 10, 28, "Wed", "first meeting of the Institution, Rankine President"),
    (1857, 12, 23, "Wed", "Rankine communicates formula to the owner of the data"),
    (1858, 3, 31, "Wed", "seventh meeting, Rankine speaks of Clausius"),
    (1858, 4, 14, "Wed", "annual meeting, office-bearers 1858-59 (date not read: see report)"),
    (1859, 9, 22, "Thu", "preface of Rankine's Manual"),
    (1859, 11, 13, "Sun", "Clausius marries Adelheid Rimpau (LIVES.md)"),
    (1872, 12, 24, "Tue", "Rankine dies"),
    (1879, 12, 13, "Sat", "J. R. Napier dies (Nature: Saturday the 13th)"),
]
bad = 0
for y, m, d, exp, what in D:
    wd = dt.date(y, m, d).strftime("%a")
    ok = "" if exp is None else ("ok" if wd == exp else "MISMATCH expected " + exp)
    if ok.startswith("MISM"):
        bad += 1
    print(f"{y}-{m:02d}-{d:02d} {wd} {ok:4} {what}")
print("days from 2 Jun to 9 Jun 1853:", (dt.date(1853, 6, 9) - dt.date(1853, 6, 2)).days)
print("PASS" if not bad else "FAIL")
raise SystemExit(bad)
