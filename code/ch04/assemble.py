"""Assemble ch04/chapter04.md from the 11 episode drafts (ep41.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch04/assemble.py [--force]

Adapted from code/ch03/assemble.py. Order: chapter head (ep41.md up to "## 4.1": Years, Places, Persons,
the question, results from outside, results proved, Units), episodes 4.1 to 4.11, the hand-written end
matter (Notation of the chapter N1 to N6, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict",
"Which hand wrote each number" and "Uncertainty" are moved into the Notation of the chapter as N1 to N4
(first build only: they are then part of the hand-written end matter).
Every edit of step 8 (joins, duplicates, headings, internal citations, errors of fact that the episode
writers could not see across episodes) is an (old, new) pair below; each asserts its count, so a draft
that changes makes the script stop. The drafts, the frame and chapters 1 to 3 are read only.
The hand-written end matter is kept from the existing chapter04.md between the two END MATTER markers.
Without --force the script never overwrites chapter04.md: it builds the text in memory, runs every
assertion and compares the result with the file (prints PASS in both cases).
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch04" / "chapter04.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 12)]
EP = {k: (ROOT / "ch04" / f"ep4{k}.md").read_text(encoding="utf-8") for k in KEYS}
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in episode k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:90])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def span(k, a, b, new):
    """Replace the text from anchor a through anchor b (inclusive) in episode k; a must occur once."""
    assert EP[k].count(a) == 1, (k, a[:60])
    i = EP[k].index(a)
    j = EP[k].index(b, i) + len(b)
    EP[k] = EP[k][:i] + new + EP[k][j:]
    LOG.append(k)


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in episode k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])
    LOG.append(k)


def gsub(pat, rep, k=None, n=None):
    """Regex replacement in one episode (k) or in all; n = expected total number of replacements."""
    tot = 0
    for kk in ([k] if k else KEYS):
        EP[kk], c = re.subn(pat, rep, EP[kk])
        tot += c
    if n is not None:
        assert tot == n, (pat, tot, n)
    LOG.append(k or "all")
    return tot


# ---------------------------------------------------------------- 0. leading comments of each draft
for k in KEYS:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start() if k != "1" else 0
    if k != "1":
        EP[k] = EP[k][first:]
assert EP["1"].startswith("<!-- ep41.md.")
EP["1"] = EP["1"].split("\n", 1)[1].lstrip("\n")
sub("1", "## Chapter 4. Watt: steam measured and the separate condenser", "# Chapter 4. Watt: steam measured and the separate condenser")

# ---------------------------------------------------------------- 1. edits
# EDITS-BEGIN
# ---- 1a. generic edits over all drafts
gsub(r"\b[Ee]pisodes? (4\.\d+)", r"§\1")                                   # a section pointer
gsub(r"\[units\.py (§[^\]]+)\]", r"<!-- code: code/ch04/units.py \1 -->")    # saved code, as in chapters 1 to 3
gsub(r"image seen at step 6", "image seen")
gsub(r"page images read in step 6", "page images read")
gsub(r"page image read in step 6", "page image read")
gsub(r" \(4:L-X4-\d+\)", "")                                                # ledger ids stay out of the body
gsub(r" \(4:T4-\d+(?: to T4-\d+)?(?:, 4:T4-\d+)*\)", "")                     # tie ids stay out of the body

# ---- 1b. the chapter head (ep41.md)
sub("1", "(1718 – 1794; a life sheet)", "(1718 – 1794)")
sub("1", "no tie with any person of the chapter was found, and Muirhead and Smiles do not name him).[^40-3]",
    "no tie with any person of the chapter was found; Muirhead 1858 and Smiles do not name him, the case texts of Muirhead 1854, vol. 3, do not name him, "
    "and Muirhead 1854, vol. 2, names him only in letters of 1811 and one more letter, which are not case documents; the record does not say what those letters hold about him).[^40-3]")
note_add("1", "40-3", "A web summary read in the first search says that Giddy testified in 1796; the list of witnesses of the trial of 16 Dec. 1796 (Muirhead 1858, p. 413, OCR) ends \"and others\", no document read names him as a witness, and the claim is not used.")
sub("1", "Chapter 3 ended with the heat of steam as a number per unit mass of water: 810 and 825 for the steam of a still, 739 to 774 in the distillation of 9 October 1764. It wrote that those numbers",
    "Chapter 3 gave the heat of steam as a number per unit mass of water: 810 and 825 for the steam of a still, 739 to 774 in the distillation of 9 October 1764 (§3.8). In its last section it wrote that those numbers")
sub("1", "the seven tie events T-W1 to T-W7 of Black and Watt (not searched again)", "the seven dated events of Black and Watt of chapter 3 (not searched again)")
sub("1", "(read on p. vi of Watt's letter of 1814; the ledger row T-W5 carries \"15 Feb.\", a misreading of the OCR)",
    "(read on p. vi of Watt's letter of 1814 on the page image; an OCR text of that page reads 15 Feb., a misreading)")
sub("1", "(`ch02/chapter02.md` line 2364 and following)", "(the last paragraphs of §2.10)")
sub("1", "The plan's $Q$ for the weight of cold water is **not used**:", "The letter $Q$ is **not used** for the weight of cold water:")
sub("1", "The plan's $m(c)$ is **not used**: $m$ is Southern's constant", "The letter $m$ is **not used** for the mean pressure: $m$ is Southern's constant")
sub("1", "A doubtful glyph of a page is marked as the report marks it.", "A doubtful glyph of a page is marked as doubtful.")
sub("1", "- Black to Watt: 13 Feb. 1783 (page image) against 15 Feb. (OCR of the ledger row T-W5).", "- Black to Watt: 13 Feb. 1783 (page image) against 15 Feb. (a misreading of an OCR text of the page).")
sub("1", "the 25 Aug. of the step 5 note has no source.", "a date of 25 Aug. 1819 in an earlier summary has no source.")
sub("1", "Design 3.6 rule 6: the first method in the list that the source permits:",
    "A measured finding has four items: (1) the measurement equation, (2) the data, (3) the author's inference, in his words, (4) the uncertainty. The uncertainty uses the first method in the list that the source permits:")
sub("1", "Farey: the coal bushel of 2815 cubic inches, 84 lb; the chaldron of 36 bushels;", "Farey: the coal bushel of 2815 cubic inches, 84 lb; the chaldron of 36 bushels (also in Smeaton's own text, *Reports*, vol. 2, pp. 77 to 78);")
sub("1", "| Southern's densities (4.241) | (d) on the printed digits; the comparison with NIST | 1.03, 1.00, 1.01 of NIST |",
    "| Southern's densities (4.241) | (d) on the printed digits; the comparison with NIST | 1.032, 1.004, 1.012 of NIST's $v_g/v_f$ (the water at the heat of the steam); 0.981, 0.935, 0.931 of the like-for-like value (the water cold, 62.5 lb per cubic foot [assumption]), which is the comparison that §4.8 uses at (4.242) and (4.245) |")
sub("1", "| the three engines of 40, 20 and 10 horses | p. 145 | Robison's text with Watt's alteration | — | — |",
    "| the three engines of 40, 20 and 10 horses | p. 145 | Watt (italic: the whole of both paragraphs) | not dated | about 1814 |")
sub("1", "[^40-2]: Black: chapter 3, [^30-2] (26 Nov. 1799). Robison: Playfair's life (OCR), 1739 to Jan. 1805 (chapter 3, [^30-3]).",
    "[^40-2]: Black: chapter 3, note 30-2 (26 Nov. 1799). Robison: Playfair's life (OCR), 1739 to Jan. 1805 (chapter 3, note 30-3).")
sub("1", "Chapter 3, `ch03/chapter03.md` line 2160 (\"chapter 4 takes up that question with Watt at Birmingham, from his letter of 9 March 1780, Black's letter of 13 February 1783 and the quantities of §3.8\"), (3.181) line 1680, (3.188) line 1642.",
    "Chapter 3, `ch03/chapter03.md`, the last paragraphs of §3.10 (\"chapter 4 takes up that question with Watt at Birmingham, from his letter of 9 March 1780, Black's letter of 13 February 1783 and the quantities of §3.8\"); (3.181) and (3.188) are in §3.8.")

# ---- 1c. §4.1
sub("1", "Chapter 3 ended with two numbers for the heat in steam,", "Chapter 3 gave two numbers for the heat in steam (§3.8),")
sub("1", "the frame reads it as the steam of a stroke against the volume of the cylinder", "this book reads it as the steam of a stroke against the volume of the cylinder")
sub("1", "with no number; the plan of this chapter records no document before 1814 that relates to latent heat, and §4.6 returns to the quantity.",
    "with no number; §4.6 returns to the quantity.")

# ---- 1d. §4.2
sub("2", "(SymPy; the values are in the script) <!--", "(SymPy; the values are in saved code) <!--")
sub("2", "(The plan of this chapter and the report that it follows gave \"5 to 10 per cent below NIST at 60 to 130 °F\" for Table I; the page and the nine rows give the numbers above, and the plan is not used.)",
    "(An earlier reading gave \"5 to 10 per cent below NIST at 60 to 130 °F\" for Table I; the page and the nine rows give the numbers above, and the earlier reading is not used.)")
sub("2", "the frame dates the table before 1801 and the page does not date it", "the table is dated before 1801 by the date of Robison's articles, and the page does not date it")
sub("2", "rows read on the image at step 6 and not reopened", "rows read on the image and not reopened")
sub("2", "The plan and the frame of this chapter carried the date to the four points, and the book does not.", "An earlier reading carried the date to the four points, and this book does not.")

# ---- 1e. §4.3
sub("3", "§4.2 ended in 1773, with the discharge between Watt and Roebuck of 17 May 1773 and Watt's letter to Small of 17 August 1773.",
    "§4.2 ended in 1774; its documents of the time are the discharge between Watt and Roebuck of 17 May 1773 and Watt's letter to Small of 17 August 1773.")

# ---- 1f. §4.4
sub("4", "§4.3 ended with Boulton and Small at Birmingham: the offer of Roebuck of 28 November 1769 of one-third of the patent, and the replies of Small that Muirhead printed with the footnotes 10 October and 5 November 1769.",
    "§4.3 ended in 1770, after the offer of Roebuck of 28 November 1769 of one-third of the patent to Small and Boulton at Birmingham, and the replies of Small that Muirhead printed with the footnotes 10 October and 5 November 1769.")
sub("4", "that the report dates 31 January 1775", "that the OCR text dates 31 January 1775")
sub("4", "The date of 31 January is the report's reading of the heading of the letter, which is on a page that this book did not open on the image.",
    "The date of 31 January is read from the OCR text of the heading of the letter, which is on a page that this book did not open on the image.")
sub("4", " (REPORT 9.2 5f)", "")
sub("4", "which is Farey's own figure by the report.", "which is Farey's own figure as the record has it.")
sub("4", "from the data as the report gives them,", "from the data as the record gives them,")
sub("4", "The episode ends with a ledger of what it has:", "The episode ends with a list of what it has:")

# ---- 1g. §4.5
sub("5", "§4.4 ended with Smeaton at Soho, and with a saving of steam that Smeaton put at \"16 1/2 to 9 1/2\" for the new engine against the old. A second saving is the subject of this episode, and the first document that names it is a letter of Watt to Boulton of 19 November 1781.",
    "§4.4 ended with Smeaton at Soho and with Smeaton's calculation of 14 February 1775 for the Chacewater engine, \"16 1/2 to 9 1/2\" in bushels of coal an hour for a design against two older engines. That ratio is a saving of coal in a design; it is not a saving of steam and not a saving by Watt's condenser (§4.4). A saving of steam is the subject of this episode, and the first dated document that names it is a letter of Watt to Boulton of 19 November 1781.")
sub("5", "The record read has no document of Smeaton on it, and none of Watt on it that is dated before 19 November 1781.",
    "The record read has no document of Smeaton on it, and no dated document of Watt on it before 19 November 1781. One undated letter of Watt, in the run of 1769 of Muirhead 1858, p. 190, sets the principle out: steam is admitted until \"one-fourth of the distance between it and the next valve is filled with steam\" and then expands, and Muirhead writes that Watt had thought of it in 1767 \"but he here most clearly sets it forth\" (page image seen; the date of the letter is not printed on pp. 189 and 190; note 43-13).")
sub("5", "The date 1767 therefore rests on the editor's word, and the book keeps it as his claim.", "The date 1767 therefore rests on the editor's word, in both places, and the book keeps it as his claim.")
sub("5", "The lives sheet of Hornblower quotes from the letter of 24 June 1781 the stake that Watt named, \"Bankruptcy might ensue to both\"",
    "The stake that Watt named in the letter of 24 June 1781 was \"Bankruptcy might ensue to both\"")
sub("5", "The step 5 note and the brief had \"3 July\" for the enrolment; 3 July is the day of the signing, and the page image gives the fourth.",
    "An earlier note had \"3 July\" for the enrolment; 3 July is the day of the signing, and the page image gives the fourth.")
sub("5", "and it is the first document read that states Watt's claim to the principle.", "and it is the first dated document read that states Watt's claim to the principle.")
sub("5", "a document of Watt on the principle dated before 19 November 1781.",
    "a printed date for the letter of Muirhead 1858, p. 190, which sets out the principle; a dated document of Watt on the principle before 19 November 1781.")
note_add("5", "45-1", "The undated letter of Muirhead 1858, p. 190, with the one-fourth of the distance: see note 43-13 (page image seen; the date is not printed on pp. 189 and 190).")

# ---- 1h. §4.6
sub("6", "The ledger row T-W5 carries \"15 Feb.\" for it; that is a misreading of the OCR, and the page image gives the 13th.",
    "An OCR text of the page reads \"15 Feb.\" for it; that is a misreading, and the page image gives the 13th.")
sub("6", "Chapter 3 had handed the question to chapter 4 with three letters, and the first paragraph of this episode picks them up.",
    "Chapter 3 had handed the question to chapter 4 with three letters, and the next paragraph picks them up.")
sub("6", "**There are three dates for each of Watt's numbers**, as the plan of the chapter requires: the experiment, the note and the print.",
    "**There are three dates for each of Watt's numbers**: the experiment, the note and the print.")
sub("6", "the search of step 6 of Muirhead's volume 2, Smiles,", "a search of Muirhead's volume 2, Smiles,")
sub("6", "; the text is word for word in EVIDENCE.md REPORT 9.1 §3.2)", ")")
sub("6", "The page image of this episode agrees with the report in every cell.", "The page image agrees with the transcription of the record in every cell.")
sub("6", "The plan of the chapter had \"about 11\" for this sensitivity;", "An earlier estimate was \"about 11\" for this sensitivity;")
sub("6", "describes either (REPORT 9.1 §8).", "describes either.")
sub("6", "are the letters of 1780, 1782 and 1783 in the first paragraph, none of which has a number.", "are the letters of 1780, 1782 and 1783 in the Situation, none of which has a number.")

# ---- 1i. §4.7
sub("7", "§4.6 ends with documents of 1783: the experiment of that year in a vacuum, and Black's letter of 13 Feb. 1783, a Thursday",
    "§4.6 ends with the experiments of 1781 and of 1783 (the last one in a vacuum) and with a document of 1783, Black's letter of 13 Feb. 1783, a Thursday")

# ---- 1j. §4.8
sub("8", "the ledger transcribes it \"lefs\"", "the first transcription of the record has \"lefs\"")

# ---- 1k. §4.9
sub("9", "\"originally published in 1799\" by the report of step 6, were not found.", "\"originally published in 1799\" by a list of the record, were not found.")
sub("9", "Black's statement of 1796 to 1797, T-W6 (page image seen),", "Black's statement of 1796 to 1797 (page image seen),")

# ---- 1l. §4.10
sub("10", "(p. 161, OCR; p. 162, page image read by the steam agent of step 6)", "(p. 161, OCR; p. 162, page image read)")
sub("10", "It reports experiments on the pressure of steam \"made in 1797 and 1798\" (p. 174; page image seen), on the density",
    "It reports experiments on the pressure of steam, of which the postscript on p. 174 dates the low-pressure ones \"made in 1797 and 1798\" (page image seen; §4.2 gives the context and notes that the page does not date the four high-pressure points), on the density")
sub("10", "16 to 17 years older than the letter, for the pressure, and 11 years older", "16 to 17 years older than the letter, for the low-pressure experiments, and 11 years older")
sub("10", "in the passage that §4.6 cites, that Southern is \"inclined to conclude\" that \"the latent heat is a constant quantity, instead of the sum of the latent and sensible heats being so\" (the quotation is as the report gives it, and the note was written about 1814).",
    "that Southern is \"inclined to conclude\" that \"the latent heat is a constant quantity, instead of the sum of the latent and sensible heats being so\" (the page image of p. 10 was read for §4.6, note 46-5; the words \"inclined to conclude\" are as the transcription of the record gives them, and the note was written about 1814).")

# ---- 1m. §4.11
sub("11", " The 25 August of the notes of the plan has no source (Part 1 of the frame).", " A date of 25 August 1819 in an earlier summary has no source.")
sub("11", "the earlier frame of this chapter called the second \"Robison's text with Watt's alteration\", and the page image does not support it.",
    "an earlier reading called the second \"Robison's text with Watt's alteration\", and the page image does not support it.")
sub("11", "are in `code/ch04/ep411_sympy.py` §S1.", "are in saved code <!-- code: code/ch04/ep411_sympy.py §S1 -->.")
sub("11", "(SymPy, `code/ch04/ep411_sympy.py` §S3: the particular solution", "(SymPy, <!-- code: code/ch04/ep411_sympy.py §S3 -->: the particular solution")
sub("11", "A date and a name that the plan of this chapter carried, Southern in 1796, have no document in this record, and this episode does not print them.",
    "A date and a name, Southern in 1796 as the inventor of a drawing indicator, have no document in this record, and this episode does not print them.")
# ---- 1n. numbers that are values, and section pointers written as equation numbers
sub("1", "for the steam volume (4.8), and Watt's knowledge", "for the steam volume (§4.8), and Watt's knowledge")
sub("1", "table of ratings (4.7); a unit of sale", "table of ratings (§4.7); a unit of sale")
sub("1", "| (4.200) to (4.211) |", "| (4.200) to (4.216) |")
sub("1", "9 1/2 bushels (1.737);", "9 1/2 bushels (ratio 1.737);")
sub("1", "displacement of the piston at a full vacuum (4.11) |", "displacement of the piston at a full vacuum (§4.11) |")
sub("1", "a ratio of work for equal steam (1.375).", "a ratio of work for equal steam (ratio 1.375).")
sub("1", "a ratio of steam to cylinder (4.33) for an engine", "a ratio of steam to cylinder (ratio 4.33) for an engine")
sub("2", "The addition closes the gap at 74 °F (1.003) and at 189 °F (1.001)", "The addition closes the gap at 74 °F, where the ratio is 1.003, and at 189 °F, where it is 1.001")
sub("4", "| Smeaton, Hull, 1779 (4.96) |", "| Smeaton, Hull, 1779 **(4.96)** |")
sub("4", "| Hawkesbury, 1778 (4.97) |", "| Hawkesbury, 1778 **(4.97)** |")
sub("4", "| Long Benton (4.98), a Newcomen", "| Long Benton **(4.98)**, a Newcomen")
sub("8", "about a steam carriage (4.7) he wrote", "about a steam carriage (§4.7) he wrote")
sub("9", "39 Geo. III, in the report)", "39 Geo. III, in the law report)")
sub("11", "a different one (§4.329 below)", "a different one ((4.329) below)")
# ---- 1q. a duplicate quotation: the head keeps a pointer, and §4.2 keeps the words
sub("1", "\"came to my hands about this time; but I had not the pleasure of meeting the author until long afterwards\" (Watt's note p. 31 foot, type R). No tie",
    "Watt's note (p. 31 foot, type R) says that the treatise came to his hands \"about this time\" and that he met the author \"long afterwards\" (§4.2 gives the sentence). No tie")
# ---- 1p. a rounding: 16.5 / (227/24) = 1.74449, which is 1.744 (the saved code tests it with a tolerance of 0.0001 about 1.7445)
sub("4", "With the unrounded 227/24 the ratio is 1.745", "With the unrounded 227/24 the ratio is 1.744")
# ---- 1o. a value that §4.8 and §4.10 read differently (the page image decides)
sub("10", "with 150.7 cubic inches discharged in a stroke and 1.7 for the dead space (p. 161, OCR; p. 162, page image read); the bore that the OCR gives, \"about 9*16 inches\", is not resolved, and the book prints no bore.",
    "in a cylinder of \"about 3.16 inches\" in diameter with a piston rod of 0.86 inch, so that 130.7 cubic inches were discharged in a stroke, and 1.7 cubic inches were the dead space (pp. 161 and 162, page images read; §4.8 gives the words and the check; an OCR text reads 150.7 cubic inches and a bore of \"about 9*16 inches\", which are misreadings).")
# EDITS-END

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
e1 = EP["1"]
SPLIT = "## 4.1 Glasgow, 1736 to 1765."
assert e1.count(SPLIT) == 1
head, rest = e1.split(SPLIT, 1)
EP["1"] = SPLIT + rest
assert head.count("<!-- Notes of Part 1 -->") == 1
head_main, head_notes = head.split("<!-- Notes of Part 1 -->")


def hsec(text, title):
    """Text of the head section '### title' up to the next '### ' heading (or the end of the text)."""
    assert text.count("### " + title) == 1, title
    t = text.split("### " + title, 1)[1]
    t = re.split(r"\n### ", t, maxsplit=1)[0]
    return t.strip("\n")


T_NOT, T_CON, T_HAND, T_UNC = ("Notation of the chapter", "Values that conflict",
                               "Which hand wrote each number (the volume of 1822)",
                               "Uncertainty: the method for each measured finding")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_hand = hsec(head_main, T_HAND)
sec_uncert = hsec(head_main, T_UNC)
for t in (T_NOT, T_CON, T_HAND, T_UNC):
    s = head_main.index("### " + t)
    m = re.search(r"\n### ", head_main[s + 4:])
    e = s + 4 + m.start() + 1 if m else len(head_main)
    head_main = head_main[:s] + head_main[e:]
head_main = head_main.rstrip() + "\n"
assert "**Table of symbols.**" in sec_notation
n1_rules, n2_table = sec_notation.split("**Table of symbols.**", 1)
n1_rules = n1_rules.replace("**Rules.**", "").strip("\n")
n2_table = n2_table.strip("\n")


# ---------------------------------------------------------------- 3. split notes, concatenate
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


all_notes = []
hb, _ = split_notes(head_main)
_, hn = split_notes(head_notes)
parts = [hb.strip()]
all_notes += hn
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


parts_joined = re.sub(r"\*\*\((4\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(4\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(4\.\d+[a-z]?\)\*\*", parts_joined))
# the chapter keeps a bold label of a number that is also a \tag only once more (as in chapters 2 and 3)

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict + "\n\n**Which hand wrote each number (the volume of 1822).**\n\n" + sec_hand +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n(stub)\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^40-n], then sections [^4k-n], [^410-n] and [^411-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter
for k in KEYS:
    src = (ROOT / "ch04" / f"ep4{k}.md").read_text(encoding="utf-8")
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
