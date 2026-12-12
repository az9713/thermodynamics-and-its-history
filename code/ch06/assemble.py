"""Assemble ch06/chapter06.md from the 9 episode drafts (ep61.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch06/assemble.py [--force]

Adapted from code/ch04/assemble.py and code/ch05/assemble.py. Order: chapter head (ep61.md up to "## 6.1": Years,
Places, Persons, the question, results from outside, results proved, Units), episodes 6.1 to 6.9, the hand-written
end matter (Notation of the chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict" and "Uncertainty"
are moved into the Notation of the chapter as N1 to N4 (first build only: they are then part of the hand-written
end matter).
Every edit of stage W3 (joins, duplicates, headings, working names, errors of fact that the episode writers could not
see across episodes) is an (old, new) pair below; each asserts its count, so a draft that changes makes the script
stop. The drafts, the frame and chapters 1 to 5 are read only.
The hand-written end matter is kept from the existing chapter06.md between the two END MATTER markers.
Without --force the script never overwrites chapter06.md: it builds the text in memory, runs every assertion and
compares the result with the file (prints PASS in both cases).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch06" / "chapter06.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch06" / f"ep6{k}.md").read_text(encoding="utf-8") for k in KEYS}
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in episode k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in episode k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])
    LOG.append(k)


def rnote(k, nid, text):
    """Replace the whole note [^nid] of episode k."""
    pat = re.compile(r"^\[\^" + re.escape(nid) + r"\]:.*$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: "[^" + nid + "]: " + text, EP[k])
    LOG.append(k)


def gsub(pat, rep, k=None, n=None, flags=0):
    """Regex replacement in one episode (k) or in all; n = expected total number of replacements."""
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
assert EP["1"].startswith("## Chapter 6. Water is not an element")
sub("1", "## Chapter 6. Water is not an element", "# Chapter 6. Water is not an element")

# ---------------------------------------------------------------- 1. edits
# EDITS-BEGIN
# ======================================================================= the head (ep61)
# ---- places, persons
sub("1", 'the Arsenal, where Lavoisier worked, but see Part 4.4: the place of 24 June 1783 is "not in the record" of this frame)',
    "the Arsenal, where Lavoisier worked; the place of 24 June 1783 is not on the page of the memoir, §6.3)")
sub("1", "(1758 – 1836; rows only: no life sheet).[^60-4]", "(1758 – 1836; rows of the record only).[^60-4]")
sub("1", "Lomonosov and Rey are named only as claims that the record could not open (decision 6 of the plan).[^60-4]",
    "Lomonosov and Rey are named only as claims that the record could not open.[^60-4]")
sub("1", "the atmosphere is chapter 9; the residue of 1785 is chapter 32.",
    "the gases of the atmosphere and the weights of atoms are chapter 9; the residue of 1785 is chapter 32.")
sub("1", "Chapter 5 ended with weights, tests and four names for one air, and with no source that prints \"oxygène\".",
    "Chapter 5 ended with weights, tests and a set of printed names for one air, and with no source that prints \"oxygène\".")
sub("1", "with weights, tests and four names for one air. It also ended with four limits that this episode keeps:",
    "with weights, tests and a set of printed names for one air. It also ended with four limits that §6.1 keeps:")
sub("1", "in the copper flask of Warltire (6.1), in Cavendish's glass globe (6.5) and in the statement of the Traité (6.9).",
    "in the copper flask of Warltire (§6.1), in Cavendish's glass globe (§6.5) and in the statement of the Traité (§6.9).")
sub("1", "- **From chapter 4** (read through `CH04-PLAN.md`; chapter 4 text was not read). Watt's life to 1789 (Heathfield bought 1789); his note that Priestley and De Luc were present at experiments of 1781 (type R; \"not ties of 1781 to 1783\"); the number 1800 for steam. Chapter 6 does not repeat them.",
    "- **From chapter 4.** Watt's life to 1789 (Heathfield bought in 1789, §4.8); his note of about 1814 that Priestley and De Luc were present at experiments of 1781 (§4.6; type R; no document of the time, so not ties of 1781 to 1783); the number 1800 for steam ((4.237), (4.238)). Chapter 6 does not repeat them.")
sub("1", "- **From chapter 5** (last paragraph of `ch05/ep57.md`, read 2026-12-12).", "- **From chapter 5** (§5.7, last paragraph).")
sub("1", "its own script reproduces them as a check [units.py §0].", "saved code of this chapter reproduces them as a check [units.py §0].")
sub("1", "chapter 6 uses 8410 only in 6.5, as an input of the other person.", "chapter 6 uses 8410 only in §6.5, as an input of the other person.")
sub("1", " Chapter 5 rows: `5:L-C5-1` to `5:L-C5-13` (the definition of \"ounce measure\" and \"grain measure\", p. 143), `5:L-S5-1` to `5:L-S5-24`, `5:L-O5-1` to `5:L-O5-31`, `5:L-V5-1` to `5:L-V5-40`.", "")
note_add("1", "60-5", "Chapter 5 evidence rows: 5:L-C5-1 to 5:L-C5-13 (the definition of \"ounce measure\" and \"grain measure\", p. 143), 5:L-S5-1 to 5:L-S5-24, 5:L-O5-1 to 5:L-O5-31, 5:L-V5-1 to 5:L-V5-40.")
sub("1", "[units.py §1: SymPy check]", "[units.py §1]")
# ---- the table of results proved: the blocks of numbers that the sections use
sub("1", "| (6.1) to (6.12) |", "| (6.1) to (6.14) |")
sub("1", "| (6.40) to (6.55) |", "| (6.40) to (6.52) |")
sub("1", "| (6.70) to (6.84) |", "| (6.70) to (6.85) |")
sub("1", "| (6.100) to (6.113) |", "| (6.100) to (6.114) |")
sub("1", "| (6.130) to (6.150) |", "| (6.130) to (6.145) |")
sub("1", "| (6.170) to (6.176) |", "| (6.170) to (6.178) |")
sub("1", "| (6.190) to (6.201) |", "| (6.190) to (6.207) |")
sub("1", "| (6.220) to (6.228) |", "| (6.220) to (6.231) |")
sub("1", "| (6.250) to (6.272) |", "| (6.250) to (6.271) |")
sub("1", "$\\delta_o$ is the observed diminution (2.353),", "$\\delta_o$ is the observed diminution of 2.353,")
sub("1", "| No. | Result | Status | Episode |", "| No. | Result | Status | Section |")
sub("9", "**(6.269 to 6.271) The uncertainty, by number.** (6.269) The tables", "**(6.269) The uncertainty, by number.** The tables")
sub("9", " (6.270) The 85 to 15 is printed", " **(6.270)** The 85 to 15 is printed")
sub("9", " (6.271) The check of p. 149", " **(6.271)** The check of p. 149")
gsub(r"\| (6\.[1-9]) \|$", r"| §\1 |", k="1", n=9, flags=re.M)
# ---- units
sub("1", "Every conversion in this table is computed in `code/ch06/units.py` §0 or is printed in the source",
    "Every conversion in this table is computed in saved code <!-- code: code/ch06/units.py §0 --> or is printed in the source")
sub("1", "the frame shows both readings: 437.5 grains and 480 grains [assumption]", "the book shows both readings: 437.5 grains and 480 grains [assumption]")
sub("1", "the scales are not named in the record of the frame", "the scales are not named in the record")
sub("1", "shows the age with an Old Style reading in Part 4.6 | [units.py §0] |",
    "shows an age with an Old Style reading where the style matters (§6.8) | [units.py §0] |")
# ---- notation, rules
sub("1", "The plan's letters $W$ (weight of water), $p$ (proportion of the oxygen principle), $h$ (hydrogen share), $s$ (diminution), $x$ and $y$ (volumes in a row of Cavendish's table), $m$ and $w$ are not used: each clashes with a symbol of chapter 1 or 5 (Part 4.2).",
    "The letters $W$ (weight of water), $p$ (proportion of the oxygen principle), $h$ (hydrogen share), $s$ (diminution), $x$ and $y$ (volumes in a row of Cavendish's table), $m$ and $w$ have no meaning for the whole chapter: each clashes with a symbol of chapter 1 or 5. A section that needs one of them gives it a meaning in N6 for that section only.")
sub("1", "is a conclusion in 6.2 (inside Watt's premises), an inference in 6.3, a test in 6.4 and 6.5, and a principle in 6.9.",
    "is a conclusion in §6.2 (inside Watt's premises), an inference in §6.3, a test in §6.4 and §6.5, and a principle in §6.9.")
sub("1", "(the spread over $d_a$, $d_v$, $N$ and the three readings in 6.5)", "(the spread over $d_a$, $d_v$, $N$ and the three readings in §6.5)")
sub("1", "| $d_a$, $N$, $N_c$, $w_a$, $w_g$ |", "| $d_a$, $N$, $N_c$, $w_a$, $w_g$, $\\ell$ |")
sub("1", "$t_s$ the number of the column that the Cavendish agent reads as \"standard\" and the plan head reads as \"second method\" (Part 4.1, item 8; the writer opens p. 127 before naming the column).",
    "$t_s$ the number of the last column of p. 127, which the page image heads \"Standard\" (§6.5).")
sub("1", "(the book's reconstruction; Part 2, 6.5)", "(the book's reconstruction; §6.5)")
sub("1", "A doubtful reading is marked as the report marks it.", "A doubtful reading is marked as doubtful.")
sub("1", "A writer adds `<!-- code: code/ch06/epNk_*.py -->` for a number that the frame does not fix.", "Other numbers carry `<!-- code: code/ch06/epNk_*.py -->` beside them.")
# ---- values that conflict
sub("1", "Phil. Trans. 74 p. 119 (IMG; 6:L-C6-2); Cavendish to Mongez, 22 Feb. 1785, in Harcourt 1840 pp. 65 to 66 (IMG; 6:L-C6-9) [units.py §0] |",
    "Phil. Trans. 74 p. 119 (IMG); Cavendish to Mongez, 22 Feb. 1785, in Harcourt 1840 pp. 65 to 66 (IMG) [units.py §0] |")
sub("1", "| 6:L-W6-22 [units.py §0] |", "| Priestley 1781, Appendix, p. \\*395 (IMG) [units.py §0] |")
sub("1", "Rozier's print is said to give 22 Nov. 1783 (not opened by the lives agent) against",
    "Rozier's print gives 22 Nov. 1783 (p. 452, IMG; §6.3) against")
sub("1", "| 6:L-S6-7; 6:L-V6-5; GRX p. 123. The text uses \"Saint-Martin 1783\" and shows the other two (decision 2 of the plan) |",
    "| Mém. 1781 p. 468; Rozier p. 452; Grimaux 1888 p. 123. The text uses \"Saint-Martin 1783\" and shows the other two |")
sub("1", "against \"21 Feb. 1784\" (the old brief) | Mém. 1781 p. 269 margin, p. 485; 6:L-S6-8 [units.py §0] |",
    "against \"21 Feb. 1784\" (a date that no page read carries) | Mém. 1781 p. 269 margin, p. 485 [units.py §0] |")
sub("1", "| 6:L-V6 Blagden sheet; Age at 24 June 1783:", "| Age at 24 June 1783:")
sub("1", "(OCR; 6:L-C6-16) [units.py §0] |", "(OCR) [units.py §0] |")
sub("1", "| 6:L-V6-6 [units.py §0] |", "| Grimaux p. 123 [units.py §0] |")
sub("1", "| GRX (OCR) [units.py §0] |", "| Grimaux (OCR) [units.py §0] |")
sub("1", "(MS p. 119, Cavendish agent's reading; the manuscript was not compared again)",
    "(MS p. 119, as read from Harcourt's reproduction of the note-book; the manuscript was not compared again)")
sub("1", "| 6:L-C6-4, 6:L-C6-15 |", "| Cavendish 1784 p. 134 (print); Harcourt 1840 (note-book) |")
sub("1", "The frame chooses none | [units.py §5] |", "The book chooses none | [units.py §5] |")
sub("1", "the elements differ (Part 2, 6.9) |", "the elements differ (§6.9) |")
sub("1", "| 6:L-S6-26 (IMG) |", "| Monge, Mém. 1783 p. 79 (IMG) |")
sub("1", "\"An 1785\" for \"1783\" (Lavoisier report) | EVIDENCE.md REPORT 11.3 |",
    "\"An 1785\" for \"1783\" (found by comparing the OCR text with the page images) | the pages named in §6.3 and §6.4 |")
sub("1", "Wilson 1851: the leaf offset is +21 near p. 143 (the Cavendish agent) and +24 at pp. 128, 131, 162 (the lives agent): the offset varies by page; test each page.",
    "Wilson 1851: the leaf offset is +21 near p. 143 and +24 at pp. 128, 131 and 162 (as read in the sections): the offset varies by page; test each page. Muirhead 1846: +141 at pp. 20 to 52 (§6.2) and +142 at p. 73 (§6.4): test each page.")
sub("1", "the leaf numbers of the Lavoisier report are 11 higher to p. 483 and 13 higher from p. 484: use the image index for the URL.",
    "other leaf numbers of this volume that are 11 higher to p. 483 and 13 higher from p. 484 are not image indices: use the image index for the URL.")
sub("1", "four accounts (6.3 and 6.6), none chosen", "four accounts (§6.3 and §6.6), none chosen")
# ---- uncertainty
gsub(r"\((6\.[1-9])\) \| ", r"(§\1) | ", k="1", n=None)
sub("1", "Design 3.6 rule 6: the first method of (a) the author's uncertainty","The first method in the list that the source permits: (a) the author's uncertainty")
sub("1", "| The tables of the Traité (§6.9) | (d) on two decimals of a grain | the element differences 2 l 2 o 5 g 19.36 gr and 2 l 2 o 6 g 57.30 gr are 19963.36 and 20073.30 grains, 3.99 and 4.01 million times the bound of ±0.005 grain (0.42 per cent of the 4 700 160 grains of 510 livres) [units.py §9] |",
    "| The tables of the Traité (§6.9) | (d) on the printed digits: some lines of pp. 144, 147 and 148 print whole grains and some print two decimals | the worst-case bound of an element difference is $2 \\times 0.5 + 2 \\times 0.005 + 6 \\times 0.5$ = 4.01 grains ((6.258)); the element differences 2 l 2 o 5 g 19.36 gr and 2 l 2 o 6 g 57.30 gr are 19963.36 and 20073.30 grains, 4978 and 5006 times that bound (0.42 per cent of the 4 700 160 grains of 510 livres) <!-- code: code/ch06/ep69_numbers.py §2; code/ch06/ep69_sympy.py --> |")
# ---- head notes
sub("1", "the place of the work of 1781 is not given. 6:L-V6-17; REPORT 11.1 (E-line 24927), REPORT 11.4 (E-line 27153).",
    "the place of the work of 1781 is not given. 6:L-V6-17. Type D for both prints.")
sub("1", "The style of the birth dates of Watt and Cavendish is not printed in these sources (Part 4.6). Ages at the events of this chapter: Part 2 and [units.py §0].",
    "The style of the birth dates of Watt and Cavendish is not printed in these sources. Ages at the events of this chapter are in the sections that name them [units.py §0].")
sub("1", "the ledger row is 6:L-V6-25, not L-V6-23 as the plan says)", "the evidence row is 6:L-V6-25)")
sub("1", " LIVES.md lines 1148 to 1453; REPORT 11.4.", " Evidence rows 6:L-V6-1 to 6:L-V6-27.")
sub("1", "Each name has a ledger row or a tie event (6:L-V6-1 to 27; the 20 tie events, LEDGER.md from line 7299).",
    "Each name has an evidence row or a tie event (6:L-V6-1 to 27; the 20 tie events of chapter 6).")
sub("1", "Rey: appears only in a text of 1792 (`ch05-lavoisier.md`; plan decision 6).",
    "Rey: appears only in a text of 1792 (Lavoisier, *Oeuvres*, vol. 2 p. 102; note 69-11).")
rnote("1", "60-5", "Chapter 5, §5.7, last paragraph (the question \"What is water made of, and who found it?\" for the years 1781, 1783, 1784, 1785, 1786 and 1789). Chapter 1 §1.6 ((1.103), (1.104)). Not a claim about the past: the hand-over from chapter 5 is the design of this book. Chapter 5 evidence rows: 5:L-C5-1 to 5:L-C5-13 (the definition of \"ounce measure\" and \"grain measure\", p. 143), 5:L-S5-1 to 5:L-S5-24, 5:L-O5-1 to 5:L-O5-31, 5:L-V5-1 to 5:L-V5-40.")

# ======================================================================= 6.1
sub("1", "Priestley added that Dr. Withering and he were present", "Priestley added that Dr. Withering and he were present")
sub("1", "(pp. \\*397 to \\*398, IMG, as quoted by the frame of this chapter; this writer saw pp. \\*395 and \\*396 only)",
    "(pp. \\*397 to \\*398, IMG, as recorded; these two pages were not opened again)")
sub("1", "The frame of this chapter sees all three entries only through the biography,", "All three entries are seen only through the biography,")
sub("1", "It is in this episode for two reasons.", "It is in §6.1 for two reasons.")
sub("1", "(episodes 6.5 and 6.6)", "(§6.5 and §6.6)")
sub("1", "are those of this episode.", "are those of §6.1.")
sub("1", "(Harcourt 1840, as read by the Cavendish agent of this chapter: 24421 + 284 = 24705; what the two addends are is not fixed by the record, and the manuscript page was not opened by this writer)",
    "(Harcourt 1840, as read from the reproduction of the note-book: 24421 + 284 = 24705; what the two addends are is not fixed by the record, and the manuscript page was not opened)")
sub("1", "(not reread by this writer)", "(not reread)")
sub("1", "at the end of this episode, and they differ", "at the end of §6.1, and they differ")
sub("1", "IMG, pp. \\*395 and \\*396 seen by the writer of this episode (", "IMG, pp. \\*395 and \\*396 seen (")
sub("1", "(OCR; chapter head, \"Values that conflict\"). Warltire's first name John is on the page (p. \\*395, IMG); the frame of this chapter has \"Thomas Warltire\".",
    "(OCR; N3 of the chapter). Warltire's first name John is on the page (p. \\*395, IMG).")
sub("1", "type D, IMG as read by the frame agent of this chapter, quoted from `CH06-FRAME.md` Part 2, 6.1; the writer of this episode saw pp. \\*395 and \\*396 only.",
    "type D, IMG (the quotations from pp. \\*397 and \\*398 are as recorded; the two pages were not opened again; pp. \\*395 and \\*396 were seen).")
sub("1", "(the page was read by the writer of this episode)", "(the page was read)")
sub("1", "The frame of this chapter (Part 2, 6.1) reads the three entries in the same biography; the page numbers are the frame's \"JM 301 to 304\". Lives sheet 8.16.",
    "The three entries are read in the same biography, pp. 301 to 304 (\"JM\"). Tie event 6:T-8.16.")
sub("1", " (EVIDENCE.md, Part 11, §5.1)", "")
sub("1", "(the writer of this episode saw both pages)", "(both pages seen)")
sub("1", "as read by the Cavendish agent (EVIDENCE.md, Part 11, §1; not compared again)", "as read from the reproduction (not compared again)")
sub("1", "(IMG, all three seen by the writer of this episode)", "(IMG, all three seen)")
sub("1", "(the record of the frame, \"correction .0358\", is for the exact model)", "(the exact proportional model gives \".0358\")")
sub("1", "(not pp. 130 to 131 as the frame of this chapter says)", "(not pp. 130 to 131, which hold the standard)")
sub("1", "Code: `code/ch06/ep61_numbers.py`, `code/ch06/ep61_sympy.py`.", "Type D. Code: `code/ch06/ep61_numbers.py`, `code/ch06/ep61_sympy.py`.")
sub("1", "(type H, OCR; \"4 April\" was refuted in step 5, EVIDENCE.md)", "(type H, OCR; the date \"4 April\" is not supported)")
sub("1", "(type H quoting D, OCR; lives sheet 8.16)", "(type H quoting D, OCR; tie event 6:T-8.16)")
rnote("1", "61-1", "Chapter 5, §5.7, last paragraph. The four limits are those of that paragraph. Chapter 1 §1.6 for assumption (C) and (1.104); chapter 5 §5.4. Not a claim about the past: the hand-over is the design of this book.")

# ======================================================================= 6.2
sub("2", "The frame of this chapter has Priestley's *Memoirs* (written 1795, printed 1806; type R) naming Watt, Keir, Withering, Boulton and Galton as members of the Lunar Society with him. That is a tie of place and not a document of this episode, and this writer did not open the page.[^62-2]",
    "Priestley's *Memoirs* (written 1795, printed 1806; type R) name Watt, Keir, Withering, Boulton and Galton as members of the Lunar Society with him, as the record has it. That is a tie of place and not a document of §6.2, and the page was not opened.[^62-2]")
sub("2", "This episode adds the years 1781 to 1789, and only the part of them that bears on the sentence of this episode.",
    "This section adds the years 1781 to 1789, and only the part of them that bears on the sentence of this section.")
sub("2", "on a page that this writer read:", "on a page that was read on the image:")
sub("2", "The quotations of this paragraph are read from the frame of this chapter, and this writer did not open pp. 48, 49 and 53 again.",
    "The quotations of this paragraph are as recorded, and pp. 48, 49 and 53 were not opened again.")
sub("2", "are those of this episode.", "are those of §6.2.")
sub("2", "This writer read pp. 349, 350 and 351 on the image; the reading of pp. 336 to 345 is that of the Watt agent of this chapter, who read them on the image, and the text of p. 343 to 344 was checked on the OCR.",
    "Pp. 349, 350 and 351 were read on the image; pp. 336 to 345 were also read on the image, and the text of p. 343 to 344 was checked on the OCR.")
sub("2", "(p. 350; the Watt agent's reading of the image)", "(p. 350; read on the image)")
sub("2", "(pp. 340 to 341; the Watt agent's reading of the image, with the text checked on the OCR)", "(pp. 340 to 341; read on the image, with the text checked on the OCR)")
sub("2", "and the Watt agent read 105 on the image)", "and the image reads 105)")
sub("2", "The page images of pp. 424, 425 and 426 were read by this writer.", "The page images of pp. 424, 425 and 426 were read.")
sub("2", "The plan of the book has \"three wordings\" of the sentence", "The record as first listed has \"three wordings\" of the sentence")
sub("2", "the earliest dated document of the sentence that this writer saw.", "the earliest dated document of the sentence that was seen.")
sub("2", "(the Watt agent's reading of the image). That footnote", "(read on the image). That footnote")
sub("2", "each read on the image by the Watt agent, and in the first two cases also by this writer from the OCR.", "each read on the image, and in the first two cases also from the OCR.")
sub("2", "(IMG, as read by the Watt agent)", "(IMG)")
sub("2", "and, in the frame of this chapter, the date that Arago", "and the date that Arago")
sub("2", "(type H quoting D, OCR; this writer did not open it)", "(type H quoting D, OCR; not opened)")
sub("2", "The ledger row of this episode (6:L-W6-11, citing Muirhead 1846, pp. 30 to 31,", "An evidence row of the record (citing Muirhead 1846, pp. 30 to 31,")
sub("2", "The word \"because\" is the ledger row's reading of the letters of 2 May and 23 June 1783, and this writer did not find it in the letter.",
    "The word \"because\" is that row's reading of the letters of 2 May and 23 June 1783, and it was not found in the letter.")
rnote("2", "62-1", "The join with §6.1: its Consequence, and Blagden 1786 (Crell, *Chemische Annalen* 1786, vol. 1, p. 59; Muirhead 1846, p. 71; type R for events of 1783). The record read has no tie of Cavendish and Watt, of Watt and Lavoisier, or of Cavendish and Lavoisier before August 1785. This is a statement of the record read, not a proof that no contact took place.")
sub("2", "p. 97, as the frame of this chapter has it (OCR, type R). Not opened by the writer of this episode.", "p. 97 (OCR, type R; the page was not opened).")
sub("2", " The frame has $p + 142$; the difference is one leaf.", "")
sub("2", "(IMG; the writer of this episode saw pp. 19 to 23 and 52 on the image; every other page of Muirhead cited in this episode as IMG was read on the image by the Watt agent of this chapter, and as OCR where marked)",
    "(IMG; pp. 19 to 23 and 52 were seen on the image; every other page of Muirhead cited in §6.2 as IMG was read on the image, and as OCR where marked)")
sub("2", "Ledger rows 6:L-W6-1 to 6:L-W6-22 (the rows for Watt); lives sheets 8.8 to 8.16.", "Evidence rows 6:L-W6-1 to 6:L-W6-22 (the rows for Watt); tie events 6:T-8.8 to 6:T-8.16.")
rnote("2", "62-4", "Watt to Sir Joseph Banks, Birmingham, 12 April 1784, Muirhead 1846, p. 52 (IMG). The page heading is \"MR. WATT TO SIR JOSEPH BANKS\" with the date \"Birmingham, 12th April, 1784\", and the page opens with \"Sir,\". An earlier list of the record named this letter as a letter to De Luc; the page shows that it is to Banks. The letter of 12 April 1784 to De Luc (p. 51) is a different letter. The other quotations of the paragraph on the four marks are as recorded (pp. 48, 49, 53, and the letters of 2 and 5 May 1784); those pages were not opened again. Letters of 29 April, 2 May and 23 June 1783: pp. 25 to 27 and 30 to 31, OCR. Type D.")
sub("2", "Pages 336 to 345: the Watt agent's reading (EVIDENCE.md, Part 11, §1.5); p. 341 to 344 checked on the OCR of the same scan.",
    "Pages 336 to 345 were read on the image; pp. 341 to 344 were also checked on the OCR of the same scan.")
sub("2", "are on p. 350, not on p. 351 as the frame has it;", "are on p. 350, not on p. 351;")
sub("2", "(p. 349, IMG), and the frame has \"owner not named\".", "(p. 349, IMG).")
sub("2", "the writer of this episode read the images of pp. 424 to 426; the OCR of pp. 421, 428, 431; the Watt agent's reading for pp. 398, 416, 427 and 434).",
    "the images of pp. 424 to 426 were read, and the OCR of pp. 421, 428 and 431; pp. 398, 416, 427 and 434 were read on the image). Type D for the prints; type H for Muirhead's correction of the date.")

# ======================================================================= 6.3
sub("3", "Join 6.2 to 6.3: `ch06/CH06-FRAME.md` Part 3 (two dates only: 23 June 1783 and 24 June 1783). ",
    "The join of §6.2 to §6.3 is two dates only, 23 June 1783 and 24 June 1783. ")
sub("3", "The ledger records that on Saturday 7 June 1783,", "The biography of Cavendish by Jungnickel and McCormmach reports, from Blagden's diary (type H quoting D, OCR), that on Saturday 7 June 1783,")
sub("3", "The ledger row L-V6-1 and the lives sheet write \"at the Arsenal\", and no page read for this episode gives a source for that place;",
    "Some lists of the events write \"at the Arsenal\", and no page read gives a source for that place;")
sub("3", " This agrees with the plan's note L-S6-4.", "")
sub("3", "(p. 452; IMG, in the report of the Lavoisier sources)", "(p. 452; IMG)")
sub("3", "The lives sheet says that the Académie met on Wednesdays and Saturdays.", "The record of this chapter says that the Académie met on Wednesdays and Saturdays (no register was opened).")
sub("3", "(p. 478; the lives sheet and the Lavoisier report, IMG)", "(p. 478; IMG)")
sub("3", "(the last two quotations as read in the frame; M46 pp. 71 to 72)", "(the last two quotations as recorded; M46 pp. 71 to 72)")
sub("3", "(p. 453; IMG, in the report of the Lavoisier sources)", "(p. 453; IMG)")
sub("3", "(the words in quotation marks are the ledger row's, not checked on the page)", "(the words in quotation marks are as recorded and were not checked on the page)")
sub("3", "Ledger rows 6:L-S6-1 to L-S6-2 and lives sheet of Lavoisier 1776 to 1793 (`LIVES.md` 1228 to 1266).", "Evidence rows 6:L-S6-1 to L-S6-2.")
sub("3", "Four marks: lives sheet of Lavoisier 1776 to 1793 (`LIVES.md` 1228 to 1266) and ledger rows 6:L-S6-1 to L-S6-10.", "Four marks: evidence rows 6:L-S6-1 to L-S6-10.")
sub("3", "the quotation is given with its ellipsis as the frame has it)", "the quotation is given with its ellipsis as recorded)")
sub("3", " Lives 4.1.", "")
sub("3", "LEDGER.md line 7405: 7 June 1783", "7 June 1783")
sub("3", "Tie event 8.1 (`LEDGER.md` 7305: \"24 June 1783 experiment at the Arsenal (type D, both sides)\"; the place is not confirmed, see note 63-8).",
    "Tie event 6:T-8.1: the experiment of 24 June 1783 (type D, both sides; the place is not confirmed, see note 63-8).")
rnote("3", "63-8", "Place: p. 472 has no place (IMG). \"At the Arsenal\" is in the list of events of the record (6:L-V6-1), and no page read gives a source for it. Type H at best.")
sub("3", "Tie rows: lives 8.1 (Blagden to Lavoisier), 8.11 (Lavoisier to Laplace: a joint act in Lavoisier's print), 8.18 (",
    "Tie events: 6:T-8.1 (Blagden to Lavoisier), 6:T-8.11 (Lavoisier to Laplace: a joint act in Lavoisier's print), 6:T-8.18 (")
note_add("3", "63-9", "Type D for the prints; type H for Thorpe's edition.")
sub("3", "uses the book's units table (Part 1 of the frame):", "uses the book's units table (the head of the chapter):")
sub("3", "Rozier p. 452 (heading; IMG in the report of the Lavoisier sources; 22 Nov. 1783 a Saturday)", "Rozier p. 452 (heading; IMG; 22 Nov. 1783 a Saturday)")
sub("3", "The Académie's schedule: lives sheet. 6:L-S6-7; 6:L-V6-5. The three dates are shown and none is chosen (plan decision 2).",
    "The Académie's schedule: not checked on a page. 6:L-S6-7; 6:L-V6-5. The three dates are shown and none is chosen.")
sub("3", "and, as earlier work of the frame, `code/ch06/units.py` §3. 6:L-S6-8.", "and, in the shared code, `code/ch06/units.py` §3. 6:L-S6-8. Type D.")
sub("3", "Pages 483 and 484 read on the page image for this episode. Pages 478 to 482 and 493 to 494: IMG in the report of the Lavoisier sources, not opened again for this episode. The 108 livres: p. 483 (IMG, seen for this episode).",
    "Pages 483 and 484 read on the page image. Pages 478 to 482 and 493 to 494: IMG, not opened again. The 108 livres: p. 483 (IMG, seen).")
note_add("3", "63-14", "Type D for the printed numbers.")
note_add("3", "63-15", "Type D.")
sub("3", "The lives sheet and the ledger dispute the \"1789\" of Wilson's text against 1786 (Wilson's note and M46 p. 71).",
    "The year of the letter is 1786 by Wilson's note and by M46 p. 71, not the \"1789\" of Wilson's text.")
sub("3", "Hist. Acad. 1781 p. 21 (IMG in the report of the Lavoisier sources).", "Hist. Acad. 1781 p. 21 (IMG).")
sub("3", "p. 21 IMG in the Lavoisier report)", "p. 21 IMG)")
note_add("3", "63-18", "Type D.")

# ======================================================================= 6.4
sub("4", "By time, §6.5 follows: the end of §6.5 follows §6.4 in the text, but §6.4 begins before 15 Jan. 1784 <!-- code: code/ch06/ep64_numbers.py §1 -->, the day on which Cavendish's paper was read, 205 days after the day of §6.3.",
    "By time, §6.5 follows: Cavendish's paper was read on 15 Jan. 1784 <!-- code: code/ch06/ep64_numbers.py §1 -->, 205 days after the day of §6.3, and Monge's runs of §6.4, from June to October 1783, are earlier than that reading.")
sub("4", "Join 6.3 to 6.4: `ch06/CH06-FRAME.md` Part 3 (Blagden's \"at least two months later\" and the Histoire's \"peu de temps après\").",
    "The join of §6.3 to §6.4 is Blagden's \"at least two months later\" and the Histoire's \"peu de temps après\".")
sub("4", "(IMG; `correspondenceof00wattrich`, leaf = page + 142 here; the page opened for this episode is p. 73 of the print)",
    "(IMG; `correspondenceof00wattrich`, leaf = page + 142 at p. 73; the page opened is p. 73 of the print)")
note_add("4", "64-1", "Type D for the prints; type R for Blagden's account of 1786.")
sub("4", "Lives 8.13 (judgements in print", "Tie event 6:T-8.13 (judgements in print")
sub("4", " Lives sheet of Monge (`LIVES.md` 1377 to 1393).", "")
note_add("4", "64-6", "Type D.")
sub("4", "; the earlier record had pp. 86 to 88 in OCR only", "")
note_add("4", "64-7", "Type D.")
sub("4", "(IMG in the report of the Lavoisier sources; EVIDENCE.md, report 11.3, B.2, `EVIDENCE.md` lines 26170 to 27152)", "(IMG)")
gsub(r",? in the report of the Lavoisier sources", "", k="4", n=2)

# ======================================================================= 6.5
sub("5", "(MS p. 119, in the reading of the agent who opened it; not compared again by the book)", "(MS p. 119, as read from Harcourt's reproduction of the note-book; not compared again by the book)")
sub("5", "is the inference of the agent who read the note-book; the book did not open it.", "is an inference from that reading of the note-book; the book did not open it.")
sub("5", "(the reading of the agent who opened it; the page was not seen by the book)", "(as read from Harcourt's reproduction; the page was not seen by the book)")
sub("5", "through the lives sheet (6:lives 8.16; type H; the book was not opened)", "through tie event 6:T-8.16 (type H; the book was not opened)")
sub("5", "The print of 1784 says that \"all the foregoing experiments, on the explosion of inflammable air with common and dephlogisticated airs, except those which relate to the cause of the acid found in the water, were made in the summer of the year 1781, and were mentioned by me to Dr. Priestley, who in consequence of it made some experiments of the same kind, as he relates in a paper printed in the preceding volume of the Transactions\" (p. 134; type R,",
    "The print of 1784 says that the foregoing experiments, except those on the cause of the acid, \"were made in the summer of the year 1781\" (p. 134; quoted in full in §6.1; type R,")
sub("5", "(opened and read by the writer of the episode)", "(opened and read)")
sub("5", " The six rows are also in the table of trials of the Cavendish report (6, section 5.3).", "")
rnote("5", "65-8", "Cavendish's note-book MS p. 119, as read from Harcourt's reproduction (1840); the book did not open the page. Type D for the note-book.")
sub("5", "is the reading of the Cavendish agent; not seen.", "is as read from Harcourt's reproduction; not seen.")
note_add("5", "65-12", "Type D.")
sub("5", "(the ledger records IMG for the year)", "(IMG is recorded for the year)")
sub("5", "the frame of this chapter wrote \"succeed\" and the page image reads \"proceed\"", "a transcription reads \"succeed\" and the page image reads \"proceed\"")
sub("5", "Lives, tie events 8.16 (Cavendish and Blagden) and 8.19 (", "Tie events 6:T-8.16 (Cavendish and Blagden) and 6:T-8.19 (")
note_add("5", "65-24", "Type D for the documents named.")

# ======================================================================= 6.6
sub("6", "(translation in Muirhead): \"I was the principal instrument through which the first news of the discovery that had been already made was communicated to Mr. Lavoisier.\" In the spring of 1783 Cavendish",
    "(translation in Muirhead; his first sentence, \"I was the principal instrument ...\", is quoted at (6.82)): In the spring of 1783 Cavendish")
sub("6", "each comes from a saved script.", "each comes from saved code.")
sub("6", "and the report of Kirwan (13 December 1783)", "and the letter of Kirwan (13 December 1783)")
sub("6", "Lives sheet, Blagden (6:L-V6-23).", "Evidence row 6:L-V6-23 (Blagden).")
sub("6", "IMG for p. 329 (the ledger), OCR for the rest.", "IMG for p. 329, OCR for the rest.")
sub("6", "OCR with accents restored by the writer for the rest.", "OCR with accents restored for the rest.")
sub("6", "OCR with accents restored by the writer.", "OCR with accents restored.")
sub("6", "IMG for the ledger's check of p. 332 (and p. 356), OCR here.", "IMG for p. 332 (and p. 356), OCR for the rest.")
gsub(r"Lives tie event (8\.\d+)", r"Tie event 6:T-\1", k="6", n=5)
sub("6", "Watt to Kirwan, 1 Dec. 1783, Muirhead 1846 pp. 37 to 38; type D; OCR. Tie event 6:T-8.6.", "Watt to Kirwan, 1 Dec. 1783, Muirhead 1846 pp. 37 to 38; type D; OCR. Tie event 6:T-8.6.")

# ======================================================================= 6.7
sub("7", "The frame of this chapter and the report that preceded it describe four experiments, E1 to E4, and this section follows what the pages 276 to 281 print about them.",
    "The memoir describes four experiments, E1 to E4, and this section follows what pages 276 to 281 print about them.")
sub("7", "(p. 277; ledger L-S6-9)", "(p. 277)")
sub("7", "(p. 281, IMG; L-S6-10)", "(p. 281, IMG)")
sub("7", "[assumption: 12.5 is the ratio of the check script of the report, not a number printed in the memoir]", "[assumption: 12.5 is a ratio assumed for the check, not a number printed in the memoir]")
sub("7", "(p. 276; the check script of the report had it as an assumption, the page being missing from the record)", "(p. 276; an earlier check had taken it as an assumption because the page had not been read)")
sub("7", "(Mém. 1781 p. 473; L-S6-4; IMG as given by the ledger, not opened again)", "(Mém. 1781 p. 473; IMG, not opened again)")
sub("7", "The ledger row adds that p. 473 states the objection", "The record adds that p. 473 states the objection")
sub("7", "a plan for reverberators of Dec. 1783", "a design for reverberators of Dec. 1783")
sub("7", "(an OCR search, L-S6-32)", "(an OCR search)")
sub("7", "(tome 1 p. 100; L-S6-13)", "(tome 1 p. 100)")
sub("7", "tome 1 p. 87 (L-S6-11) sends", "tome 1 p. 87 sends")
sub("7", "as given by the ledger and the frame with the label IMG; p. 468 was not opened again for this episode.", "with the label IMG as recorded; p. 468 was not opened again.")
sub("7", " Join row 6.6 to 6.7 of CH06-FRAME Part 3.", "")
sub("7", "\"Winter 1783 to 1784\" is the frame's reading and an inference.", "\"Winter 1783 to 1784\" is an inference of this book.")
note_add("7", "67-2", "Type D for the printed Histoire; the dating is an inference.")
sub("7", "(the ledger gives IMG for p. 485; not opened again)", "(IMG is recorded for p. 485; not opened again)")
sub("7", "named by the ledger row, was not opened.", "named in the record, was not opened.")
sub("7", "The \"21 Feb. 1784\" of the old brief is on no page read (CH06-FRAME Part 4.1, item 1).", "A date \"21 Feb. 1784\" that was given earlier is on no page read.")
note_add("7", "67-6", "Type D for the printed values.")
sub("7", "(the ledger had OCR for p. 277 and IMG for the numbers on pp. 276 and 278 to 281)", "(OCR for p. 277; IMG for the numbers on pp. 276 and 278 to 281)")
sub("7", "the check script of the report had it as an assumption because the page was not recorded (CH06-FRAME Part 4.6, item 19).", "an earlier check had it as an assumption because the page had not been read.")
note_add("7", "67-8", "Type D for p. 276.")
note_add("7", "67-19", "Type D for the printed share.")
note_add("7", "67-21", "Type D for p. 281.")
sub("7", "(IMG as given by the ledger; not opened again for this episode): 6:L-S6-4; the note of 6:L-S6-10.", "(IMG; not opened again): 6:L-S6-4 and 6:L-S6-10.")
note_add("7", "67-23", "Not a claim about the past: the derivation is by this book.")
note_add("7", "67-24", "Not a claim about the past: the reconstruction is by this book.")
sub("7", "The note of the ledger names an alcohol memoir", "The record names an alcohol memoir")
note_add("7", "67-25", "Type D for the volume searched.")
sub("7", "(IMG as given by the ledger, image n136)", "(IMG, image n136)")
note_add("7", "67-27", "Type D for the dates of the Royal Society; type H for Grimaux.")

# ======================================================================= 6.8
sub("8", "(pp. 150 and 152; OCR; L-C6-14)", "(pp. 150 and 152; OCR)")
sub("8", "IMG as recorded in L-V6-6, not opened again for this episode)", "IMG, not opened again)")
sub("8", "(the outline is the frame's, from English Wikipedia and Grimaux; no register was opened)", "(the outline is from English Wikipedia and Grimaux; no register was opened)")
sub("8", "(as given by the frame; p. 121 not opened again)", "(as recorded; p. 121 not opened again)")
sub("8", "The frame had attributed those words to Watt's letter; the page image shows that they are Muirhead's narrative,", "Those words are not from Watt's letter; the page image shows that they are Muirhead's narrative,")
sub("8", "(p. 379, IMG; L-C6-13)", "(p. 379, IMG)")
sub("8", "(pp. 137 and 140; L-C6-7, L-C6-8)", "(pp. 137 and 140)")
sub("8", "The page image disagrees with the frame on one point: the 1/120 is of \"the bulk of the phlogisticated air let up into the tube\", not of the original air.",
    "On one point the page image is exact: the 1/120 is of \"the bulk of the phlogisticated air let up into the tube\", not of the original air.")
sub("8", "the frame gives Blagden's letter to Banks of 31 July 1785 from Kew, which calls", "Blagden's letter to Banks of 31 July 1785 from Kew calls")
sub("8", "(as given by the frame; JM pp.", "(as recorded; JM pp.")
sub("8", "The page image disagrees with the frame on one detail: after \"1160\"", "On one detail the page image is exact: after \"1160\"")
sub("8", "IMG as recorded in EVIDENCE for the running head", "IMG for the running head")
sub("8", " has no letter between Watt and Cavendish (EVIDENCE).", " has no letter between Watt and Cavendish.")
sub("8", "the year 1786 is the ledger's (L-V6-24) and was not found on p. 399.", "the year 1786 comes from a list of events and was not found on p. 399.")
sub("8", "(the ledger note says that Wilson calls this passage the third interpolation, 6:L-C6-12)", "(Wilson calls this passage the third interpolation, 6:L-C6-12)")
sub("8", "Quotes labelled OCR in the ledger; the page image was not opened again for this episode.", "Quotes labelled OCR are OCR; the page image was not opened again.")
sub("8", " (CH06-FRAME, supporting persons)", "")
sub("8", "the sentence and the caution on later additions are the frame's, CH06-FRAME Part 2.", "the sentence and the caution on later additions are as recorded.")
sub("8", "(GRX leaf 155, IMG as recorded by the ledger; not opened again)", "(Grimaux leaf 155, IMG; not opened again)")
sub("8", "The outline of the life: the frame, CH06-FRAME Part 2 (SEC for Wikipedia; Grimaux pp. 121 and 123, H, not opened again for this episode). Setback and the Essonnes date 26 to 27 Oct. 1788: as the frame gives; the source is in §6.9.",
    "The outline of the life: SEC for Wikipedia; Grimaux pp. 121 and 123, H, not opened again. Setback and the Essonnes date 26 to 27 Oct. 1788: the source is in §6.9.")
sub("8", "(the ledger gave leaf 432 for p. 399; p. 399 is on image index 431)", "(a leaf of 432 was recorded for p. 399; p. 399 is on image index 431)")
sub("8", "The frame's \"5 3/5\" is not on the page.", "The \"5 3/5\" is not on the page.")
sub("8", "(§B of the script)", "(§B of the saved code)")
sub("8", "The frame has the 1/120 as \"of the original\"; the page has", "The 1/120 is not \"of the original\" air; the page has")
note_add("8", "68-13", "Type D.")
sub("8", "as given by the frame, from Jungnickel and McCormmach", "as recorded, from Jungnickel and McCormmach")
sub("8", " (the frame gave 186)", "")
gsub(r"; EVIDENCE\.md, section \"[^\"]*\"", "", k="8", n=3)
sub("8", "the frame has \"1160°\"", "an earlier transcription has \"1160°\"")
sub("8", "(OCR text compared with the page image by the earlier agent; IMG as recorded there; not opened again)", "(OCR text compared with the page image; IMG; not opened again)")
sub("8", "image index 418 for this page, the frame and the ledger had leaf 419)", "image index 418 for this page; an earlier list had leaf 419)")
sub("8", " The Watt Correspondence of 1846: EVIDENCE.md, anchor sources of section 2.", "")
sub("8", "The \"1786\" of the frame and the ledger was not found on p. 399.", "A year \"1786\" that the record carries was not found on p. 399.")
rnote("8", "68-21", "The Essonnes date: the source is in §6.9. Intervals and the weekday of 26 Oct. 1788: `code/ch06/ep68_cavendish1785.py` §D. Grimaux p. 123: see note 68-5. Type H for Grimaux.")

# ======================================================================= 6.9
sub("9", "the book has no life sheet for her.", "the book has no account of her life beyond those rows.")
sub("9", "or a number computed by `code/ch06/ep69_numbers.py`.", "or a number computed by saved code <!-- code: code/ch06/ep69_numbers.py -->.")
sub("9", "Chapter 9, \"elements and compounds by weight\", takes the weights of elements and compounds as its subject.",
    "Chapter 9 (\"Dalton: gases, vapours and the weights of atoms\") takes the weights of elements and compounds into its subject.")
sub("9", "is \"read 18 June 1783\" in the chapter list of this book.", "is \"read 18 June 1783\" in this book's outline of chapter 7.")
sub("9", "asks the question of its entry in the chapter list:", "asks the question of its outline:")
sub("9", "(as transcribed in step 5)", "(as transcribed)")
sub("9", "ledger rows 6:L-C6-3, L-V6-14 to L-V6-16; lives 8.3 to 8.5, 8.14 to 8.16.", "evidence rows 6:L-C6-3, L-V6-14 to L-V6-16; tie events 6:T-8.3 to 6:T-8.5 and 6:T-8.14 to 6:T-8.16.")
sub("9", "Lives sheet 8.14 (Berthollet).", "Tie event 6:T-8.14 (Berthollet).")
sub("9", "ledger, IMG of step 6; the images were not opened again for this episode); ledger rows", "IMG; the images were not opened again); evidence rows")
sub("9", "which this episode did not use); Table VIII p. 263 (IMG of step 6; not opened again for this episode). Ledger rows",
    "which this section did not use); Table VIII p. 263 (IMG; not opened again). Evidence rows")
sub("9", "(frame, units table)", "(units table of the head)")
sub("9", " Lives 4.2 (Lavoisier); ledger row 6:L-S6-19; `code/ch06/step6-checks/` (the Traité scripts, 8 FLAG lines of the fermentation table).", " Evidence row 6:L-S6-19.")
sub("9", "The uncertainty is the writer's:", "The uncertainty is this book's:")
note_add("9", "69-12", "Type D for the printed numbers.")
rnote("9", "69-14", "The outline of chapter 7 of this book gives \"read 18 June 1783\" for the memoir of Lavoisier and Laplace; Laplace, *Oeuvres* X (1894) p. 149 has \"Lu à l'Académie le 18 juin 1783\" (OCR; type H, an edition of 1894). 18 June 1783 was a Wednesday <!-- code: code/ch06/ep69_numbers.py §4 -->. The link of this paragraph to chapters 7 and 9 is the design of this book. No document of this chapter makes it. The Traité's table of simple substances was not opened for this chapter.")

sub("9", "(chapter 5, `ch05-lavoisier.md`; not reopened)", "(as read for chapter 5; not reopened)")
sub("9", "Watt is not named in any of the Lavoisier sources opened for this chapter", "Watt is not named in any text of Lavoisier opened for this chapter")
sub("2", "This writer did not see it as a whole.","It was not seen as a whole.")
sub("3", "(p. 479; the Lavoisier report, IMG)", "(p. 479; IMG)")
sub("3", "(pp. 493 to 494; the Lavoisier report, IMG)", "(pp. 493 to 494; IMG)")
sub("3", "the numbers from the report of the Lavoisier sources, IMG;", "the numbers, IMG;")
sub("3", "Rozier p. 453 (IMG, in the report of the Lavoisier sources).", "Rozier p. 453 (IMG).")
sub("4", "The earlier record of this chapter says the concession was not found in Lavoisier's own print; the page image of p. 474 shows it.",
    "The concession is in Lavoisier's own print; the page image of p. 474 shows it.")
sub("4", "The earlier record had read a \"1/5\" for the loss in Volta's eudiometer on pp. 85 to 86 from the OCR; the page image of p. 86 shows \"un quart\" for the nitrous test, and this book uses the image.",
    "The OCR text of pp. 85 to 86 reads a \"1/5\" for the loss in Volta's eudiometer; the page image of p. 86 shows \"un quart\" for the nitrous test, and this book uses the image.")
sub("6", "OCR search by the Lavoisier report of the *Mémoires*", "OCR search of the *Mémoires*")
sub("2", "is the content of the report of Lavoisier and Laplace, which","is the content of the memoir of Lavoisier and Laplace, which")
sub("6", "the writer restored them, and the note says \"OCR\".", "the accents were restored here, and the note says \"OCR\".")

# ---- generic edits, applied last (the specific edits above name the original text)
sub("1", "The text of 6.1 does not say", "The text of §6.1 does not say")
gsub(r"\b[Ss]ection (6\.[1-9])\b", r"§\1")
gsub(r"^- (6\.[1-9]): ", r"- §\1: ", k="1", n=9, flags=re.M)
gsub(r"\bepisodes\b", "sections")
gsub(r"\bEpisodes\b", "Sections")
gsub(r"\bepisode\b", "section")
gsub(r"\bEpisode\b", "Section")
gsub(r"\b[Ee]pisodes? (6\.\d+)", r"§\1")                                                       # a section pointer
gsub(r"\[(units|ep\d+_[a-z0-9_]+)\.py (§[^\]]+)\]", r"<!-- code: code/ch06/\1.py \2 -->")     # saved code, as in chapters 1 to 5
gsub(r" for this episode\b", "")                                                                 # a working remark
gsub(r"\bthis episode\b", "this section")
gsub(r"\bThis episode\b", "This section")
gsub(r"\b[Ll]edger (rows?) ", lambda m: ("Evidence " if m.group(0)[0] == "L" else "evidence ") + m.group(1) + " ")
gsub(r"\bledger (6:L-)", r"evidence row \1")
# EDITS-END

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = "## 6.1 London and Birmingham, 1781 to 1783. A closed copper flask, and an eudiometer"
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


parts_joined = re.sub(r"\*\*\((6\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(6\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(6\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n(stub)\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^60-n], then sections [^6k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter
for k in KEYS:
    src = (ROOT / "ch06" / f"ep6{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        assert out.count("\\tag{%s}" % t) == 1, ("tag", t)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)

if FORCE or not OUT.exists():
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; PASS")
else:
    cur = OUT.read_text(encoding="utf-8")
    same = "identical to the file" if cur == out else "differs from the file (links, figures or repairs were added after assembly)"
    print(f"{OUT} exists and was not changed. Assembly in memory: {len(all_notes)} note definitions, "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; {same}; PASS")
