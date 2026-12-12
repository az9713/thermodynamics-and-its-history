"""Assemble ch12/chapter12.md from the 9 section drafts (ep121.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch12/assemble.py [--force] [--to FILE] [--no-edits]

Adapted from code/ch10/assemble.py. Order: chapter head (ep121.md up to "## 12.1": Years, Places, Persons, the question,
results from outside, results proved, Units), sections 12.1 to 12.9, the hand-written end matter (Notation of the
chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could not
see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and the other chapters are read only.
The comments that each draft carries before its first heading (the code remarks and the decisions of the writers) are
dropped by step 0 below.
The hand-written end matter is kept from the existing chapter12.md between the two END MATTER markers.
Without --force the script never overwrites chapter12.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
With --no-edits it builds the raw join of the drafts (for the scan of working names; use with --to).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch12" / "chapter12.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch12" / f"ep12{k}.md").read_text(encoding="utf-8") for k in KEYS}
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in section k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def span(k, start, end, new):
    """Replace the text of section k from `start` to the first `end` after it (both included) by `new`."""
    assert EP[k].count(start) == 1, (k, start[:60])
    i = EP[k].index(start)
    j = EP[k].index(end, i) + len(end)
    EP[k] = EP[k][:i] + new + EP[k][j:]
    LOG.append(k)


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in section k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])
    LOG.append(k)


def rnote(k, nid, text):
    """Replace the whole note [^nid] of section k."""
    pat = re.compile(r"^\[\^" + re.escape(nid) + r"\]:.*$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: "[^" + nid + "]: " + text, EP[k])
    LOG.append(k)


def rsub(k, pat, rep, n=1, flags=0):
    """Regex replacement in section k with an asserted count; `rep` is a plain string (no group references)."""
    EP[k], c = re.subn(pat, lambda m: rep, EP[k], flags=flags)
    assert c == n, (k, pat[:60], c, n)
    LOG.append(k)


def gsub(pat, rep, k=None, n=None, flags=0):
    """Regex replacement in one section (k) or in all; n = expected total number of replacements."""
    tot = 0
    for kk in ([k] if k else KEYS):
        EP[kk], c = re.subn(pat, rep, EP[kk], flags=flags)
        tot += c
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


QUOTE = re.compile(r'"[^"\n]*"')


def usub(pat, rep, k=None, n=None, flags=0):
    """Regex replacement outside straight quotation marks (a quotation of a source is never changed).
    `rep` is a string with group references or a function; n = expected total number of replacements."""
    tot = 0
    for kk in ([k] if k else KEYS):
        out = []
        for line in EP[kk].split("\n"):
            segs, last = [], 0
            for m in QUOTE.finditer(line):
                segs.append((line[last:m.start()], True))
                segs.append((m.group(0), False))
                last = m.end()
            segs.append((line[last:], True))
            new = ""
            for text, free in segs:
                if free:
                    text, c = re.subn(pat, rep, text, flags=flags)
                    tot += c
                new += text
            out.append(new)
        EP[kk] = "\n".join(out)
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in KEYS:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["1"].startswith("## Chapter 12. Dulong and Petit: the heat of atoms")
sub("1", "## Chapter 12. Dulong and Petit: the heat of atoms", "# Chapter 12. Dulong and Petit: the heat of atoms")


def apply_edits():
    # EDITS-BEGIN
    # --- 1. the head: working names and ids (the head is the text that moves, in part, to the notation)
    sub("1", "(Plate IV: hydrogen 1, oxygen 7: 9:L-T9-9) and his use of the word \"atom\" (9:L-T9-11).",
        "(Plate IV: hydrogen 1, oxygen 7) and his use of the word \"atom\".")
    sub("1", "(May 1814: 10:L-R10-14), and Berzelius's arrival in Paris on Monday 24 August 1818 (the sheet BZ10).",
        "(May 1814), and Berzelius's arrival in Paris on Monday 24 August 1818.")
    sub("1", "quotes \"MM. Petit et Dulong\" (10:L-R10-34 and 10:L-R10-35).", "quotes \"MM. Petit et Dulong\".")
    sub("1", "(the list of chapters puts the later history at chapters 28 and 38)", "(the later history is told in chapters 28 and 38)")
    sub("1", "**From chapter 11 (join 0; proved there).**", "**From chapter 11 (the link with this chapter; proved there).**")
    sub("1", "(the memoir's 1.366, 1.301, ...)", "(the memoir's 1.366 for air, 1.301 for hydrogen, and so on)")
    sub("1", "The first list was $c_p$", "The symbols considered first were $c_p$")
    # --- 2. the section texts: saved code, flags defined once (12.1), no working name
    sub("1", "A flag H, U or D is the flag of the head of the script: H means", "A flag H, U or D has this meaning: H means")
    sub("1", "is asserted by script <!-- code: code/ch12/ep121_numbers.py §E -->", "is checked by saved code <!-- code: code/ch12/ep121_numbers.py §E -->")
    sub("1", "The intervals are computed by script <!-- code: code/ch12/ep121_numbers.py §A -->", "The intervals are computed by saved code <!-- code: code/ch12/ep121_numbers.py §A -->")
    sub("2", "A flag H, U or D has the meaning given in 12.1: H means that the print lies within the half-unit of its own last digit of the computed value, "
        "U that it lies outside that but within one unit, D that it lies inside the bound of the computed value found from the half-unit of every printed input. "
        "A print with none of the three flags is a real difference. A computed value has a code tag.",
        "A flag H, U or D has the meaning given in 12.1 and in N4. A computed value has a code tag.")
    sub("2", "$F'''(\\theta)/a^{\\theta}$, ... are each a constant.", "$F'''(\\theta)/a^{\\theta}$ and the quotients of the derivatives of higher order by $a^{\\theta}$ are each a constant.")
    sub("4", "The codes of the numbers are in `code/ch12/ep124_numbers.py`. In the bounds below, every printed input varies over its half-unit, over all corners of the box, as in Part 1 of the book. "
        "A range over a premise is called a sensitivity. The flags are: H, the print lies inside the half-unit of its own last digit; U, inside one unit but outside the half-unit; D, inside the data bound; no flag, a real difference.",
        "The numbers are computed by saved code <!-- code: code/ch12/ep124_numbers.py -->. The bounds, the half-units, the sensitivities and the flags H, U and D are those of 12.1 and of N4.")
    sub("5", "The codes of the numbers are in `code/ch12/ep125_numbers.py`. In every bound below, each printed input varies over the half-unit of its last digit, over all corners of the box of the inputs, as in Part 1 of the book. "
        "A range over a premise is called a sensitivity. The flags are: H, the print lies inside the half-unit of its own last digit; U, inside one unit but outside the half-unit; D, inside the data bound; no flag, a real difference.",
        "The numbers are computed by saved code <!-- code: code/ch12/ep125_numbers.py -->. The bounds, the half-units, the sensitivities and the flags H, U and D are those of 12.1 and of N4.")
    sub("6", "The codes of the numbers are in `code/ch12/ep126_numbers.py`. The bounds, the half-units, the sensitivities and the flags H, U and D are those of 12.5.",
        "The numbers are computed by saved code <!-- code: code/ch12/ep126_numbers.py -->. The bounds, the half-units, the sensitivities and the flags H, U and D are those of 12.1 and of N4.")
    gsub(r"`(code/ch12/\w+\.py)`((?: §\w+(?: (?:to|and) §\w+)?)?)", lambda m: "the code of the chapter <!-- code: " + m.group(1) + m.group(2) + " -->", n=3)
    sub("4", "; IMG; 10:L-R10-34)", "; IMG)")
    sub("1", "Biot's account of the plan of the authors", "Biot's account of the intention of the authors")
    sub("2", "The first reading of p. 255 from the machine text differs from the page image in three cells", "The machine text of p. 255 differs from the page image in three cells")
    sub("2", "A first reading from the machine text gave 4 and 1.1679 and 1.1598 for the last two pairs.", "The machine text gave 4 and 1.1679 and 1.1598 for the last two pairs.")
    sub("6", "the book keeps the first reading.", "the book keeps the first of the two readings.")
    sub("6", "The second reading makes the sentence consistent", "The second of the two readings makes the sentence consistent")
    sub("6", "and on the second reading the illness then lasted", "and on the second of the two readings the illness then lasted")
    sub("7", "The first reading is used because the page prints no decimal. The flag differs between the two readings", "The first of the two readings is used because the page prints no decimal. The flag differs between the two readings")
    # --- 3. the word "episode" is "section"
    gsub(r"\bepisodes\b", "sections")
    gsub(r"\bepisode\b", "section")
    gsub(r"\bEpisode\b", "Section")
    # --- 4. decimals in parentheses are not citations of a chapter; a number that is not anchored is repointed
    sub("1", "atmospheres (2.14)", "atmospheres (for example 2.14)")
    sub("1", "The print of 1816 at 250 (5.83) lies", "The print of 1816 at 250 (value 5.83) lies")
    sub("2", "increments of 20 only (1.165).", "increments of 20 only (the factor 1.165).")
    sub("2", "$(1.00375)^2$", "$1.00375^{2}$")
    sub("2", "hydrogen (1.301), carbonic acid (1.431) and olefiant gas (1.415)", "hydrogen (ratio 1.301), carbonic acid (ratio 1.431) and olefiant gas (ratio 1.415)")
    sub("2", "(1.02 and 1.82)", "(values 1.02 and 1.82)")
    sub("4", "(12.4843)", "(value 12.4843)")
    sub("8", "(1.7 standard errors), and -0.077 with a standard error of 0.079 (1.0) with 18.827", "(1.7 standard errors), and -0.077 with a standard error of 0.079 (1.0 standard errors) with 18.827")
    sub("9", "$2k\\delta/3$ (12.442)", "$2k\\delta/3$ (from (12.441))")
    sub("9", "\\ln(1.165)/20", "\\ln 1.165/20")
    for old, new in [("(12.1) to (12.29)", "(12.1) to (12.15)"), ("(12.40) to (12.84)", "(12.40) to (12.60)"), ("(12.130) to (12.164)", "(12.130) to (12.141)"),
                     ("(12.180) to (12.224)", "(12.180) to (12.196)"), ("(12.240) to (12.284)", "(12.240) to (12.251)"), ("(12.300) to (12.354)", "(12.300) to (12.313)"),
                     ("(12.370) to (12.414)", "(12.370) to (12.382)"), ("(12.430) to (12.444)", "(12.430) to (12.445)")]:
        gsub(re.escape("| " + old + " |"), "| " + new + " |", k="1")
    # --- 5. duplicates turned into pointers (the first full statement stays in the earlier section)
    sub("3", "The report of Monday 2 March 1818 prints them in the order \"M. Petit, professeur à l'École polytechnique, et M. Dulong, professeur à l'École royale d'Alfort\"; the head of the memoir",
        "The report of Monday 2 March 1818, which 12.1 quotes, prints them in the order Petit, Dulong; the head of the memoir")
    sub("4", "He had lost an eye and two fingers of the right hand \"au service de la science\", at a date that the speech does not give (p. 583, IMG).[^124-2]",
        "The speech also names an injury of the eye and of the right hand \"au service de la science\", at a date that it does not give (p. 583, IMG; 12.436 reads the sentence).[^124-2]")
    sub("6", "says that Dulong lectured for Thénard from \"ett halft exemplar af tabellerna, som jag skänkt honom\" (\"half a copy of the tables that I had given him\"; RB p. 181, IMG; 12.4).",
        "(quoted in 12.4) says that Dulong lectured for Thénard from half a copy of \"the tables\" that Berzelius had given him (RB p. 181, IMG).")
    sub("6", "Thomson's *Annals of Philosophy* gives the first print of the law by a person other than the authors that this book found.[^126-2]",
        "Thomson's *Annals of Philosophy*, named in 12.5, prints the notice that this section reads.[^126-2]")
    sub("6", "The memoir says that \"l'indétermination ... ne porte au plus que sur deux ou trois nombres qui ont entre eux les rapports les plus simples\" (p. 404) and that, among hypotheses equally probable, the authors decided \"en faveur de celle qui établissait la relation la plus simple entre les élémens que nous comparions\" (p. 405; both read in 12.5).",
        "The memoir says (the two sentences of pp. 404 and 405, read in 12.5) that the indetermination of the weights bears on two or three numbers with the simplest ratios, and that the authors chose, among hypotheses equally probable, the one with the simplest relation.")
    span("6", "Petit was admitted to the École polytechnique \"le premier de toute la promotion\"", "whose friend he already was\").",
         "The studies, the chair of 1815, the membership of the Société philomathique on 21 February 1818 and the marriage of November 1814 are told in 12.3 with Biot's words (pp. 327 to 328 and 334, IMG); "
         "Biot adds that Petit became doctor of sciences in 1811 (p. 328, IMG).")
    sub("6", "Biot writes of \"la communauté de travail qui s'était établie entre lui et M. Dulong\" (pp. 334 to 335, IMG; \"the community of work that had been established between him and M. Dulong\").",
        "Biot's sentence on the community of work between the two (pp. 334 to 335, IMG) is quoted in 12.1.")
    # --- 6. Euler's number is the upright \mathrm{e}; the italic e is the force of a vapour (N1)
    gsub(r"(?<![A-Za-z\\])e\^\{", lambda m: "\\mathrm{e}^{", k="2", n=6)
    gsub(r"(?<![A-Za-z\\])e\^\{", lambda m: "\\mathrm{e}^{", k="9", n=2)
    # --- 7. values and pages corrected on the page image
    sub("1", "products 3.9812 against 1.04218", "products 3.9813 against 1.04218")
    sub("7", "sitting of Monday 23 July 1838, p. 128 or 129 (OCR; \"tous les membres", "sitting of Monday 23 July 1838, p. 129 (IMG; \"tous les membres")
    # --- 8. one letter, one meaning: the rate k of an exponential law is gamma (k is the ratio of the specific heats, N2);
    #        the number of vibrations is nu (n is not used in 12.7); the reduced mass of the paddle is M_red (mu is N2)
    _MATH = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)
    _K = re.compile(r"(?<![A-Za-z\\_])k(?![A-Za-z_])|(?<![A-Za-z\\_])k(?=x)")
    for _k, _n in (("2", 5), ("9", 9)):
        _cnt = []
        EP[_k] = _MATH.sub(lambda m: _K.sub(lambda mm: (_cnt.append(1), "\\gamma")[1], m.group(0)), EP[_k])
        assert len(_cnt) == {"2": 6, "9": 16}[_k], ("k to gamma", _k, len(_cnt))
        LOG.append(_k)
    sub("2", "$p/2^{\\gamma}$", "$p/2^{j}$")      # an integer exponent of the ladder of pressures, not the rate
    _i = EP["7"].index('"Soient $n$')
    _j = EP["7"].index("(p. 149, note (1), IMG)", _i)
    _mid, _rest = EP["7"][_i:_j], EP["7"][:_i] + "\x00" + EP["7"][_j:]
    _cn = []
    _rest = _MATH.sub(lambda m: re.sub(r"(?<![A-Za-z\\_])n(?![A-Za-z])", lambda mm: (_cn.append(1), "\\nu")[1], m.group(0)), _rest)
    assert len(_cn) == 15, ("n to nu", len(_cn))
    EP["7"] = _rest.replace("\x00", _mid)
    LOG.append("7")
    sub("3", "\\tfrac12\\mu(u-x)^2$ with $\\mu = MP/(M+P)$", "\\tfrac12 M_{\\rm red}(u-x)^2$ with $M_{\\rm red} = MP/(M+P)$")
    sub("3", "is $\\mu(u-x)^2$.", "is $M_{\\rm red}(u-x)^2$.")
    # --- 9. a section is cited as a section; (12.1) to (12.9) are the equations of 12.1
    sub("1", "law of cooling in vacuum (12.2), the passage from the specific heat of a body to the heat of a particle (12.5), the relation between pitch, speed and $k$ in the pipe and the heat of a sudden compression (12.7)",
        "law of cooling in vacuum (\u00a712.2), the passage from the specific heat of a body to the heat of a particle (\u00a712.5), the relation between pitch, speed and $k$ in the pipe and the heat of a sudden compression (\u00a712.7)")
    sub("1", "presented the memoir on specific heats (12.5), which Biot", "presented the memoir on specific heats (\u00a712.5), which Biot")
    sub("2", "Dulong 33 y 1 m 4 d old on 16 March 1818 (12.1)", "Dulong 33 y 1 m 4 d old on 16 March 1818 (\u00a712.1)")
    sub("3", "present on Monday 12 April 1819 (12.5), and 695 days", "present on Monday 12 April 1819 (\u00a712.5), and 695 days")
    sub("6", "that the letter of 1 March 1819 also holds (12.4)", "that the letter of 1 March 1819 also holds (\u00a712.4)")
    sub("6", "Laroche and B\u00e9rard (12.5). (2) It says", "Laroche and B\u00e9rard (\u00a712.5). (2) It says")
    sub("9", "memoir on gases (12.7)", "memoir on gases (\u00a712.7)")
    sub("9", "after the death of Petit (12.6)", "after the death of Petit (\u00a712.6)")
    sub("9", "Girard et moi\" (12.8)", "Girard et moi\" (\u00a712.8)")
    sub("9", "Monday 27 January 1823 (12.7), is 56 days", "Monday 27 January 1823 (\u00a712.7), is 56 days")
    sub("9", "(12.5, 12.6)", "(\u00a712.5, \u00a712.6)")
    sub("9", "(12.1 to 12.8)", "(\u00a712.1 to \u00a712.8)")
    sub("9", "table of 13 bodies (12.5), is for chapters", "table of 13 bodies (\u00a712.5), is for chapters")
    sub("2", "pp. 322 to 324 (12.1). ", "pp. 322 to 324 (\u00a712.1). ")
    sub("2", "end at Monday 23 February (12.1). ", "end at Monday 23 February (\u00a712.1). ")
    sub("2", "the note of p. 113 (12.1). ", "the note of p. 113 (\u00a712.1). ")
    sub("7", "2 and 16 March 1818 (12.3), 27 January", "2 and 16 March 1818 (12.12), 27 January")
    # EDITS-END


if not NOEDITS:
    apply_edits()

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = [l for l in e1.split("\n") if l.startswith("## 12.1 ")]
assert len(SPLIT) == 1
SPLIT = SPLIT[0]
assert e1.count(SPLIT) == 1
head, rest = e1.split(SPLIT, 1)
EP["1"] = SPLIT + rest


def hsec(text, title):
    """Text of the head section '### title' up to the next '### ' heading (or the end of the text)."""
    assert text.count("### " + title) == 1, title
    t = text.split("### " + title, 1)[1]
    t = re.split(r"\n### ", t, maxsplit=1)[0]
    return t.strip("\n")


def split_notes(text):
    body, notes, cur = [], [], None
    for line in text.splitlines():
        if re.match(r"\[\^[^\]]+\]:", line):
            cur = [line]
            notes.append(cur)
            continue
        if cur is not None and line.startswith("    "):
            cur.append(line)
            continue
        cur = None
        body.append(line)
    return "\n".join(body), ["\n".join(n) for n in notes]


head_main, head_notes_list = split_notes(head)
T_NOT, T_CON, T_UNC, T_NUM = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each measured finding", "Numbering of the chapter")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_uncert = hsec(head_main, T_UNC)
sec_num = hsec(head_main, T_NUM)
for t in (T_NOT, T_CON, T_UNC, T_NUM):
    s = head_main.index("### " + t)
    m = re.search(r"\n### ", head_main[s + 4:])
    e = s + 4 + m.start() + 1 if m else len(head_main)
    head_main = head_main[:s] + head_main[e:]
head_main = head_main.rstrip() + "\n"
assert "**Table of symbols.**" in sec_notation
n1_rules, n2_table = sec_notation.split("**Table of symbols.**", 1)
n1_rules = n1_rules.replace("**Rules.**", "").strip("\n")
n2_table = n2_table.strip("\n")

# ---------------------------------------------------------------- 3. concatenate
all_notes = list(head_notes_list)
parts = [re.sub(r"\n{3,}", "\n\n", head_main).strip()]
for k in KEYS:
    body, notes = split_notes(EP[k])
    body = re.sub(r"^<!-- Notes of [^>]*-->\s*$", "", body, flags=re.M)
    body = re.sub(r"^### Notes\s*$", "", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append(body)
    all_notes += notes

ids_def = [re.match(r"\[\^([^\]]+)\]:", n).group(1) for n in all_notes]
assert len(ids_def) == len(set(ids_def)), "a note id is defined twice"

# a bold label opens a numbered claim once: a later bold label with the same number becomes plain text
text_body = "\n\n".join(parts)
seen = set()


def _lab(m):
    n = m.group(1)
    if n in seen:
        return "(" + n + ")"
    seen.add(n)
    return m.group(0)


parts_joined = re.sub(r"\*\*\((12\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(12\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(12\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^120-n], then sections [^12k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch12" / f"ep12{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        t2 = RENAMED_TAGS.get(t, t)
        assert out.count("\\tag{%s}" % t2) == 1, ("tag", t, t2)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)

if TO is not None:
    TO.write_text(out, encoding="utf-8")
    print(f"wrote {TO}: {len(all_notes)} note definitions, {len(LOG)} edits, {n_unbolded} repeated bold labels made plain")
elif FORCE or not OUT.exists():
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; PASS")
else:
    cur = OUT.read_text(encoding="utf-8")
    same = "identical to the file" if cur == out else "differs from the file (links, figures or repairs were added after assembly)"
    print(f"{OUT} exists and was not changed. Assembly in memory: {len(all_notes)} note definitions, "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; {same}; PASS")
