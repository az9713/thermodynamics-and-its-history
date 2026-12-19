"""Weekday and day-count checks for the dates used in task `loschmidt` (chapter 23). Prints each date and its weekday."""
from datetime import date

rows = [  # (date, weekday as the sources imply or None, label)
    (date(1865, 10, 11), None, "Hessler's death, reported in the session of 12 Oct 1865 (Anzeiger 2 Nr. XXII)"),
    (date(1865, 10, 12), "Thursday", "session of 12 Oct 1865: Loschmidt 'legt eine Abhandlung vor' (Anzeiger 2 p. 162; Sitzungsber. 52 p. 376)"),
    (date(1865, 10, 19), "Thursday", "XXIII. Sitzung, next session (Sitzungsber. 52 contents)"),
    (date(1870, 3, 10), "Thursday", "diffusion paper part I presented (Sitzungsber. 61 Abt. 2 p. 367)"),
    (date(1870, 3, 31), "Thursday", "Thomson, 'The Size of Atoms', Nature 1 pp. 551-553 (task maxwell)"),
    (date(1870, 5, 12), "Thursday", "diffusion paper part II presented (Sitzungsber. 62 Abt. 2 p. 468)"),
    (date(1870, 7, 21), "Thursday", "'XX. Sitzung vom 21. Juli 1870' under which the contents list part II (conflict with 12 May)"),
    (date(1873, 8, 14), "Thursday", "Maxwell, Nature 8 pp. 298-300"),
    (date(1873, 9, 25), "Thursday", "Maxwell, 'Molecules', Nature 8 pp. 437-441"),
    (date(1895, 7, 8), "Monday", "Loschmidt's death (Boltzmann 1895 footnote, Populaere Schriften p. 228)"),
    (date(1895, 10, 29), "Tuesday", "Boltzmann's first speech in the chemisch-physikalische Gesellschaft (footnote of the print, p. 228)"),
    (date(1899, 11, 5), "Sunday", "unveiling of the Loschmidt monument; Boltzmann's second speech, where p. 243 proposes the name (print p. 240: \"am 5. November\"; year 1899 from monuments.univie.ac.at; see ch23-lives.md)"),
]
ok = True
for d, want, label in rows:
    name = d.strftime("%A")
    flag = "" if want is None or want == name else "   <-- MISMATCH with " + want
    if flag:
        ok = False
    print(f"{d.isoformat()}  {name:9}  {label}{flag}")

d231 = (date(1866, 5, 31) - date(1865, 10, 12)).days
print("12 Oct 1865 to 31 May 1866 (the reading of Maxwell Phil. Trans. 157, as 22.490 states):", d231, "days; 22.490 prints 231")
assert d231 == 231
print("12 Oct 1865 to 14 Aug 1873:", (date(1873, 8, 14) - date(1865, 10, 12)).days, "days =", round((date(1873, 8, 14) - date(1865, 10, 12)).days / 365.25, 2), "years")
print("12 Oct 1865 to 10 Mar 1870:", (date(1870, 3, 10) - date(1865, 10, 12)).days, "days")
print("12 May 1870 to 21 Jul 1870:", (date(1870, 7, 21) - date(1870, 5, 12)).days, "days")
print("31 Mar 1870 to 14 Aug 1873:", (date(1873, 8, 14) - date(1870, 3, 31)).days, "days")
assert ok
print("PASS")
