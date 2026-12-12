"""Assembly of chapter 5 (stage W3). Adapted from code/ch03/assemble.py.
Run from ROOT: python -X utf8 code/ch05/assemble.py [--dry]

Reads ch05/ep51.md .. ch05/ep57.md and builds ch05/chapter05.md:
  head (question, results, units) + sections 5.1 .. 5.7 + notes of the chapter.
The end matter (Notation N1 to N6, Not found, Problems, Solutions) sits between the two markers
START / END. On the first build the script seeds N1 to N4 from the head of ep51 (they were in the
head of the frame); after that the text between the markers is KEPT from ch05/chapter05.md and is
edited by hand. The script never overwrites that text.
Each edit is a single (old, new) pair and asserts its match count. The script then asserts that
every \\tag and every note id of the drafts is present in the output and that no note id is
defined twice. Prints PASS or the failures (and writes the file only on PASS).
"""
import os
import re
import sys

OUT = "ch05/chapter05.md"
START = "<!-- HAND-WRITTEN END MATTER START -->"
END = "<!-- HAND-WRITTEN END MATTER END -->"
fails = []
log = []


def rd(p):
    return open(p, encoding="utf-8-sig").read()


GENERIC = [
    (r"translation by the agent", "translation by this book", 0),
    (r"\[units\.py (§[^\]]+)\]", r"<!-- code: code/ch05/units.py \1 -->", 0),
    (r"\b[Ee]pisode (5\.[1-7])\b", r"§\1", 0),
    (r"^- (5\.[1-7]): ", r"- §\1: ", re.M),
    (r"\| (5\.[1-7]) \|$", r"| §\1 |", re.M),
    (r"^\| No\. \| Result \| Status \| Episode \|", "| No. | Result | Status | Section |", re.M),
    (r" \(T-\d+\)", "", 0),
    (r"\n<!-- Notes of §5\.\d -->\n", "\n", 0),
]


def generic(t):
    for pat, n, fl in GENERIC:
        log.append(f"generic {pat[:40]!r}: {len(re.findall(pat, t, flags=fl))}")
        t = re.sub(pat, n, t, flags=fl)
    return t


def edit(t, o, n, count, regex):
    ms = len(re.findall(o, t, flags=re.S)) if regex else t.count(o)
    if ms != count:
        fails.append(f"edit expects {count} match(es), found {ms}: {o[:70]!r}")
        return t
    return re.sub(o, lambda m: m.expand(n), t, flags=re.S) if regex else t.replace(o, n)


eps = {k: rd(f"ch05/ep5{k}.md") for k in range(1, 8)}

# ------------------------------------------------------------------ split the drafts
e1 = eps[1]
i_notes1 = e1.index("<!-- Notes of the chapter head -->")
i_sec1 = e1.index("\n## 5.1 ") + 1
head_all = e1[e1.index("## Chapter 5."):i_sec1]
sec = {1: e1[i_sec1:i_notes1]}
notes = {1: e1[i_notes1 + len("<!-- Notes of the chapter head -->"):]}
for k in range(2, 8):
    e = eps[k]
    i0 = re.search(rf"^## 5\.{k} ", e, flags=re.M).start()
    m = re.search(r"^\[\^[^\]]+\]:", e[i0:], flags=re.M)
    sec[k] = e[i0:i0 + m.start()]
    notes[k] = e[i0 + m.start():]

# the head: question, results, units stay; notation, values, uncertainty go to the end matter
i_not = head_all.index("### Notation of the chapter")
head = head_all[:i_not].replace("## Chapter 5. Airs weighed", "# Chapter 5. Airs weighed", 1)
moved = head_all[i_not:]
moved = moved.replace("### Notation of the chapter\n", "## Notation of the chapter\n\n### N1. Rules\n", 1)
moved = moved.replace("**Rules.**\n", "", 1)
moved = moved.replace("**Table of symbols.**", "### N2. Table of symbols\n\nThese symbols have one meaning in the whole chapter.", 1)
moved = moved.replace("### Values that conflict", "### N3. Values that conflict", 1)
moved = moved.replace("### Uncertainty: the method for each measured finding", "### N4. Uncertainty: the method for each measured finding", 1)


