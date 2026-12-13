"""Cross-reference check of ch15/chapter15.md (adapted from code/ch14/xref_check.py and code/ch04/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch15/xref_check.py [FILE] [--list] [--all] [--wide]
FILE defaults to ch15/chapter15.md (a planted copy can be given to test that the check fails).
--all prints every failure (the default prints the first 60).

1. Every number (15.k) that the text cites has an anchor: a display tag \\tag{15.k} or a bold label **(15.k)**
   that opens a numbered claim with no display. A sub-equation tag such as (15.3a) is an anchor of its
   own; a citation "(15.3a) to (15.3c)" is read as a list. A number with both kinds is one anchor. No tag and no bold
   label is defined twice.
2. Every number (1.k) to (14.k) that the text cites exists as an anchor in chapter01.md to chapter14.md; chapters 16 to 39
   have no checked text, so a number (c.k) or a pointer \u00a7c.k of those chapters fails. A section pointer
   "\u00a7c.k" names a section of the chapter c (k in range, read from the chapter files; chapter 15 has 8 sections).
3. Every note marker [^id] has exactly one definition, and every definition is used.
4. The body text (notes and HTML comments removed) names no working file, working label or working step.
   Quoted text (inside "..." or a block quotation) is skipped: an ordinary word of the period such as "agent" or
   "step" inside a quotation from a source is not a working name. No quotation may be moved out of the body to
   satisfy this check. A line with an odd number of straight quotes fails (the quotation could not be skipped).
5. A note names no working file or working step (row ids such as 14:L-G14-22 are allowed), and carries
   "Type D", "Type R", "Type H" or "Not a claim about the past".
6. Prints the equation numbers that stand out of order and fails if Notation N5 does not list exactly those numbers
   (a number keeps the place that the block of its section gave it), and the citations (15.1) to (15.18) outside
   section 15.1 that are not anchored (a section pointer must be written "\u00a715.k"), and with --list the order
   of first appearance.
7. Section 15.1 holds the equations (15.1) to (15.18): a section is cited as \u00a715.k.
8. The joins 0 to 8 (the last paragraphs of a section and the first of the next share the words asserted below;
   join 0 is chapter 14 to 15.1, join 8 is 15.8 to chapter 16).
9. No glued LaTeX macro: a backslash command run into letters (for example \\gammax) in the math of the text.
Differences from the ch14 version (each is a change of the rules, not a skipped check):
 - the working words that fail are listed in INTERNAL (body) and NOTE_INTERNAL (notes); PROCESS adds the phrases of the
   drafts ("first reading", "second reading", "first list", "not opened again", "open the scan again", "made for this chapter");
 - a citation (n.k) of another chapter has 1 to 3 digits after the point, so a decimal such as (1.0661) is not a citation;
 - a heading that holds several numbers (a range such as (15.181) to (15.186)) anchors each number it names (range_anchors);
 - KNOWN macros include \\blacksquare, \\square and \\qed;
 - the joins of the sections are the JOINS table (tokens in the last three paragraphs of a section and in the first
   paragraph of the next), with join 0 (from chapter 14) and join 8 (to chapter 16) checked on the words that the text states.
Prints PASS or the failures.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
W = 130 if "--wide" in sys.argv else 40      # width of the context that a failure prints
PATH = ARGS[0] if ARGS else "ch15/chapter15.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []
# prose = the text with its math removed (a letter group such as "me" in $v = me$ is not a word)
prose = re.sub(r"\$\$.*?\$\$", lambda m: " " + "\n" * m.group(0).count("\n"), nocom, flags=re.S)
prose = re.sub(r"(?<!\\)\$[^$\n]*?(?<!\\)\$", " ", prose)

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(15\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((15\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)
# a heading may carry several numbers: "**(14.100), (14.101) Title.**" or "**(14.102) to (14.104) Title.**" (the numbers between are anchored too)
range_anchors = set()
for _m in re.finditer(r"\*\*((?:\(15\.\d+[a-z]?\)(?:,\s*| to | and )?)+)", nocom):
    _txt = _m.group(1)
    _nums = [int(x) for x in re.findall(r"15\.(\d+)", _txt)]
    for _a, _b in zip(_nums, _nums[1:]):
        pass
    if " to " in _txt:
        range_anchors.update(f"15.{n}" for n in range(_nums[0], _nums[-1] + 1))
    else:
        range_anchors.update(f"15.{n}" for n in _nums)


def cited(text, c):
    """Numbers of chapter c cited in parentheses: (c.45), (c.45a), (c.45, c.46), (c.45 to c.47), lists with 'and'."""
    out = []
    # an equation number has 1 to 3 digits after the point; a decimal such as (1.0661) is a value, not a citation
    for grp in re.findall(r"\(((?:%s\.\d{1,3}(?!\d)[a-z]?)(?:\s*(?:,|and|to)\s*%s\.\d{1,3}(?!\d)[a-z]?)*)\)" % (c, c), text):
        out += re.findall(r"%s\.\d{1,3}(?!\d)[a-z]?" % c, grp)
    return out


body = re.sub(r"\\tag\{[^}]*\}", "", nocom)
body_cites = cited(body, 15)


def key(s):
    m = re.match(r"\d+\.(\d+)([a-z]?)", s)
    return (int(m.group(1)), m.group(2))


missing = sorted(set(c for c in body_cites if c not in anchors and c not in range_anchors), key=key)
if missing:
    fails.append(f"cited but not anchored: {missing}")

# ---------------------------------------------------------------- numbers of the other chapters


def chapter_text(c):
    return (ROOT / f"ch{c:02d}" / f"chapter{c:02d}.md").read_text(encoding="utf-8")


other = {}
tops = {15: 8}
OTHERS = list(range(1, 15))
for c in OTHERS:
    t = chapter_text(c)
    tn = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    other[c] = set(re.findall(r"\\tag\{(%d\.\d+[a-z]?)\}" % c, t)) | set(re.findall(r"\*\*\((%d\.\d+[a-z]?)\)" % c, tn))
    tops[c] = max(int(x) for x in re.findall(r"^## %d\.(\d+)\b" % c, t, flags=re.M))
    cc = cited(body, c)
    bad = sorted(set(x for x in cc if x not in other[c]), key=key)
    if bad:
        fails.append(f"chapter {c} numbers cited here and not anchored there: {bad}")
n_other = {c: len(cited(body, c)) for c in OTHERS}
# chapters 15 on have no checked text (chapter 17 exists, but this chapter cites no number of it: it cites the chapter):
# no number and no section pointer of them can be checked, so none may stand in the text
for c in list(range(16, 40)):
    if cited(body, c):
        fails.append(f"numbers of chapter {c} cited, and its text is not checked: {sorted(set(cited(body, c)))}")
    if re.search(r"\u00a7%d\.\d" % c, body):
        fails.append(f"section pointer to chapter {c}, and its text is not checked")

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
    r"\bREPORT\b|CH\d\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\bFRAME\b|\bT-[A-Z]\d|\bT4-\d|\bL-[A-Z]\d|[0-9]:L-|[0-9]:T-|[0-9]:E\d|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart \d\b|\bPART\b|\bstep \d|\bstep-\d|\b[Ss]teps? \d+ (?:report|reports|check|checks|search|record|records|stage|value|values|row|rows|script|scripts|agent|agents|reading)\b|\bsteps? of this|\bin this step|of this step|\bplan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bPLAN\b|plan of (?:this|the) chapter|\bbrief\b|\bagents?\b|"
    r"the report of this|\bscript\b|\bW[1234]\b|this stage|HANDOFF|CHAPTER-LIST|ch\d\d/|"
    r"\b[Ee]pisodes?\b|earlier reading(?!s)|earlier pass|earlier reader|search result|search tool|re-open|not re-read|re-read|chapter list|list of chapters|"
    r"\.md\b|\bch\d\d-|Where the record|[Tt]his writer|\bthe [A-Z][a-z]+ (?:report|sources)\b|report of the [A-Z][a-z]+ sources|\bsources, IMG|"
    r"\bdesign 3\.\d|\bDesign 3\.\d|main session|\bFIX\b|\bTODO\b|\bSymPy script\b|\bsaved script\b|"
    r"\bwriters?\b|\bthe worker\b|\b[Ss]tep 6 (?:report|check|search|record|stage)|S6[abc]|units\.py|\bitems? \(15\.|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
    + PROCESS)
n_quote_skipped = 0
for i, line in enumerate(prose.split("\n"), 1):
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
        ctx = u[max(0, m.start() - W):m.end() + W - 10]
        fails.append(f"internal citation in body [{m.group(0)}], line {i}: ...{ctx}...")
    uq = QUOTE.sub("Q", nocom.split("\n")[i - 1])
    for m in re.finditer(r"[,;:]\s*\.(?!\d)", uq):
        fails.append(f"stray punctuation in body [{m.group(0)}], line {i}: ...{uq[max(0, m.start() - 40):m.end() + 30]}...")

# ---------------------------------------------------------------- the notes
NOTE_INTERNAL = re.compile(
    r"EVIDENCE|\bREPORT\b|LEDGER|[Ll]edger|LIVES|CH\d\d|\bframe\b|\bFrame\b|\bFRAME\b|E-line|main agent|\bstep [0-9]|\bstep-\d|\b[Ss]teps? [0-9]+ (?:report|reports|check|checks|search|record|records|stage|value|values|row|rows|script|scripts|agent|agents|reading)\b|\bW[1234]\b|search tool|search result|"
    r"\bExa\b|\bagents?\b|task file|\bplan wrote|\bplan's|\bthe plan\b|\bThe plan\b|\bPLAN\b|lives report|lives sheet|life sheet|this stage|previous stage|in this session|an earlier session|"
    r"\b[Ee]pisodes?\b|this task|earlier reading|earlier reader|earlier pass|re-opened|re-open|re-read|chapter list|list of chapters|HANDOFF|CHAPTER-LIST|"
    r"\.md\b|\.py\b|\bch\d\d-|\bPART\b|\bPart \d|\bscript\b|(?<![\w:])T-\d+|[0-9]:lives|[Tt]his writer|[A-Z][a-z]+ report of the|the [A-Z][a-z]+ report\b|[A-Z][a-z]+ sources\b|\bsources, IMG|earlier record|"
    r"earlier work on|main session|\bW2\b|\bthe brief\b|\bthe frame\b|\bFIX\b|\bSymPy script\b|\bsaved script\b|\b[Ss]tep 6 (?:report|check|search|record|stage)|S6[abc]|units\.py|\bwriters?\b|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
    + PROCESS)
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")
n_notes = 0
for i, line in enumerate(prose.split("\n"), 1):
    m = re.match(r"\[\^([^\]]+)\]:", line)
    if not m:
        continue
    n_notes += 1
    if line.count('"') % 2:
        fails.append(f"odd number of straight quotes in note {m.group(1)}, line {i}")
    u = QUOTE.sub(" ", line)
    for mm in NOTE_INTERNAL.finditer(u):
        fails.append(f"working name in note {m.group(1)} [{mm.group(0)}], line {i}: ...{u[max(0, mm.start() - W):mm.end() + W - 10]}...")
    if not NOTE_TYPE.search(line):
        fails.append(f"note {m.group(1)} has no type letter D, R or H")
print(f"notes checked for working names and type letters: {n_notes}; lines with quoted text skipped in the body: {n_quote_skipped}")

# ---------------------------------------------------------------- working-process phrases, body, captions and notes (repair of review B2)
# A phrase that names the work done on the chapter (a reading "not read again", "the record's" or "per the record" for an earlier
# reader, "the brief", "the manifest", "the sheets of chapter 11") says nothing to the reader about a source. Quoted text is skipped.
# The plain use "the record has no document" is not matched. Lines of captions and notes are checked as well as the body.
PHRASES = re.compile(
    r"not read again|did not read again|were not read again|not opened again|read again|"
    r"\bthe record's|\bthe record\b(?= (?:gives|reads|read|viewed|searched|cites|takes|took|attributes|adds|lists|says|quotes)\b)|"
    r"\b(?:per|by|from|as) the record\b|\bThe record (?:gives|reads|read|viewed|searched|cites|takes|took|attributes|adds|lists|says|quotes)\b|"
    r"[Tt]he brief\b|\b[Mm]anifest\b|sheets of chapter|Record only")
n_phr = 0
for i, line in enumerate(prose.split("\n"), 1):
    u = unquote(line)
    if u is None:
        continue
    n_phr += 1
    for m in PHRASES.finditer(u):
        fails.append(f"working-process phrase [{m.group(0)}], line {i}: ...{u[max(0, m.start() - W):m.end() + W]}...")
print(f"lines checked for working-process phrases: {n_phr}")

# ---------------------------------------------------------------- glued LaTeX macros
MATHRE = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
KNOWN = set("""alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho varrho sigma varsigma
tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega ell hbar partial nabla infty
frac dfrac tfrac sqrt sum prod int oint lim log ln exp sin cos tan arcsin arccos arctan sinh cosh tanh max min sup inf arg det dim ker
left right big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr Biggl Biggr cdot cdots ldots dots vdots ddots times div pm mp
leq geq le ge neq ne approx equiv sim simeq propto cong ll gg to rightarrow leftarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow mapsto
in notin subset subseteq supset supseteq cup cap setminus emptyset forall exists neg land lor wedge vee
mathrm mathbf mathit mathcal mathbb mathsf mathtt text textrm textbf textit rm bf it cal operatorname boldsymbol
hat bar tilde vec dot ddot overline underline overbrace underbrace widehat widetilde
begin end aligned align array cases matrix pmatrix bmatrix vmatrix gathered split
quad qquad hspace vspace hphantom vphantom phantom mathstrut strut
tag label nonumber notag displaystyle textstyle scriptstyle scriptscriptstyle limits nolimits small scriptsize
langle rangle lfloor rfloor lceil rceil lvert rvert lVert rVert vert Vert mid parallel perp angle triangle
degree circ prime star ast bullet oplus otimes odot dagger ddagger S P blacksquare square qed
binom choose over atop stackrel overset underset substack
colon lbrace rbrace lbrack rbrack
hline cline multicolumn
checkmark
not colon
sgn
mathrel mathop mathbin mathord mathopen mathclose mathpunct
bmod pmod mod
Re Im
aleph
top bot
uparrow downarrow
cancel
thinspace negthinspace enspace
sideset
tfrac
varnothing
smallsetminus
dotsc dotsb dotsm dotsi
lesssim gtrsim
nmid
nsim
longrightarrow longleftarrow Longrightarrow Longleftarrow
iff implies impliedby
hookrightarrow
vartriangle
tilde
Bigl
""".split())
for mm in MATHRE.finditer(nocom):
    for g in re.finditer(r"\\([A-Za-z]+)", mm.group(0)):
        name = g.group(1)
        if name not in KNOWN:
            ln = nocom.count("\n", 0, mm.start()) + 1
            fails.append(f"glued or unknown LaTeX macro \\{name} in the math, line {ln}: {mm.group(0)[:80]}")

# ---------------------------------------------------------------- citations of (15.1) to (15.18): equations of section 15.1
sus = []
for m in re.finditer(r"\(((?:15\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*15\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"15\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"15\.(?:[1-9]|1[0-8])[a-z]?", n):
            if n not in anchors:
                fails.append(f"({n}) cited as an equation of section 15.1 but not anchored (a section is written \u00a715.k)")
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(15\.\d+[a-z]?)\}|\*\*\((15\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < key(seq[i - 1])]      # a number that stands after a larger number
# Notation N5 lists the numbers that stand out of order (the numbers keep the place that the block of the section gave them)
m5 = re.search(r"Numbers out of order[^:\n]*: ((?:15\.\d+[a-z]?(?:, )?)+)", nocom)
listed = re.findall(r"15\.\d+[a-z]?", m5.group(1)) if m5 else None
if listed is None:
    fails.append("N5 has no list of the numbers out of order")
elif listed != out_of_order:
    fails.append(f"numbers out of order: the text has {out_of_order}; N5 lists {listed}")


# ---------------------------------------------------------------- joins: the last paragraph of a section and the first of the next share a name, a date or an object
JOINS = {
    1: (("Joule", "17 December 1840", "Cork", "447 days"), ("17 December 1840", "530 days", "Cork", "977 days")),
    2: (("Mayer", "1845", "Holtzmann", "374"), ("838", "365", "pamphlet", "Cork")),
    3: (("Joule", "1845", "890", "817", "781.5"), ("6 August 1845", "1163 days", "17 September 1845", "Griesinger")),
    4: (("23 July 1847", "716 days", "674 days", "Helmholtz"), ("23 July 1847", "1879 days", "674 days", "Helmholtz")),
    5: (("4 June 1849", "682 days", "Joule"), ("4 June 1849", "Oak Field", "682 days", "772.692")),
    6: (("16 October 1848", "233 days", "6 June 1849", "Comptes rendus"), ("16 October 1848", "233 days", "6 June 1849", "Comptes rendus")),
    7: (("Bruchsal", "1318 days", "Liebig"), ("5 February 1855", "1318 days", "15 September 1858", "30 November 1878")),
}
parts = re.split(r"^## (?=15\.\d+ )", re.sub(r"<!--.*?-->", "", raw[:raw.index("## Notation of the chapter")], flags=re.S), flags=re.M)[1:]


def _paras(s):
    return [p.strip() for p in s.split("\n\n") if p.strip() and not p.lstrip().startswith("#")]


_P = [_paras(s) for s in parts]
for k, (ka, kb) in JOINS.items():
    last, first = " ".join(_P[k - 1][-3:]), _P[k][1]
    for w in ka:
        if w not in last:
            fails.append(f"join {k} to {k + 1}: '{w}' is not in the closing paragraphs of 15.{k}")
    for w in kb:
        if w not in first:
            fails.append(f"join {k} to {k + 1}: '{w}' is not in the first paragraph of 15.{k + 1}")
if not all(w in _P[0][1] for w in ("Chapter 14", "436.08", "425", "365", "30 November 1878", "13 332 days")):
    fails.append("join 0: the first paragraph of 15.1 does not name Chapter 14, 436.08, 425, 365, 30 November 1878 and 13 332 days")
if not all(w in " ".join(_P[7][-3:]) for w in ("chapter 16", "5 June 1848", "11 135 days", "Thomson")):
    fails.append("join 8: the closing paragraphs of 15.8 do not point to chapter 16, Thomson, 5 June 1848 and 11 135 days")
print("joins checked: 0 (from chapter 14), 1 to 7, 8 (to chapter 16)")

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}; "
      f"of chapters 1 to 14: " + ", ".join(str(n_other[c]) for c in OTHERS))
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (15.1) to (15.18) in the text that name an anchor: {len(sus)} (all must be equations of section 15.1; use --list)")
print(f"numbers out of order ({len(out_of_order)}), in the order of the text: {', '.join(out_of_order)}")
if "--list" in sys.argv:
    print("order of first appearance:", ", ".join(seq))
    print("bold label only:", ", ".join(sorted(set(labels) - set(tags), key=key)))
if fails:
    lim = None if "--all" in sys.argv or "--wide" in sys.argv else 60
    for f in fails[:lim]:
        print("FAIL:", f)
    print(f"{len(fails)} failures")
    sys.exit(1)
print("PASS")
