"""Cross-reference check of ch02/chapter02.md.
Usage (from ROOT): python -X utf8 code/ch02/xref_check.py [--list]

1. Every number (2.k) that the text cites has an anchor. Two anchor kinds are accepted, and both
   are counted: a display tag \\tag{2.k}, and a bold label **(2.k)** that opens a numbered claim with
   no display (the frame numbers some claims that have no equation; chapter 1 did the same with 17
   labels). A number with both kinds is one anchor.
2. Every note marker [^id] has exactly one definition, and every definition is used.
3. The body text (notes and HTML comments removed) cites no internal project file.
4. Prints the equation numbers that stand out of order (the frame numbers are kept, Notation N5),
   and, with --list, every citation of a number from outside its own section, for a check by hand.
Prints PASS or the failures.
"""
import re
import sys

PATH = "ch02/chapter02.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(2\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((2\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)

# ---------------------------------------------------------------- citations
def cited(text):
    """Numbers cited in parentheses: (2.45), (2.45a), (2.45), (2.46) and lists like (2.97, 2.98)."""
    out = []
    for grp in re.findall(r"\(((?:2\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*2\.\d+[a-z]?)*)\)", text):
        out += re.findall(r"2\.\d+[a-z]?", grp)
    return out

body_cites = cited(re.sub(r"\\tag\{[^}]*\}", "", nocom))
missing = sorted(set(c for c in body_cites if c not in anchors), key=lambda s: (int(re.match(r"2\.(\d+)", s).group(1)), s))
# a §2.k section number in parentheses is not an equation: (2.1) to (2.10) are also equations, so only flag the rest
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- notes
defs = re.findall(r"^\[\^([^\]]+)\]:", raw, flags=re.M)
# a marker is a definition only at the start of a line; every other marker is a use (comments removed)
uses = re.findall(r"(?<!^)\[\^([^\]]+)\]", nocom, flags=re.M)
dd = sorted({d for d in defs if defs.count(d) > 1})
if dd:
    fails.append(f"note defined twice: {dd}")
unused = sorted(set(defs) - set(uses))
undefined = sorted(set(uses) - set(defs))
if unused:
    fails.append(f"note defined and not used: {unused}")
if undefined:
    fails.append(f"note used and not defined: {undefined}")

# ---------------------------------------------------------------- internal citations in the body
INTERNAL = re.compile(r"REPORT \d|CH02-|CH01-|[Ll]edger|LEDGER|LIVES\.md|EVIDENCE\.md|Annex [AB]|design 3\.|BOOK-DESIGN|main agent|this writer|"
                      r"\bframe\b|\btie T\d|\bT\d{1,2}\b|E-line|\.py\b|decision \d")
for i, line in enumerate(nocom.split("\n"), 1):
    if line.startswith("[^"):
        continue
    for m in INTERNAL.finditer(line):
        if "plug-frame" in line[max(0, m.start() - 5):m.end() + 1]:
            continue
        fails.append(f"internal citation in body, line {i}: ...{line[max(0, m.start() - 40):m.end() + 30]}...")

# ---------------------------------------------------------------- order of the numbers
def key(s):
    m = re.match(r"2\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))

seq = []
for m in re.finditer(r"\\tag\{(2\.\d+[a-z]?)\}|\*\*\((2\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < max(key(x) for x in seq[:i])]

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}")
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
