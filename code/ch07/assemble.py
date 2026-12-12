"""Assemble ch07/chapter07.md from the 9 section drafts (ep71.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch07/assemble.py [--force] [--to FILE]

Adapted from code/ch06/assemble.py. Order: chapter head (ep71.md up to "## 7.1": Years, Places, Persons, the
question, results from outside, results proved, Units), sections 7.1 to 7.9, the hand-written end matter
(Notation of the chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict" and "Uncertainty"
are moved into the Notation of the chapter as N1 to N4 (first build only: they are then part of the hand-written
end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the section writers could
not see across sections) is an (old, new) pair below; each asserts its count, so a draft that changes makes the
script stop. The drafts, the frame and chapters 1 to 6 are read only.
The hand-written end matter is kept from the existing chapter07.md between the two END MATTER markers.
Without --force the script never overwrites chapter07.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases). With --to FILE it writes the build to FILE.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch07" / "chapter07.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch07" / f"ep7{k}.md").read_text(encoding="utf-8") for k in KEYS}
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
assert EP["1"].startswith("## Chapter 7. Heat by the pound of ice")
sub("1", "## Chapter 7. Heat by the pound of ice", "# Chapter 7. Heat by the pound of ice")

# ---------------------------------------------------------------- 1. edits
# EDITS-BEGIN
# ======================================================================= the head (ep71)
# ---- places, persons, years
sub("1", r"""the print says no place for the experiments, and the "Arsenal" is the place where chapter 6 puts Lavoisier's work, and a word that p. 472 of his memoir of 1781 does not print);""",
    r"""the print says no place for the experiments; for 24 June 1783 chapter 6 writes "Paris" and notes that "at the Arsenal", which some lists give, has no source on p. 472 of the memoir of 1781);""")
sub("1", r"""died 1827: Fourier prints "5 mai", and the age that he prints fits 5 March; the place of birth is not in a document read)""",
    r"""died 1827: Fourier prints "5 mai" and "dans la 78.me année de son âge", which fit 5 May if the 78th year means 78 completed years and 5 March if it means 77 completed years (§7.9); the place of birth is not in a document read)""")
sub("1", "the years rest on biographical notes whose pages were not re-opened)", "the years rest on biographical notes whose page images this book did not open)")
sub("1", "Ties only or named, with no sheet except rows:", "Ties only or named, with no life of their own in this book:")
sub("1", "as the Histoire for 1785 names them, OCR). No other person is added.[^70-5]", "as the Histoire for 1785 names them, OCR).[^70-5]")
sub("1", """Before the text uses "air vital" or "air éminemment respirable" it checks chapter 5. The symbols""", "The symbols")
# ---- results from outside: chapter 6 and chapter 4 (checked against ch06/chapter06.md and ch04/chapter04.md)
rsub("1", r"- \*\*From chapter 6\*\* \(last paragraph.*?does not prove them again\.\n",
     "- **From chapter 6** (§6.9, last paragraph and note 69-14). The table's unit is a weight; chapter 9 takes the weights of elements and compounds into its subject. "
     "The word \"calorique\" is on Traité pp. 54 to 55, p. 94 and p. 100, and chapter 6 did not weigh it; the Traité's table of simple substances, which has caloric in it, "
     "was not read for chapter 6 (§7.8 reads it). The memoir on heat is dated 18 June 1783 in the print of the memoir (no verb) and in an edition of Laplace's works "
     "(OCR; \"Lu à l'Académie le 18 juin 1783\"). 18 June 1783 was a Wednesday, 6 days before the experiment of 24 June 1783 (§6.3) "
     "<!-- code: code/ch07/units.py §0 -->.[^70-8] The tables of pp. 144 to 148 of the Traité print weights of matter and no quantity of heat. "
     "Chapter 6 also has in §6.3 the experiment of 24 June 1783 with Laplace and the letter of Laplace to De Luc of 28 June 1783, and its list of results from chapter 3 names "
     "Black's letter to Watt of 28 May 1784 (Muirhead 1846, p. 66). Chapter 7 cites these as chapter 6 results and does not prove them again; §7.7 reads the letter of 28 May 1784.\n",
     flags=re.S)
rsub("1", r"- \*\*From chapter 4\.\*\*.*?is proved again\.\n",
     "- **From chapter 4.** Watt to Black, Birmingham, 1 March 1780: Magellan had asked \"about your latent heat\" (Muirhead 1854, vol. 2, p. 116; OCR; a letter that chapter 4 reads). "
     "No result of chapter 4 is proved again.\n", flags=re.S)
