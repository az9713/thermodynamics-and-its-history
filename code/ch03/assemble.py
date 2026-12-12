"""Assemble ch03/chapter03.md from the 10 episode drafts (ep31.md holds the chapter head).
Usage (from ROOT): python -X utf8 code/ch03/assemble.py [--force]

Adapted from code/ch02/assemble.py. Order: chapter head (ep31.md up to "## 3.1": Years, Places, Persons,
the question, results from outside, results proved, Units), episodes 3.1 to 3.10, the hand-written end
matter (Notation of the chapter, Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict" and
"Uncertainty" are moved into the Notation of the chapter as N1 to N4 (first build only: they are then part
of the hand-written end matter).
Every edit of step 8 (joins, duplicates, headings, symbols, internal citations, frame errors) is an
(old, new) pair below; each asserts its count, so a draft that changes makes
the script stop. The drafts, the frame and chapters 1 and 2 are read only.
The hand-written end matter is kept from the existing chapter03.md between the two END MATTER markers;
without --force the script refuses to run when chapter03.md exists. If chapter03.md does not exist, the
end matter is seeded from the head sections and a stub (to be written by hand).
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch03" / "chapter03.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
if OUT.exists() and "--force" not in sys.argv:
    sys.exit(f"{OUT} exists. Use --force to rebuild it (the end matter between the markers is kept).")
kept = None
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
EP = {k: (ROOT / "ch03" / f"ep3{k}.md").read_text(encoding="utf-8") for k in KEYS}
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
# ep31: drop its first comment line, make the chapter title a level-1 heading
assert EP["1"].startswith("<!-- ep31.md.")
EP["1"] = EP["1"].split("\n", 1)[1].lstrip("\n")
sub("1", "## Chapter 3. The degree and the quantity of heat", "# Chapter 3. The degree and the quantity of heat")

# ---------------------------------------------------------------- 1. edits (joins, duplicates, internal citations, frame errors)
# EDITS-BEGIN
# ---- 1a. generic edits over all drafts
# "episode 3.k" in the text is a section pointer
gsub(r"\b[Ee]pisodes? (3\.\d+)", r"§\1")
# a saved script of the units file is named in a code comment, as in chapters 1 and 2
gsub(r"\[units\.py (§[^\]]+)\]", r"<!-- code: code/ch03/units.py \1 -->")

# ---- 1b. frame errors applied in the head (the writers of the sections fixed their own section)
sub("1", "3.9: three finders of the heat that melts snow, and seven values.", "3.9: three finders of the heat that melts snow, and ten values.")
sub("1", "Strasbourg (the printer of the *Hydrodynamica*)", "Strasbourg (the publisher of the *Hydrodynamica*; its printer, Decker, was at Basel)")
sub("1", "Letters: Muirhead 1854, vol. 2, pp. 118 to 120 (IMG).", "Letters: Muirhead 1854, vol. 2, pp. 117 to 120 (IMG).")
sub("1", " The Enquiry's title on the title page is read as OCR (E-lines 15668, 16036); the plan's \"General Principles\" is wrong (4.1).", " The Enquiry's title on the title page is read as OCR.")
sub("1", " (CH03-PLAN §4, decision 2)", "")
sub("1", "(E-lines 16820 to 16873)", "(*Phil. Trans.* 22, pp. 824 to 828, IMG)")
sub("1", "| (3.170) to (3.177) | $L_s = (212-50)\\tau_2/\\tau_1$; Black's 810, 833, 726 and 752; the mean of his three results is 796.7, not \"about 810\" |",
    "| (3.170) to (3.177) | $L_s = (212-50)\\tau_2/\\tau_1$; Black's 810, 833, 726 and 752; the mean of his three results is 796.7; the printed \"about 810\" is the average of further experiments, with no number printed |")
sub("1", "\"an average to about 810\" | p. 158 (the mean of the three printed results is 796.7) | R | IMG |",
    "\"an average to about 810\" | p. 158: the average of \"further experiments\", with no number printed (the mean of the three printed trials is 796.7) | R | IMG |")
sub("1", "each conversion in this table is computed in `code/ch03/units.py` §0, or is printed", "each conversion in this table is computed by a saved script <!-- code: code/ch03/units.py §0 -->, or is printed")
sub("1", "Design 3.6 rule 6: the first method in the list that the source permits:",
    "A measured finding has four items: (1) the measurement equation, (2) the data, (3) the author's inference, in his words, (4) the uncertainty. The uncertainty uses the first method in the list that the source permits:")
sub("1", "±½ grain on each weight. Black explains the 10-grain shortfall of p. 176 as losses in the handling (p. 179), not by a measurement |",
    "±½ grain on each weight. Black calls the 3 oz run an \"imperfect experiment\" (p. 174) and puts the smaller acid taken by calcined magnesia to \"fixed earth\" carried off by the air and water (p. 179); neither is a measurement |")
sub("1", "the doubt marks of the report |", "the doubt marks of the transcription |")
sub("1", "The frame adds, for each table, a modern end check [assumption:", "A modern end check for each table [assumption:")
sub("1", "Chapter 2, (2.125) and its note [^26-32]: Amontons", "Chapter 2, (2.125) and its note 26-32: Amontons")
# the ice values are tabulated once, at (3.218); the head table points to it (done in the notation block below)

# ---- 1c. joins and duplicates
sub("1", "the metadata of the scan gives 1722 and this book's working list gives 1723, so the year is open",
    "the metadata of the scan gives 1722 and a second reading gives 1723, so the year is open")
sub("1", "The join between the two episodes is two dates only (Part 3). The record has no document that names both Taylor and Newton, so there is no tie.",
    "The join between the two sections is two dates only (1703; 1721 and 1723), with one name that both share: Fahrenheit's recollection of 1724 that he read of Amontons's boiling point (§3.2) is a statement of Fahrenheit's, not a tie. The record has no document that names both Taylor and Newton, so there is no tie.")
sub("2", "Black's argument in §3.7 needs from Fahrenheit's supercooling the degree of the water and its rise at the freezing, is not in the paper that the record has (3.27).",
    "Black's argument in §3.7 needs from Fahrenheit's supercooling the degree of the water and its rise at the freezing; the paper that the record has does not print it (3.27).")
sub("2", "This is the circularity named in the report of this step: the rule", "This is a circularity: the rule")
sub("2", "The pages that this writer opened as images are pp. 78, 79, 81 and 82; the account of p. 83 is from the page map of the report (IMG, read by it).",
    "The pages read on the page images are pp. 78, 79, 81 and 82; the account of p. 83 is from a transcription of that page; its image was not seen for this section.")
sub("4", "The join between this episode and §3.5 is two dates only: 1740 and 1750.",
    "The join between this section and §3.5 is two dates only (1740; 1739 and 1744 to 1750); §3.5 states it again.")
sub("6", "Its words, \"I began to give the doctrine of latent heat in my lectures at Glasgow in the winter 1757-58\", are a recollection of 22 years, and §3.7 treats them as type R.",
    "Its words on the winter 1757-58, quoted in §3.7, are a recollection of 22 years, and §3.7 treats them as type R.")
sub("7", "and the life sheet of Ferguson (1805) records queries", "and Ferguson (1805) records queries")
sub("9", "The Lectures appeared in 1803 (§3.7); Black printed no paper on latent heat (3.7).", "The Lectures appeared in 1803 (§3.7); Black printed no paper on latent heat (§3.7).")
span("10", "§3.9 ended with three finders of the heat of snow and with one letter. James Watt, at Birmingham, wrote to Black on 9 March 1780 that Mr. Magellan",
     "\"insisted that he should do you justice as the first inventor\".",
     "§3.9 ended with three finders of the heat of snow and with one letter, that of James Watt at Birmingham to Black of 9 March 1780, whose words on Magellan and on Wilcke are read in full below.")

# ---- 1d. internal citations removed from the body (ledger ids stay in notes)
# 3.3
sub("3", "read through the ledger, not on his pages", "not read on his own pages")
sub("3", "(the saved script `ep33_rods.py`) runs", "(a saved script <!-- code: code/ch03/ep33_rods.py -->) runs")
sub("3", "The same script shows that the rods give", "The same check shows that the rods give")
sub("3", "over the sphere $r < d_p$ is in the script <!--", "over the sphere $r < d_p$ is computed in a saved script <!--")
# 3.4
sub("4", "They are typed in `ep34_numbers.py` from the page images", "They are typed in a saved script <!-- code: code/ch03/ep34_numbers.py --> from the page images")
sub("4", "(The script confirms the signs on the data", "(A saved check confirms the signs on the data")
sub("4", "(the record, REPORT 8.2, found none in these pages)", "(none was found in these pages)")
# 3.6
sub("6", "[historical claim] The ledger row 3:L-B3-5 records that the thesis,", "[historical claim] The thesis,")
# 3.7
sub("7", "(preface, p. viii; tie T-R1, type R)", "(preface, p. viii; type R)")
sub("7", "(an inference of this book from L-B3-26)", "(an inference of this book)")
sub("7", "The frame of this chapter read p. 122 as an equal and constant rate; the page, read on the image in this step, says otherwise, as (3.144) shows.",
    "The page, read on the image, gives a diminishing rate and not an equal and constant one, as (3.144) shows.")
sub("7", "**The frame's case and a linear case.** The frame of this chapter set one case between the bounds",
    "**A case between the bounds and a linear case.** One case between the bounds")
sub("7", " (the frame printed 14.8)", "")
# 3.8
sub("8", "(tie T-I1, type R; Black's text spells", "(type R; Black's text spells")
sub("8", "The edition of the *Lectures* by Robison (1803) and the letter of Watt of 1814 frame the dispute, and this episode gives each in its own words.",
    "The edition of the *Lectures* by Robison (1803) and the letter of Watt of 1814 are the two documents of the dispute, and this episode gives each in its own words.")
sub("8", "The frame of this chapter read \"an average to about 810\" as the mean of the three trials.", "The words \"an average to about 810\" could be read as the mean of the three trials.")
sub("8", "(type R; tie T-W2).", "(type R).")
sub("8", "tie T-W4, type R; IMG).*", "type R; IMG).*")
sub("8", "(3:L-B3-18; type R; IMG)", "(type R; IMG)")
sub("8", "(3:L-N3-16; not a tie)", "(not a tie)")
# 3.9
sub("9", " The plan's \"vol. 33\" is vol. 34 in the translation.", "")
sub("9", " The plan's \"written about 1765\" has no support in the printed text.", "")
sub("9", "with the script named at the number.", "with the code named at the number.")
sub("9", "that the frame does not choose.", "that this book does not choose.")
sub("9", " (EVIDENCE.md lines 16079 to 16119)", " (from the transcription of the tables in the record)")
sub("9", "The frame does not choose; no source says which trial either number is.", "This book does not choose; no source says which trial either number is.")
sub("9", "the head of the frame names seven, and the book prints all ten", "the book prints all ten")
sub("9", "; the ledger row has no page, and the frame gives p. 79 [judgement in print; no contact found]", " [judgement in print; no contact found]")
# 3.10
sub("10", "with the script named at the number.", "with the code named at the number.")
sub("10", " (the page prints no year; the plan dates it about 1762 to 1766)", " (the page prints no year)")
sub("10", "*The frame's comparison.*", "*A comparison with the modern zero.*")
sub("10", "(the ledger notes that Ferguson was Black's cousin, from Robison p. xvii, OCR, and the source of Robison's passage;", "(Robison p. xvii, OCR, says that Ferguson was Black's cousin;")
sub("10", "The page of the minute is p. 660 in the record's table and p. 659 in the frame; the pages 659 to 660 carry the minutes of January and February 1790, and this episode did not read the page images (OCR only)",
    "The page of the minute is given as p. 660 in one list and as p. 659 in another; the pages 659 to 660 carry the minutes of January and February 1790, and the page images were not read (OCR only)")
sub("10", " (T-R1 to T-R3)", "")
# section pointers written as equation numbers
sub("10", "whose author is not found (3.9);", "whose author is not found (§3.9);")
sub("10", "\"full of erasions\" (3.7, 3.8);", "\"full of erasions\" (§3.7, §3.8);")
# bold labels for numbers that stand inside a range label
sub("6", "(3.111), pp. 173 and 174:", "**(3.111)**, pp. 173 and 174:")
sub("6", "(3.112), pp. 175 and 176:", "**(3.112)**, pp. 175 and 176:")
sub("6", "(3.113), p. 176:", "**(3.113)**, p. 176:")
sub("6", "(3.115), pp. 178 and 179:", "**(3.115)**, pp. 178 and 179:")
sub("6", "(3.116), pp. 194 and 195:", "**(3.116)**, pp. 194 and 195:")
sub("5", "**(3.88) to (3.91) Experiments III to VI.**", "**(3.88)** to **(3.91)** Experiments III to VI.")
sub("1", "from chapter 2, [^26-31], by the report)", "from chapter 2, note 26-31)")
sub("1", "computed by a saved script <!-- code: code/ch03/units.py §0 -->, or is printed", "computed by saved code <!-- code: code/ch03/units.py §0 -->, or is printed")
# ---- 1d. symbol: the loss over an interval h is $c(h)$ in the draft; $c$ is a capacity in the chapter
gsub(r"\bc\((h|2h)\)", r"\\chi(\1)", "1", n=5)
# ---- 1d2. symbol: the ratio of the capacity of a bulk of mercury to that of water is $\kappa_c$ in the drafts;
# $\kappa$ is the cooling constant in the chapter, so the ratio is written $\nu_c$
for _k in ("2", "7"):
    gsub(r"\\kappa_c(?![A-Za-z])", r"\\nu_c", _k)
# ---- 1d3. symbols: the latent heats are $L_f$ and $L_s$ in every section; time is $\tau$, never $t$;
# the two readings of Boerhaave's example are $t_1$ and $t_2$, not $m$ and $n$ (n is a number of parts in 3.2)
gsub(r"(?<![A-Za-z\\:{-])L(?![A-Za-z_\-}])", "L_f", "10", n=16)
sub("10", "Z = \\frac{L}{1 - r_c}", "Z = \\frac{L_f}{1 - r_c}")
sub("10", "\\frac{r_c\\,L}{1-r_c}", "\\frac{r_c\\,L_f}{1-r_c}")
gsub(r"(?<![A-Za-z\\:{-])L(?![A-Za-z_\-}])", "L_s", "8", n=4)
gsub(r"\\mathrm\{d\}t\b", r"\\mathrm{d}\\tau", "3")
sub("2", "$(n - m)/2 = (n + m)/2$ if and only if $m = 0$, and then both are 106 for $n = 212$",
    "$(t_2 - t_1)/2 = (t_2 + t_1)/2$ if and only if $t_1 = 0$, and then both are 106 for $t_2 = 212$")
sub("1", "which goes as $T^4 - T_a^4$ and is not proportional", "which goes as $\\vartheta^4 - \\vartheta_a^4$ ($\\vartheta$ the absolute temperature of the body and $\\vartheta_a$ that of the air) and is not proportional")
sub("2", "the water in the ball approaches the air degree with the constant $\\kappa = k/C$,", "the water in the ball approaches the air degree with the constant $\\kappa$ (the loss coefficient divided by the capacity $C$ of the water),")
sub("1", "The report does not name Cavendish's scale", "The manuscript does not name Cavendish's scale")
sub("1", "in the record of an earlier step of this book;", "in the record of the scan;")
sub("2", "On p. 83 (report, IMG)", "On p. 83 (transcription of the record)")
sub("10", "The date \"6 December 1799\" that an earlier plan carried has no source.", "The date \"6 December 1799\" has no source and is not used.")
# ---- 1e. duplicates between sections: the later place becomes a pointer
sub("9", "Black names Wilcke: \"the valuable experiments of Jo. Carl. Wilcke\" in the Lectures (p. 79, a judgement in print, type R)",
    "Black names Wilcke in the Lectures (p. 79; the words are quoted in §3.7; a judgement in print, type R)")
sub("6", "His heat \"was never otherwise published than as a part of his academical course\" (Ferguson, p. 110).",
    "His work on heat was given only as a part of his academical course (Ferguson, p. 110; the words are quoted in §3.7).")
sub("7", "agree: the quicksilver \"warmed by the fire much faster than the water, almost twice as fast\", where \"it was supposed that the quicksilver would require ... 13 or 14 to one\" (p. 81).",
    "agree: the quicksilver heated almost twice as fast as the water, where 13 or 14 to one had been supposed (p. 81, quoted in §3.4).")
span("7", "((3.24); \"Ignem per corpora ut per spatia", "translation by this book).",
     "((3.24); Boerhaave's sentence \"Ignem per corpora ut per spatia, non juxta densitates, distribui\" is quoted in §3.2).")
sub("8", "its preface credits latent heat to Black (\"the invention of the ingenious Dr. Black\").", "its preface credits latent heat to Black (quoted in §3.9).")
span("3", "§3.2 ended with Fahrenheit's name in the hands of Boerhaave: \"Experimenta modo memorata instituit mihi Celebris Fahrenheitius\" (translation by this book:",
     "printed at Leiden in 1732.",
     "§3.2 ended with Fahrenheit's name in the hands of Boerhaave, who printed at Leiden in 1732 that Fahrenheit made the experiments for him (quoted in §3.2).")
span("9", "wrote to Black on 9 March 1780 (the date line \"Birmingham, March 9th, 1780\" is on the page image of Muirhead's reprint) that Mr. Magellan",
     "72° of the Swedish thermometer.\"",
     "wrote to Black on 9 March 1780 that Mr. Magellan \"is printing in French a short account of them, in which he means to attribute the discovery to Professor Wilcke\", and that \"the date of Wilcke's publication is 1772\" (Muirhead's reprint; §3.10 reads the letter in full).")
sub("10", "says that the doctrine \"was never otherwise published than as a part of his academical course\" [type R; IMG].[^310-3]",
    "says again that the doctrine was given only as a part of his academical course (quoted above) [type R; IMG].[^310-3]")
sub("10", "and Ferguson's statement of 1805 that latent heat \"was never otherwise published than as a part of his academical course\".",
    "and Ferguson's statement of 1805, quoted above, that latent heat was given only as a part of his academical course.")
sub("7", "Black wrote: \"my present intention is to publish myself next summer, if my health allows me, which I confess easily suffers from working a little.\"[^37-1]",
    "Black wrote that he intended to publish himself the next summer (quoted in §3.10).[^37-1]")
span("10", "On the experiment: \"in December 1761, he made the decisive experiment", "in its temperature\" (p. xxxvi);",
     "On the experiment: the decisive experiment of December 1761, with \"somewhat more than 140 degrees\" (p. xxxvi, quoted in §3.7);")
span("10", "On p. 506 he states Black's rule: \"Dr. Black estimated the capacities", "by the mixture\" [type R; IMG].[^310-10]",
     "On p. 506 he states Black's rule of mixing two bodies in equal masses (quoted in §3.7) [type R; IMG].[^310-10]")
sub("10", "Black's text in the Lectures (p. 184, IMG, type R) says that he suggested to \"my friend Mr. Watt of Birmingham, then of Glasgow, his improvements on this powerful engine\".",
    "Black's text in the Lectures (p. 184, IMG, type R; quoted in §3.8) says that he suggested his improvements of the engine to Watt.")
span("10", "and in the same letter \"Although Dr Black's theory of latent heat did not suggest", "progress of my inventions\" (type R).[^310-7]",
     "and says in the same letter that the knowledge that Black communicated \"certainly conduced very much to facilitate the progress of my inventions\" (type R; both passages are quoted in §3.8).[^310-7]")
sub("3", "The dated act that follows is Martine's, in London in 1740. The join between the two episodes is two dates only: 1738 and 1740. No document of the record joins Bernoulli to Martine.",
    "The dated act that follows is Martine's, in London in 1740 (§3.4).")
sub("10", "3. \"The following winter I was attended by Dr. Irvine and Pat. Wilson; and about that time, or soon after, I read a paper upon this subject in the Philosophical or University Club at Glasgow.\"",
    "3. The winter after the first lecture (the letter is quoted in §3.7): Dr. Irvine and Pat. Wilson attended, and Black \"read a paper upon this subject in the Philosophical or University Club at Glasgow\".")
sub("10", "1. \"I began to give the doctrine of latent heat in my lectures at Glasgow in the winter 1757-58, which I believe was the first winter of my lecturing there; or, if I did not give it that winter, I certainly gave it in 1758-59, and I have delivered",
    "1. The doctrine of latent heat in the lectures at Glasgow in the winter 1757-58 or in 1758-59 (quoted in §3.7), and \"I have delivered")
sub("3", "(a saved script <!-- code: code/ch03/ep33_rods.py -->) runs", "(saved code <!-- code: code/ch03/ep33_rods.py -->) runs")
sub("3", "is computed in a saved script <!--", "is computed in saved code <!--")
sub("4", "They are typed in a saved script <!-- code: code/ch03/ep34_numbers.py --> from", "They are typed in saved code <!-- code: code/ch03/ep34_numbers.py --> from")
sub("10", "says that latent heat \"was never otherwise published than as a part of his academical course\" [historical claim; type R; IMG].[^310-3]",
    "says that latent heat was given only as a part of his academical course (the words are quoted in §3.7) [historical claim; type R; IMG].[^310-3]")
sub("3", "The step 6 search found no document of contact between Bernoulli and Fahrenheit or Boerhaave. Type D, absence in the pages read (EVIDENCE.md REPORT 8.3 Part A).",
    "No document of contact between Bernoulli and Fahrenheit or Boerhaave was found in the pages read (Hydrodynamica, Sectio X; Fahrenheit 1724; Boerhaave 1732). Type D, absence in the pages read.")
sub("4", "CH03-PLAN §4 and the tie search of step 6 (REPORT 8.2): no tie found between Martine and Boerhaave",
    "Martine's *Essays* (1740) and the other documents of this chapter were searched: no tie found between Martine and Boerhaave")
sub("5", "Tie search of CH03-PLAN §4 and step 6 (EVIDENCE.md REPORT 8.2). Martine 1740, pp. 258 to 262, names no one.",
    "Martine 1740, pp. 258 to 262, names no one.")
sub("5", "LIVES.md, row for Georg Wolfgang Krafft (1701 to 1754): portrait by Wolfgang Dietrich Majer, 1746, and \"Life rows: not found in documents opened\". Type H; label REC (the Commons record).",
    "Georg Wolfgang Krafft (1701 to 1754): portrait by Wolfgang Dietrich Majer, 1746, and the years from the Wikimedia Commons record; no document of his life was found in the documents opened. Type H; label REC (the Commons record).")
# EDITS-END

# ---------------------------------------------------------------- 5. head and the sections that move to the notation
e1 = EP["1"]
head, rest = e1.split("## 3.1 London and Paris, 1701 to 1703.", 1)
EP["1"] = "## 3.1 London and Paris, 1701 to 1703." + rest


def hsec(title, nxt=None):
    """Text of the head section '### title' up to the next '### ' heading (or the end of the head)."""
    assert head.count("### " + title) == 1, title
    t = head.split("### " + title, 1)[1]
    t = re.split(r"\n### ", t, maxsplit=1)[0] if nxt is None else t.split("### " + nxt, 1)[0]
    return t.strip("\n")


sec_notation = hsec("Notation of the chapter")
sec_conflict = hsec("Values that conflict")
sec_uncert = hsec("Uncertainty: the method for each measured finding")
sec_conflict, _n = re.subn(r"\*\*The heat that melts ice\*\*.*?(?=\*\*The heat that makes steam\*\*)",
                           "**The heat that melts ice.** The ten values, with their sources, pages and kinds, stand in one table at (3.218) in §3.9.\n\n",
                           sec_conflict, flags=re.S)
assert _n == 1
for t in ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each measured finding"):
    s = head.index("### " + t)
    m = re.search(r"\n### ", head[s + 4:])
    e = s + 4 + m.start() + 1 if m else len(head)
    head = head[:s] + head[e:]
head = head.rstrip() + "\n"


# ---------------------------------------------------------------- 6. split notes, concatenate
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
hb, hn = split_notes(head)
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

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules and table of symbols\n\n" + sec_notation +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n(stub)\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = ("\n\n".join(parts) + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^30-n], then sections [^3k-n] and [^310-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter
for k in KEYS:
    src = (ROOT / "ch03" / f"ep3{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        assert out.count("\\tag{%s}" % t) == 1, ("tag", t)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)
OUT.write_text(out, encoding="utf-8")
print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; {len(LOG)} edits PASS")