def msub(o, n, count=1, regex=False):
    global moved
    moved = edit(moved, o, n, count, regex)


# MEDITS-BEGIN
msub('A reading "4 1/2 to 3 1/2" is $\\phi$ = 2/9.',
     'A reading "4 1/2 to 3 1/2" is $\\phi$ = 2/9, the "two ninths less than before" that the page prints; '
     'what the 4 1/2 counts is not stated on the page (§5.5).')
msub("A doubtful fraction is marked as the report marks it.", "A doubtful fraction is marked as doubtful.")
msub("A writer adds `<!-- code: code/ch05/epNk_*.py -->` for a number that the frame does not fix.",
     "Other numbers carry `<!-- code: code/ch05/epNk_*.py -->` beside them.")
msub(" (REPORT 10.1 flag 3)", "")
msub("(the old brief; a Friday)", "(the date of an earlier reading; a Friday)")
msub("Design 3.6 rule 6: the first method", "The first method")
msub('The plan calls the spread of Cavendish\'s trials "method (d)"; by the design it is (b) (Part 4.1, item 7).',
     "The spread of Cavendish's trials is method (b).")
msub('The writer never writes a bare "800"', 'The chapter never writes a bare "800"')
msub("$m_0$ is the weight of the substance at the start.",
     "$m_0$ is the weight of the substance at the start. A letter of the table N6 has its meaning only in the section "
     "that the table names; it does not change a letter of N2.")
# MEDITS-END

# ------------------------------------------------------------------ the end matter
old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
if START in old and END in old:
    kept = old[old.index(START):old.index(END) + len(END)]
else:
    kept = START + "\n" + generic(moved).strip() + "\n" + END

notes_txt = ("<!-- Notes of the chapter: head [^50-n], then sections [^5k-n] -->\n"
             + "".join(notes[k].strip("\n") + "\n\n" for k in range(1, 8)))
text_pre = head.rstrip("\n") + "\n\n" + "\n".join(sec[k].rstrip("\n") + "\n" for k in range(1, 8)) + "\n"
body = generic(text_pre + "\x00MID\x00\n\n" + notes_txt)


def sub(o, n, count=1):
    global body
    body = edit(body, o, n, count, False)


def rsub(o, n, count=1):
    global body
    body = edit(body, o, n, count, True)


# EDITS-BEGIN
# ---- head: chapter 4 (section and equation numbers of ch04/chapter04.md; it was not final at assembly)
rsub(r'- \*\*From chapter 4\*\* \(read from `CH04-PLAN\.md`, not from a text\)\..*?type R, not a tie of those years\)\.',
     '- **From chapter 4** (§4.8 and §4.11). The quantity "weight of a volume of an elastic fluid '
     'against the weight of water": Watt\'s "about 1800" volumes of steam from one volume of water, in the note of about '
     '1814 on the flask (§4.8, (4.237)); chapter 4 does not read the fractions of the flask on the page and does not use '
     '1801.5 as a reading ((4.238)). The first document that carries the number is a letter of Watt to Darwin of 24 '
     'November 1789 (§4.8). Chapter 4 finds Watt\'s 1800 to be 1.124 times 1601.6, the value of the steam table at 212 '
     'degrees F on the own-heat convention ((4.236)). Black "assisted" the flask experiment (a claim of 1814, type R). '
     'Watt\'s note of 1814 places Priestley at two experiments of 1781 and 1783 (type R, not a tie of those years).')
sub('The reading of the flask that gives the number, 17 1/2 ounces and 4 1/4 grains, gives 1801.5 (chapter 4, episode 4.8).[^51-1]',
    'Chapter 4 reads the flask in §4.8: the fractions that follow "4" grains and "17" ounces are not legible on the page '
    'image, and the pair 17 1/2 ounces and 4 1/4 grains, which gives 1801.5, is not used there as a reading '
    '((4.237), (4.238)).[^51-1]')
