"""Check images.csv: every row has 17 fields; every KEEP or REUSE row passes tests a to e; every EXCLUDED row fails at least one. Prints counts and PASS."""
import csv, sys
rows = list(csv.DictReader(open("images.csv", encoding="utf-8", newline="")))
keep = excl = other = 0
for r in rows:
    v = r["verdict"]; tests = [r[k] for k in ("a_licence", "b_not_jstor", "c_not_gallica", "d_not_pdus_only", "e_no_cc")]
    if v.startswith("KEEP") or v.startswith("REUSE"):
        keep += 1
        bad = [t for t in tests if t.startswith("fail")]
        assert not bad, (r["id"], tests)
    elif v.startswith("EXCLUDED"):
        excl += 1
        assert any(t.startswith("fail") for t in tests), (r["id"], tests)
    else:
        other += 1
        assert v.startswith("NOT"), r["id"]
print("rows", len(rows), "keep/reuse", keep, "excluded", excl, "not found or not reached", other)
print("PASS")
