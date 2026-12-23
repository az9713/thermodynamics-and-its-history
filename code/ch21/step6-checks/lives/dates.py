"""Weekdays and days between dates for the report ch21-lives.md (part C and the Karlsruhe table).
usage: python -X utf8 -I dates.py          Prints the table (date, weekday, days from the previous date in the list) and checks.
Each date is from a document or a source named in the report; the key is a short name. Last line: PASS."""
from datetime import date

D = {
    # lives and ties
    "Cannizzaro born (Treccani, Thorpe, Zingales)": date(1826, 7, 13),
    "Piria born (Zingales, en.wikipedia)": date(1814, 8, 20),
    "Naples meeting of the Italian scientists opens (DBI, Zingales)": date(1845, 9, 20),
    "Naples meeting closes (DBI)": date(1845, 10, 5),
    "Piria's letter of introduction to Cannizzaro (Zingales note 24)": date(1849, 5, 15),
    "Marriage of Cannizzaro (Zingales)": date(1857, 9, 24),
    "Sunto: letter to De Luca is dated": date(1858, 3, 12),
    "Couper's note (Comptes rendus 46)": date(1858, 6, 14),
    "Clausius's mean-path paper is dated (ch20)": date(1858, 8, 14),
    "Naturalists at Karlsruhe: first general session (corrected)": date(1858, 9, 16),
    "Naturalists: Section V first day": date(1858, 9, 17),
    "Naturalists: second general session; Clausius reads": date(1858, 9, 18),
    "Naturalists: third general session": date(1858, 9, 22),
    "Pavesi to Cannizzaro, Pavia (DBI Pavesi)": date(1859, 1, 4),
    "Circular, French text (Revue germanique p. 727; Giunta 'Paris')": date(1860, 6, 15),
    "Circular, English text (Anschutz note 2)": date(1860, 7, 1),
    "Circular, German text (Anschutz note 2)": date(1860, 7, 10),
    "Reception at Weltzien's house": date(1860, 9, 2),
    "Congress, first session; commission": date(1860, 9, 3),
    "Congress, second session": date(1860, 9, 4),
    "Congress, third session (Dumas in the chair)": date(1860, 9, 5),
    "Mendeleev's letter, read as a western date": date(1860, 9, 7),
    "Cannizzaro to Kekule (Deutsches Museum NL 228/0202, step 5)": date(1861, 1, 12),
    "Royal decree naming Cannizzaro at Palermo (Zingales)": date(1861, 10, 28),
    "Piria to Cannizzaro from Naples (Discorso 1883 p. 53)": date(1864, 1, 4),
    "Piria to Cannizzaro (Discorso 1883 p. 55)": date(1865, 3, 3),
    "Piria dies (Zingales, en.wikipedia)": date(1865, 7, 18),
    "Faraday Lecture (ch21-sunto.md, IMG)": date(1872, 5, 30),
    "Cannizzaro dies (Treccani, en.wikipedia, Alembic Club preface)": date(1910, 5, 10),
    "Cannizzaro dies as printed by Zingales (outlier)": date(1910, 5, 20),
    # other persons, birth and death (en.wikipedia, de.wikipedia, it.wikipedia, Treccani: SEC)
    "Wurtz born": date(1817, 11, 26),
    "Wurtz dies": date(1884, 5, 10),
    "Dumas dies": date(1884, 4, 10),
    "Woehler born": date(1800, 7, 31),
    "Woehler dies": date(1882, 9, 23),
    "Weltzien born": date(1813, 2, 8),
    "Weltzien dies": date(1870, 11, 14),
    "Kopp born": date(1817, 10, 30),
    "Kopp dies": date(1892, 2, 20),
    "L. Meyer born": date(1830, 8, 19),
    "L. Meyer dies": date(1895, 4, 11),
    "Couper born": date(1831, 3, 31),
    "Couper dies": date(1892, 3, 11),
    "Kekule born": date(1829, 9, 7),
    "Kekule dies": date(1896, 7, 13),
    "Pavesi born": date(1830, 1, 11),
    "Pavesi dies": date(1896, 4, 12),
    "De Luca dies (it.wikipedia)": date(1880, 4, 17),
}
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
w = lambda d: WD[d.weekday()]
rows = sorted(D.items(), key=lambda kv: kv[1])
prev = None
for k, d in rows:
    print("%-66s %s %s  %s" % (k, d.isoformat(), w(d), ("" if prev is None else "+%d" % (d - prev).days)))
    prev = d

def days(a, b):
    return (D[b] - D[a]).days