rsub(r'Chapter 4: `CH04-PLAN\.md` 4\.8 \(.*?chapter 5 does not use \$R\$\.',
     'Chapter 4 (`ch04/chapter04.md`): §4.8 (Watt to Darwin, 24 Nov. 1789, "Steam is only 1800 times the bulk of water", '
     'SEC; Desaguliers 1744 vol. 2 p. 469: "making its Bulk 14000 lesse"), §4.6 (Priestley and De Luc, claims of 1814, '
     'type R), §4.11 (the notes of 1814 to 1822). Watt\'s 1800 is read in (4.237) and (4.238); it is 1.124 times the 1601.6 '
     'of the steam table at 212 degrees F in (4.236). In chapter 4 the symbol $R$ is the volume ratio steam to water; '
     'chapter 5 does not use $R$.')
sub('(the entry in CHAPTER-LIST.md says that chapter 3 gives', '(the list of chapters of the book says that chapter 3 gives')
sub("[^51-1]: Chapter 4, episode 4.8 and episode 4.11 (`ch04/ep411.md`; `CH04-FRAME.md` Part 2):",
    "[^51-1]: Chapter 4, §4.8 and §4.11 (`ch04/chapter04.md`):")
rsub(r'The reading 17 1/2 ounces and 4 1/4 grains gives 1801\.5 \(`CH04-FRAME\.md`.*?are not final\.',
     'In §4.8 of chapter 4 the fractions after "4" and after "17" are not legible on the page image; the pair 17 1/2 '
     'ounces and 4 1/4 grains gives 1801.5 ((4.238)) and is not used there as a reading; Watt\'s 1800 is 1.124 times the '
     '1601.6 of the steam table at 212 degrees F ((4.236), (4.244)). This chapter cites chapter 4 by section and by '
     'equation number, and prints no value of the flask beyond what chapter 4 prints.')
sub("passed to this chapter (`CHAPTER-LIST.md`).", "passed to this chapter (the list of chapters of the book).")
# ---- head and section 5.1
sub("Every conversion in this table is computed in `code/ch05/units.py` §0 or is printed in the source to which it is attributed.",
    "Every conversion in this table is computed by saved code <!-- code: code/ch05/units.py §0 --> or is printed in the "
    "source to which it is attributed.")
sub("is printed with no style (Part 4.4)", "is printed with no style")
sub("was read by the step 6 agent", "was read in an earlier reading of the page", 2)
sub("The plan of the chapter calls the spread method (d); by the rule of the book it is method (b). In (5.7)",
    "The spread is method (b). In (5.7)")
# ---- section 5.2
sub("that the report on the paper lists:", "in the paper:")
sub('The plan and the frame call these "four entries" and list them as 673 and 755, 154, and 811 and 891, which is five numbers; the book lists the five.',
    "They are 673, 755 and 154 of the sugar block and 811 and 891 of the marble block; the book lists the five.")
sub(" (REPORT 10.1 section 11).", ".")
# ---- section 5.3
sub("(the plan of the Régie, p. 84)", "(Turgot's plan of the Régie, p. 84)")
sub("and the plan of Turgot was not seen", "and Turgot's plan was not seen")
sub("because the report of 7 December 1773 is bound into it", "because the commissioners' report of 7 December 1773 is bound into it")
sub("this book did not see the report and does not confirm the date", "this book did not see that report and does not confirm the date")
sub("type R for the frame, since", "type R, since")
sub("type R for the frame, with", "type R, with")
# ---- section 5.4
sub("paraphrase by the agent", "paraphrase by this book")
# ---- section 5.5
sub("the usual account gives it and this stage did not test it", "the usual account gives it and this book did not test it")
sub("Pages 49 and 50 were not read in this stage;", "Pages 49 and 50 were not read;")
sub("The frame of this chapter describes $\\phi$ as the fall of the volume of the mixture;",
    "The notation of this chapter (N1, rule 9) takes $\\phi$ as the fall of the volume of the mixture;")
