"""Weekdays and day counts for every full date used in ch20-lives.md. Each date has a source tag (see the report).
A date with no day printed (month or year only) is NOT in this list: such dates get a range in the report."""
from datetime import date

D = {
    "Krönig b.": (date(1822, 9, 20), "de.wikipedia (SEC, not opened further)"),
    "Buijs-Ballot b.": (date(1817, 10, 10), "KNAW biography (SEC)"),
    "Herapath b.": (date(1790, 5, 30), "DSB via encyclopedia.com (SEC)"),
    "Herapath MS submitted to Davies Gilbert": (date(1820, 5, 24), "Brush 1963, Notes Rec. R. Soc. 18 p. 161 (SEC)"),
    "Davy President": (date(1820, 11, 30), "Brush 1963 (SEC)"),
    "Waterston MS dated": (date(1845, 9, 1), "ch20-forerunners.md"),
    "Waterston MS received RS": (date(1845, 12, 11), "ch20-forerunners.md"),
    "Waterston MS read RS": (date(1846, 3, 5), "ch20-forerunners.md"),
    "Joule reads at Manchester": (date(1848, 10, 3), "ch20-forerunners.md"),
    "Clausius paper dated": (date(1857, 1, 5), "ch20-motion.md"),
    "Clausius Zuerich lecture": (date(1857, 2, 12), "title page, e-rara / swisscollections (REC)"),
    "Joule letter": (date(1857, 8, 22), "ch20-forerunners.md"),
    "Buijs-Ballot Bonn lecture": (date(1857, 9, 22), "Amtlicher Bericht 33 (Bonn), OCR"),
    "Clausius Karlsruhe lecture": (date(1858, 9, 18), "Amtlicher Bericht 34 (Karlsruhe), OCR"),
    "Clausius marriage": (date(1859, 11, 13), "LIVES.md"),
    "Waterston d.": (date(1883, 6, 18), "DSB, MacTutor (SEC)"),
    "Waterston paper printed (Rayleigh)": (date(1892, 3, 23), "ch20-forerunners.md"),
    "Krönig d.": (date(1879, 6, 5), "de.wikipedia (SEC)"),
    "Buijs-Ballot d.": (date(1890, 2, 3), "KNAW (SEC)"),
    "Herapath d.": (date(1868, 2, 24), "DSB (SEC)"),
}
for k, (d, s) in D.items():
    print(f"{d.isoformat()}  {d.strftime('%A'):9}  {k}  [{s}]")

def gap(a, b):
    n = (D[b][0] - D[a][0]).days
    print(f"{n:6d} days: {a} -> {b}")
    return n

print()
assert gap("Herapath MS submitted to Davies Gilbert", "Davy President") == 190
assert gap("Waterston MS received RS", "Waterston MS read RS") == 84
gap("Waterston MS dated", "Waterston MS received RS")
gap("Waterston MS read RS", "Waterston paper printed (Rayleigh)")
gap("Joule reads at Manchester", "Joule letter")
assert gap("Clausius paper dated", "Clausius Zuerich lecture") == 38
gap("Clausius Zuerich lecture", "Buijs-Ballot Bonn lecture")
gap("Clausius paper dated", "Buijs-Ballot Bonn lecture")
assert gap("Buijs-Ballot Bonn lecture", "Clausius Karlsruhe lecture") == 361
gap("Clausius Karlsruhe lecture", "Clausius marriage")
gap("Joule letter", "Buijs-Ballot Bonn lecture")
# Krönig signed "Berlin, im Juli 1856": day not printed, so a range
k0, k1 = date(1856, 7, 1), date(1856, 7, 31)
r0, r1 = (D["Clausius paper dated"][0] - k1).days, (D["Clausius paper dated"][0] - k0).days
print(f"{r0} to {r1} days: Krönig signed July 1856 (day not printed) -> Clausius dated 5 Jan 1857")
assert (r0, r1) == (158, 188)
# the weekday of Bonn lecture and Karlsruhe lecture
assert D["Clausius Karlsruhe lecture"][0].strftime("%A") == "Saturday"
assert D["Waterston MS read RS"][0].strftime("%A") == "Thursday"
assert D["Clausius paper dated"][0].strftime("%A") == "Monday"
# Part A7: the join with chapter 19 (dates from ch19-lives.md and ch18-lives.md, not re-opened here)
JOIN = [
    (date(1855, 8, 29), "Wed", "Clausius called to Zuerich Polytechnikum (LIVES.md)"),
    (date(1856, 3, 20), "Thu", "Clausius letter to the Phil. Mag. (ch18/ch19)"),
    (date(1856, 5, 12), "Mon", "Thomson's answer (ch18 B1)"),
    (date(1856, 10, 20), "Mon", "Joule's note (ch18 B8)"),
    (date(1856, 11, 16), "Sun", "Clausius's reply to Joule (ch18 B8)"),
    (date(1857, 1, 5), "Mon", "gas paper dated (ch20-motion.md)"),
    (date(1857, 2, 12), "Thu", "Zuerich popular lecture on heat (new, REC)"),
    (date(1857, 3, 22), "Sun", "report on Hirn signed (ch19 B5)"),
    (date(1857, 7, 10), "Fri", "Berlin Society hears the commission's report (ch19)"),
    (date(1857, 8, 22), "Sat", "Joule's letter to the editors (ch20-forerunners.md)"),
    (date(1857, 9, 22), "Tue", "Buijs-Ballot lectures at Bonn (new, OCR)"),
    (date(1858, 8, 14), "Sat", "paper on the mean path dated (ch20-path.md)"),
    (date(1858, 9, 18), "Sat", "Clausius lectures at Karlsruhe (new, OCR)"),
    (date(1859, 9, 22), "Thu", "preface of the Manual (ch19)"),
    (date(1859, 11, 13), "Sun", "marriage (LIVES.md)"),
]
print()
prev = None
for d, wd, what in JOIN:
    assert d.strftime("%a") == wd, (d, wd)
    print(f"{d.isoformat()} {wd}  {'' if prev is None else str((d - prev).days).rjust(4) + ' days after previous'}  {what}")
    prev = d
