"""Strict cross-reference check of ch17/chapter17.md (adapted from code/ch18/xref_check.py, the strictest check).
Usage (from ROOT): python -X utf8 code/ch17/xref_check17b.py [FILE] [--all] [--wide]
FILE defaults to ch17/chapter17.md (a planted copy can be given to test that the check fails).
--all prints every failure (the default prints the first 60).

Rules (the rules of the ch18 check that apply to the layout of chapter 17):
1. Every note marker [^id] has exactly one definition, and every definition is used.
2. The body text (notes and HTML comments removed) names no working file, working label or working step.
   Quoted text (inside "..." or a block quotation) is skipped. A line with an odd number of straight quotes fails.
3. A note names no working file or working step, and carries "Type D", "Type R", "Type H" or "Not a claim about the past".
4. No ledger row id, tie number, "Row ids:" sentence, "saved code" or "(84 checks)" in the text and the notes (LEDGER_IDS).
5. No ledger event id of the form E16 in the reader's text (body, notes, captions), outside quotations, HTML comments and math.
6. No working-process phrase ("the record gives", "per the record", "the brief", "not read again").
7. A sentence outside quotations that has "tie" and a word for a citation, a use of work, a printed judgement or a printed
   dispute must say that it is no tie (the decision of 2026-12-13: a printed exchange or dispute is not a personal tie;
   the text says "printed exchange" or "dispute in print").
8. A quotation in French or German has the words "translation by this book" within 900 characters after it.
9. No glued LaTeX macro (a backslash command run into letters) in the math.
Prints PASS or the failures.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
W = 130 if "--wide" in sys.argv else 40
PATH = ARGS[0] if ARGS else str(ROOT / "ch17" / "chapter17.md")
raw = open(PATH, encoding="utf-8").read()
nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []
prose = re.sub(r"\$\$.*?\$\$", lambda m: " " + "\n" * m.group(0).count("\n"), nocom, flags=re.S)
prose = re.sub(r"(?<!\\)\$[^$\n]*?(?<!\\)\$", " ", prose)

# ---------------------------------------------------------------- notes: one definition, each used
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
QUOTE = re.compile(r'"[^"\n]*"|“[^”\n]*”|«[^»\n]*»')


def unquote(line):
    """The line without its quotations; None for a block quotation (the whole line is quoted)."""
    if line.lstrip().startswith(">"):
        return None
    return QUOTE.sub(" ", line)


# ---------------------------------------------------------------- working names in the body
PROCESS = (r"\bfirst list\b|not opened again|open the scan again|made for this chapter|"
           r"fixed numbers of the chapter|\blist of (?:the )?images\b|\bimage list\b|\bimage stage\b|read in this stage|"
           r"\bdecisions? (?:D)?\d|\bdecision of 20\d\d|\bstep 5\b|\b[Rr]ecords?\b|"
           r"\blines? \d+ (?:to|and) \d+\b|\blines? \d{3,}\b|\bfrom line \d+|\bmarks? \d+ (?:to|and) \d+\b")
INTERNAL = re.compile(
    r"\b[Ii]nventory C:|\bREPORT\b|CH\d\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\bFRAME\b|\bT-[A-Z]\d|\bT4-\d|\bL-[A-Z]\d|[0-9]:L-|[0-9]:T-|[0-9]:E\d|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart \d\b|\bPART\b|\bstep \d|\bstep-\d|\b[Ss]teps? \d+ (?:report|reports|check|checks|search|record|records|stage|value|values|row|rows|script|scripts|agent|agents|reading)\b|\bsteps? of this|\bin this step|of this step|\bplan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bPLAN\b|plan of (?:this|the) chapter|\bbrief\b|\bagents?\b|"
    r"the report of this|\bscript\b|\bW[1234]\b|this stage|HANDOFF|CHAPTER-LIST|ch\d\d/|"
    r"\b[Ee]pisodes?\b|earlier reading(?!s)|earlier pass|earlier reader|search result|search tool|re-open|not re-read|re-read|chapter list|list of chapters|"
    r"\.md\b|\bch\d\d-|Where the record|[Tt]his writer|\bthe [A-Z][a-z]+ (?:report|sources)\b|report of the [A-Z][a-z]+ sources|\bsources, IMG|"
    r"\bdesign 3\.\d|\bDesign 3\.\d|main session|\bFIX\b|\bTODO\b|\bSymPy script\b|\bsaved script\b|"
    r"\bwriters?\b|\bthe worker\b|\b[Ss]tep 6 (?:report|check|search|record|stage)|S6[abc]|units\.py|\bI (?:did|do|could|cannot|can|read|use|give|divide|have|found|find|write|take|saw|see|note|call|checked|record|trace|rebuild|set|shall)\b|known to me|\bme\b|\bmy\b|\bmine\b|"
    + PROCESS)
for i, line in enumerate(prose.split("\n"), 1):
    if line.startswith("[^") or line.lstrip().startswith(("<figure", "<img", "<figcaption", "</fig", "<div")):
        continue
    if line.count('"') % 2:
        fails.append(f"odd number of straight quotes in the body, line {i}: ...{line[:90]}...")
    u = unquote(line)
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
    r"\b[Ii]nventory C:|EVIDENCE|\bREPORT\b|LEDGER|[Ll]edger|LIVES|CH\d\d|\bframe\b|\bFrame\b|\bFRAME\b|E-line|main agent|\bstep [0-9]|\bstep-\d|\b[Ss]teps? [0-9]+ (?:report|reports|check|checks|search|record|records|stage|value|values|row|rows|script|scripts|agent|agents|reading)\b|\bW[1234]\b|search tool|search result|"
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
print(f"notes checked for working names and type letters: {n_notes}")

# ---------------------------------------------------------------- ledger row ids, tie numbers and working-file wording
LEDGER_IDS = re.compile(
    r"\b\d{1,3}:(?:L-|A\d|T-?\d|T-V|E\d|lives)[\w-]*|\bT-V\d+|\bL-[A-Z]\d+-\d+|\bRow ids?\b|\b[Rr]ows?:? `|\bsaved code\b|"
    r"\bearlier check of this chapter|\(\d+ checks\)|\bNumber checks:|"
    # chapter 17 only: quote ids and page ids of the working reports, paths of code files, inventory rows, "the reports", "working files"
    r"\[[Qp]\d{3}(?:/\d{3})?-[a-z]\]|\bcode/ch\d\d/|\bworking files?\b|\bthe reports\b|\b[Ii]nventory (?:row|C:)")
n_ids = 0
for i, line in enumerate(nocom.split("\n"), 1):
    for m in LEDGER_IDS.finditer(line):
        n_ids += 1
        fails.append(f"ledger id or working-file wording [{m.group(0)}], line {i}: ...{line[max(0, m.start() - W):m.end() + W - 10]}...")
print(f"ledger ids and working-file wording in the text and notes: {n_ids}")
# a ledger event id of the form E16: not in quotations, not in HTML comments, not in math
# (the notes are included; a note line starts with "[^id]:", its text is read as the body is)
EVENT_ID = re.compile(r"\bE\d{1,3}\b")
n_ev = 0
for i, line in enumerate(prose.split("\n"), 1):
    u = unquote(line)
    if u is None:
        continue
    for m in EVENT_ID.finditer(u):
        n_ev += 1
        fails.append(f"ledger event id [{m.group(0)}], line {i}: ...{u[max(0, m.start() - W):m.end() + W - 10]}...")
print(f"ledger event ids (E16 form) in the reader's text and notes: {n_ev}")

# ---------------------------------------------------------------- working-process phrases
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

# ---------------------------------------------------------------- a citation, a printed judgement or a printed dispute is never called a tie
TIE = re.compile(r"\bties?\b")
TIE_BAD = re.compile(r"\b(?:citations?|cites?|cited|citing|disputes?|disputed|disagree\w*|judge?ments?|use of (?:his|her|the) work|priority|printed exchanges?|exchanges? in print)\b")
TIE_NEG = re.compile(r"\bno tie\b|\bnot (?:as |a |the |any )?(?:personal )?ties?\b|\bnever\b|\bno personal\b|\bnot a (?:personal )?relation\b|\bwithout (?:a |any )?tie\b|\bnot (?:one|an act)\b|\bnone is a tie\b|\bnot (?:shown|called|read) as\b|\bneither\b|\bno personal tie\b|\bis not a personal tie\b")
n_tie = 0
for i, line in enumerate(prose.split("\n"), 1):
    u = unquote(line)
    if u is None or line.lstrip().startswith(("<figure", "<img")):
        continue
    for sent in re.split(r"(?<=[.;:])\s+(?=[A-Z(*])", u):
        if TIE.search(sent) and TIE_BAD.search(sent):
            n_tie += 1
            if not TIE_NEG.search(sent):
                fails.append(f"a citation, a use of work, a printed judgement or a printed dispute is called a tie, line {i}: ...{sent[:220]}...")
print(f"sentences with a tie and a citation or dispute word (each says that it is no tie): {n_tie}")

# ---------------------------------------------------------------- a non-English quotation has its English translation "translation by this book"
FOREIGN = re.compile(r"\b(?:le|la|les|des|du|de|et|que|pour|dans|est|pendant|mon|sur|une|qui|nous|je|elle|avec|ses|son|aux|der|die|das|und|nicht|von|zu|mit|ein|eine|ist|den|dem|hat|sich|auf|wird|dass|daß|ich|welche|werden|dieser|diese|nur|bei|oder|wenn|aber)\b")
n_foreign = 0
_plines = prose.split("\n")
for i, line in enumerate(_plines, 1):
    if line.lstrip().startswith(("<figure", "<img", "<figcaption")) or line.startswith("[^"):
        continue
    for m in QUOTE.finditer(line):
        q = m.group(0)
        if len(q) >= 25 and len(set(FOREIGN.findall(q))) >= 3:
            n_foreign += 1
            # in chapter 17 the translation stands in the next paragraph: read 900 characters of the text that follows the quotation
            if "translation by this book" not in ("\n".join(_plines[i - 1:]))[m.end():m.end() + 900]:
                fails.append(f"a non-English quotation has no 'translation by this book' within 900 characters, line {i}: ...{q[:90]}...")
print(f"non-English quotations in the body (with their translation): {n_foreign}")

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
colon lbrace rbrace lbrack rbrack hline cline multicolumn checkmark not sgn
mathrel mathop mathbin mathord mathopen mathclose mathpunct bmod pmod mod Re Im aleph top bot uparrow downarrow cancel
thinspace negthinspace enspace sideset varnothing smallsetminus dotsc dotsb dotsm dotsi lesssim gtrsim nmid nsim
longrightarrow longleftarrow Longrightarrow Longleftarrow iff implies impliedby hookrightarrow vartriangle
Longleftrightarrow longleftrightarrow xrightarrow xleftarrow
""".split())
for mm in MATHRE.finditer(nocom):
    for g in re.finditer(r"\\([A-Za-z]+)", mm.group(0)):
        name = g.group(1)
        if name not in KNOWN:
            ln = nocom.count("\n", 0, mm.start()) + 1
            fails.append(f"glued or unknown LaTeX macro \\{name} in the math, line {ln}: {mm.group(0)[:80]}")

# ---------------------------------------------------------------- report
print(f"notes: {len(defs)} definitions, {len(set(uses))} distinct markers used")
if fails:
    lim = None if "--all" in sys.argv or "--wide" in sys.argv else 60
    for f in fails[:lim]:
        print("FAIL:", f)
    print(f"{len(fails)} failures")
    sys.exit(1)
print("PASS")