sub("IMG in the step 6 report, not re-opened in this stage)", "IMG; the page was not re-opened for this section)")
sub("| D | IMG, step 6 report |", "| D | IMG |", 2)
sub("the tie events of the chapter head are unchanged (T-3: spring 1772, 1781 to 1783, December 1784; nothing new for 1766 to 1778)",
    "the dates of contact between Priestley and Cavendish that the record holds are unchanged (spring 1772, 1781 to 1783, "
    "December 1784; nothing new for 1766 to 1778)")
sub("the heading is from the step 6 report", "the heading was taken from an earlier reading")
sub("(1) The record and the frame give the weighings of red lead", "(1) The record gives the weighings of red lead")
sub("the frame (Part 1, rule 9) reads it as the fall of the volume of the mixture", "rule 9 of the notation (N1) reads it as the fall of the volume of the mixture")
sub("This is a doubt for the owner of the frame.", "The reading of rule 9 is the book's convention for $\\phi$ and not a statement of the page.")
# ---- section 5.6
sub("were read on page images in this stage (Rozier", "were read on page images (Rozier")
sub("are taken from the step 6 report, where the pages marked IMG there were read on images and the rest as text (OCR); they were not re-opened in this stage.[^56-3]",
    "are taken from an earlier reading, in which the pages marked IMG were read on images and the rest as text (OCR); they were not re-opened for this section.[^56-3]")
sub("tested in 5.4 ((5.103))", "tested in §5.4 ((5.103))")
sub("Three causes were set by the step 6 report;", "Three causes were set in an earlier reading;")
sub("(p. 526, IMG per the report)", "(p. 526, IMG; read on an earlier pass)")
sub("(PT 65 p. 388, IMG per the report)", "(PT 65 p. 388, IMG; read on an earlier pass)")
sub("(the step 6 report, A.4: a word-level comparison", "(a word-level comparison")
sub(" (items 4 to 9 and 11 of the report)", " (several of the 14 points)")
sub("The table corrects one entry of the step 6 report: it says that Priestley printed no weight of this air.",
    "The table corrects one entry of an earlier reading of the record, which says that Priestley printed no weight of this air.")
sub("(5.5, (5.150))", "(§5.5, (5.150))")
sub("the report of the step 6 says that the page also tells", "an earlier reading says that the page also tells")
sub("(not re-read in this stage)", "(not re-read for this section)")
sub('because the chapter head and the frame use "Trudaine de Montigny"', 'because the chapter head uses "Trudaine de Montigny"')
sub('(1) The frame lists "Le Régent"', '(1) The record lists "Le Régent"')
sub('in the text of the report (an error of the text)', 'in the OCR text (an error of the text)')
sub("IMG per the chapter plan, not re-opened in this stage)", "IMG as read earlier, not re-opened for this section)")
# ---- section 5.7
sub("a brief person of the chapter", "a person of the chapter with a short life")
sub("the life sheet also names Gothenburg as a stage, which the agent of step 6 did not read, and gives",
    "an account of his life in the record also names Gothenburg as a stage, which this book did not read on a page image, and gives")
sub("Of the four marks of the life sheet:", "Of four marks of a short life:")
sub('the record of step 6 has "experiment" (the OCR)', 'the OCR text has "experiment"')
sub('the record of step 6 has "beschrieben"', 'the OCR text has "beschrieben"')
sub("(IMG, as read by the agent of step 6; the page was not opened again for this episode)",
    "(IMG, as read on an earlier pass; the page was not opened again for this episode)")
