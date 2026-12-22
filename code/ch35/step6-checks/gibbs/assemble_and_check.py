"""Join the parts into ch35-gibbs.md and check its structure. Usage: assemble_and_check.py [status]. Prints PASS last."""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parents[4] / ".ignore" / "step6" / "ch35"
parts = root / "parts-gibbs"
status = sys.argv[1] if len(sys.argv) > 1 else "IN WORK"


def read(name):
    return (parts / name).read_text(encoding="utf-8").strip()


def ok(label, cond):
    if not cond:
        raise SystemExit("FAIL: " + label)
    print("ok  ", label)


pages = sorted(p.name for p in parts.glob("p*.md") if re.match(r"p(0[2-9]|1[0-4])-", p.name))
blocks = [f"STATUS: {status}", "# ch35 gibbs: Gibbs, Elementary Principles in Statistical Mechanics (1902)",
          read("p00-summary.md"), read("p01-front.md").replace("## Head of the book", "## 2. Head of the book", 1),
          read("p01b-symbols.md"), "## 4. Page map"]
blocks += [read(n).replace("## ", "### ", 1) for n in pages]
blocks += [read(n) for n in ("p20-chains.md", "p15-other.md", "p21-rows.md", "p22-ledger.md", "p23-tail.md")]
report = root / "ch35-gibbs.md"
report.write_text("\n\n".join(blocks) + "\n", encoding="utf-8", newline="\n")
text = report.read_text(encoding="utf-8")

ok("status line", text.splitlines()[0] == f"STATUS: {status}")
ok("13 page-map parts", len(pages) == 13)
words = len(read("p00-summary.md").split())
ok(f"summary words {words} <= 600", words <= 600)
heads = [int(m) for m in re.findall(r"^## (\d+)\. ", text, re.M)]
ok(f"sections in order {heads}", heads == list(range(1, 12)))
ids = [int(m) for m in re.findall(r"^### L35-G(\d+)$", text, re.M)]
ok(f"ledger numbering 01..{len(ids)}", ids == list(range(1, len(ids) + 1)) and ids)
entries = re.split(r"^### L35-G\d+$", read("p22-ledger.md"), flags=re.M)[1:]
fields = ["claim", "class", "source", "type", "quote", "translation", "edition opened", "limits"]
ok("every entry has 8 fields", all(all(f"\n- {f}: " in e for f in fields) for e in entries))
ok("every cited ledger id exists", all(1 <= int(m) <= len(ids) for m in re.findall(r"L35-G(\d+)", text)))
ok("rows P4 and R9-R14", all(f"D:Gibbs:{r} " in read("p21-rows.md") for r in ["P4", "R9", "R10", "R11", "R12", "R13", "R14"]))
print(len(text), "characters")
print("PASS")
