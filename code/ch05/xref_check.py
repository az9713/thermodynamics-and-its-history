"""Cross-reference check of ch05/chapter05.md (adapted from code/ch04/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch05/xref_check.py [--list]

1. Every number (5.k) that the text cites has an anchor. Two anchor kinds are accepted, and both
   are counted: a display tag \\tag{5.k}, and a bold label **(5.k)** that opens a numbered claim with
   no display (chapters 1 to 3 did the same). A number with both kinds is one anchor. No tag and no
   bold label is defined twice.
2. Every number (1.k), (2.k), (3.k) that the text cites exists as an anchor in chapter01.md,
   chapter02.md, chapter03.md. A section pointer "§c.k" names a section of the chapter c (k from 1
   to 11 in chapter 4, 1 to 10 in chapters 2 and 3, 1 to 9 in chapter 1 as that file has them).
3. Every note marker [^id] has exactly one definition, and every definition is used. A marker at the
   start of a line that is not followed by a colon is a use.
4. The body text (notes and HTML comments removed) cites no internal project file and no internal
   label (REPORT, frame, plan, ledger, LIVES, EVIDENCE, tie labels T-xx, T4-x, ledger ids L-xx, E-lines,
   scripts, steps).
5. Prints the equation numbers that stand out of order (the frame numbers are kept, Notation N5), and
   the citations (5.1) to (5.7) outside section 5.1 (a section pointer must be written "§5.k"),
   and, with --list, the order of first appearance of every number.
Prints PASS or the failures.
"""
import re
import sys

PATH = "ch05/chapter05.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(5\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((5\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)


# ---------------------------------------------------------------- citations
def cited(text, c):
    """Numbers of chapter c cited in parentheses: (c.45), (c.45a), (c.45, c.46), (c.45 to c.47), lists with 'and'."""
    out = []
    for grp in re.findall(r"\(((?:%s\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*%s\.\d+[a-z]?)*)\)" % (c, c), text):
        out += re.findall(r"%s\.\d+[a-z]?" % c, grp)
    return out


body = re.sub(r"\\tag\{[^}]*\}", "", nocom)
body_cites = cited(body, 5)


def key(s):
    m = re.match(r"\d\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))


missing = sorted(set(c for c in body_cites if c not in anchors), key=key)
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- numbers of chapters 1 to 3
other = {}
for c in (1, 2, 3, 4):
    t = open(f"ch0{c}/chapter0{c}.md", encoding="utf-8").read()
    tn = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    other[c] = set(re.findall(r"\\tag\{(%d\.\d+[a-z]?)\}" % c, t)) | set(re.findall(r"\*\*\((%d\.\d+[a-z]?)\)" % c, tn))
    cc = cited(body, c)
    bad = sorted(set(x for x in cc if x not in other[c]), key=key)
    if bad:
        fails.append(f"chapter {c} numbers cited here and not anchored there: {bad}")
n_other = {c: len(cited(body, c)) for c in (1, 2, 3, 4)}

# section pointers
for c, top in ((5, 7), (4, 11), (3, 10), (2, 10), (1, 9)):
    for m in re.finditer(r"§%d\.(\d+)" % c, body):
        if int(m.group(1)) > top:
            fails.append(f"section pointer §{c}.{m.group(1)} out of range (1 to {top})")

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
    r"\bframe\b|\bFrame\b|\btie T\d|\bT-[A-Z]\d|\bT4-\d|(?<![:/])\bT\d{1,2}\b(?!-)|\bL-[A-Z]\d|5:L-|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart \d\.\d\b|\bstep \d|\bin this step|of this step|plan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b(?! of a )|plan of (?:this|the) chapter|\bbrief\b|\bagent\b|record's table|"
    r"the report of this|of the report\b|\bthe report(?:'s)?\b(?! of H)|\bscript\b|units\.py|\bW2\b|\bCH0[45]|\bT-\d+\b|this stage|HANDOFF|CHAPTER-LIST|ch0\d/|"
    r"earlier reading(?!s)|earlier pass|earlier reader|search result|search tool|re-open|not re-read|chapter list|list of chapters|for this section|Where the record")
for i, line in enumerate(nocom.split("\n"), 1):
    if line.startswith("[^") or line.lstrip().startswith(("<figure", "<img", "<figcaption", "</fig", "<div")):
        continue
    for m in INTERNAL.finditer(line):
        if "plug-frame" in line[max(0, m.start() - 5):m.end() + 1]:
            continue
        # "frame" as a part of an instrument, in two quoted sentences of the indicator (§4.11)
        if m.group(0) == "frame" and ("upper part of the frame" in line or 'a frame "12 inches' in line):
            continue
        fails.append(f"internal citation in body, line {i}: ...{line[max(0, m.start() - 40):m.end() + 30]}...")

# ---------------------------------------------------------------- the notes (stage R, 2026-12-12; model: code/ch04/xref_check.py)
# 4a. A note names no working file or working step. Ids of the form 5:L-V5-9 and 5:T-4 are allowed;
#     a tie id written T-4 without the prefix "5:" is not.
NOTE_INTERNAL = re.compile(
    r"EVIDENCE|REPORT \d|LEDGER|[Ll]edger|LIVES|CH0[45]|\bframe\b|\bFrame\b|E-line|main agent|\bstep [0-9]|\bstep-6|\bW[12]\b|search tool|search result|"
    r"\(via Exa|\bExa\b|\bagent\b|task file|\bplan wrote|the plan's|\bthe plan\b|\bThe plan\b|lives report|this stage|previous stage|in this session|an earlier session|"
    r"this section|this episode|this task|earlier reading|earlier reader|earlier pass|re-opened|re-open|re-read|chapter list|list of chapters|HANDOFF|CHAPTER-LIST|"
    r"(?<![\w:])T-\d+")
# 4b. A note shows a type letter D, R or H, or says that it is not a claim about the past (brief, hard rule 1; design 3.7).
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")
n_notes = 0
for i, line in enumerate(nocom.split("\n"), 1):
    m = re.match(r"\[\^([^\]]+)\]:", line)
    if not m:
        continue
    n_notes += 1
    for mm in NOTE_INTERNAL.finditer(line):
        fails.append(f"working name in note {m.group(1)}, line {i}: ...{line[max(0, mm.start() - 40):mm.end() + 30]}...")
    if not NOTE_TYPE.search(line):
        fails.append(f"note {m.group(1)} has no type letter D, R or H")
print(f"notes checked for working names and type letters: {n_notes}")

# ---------------------------------------------------------------- section pointers written as equation numbers
head_end = raw.index("## 5.1 London, 1731 to 1766.")
sus = []
for m in re.finditer(r"\(((?:5\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*5\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"5\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"5\.[1-7]", n):
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(5\.\d+[a-z]?)\}|\*\*\((5\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < max(key(x) for x in seq[:i])]

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}; "
      f"of chapters 1, 2, 3, 4: {n_other[1]}, {n_other[2]}, {n_other[3]}, {n_other[4]}")
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (5.1) to (5.7) in the text: {len(sus)} (all must be equations of section 5.1; use --list)")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
