"""Assemble ch11/chapter11.md from the chapter head and the 8 section drafts.
Usage (from ROOT): python -X utf8 code/ch11/assemble.py [--force] [--to FILE] [--no-edits]

Adapted from code/ch12/assemble.py. Order: chapter head (Part 1 of ch11/CH11-FRAME.md: Years, Places, Persons, the
question, results from outside, results proved, Units), sections 11.1 to 11.8 (ch11/ep111.md to ep118.md), the
hand-written end matter (Notation of the chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could not
see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and the other chapters are read only.
The hand-written end matter is kept from the existing chapter11.md between the two END MATTER markers.
Without --force the script never overwrites chapter11.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
With --no-edits it builds the raw join of the drafts (for the scan of working names; use with --to).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch11" / "chapter11.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 9)]
EP = {k: (ROOT / "ch11" / f"ep11{k}.md").read_text(encoding="utf-8") for k in KEYS}
# the chapter head is Part 1 of the frame; it is the first part of section "0" of the build (key "0")
_frame = (ROOT / "ch11" / "CH11-FRAME.md").read_text(encoding="utf-8")
_h0 = _frame.index("# Part 1. Chapter head (book text)")
_h1 = _frame.index("\n---\n\n# Part 2.")
EP["0"] = _frame[_h0:_h1].split("\n", 1)[1].strip("\n") + "\n"
ALLK = ["0"] + KEYS
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in section k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


NF = {}      # section -> the "Not found" and "Not read" sentences that leave the section (they go to the end matter)


def cut(k, start, end, keep=""):
    """Remove the text of section k from `start` to `end` (both included); the removed text is kept in NF[k]."""
    assert EP[k].count(start) == 1, (k, start[:60])
    i = EP[k].index(start)
    j = EP[k].index(end, i) + len(end)
    NF.setdefault(k, []).append(EP[k][i:j].strip())
    left, right = EP[k][:i], EP[k][j:]
    if i == 0 or left.endswith("\n"):
        right = right.lstrip(" ")
    else:
        left = left.rstrip(" ")
    EP[k] = left + keep + right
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
    for kk in ([k] if k else ALLK):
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
    for kk in ([k] if k else ALLK):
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


IDTOK = r"`?11:[LT]-[A-Za-z]*\d+(?:-\d+)?`?"
IDLIST = IDTOK + r"(?:(?:, | to | and |; )" + IDTOK + r")*"
DROPPED_IDS = []


def strip_ids(k):
    """Remove ledger ids and tie ids (11:L-..., 11:T-...) from the body lines of section k. Each removed id goes to the
    first note of its line when that note does not have it; an id on a line with no note marker is dropped (and listed)."""
    lines = EP[k].split("\n")
    add = {}
    for i, line in enumerate(lines):
        if line.startswith("[^"):
            continue
        ids = [x.strip("`") for x in re.findall(IDTOK, line)]
        if not ids:
            continue
        new = line
        for _ in range(4):
            new = re.sub(r"\s*\((?:the )?(?:record,? )?(?:note of )?(?:tie )?" + IDLIST + r"\)", "", new)
            new = re.sub(r"[;,] (?:the |also )?(?:record,? )?(?:note of )?(?:tie )?" + IDLIST, "", new)
        new = re.sub(r"\s?(?:record )?" + IDLIST, "", new)
        new = new.replace(" ;", ";").replace(" ,", ",")
        assert not re.search(r"\(\s*\)", new), (k, new[:200])
        lines[i] = new
        marks = re.findall(r"\[\^([^\]]+)\]", new)
        if marks:
            add.setdefault(marks[0], []).extend(ids)
        else:
            DROPPED_IDS.extend(ids)
    for nid, ids in add.items():
        for j, l in enumerate(lines):
            if l.startswith("[^" + nid + "]:"):
                miss = [x for x in dict.fromkeys(ids) if x not in l]
                if miss:
                    lines[j] = l.rstrip() + " Also " + ", ".join(miss) + "."
                break
        else:
            raise AssertionError(("note not found for ids", k, nid))
    EP[k] = "\n".join(lines)
    LOG.append(k)


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in KEYS:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["0"].startswith("## Chapter 11. Sound and the two specific heats of a gas")
sub("0", "## Chapter 11. Sound and the two specific heats of a gas", "# Chapter 11. Sound and the two specific heats of a gas")


def apply_edits():
    # EDITS-BEGIN
    # --- A. generic wording of the working process (drafts speak of episodes, items, the writer and the script)
    gsub(r"\bepisodes\b", "sections")
    gsub(r"\bEpisodes\b", "Sections")
    gsub(r"\bepisode\b", "section")
    gsub(r"\bEpisode\b", "Section")
    gsub(r"\((items?) \(11\.", "(see (11.")
    gsub(r"\bitems (?=\(11\.)", "results ")
    gsub(r"\bitem (?=\(11\.)", "result ")
    gsub(r"\bThe writer's\b", "This book's")
    gsub(r"\bthe writer's\b", "this book's")
    gsub(r"\bThe writer\b", "This book")
    gsub(r"\bthe writer\b", "this book")
    gsub(r"\bThe script\b", "The saved code")
    gsub(r"\bthe script\b", "the saved code")
    # --- B. generic: the record of the earlier stages is "the record"; no working stage is named
    gsub(r"\(record of the step-6 stage\)", "(the record)")
    gsub(r"\bstep-6 ", "")
    gsub(r"with the page image in this stage\b", "on the page image")
    gsub(r"with the page images in this stage\b", "on the page images")
    gsub(r"\bnot re-read in this stage\b", "not read again")
    gsub(r"\bnot re-read here\b", "not read again")
    gsub(r"\bnot re-read in this session\b", "not read again")
    gsub(r"\bnot re-read\b", "not read again")
    gsub(r"\bdid not re-read\b", "did not read again")
    gsub(r"\bre-read\b", "read again")
    gsub(r" in this stage\b", "")
    gsub(r"\bThis stage did not\b", "This book did not")
    gsub(r"\bthis stage did not\b", "this book did not")
    gsub(r"\bthis stage reproduced\b", "this book reproduced")
    gsub(r"\bthis stage found\b", "this book found")
    gsub(r"\bThis stage found\b", "This book found")
    gsub(r"\bwhich this stage did not read\b", "which this book did not read")
    gsub(r"\bthe checking of this stage gives it\b", "the check of this book gives it")
    gsub(r"\bthe record of this stage does not show\b", "the record does not show")
    gsub(r"\bno record in this stage confirms\b", "no record confirms")
    gsub(r"disagreements of this stage\.", "disagreements.")
    gsub(r" ?\(ledger marks? [^)]*\)", "")
    # --- C. ledger ids and tie ids leave the body (they stay in the notes)
    for _k in ALLK:
        strip_ids(_k)
    # --- D. working words in the body (sections 11.1 to 11.8) and in the head
    sub("1", "that later writers attribute to it", "that later authors attribute to it")
    sub("3", "the explanations that earlier writers gave", "the explanations that earlier authors gave")
    sub("2", "Part 1, the measurement.", "First, the measurement.")
    sub("2", "Part 2, the data.", "Second, the data.")
    sub("2", "Part 3, the inference", "Third, the inference")
    sub("2", "Part 4, the uncertainty", "Fourth, the uncertainty")
    sub("6", "result of step 5°", "result of stage 5°")
    sub("6", "p. 332, step 1°", "p. 332, stage 1°")
    sub("8", "The algebra of this step is checked", "The algebra of this part of the proof is checked")
    sub("4", "The earlier source check of step 6 reports that two of the three values do not reproduce from the printed numbers. "
        "This book found that the second and third reproduce and that the first differs by 0.00033 in its first experiment. "
        "The two checks are not the same check, the earlier flag lines were not re-run here, and the difference between them is not resolved.",
        "This book found that the second and third values reproduce from the printed numbers and that the first differs by 0.00033 in its first experiment. "
        "A check made earlier, by another method, found that two of the three do not reproduce; the difference between the two checks is not resolved.")
    sub("4", "The frame of the book, written before this check, had the flag D for carbonic acid and HD for carbonic oxide. The check gives none",
        "The check gives none")
    sub("4", " The book keeps the check.", "")
    sub("4", "the print gives pressures in metres of mercury and no atmosphere.",
        "the print gives pressures in metres of mercury and no atmosphere. The two pressures are those of the text of p. 136 (\"sous la pression de 0m.7405\" and \"1m.0058\") "
        "and the barometer of the first air experiment of Table 1 (p. 114: 0m.7405); the barometer of the air rows of Table 2 (p. 126) is 0m.7580, "
        "and the table of p. 429 of the *Journal de physique* 89 (§11.6) takes 0.7580 m as its baseline. The ratio 1.3583 is the quotient with 0.7405.[^114-5]")
    note_add("4", "114-5", "Barometer of the comparison: p. 136 (IMG) prints \"sous la pression de 0m.7405\" and \"1m.0058\"; Table 1 (p. 114, IMG) has 0m.7405 for the first air experiment; "
             "Table 2 (p. 126, IMG) has 0m.7580 for the air rows. Type D.")
    cut("4", " Not found: the programme of the Institut", "Reserved: (11.160) to (11.199).")
    sub("5", " (the record in `ch11/img/MANIFEST.md`)", "")
    sub("5", "The brief asks for the first printing. This book did not see one.", "This book did not see the first printing.")
    sub("5", "the first reading is 0.43 point from it and the second is 2.72", "the first of the two measures is 0.43 point from it and the second is 2.72")
    cut("5", " Not found: a first printing of tome 3", "Reserved: (11.217) to (11.259).")
    sub("6", "**The direction of the second reading.**", "**The direction of the second pressure reading.**")
    sub("6", "The second reading is a fall of the pressure and not a rise.",
        "The second pressure reading is a depression of the pressure below $P_0$ and not an excess above it.")
    sub("6", " (source 3, page images viewed by another agent)", "")
    cut("6", " Not found: a print by Clément or Desormes", "Reserved: (11.276) to (11.309).")
    sub("7", "; the frame writes \"Villejuif\"", "")
    sub("7", " Reserved: (11.325) to (11.359).", "")
    gsub(r" ?\(; ledger marks[^)]*\)", "", k="7")
    rsub("7", r" ?G: this sentence of the plan was wrong;.*?writes the sentences as printed\.", "")
    cut("7", " Not found: the minutes of the Bureau of 22 May and 5 June 1822", "269 to 270 of the tome.")
    sub("8", "**(11.375) The frame's 1.3666.**", "**(11.375) Poisson's finite form for the pair of Gay-Lussac and Welter.**")
    sub("8", "The chapter frame gives 1.3666 for the pair of Gay-Lussac and Welter (see (11.364)) under Poisson's finite form. The saved code does not reproduce it. With the roles",
        "Poisson's finite form (see (11.370)) can be applied to the pair of Gay-Lussac and Welter (see (11.364)). With the roles")
    rsub("8", r"; the number 1\.3667 \(1\.36671\) appears only when.*?above 1\.3666\s*(?:<!--.*?-->)?\.", ".", flags=re.S)
    sub("8", " This book does not use 1.3666 and cannot say how the frame computed it.", "")
    rsub("8", r' The chapter frame gives "1 \+ 0\.4254" for this comparison;.*?does not use it\.', "")
    sub("8", "(8) The frame's 1.3666 and 1 + 0.4254. (9) The reading of the exponent", "(8) The reading of the exponent")
    cut("8", " Not found: a print of Gay-Lussac or of Welter that gives the ratio 1,3748", "beyond their first lines.")
    gsub(r"\bstep (?=\d)", "Step ")
    # --- G. the "Not found" and "Not read" sentences of the sections 11.1 to 11.3 go to the end matter
    cut("1", " Not found: a printed value for the heat capacity of the glass", "dried calcium muriate.")
    cut("1", "Not found: the day of any experiment, and the place of the reading", "read by OCR only.")
    cut("2", "Not found: the edition of 1713 and whether it prints 979;", "which were not read.")
    cut("3", " Not found: Poisson 1808 p. 325; whether Laplace read Biot 1802", "the month of Biot 1816.")
    for _k in ALLK:
        EP[_k] = re.sub(r"\n{3,}", "\n\n", EP[_k])
    # --- H. one letter has one meaning in a section (N1 rule 1)
    sub("8", "\\text{(print: 1{,}37244)}", "\\text{(print: 1,37244)}")
    sub("3", "for a pressure law $p=C\\rho^q$", "for a pressure law $p=C\\rho^\\nu$")
    sub("3", "$P'(\\rho_0)=q\\,p_0/\\rho_0$", "$P'(\\rho_0)=\\nu\\,p_0/\\rho_0$")
    sub("3", "$v=v_N\\sqrt q$", "$v=v_N\\sqrt\\nu$")
    sub("3", "then $q=1+\\kappa$", "then $\\nu=1+\\kappa$")
    sub("3", "the exponent $q$ is the ratio", "the exponent $\\nu$ is the ratio")
    gsub(r"(?<![A-Za-z\\])n_(1|f)\b", r"\\nu_\1", k="6")
    sub("8", "$N/(cn)=C_p/C_v$", "$N/(cn)=c_{(p)}/c_{(V)}$")
    sub("8", "$z=f(X-at)+g(X+at)$", "$z=f_1(X-at)+f_2(X+at)$")
    sub("8", "$c_V$ and $c_p=c_V+R$ and $k=c_p/c_V$", "$c_{(V)}$ and $c_{(p)}=c_{(V)}+R$ and $k=c_{(p)}/c_{(V)}$")
    sub("8", "$c_{(p)}=c_{(V)}+R$ and $k=", "$c_{(p)}=c_{(V)}+\\mathcal R$ and $k=")
    gsub(r"\(RT_f\)", r"(R\\,T_f)", k="6", n=1)
    # the flags H, U and D are defined once, in N4; a later section points to N4
    for _k, _pat in (("4", r"A flag after a number is the precision flag of the earlier sections:.*?never a bound\."),
                     ("5", r"A flag after a number is the precision flag of 11\.4: H means.*?never a bound\."),
                     ("6", r"Flags H, U and D are those of 11\.4: H means.*?never a bound\."),
                     ("7", r"A flag after a number is the precision flag of 11\.4: H means.*?never a bound\.")):
        rsub(_k, _pat, "The flags H, U and D and the word sensitivity are those of N4.", flags=re.S)
    sub("3", "The flags are those of the header of the saved code: H inside the half-unit of the last printed digit, U inside one unit, D inside the data bound of the printed inputs; "
        "none of the three means a real difference between the print and its computed value.", "The flags H, U and D are those of N4.")
    sub("3", " (theory report 6.7, item 2)", "")
    sub("6", "(second-hand, from the record, source 3)", "(second-hand)", n=2)
    # a section is written with the sign for a section, never as an equation number
    sub("3", "takes as the target of a fit (11.2).", "takes as the target of a fit (§11.2).")
    sub("3", "Poisson 1823 (11.8) gives the relation", "Poisson 1823 (§11.8) gives the relation")
    sub("4", "the speed of 1738 (11.2), and 11.3 shows", "the speed of 1738 (§11.2), and §11.3 shows")
    sub("4", "Laplace's value of 1823 is 7°.5 (11.3);", "Laplace's value of 1823 is 7°.5 (§11.3);")
    sub("8", "The note of 1822 (11.7) has", "The note of 1822 (§11.7) has")
    sub("0", "first fall; later rise; the two inner pressures", "first fall; the depression below $P_0$ after the cooling; the two inner pressures")
    # --- F. anchors and citations
    sub("4", "(11.153a) Two currents", "**(11.153a)** Two currents")
    sub("4", "(11.153b) The calorimeter left alone", "**(11.153b)** The calorimeter left alone")
    sub("4", "(11.153c) The same formula holds", "**(11.153c)** The same formula holds")
    gsub(r"\((11\.(?:39|89|139|199|259|309|359|419))\)", r"\1", k="0")
    gsub(r"\| \((11\.\d+)\) to (11\.\d+) \|", r"| \1 to \2 |", k="0", n=8)
    # in the head a number (11.1) to (11.8) that stands alone names a section, and a section is written with the sign for a section
    gsub(r"\((11\.5), (11\.8)\)", r"(§\1, §\2)", k="0", n=1)
    gsub(r"\((11\.[1-8])\)(?! to)", r"(§\1)", k="0")
    sub("0", "0.61 against 5.0 degrees (8.197)", "0.61 against 5.0 degrees")
    sub("8", "Poisson's (8.92) are against", "Poisson's 8.92 are against")
    sub("0", "against **340.89** (8.92) <!--", "against **340.89** (a gap of 8.92 m s$^{-1}$) <!--")
    sub("0", "$\\Delta_2$ = 3.611 mm the rise that follows", "$\\Delta_2$ = 3.611 mm the depression below $P_0$ that remains after the cooling")
    sub("0", "The first list had $r$", "The symbols considered first included $r$")
    rsub("0", r"Notes: `\[\^11k-n\]`[^\n]*",
         "Notes: each note of a section carries the number of the section, a hyphen and its own number (the notes of 11.4 are 114-1, 114-2 and so on); "
         "the notes of the chapter head carry 110 in place of the number of a section. They are printed together at the end of the chapter.")
    # --- E. notes: working names out, a type letter in every note
    sub("1", "`ch10/chapter10.md`, section 10.9 (line 1084 of the file):", "Chapter 10, section 10.9, last paragraph:")
    sub("1", "this book did not read again Guareschi", "this book did not read Guareschi again")
    sub("1", " LIVES.md rows of Laplace and Gay-Lussac; `CH11-FRAME.md` result (11.1).", "")
    sub("1", " (a difference of one year, in the ledger note)", " (a difference of one year)")
    sub("1", "The saved code `code/ch11/ep111_numbers.py` holds the tables of those pages.",
        "The saved code <!-- code: code/ch11/ep111_numbers.py --> holds the tables of those pages. Not a claim about the past.")
    sub("2", "Leaf rule found by this writer on the archive leaf numbers:", "Leaf rule found on the archive leaf numbers:")
    sub("2", "the record's PDF index (page + 127) is one less", "an index of page + 127 is one less")
    note_add("2", "112-4", "Not a claim about the past.")
    note_add("3", "113-1", "Type D for the head of the cahier.")
    note_add("3", "113-5", "Not a claim about the past.")
    sub("4", " The earlier record named this note as \"not opened\"; it is opened.", "")
    note_add("4", "114-1", "Type D.")
    note_add("4", "114-2", "Type D.")
    sub("4", "This book did not read again them.", "This book did not read them again. Type R.")
    note_add("4", "114-4", "Type D.")
    sub("5", " (imprint 1830 on its title leaf, per `ch11/img/MANIFEST.md`)", " (imprint 1830 on its title leaf)")
    sub("5", " Ledger rows `11:L-S11-4` and `11:L-S11-8`.", " Also 11:L-S11-4 and 11:L-S11-8.")
    note_add("5", "115-6", "Not a claim about the past.")
    note_add("6", "116-5", "Not a claim about the past.")
    sub("6", "(7) The chapter frame and the record describe the second reading as a rise of the pressure by 3.611 mm; the print has the manometer at a depression of 3.611 mm after the cooling, "
        "so that the pressure in the flask fell from 766.5 to 762.889 mm (see (11.260)). "
        "(8) The chapter frame calls the logarithmic form of (11.265) \"exact\"; the book finds it exact in Model A only, and finds Laplace's form exact in Model B. "
        "(9) The chapter frame gives 1.3666 for the pair of Gay-Lussac and Welter in Poisson's finite form; this book did not reproduce it (see (11.266)).",
        "(7) The second pressure reading is a depression of 3.611 mm below the barometer after the cooling, so that the pressure in the flask fell from 766.5 to 762.889 mm (see (11.260)). "
        "(8) The logarithmic form of (11.265) is exact in Model A only, and Laplace's form is exact in Model B. "
        "(9) Poisson's finite form is applied to the pair of Gay-Lussac and Welter in (11.375) of 11.8.")
    note_add("6", "116-6", "Not a claim about the past.")
    sub("7", "Type D, `11:L-S11-23`, `11:L-S11-24`, `11:L-S11-26`. Leaf rule", "Type D. Leaf rule")
    sub("7", "The rule of the brief did not hold at every page.", "The rule of the first pages did not hold at every page.")
    note_add("7", "117-2", "Type D.")
    note_add("7", "117-4", "Type D.")
    note_add("7", "117-5", "Not a claim about the past.")
    note_add("7", "117-6", "Not a claim about the past.")
    sub("7", "(5) The chapter frame gives \"1/99 not reproducible (the source check finds 1/92 to 1/96)\": this book finds",
        "(5) The reading of 1/99: this book finds")
    sub("7", "(6) The frame says that the plan took \"d'un cent trente-sixième\" for the gap; the print is read and the sentence is as printed (see (11.316)).",
        "(6) The words \"d'un cent trente-sixième\" are the spread of the extreme results of the four experiments and not the gap (see (11.316)).")
    sub("7", "(9) The sources and the toise:", "(9) The toise:")
    sub("8", "The frame's statements that this section did not follow: \"1.3666\" (see (11.375)); \"1 + 0.4254\" (see (11.370)); the frame's \"p. 14\" for relation (7), which is printed on p. 15 (the relation (6) is on p. 14).",
        "Relation (7) of Poisson is printed on p. 15 (the relation (6) is on p. 14). Type D.")
    sub("8", "The saved code `code/ch11/ep118_numbers.py` has 103 checks", "The saved code <!-- code: code/ch11/ep118_numbers.py --> has 103 checks")
    note_add("8", "118-6", "Not a claim about the past.")
    note_add("8", "118-3", "Not a claim about the past.")
    note_add("8", "118-4", "Not a claim about the past.")
    # EDITS-END
    pass


if not NOEDITS:
    apply_edits()

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
head = EP["0"]
EP["0"] = ""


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
head_main = re.sub(r"^<!-- Notes of Part 1 -->\s*$", "", head_main, flags=re.M)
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


parts_joined = re.sub(r"\*\*\((11\.\d+[a-z]?)\)", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\((11\.\d+[a-z]?)\)", text_body)) - len(re.findall(r"\*\*\((11\.\d+[a-z]?)\)", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^110-n], then sections [^11k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {}
for k in KEYS:
    src = (ROOT / "ch11" / f"ep11{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        t2 = RENAMED_TAGS.get(t, t)
        assert out.count("\\tag{%s}" % t2) == 1, ("tag", t, t2)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)
for nid in re.findall(r"^\[\^([^\]]+)\]:", _frame[_h0:_h1], flags=re.M):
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
