"""Cross-reference check of ch21/chapter21.md (adapted from code/ch18/xref_check.py).
Usage (from ROOT): python -X utf8 code/ch20/xref_check.py [FILE] [--list] [--all] [--wide]
FILE defaults to ch21/chapter21.md (a planted copy can be given to test that the check fails).
--all prints every failure (the default prints the first 60).

1. Every number (20.k) that the text cites has an anchor (a display tag or a bold label); no tag and no bold label is defined twice.
2. Every number (1.k) to (19.k) that the text cites exists as an anchor in chapter01.md to chapter19.md; chapters 21 to 39
   have no checked text, so a number or a pointer of those chapters fails. A section pointer names a section that exists.
3. Every note marker has exactly one definition, and every definition is used.
4. The body text names no working file, working label or working step (quoted text is skipped; a line with an odd number of
   straight quotes fails). A decision number ("(D20)", "decision D9") and an event id (E16) fail.
5. A note names no working file or working step, and carries "Type D", "Type R", "Type H" or "Not a claim about the past".
   The text, captions and notes print no ledger row id or tie number.
6. The equation numbers out of order are listed in Notation N5; every citation (21.1) to (21.60) is anchored.
7. A sentence outside quotations that has "tie" and a word for a citation, a use of work or a printed judgement says that it is no tie.
8. A quotation in French or German has "translation by this book" within 900 characters after it.
9. No glued LaTeX macro.
10. One form for each fact across sections (the FORMS table below: the spelling "Buijs-Ballot", 235130 against 235135.75,
    Karlsruhe "16 to 22 September 1858", "root mean square" only with [modern], Herapath not named in chapter 19).
11. The joins 0 to 9 (join 0 is chapter 19 to 20.1, join 9 is 20.9 to chapter 21).
Prints PASS or the failures.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
W = 130 if "--wide" in sys.argv else 40      # width of the context that a failure prints
PATH = ARGS[0] if ARGS else "ch21/chapter21.md"
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []
# prose = the text with its math removed (a letter group such as "me" in $v = me$ is not a word)
prose = re.sub(r"\$\$.*?\$\$", lambda m: " " + "\n" * m.group(0).count("\n"), nocom, flags=re.S)
prose = re.sub(r"(?<!\\)\$[^$\n]*?(?<!\\)\$", " ", prose)

# ---------------------------------------------------------------- anchors
tags = re.findall(r"\\tag\{(21\.\d+[a-z]?)\}", raw)
labels = re.findall(r"\*\*\((21\.\d+[a-z]?)\)", nocom)
dup_tags = sorted({t for t in tags if tags.count(t) > 1})
dup_labels = sorted({t for t in labels if labels.count(t) > 1})
if dup_tags:
    fails.append(f"tag defined twice: {dup_tags}")
if dup_labels:
    fails.append(f"bold label defined twice: {dup_labels}")
anchors = set(tags) | set(labels)
# a heading may carry several numbers: "**(14.100), (14.101) Title.**" or "**(14.102) to (14.104) Title.**" (the numbers between are anchored too)
range_anchors = set()
for _m in re.finditer(r"\*\*((?:\(21\.\d+[a-z]?\)(?:,\s*| to | and )?)+)", nocom):
    _txt = _m.group(1)
    _nums = [int(x) for x in re.findall(r"21\.(\d+)", _txt)]
    for _a, _b in zip(_nums, _nums[1:]):
        pass
    if " to " in _txt:
        range_anchors.update(f"21.{n}" for n in range(_nums[0], _nums[-1] + 1))
    else:
        range_anchors.update(f"21.{n}" for n in _nums)


def cited(text, c):
    """Numbers of chapter c cited in parentheses: (c.45), (c.45a), (c.45, c.46), (c.45 to c.47), lists with 'and'."""
    out = []
    # an equation number has 1 to 3 digits after the point; a decimal such as (1.0661) is a value, not a citation
    for grp in re.findall(r"\(((?:%s\.\d{1,3}(?!\d)[a-z]?)(?:\s*(?:,|and|to)\s*%s\.\d{1,3}(?!\d)[a-z]?)*)\)" % (c, c), text):
        out += re.findall(r"%s\.\d{1,3}(?!\d)[a-z]?" % c, grp)
    return out


body = re.sub(r"\\tag\{[^}]*\}", "", nocom)
body_cites = cited(body, 21)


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
tops = {21: 9}
OTHERS = list(range(1, 21))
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
# chapters 20 on have no checked text (chapter 20 is not written):
# no number and no section pointer of them can be checked, so none may stand in the text
for c in list(range(22, 40)):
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
# (the words "first reading" and "second reading" are left out: in this chapter a reading is a reading of a thermometer)
PROCESS = (r"\bfirst list\b|not opened again|open the scan again|made for this chapter|"
           # lessons of the review of chapter 15: wording of the work, of the working files and of the decisions
           r"fixed numbers of the chapter|\blist of (?:the )?images\b|\bimage list\b|\bimage stage\b|read in this stage|"
           r"\bdecisions? (?:D)?\d|\bdecision of 20\d\d|\bstep 5\b|\b[Rr]ecords?\b|"
           r"\blines? \d+ (?:to|and) \d+\b|\blines? \d{3,}\b|\bfrom line \d+|\bmarks? \d+ (?:to|and) \d+\b")
INTERNAL = re.compile(
    r"\bREPORT\b|CH\d\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\bFRAME\b|\bT-[A-Z]\d|\bT4-\d|\bL-[A-Z]\d|[0-9]:L-|[0-9]:T-|[0-9]:E\d|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart \d\b|\bPART\b|\bstep \d|\bstep-\d|\b[Ss]teps? \d+ (?:report|reports|check|checks|search|record|records|stage|value|values|row|rows|script|scripts|agent|agents|reading)\b|\bsteps? of this|\bin this step|of this step|\bplan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bPLAN\b|plan of (?:this|the) chapter|\bbrief\b|\bagents?\b|"
    r"the report of this|\bscript\b|\bW[1234]\b|this stage|HANDOFF|CHAPTER-LIST|ch\d\d/|"
    r"\b[Ee]pisodes?\b|earlier reading(?!s)|earlier pass|earlier reader|search result|search tool|re-open|not re-read|re-read|chapter list|list of chapters|"
    r"\.md\b|\bch\d\d-|Where the record|[Tt]his writer|\bthe [A-Z][a-z]+ (?:report|sources)\b|report of the [A-Z][a-z]+ sources|\bsources, IMG|"
    r"\bdesign 3\.\d|\bDesign 3\.\d|main session|\bFIX\b|\bTODO\b|\bSymPy script\b|\bsaved script\b|"
    r"\bwriters?\b|\bthe worker\b|\b[Ss]tep 6 (?:report|check|search|record|stage)|S6[abc]|units\.py|\bitems? \(21\.|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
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
    u = re.sub(r"\]\(https?://[^)\s]*\)", "]", QUOTE.sub(" ", line))   # a link target is no prose (W4: zenodo.org/records/...)
    for mm in NOTE_INTERNAL.finditer(u):
        fails.append(f"working name in note {m.group(1)} [{mm.group(0)}], line {i}: ...{u[max(0, mm.start() - W):mm.end() + W - 10]}...")
    if not NOTE_TYPE.search(line):
        fails.append(f"note {m.group(1)} has no type letter D, R or H")
print(f"notes checked for working names and type letters: {n_notes}; lines with quoted text skipped in the body: {n_quote_skipped}")

# ---------------------------------------------------------------- ledger row ids, tie numbers and working-file wording (repair of review B-B7, B-B3 to B-B5)
# Chapter 15 prints none of these. A reader has no ledger and no saved files: a row id ("18:L-F18-3", "18:A18-20", "18:T26"), a tie number
# ("T-V10"), a "Row ids:" sentence, a "rows `...`" phrase, "saved code" and "(84 checks)" are names of the working files. Body, captions and notes
# are all checked (HTML comments are removed first, so the references to scripts in comments stay).
LEDGER_IDS = re.compile(
    r"\b\d{1,2}:(?:L-|A\d|T-?\d|T-V|E\d|lives)[\w-]*|\bT-V\d+|\bL-[A-Z]\d+-\d+|\bRow ids?\b|\b[Rr]ows?:? `|\bsaved code\b|"
    r"\bearlier check of this chapter|\(\d+ checks\)|\bNumber checks:|\b[\w/]+\.py\b|\bcode/ch\d\d/")
n_ids = 0
for i, line in enumerate(nocom.split("\n"), 1):
    for m in LEDGER_IDS.finditer(line):
        n_ids += 1
        fails.append(f"ledger id or working-file wording [{m.group(0)}], line {i}: ...{line[max(0, m.start() - W):m.end() + W - 10]}...")
print(f"ledger ids and working-file wording in the text and notes: {n_ids}")
# a ledger event id of the form E16 (review B of chapter 18, B4): not in quotations, not in HTML comments, not in math
EVENT_ID = re.compile(r"\bE\d{1,3}\b")
n_ev = 0
for i, line in enumerate(prose.split("\n"), 1):
    u = unquote(line)
    if u is None:
        continue
    for m in EVENT_ID.finditer(u):
        n_ev += 1
        fails.append(f"ledger event id [{m.group(0)}], line {i}: ...{u[max(0, m.start() - W):m.end() + W - 10]}...")
print(f"ledger event ids (E16 form) in the reader's text: {n_ev}")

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

# ---------------------------------------------------------------- a citation or a printed dispute is never called a tie (lesson of the review of chapter 15)
# A sentence outside quotations that has "tie" and a word for a citation, a use of work or a printed judgement must say that it is no tie.
TIE = re.compile(r"\bties?\b")
TIE_BAD = re.compile(r"\b(?:citations?|cites?|cited|citing|disputes?|disputed|disagree\w*|judge?ments?|use of (?:his|her|the) work|priority)\b")
TIE_NEG = re.compile(r"\bno tie\b|\bnot (?:as |a |the |any )?ties?\b|\bnever\b|\bno personal\b|\bnot a (?:personal )?relation\b|\bwithout (?:a |any )?tie\b|\bnot (?:one|an act)\b|\bnone is a tie\b|\bnot (?:shown|called|read) as\b|\bneither\b")
n_tie = 0
for i, line in enumerate(prose.split("\n"), 1):
    u = unquote(line)
    if u is None or line.lstrip().startswith(("<figure", "<img")):
        continue
    for sent in re.split(r"(?<=[.;:])\s+(?=[A-Z(*])", u):
        if TIE.search(sent) and TIE_BAD.search(sent):
            n_tie += 1
            if not TIE_NEG.search(sent):
                fails.append(f"a citation, a use of work or a printed judgement is called a tie, line {i}: ...{sent[:220]}...")
print(f"sentences with a tie and a citation word (each says that it is no tie): {n_tie}")

# ---------------------------------------------------------------- a non-English quotation has its English translation "translation by this book"
FOREIGN = re.compile(r"\b(?:le|la|les|des|du|de|et|que|pour|dans|est|pendant|mon|sur|une|qui|nous|je|elle|avec|ses|son|aux|der|die|das|und|nicht|von|zu|mit|ein|eine|ist|den|dem|hat|sich|auf|wird|dass|daß|ich|welche|werden|dieser|diese|nur|bei|oder|wenn|aber)\b")
n_foreign = 0
for i, line in enumerate(prose.split("\n"), 1):
    if line.lstrip().startswith(("<figure", "<img", "<figcaption")):
        continue
    for m in QUOTE.finditer(line):
        q = m.group(0)
        if len(q) >= 25 and len(set(FOREIGN.findall(q))) >= 3:
            n_foreign += 1
            if "translation by this book" not in line[m.end():m.end() + 900]:
                fails.append(f"a non-English quotation has no 'translation by this book' within 900 characters, line {i}: ...{q[:90]}...")
print(f"non-English quotations (with their translation): {n_foreign}")

# ---------------------------------------------------------------- glued LaTeX macros
MATHRE = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
KNOWN = set("""alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi varpi rho varrho sigma varsigma
tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi Sigma Upsilon Phi Psi Omega ell hbar partial nabla infty
frac dfrac tfrac sqrt sum prod int oint iint iiint lim log ln exp sin cos tan arcsin arccos arctan sinh cosh tanh max min sup inf arg det dim ker
left right big Big bigg Bigg bigl bigr Bigl Bigr biggl biggr Biggl Biggr cdot cdots ldots dots vdots ddots times div pm mp
leq geq le ge neq ne approx equiv sim simeq propto cong ll gg to rightarrow leftarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow mapsto
in notin subset subseteq supset supseteq cup cap setminus emptyset forall exists neg land lor wedge vee
mathrm mathfrak mathbf mathit mathcal mathbb mathsf mathtt text textrm textbf textit rm bf it cal operatorname boldsymbol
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

