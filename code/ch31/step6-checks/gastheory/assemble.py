"""Build ch31-gastheory.md from the parts. No network. Run: python -X utf8 assemble.py"""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[4] / ".ignore/step6/ch31"
parts = root / "parts-gastheory"


def read(name, demote=0):
    text = (parts / name).read_text(encoding="utf-8").strip()
    if demote:
        text = re.sub(r"^(##+) ", lambda m: m.group(1) + "#" * demote + " ", text, flags=re.M)
    return text


head = read("00-head.md")
tail = read("90-tail.md")
chains = ["## 5. Chain of each result id"]
chains += [read(n, 1) for n in ("10-r18.md", "20-r19.md", "30-r20.md", "50-r21.md", "60-differences.md")]
persons = read("40-prefaces.md", 1).replace("### Heads, title pages", "### 7a. Heads, title pages", 1)
tail = tail.replace("\n## 8. Ledger entries", "\n" + persons + "\n\n## 8. Ledger entries", 1)
out = "\n\n".join([head, *chains, tail]) + "\n"
(root / "ch31-gastheory.md").write_text(out, encoding="utf-8", newline="\n")
print(len(out.split()), "words")
