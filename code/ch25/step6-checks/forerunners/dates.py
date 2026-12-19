"""Chapter 25, task forerunners: weekday of every date used. Run: python -X utf8 -I dates.py (last line PASS).
OS dates (Russian prints) are shifted by 12 days (1800-1900) before the weekday is taken."""
from datetime import date, timedelta
D = [  # (label, y, m, d, calendar, expected weekday or None)
 ("Comptes rendus, sitting, note vis tellurique", 1862, 4, 7, "NS", "Monday"),
 ("Comptes rendus, sitting, Deville names de Chancourtois (issue 14 Apr)", 1862, 4, 14, "NS", "Monday"),
 ("Comptes rendus, sitting, first addition", 1862, 4, 21, "NS", "Monday"),
 ("Comptes rendus, sitting, second addition (16 parts)", 1862, 5, 5, "NS", "Monday"),
 ("Newlands, CN 7 p.70 (reprint head 'Feb. 7, 1863')", 1863, 2, 7, "NS", None),
 ("Newlands, CN 10 p.59 (reprint head 'July 30, 1864')", 1864, 7, 30, "NS", None),
 ("Newlands, CN 10 p.94 (cited 'August 20, 1864')", 1864, 8, 20, "NS", None),
 ("Newlands, CN 10 p.94 letter date as printed in reprint ('August 8, 1864')", 1864, 8, 8, "NS", None),
 ("Newlands, CN 12 p.83 issue (IMG, 'August 18, 1865')", 1865, 8, 18, "NS", "Friday"),
 ("Newlands, CN 12 p.83 letter date (IMG, 'August 8, 1865')", 1865, 8, 8, "NS", None),
 ("Newlands, CN 12 p.94 issue (cited 'August 25, 1865')", 1865, 8, 25, "NS", "Friday"),
 ("Chemical Society meeting, Newlands paper (CN 13 p.113, 'Thursday, March 1')", 1866, 3, 1, "NS", "Thursday"),
 ("Chemical News issue with the report (CN 13 p.113)", 1866, 3, 9, "NS", "Friday"),
 ("Chemical News issue with Newlands's reply (CN 13 p.130)", 1866, 3, 16, "NS", "Friday"),
 ("Newlands reply letter date (CN 13 p.130, 'March 14')", 1866, 3, 14, "NS", None),
 ("Mendeleev, table sent (OS 17 Feb 1869)", 1869, 2, 17, "OS", None),
 ("Mendeleev, Russian paper footnote (OS 5 Apr 1869)", 1869, 4, 5, "OS", None),
 ("Newlands at Chemical Society per Winkler 1886 p.196", 1886, 5, 20, "NS", "Thursday"),
 ("Faraday Lecture, Mendeleev", 1889, 6, 4, "NS", "Tuesday"),
]
for lab, y, m, d, cal, exp in D:
    dt = date(y, m, d)
    ns = dt + timedelta(days=12) if cal == "OS" else dt
    wd = ns.strftime("%A")
    extra = f"  (NS {ns.isoformat()})" if cal == "OS" else ""
    print(f"{y}-{m:02d}-{d:02d} {cal}: {wd}{extra}  {lab}")
    if exp: assert wd == exp, (lab, wd, exp)
print("Meyer 1870 text is dated 'Carlsruhe, im December 1869' (month only; no weekday).")
print("PASS")
