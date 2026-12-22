"""Structure checks on ch31-gastheory.md. No network. Run: python -X utf8 check_report.py"""
import re
from pathlib import Path

text = (Path(__file__).resolve().parents[4] / ".ignore/step6/ch31/ch31-gastheory.md").read_text(encoding="utf-8")
ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


check("line 1 is the STATUS line", text.splitlines()[0] == "STATUS: COMPLETE")
for n in range(1, 11):
    check(f"section {n} present", re.search(rf"^## {n}\. ", text, re.M))
for rid in ("R18", "R19", "R20", "R21"):
    check(f"{rid} has a chain", re.search(rf"^### {rid}\.", text, re.M))
entries = re.split(r"^### (L31-G\d\d)$", text, flags=re.M)[1:]
ids = entries[0::2]
check("ledger ids run 01.. with no gap", ids == [f"L31-G{i:02d}" for i in range(1, len(ids) + 1)])
fields = ("claim", "class", "source", "type", "quote", "translation", "edition opened", "limits")
missing = [i for i, body in zip(ids, entries[1::2]) if any(f"\n- {f}:" not in "\n" + body.lstrip("\n") for f in fields)]
check(f"every ledger entry has all fields {missing}", not missing)
summary = text.split("## 1. Summary for the main agent")[1].split("\n## 2. ")[0]
words = len(summary.split())
check(f"summary is 600 words or less ({words})", words <= 600)
print("RESULT:", "PASS" if ok else "FAIL")
