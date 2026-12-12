"""Weekdays of the dates in the three papers and the editors' notes."""
from datetime import date

cases = [
    (date(1783, 1, 16), "Thursday", "1783 paper read, p. 106 (IMG)"),
    (date(1784, 1, 15), "Thursday", "1784 paper read, p. 119 (IMG)"),
    (date(1785, 6, 2), "Thursday", "1785 paper read, p. 372 (IMG)"),
    (date(1784, 4, 29), "Thursday", "Watt paper read (Phil. Trans. 74)"),
    (date(1783, 6, 26), "Thursday", "Priestley paper read"),
]
for d, want, what in cases:
    got = d.strftime("%A")
    print(d, got, what, "ok" if got == want else f"FLAG expected {want}")

# Blagden memorandum "Thursday morning Mar. 10" (Thorpe 1921): which year has 10 March on a Thursday?
for y in range(1781, 1787):
    d = date(y, 3, 10)
    print(f"10 Mar {y} = {d.strftime('%A')}", "<- Thursday" if d.weekday() == 3 else "")
assert [y for y in range(1781, 1787) if date(y, 3, 10).weekday() == 3] == [1785]

# Mongez letter 22 Feb 1785 and the Harcourt note-book dates
for d in (date(1785, 2, 22), date(1781, 7, 3), date(1781, 9, 28), date(1782, 11, 13), date(1782, 11, 29)):
    print(d, d.strftime("%A"))
print("PASS")
