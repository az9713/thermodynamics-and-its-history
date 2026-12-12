"""Assemble ch09/chapter09.md from the 10 section drafts (ep91.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch09/assemble.py [--force] [--to FILE] [--no-edits]

Adapted from code/ch08/assemble.py. Order: chapter head (ep91.md up to "## 9.1": Years, Places, Persons, the question,
results from outside, results proved, Units), sections 9.1 to 9.10, the hand-written end matter (Notation of the
chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could not
see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and chapters 1 to 8 are read only.
The comment that ep91.md carries before its first heading (the remark on the end of chapter 8) is dropped by step 0
below, like the leading comment of every draft.
The hand-written end matter is kept from the existing chapter09.md between the two END MATTER markers.
Without --force the script never overwrites chapter09.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
With --no-edits it builds the raw join of the drafts (for the scan of working names; use with --to).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch09" / "chapter09.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 11)]
EP = {k: (ROOT / "ch09" / f"ep9{k}.md").read_text(encoding="utf-8") for k in KEYS}
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in section k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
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


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in KEYS:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["1"].startswith("## Chapter 9. Dalton: gases, vapours and the weights of atoms")
sub("1", "## Chapter 9. Dalton: gases, vapours and the weights of atoms", "# Chapter 9. Dalton: gases, vapours and the weights of atoms")

# ---------------------------------------------------------------- 1. edits
RENAMED_TAGS = {}
CNT_COLON, CNT_REST = 20, 11   # notes: a code reference after a colon or an opening bracket, and the other forms
# the numbers that each section uses (the head table of results); the blocks that the frame fixed are wider
RANGES = [("(9.30) to (9.49)", "(9.30) to (9.41)"), ("(9.60) to (9.99)", "(9.60) to (9.90)"),
          ("(9.120) to (9.169)", "(9.120) to (9.141)"), ("(9.190) to (9.219)", "(9.190) to (9.201)"),
          ("(9.230) to (9.269)", "(9.230) to (9.250)"), ("(9.290) to (9.329)", "(9.290) to (9.303)"),
          ("(9.340) to (9.359)", "(9.340) to (9.344)"), ("(9.370) to (9.409)", "(9.370) to (9.376)"),
          ("(9.420) to (9.439)", "(9.420) to (9.424)")]


def apply_edits():
    # EDITS-BEGIN
    # --- 1. working words of the drafts: "episode" is "section", "script" is "code of the chapter"
    gsub(r"\ban episode\b", "a section", n=1)
    gsub(r"\bepisodes\b", "sections", n=2)
    gsub(r"\bepisode\b", "section", n=44)
    gsub(r"\bEpisode\b", "Section", n=3)
    gsub(r"read for the earlier reading of the chapter and not re-opened for this section",
         "read earlier in the chapter and not opened again for this section", n=1)
    gsub(r"re-opened", "opened again", n=5)
    gsub(r"computed by a saved script ", "computed by saved code ", n=2)
    gsub(r"the arithmetic of the script and not from", "the arithmetic of the code of the chapter and not from", n=1)
    gsub(r"\bThe script\b", "The code", n=4)
    gsub(r"\bthe script\b", "the code", n=1)
    # a backticked name of a code file in a note becomes a code comment (the form of chapter 8)
    code_pat = (r"`(code/ch09/\w+\.py)`((?: §\d+(?: \(the SymPy identity\))?(?:(?:, | and )§\d+)*)?)")
    gsub(r"(?<=[.)] )" + code_pat, lambda m: "Computed by the code of the chapter <!-- code: " + m.group(1) + m.group(2) + " -->", n=2)
    gsub(r"(?:(?<=: )|(?<=\())" + code_pat, lambda m: "computed by the code of the chapter <!-- code: " + m.group(1) + m.group(2) + " -->", n=CNT_COLON)
    gsub(code_pat, lambda m: "the code of the chapter <!-- code: " + m.group(1) + m.group(2) + " -->", n=CNT_REST)
    # --- 2. numbers in parentheses that read as numbers of chapters 1 and 4
    sub("1", "on diffusion (1.67 and 1.66) and on absorption", "on diffusion (the values 1.67 and 1.66) and on absorption")
    gsub(re.escape("of oxygenous gas (1.127) and 79 of azotic gas (.966), whose"), "of oxygenous gas, 1.127, and 79 of azotic gas, .966, whose", n=1)
    gsub(re.escape("with its own half unit (4.865 to 4.875) meets"), "with its own half unit, 4.865 to 4.875, meets", n=1)
    # --- 3. a typo of a dollar sign (section 9.8)
    sub("8", r"$\mathcal P_{\text{hydrogen}}=1 (the unit, with no half unit)", r"$\mathcal P_{\text{hydrogen}}=1$ (the unit, with no half unit)")
    # --- 4. the head
    sub("1", "(the person of join 0; the ties of", "(the person whom chapter 8 hands on; the ties of")
    sub("1", "(the sheet of chapter 6 section 10)", "(chapter 6)")
    # rows of the results table: the numbers that the sections use
    for old, new in RANGES:
        sub("1", "| " + old + " |", "| " + new + " |", n=2)   # the results table of the head and the table of N5
    sub("1", "the zero 1547 and 1573.4 and the data bound 1563 to 1584;",
        "the zero 1547 and 1573.4 and the data bound 1555.4 to 1591.6 from all five printed inputs;")
    sub("1", "Thomson's tables of 1804, 1807 and 1810 (all sums equal);",
        "Thomson's tables of 1804, 1807 and 1810 (of the 13 sums of 1804, 12 equal as drawn and 13 of 13 equal with nitrous oxide as 2 azote + oxygen; the four sums of 1810 equal);")
    # values that conflict: the zero of heat
    sub("1", "The data bound of the exact value is 1563 to 1584 <!-- code: code/ch09/units.py §4 -->: the printed 1547 lies **outside** it.",
        "The data bound of the exact value, from the half units of all five printed inputs (1000, 1321, 4, 55 and 212), is 1555.4 to 1591.6 <!-- code: code/ch09/ep94_numbers.py §3 -->: the printed 1547 lies **outside** it, 8.4 below its lower end.")
    # notation
    sub("1", "so $\\mathcal H \\propto V^{1/3}$ (9.4).", "so $\\mathcal H \\propto V^{1/3}$ (§9.4).")
    sub("1", "the letters $\\ell$, $\\nu$ and $\\varrho$ are used in chapters 1 to 6 and are not used here.",
        "the letters $\\nu$ and $\\varrho$ are used in chapters 1 to 6 and are not used here; $\\ell$ is used in chapters 1 to 6 and only in §9.6 here (N6).")
    # uncertainty: the first column names a section by its pointer, not by an equation number
    n_rows = len(re.findall(r"^\| [A-Za-z0-9][^|\n]*? \(9\.\d+\) \| ", EP["1"], flags=re.M))
    assert n_rows == 10, n_rows
    EP["1"] = re.sub(r"^(\| [A-Za-z0-9][^|\n]*?) \((9\.\d+)\) \| ", lambda m: m.group(1) + " (§" + m.group(2) + ") | ", EP["1"], flags=re.M)
    sub("1", "| 1321 and 4 (1/2 each); 55 (1/2) | (d) | 1324 to 1326 for the sum; the zero of the exact ratio 1563 to 1584; 1547 outside <!-- code: code/ch09/units.py §4 --> |",
        "| 1000, 1321 and 4 (1/2 each); 55 and 212 (1/2 each) | (d) on all five inputs | 1324 to 1326 for the sum 1321 + 4; the zero of the exact ratio 1555.4 to 1591.6 (1563 to 1584 if only 1321, 4 and 55 are varied); 1547 outside, 8.4 below the lower end <!-- code: code/ch09/ep94_numbers.py §3 --> |")
    sub("1", "| 44.05, 63.30, 29.50 (0.005) | (d) | 44.05 ± 0.005: the 1805 value 43.30 lies outside <!-- code: code/ch09/units.py §7 --> |",
        "| Davy's 44.05, 63.30 and 29.50 (0.005 each); the weights azot 4.2 and oxygen 5.5 of 1805 (0.05 each); the compositions are assumptions | (d) on the printed weights, at the two corners that the monotone function allows | share of nitrous gas 42.78 to 43.81, of nitrous oxide 59.93 to 60.93, of nitric acid 27.21 to 28.05; Davy's three numbers lie outside, by 0.23, 2.36 and 1.44 <!-- code: code/ch09/ep97_numbers.py §H --> |\n"
        "| Residual of a sum of weights (§9.8) | the weights of the parts (1/2 for a whole number, 0.05 for one decimal) and the printed weight of the compound | (d) on every part and on the weight | nitrous oxide of Thomson: 2 azote + oxygen gives 16.5 with the bound 1.1; as drawn (azote + 2 oxygen) 18.0, which is 1.5 above 16.5, with the bound 0.65: zero lies outside <!-- code: code/ch09/ep98_numbers.py §B --> |\n"
        "| Ratio of the weights of 1808 to 1805 (§9.9) | the weight of 1805 (0.05) and the weight of 1808 (0.5); hydrogen, the unit of both tables, is left out | (d) on both numbers | oxygen 1.171 to 1.376; for 16 entries the bound lies above 1 and for sulphur below 1 <!-- code: code/ch09/ep99_numbers.py §4 --> |\n"
        "| Share of oxygen in soda and potash (§9.9) | 7 and 28; 7 and 42 (0.5 each) | (d) on both numbers | soda 22.81 to 27.27 per cent; potash 15.29 to 18.07; the printed 25 and 16.7 lie inside <!-- code: code/ch09/ep99_numbers.py §6 --> |")
    sub("1", "| 21.2 and 7.8 (0.05) | (d) | 0.2672 to 0.2707; 21/100 lies outside <!-- code: code/ch09/units.py §2 --> |",
        "| 21.2 and 7.8 (0.05 each) | (d) on both inputs | 0.2672 to 0.2707; 21/100 lies outside. For 1805 the inputs 23.36 and 6.18 (0.005 each) give 0.2090 to 0.2094 <!-- code: code/ch09/ep92_numbers.py §E --> |")
    # --- 5. section 9.9: the nitrous oxide of Thomson's table and the figure 26 of the plate
    sub("9", "and the number of simple atoms equals the heading in 17 of 17 <!-- code: code/ch09/ep99_numbers.py §1 -->.",
        "and the number of simple atoms equals the heading in 17 of 17 <!-- code: code/ch09/ep99_numbers.py §1 -->. Figure 26, nitrous oxide, is 2 azote + 1 oxygen, which is the reading under which 13 of the 13 sums of Thomson's table of 1804 equal their printed weights (§9.8); as that table draws the symbol, 12 of 13 equal.")
    # EDITS-END


if not NOEDITS:
    apply_edits()

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = [l for l in e1.split("\n") if l.startswith("## 9.1 ")]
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


parts_joined = re.sub(r"\*\*\((9\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(9\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(9\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^90-n], then sections [^9k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
for k in KEYS:
    src = (ROOT / "ch09" / f"ep9{k}.md").read_text(encoding="utf-8")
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

