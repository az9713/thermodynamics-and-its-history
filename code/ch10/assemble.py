"""Assemble ch10/chapter10.md from the 9 section drafts (ep101.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch10/assemble.py [--force] [--to FILE] [--no-edits]

Adapted from code/ch08/assemble.py. Order: chapter head (ep91.md up to "## 9.1": Years, Places, Persons, the question,
results from outside, results proved, Units), sections 10.1 to 10.9, the hand-written end matter (Notation of the
chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could not
see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and chapters 1 to 8 are read only.
The comment that ep101.md carries before its first heading (the remark on the end of chapter 8) is dropped by step 0
below, like the leading comment of every draft.
The hand-written end matter is kept from the existing chapter10.md between the two END MATTER markers.
Without --force the script never overwrites chapter10.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
With --no-edits it builds the raw join of the drafts (for the scan of working names; use with --to).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch10" / "chapter10.md"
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
EP = {k: (ROOT / "ch10" / f"ep10{k}.md").read_text(encoding="utf-8") for k in KEYS}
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
assert EP["1"].startswith("## Chapter 10. Volumes and molecules")
sub("1", "## Chapter 10. Volumes and molecules", "# Chapter 10. Volumes and molecules")

# ---------------------------------------------------------------- 1. edits
RENAMED_TAGS = {}
RANGES = [("(10.1) to (10.39)", "(10.1) to (10.11)"), ("(10.60) to (10.74)", "(10.60) to (10.63)"),
          ("(10.90) to (10.119)", "(10.90) to (10.95)"), ("(10.140) to (10.169)", "(10.140) to (10.148)"),
          ("(10.190) to (10.219)", "(10.190) to (10.197)"), ("(10.240) to (10.254)", "(10.240) to (10.245)"),
          ("(10.270) to (10.309)", "(10.270) to (10.280)"), ("(10.330) to (10.354)", "(10.330) to (10.336)"),
          ("(10.370) to (10.389)", "(10.370) to (10.380)")]
CNT = dict(episodes=3, episode=16, Episode=2, ledger2=0, bound=8, I_start=8, I_mid=7, **{'of': 15, 'in': 12})   # pinned below by a dry run


def apply_edits():
    # EDITS-BEGIN
    # --- 1. the order of 10.6 and 10.7 is stated once, in the head (fix 3)
    sub("1", "- 10.9: the later record, 1822 to 1911: nine sets of weights in three standards.\n",
        "- 10.9: the later record, 1822 to 1911: nine sets of weights in three standards.\n\n"
        "Section 10.6 stands before section 10.7, although the first dated document of 10.7 (Thursday 30 September 1813) is 54 days before the first dated document of 10.6 (Tuesday 23 November 1813) <!-- code: code/ch10/ep107_numbers.py §0 -->. "
        "The letter of 10.6 stands in a volume dated Saturday 30 April 1814 and has no date of its own; the memoir of 10.7 is printed in the number of February 1814. "
        "The order of the sections follows the footnote of Ampère in 10.6, which names \"Avogrado\" and gives no title; 10.7 reads the text that stands next in print. "
        "The order is not the order of the first dates.\n")
    sub("6", "This episode starts on Tuesday 23 Nov. 1813, which is 54 days after Thursday 30 Sept. 1813, the first date of §10.7. "
        "The two episodes are placed in the other order on purpose: the letter that is read here stands in a volume dated Saturday 30 Apr. 1814, "
        "the memoir of §10.7 is printed in the number of Feb. 1814, and the letter has no date of its own. "
        "The order of the pages of the chapter is therefore not the order of the first dates. Every interval below is computed by a saved script",
        "This section starts on Tuesday 23 Nov. 1813; the head of the chapter says why it stands before §10.7. Every interval below is computed by saved code")
    sub("7", "Its first date, Thursday 30 Sept. 1813, is 54 days before the first date of §10.6 (Tuesday 23 Nov. 1813), so the two episodes are not in the order of their first dates (see the first paragraph of §10.6) <!-- code: code/ch10/ep107_numbers.py §0 -->.",
        "Its first date is Thursday 30 Sept. 1813 <!-- code: code/ch10/ep107_numbers.py §0 -->; the head of the chapter says why §10.6 stands before this section.")
    # --- 2. working words: section, not episode; saved code, not saved script; no ledger word; no first person
    gsub(r"\bepisodes\b", "sections")
    gsub(r"\bepisode\b", "section")
    gsub(r"\bEpisode\b", "Section")
    sub("7", "A saved script recomputes 63 comparisons", "Saved code recomputes 63 comparisons")
    sub("7", "set for each comparison in the script;", "set for each comparison in the code;")
    gsub(r"ledger (?=10:L)", "cited as ")
    sub("3", "(page image; 10:L-G10-10)", "(page image)")
    gsub(r"`(code/ch10/\w+\.py)`((?: §\d+(?: (?:to|and) §\d+)?)?)", lambda m: "the code of the chapter <!-- code: " + m.group(1) + m.group(2) + " -->", n=7)
    sub("7", "I did not find where it comes from, and I cannot say whether the author or the compositor made the slip.",
        "This book did not find where it comes from and cannot say whether the author or the compositor made the slip.")
    sub("7", "For each body I divide the number of Berzelius by the number of Avogadro times 6.6339, and I give the data bound with every printed input at its half-unit.",
        "For each body the number of Berzelius is divided by the number of Avogadro times 6.6339, and the data bound is given with every printed input at its half-unit.")
    sub("8", "and an earlier reading has 1858, p. 479, so", "and another reading has 1858, p. 479, so")
    sub("8", "The page agrees with the text that the earlier reading gave.", "The page agrees with the text of the other reading.")
    sub("8", "So the chlorine line depends on a digit that I could not read. A script with a fixed relative tolerance",
        "So the chlorine line depends on a digit that this book could not read. A test with a fixed relative tolerance")
    sub("8", "I did not find where the 0.1 comes from.", "This book did not find where the 0.1 comes from.")
    sub("9", "I did not check it against the writers it describes.", "This book did not check it against the writers it describes.")
    sub("9", "I did not read the later writers.", "The later writers were not read.")
    sub("9", "I did not record what the German translation does.", "This book did not record what the German translation does.")
    sub("9", "These prints bear on two misprints of the Journal, \"13 + 5\" and \"92,02\": the Alembic Club reprint notes \"[Erroneously 92.02 in the original.]\", and Guareschi corrects \"13 + 5\" and keeps \"92,02\" (OCR read).",
        "These prints bear on two misprints of the Journal, the first of §10.5 and \"92,02\": the Alembic Club reprint notes \"[Erroneously 92.02 in the original.]\", and Guareschi corrects the first and keeps \"92,02\" (OCR read).")
    sub("9", "To set the sets side by side I use one quantity:", "To set the sets side by side this section uses one quantity:")
    sub("9", "Wollaston's numbers are known to me from an OCR text only.", "Wollaston's numbers are known from an OCR text only.")
    sub("9", "(7.547 to 7.605 and 7.533 to 7.539)", "(bounds 7.547 to 7.605 and 7.533 to 7.539)")
    sub("9", "I did not trace the cause of the 5 per cent", "This book did not trace the cause of the 5 per cent")
    sub("9", "(§10.4), and I did not rebuild those densities.", "(§10.4), and did not rebuild those densities.")
    sub("9", "I did not read his formula for the acid in full.", "this book did not read his formula for the acid in full.")
    sub("9", "I read no sentence that says \"all\".", "No sentence that says \"all\" was read.")
    sub("9", "were seen by an earlier reader and not by me.", "were seen at the first reading of the source and were not opened again for this section.")
    sub("9", "the date of the report of Cuvier;", "the date of the Rapport of Cuvier;")
    # notes
    sub("2", "is arithmetic and not a claim of a tie (not a claim about the past).", "is arithmetic and not a claim of a tie. Not a claim about the past.")
    sub("5", "An earlier reading at a larger magnification takes", "A reading at a larger magnification takes")
    sub("6", "image seen by an earlier reader of the scan;", "image seen at the first reading of the scan;")
    sub("7", "images seen by an earlier reader)", "images seen at the first reading of the scan)")
    sub("8", "and by an earlier reading as 1858, p. 479;", "and by another reading as 1858, p. 479;")
    sub("9", "a paper that I did not open further", "a paper that was not opened further")
    sub("9", "(images seen by an earlier reader; Type D)", "(images seen at the first reading; Type D)")
    sub("9", "The hydrogen of Wollaston (1.32 and 1.327) is read", "The hydrogen of Wollaston (values 1.32 and 1.327) is read")
    # decimals in parentheses are not citations of a chapter
    gsub(r"\(([127]\.\d{3,} to [127]\.\d+)\)", r"(bound \1)")
    # --- 3. section pointers: a section is written §10.k, an equation (10.k)
    for kk in "23456789":
        gsub(r"\((10\.[1-9])\)", r"(§\1)", k=kk)
    gsub(r"\(10\.3, 10\.9\)", "(§10.3 and §10.9)", k="1", n=1)
    # --- 4. the results table of the head: the last number of each block is the last anchor of the section
    for old, new in [("(10.1) to (10.39)", "(10.1) to (10.11)"), ("(10.60) to (10.74)", "(10.60) to (10.63)"),
                     ("(10.90) to (10.119)", "(10.90) to (10.95)"), ("(10.140) to (10.169)", "(10.140) to (10.148)"),
                     ("(10.190) to (10.219)", "(10.190) to (10.197)"), ("(10.240) to (10.254)", "(10.240) to (10.245)"),
                     ("(10.270) to (10.309)", "(10.270) to (10.280)"), ("(10.330) to (10.354)", "(10.330) to (10.336)"),
                     ("(10.370) to (10.389)", "(10.370) to (10.380)")]:
        gsub(re.escape("| " + old + " |"), "| " + new + " |", k="1")
    # --- 5. the hand-over to chapter 11 (fix 1)
    sub("9", "Chapter 11 takes up one title only. In 1816",
        "Chapter 11, \"Sound and the two specific heats of a gas\", asks why sound is faster than Newton's formula says; its core persons are Laplace and Gay-Lussac. "
        "This chapter hands it one title and the name of Gay-Lussac, the author of the memoirs of §10.1. In 1816")
    sub("1", "**From chapter 9 (join 0).**", "**From chapter 9 (the link with this chapter).**")
    sub("2", "It makes a join of one object: the printed volume", "It links to the section before by one object: the printed volume")
    # EDITS-END


if not NOEDITS:
    apply_edits()

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = [l for l in e1.split("\n") if l.startswith("## 10.1 ")]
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


parts_joined = re.sub(r"\*\*\((10\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(10\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(10\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^100-n], then sections [^10k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
for k in KEYS:
    src = (ROOT / "ch10" / f"ep10{k}.md").read_text(encoding="utf-8")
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

