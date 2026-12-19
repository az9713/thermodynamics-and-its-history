"""Weekday and day-count checks for the dates used in task `maxwell` (chapter 23). Prints each date and its weekday."""
from datetime import date

rows = [  # (date, weekday as the source implies or None, label)
    (date(1865, 10, 12), "Thursday", "Loschmidt presents 'Zur Grösse der Luftmoleküle' (see ch23-loschmidt.md)"),
    (date(1868, 7, 14), None, "Stoney's letter 'Dublin, July 14, 1868' (Phil. Mag. (4) 36 p. 132, IMG); printed in the August 1868 number according to Maxwell 1873 (issue not read)"),
    (date(1870, 3, 31), "Thursday", "Thomson, 'The Size of Atoms', Nature 1 pp. 551-553 (print head 'THURSDAY MARCH 31, 1870', IMG)"),
    (date(1873, 8, 14), "Thursday", "Maxwell, 'On Loschmidt's Experiments ...', Nature 8 pp. 298-300 (head 'Aug. 14, 1873', IMG)"),
    (date(1873, 8, 21), "Thursday", "Nature 8 p. 336, 'Erratum' naming this article (nature.com record; text not read)"),
    (date(1873, 9, 25), "Thursday", "Maxwell, 'Molecules', Nature 8 pp. 437-441 (head 'Sept. 25, 1873', IMG)"),
]
ok = True
for d, want, label in rows:
    name = d.strftime("%A")
    flag = "" if want is None or want == name else "   <-- MISMATCH with " + want
    if flag:
        ok = False
    print(f"{d.isoformat()}  {name:9}  {label}{flag}")

def days(a, b):
    return (b - a).days

L, S, T, M1, E, M2 = (r[0] for r in rows)
for a, b, t in [(L, S, "Loschmidt 12 Oct 1865 to Stoney's letter"), (S, T, "Stoney's letter to Thomson 31 Mar 1870"),
                (L, T, "Loschmidt to Thomson"), (T, M1, "Thomson to Maxwell Nature 14 Aug 1873"),
                (L, M1, "Loschmidt to Maxwell 14 Aug 1873"), (M1, E, "Maxwell 14 Aug to the erratum"),
                (M1, M2, "Maxwell 14 Aug to 'Molecules' 25 Sept")]:
    n = days(a, b)
    print(f"{t}: {n} days = {n/365.25:.2f} years")
assert days(T, M1) == 1232 and days(L, M1) == 2863 and days(M1, M2) == 42 and days(M1, E) == 7
assert ok
print("PASS")
