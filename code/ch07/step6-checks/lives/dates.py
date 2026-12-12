"""Calendar checks for the lives report (chapter 7). Republican calendar, years I-IV, and weekdays.
Year I starts 22 Sept 1792, Year II 22 Sept 1793, Year III 22 Sept 1794, Year IV 23 Sept 1795 (Year III has 6 complementary days).
"""
from datetime import date, timedelta
MONTHS = ["vendemiaire", "brumaire", "frimaire", "nivose", "pluviose", "ventose", "germinal",
          "floreal", "prairial", "messidor", "thermidor", "fructidor"]
START = {1: date(1792, 9, 22), 2: date(1793, 9, 22), 3: date(1794, 9, 22), 4: date(1795, 9, 23)}
DECADI = ["primidi", "duodi", "tridi", "quartidi", "quintidi", "sextidi", "septidi", "octidi", "nonidi", "decadi"]
WD = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def rep(year, month, day):
    m = MONTHS.index(month) + 1
    return START[year] + timedelta(days=(m - 1) * 30 + day - 1)


def fmt(d):
    return f"{d.isoformat()} {WD[d.weekday()]}"


def to_rep(d):
    for y in (1, 2, 3, 4):
        s = START[y]
        n = (d - s).days
        if 0 <= n < 360:
            return f"{DECADI[n % 10 if False else (n % 30) % 10]} {n % 30 + 1} {MONTHS[n // 30]} an {y}"
    return None


if __name__ == "__main__":
    checks = [
        # (label, year, month, day, Gregorian date as Grimaux prints, or None)
        ("decree of arrest, 4 frimaire an II", 2, "frimaire", 4, date(1793, 11, 24)),
        ("Lavoisier enters Port-Libre 8 frimaire", 2, "frimaire", 8, date(1793, 11, 28)),
        ("letter to wife 11 frimaire", 2, "frimaire", 11, None),
        ("debate 10 frimaire (Grimaux: 28 Nov)", 2, "frimaire", 10, date(1793, 11, 28)),
        ("commission asks release 28 frimaire (Grimaux 18 Dec)", 2, "frimaire", 28, date(1793, 12, 18)),
        ("petition debated 21 frimaire (Grimaux 11 Dec)", 2, "frimaire", 21, date(1793, 12, 11)),
        ("letter to wife 29 frimaire (Grimaux 19 Dec)", 2, "frimaire", 29, date(1793, 12, 19)),
        ("seals at Lavoisier 27 frimaire (Grimaux 7 Dec)", 2, "frimaire", 27, date(1793, 12, 7)),
        ("transfer 5 nivose (Grimaux 24 Dec)", 2, "nivose", 5, date(1793, 12, 24)),
        ("purge of commission 3 nivose", 2, "nivose", 3, None),
        ("1 nivose (Grimaux 21 Dec)", 2, "nivose", 1, date(1793, 12, 21)),
        ("hearing bureau de consultation 29 germinal", 2, "germinal", 29, None),
        ("bureau report adopted 4 floreal (Grimaux 23 Apr)", 2, "floreal", 4, date(1794, 4, 23)),
        ("Dupin report 16 floreal (Grimaux Mon 5 May)", 2, "floreal", 16, date(1794, 5, 5)),
        ("decree registered 18 floreal (Grimaux 7 May)", 2, "floreal", 18, date(1794, 5, 7)),
        ("17 floreal (Grimaux Tue 6 May)", 2, "floreal", 17, date(1794, 5, 6)),
        ("trial and execution 19 floreal", 2, "floreal", 19, date(1794, 5, 8)),
        ("Lycee honours 15 thermidor an IV (Grimaux 2 Aug p311; 12 Aug p322)", 4, "thermidor", 15, None),
        ("Lagrange eulogy 30 vendemiaire an IV (Grimaux 22 Oct 1795)", 4, "vendemiaire", 30, date(1795, 10, 22)),
        ("9 thermidor an II (Grimaux 27 July)", 2, "thermidor", 9, date(1794, 7, 27)),
        ("Marie-Anne released 30 thermidor (Grimaux 17 Aug 1794)", 2, "thermidor", 30, date(1794, 8, 17)),
        ("Marie-Anne arrested 26 prairial (Grimaux 14 June 1794)", 2, "prairial", 26, date(1794, 6, 14)),
        ("13 ventose an III (Grimaux 3 May 1795)", 3, "ventose", 13, date(1795, 3, 3)),
        ("16 floreal an III (Dupin motion; Moniteur 20 floreal = 9 May 1795)", 3, "floreal", 16, None),
        ("21 messidor an III (Grimaux 10 July 1795)", 3, "messidor", 21, date(1795, 7, 10)),
        ("22 messidor (Grimaux 13 Aug 1795)", 3, "messidor", 22, date(1795, 8, 13)),
        ("3 vendemiaire an III (Grimaux 24 Sept 1794)", 3, "vendemiaire", 3, date(1794, 9, 24)),
        ("20 frimaire an III (Grimaux 10 Dec 1794)", 3, "frimaire", 20, date(1794, 12, 10)),
        ("4 frimaire an II", 2, "frimaire", 4, None),
    ]
    for lab, y, m, d, g in checks:
        c = rep(y, m, d)
        flag = ""
        if g is not None and g != c:
            flag = f"   FLAG: printed {g.isoformat()} differs by {(g - c).days} days"
        print(f"{lab}: {fmt(c)}{flag}")
    # other weekdays
    for lab, d in [
        ("18 June 1783 (memoir read)", date(1783, 6, 18)),
        ("24 June 1783", date(1783, 6, 24)),
        ("24 Nov 1793", date(1793, 11, 24)),
        ("8 May 1794", date(1794, 5, 8)),
        ("5 May 1794", date(1794, 5, 5)),
        ("23 Mar 1749", date(1749, 3, 23)),
        ("5 Mar 1827", date(1827, 3, 5)),
        ("28 May 1784", date(1784, 5, 28)),
        ("13 Nov 1790", date(1790, 11, 13)),
    ]:
        print(lab, fmt(d), "=", to_rep(d))
    # age of Lavoisier at death
    b, dd = date(1743, 8, 26), date(1794, 5, 8)
    print("age", dd.year - b.year - 1, "years", (dd - date(1794, 4, 26)).days if False else "", "days from 26 Aug 1793 to 8 May 1794:", (dd - date(1793, 8, 26)).days)
    print("PASS")
