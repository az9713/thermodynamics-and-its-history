# Checks the assembled report: ledger numbering, V-references, summary length, section order. Writes nothing.
import re, sys, pathlib
p = pathlib.Path(__file__).resolve().parents[4] / ".ignore/step6/ch39/ch39-lives.md"
s = p.read_text(encoding="utf-8")
ids = [int(x) for x in re.findall(r"^### L39-V(\d+)", s, re.M)]
assert ids == list(range(1, len(ids) + 1)), ids
refs = {int(x) for x in re.findall(r"\bV(\d\d)\b(?!-)", s)}
assert refs <= set(ids), refs - set(ids)
secs = [int(x) for x in re.findall(r"^## (\d+)\.", s, re.M)]
assert secs == list(range(1, 12)), secs
for block in re.split(r"^### L39-V", s, flags=re.M)[1:]:
    block = block.split("\n## ")[0]
    for k in ("claim", "class", "source", "type", "quote", "translation", "edition opened", "note"):
        assert f"- {k}:" in block, (block[:3], k)
words = len(s.split("## 1. Summary")[1].split("\n## 2.")[0].split())
assert words <= 600, words
assert s.startswith("STATUS: COMPLETE")
print(len(ids), "entries;", words, "summary words\nPASS")