# ---- the table of results proved: sections and the blocks of numbers that the sections use
sub("1", "| No. | Result | Status | Episode |", "| No. | Result | Status | Section |")
gsub(r"\| (7\.[1-9]) \|$", r"| §\1 |", k="1", n=9, flags=re.M)
sub("1", "| (7.1) to (7.9) |", "| (7.1) to (7.14) |")
sub("1", "| (7.30) to (7.57) |", "| (7.30) to (7.41) |")
sub("1", "| (7.70) to (7.84) |", "| (7.70) to (7.77) |")
sub("1", "| (7.100) to (7.139) |", "| (7.100) to (7.116) |")
sub("1", "| (7.150) to (7.169) |", "| (7.150) to (7.156) |")
sub("1", "| (7.180) to (7.229) |", "| (7.180) to (7.190) |")
sub("1", "| (7.240) to (7.249) |", "| (7.240) to (7.244) |")
sub("1", "| (7.260) to (7.272) |", "| (7.260) to (7.264) |")
sub("1", "| (7.290) to (7.299) |", "| (7.290) to (7.297) |")
# ---- notation: symbols not used
rsub("1", r"\*\*Symbols not used\.\*\* An earlier outline of this chapter proposed .*?Seven of these clash with earlier chapters and are not used: ",
     "**Symbols not used.** The letters $L$ (the unit of heat), $W$ (weight of ice), $T$ (degrees of the 80-part scale), $m$ (mass), $k$ (capacity), $e$ (effect), $p$ and $q$ (pouces of fixed air) "
     "are not used in this chapter, because each clashes with an earlier chapter: ", flags=re.S)
sub("1", "Only $c$ keeps the meaning of that outline, which is also its meaning in chapter 3.", "The letter $c$ (specific heat) is used, with its meaning in chapter 3.")
# ---- values that conflict
sub("1", r"""against **5 March 1827**, which fits the age: Laplace was 77 y 11 m 10 d on 5 March and 78 y 1 m 12 d on 5 May 1827 <!-- code: code/ch07/units.py §0 -->. The interval 5 March to 5 May is 61 days""",
    r"""against **5 March 1827**. Laplace was 77 y 11 m 10 d on 5 March and 78 y 1 m 12 d on 5 May 1827 <!-- code: code/ch07/units.py §0 -->. The age fits 5 March if "la 78.me année" means that 77 years are complete, and it fits 5 May if it means that 78 years are complete; the page does not say which, and §7.9 shows both readings, (7.293). The interval 5 March to 5 May is 61 days""")
sub("1", """against "1782 to 1784" (the old chapter list; Ostwald 1892's editor).""", """against "1782 to 1784" (Ostwald 1892's editor).""")
sub("1", "was read on the page image in the preparation of this book and was not re-read for this episode.[^70-12]",
    "was read on the page image in the preparation of this book (IMG) and is not opened again in this chapter.[^70-12]")
# ---- uncertainty table: section pointers and the row of the five values
sub("1", """| $H_0$ = 1537.8 and the other four values (7.6) | (a): "d'un quarantième" suffices to bring all five values together; this book computes the case of lime only | $c_{\\rm mix}$ raised by 1/40 gives 1884, lowered 1299: a sensitivity of $H_0$ to $c_{\\rm mix}$. The "quarantième" for the cases 2 to 4 is not testable from the pages read |""",
    """| $H_0$ = 1537.8 and the other four values (§7.6) | (a): the authors write that "une altération peu considérable & tout au plus d'un quarantième" in the specific heats "suffit pour faire coïncider tous nos résultats" (pp. 385 to 386) | in the lime case $c_{\\rm mix}$ raised by 1/40 gives 1884 and lowered gives 1299; $b$ and $c$ both moved by 1/40 give 1238 to 2029; in Kirwan's case $c$ moved by 1/40 gives 490 to 774. With water fixed at 1 the two ranges do not overlap at 1/40 and first meet between 1/25 and 1/20 (§7.6). These are sensitivities of $H_0$ to the specific heats. The cases 2 to 4 are not testable from the pages read |""")
