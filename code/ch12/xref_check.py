"""Cross-reference check of ch12/chapter12.md (adapted from code/ch10/xref_check.py and code/ch04/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch12/xref_check.py [FILE] [--list]
FILE defaults to ch12/chapter12.md (a planted copy can be given to test that the check fails).

1. Every number (12.k) that the text cites has an anchor: a display tag \\tag{12.k} or a bold label **(12.k)**
   that opens a numbered claim with no display. A number with both kinds is one anchor. No tag and no bold
   label is defined twice.
2. Every number (1.k) to (10.k) that the text cites exists as an anchor in chapter01.md to chapter10.md; chapter 11 has no text yet, so a number (11.k) or a pointer \u00a711.k fails. A section
   pointer "\u00a7c.k" names a section of the chapter c (k in range for chapters 1 to 12, read from the chapter files).
3. Every note marker [^id] has exactly one definition, and every definition is used.
4. The body text (notes and HTML comments removed) names no working file, working label or working step.
   Quoted text (inside "..." or a block quotation) is skipped: an ordinary word of the period such as "agent" or
   "step" inside a quotation from a source is not a working name. No quotation may be moved out of the body to
   satisfy this check. A line with an odd number of straight quotes fails (the quotation could not be skipped).
5. A note names no working file or working step (ids such as 12:L-A12-1, 12:V12-4 and 12:G12-3 are allowed), and carries
   "Type D", "Type R", "Type H" or "Not a claim about the past".
6. Prints the equation numbers that stand out of order and fails if Notation N5 does not list exactly those numbers
   (a number keeps the place that the block of its section gave it), the citations (12.1) to (12.9) outside
   section 12.1 that are not anchored (a section pointer must be written "\u00a712.k"), and with --list the order of
   first appearance.
7. Section 12.1 holds the equations (12.1) to (12.9): a section is cited as \u00a712.k.
Prints PASS or the failures.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
PATH = ARGS[0] if ARGS else "ch12/chapter12.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(12\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((12\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)


def cited(text, c):
    """Numbers of chapter c cited in parentheses: (c.45), (c.45a), (c.45, c.46), (c.45 to c.47), lists with 'and'."""
    out = []
    for grp in re.findall(r"\(((?:%s\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*%s\.\d+[a-z]?)*)\)" % (c, c), text):
        out += re.findall(r"%s\.\d+[a-z]?" % c, grp)
    return out


body = re.sub(r"\\tag\{[^}]*\}", "", nocom)
body_cites = cited(body, 12)


def key(s):
    m = re.match(r"\d+\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))


missing = sorted(set(c for c in body_cites if c not in anchors), key=key)
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- numbers of chapters 1 to 9


def chapter_text(c):
    return (ROOT / f"ch{c:02d}" / f"chapter{c:02d}.md").read_text(encoding="utf-8")


other = {}
tops = {12: 9}
for c in range(1, 11):
    t = chapter_text(c)
    tn = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    other[c] = set(re.findall(r"\\tag\{(%d\.\d+[a-z]?)\}" % c, t)) | set(re.findall(r"\*\*\((%d\.\d+[a-z]?)\)" % c, tn))
    tops[c] = max(int(x) for x in re.findall(r"^## %d\.(\d+)\b" % c, t, flags=re.M))
    cc = cited(body, c)
    bad = sorted(set(x for x in cc if x not in other[c]), key=key)
    if bad:
        fails.append(f"chapter {c} numbers cited here and not anchored there: {bad}")
n_other = {c: len(cited(body, c)) for c in range(1, 11)}
# chapter 11 is not written: no number and no section pointer of it can be checked, so none may stand in the text
for c in (11, 13):
    if cited(body, c):
        fails.append(f"numbers of chapter {c} cited, and its text does not exist: {sorted(set(cited(body, c)))}")
    if re.search(r"\u00a7%d\.\d" % c, body):
        fails.append(f"section pointer to chapter {c}, and its text does not exist")

# section pointers of the chapters that exist (the last section of each chapter)
for c, top in sorted(tops.items()):
    for m in re.finditer(r"\u00a7%d\.(\d+)" % c, body):
        if int(m.group(1)) > top:
            fails.append(f"section pointer \u00a7{c}.{m.group(1)} out of range (1 to {top})")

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

# ---------------------------------------------------------------- quoted text is skipped
QUOTE = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d|\u00ab[^\u00bb\n]*\u00bb')


def unquote(line):
    """The line without its quotations; None for a block quotation (the whole line is quoted)."""
    if line.lstrip().startswith(">"):
        return None
    return QUOTE.sub(" ", line)


# ---------------------------------------------------------------- working names in the body
# working-process phrases (repair of review B4): the text says what the record shows, not what the author did in the work
PROCESS = r"first reading|second reading|\bfirst list\b|not opened again|open the scan again|made for this chapter"
INTERNAL = re.compile(
    r"REPORT \d|CH\d\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\bFRAME\b|\bT-[A-Z]\d|\bT4-\d|\bL-[A-Z]\d|[0-9]:L-|[0-9]:T-|[0-9]:E\d|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart \d\b|\bPART\b|\bstep \d|\bsteps? of this|\bin this step|of this step|\bplan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bPLAN\b|plan of (?:this|the) chapter|\bbrief\b|\bagents?\b|"
    r"the report of this|\bscript\b|\bW[1234]\b|this stage|HANDOFF|CHAPTER-LIST|ch\d\d/|"
    r"\b[Ee]pisodes?\b|earlier reading(?!s)|earlier pass|earlier reader|search result|search tool|re-open|not re-read|re-read|chapter list|list of chapters|"
    r"\.md\b|\bch\d\d-|Where the record|[Tt]his writer|\bthe [A-Z][a-z]+ (?:report|sources)\b|report of the [A-Z][a-z]+ sources|\bsources, IMG|"
    r"\bdesign 3\.\d|\bDesign 3\.\d|main session|\bFIX\b|\bTODO\b|\bSymPy script\b|\bsaved script\b|"
    r"\bthe worker\b|[Ss]tep 6|S6[abc]|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
    + PROCESS)
n_quote_skipped = 0
for i, line in enumerate(nocom.split("\n"), 1):
    if line.startswith("[^") or line.lstrip().startswith(("<figure", "<img", "<figcaption", "</fig", "<div")):
        continue
    if line.count('"') % 2:
        fails.append(f"odd number of straight quotes in the body, line {i}: ...{line[:90]}...")
    u = unquote(line)
    if u is None or u != line:
        n_quote_skipped += 1
    if u is None:
        continue
    for m in INTERNAL.finditer(u):
        ctx = u[max(0, m.start() - 40):m.end() + 30]
        fails.append(f"internal citation in body [{m.group(0)}], line {i}: ...{ctx}...")
    uq = QUOTE.sub("Q", line)
    for m in re.finditer(r"[,;:]\s*\.(?!\d)", uq):
        fails.append(f"stray punctuation in body [{m.group(0)}], line {i}: ...{uq[max(0, m.start() - 40):m.end() + 30]}...")

# ---------------------------------------------------------------- the notes
NOTE_INTERNAL = re.compile(
    r"EVIDENCE|REPORT \d|LEDGER|[Ll]edger|LIVES|CH\d\d|\bframe\b|\bFrame\b|\bFRAME\b|E-line|main agent|\bstep [0-9]|\bstep-6|\bW[1234]\b|search tool|search result|"
    r"\bExa\b|\bagents?\b|task file|\bplan wrote|\bplan's|\bthe plan\b|\bThe plan\b|\bPLAN\b|lives report|lives sheet|life sheet|this stage|previous stage|in this session|an earlier session|"
    r"\b[Ee]pisodes?\b|this task|earlier reading|earlier reader|earlier pass|re-opened|re-open|re-read|chapter list|list of chapters|HANDOFF|CHAPTER-LIST|"
    r"\.md\b|\.py\b|\bch\d\d-|\bPART\b|\bPart \d|\bscript\b|(?<![\w:])T-\d+|[0-9]:lives|[Tt]his writer|[A-Z][a-z]+ report of the|the [A-Z][a-z]+ report\b|[A-Z][a-z]+ sources\b|\bsources, IMG|earlier record|"
    r"earlier work on|main session|\bW2\b|\bthe brief\b|\bthe frame\b|\bFIX\b|\bSymPy script\b|\bsaved script\b|[Ss]tep 6|S6[abc]|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
    + PROCESS)
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")
n_notes = 0
for i, line in enumerate(nocom.split("\n"), 1):
    m = re.match(r"\[\^([^\]]+)\]:", line)
    if not m:
        continue
    n_notes += 1
    if line.count('"') % 2:
        fails.append(f"odd number of straight quotes in note {m.group(1)}, line {i}")
    u = QUOTE.sub(" ", line)
    for mm in NOTE_INTERNAL.finditer(u):
        fails.append(f"working name in note {m.group(1)} [{mm.group(0)}], line {i}: ...{u[max(0, mm.start() - 40):mm.end() + 30]}...")
    if not NOTE_TYPE.search(line):
        fails.append(f"note {m.group(1)} has no type letter D, R or H")
print(f"notes checked for working names and type letters: {n_notes}; lines with quoted text skipped in the body: {n_quote_skipped}")

# ---------------------------------------------------------------- citations of (12.1) to (12.9): equations of section 12.1
sus = []
for m in re.finditer(r"\(((?:12\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*12\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"12\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"12\.[1-9]", n):
            if n not in anchors:
                fails.append(f"({n}) cited as an equation of section 12.1 but not anchored (a section is written \u00a712.k)")
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(12\.\d+[a-z]?)\}|\*\*\((12\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < key(seq[i - 1])]      # a number that stands after a larger number
# Notation N5 lists the numbers that stand out of order (the numbers keep the place that the block of the section gave them)
m5 = re.search(r"Numbers out of order[^:\n]*: ((?:12\.\d+[a-z]?(?:, )?)+)", nocom)
listed = re.findall(r"12\.\d+[a-z]?", m5.group(1)) if m5 else None
if listed is None:
    fails.append("N5 has no list of the numbers out of order")
elif listed != out_of_order:
    fails.append(f"numbers out of order: the text has {out_of_order}; N5 lists {listed}")


# ---------------------------------------------------------------- joins: the last paragraph of a section and the first of the next share a name, a date or an object
JOINS = {
    1: ["16 March 1818", "Dulong and Petit"], 2: ["Petit", "27 July 1818"], 3: ["24 August 1818", "Berzelius"],
    4: ["12 April 1819", "Dulong"], 5: ["Essai", "Berzelius"], 6: ["21 June 1820", "Dulong"],
    7: ["Dulong", "Annales"], 8: ["Dulong"],
}
parts = re.split(r"^## (?=12\.\d )", re.sub(r"<!--.*?-->", "", raw[:raw.index("## Notation of the chapter")], flags=re.S), flags=re.M)[1:]


def _paras(s):
    return [p.strip() for p in s.split("\n\n") if p.strip() and not p.lstrip().startswith("#")]


_P = [_paras(s) for s in parts]
for k, keys in JOINS.items():
    last, first = _P[k - 1][-1], _P[k][1]          # _P[k][0] is the title line of the section
    for w in keys:
        if w not in last or w not in first:
            fails.append(f"join {k} to {k + 1}: '{w}' is not in both the last paragraph of 12.{k} and the first paragraph of 12.{k + 1}")
head_last = [p for p in _paras(re.sub(r"<!--.*?-->", "", raw[:raw.index("## 12.1 ")], flags=re.S))][-1]
if "chapter 11" not in _P[0][1].lower() or "Laplace" not in _P[0][1]:
    fails.append("join 0: the first paragraph of 12.1 does not name chapter 11 and Laplace")
if "chapter 13" not in _P[8][-1]:
    fails.append("join 9: the last paragraph of 12.9 does not point to chapter 13")
print(f"joins checked: 0 (to chapter 11), 1 to 8, 9 (to chapter 13)")

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}; "
      f"of chapters 1 to 10: " + ", ".join(str(n_other[c]) for c in range(1, 11)))
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (12.1) to (12.9) in the text that name an anchor: {len(sus)} (all must be equations of section 12.1; use --list)")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