jd = {w: d for d, _, w in JOIN}
n76 = (date(1857, 3, 22) - date(1857, 1, 5)).days
print("gas paper -> report on Hirn:", n76, "days")
assert n76 == 76

# New: Krönig's reading before the Berlin Physical Society (Fortschritte d. Physik 1855, XI, p. XIII, IMG leaf 18 of diefortschritte72gesegoog).
# The printed list gives the date once for a group: "30. Mai" R. Hagen (2 papers) and Krönig. Test: the sessions listed for 1856 fall on Fridays.
sessions = [(1856, 1, 25), (1856, 3, 7), (1856, 4, 18), (1856, 5, 2), (1856, 5, 16), (1856, 5, 30), (1856, 7, 25), (1856, 10, 17),
            (1856, 10, 31), (1856, 11, 14), (1856, 11, 28), (1856, 12, 12), (1857, 1, 9), (1857, 1, 23), (1857, 2, 6), (1857, 2, 20),
            (1857, 3, 6), (1857, 3, 20), (1857, 4, 3), (1857, 4, 17), (1857, 5, 1), (1857, 5, 15)]
bad = [s for s in sessions if date(*s).strftime("%A") != "Friday"]
print("sessions not on a Friday:", bad)
assert not bad
kr = date(1856, 5, 30)
j0, j1 = date(1856, 7, 1), date(1856, 7, 31)
print(f"Kroenig reads {kr} (Friday); signature 'Berlin, im Juli 1856' is {(j0 - kr).days} to {(j1 - kr).days} days later;",
      f"Clausius's paper is dated {(date(1857, 1, 5) - kr).days} days after the reading;",
      f"Kroenig's second reading 20 Mar 1857 is {(date(1857, 3, 20) - date(1857, 1, 5)).days} days after Clausius's date")
assert (j0 - kr).days == 32 and (j1 - kr).days == 62 and (date(1857, 1, 5) - kr).days == 220
# Session headings of the two congress reports as printed: Bonn "2. Sitzung: Montag, den 21. September", "3. Sitzung: Dienstag, den 22. September" (1857);
# Karlsruhe Section V "Erste Sitzung am 17. September 1858", "Zweite Sitzung am 18. September 1858" (no weekday printed).
assert date(1857, 9, 21).strftime("%A") == "Monday" and date(1857, 9, 22).strftime("%A") == "Tuesday"
print("17 Sep 1858:", date(1858, 9, 17).strftime("%A"), "; 18 Sep 1858:", date(1858, 9, 18).strftime("%A"))
print("8 May 1857 (Crossref date of MNRAS 17 no. 7):", date(1857, 5, 8).strftime("%A"),
      "; days from Waterston's Bombay experiment (Nov 1855, day not printed) not computed")
print("Herapath memoir dated 23 May 1820 (Annals p. 273) vs Brush 24 May 1820:", (date(1820, 5, 24) - date(1820, 5, 23)).days, "day")

# Part C: every full date of the timeline, in order, with weekday and days since the previous full date
TL = [date(1820, 5, 23), date(1845, 9, 1), date(1845, 12, 11), date(1846, 3, 5), date(1848, 10, 3), date(1856, 3, 20), date(1856, 5, 12),
      date(1856, 5, 30), date(1856, 10, 20), date(1856, 11, 16), date(1857, 1, 5), date(1857, 2, 12), date(1857, 3, 20), date(1857, 3, 22),
      date(1857, 5, 8), date(1857, 7, 10), date(1857, 8, 22), date(1857, 9, 22), date(1858, 8, 14), date(1858, 9, 18), date(1859, 9, 22),
      date(1859, 11, 13)]
print()
assert TL == sorted(TL)
for a, b in zip([None] + TL, TL):
    print(b.isoformat(), b.strftime("%a"), "" if a is None else (b - a).days)
print("PASS")