sub("1", "| The mixture rows $g$ (7.4, 7.6) |", "| The mixture rows $g$ (§7.4, §7.6) |")
gsub(r"^(\| (?!\()[^|\n]*?) \((7\.[1-9])\) \|", r"\1 (§\2) |", k="1", n=11, flags=re.M)
# ---- head notes
sub("1", "OCR, page image not seen for this episode; 7:L-I7-11)", "OCR, page image not seen; 7:L-I7-11)")
sub("1", """The word "Arsenal" for the place of the experiment of 24 June 1783 is taken from chapter 6; the memoir of 1781, p. 472, does not print it (type H, as chapter 6 gives it).""",
    """Chapter 6, §6.3 and note 63-8: p. 472 of the memoir of 1781 prints no place for the experiment of 24 June 1783, and "at the Arsenal" has no source (type H).""")
sub("1", "the pages were not re-opened for this episode. Years only", "the page images were not opened. Years only")
# ======================================================================= 7.1
sub("1", """is "read 18 June 1783" in this book's outline of chapter 7, a Wednesday, 6 days before the experiment of 24 June 1783""",
    """is dated 18 June 1783 in the margin of its print, a Wednesday, 6 days before the experiment of 24 June 1783""")
sub("1", """The title page of the volume "année 1777" was not opened for this episode, and this book does not use""",
    """The title page of the volume "année 1777" was not opened, and this book does not use""")
sub("1", "The steps between neighbouring bottles are", "The differences between neighbouring bottles are")
sub("1", "as a means to remove fixed air in steps, and reads", "as a means to remove fixed air in successive amounts, and reads")
rnote("1", "71-1", """Chapter 6, §6.9, last paragraph and note 69-14 (the date 18 June 1783 in the print of the memoir, without a verb, and in an edition of Laplace's works). Laplace, *Oeuvres* X (1894), p. 149, has "Lu à l'Académie le 18 juin 1783" (OCR; type H, an edition of 1894). Mém. Acad. 1780, p. 355, margin "18 Juin 1783." (IMG; 7:L-M7-1; type D). Traité élémentaire de chimie (Paris: Cuchet, 1789), tome 1, pp. 54 to 55, 94 and 100, as chapter 6 reads them (type D). The weekday and the interval are computed by this book. Not a claim about the past: the link of this paragraph to chapters 6 and 7 is the design of this book.""")
sub("1", "OCR; page image not seen for this episode). 7:L-C7-12.", "OCR; page image not seen). 7:L-C7-12.")
sub("1", "Those pages were not re-opened for this episode.", "Those pages were not opened again.")
# ======================================================================= sections 7.2 to 7.9
# ---- pages that another section reads on the image, and the wording "for this episode"
sub("4", "(IMG; the page was not re-read for this paragraph)", "(IMG; the page was not opened again for this paragraph)")
sub("4", "a page that was not read for this episode. No day", "a page that §7.6 reads on the image. No day")
sub("4", "in the pages read for this episode (pp. 355 to 377) it prints", "in pp. 355 to 377 it prints")
sub("4", "(the page was not opened for this episode), which is", "(page image read in §7.8), which is")
sub("4", "(the sentence continues on p. 378, which was not read for this episode)", "(the sentence continues on p. 378, which §7.6 reads on the image)")
sub("4", "(it ends on p. 378, which was not read for this episode)", "(it ends on p. 378, which §7.6 reads on the image)")
sub("4", "as recorded in this book's notes from an earlier chapter; the page was not opened for this episode. Type D for the memoir; type H for the book's recording of the Traité figure, label OCR or record only.",
    "the numbers are read on the page image in §7.8 (note 78-11). Type D for the memoir and for the Traité.")
sub("5", "(the sentence is on p. 368, which this episode did not read as an image)", "(the sentence is on p. 368, which this book read as OCR text only)")
gsub(r"not re-(?:read|opened) for this episode", "not opened again for this section", n=9)
# ---- Laplace: birth place and the two readings of the age (7.293)
sub("4", "It does not print the place or the occupation of his father.", "It does not print the town of his birth or the occupation of his father.")
sub("4", """and that age fits 5 March 1827 and not 5 May. This book writes the date of death as open, March or May 1827.""",
    """and that age fits 5 May 1827 if the 78th year means 78 completed years and 5 March if it means 77 completed years (7.293). This book writes the date of death as open, March or May 1827.""")