sub("(IMG, step 6)", "(IMG, read on an earlier pass)", 3)
sub("the other pages as the report marks them", "the other pages as marked in note 56-1")
# ---- section pointers written as "5.k" become "§5.k" (a bare (5.k) with k from 1 to 7 is an equation of §5.1)
sub("states it again in 5.4 as", "states it again in §5.4 as")
sub("They return in 5.4 as the comparison", "They return in §5.4 as the comparison")
sub("the book of 5.3 appeared", "the book of §5.3 appeared")
sub("the first paragraph of 5.5 says so", "the first paragraph of §5.5 says so")
sub("the end of 5.4 in part", "the end of §5.4 in part")
rsub(r"the subject of 5\.([67])\b", r"the subject of §5.\1", 3)
sub("(5.6) | Rozier May 1775", "(§5.6) | Rozier May 1775", 3)
sub("chapter head and 5.1) is not assumed", "chapter head and §5.1) is not assumed")
sub("31 March*: 5.6.[^55-10]", "31 March*: §5.6.[^55-10]")
sub("The join with 5.5 is a tie", "The join with §5.5 is a tie")
sub("his life is told in 5.3.[^56-1]", "his life is told in §5.3.[^56-1]")
sub("in the form of 5.1 is", "in the form of §5.1 is")
sub("In the form of 5.1, a fluid", "In the form of §5.1, a fluid")
sub("5.4 owns this number", "§5.4 owns this number")
sub("= 1.566$ (5.2)", "= 1.566$ (§5.2)")
sub("not named on the pages read (5.5) |", "not named on the pages read (§5.5) |")
sub("text of 1800 (5.5), and", "text of 1800 (§5.5), and")
sub("the calx that Priestley got (5.5).", "the calx that Priestley got (§5.5).")
sub("two dates only, for 5.7.[^56-4]", "two dates only, for §5.7.[^56-4]")
sub("The memoir of 1774 of 5.4 and", "The memoir of 1774 of §5.4 and")
sub("less after the fire (5.4), and", "less after the fire (§5.4), and")
sub("the weight of an air (5.6). The join to 5.7 is", "the weight of an air (§5.6). The join to §5.7 is")
# ---- joins and the link to chapter 6
sub("are the two results of the entry that the chapter on the balance (chapter 6) uses:",
    "are the two results that this chapter passes to chapter 6, by the design of this book:")
sub("§5.6 ended with one memoir in two printings:", "§5.6 read one memoir in two printings:")
# ---- symbols: a letter of N2 keeps one meaning in the whole chapter, so a clash is renamed in the section
MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)


def mathsub(k, pat, repl, expect):
    """Replace pat by repl inside the math spans of section 5.k; assert the number of replacements."""
    global body
    a = body.index(f"\n## 5.{k} ")
    b = body.index("\n## ", a + 5) if "\n## " in body[a + 5:] else len(body)
    seg = body[a:b]
    n = [0]

    def span(m):
        s, c = re.subn(pat, repl, m.group(0))
        n[0] += c
        return s
    seg2 = MATH.sub(span, seg)
    if n[0] != expect:
        fails.append(f"mathsub 5.{k} {pat!r}: expected {expect}, found {n[0]}")
        return
    body = body[:a] + seg2 + body[b:]


# 5.5: T of Cavendish (thermometer, N2) against the nitrous air taken up per measure: nu
mathsub(5, r"(?<![A-Za-z\\])T(?![A-Za-z])", r"\\nu", 17)
# 5.5: a and b (readings after and before) against the mass a of chapter 1 (N2): z_1 and z_0
mathsub(5, r"(?<![A-Za-z\\_])(?<!_\{)b(?![A-Za-z])", r"z_0", 18)
mathsub(5, r"(?<![A-Za-z\\_])(?<!_\{)a(?![A-Za-z])", r"z_1", 13)
# 5.4: the pair (x, y) of one double weighing against the yield y of N2
sub(r"\sum (x - y)^2/2", r"\sum (x_1 - x_2)^2/2")
# ---- notes and head: words that name the working method of the project
sub("Table 3 has four entries that do not;", "Table 3 has five entries that do not;")
sub(" The chapter head of the frame, Part 4, fixes the sign convention for $\\Delta_b$.", " The chapter head fixes the sign convention for $\\Delta_b$.")
sub(", the prediction, as the frame of chapter 5 names it (Part 3, the join to 5.3). §5.3 owns the reading of the pages; this agent did not read them.",
    ", the prediction. §5.3 owns the reading of the pages; this section did not read them.")
