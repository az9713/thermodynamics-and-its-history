"""Cross-check transcribed session dates, notices and page locators. No press day inferred."""
from datetime import date

january = date(1877, 1, 11)
notice75 = date(1877, 7, 5)
october = date(1877, 10, 11)
notice76 = date(1878, 4, 4)
dates = (january, notice75, october, notice76)
assert all(d.weekday() == 3 for d in dates)
assert january < notice75 < october < notice76
assert [d.year for d in (notice75,notice76)] == [1877,1878]  # bound title years
# The volume II 75 manifest covers the first five fascicles of the year.
assert list(range(6,11)).index(8)+1 == 3
for volume, pp, cc in [
        (75,[59,62,67,68,71,100],[63,66,71,72,75,104]),
        (76,[359,373,379,380,381,385,428,435],[363,377,383,384,385,389,432,439])]:
    assert [p+4 for p in pp] == cc
    print(volume, list(zip(pp,cc)))
# Anzeiger via IA PDF, 1-based within each scanned run. No global offset.
for printed,pdf in [([9,10],[35,36]),([153,162,193,196],[181,190,221,224]),
                    ([75,81],[97,103])]:
    assert len({i-j for i,j in zip(pdf,printed)}) == 1
    print("Anzeiger", list(zip(printed,pdf)))
print("PASS: notice order and transcribed locators", *(d.isoformat() for d in dates))