sub("4", """The age "78.me année" fits 5 March 1827 and not 5 May.""", """The age "78.me année" fits 5 March 1827 or 5 May 1827, by the convention (7.293).""")
# ---- numbers that the checker reads as citations of an equation
sub("6", "The memoir has 13 onces and 10.38 onces (1.2524).", "The memoir has 13 onces and 10.38 onces, a ratio of 1.2524.")
sub("7", "the interval of the print (4.55 to 4.65) only between", "the interval of the print, 4.55 to 4.65, only between")
sub("6", "give 14 102 grains and 1.53017.", "give 14 102 grains and 1.53016.")
# ---- section pointers that name an equation
sub("9", "are given by year in §7.294:", "are given by year in (7.294):")
sub("9", "with the two readings of §7.293.", "with the two readings of (7.293).")
# ---- joins
sub("8", "6 years after the reading of the memoir on heat in 1783", "6 years after the memoir on heat of 1783")
sub("9", "It starts from experiments of Rumford printed in 1798, 4 years after the execution and 9 years after the *Traité*",
    "It starts from experiments of Rumford of 1798; the year 1798 is 4 years after the year of the execution and 9 years after the year of the *Traité*")
sub("1", "Magellan and Wilcke, the two other authors of §7.2,", "Magellan and Wilcke, two of the other authors of §7.2,")
# ---- working names
sub("7", "Where the record shows no letter and no meeting between two persons, the text says so.",
    "Where the documents read show no letter and no meeting between two persons, the text says so.")
sub("7", 'and that "a brief account of these Experiments was laid before the public in the first edition of',
    'and that a short account "of these Experiments was laid before the public in the first edition of')
sub("9", "do not run in step with the leaves", "do not agree with the numbers of the leaves")
sub("9", "(OCR; type D; row of the life sheet of Kirwan)", "(OCR; type D)")
sub("9", "was seen on the image by a helper and not opened again for this episode", "was seen on the page image when the sources were gathered and not opened again for this section")
sub("9", "Years: life sheets of Crawford, Wilcke, Kirwan and Magellan built from catalogue pages and from the pages of Gentleman's Magazine, Dahlgren (1915) and the Royal Society record (helpers; OCR or catalogue; type H)",
    "Years of Crawford, Wilcke, Kirwan and Magellan: from catalogue pages and from the pages of Gentleman's Magazine, Dahlgren (1915) and the Royal Society record (OCR or catalogue; type H)")
sub("9", "(IMG by a helper; type R; row 7:L-V7-14)", "(IMG; type R; row 7:L-V7-14)")
sub("9", "(search for the name of Laplace by the helper: only", "(search for the name of Laplace when the sources were gathered: only")
sub("9", "read by the helpers; the statement is not a claim about the past", "read when the sources were gathered; the statement is not a claim about the past")
sub("9", "Chapter 8 in the chapter list names her among its persons;", "Chapter 8 names her among its persons;")
sub("1", "the Académie royale des sciences, where the memoir was read;", "the Académie royale des sciences, which printed the memoir;")
sub("1", "- The reading of the memoir: **18 June 1783**", "- The date of the memoir: **18 June 1783**")
sub("1", "against the work of the winter 1782-83 and the reading of 1783.", "against the work of the winter 1782-83 and the date of the memoir, 18 June 1783.")
sub("7", "The footnote was written after the reading of 18 June 1783 and before the printing of 1784,",
    "The footnote was written after the reading of the memoir (18 June 1783 by the margin, 28 June 1783 by Crawford's print) and before the printing of 1784,")
sub("2", """(earlier reading; "pecifi" not found by OCR)""", """(read when the sources were gathered; "pecifi" not found by OCR)""")
# ---- "episode" for a section of this chapter
sub("2", "Episode 7.1 ended on", "§7.1 ended on")
gsub(r"\bepisodes\b", "sections", n=5)
gsub(r"\bepisode\b", "section")
# ---- code paths in the notes become code comments
gsub(r"`(code/ch0\d/\w+\.py)` (§\w+(?: and §\w+)*)", r"<!-- code: \1 \2 -->")
gsub(r"`(code/ch0\d/\w+\.py)`", r"<!-- code: \1 -->")
# EDITS-END

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = "## 7.1 Paris, 1777 (margin date 5 Sept. 1777). One fluid of fire, free or combined"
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
T_NOT, T_CON, T_UNC = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each measured finding")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_uncert = hsec(head_main, T_UNC)
for t in (T_NOT, T_CON, T_UNC):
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


parts_joined = re.sub(r"\*\*\((7\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(7\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(7\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n(stub)\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^70-n], then sections [^7k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter
for k in KEYS:
    src = (ROOT / "ch07" / f"ep7{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        assert out.count("\\tag{%s}" % t) == 1, ("tag", t)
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