# ---------------------------------------------------------------- citations of (19.1) to (19.60): equations of section 19.1
sus = []
for m in re.finditer(r"\(((?:21\.\d+[a-z]?)(?:\s*(?:,|and|to)\s*21\.\d+[a-z]?)*)\)", body):
    for n in re.findall(r"21\.\d+[a-z]?", m.group(1)):
        if re.fullmatch(r"21\.(?:[1-9]|[1-5]\d|60)[a-z]?", n):
            if n not in anchors:
                fails.append(f"({n}) is a number of the block of section 21.1 and is cited but not anchored")
            sus.append((n, body[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
if "--list" in sys.argv:
    for n, ctx in sus:
        print("  eq-or-section?", n, "|", ctx)

# ---------------------------------------------------------------- order of the numbers
seq = []
for m in re.finditer(r"\\tag\{(21\.\d+[a-z]?)\}|\*\*\((21\.\d+[a-z]?)\)", nocom):
    n = m.group(1) or m.group(2)
    if n not in seq:
        seq.append(n)
out_of_order = [n for i, n in enumerate(seq) if i and key(n) < key(seq[i - 1])]      # a number that stands after a larger number
# Notation N5 lists the numbers that stand out of order (the numbers keep the place that the block of the section gave them)
m5 = re.search(r"Numbers out of order[^:\n]*: ((?:21\.\d+[a-z]?(?:, )?)+)", nocom)
listed = re.findall(r"21\.\d+[a-z]?", m5.group(1)) if m5 else None
if listed is None:
    fails.append("N5 has no list of the numbers out of order")
elif listed != out_of_order:
    fails.append(f"numbers out of order: the text has {out_of_order}; N5 lists {listed}")



# ---------------------------------------------------------------- joins: the last paragraph of a section and the first of the next share a name, a date or an object
JOINS = {
    # JOINS-BEGIN
    1: (["Section 21.2", "unit"], ["Half a molecule of hydrogen"]),
    2: (["section 21.3", "law"], ["law of atoms"]),
    3: (["section 21.4", "specific heats"], ["heat"]),
    4: (["section 21.5", "Regnault", "1840 and 1841"], ["Regnault", "1840 and 1841"]),
    5: (["Section 21.6", "carbon"], ["Carbon", "Kekulé"]),
    6: (["Couper", "14 June 1858"], ["Couper", "14 June 1858"]),
    7: (["congress", "3 September 1860"], ["Karlsruhe", "Wednesday 5 September 1860"]),
    8: (["Pavesi", "pamphlet"], ["Piria", "later accounts"]),
    # JOINS-END
}
parts = re.split(r"^## (?=21\.\d+ )", re.sub(r"<!--.*?-->", "", raw[:raw.index("## Notation of the chapter")], flags=re.S), flags=re.M)[1:]


def _paras(s):
    return [p.strip() for p in s.split("\n\n") if p.strip() and not p.lstrip().startswith("#")]


_P = [_paras(s) for s in parts]
for k, (ka, kb) in JOINS.items():
    last, first = " ".join(_P[k - 1][-3:]), " ".join(_P[k][:2])
    for w in ka:
        if w not in last:
            fails.append(f"join {k} to {k + 1}: '{w}' is not in the closing paragraphs of 21.{k}")
    for w in kb:
        if w not in first:
            fails.append(f"join {k} to {k + 1}: '{w}' is not in the first paragraphs of 21.{k + 1}")
# join 0: the head and section 21.1 take up the closing paragraph of chapter 20, which is read in ch20/chapter20.md
_head = re.sub(r"<!--.*?-->", "", raw[:raw.index("## 21.1 ")], flags=re.S)
_c20 = (ROOT / "ch20" / "chapter20.md").read_text(encoding="utf-8")
_c20_last = _c20[:_c20.index("<!-- HAND-WRITTEN END MATTER START -->")].rstrip().split("\n\n")[-1]
for w in ["Chapter 21", "Cannizzaro", "12 March 1858", "da Gay-Lussac a Clausius"]:
    if w not in _c20_last:
        fails.append(f"join 0: '{w}' is not in the closing paragraph of chapter 20")
for w in ["chapter 20", "Clausius", "16 to 22 September 1858"]:
    if w not in _head:
        fails.append(f"join 0: '{w}' is not in the head of chapter 21")
if "Chapter 20 ends by going back to this letter" not in re.sub(r"<!--.*?-->", "", raw[raw.index("## 21.1 "):], flags=re.S)[:6000]:
    fails.append("join 0: section 21.1 does not say how chapter 20 ends")
# join 9: the closing paragraph of 21.9 hands on to chapter 22 (Maxwell, September 1859)
_last = " ".join(_P[8][-2:])
for w in ["next chapter", "Maxwell", "September 1859"]:
    if w not in _last:
        fails.append(f"join 9: '{w}' is not in the closing paragraphs of 21.9")
print("joins checked: 0 (from chapter 20), 1 to 8, 9 (to chapter 22)")

# ---------------------------------------------------------------- claims about earlier chapters (each is a regular expression that must match, or not match, in the chapter file)
EARLIER = [
    ("20", r"da Gay-Lussac a Clausius", True),
    ("20", r"155\$ days before the date of this paper and \$190\$ days before the lecture at Karlsruhe", True),
    ("20", r"is a different meeting from the congress of chemists at Karlsruhe in 1860", True),
    ("20", r"no page read for this chapter links the paper of Clausius", True),
    ("10", r"\*\*\(10\.140\) The hypothesis", True),
    ("10", r"\*\*\(10\.240\) The letter", True),
    ("10", r"\*\*\(10\.270\) The hypothesis", True),
    ("12", r"\(12\.183\)", True),
    ("14", r"que j'ai publiées en 1840 et en 1841", True),
    ("14", r"Recherches sur la chaleur spécifique des corps simples", False),      # chapter 14 does not read the notices of 1840 and 1841
    ("9", r"Dalton", True),
]
for _ch, _pat, _must in EARLIER:
    _txt = (ROOT / f"ch{int(_ch):02d}" / f"chapter{int(_ch):02d}.md").read_text(encoding="utf-8")
    if bool(re.search(_pat, _txt)) != _must:
        fails.append(f"claim about chapter {_ch}: the pattern {_pat!r} {'is not' if _must else 'is'} in ch{_ch}/chapter{_ch}.md")
print(f"claims about earlier chapters checked: {len(EARLIER)}")

# ---------------------------------------------------------------- one form for each fact (the two readings of a fact are both given; the print's spelling stays in quotation)
_free = re.sub(r'"[^"\n]*"', '""', re.sub(r"<!--.*?-->", "", raw[:raw.index("## Notation of the chapter")], flags=re.S))
FORMS = [
    (r"Carlsruhe", 0, "the town is written Karlsruhe outside a quotation"),
    (r"Cannizzaro's", 1, None),
]
if re.search(r"Carlsruhe", _free):
    fails.append("form: 'Carlsruhe' stands outside a quotation (the town is written Karlsruhe)")
for w in ["10 May 1910", "20 May 1910", "15 June 1860", "16 June 1860", "16 to 22 September 1858", "Monday 3 to Wednesday 5 September 1860",
          "the end of 1851", "reads like 4 or like 1"]:
    if w not in nocom:
        fails.append(f"form: the reading '{w}' is not in the chapter (both readings of a fact are given)")
print("forms checked: the town, the death, the circular, the two meetings of 1858 and 1860, the post at Alessandria, the digit of Kekulé")

# ---------------------------------------------------------------- figures
_imgdir = ROOT / "ch21" / "img"
NOT_USED = {}
_imgs = sorted(p.name for p in _imgdir.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png") and p.name not in NOT_USED) if _imgdir.is_dir() else []
_figs = re.findall(r'<img src="img/([^"]+)"', nocom)
for _nu in NOT_USED:
    if _nu in _figs:
        fails.append(f"figures: {_nu} is marked not used ({NOT_USED[_nu]}) and stands in the text")
if sorted(_figs) != _imgs:
    fails.append(f"figures: the folder has {len(_imgs)} images, the text places {len(_figs)}; missing {sorted(set(_imgs) - set(_figs))}, repeated or unknown {sorted(f for f in set(_figs) if _figs.count(f) > 1 or f not in _imgs)}")
if len(re.findall(r"<figcaption><strong>Fig\. 21\.\d+\.</strong>", nocom)) != len(re.findall(r"<figure ", nocom)):
    fails.append("each figure needs one caption that starts 'Fig. 21.n.'")
print(f"figures: {len(_figs)} placed of {len(_imgs)} in ch21/img")

# ---------------------------------------------------------------- report
print(f"anchors: {len(anchors)} numbers ({len(set(tags))} with a \\tag, {len(set(labels))} with a bold label, "
      f"{len(set(tags) & set(labels))} with both, {len(set(labels) - set(tags))} with a bold label only)")
print(f"citations of a number in the text: {len(body_cites)}; distinct: {len(set(body_cites))}; "
      f"of chapters 1 to 20: " + ", ".join(str(n_other[c]) for c in OTHERS))
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
print(f"citations of (21.1) to (21.60) in the text: {len(sus)} (all must be anchored; use --list)")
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
