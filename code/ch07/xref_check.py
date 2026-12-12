"""Cross-reference check of ch07/chapter07.md (adapted from code/ch06/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch07/xref_check.py [--list] [--path FILE]

1. Every number (7.k) that the text cites has an anchor: a display tag \\tag{7.k} or a bold label **(7.k)**
   that opens a numbered claim with no display. A number with both kinds is one anchor. No tag and no bold
   label is defined twice.
2. Every number (1.k) to (6.k) that the text cites exists as an anchor in chapter01.md to chapter06.md.
   A section pointer "§c.k" names a section of the chapter c (k in range for chapters 1 to 7).
3. Every note marker [^id] has exactly one definition, and every definition is used.
4. The body text (notes and HTML comments removed) names no working file, working label or working step.
   Text inside double quotation marks and blockquote lines is skipped (ordinary words of the period in a quotation
   from a source are not working names; PIPELINE.md, stage W3).
5. A note names no working file or working step (ids such as 7:L-M7-1 and 6:T-8.1 are allowed), and carries
   "Type D", "Type R", "Type H" or "Not a claim about the past".
6. Prints the equation numbers that stand out of order (Notation N5), the citations (7.1) to (7.9) outside
   section 7.1 (a section pointer must be written "§7.k"), and with --list the order of first appearance.
--path FILE checks another file in place of ch07/chapter07.md (used to test that the check fails on a planted
working name and on a note with no type letter). Prints PASS or the failures.
"""
import re
import sys

PATH = sys.argv[sys.argv.index("--path") + 1] if "--path" in sys.argv else "ch07/chapter07.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(7\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((7\.\d+[a-z]?)\)", nocom)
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
body_cites = cited(body, 7)


