"""Cross-reference check of ch03/chapter03.md (adapted from code/ch02/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch03/xref_check.py [--list]

1. Every number (3.k) that the text cites has an anchor. Two anchor kinds are accepted, and both
   are counted: a display tag \\tag{3.k}, and a bold label **(3.k)** that opens a numbered claim with
   no display (chapters 1 and 2 did the same). A number with both kinds is one anchor.
2. Every note marker [^id] has exactly one definition, and every definition is used. A marker at the
   start of a line that is not followed by a colon is a use.
3. The body text (notes and HTML comments removed) cites no internal project file and no internal
   label (REPORT, frame, plan, ledger, LIVES, EVIDENCE, tie labels T-xx, ledger ids L-xx, E-lines, scripts).
4. Prints the equation numbers that stand out of order (the frame numbers are kept, Notation N5), and
   the citations (3.1) to (3.10) outside section 3.1 (a section pointer must be written "§3.k"),
   and, with --list, the order of first appearance of every number.
Prints PASS or the failures.
"""
import re
import sys

PATH = "ch03/chapter03.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(3\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((3\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)


# ---------------------------------------------------------------- citations
def cited(text):
    """Numbers cited in parentheses: (3.45), (3.45a), (3.45, 3.46), (3.45 to 3.47) and lists with 'and'."""
    out = []
    for grp in re.findall(r"\(((?:3\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*3\.\d+[a-z]?)*)\)", text):
        out += re.findall(r"3\.\d+[a-z]?", grp)
    return out


body = re.sub(r"\\tag\{[^}]*\}", "", nocom)
body_cites = cited(body)


def key(s):
    m = re.match(r"3\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))


missing = sorted(set(c for c in body_cites if c not in anchors), key=key)
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- notes
defs = re.findall(r"^\[\^([^\]]+)\]:", raw, flags=re.M)
uses = re.findall(r"\[\^([^\]]+)\](?!:)", nocom)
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
INTERNAL = re.compile(
    r"REPORT \d|CH0\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|design 3\.|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\btie T\d|\bT-[A-Z]\d|(?<![:/])\bT\d{1,2}\b(?!-)|\bL-[A-Z]\d|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|"
    r"\(Part \d\)|\bPart [1-4]\b|\bstep [678]\b|\bin this step|of this step|plan's|\bplan (?:dates|wrote|says|gives)|\bbrief\b|\bagent\b|record's table|"
    r"the report of this|of the report\b|\bscript\b|units\.py")
for i, line in enumerate(nocom.split("\n"), 1):
    if line.startswith("[^") or line.lstrip().startswith(("<figure", "<img", "<figcaption", "</fig", "<div")):
        continue
    for m in INTERNAL.finditer(line):
        if "plug-frame" in line[max(0, m.start() - 5):m.end() + 1]:
            continue
        fails.append(f"internal citation in body, line {i}: ...{line[max(0, m.start() - 40):m.end() + 30]}...")

# ---------------------------------------------------------------- section pointers written as equation numbers
sec31 = (raw.index("## 3.1 London and Paris"), raw.index("## 3.2 London and Leiden"))
head_end = raw.index("## 3.1 London and Paris")
sus = []
for m in re.finditer(r"\(((?:3\.(?:[1-9]|10))(?:\s*(?:,|and|to)\s*3\.\d+)*)\)", nocom):
    pass
for m in re.finditer(r"\(((?:3\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*3\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"3\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"3\.(?:[1-9]|10)", n):
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
# a citation of (3.1) to (3.10) is a number of section 3.1 (equations (3.1) to (3.10)); list for a check by hand
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(3\.\d+[a-z]?)\}|\*\*\((3\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < max(key(x) for x in seq[:i])]

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}")
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (3.1) to (3.10) in the text: {len(sus)} (all must be equations of section 3.1; use --list)")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
