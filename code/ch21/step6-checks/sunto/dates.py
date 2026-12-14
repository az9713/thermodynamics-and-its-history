"""Dates of the Sunto report: weekdays and day counts by Python (datetime). Prints PASS on the last line.
Source of each date: print = the 1910 translation (IMG), 1872 = the Faraday Lecture in J. Chem. Soc. 25 (images of pp. 941, 946, 955),
brief = given in TASK-sunto.md (dates of Clausius's papers: not read by this agent), REC = a catalogue record."""
from datetime import date
D = {
 "letter (print, p. 55)":                date(1858, 3, 12),
 "Clausius, paper dated (brief; ch20)":  date(1857, 1, 5),
 "Clausius, paper dated (brief; ch20)b": date(1858, 8, 14),
 "Faraday Lecture (1872, p. 941, IMG)":  date(1872, 5, 30),
 "death of Cannizzaro (preface 1910)":   date(1910, 5, 10),
 "Springer 'Published' (digitiser, REC)": date(1858, 12, 1),
}
for k, v in D.items():
    print(f"{v.isoformat()}  {v.strftime('%A'):9s}  {k}")
L = D["letter (print, p. 55)"]
c57 = D["Clausius, paper dated (brief; ch20)"]; c58 = D["Clausius, paper dated (brief; ch20)b"]
n1 = (L - c57).days; n2 = (c58 - L).days
print("days from Clausius 5 Jan 1857 to the letter:", n1)
print("days from the letter to Clausius 14 Aug 1858:", n2)
print("days from the letter to the Faraday Lecture:", (D["Faraday Lecture (1872, p. 941, IMG)"] - L).days, "=", round((D["Faraday Lecture (1872, p. 941, IMG)"] - L).days / 365.25, 2), "years")
print("days from the letter to the death:", (D["death of Cannizzaro (preface 1910)"] - L).days)
print("days from the letter to Springer 1 Dec 1858:", (D["Springer 'Published' (digitiser, REC)"] - L).days)
assert L.strftime("%A") == "Friday" and c57.strftime("%A") == "Monday" and c58.strftime("%A") == "Saturday"
assert D["death of Cannizzaro (preface 1910)"].strftime("%A") == "Tuesday"
assert D["Faraday Lecture (1872, p. 941, IMG)"].strftime("%A") == "Thursday"
assert n1 == 431 and n2 == 155
# 1910 translation: permission 'a few days before his death on 10th May 1910' (preface): the preface has no day of its own
print("PASS")
