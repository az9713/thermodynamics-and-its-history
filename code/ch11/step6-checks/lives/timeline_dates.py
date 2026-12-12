"""Weekdays for the chapter-11 timeline (part 6 of ch11-lives.md). Prints a table, then PASS.
Julian dates (England before 1752) are converted by adding 10 days (1583 to 1700 rule: 1582-10-15 to 1700-02-28 gap is 10 days).
Republican: 1 vendemiaire an X = 1801-09-23 (BRIEF-common decision 7); months of 30 days."""
from datetime import date, timedelta

def wd(d):
    return d.strftime("%a")

def rep(year_an, month_idx, day):
    # an X starts 1801-09-23; an N starts 1801-09-23 + 365*(N-10) approx; only an X used here
    assert year_an == 10
    return date(1801, 9, 23) + timedelta(days=(month_idx - 1) * 30 + day - 1)

rows = {
    "Principia imprimatur, 5 July 1686 Julian": date(1686, 7, 5) + timedelta(days=10),
    "Gay-Lussac reads at Institut": date(1806, 9, 15),
    "Arcueil preface signed": date(1807, 7, 9),
    "Poisson to Bureau": date(1808, 8, 24),
    "Iodine shown to Davy (Faraday journal)": date(1813, 11, 23),
    "Laplace reads sound note": date(1816, 12, 23),
    "Dulong-Petit (chapter 12, date only)": date(1819, 4, 12),
    "Conservatoire ordinance": date(1819, 11, 25),
    "Sound experiments night 1": date(1822, 6, 21),
    "Sound experiments night 2": date(1822, 6, 22),
    "Berthollet death": date(1822, 11, 6),
    "Cuvier eloge read": date(1824, 6, 7),
    "Laplace death": date(1827, 3, 5),
    "Laplace funeral": date(1827, 3, 7),
    "1 messidor an X": rep(10, 10, 1),
    "30 messidor an X": rep(10, 10, 30),
    "1 brumaire an VIII (an VIII starts 1799-09-23)": date(1799, 9, 23) + timedelta(days=30),
}
for k, v in rows.items():
    print(v.isoformat(), wd(v), k)

assert rows["Laplace death"].weekday() == 0          # Monday, 5 Mar 1827
assert rows["Laplace funeral"].weekday() == 2        # Wednesday
assert rows["Sound experiments night 1"].weekday() == 4  # Friday (BDL: "vendredi et samedi")
assert rows["Sound experiments night 2"].weekday() == 5
assert rows["Laplace reads sound note"].weekday() == 0   # Monday (ch11-sound.md says Monday)
assert rows["1 messidor an X"] == date(1802, 6, 20)
print("PASS")