def key(s):
    m = re.match(r"\d\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))


missing = sorted(set(c for c in body_cites if c not in anchors), key=key)
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- numbers of chapters 1 to 6
other = {}
for c in (1, 2, 3, 4, 5, 6):
    t = open(f"ch0{c}/chapter0{c}.md", encoding="utf-8").read()
    tn = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    other[c] = set(re.findall(r"\\tag\{(%d\.\d+[a-z]?)\}" % c, t)) | set(re.findall(r"\*\*\((%d\.\d+[a-z]?)\)" % c, tn))
    cc = cited(body, c)
    bad = sorted(set(x for x in cc if x not in other[c]), key=key)
    if bad:
        fails.append(f"chapter {c} numbers cited here and not anchored there: {bad}")
n_other = {c: len(cited(body, c)) for c in (1, 2, 3, 4, 5, 6)}

# section pointers of the chapters that exist (the last section of chapter 1 to 7 as those files have them)
for c, top in ((7, 9), (6, 9), (5, 7), (4, 11), (3, 10), (2, 10), (1, 9)):
    for m in re.finditer(r"§%d\.(\d+)(?!\d)" % c, body):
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

# ---------------------------------------------------------------- working names in the body
# Working names that must not stand in the body or in a note: working files (EVIDENCE.md, LEDGER.md, LIVES.md,
# CH07-PLAN, CH07-FRAME, BRIEF, HANDOFF, CHAPTER-LIST, any .md or .py name), working labels (REPORT n, PART, Evidence row,
# life sheet, helper, plan, frame, brief, agent, outline) and working steps (step n, W1 to W3, stage, "this episode").
COMMON = (r"REPORT \d|\bREPORT\b|\bPART\b|\bPart \d|EVIDENCE|LEDGER|LIVES|CH0\d-|BOOK-DESIGN|BOOK-SPEC|HANDOFF|CHAPTER-LIST|"
          r"[Ll]edger|[Ee]vidence rows?|\bplans?\b|\bPlan\b|\bPLAN\b|\bframe\b|\bFrame\b|\bFRAME\b|\bbriefs?\b|\bBRIEF\b|\bagents?\b|"
          r"\boutline\b|\bOutline\b|main agent|main session|\bhelpers?\b|life sheet|lives sheet|lives report|"
          r"\b[Ss]teps?\b|\bW[1234]\b|this stage|previous stage|\bstage\b|"
          r"\.md\b|\.py\b|\bch0\d/|\bch0\d-|this episode|\bthis task\b|chapter list|list of chapters|search tool|search result|\bExa\b|"
          r"earlier reading(?!s)|earlier pass|earlier reader|earlier record|re-opened|re-open|(?<!date to )re-read|not re-read|"
          r"this writer|the writer of this|\bscript\b|\bscratch\b|task file|in this session|an earlier session|E-line")
INTERNAL = re.compile(COMMON + r"|\bT-[A-Z]\d|\bT4-\d|\bL-[A-Z]\d|[0-9]:L-|[0-9]:T-|decision \d|page map|page-map|working list|"
                      r"Where the record|\bthe [A-Z][a-z]+ (?:report|sources)\b|report of the [A-Z][a-z]+ sources|\bsources, IMG|"
                      r"of the report\b|the report of this")
QUOTE = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d')


def unquoted(line):
    """The line without quoted text. Ordinary words of the period inside a quotation from a source are not working
    names (PIPELINE.md, stage W3). A blockquote line (starting with '>') is skipped as a whole."""
    if line.lstrip().startswith(">"):
        return ""
    return QUOTE.sub('""', line)


for i, line in enumerate(nocom.split("\n"), 1):
    if line.startswith("[^") or line.lstrip().startswith(("<figure", "<img", "<figcaption", "</fig", "<div")):
        continue
    line = unquoted(line)
    for m in INTERNAL.finditer(line):
        ctx = line[max(0, m.start() - 40):m.end() + 30]
        fails.append(f"working name in body, line {i}: ...{ctx}...")

# ---------------------------------------------------------------- the notes
NOTE_INTERNAL = re.compile(COMMON + r"|(?<![\w:])T-\d+|[0-9]:lives|[Tt]his writer|[A-Z][a-z]+ report of the|the [A-Z][a-z]+ report\b|"
                           r"[A-Z][a-z]+ sources\b|\bsources, IMG")
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")
n_notes = 0
for i, line in enumerate(nocom.split("\n"), 1):
    m = re.match(r"\[\^([^\]]+)\]:", line)
    if not m:
        continue
    n_notes += 1
    uq = unquoted(line)
    for mm in NOTE_INTERNAL.finditer(uq):
        fails.append(f"working name in note {m.group(1)}, line {i}: ...{uq[max(0, mm.start() - 40):mm.end() + 30]}...")
    if not NOTE_TYPE.search(line):
        fails.append(f"note {m.group(1)} has no type letter D, R or H")
print(f"notes checked for working names and type letters: {n_notes}")

# ---------------------------------------------------------------- section pointers written as equation numbers
sus = []
for m in re.finditer(r"\(((?:7\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*7\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"7\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"7\.[1-9]", n) and n in anchors:
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(7\.\d+[a-z]?)\}|\*\*\((7\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < max(key(x) for x in seq[:i])]

# ---------------------------------------------------------------- N5 lists the numbers that stand out of order
m5 = re.search(r"The (\d+) numbers that stand out of order, in the order of the text, are: ([^\n]*?)\.\n", raw)
if "### N5" in raw:
    if not m5:
        fails.append("N5 does not list the numbers that stand out of order")
    else:
        listed = [x.strip() for x in m5.group(2).split(",")]
        if listed != out_of_order or int(m5.group(1)) != len(out_of_order):
            fails.append(f"N5 lists {m5.group(1)} numbers out of order {listed}; the text has {len(out_of_order)}: {out_of_order}")

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}; "
      f"of chapters 1 to 6: {n_other[1]}, {n_other[2]}, {n_other[3]}, {n_other[4]}, {n_other[5]}, {n_other[6]}")
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (7.1) to (7.9) in the text that name an anchor: {len(sus)} (all must be equations of section 7.1; use --list)")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