sub("The join is read from `CH05-FRAME.md` Part 3 (row 5.4 to 5.5). This stage did not open the memoir",
    "The join is the memoir of 12 November 1774. This section did not open the memoir")
sub("(frame Part 4.6, doubt 11 and Part 2 5.4)", "(§5.4)")
sub("is the frame's label for (5.143)", "is the label of this chapter for (5.143)")
sub("Join 5.6 to 5.7: `ch05/CH05-FRAME.md` Part 3 (row 5.6 to 5.7: \"two dates only (1778; 1774)\"; the second episode is earlier by date). The last paragraph of §5.6 as the frame gives it:",
    "Join §5.6 to §5.7: two dates only (1778; 1774); the second section is earlier by date. The join names:")
sub(" The text of §5.6 was written by another agent at the same time as this file and was not read.", "")
sub("(IMG per the frame; the OCR reads 1748)", "(IMG; the OCR reads 1748)")
sub("(CH05-PLAN.md section 7; §5.3)", "(§5.3)")
rsub(r"`CHAPTER-LIST\.md`, entry of chapter 6 \"Water is not an element\" \(lines 91 to 103\):",
     "The list of chapters of the book, entry of chapter 6 \"Water is not an element\":")
sub(" (lines 85 to 89)", "")
sub("The list was accepted by the user \"subject to future changes\" (HANDOFF.md); no text of chapter 6 exists.",
    "The list is subject to future changes; no text of chapter 6 exists.")
sub("Chapter 4 ending: join row 4.11 to 5.1 of the frame, Part 3.", "Chapter 4 ending: the join of §4.11 to §5.1.")

sub("| IMG (report) |", "| IMG |")
sub("1784 of step 5, not searched again here;", "1784, not searched again here;")

GENERIC2 = [
    (r"\bin this stage\b", "for this section"),
    (r"\bThis stage\b", "This section"),
    (r"\bthis stage\b", "this section"),
    (r"the step 6 agent", "an earlier reader"),
    (r"the step 6 report", "an earlier reading"),
    (r"step 6, IMG", "IMG, earlier pass"),
    (r"\bthis agent\b", "this book"),
]
for pat, n in GENERIC2:
    log.append(f"generic2 {pat!r}: {len(re.findall(pat, body))}")
    body = re.sub(pat, n, body)

out = body.replace("\x00MID\x00", kept)

# ------------------------------------------------------------------ asserts
tags_in = set()
for k in range(1, 8):
    tags_in |= set(re.findall(r"\\tag\{([^}]*)\}", eps[k]))
tags_out = set(re.findall(r"\\tag\{([^}]*)\}", out))
if tags_in - tags_out:
    fails.append(f"tags lost: {sorted(tags_in - tags_out)}")
ids_in = set()
for k in range(1, 8):
    ids_in |= set(re.findall(r"^\[\^([^\]]+)\]:", eps[k], flags=re.M))
defs = re.findall(r"^\[\^([^\]]+)\]:", out, flags=re.M)
if len(defs) != len(set(defs)):
    fails.append(f"note defined twice: {sorted({d for d in defs if defs.count(d) > 1})}")
if ids_in - set(defs):
    fails.append(f"notes lost: {sorted(ids_in - set(defs))}")

if "--dry" not in sys.argv and not fails:
    open(OUT, "w", encoding="utf-8", newline="\n").write(out)
print("\n".join(log))
print(f"output {len(out)} chars, {len(out.split())} words; tags {len(tags_out)}; notes {len(defs)}")
if fails:
    print("FAIL")
    for f in fails:
        print(" ", f)
    sys.exit(1)
print("PASS")
