"""Checks on ch38-lives.md. Reads only; writes nothing."""
import datetime as d
import re
from pathlib import Path

report = Path(__file__).resolve().parents[4] / ".ignore/step6/ch38/ch38-lives.md"
text = report.read_text(encoding="utf-8")
assert text.startswith("STATUS: COMPLETE")

entries = re.split(r"(?m)^### L38-V", text)[1:]
numbers = [int(e[:2]) for e in entries]
assert numbers == list(range(1, len(entries) + 1)), numbers
for e in entries:
    n = e[:2]
    for field in ("claim", "class", "source", "type", "quote", "translation", "edition opened", "note"):
        assert f"\n- {field}:" in e, (n, field)

days = {(1905, 12, 23): 5, (1907, 8, 9): 4, (1909, 1, 9): 5, (1909, 7, 2): 4,
        (1909, 11, 18): 3, (1910, 3, 9): 2, (1910, 3, 16): 2}
for date, weekday in days.items():
    assert d.date(*date).weekday() == weekday, date

# first year of public domain under life + 70
for maker, died, first in [("Perscheid", 1930, 2001), ("Liebermann", 1935, 2006), ("Langhans", 1928, 1999),
                           ("Einstein", 1955, 2026), ("Lindemann", 1957, 2028), ("Koref", 1969, 2040)]:
    assert died + 71 == first, maker
assert "31 Dec 2027" in text and "2039)" in text  # last protected years
print(len(entries), "ledger entries")
print("PASS")