# weekdays stated by the brief or by earlier reports (tests)
assert w(D["Cannizzaro born (Treccani, Thorpe, Zingales)"]) == "Thu"
assert w(D["Piria born (Zingales, en.wikipedia)"]) == "Sat"
assert w(D["Piria's letter of introduction to Cannizzaro (Zingales note 24)"]) == "Tue"
assert w(D["Sunto: letter to De Luca is dated"]) == "Fri"
assert w(D["Couper's note (Comptes rendus 46)"]) == "Mon"
assert w(D["Clausius's mean-path paper is dated (ch20)"]) == "Sat"
assert w(D["Naturalists: second general session; Clausius reads"]) == "Sat"
assert w(D["Congress, first session; commission"]) == "Mon"
assert w(D["Congress, second session"]) == "Tue"
assert w(D["Congress, third session (Dumas in the chair)"]) == "Wed"
assert w(D["Cannizzaro to Kekule (Deutsches Museum NL 228/0202, step 5)"]) == "Sat"
assert w(D["Cannizzaro dies (Treccani, en.wikipedia, Alembic Club preface)"]) == "Tue"
assert w(D["Cannizzaro dies as printed by Zingales (outlier)"]) == "Fri"
assert w(D["Faraday Lecture (ch21-sunto.md, IMG)"]) == "Thu"
# the Moniteur prints "Lundi 9" and "Mardi 9": the Monday is 3 and the Tuesday is 4 in 1860
assert w(date(1860, 9, 9)) == "Sun"
# the counts that the task asks for
sunto = "Sunto: letter to De Luca is dated"
n1 = days(sunto, "Clausius's mean-path paper is dated (ch20)")
n2 = days(sunto, "Naturalists: second general session; Clausius reads")
n3 = days("Congress, third session (Dumas in the chair)", "Cannizzaro to Kekule (Deutsches Museum NL 228/0202, step 5)")
print("Sunto to the dated paper of Clausius:", n1, "days; Sunto to the reading at Karlsruhe:", n2, "days; congress end to the letter of 1861:", n3, "days")
assert (n1, n2, n3) == (155, 190, 129)
print("Clausius paper dated to the reading:", days("Clausius's mean-path paper is dated (ch20)", "Naturalists: second general session; Clausius reads"), "days")
print("Circular French to the congress:", days("Circular, French text (Revue germanique p. 727; Giunta 'Paris')", "Congress, first session; commission"), "days; German to the congress:", days("Circular, German text (Anschutz note 2)", "Congress, first session; commission"), "days")
print("Julian reading of 7 Sept. 1860 is", date(1860, 9, 19).isoformat(), w(date(1860, 9, 19)), "(12 days later)")
print("Age of Cannizzaro at the congress (days):", days("Cannizzaro born (Treccani, Thorpe, Zingales)", "Congress, first session; commission"))
# added for parts A and B (weekdays and counts printed in the report)
assert (date(1883, 3, 14).strftime("%a"), date(1865, 4, 8).strftime("%a"), date(1864, 1, 4).strftime("%a"), date(1865, 3, 3).strftime("%a")) == ("Wed", "Sat", "Mon", "Fri")
assert date(1858, 3, 16).strftime("%a") == "Tue" and date(1858, 5, 19).strftime("%a") == "Wed"
assert date(1859, 1, 4).strftime("%a") == "Tue" and date(1814, 8, 20).strftime("%a") == "Sat"
assert (date(1859, 1, 4) - date(1858, 3, 12)).days == 298       # Sunto to Pavesi's letter
assert (date(1860, 9, 5) - date(1859, 1, 4)).days == 610        # Pavesi's letter to the last session
assert (date(1858, 5, 19) - date(1858, 3, 16)).days == 64       # Kekule's date to the issue
assert (date(1858, 6, 14) - date(1858, 5, 19)).days == 26       # issue to Couper's note
assert (date(1864, 1, 4) - date(1860, 9, 5)).days == 1216       # congress to Piria's letter
assert (date(1865, 3, 3) - date(1860, 9, 5)).days == 1640       # congress to Piria's letter of 1865
# scan every part file for "Day. N ... Month YYYY" (a weekday and a day number, with the next "Month YYYY" within 70 characters) and test it
import re, glob
MON = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "June": 6, "July": 7, "Aug": 8, "Sept": 9, "Oct": 10, "Nov": 11, "Dec": 12}
DAY = {"Mon": 0, "Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5, "Sun": 6}
bad, n = [], 0
for p in sorted(glob.glob((__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/parts-lives/p*.md"))):
    txt = open(p, encoding="utf-8").read()
    for m in re.finditer(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\.? (\d{1,2})\b", txt):
        mm = re.search(r"\b(Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\.? (\d{4})\b", txt[m.end():m.end() + 70])
        if not mm or re.search(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\.? \d{1,2}\b", txt[m.end():m.end() + mm.start()]) is None and re.search(r"\d{1,2} (Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)", txt[m.end():m.end() + mm.start()]):
            continue  # another day number and month stand between: not this date
        own = re.match(r" (Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\b", txt[m.end():])  # "Sat. 20 Sept. to Sun. 5 Oct. 1845": the day's own month
        d0 = date(int(mm.group(2)), MON[own.group(1)] if own else MON[mm.group(1)], int(m.group(2)))
        n += 1
        if d0.weekday() != DAY[m.group(1)]:
            bad.append((p.split("/")[-1], m.group(0), mm.group(0), d0.strftime("%a")))
print("weekday strings scanned in the part files:", n, "; wrong:", len(bad))
for b in bad: print("  WRONG", b)
assert not bad
print("PASS")
