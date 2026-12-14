"""Assemble ch20/chapter20.md from the chapter head (frame Part 1) and the 9 section drafts ch20/ep201.md to ep209.md.
Usage (from ROOT): python -X utf8 code/ch20/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch19/assemble.py. Order: chapter head (the book-text Part 1 of ch20/CH20-FRAME.md up to the head sections
that move to the notation), sections 20.1 to 20.9, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section authors could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter20.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter20.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter20.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter20.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch20" / "chapter20.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
FORCE = "--force" in sys.argv
TO = pathlib.Path(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else None
KEPT = pathlib.Path(sys.argv[sys.argv.index("--kept") + 1]) if "--kept" in sys.argv else None
NOEDITS = "--no-edits" in sys.argv          # a raw build, for the scan of working names (never written to OUT)
kept = None
if KEPT is not None:
    kept = KEPT.read_text(encoding="utf-8").strip("\n")
elif OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = [str(i) for i in range(1, 10)]
EP = {k: (ROOT / "ch20" / f"ep20{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch20" / "CH20-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 20. The kind of motion we call heat"):_frame.index("\n# Part 2.")]
ALL = ["0"] + KEYS
LOG = []
RENUM = {}      # letter-suffixed number of a draft -> free number of its block (filled in the edits)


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
    """Replace the whole note [^nid] of section k (one line)."""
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
    for kk in ([k] if k else ALL):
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
    for kk in ([k] if k else ALL):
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
for k in ALL:
    first = re.search(r"^#{2,3} ", EP[k], flags=re.M).start()
    EP[k] = EP[k][first:]
assert EP["0"].startswith("## Chapter 20. The kind of motion we call heat")
sub("0", "## Chapter 20. The kind of motion we call heat", "# Chapter 20. The kind of motion we call heat")


# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    def G(old, new, n=1):
        """Plain replacement in all sections with an asserted total count."""
        tot = 0
        for kk in ALL:
            c = EP[kk].count(old)
            if c:
                EP[kk] = EP[kk].replace(old, new)
                tot += c
        assert tot == n, (old[:70], tot, n)
        LOG.append("G")

    def note_new(k, nid, text):
        """Add a note definition [^nid] at the end of section k (the marker is put in the text by a sub)."""
        assert ("[^" + nid + "]:") not in EP[k], nid
        EP[k] = EP[k].rstrip("\n") + "\n\n[^" + nid + "]: " + text + "\n"
        LOG.append(k)

    # EDITS-BEGIN
    # --- e1_head BEGIN ---
    # ---------------- block A: the chapter head (frame errors of Part 1) and the join from chapter 19
    sub("0", "(Herapath's memoir, as the head of the print gives the date), Monday 1 September 1845, Thursday 11 December 1845 and Thursday 5 March 1846 (Waterston: written, received, read)",
        "(the date at the end of Herapath's memoir, p. 416 of the print), Monday 1 September 1845 (the end of the introduction of Waterston's memoir, p. 6), Thursday 11 December 1845 and Thursday 5 March 1846 (Waterston's memoir received and read)")
    sub("0", "Rankine (named once by Clausius in 1857; his words on Herapath and Waterston come from chapter 19).",
        "Rankine (named once by Clausius in 1857; his judgement of 1853 on Herapath is read in section 20.2, and his sentence of 1859 on Helmholtz and Waterston is read in chapter 19).")
    sub("0", "Chapter 19 ends with the last dated act of that chapter, a paper of Clausius of Monday 24 April 1865, and with the sentence that chapter 20 takes the gas. This chapter goes back in time from 1865 to the paper that Clausius dated at Zürich on Monday 5 January 1857, 3031 days before that paper of 1865 [units.py §1].",
        "Chapter 19 ends, in section 19.10, with a hand-forward (19.554) and with the sentence that chapter 20 takes the gas. Chapter 18 ends with the last dated act of its span, a paper of Clausius of Monday 24 April 1865, and section 19.10 bounds its own span by the same day (19.552). This chapter goes back in time from that day to the paper that Clausius dated at Zürich on Monday 5 January 1857, 3031 days before it (section 20.1, (20.9)) <!-- code: code/ch20/units.py §1 -->.")
    sub("0", "- 20.3: Waterston: written on Monday 1 September 1845, read on Thursday 5 March 1846, printed in 1892.",
        "- 20.3: Waterston: the introduction dated Monday 1 September 1845, the memoir read on Thursday 5 March 1846, printed in 1892.")
    sub("0", "and to chapter 21 (no link is recorded between the paper of 1857 and the congress of 1860).",
        "and to chapter 21 (Cannizzaro's *Sunto* of 1858, a letter of 12 March 1858: no link is recorded between the paper of 1857 and the congress of 1860).")
    sub("0", "- **From chapter 19.** The join (the end of 19.10) and Rankine's two judgements (*Trans. RSE* 20 art. 57; *Manual* p. xxxi).",
        "- **From chapter 19.** The join (the end of 19.10, (19.554)) and Rankine's sentence on Helmholtz and Waterston (*Manual* p. xxxi). Rankine's judgement of 1853 (*Trans. RSE* 20 art. 57) is read in section 20.2 and is not taken from chapter 19.")
    sub("0", "| Dates | | New Style. Weekdays and day counts are those of [units.py §1] | |",
        "| Dates | | New Style. Weekdays and day counts are computed by this book <!-- code: code/ch20/units.py §1 --> | |")
    sub("0", "[^200-4]: The days in the head are computed in [units.py §1]: 5 January", "[^200-4]: The days in the head are computed by this book <!-- code: code/ch20/units.py §1 -->: 5 January")
    sub("0", "Episode 20.1 comes first because chapter 19 ends with that paper.", "Section 20.1 comes first because the last sentence of chapter 19 hands on to that paper.")
    # the results table: the numbers of each section after the letter-suffixed numbers are renumbered (see block G)
    for old, new in (("(20.1) to (20.16)", "(20.1) to (20.22)"), ("(20.61) to (20.76)", "(20.61) to (20.81)"), ("(20.121) to (20.142)", "(20.121) to (20.149)"),
                     ("(20.181) to (20.206)", "(20.181) to (20.209)"), ("(20.241) to (20.262)", "(20.241) to (20.269)"), ("(20.481) to (20.508)", "(20.481) to (20.509)"), ("(20.361) to (20.384)", "(20.361) to (20.382)")):
        G(old, new, 2)
    # the join into section 20.1: chapter 19 hands on the gas and names no Herapath
    sub("1", "### Situation\n\nClausius opens his paper",
        "### Situation\n\nChapter 19 ends, in section 19.10, with the hand-forward (19.554): the gas, and the numbers that stand beside it, pass to this chapter, and the last sentence of chapter 19 says that chapter 20 takes the gas and reads the paper of Clausius of 1857 on the kind of motion that heat is. Chapter 18 ends at the paper of Clausius read at Zürich on Monday 24 April 1865, and this chapter goes back from that day to the paper that Clausius dated at Zürich on Monday 5 January 1857, 3031 days earlier ((20.9)). The paper of 1857 is therefore the first document of the chapter, and it is read as a document before its mathematics.\n\nClausius opens his paper")
    sub("1", "that this episode reads in section 2:", "that this section reads in part 2 of its Work:")
    sub("1", "The English print, which section 20.4 reads, carries the date August 1857 in the sources of this book",
        "The English print, whose footnote section 20.4 reads (20.195) and whose text section 20.6 reads (20.321), carries the date August 1857 in the sources of this book")
    sub("1", " It was not read again for this episode. The letter to the *Philosophical Magazine*", " The letter to the *Philosophical Magazine*")
    sub("1", "it is not read again in this episode.", "it is not read in this section; section 20.4 reads its footnote (20.195) and section 20.6 reads its text (20.321).")
    sub("1", "this episode does not re-read the *Manual*", "this section reads no page of the *Manual*")
    sub("2", "except Krönig and, by report, Joule (lines (20.5) and (20.12)).", "except Krönig and, by report, Joule ((20.5) and (20.12)).")
    sub("2", " The scan of Sectio X was not opened again for this episode.[^202-1]", "[^202-1]")
    sub("2", " (as read in chapter 3; the scan was not opened again for this episode)", " (as read in chapter 3)")
    G('*Notes and Records of the Royal Society of London*', '"Notes and Records of the Royal Society of London"', 2)
    sub("2", "The letters and the records of the Royal Society were not read.", "The letters and the archive of the Royal Society were not read.")
    sub("3", "the work in which the sentence stands was not opened again for this episode.", "the work in which the sentence stands was not read for this chapter.")
    sub("3", "plus the leap days of 1848, 1852, ..., 1892, which are", "plus the leap days of 1848, 1852 and each fourth year to 1892, which are")
    sub("3", "Appendix I read \"Communicated", "Appendix I carry the words \"Communicated")
    sub("3", "the table of gases; and Plate 2. Where", "the table of gases. Plate 2 is shown in Fig. 20.6 and its numbers are not read. Where")
    sub("3", "Plate 2 (leaf 111) was not seen.[^203-20]", "Plate 2 (leaf 111) is shown in Fig. 20.6 for its labels, and its numbers were not read.[^203-20]")
    sub("3", "(or $e\\doteq A$, if $v$ is constant)", "(or $e\\propto A$, if $v$ is constant)")
    sub("3", "read in section 20.6 and not read again for this episode)", "read in section 20.6)")
    sub("4", "(read in section 20.6; not read again for this episode)", "(read in section 20.6)")
    sub("4", "the speed of section 20.6 is not read again here.", "the speed is that of section 20.6.")
    sub("5", "the sentence of p. 365 was not read again for this episode with the lines before it, so the identity of the two places is by the words \"am Schlusse\" and not by a quotation.",
        "the lines before the sentence of p. 365 are not quoted here, so the identity of the two places is by the words \"am Schlusse\" and not by a quotation.")
    sub("5", "a text by Ronge, not read again for this episode)", "a text by Ronge, whose text is not quoted here)")
    sub("5", "machine text only, not read again for this episode. No copy of the pamphlet", "machine text only. No copy of the pamphlet")
    sub("5", "the lines before the words were not read again for this episode, so", "the lines before the words are not quoted here, so")
    sub("5", "(a secondary account, SEC; not read again for this episode)", "(a secondary account, SEC)")
    sub("6", "(section 20.1; p. 380 is not read again here)", "(section 20.1)")
    sub("6", "and p. 380 are from section 20.1 and were not read again here.", "and p. 380 are those of section 20.1.")
    # 20.7: earlier files of the book are not a source for the reader; the ratios are those of chapters 11 and 12
    sub("7", "is found in earlier files of this book as a value that Clausius wrote in 1850", "is found in chapter 12 as the value of Dulong, and Clausius is reported to have written it in 1850")
    rsub("7", r"The files of chapter 12 give.*?and not read again here\)\.", "Chapter 12 gives $1{,}421$ as the value of Dulong's measurement of 1829 for air ((12.302)). A sentence of Clausius of 1850, \"k = 1,421 nach Dulong\" (Annalen 79, pp. 395 and 522), is reported in the sources of this book; this chapter has not confirmed the sentence on the page and gives it as reported (REC).")
    sub("7", "are taken from the files of earlier chapters of this book (chapters 11 and 12) and were not read again in the sources; the value",
        "are those of chapters 11 and 12 of this book (section 11.5 for Laplace, section 11.6 for Clément and Desormes, section 11.8 for Poisson, (12.302) for Dulong); this chapter reads none of their sources; the value")
    sub("7", "as reported in the files of chapter 12; not read again here (REC).", "as reported in the sources of chapter 12; the sentence is not confirmed on the page for this chapter (REC).")
    sub("7", "is recorded in the files of the earlier reading, in machine text (OCR; page image not seen for this episode).", "is read in machine text only (OCR; the page image of p. 365 is not read for this section).")
    # 20.7 repeats three sentences that section 20.1 quotes and translates: one place, with a pointer
    rsub("7", r'it says: "Durch eine am Schlusse dieser Abhandlung.*?p\. 355\)\. It adds:',
         "it says, in the sentence that section 20.1 quotes and translates (20.5b), that a mathematical consideration at the end of the paper shows the vis viva of the progressive motion to be too small to represent alone the whole heat present in the gas, so that one or more other motions must be assumed (p. 355). It adds:")
    rsub("7", r'Then the print recalls Krönig: "Es ist schon von Krönig nachgewiesen.*?namely the progressive motion"\)\.',
         "Then the print recalls Krönig, in the sentence that section 20.1 quotes and translates (20.6a, p. 367): the pressure must be proportional to the number of molecules in the unit of volume and to the vis viva of their progressive motion.")
    rsub("7", r'The print names the specific heat in the same place: "Die specifische Wärme \*bei constantem Volumen\*.*?true specific heat", p\. 357\)\.',
         "The print names the specific heat in the same place; its sentence on what Rankine calls the true specific heat is quoted and translated in section 20.1, (20.10).")
    sub("8", 'with the title "Ueber die mittlere Länge der Wege, welche bei der Molecularbewegung gasförmiger Körper von den einzelnen Molecülen zurückgelegt werden; nebst einigen anderen Bemerkungen über die mechanische Wärmetheorie" (translation by this book: "On the mean length of the paths that the single molecules cover in the molecular motion of gaseous bodies; with some other remarks on the mechanical theory of heat"), dated Saturday 14 August 1858:',
        "with the title that section 20.9 gives and translates, dated Saturday 14 August 1858:")
    sub("9", "the integral of step 5 above", "the integral of item 5 above")
    sub("9", "in the frame of the other molecule", "in the coordinates of the other molecule")
    sub("9", "in the frame of the room", "in the coordinates of the room")
    sub("9", "The sources for 1859 to 1888 named in the paragraph", "For 1859 to 1888 the prints named in the paragraph")
    sub("9", "named by number in the plan of the book, not by a document read here", "those that this book assigns to them by number, not by a document read here")
    G("the Bonn report", "the report of the meeting at Bonn", 2)
    # decision numbers of the work are not printed
    sub("9", '"root mean square" (D19).', '"root mean square".')
    sub("9", "a printed exchange (D1): Clausius answers", "a printed exchange: Clausius answers")
    sub("9", "of which one side is read (D1); source type D", "of which one side is read; source type D")
    sub("9", " D7: both readings stand.", " Both readings stand.")
    sub("9", " D23: this book gives no modern path in metres.", " This book gives no modern path in metres.")
    # one form for the product of the printed factors: 235135.75
    sub("1", "=235135.7$, which is $5.7$ above", "=235135.75$, which is $5.75$ above")
    # notes without a type
    note_add("0", "200-2", "Type H for the lives (secondary sources); Type D for the printed statement of Buijs-Ballot.")
    note_add("0", "200-3", "Not a claim about the past.")
    note_add("0", "200-4", "Type D for the dates; the counts are RECOMPUTED.")
    note_add("5", "205-21", "Type D for the dates; RECOMPUTED for the counts.")
    note_add("6", "206-10", "Not a claim about the past.")
    note_add("6", "206-11", "Not a claim about the past.")
    note_add("6", "206-19", "Not a claim about the past.")
    note_add("6", "206-20", "Not a claim about the past.")
    sub("6", "the reprint was not read. No type; not a source of any statement of this episode.", "the reprint was not read. Type R (a secondary list); not a source of any statement of this section.")
    sub("7", "No type; by this book. RECOMPUTED.", "Not a claim about the past. RECOMPUTED.")
    # the titles of the paper of Clausius in the bibliographic notes and in the opening of 20.7 are translated once more where a German title stands
    G('"Ueber die Art der Bewegung, welche wir Wärme nennen", *Annalen', '"Ueber die Art der Bewegung, welche wir Wärme nennen" (translation by this book: "On the kind of motion that we call heat"), *Annalen', 5)
    sub("1", '"I. Ueber die Art der Bewegung, welche wir Wärme nennen; von R. Clausius.";',
        '"I. Ueber die Art der Bewegung, welche wir Wärme nennen; von R. Clausius." (translation by this book: "I. On the kind of motion that we call heat; by R. Clausius.");')
    sub("0", '"nicht ein Stoff sey, sondern in einer Bewegung der kleinsten Theile der Körper bestehe" (*Annalen* 79 pp. 369 to 370)',
        '"nicht ein Stoff sey, sondern in einer Bewegung der kleinsten Theile der Körper bestehe" (translation by this book: "is not a substance, but consists in a motion of the smallest parts of bodies"; *Annalen* 79 pp. 369 to 370)')
    sub("4", "\" Translation by this book: \"I must not leave unmentioned here", "\" The same text in translation by this book: \"I must not leave unmentioned here")
    sub("5", 'XI. Jahrgang. Redigirt von Dr. A. Krönig."', 'XI. Jahrgang. Redigirt von Dr. A. Krönig." (translation by this book: "The Progress of Physics in the Year 1855. Presented by the Physical Society at Berlin. Eleventh year. Edited by Dr. A. Krönig.")')
    sub("5", "oder gegen eine für sie undurchdringliche Wand stossen.\"", "oder gegen eine für sie undurchdringliche Wand stossen.\" (translation by this book: \"Krönig assumes that the gas molecules do not oscillate about definite positions of equilibrium, but move on in a straight line with constant speed until they strike other gas molecules or a wall that is impenetrable for them.\")")
    sub("6", "\"Winkel und Geschwindigkeit der Zurückwerfung gleich denen des Einfalls\")", "\"Winkel und Geschwindigkeit der Zurückwerfung gleich denen des Einfalls\" (translation by this book: \"angle and speed of reflection equal to those of incidence\"))")
    sub("6", "\"welcher Winkel nur von 0 bis 90° gerechnet wird\"", "\"welcher Winkel nur von 0 bis 90° gerechnet wird\" (translation by this book: \"which angle is counted only from 0 to 90°\")")
    sub("8", "\"weniger von der Temperatur, als von dem Abstand\"", "\"weniger von der Temperatur, als von dem Abstand\" (translation by this book: \"less on the temperature than on the distance\")")
    sub("8", "\"Wenn er auf S. 251 sagt, dass nach dieser Hypothese unsere Atmosphäre keine Gränze haben könnte\"", "\"Wenn er auf S. 251 sagt, dass nach dieser Hypothese unsere Atmosphäre keine Gränze haben könnte\" (translation by this book: \"When he says on p. 251 that according to this hypothesis our atmosphere could have no boundary\")")
    sub("5", "\"das Product $mc^{2}$ oder die lebendige Kraft\"", "\"das Product $mc^{2}$ oder die lebendige Kraft\" (translation by this book: \"the product $mc^{2}$ or the living force\")")
    sub("7", "\"Ueber die Art von Bewegung, welche wir Wärme und Elektricität nennen\"", "\"Ueber die Art von Bewegung, welche wir Wärme und Elektricität nennen\" (translation by this book: \"On the kind of motion that we call heat and electricity\")")
    sub("8", "\"Ueber die Art der Bewegung, welche wir Wärme nennen\"); this book does not say", "\"Ueber die Art der Bewegung, welche wir Wärme nennen\"; translation by this book: \"On the kind of motion that we call heat\"); this book does not say")
    # --- e1_head END ---
    # --- e6_figs BEGIN ---
    # ---------------- block F: the 13 images of ch20/img in 10 figures (captions after img/MANIFEST.md; the width over the height sets the flex value)
    ASPECT = {
        "clausius-annalen-100-1857-p353-head.jpg": 0.635, "clausius-portrait-eth-c1886.jpg": 0.612,
        "herapath-annals-philosophy-1821-p273-head.jpg": 0.567, "herapath-mathematical-physics-1847-vol2-titlepage.jpg": 0.577,
        "herapath-portrait-1815.jpg": 0.824, "waterston-phil-trans-183-1892-p1-head.jpg": 0.673,
        "waterston-phil-trans-183-1892-plate1-chart-vapours.jpg": 1.586, "waterston-phil-trans-183-1892-plate2-foldout.jpg": 1.554,
        "joule-memoirs-manchester-9-1851-p107-head.jpg": 0.579, "kroenig-annalen-99-1856-p315-head.jpg": 0.638,
        "buijs-ballot-annalen-103-1858-p240-head.jpg": 0.628, "buijs-ballot-portrait-pre1923.jpg": 0.763,
        "clausius-annalen-105-1858-p239-head.jpg": 0.633,
    }
    FIGS_PLACED = []
    FIG_IDS = []

    def fig(k, anchor, fid, items, caption):
        """Put a figure block before the heading line `anchor` of section k. items = [(file, alt text)]."""
        FIG_IDS.append(fid)
        n = len(FIG_IDS)
        imgs = "".join('<img src="img/%s" alt="%s" style="flex:%s">' % (f, alt, ASPECT[f]) for f, alt in items)
        block = '<figure id="%s" class="fig gallery">\n%s\n<figcaption><strong>Fig. 20.%d.</strong> %s</figcaption>\n</figure>\n\n' % (fid, imgs, n, caption)
        old = "\n" + anchor + "\n"
        assert EP[k].count(old) == 1, (k, anchor)
        EP[k] = EP[k].replace(old, "\n" + block + anchor + "\n")
        FIGS_PLACED.extend(f for f, _ in items)
        LOG.append(k)

    fig("1", "#### 2. The first page", "img-clausius-head", [
        ("clausius-annalen-100-1857-p353-head.jpg", "Printed first page of a paper in a German physics periodical, with a title and an author line"),
    ], """Head of p. 353 of R. Clausius, "Ueber die Art der Bewegung, welche wir Wärme nennen" (translation by this book: "On the kind of motion that we call heat"), <em>Annalen der Physik und Chemie</em> volume 100, No. 3 (1857), leaf 0 of the copy on archive.org (item <code>sim_annalen-der-physik_1857_100_3</code>). Public domain by age (Clausius died in 1888); the item has no licence field. The page number is from the scan data of the item, and the file was not looked at again after it was downloaded; the page was read on the image for this section.""")
    fig("1", "#### 8. Clausius at Zürich", "img-clausius-eth", [
        ("clausius-portrait-eth-c1886.jpg", "Photographic card showing an elderly bearded man, with the mark of a photographic studio at Bonn printed on the card"),
    ], """A carte de visite of an elderly bearded man, with the studio mark "J. SCHAFGANS, BONN a/Rh., MALER u. PHOTOGRAPH", from the ETH-Bibliothek, Zürich, through Wikimedia Commons. The identity (Rudolf Julius Emanuel Clausius) is from the title of the Commons file, and the date, about 1886, is from the catalogue entry of ETH-Bibliothek; the card has no printed date and no printed name of the sitter, and no facsimile signature is visible. The photographer is Johannes Schafgans; the Commons tag is "Public domain", and the photographer's death date was not read. It is not the print of Fig. 19.9, which is credited to Theo Schafgans; the two were not compared pixel by pixel. The portrait shows Clausius about 29 years after the paper of 1857.""")
    fig("2", "#### 1. The print and its dates", "img-herapath-head", [
        ("herapath-annals-philosophy-1821-p273-head.jpg", "Printed first page of a memoir in a scientific periodical of 1821, with a title and a letter below it"),
    ], """Head of p. 273 of J. Herapath's memoir in the <em>Annals of Philosophy</em>, new series, volume 1 (London, 1821), leaf 297 of the copy on archive.org (item <code>annalsofphilosop01lond</code>), with the letter of Wednesday 21 March 1821. Public domain by age (Herapath died in 1868). The item has no scan data: the page number is from the reading of the page for this section (leaf 297 is p. 273), and the file was not looked at again after it was downloaded.""")
    fig("2", "#### 6. The days, Davy, the life and what can be said", "img-herapath-life", [
        ("herapath-mathematical-physics-1847-vol2-titlepage.jpg", "Printed title page of a book in two volumes on mathematical principles of natural philosophy, with a library stamp and a pencil note"),
        ("herapath-portrait-1815.jpg", "Small black and white reproduction of a head-and-shoulders portrait of a man in a high white collar"),
    ], """(1) The title page of J. Herapath, <em>Mathematical Physics; or the Mathematical Principles of Natural Philosophy ...</em>, volume 2 (London: Whittaker and Co., 1847), from the copy of the University of Toronto on archive.org (item <code>mathematicalphys02herauoft</code>, leaf 7); public domain by age, and the catalogue status of the item is "not in copyright". The page shows a library stamp ("Howard Higbee") and a handwritten pencil note; the image is not cropped. (2) A portrait of John Herapath that Wikimedia Commons dates 1815 and describes as "Portrait of John Herapath. Destroyed in 1951."; the artist is unknown. The provenance is weak: the only source that Commons names is a Substack page (<code>aetherczar.substack.com</code>), and the identity of the sitter rests on the title of the Commons file. The file is small (294 by 357 pixels), and the reproduction does not show whether the original was a painting or a print. The Commons tag is "Public domain" (a work of 1815, public domain by age of creation); the tag is the claim of the uploader.""")
    fig("3", "#### 1. The print and its dates", "img-waterston-head", [
        ("waterston-phil-trans-183-1892-p1-head.jpg", "Printed first page of a memoir of 1892 with a long title and the name of the author"),
    ], """First page of J. J. Waterston, "On the Physics of Media that are composed of free and perfectly elastic Molecules in a State of Motion", <em>Philosophical Transactions of the Royal Society</em>, series A, volume 183 (1892), p. 1, leaf 29 of the copy on archive.org (item <code>philosophicaltra183roya</code>). Public domain by age (Waterston died in 1883); the note of the Biodiversity Heritage Library that the volume is "no longer under copyright protection" is its own statement and is not relied on here. The file (1321 by 1963 pixels) is smaller than the scan in the item (3744 by 5616 pixels), and it was not looked at again after it was downloaded.""")
    fig("3", "#### 8. The plate, the life, and what the print does not say", "img-waterston-plates", [
        ("waterston-phil-trans-183-1892-plate1-chart-vapours.jpg", "Folded printed chart with curves of pressure against temperature for several substances"),
        ("waterston-phil-trans-183-1892-plate2-foldout.jpg", "Folded printed chart with curves of tension against temperature, with printed labels"),
    ], """The two foldout plates of the same volume of 1892, from the same copy. (1) Plate 1, "Chart of Vapours" (leaf 109): vapour pressures of several substances against temperature; the plate is printed "Phil. Trans. 1892. A. Plate 1" and "West, Newman lith."; it was read on the image for this section and was not looked at again after it was downloaded. (2) Plate 2 (leaf 111): a chart of air and vapour tensions against temperature, with the labels "Phil. Trans. 1892. A. Plate 2", "Air of 15 in. tension", "Sulphuret of Carbon", "Steam" and "West, Newman lith."; it is named by its own label. Both are charts of pressures against temperature and are not pictures of molecules; the numbers of Plate 2 are not read in this chapter. Public domain by age.""")
    fig("4", "#### 1. The reading and the print", "img-joule-head", [
        ("joule-memoirs-manchester-9-1851-p107-head.jpg", "Printed first page of a paper in the memoirs of a society of 1851, with a title and a line that gives a date of reading"),
    ], """First page of J. P. Joule's paper, p. 107 of the <em>Memoirs of the Literary and Philosophical Society of Manchester</em>, volume 9 (printed 1851; the paper was read on Tuesday 3 October 1848), leaf 121 of the copy on archive.org (item <code>memoirsofliterar09lite</code>, from the Natural History Museum Library, London). Public domain by age (Joule died in 1889). The item has no scan data: the size is that of the file that the service returned, and the file was not looked at again after it was downloaded.""")
    fig("5", "#### 1. The reading, the signature and the print", "img-kroenig-head", [
        ("kroenig-annalen-99-1856-p315-head.jpg", "Printed first page of a short paper in a German physics periodical, with a title and an author line"),
    ], """Head of p. 315 of A. Krönig's paper, <em>Annalen der Physik und Chemie</em> volume 99, No. 10 (1856), leaf 138 of the copy on archive.org (item <code>sim_annalen-der-physik_1856_99_10</code>). Public domain by age (published 1856). The page number is from the scan data of the item, and the file was not looked at again after it was downloaded; the page was read on the image for this section. No portrait of Krönig was found with a licence that could be read.""")
    fig("8", "#### 1. The documents and the days", "img-buijs-ballot", [
        ("buijs-ballot-annalen-103-1858-p240-head.jpg", "Printed first page of a paper in a German physics periodical, with a title and an author line"),
        ("buijs-ballot-portrait-pre1923.jpg", "Oval portrait of an elderly man with white hair and a white beard, with a printed signature at the lower right"),
    ], """(1) Head of p. 240 of C. H. D. Buijs-Ballot's paper, <em>Annalen der Physik und Chemie</em> volume 103, No. 2 (1858), leaf 63 of the copy on archive.org (item <code>sim_annalen-der-physik_1858_103_2</code>); public domain by age (he died in 1890). The page number is from the scan data of the item, and the file was not looked at again after it was downloaded; the page was read on the image for this section. (2) An oval portrait of an elderly man with white hair and a white beard, with a printed signature at the lower right (not read), from Wikimedia Commons, where the title of the file spells the name "Buys Ballot"; the identity of the sitter rests on that title. The maker is not named (the source that Commons gives is a press-photo page of the Museum Boerhaave, archived in 2003), the date is given only as "prior to 1 January 1923", and the public-domain status therefore rests on that date tag alone.""")
    fig("9", "#### 1. The answer by name, and what it denies (pp. 239 to 241)", "img-clausius-1858", [
        ("clausius-annalen-105-1858-p239-head.jpg", "Printed first page of a paper in a German physics periodical, with a long title and an author line"),
    ], """Head of p. 239 of R. Clausius's paper of 1858 on the mean length of the paths of the molecules, <em>Annalen der Physik und Chemie</em> volume 105, No. 10, leaf 78 of the copy on archive.org (item <code>sim_annalen-der-physik_1858_105_10</code>). Public domain by age (Clausius died in 1888). The page number is from the scan data of the item, and the file was not looked at again after it was downloaded; the page was read on the image for this section.""")
    assert sorted(FIGS_PLACED) == sorted(ASPECT), "every image of ch20/img is placed once"
    # the text that names the images
    sub("3", "The candidates are the head of p. 1 (leaf 29 of the scan, leaf = page + 28) and Plate 1 (leaf 109); both are from a volume of 1892.",
        "Fig. 20.5 shows the head of p. 1 (leaf 29 of the scan, leaf = page + 28), and Fig. 20.6 shows Plate 1 (leaf 109) and Plate 2 (leaf 111); all are from the volume of 1892.")
    sub("4", "The image that this episode uses is the head of p. 107 of the memoir (the title, the author line and \"Read October 3, 1848.\"; leaf 121 of the scan). Joule himself is shown by reference to the manifest of the images of chapter 15; this episode adds no portrait.",
        "Fig. 20.7 shows the head of p. 107 of the memoir (the title, the author line and \"Read October 3, 1848.\"; leaf 121 of the scan). This episode adds no portrait of Joule; the portraits of Joule are in chapter 15.")
    sub("5", "The images of this episode are the head of p. 315 of the *Annalen*", "The page images of this episode are the head of p. 315 of the *Annalen* (shown in Fig. 20.8)")
    sub("5", "the list that holds the line of Krönig.", "the list that holds the line of Krönig (not shown).")
    sub("6", "No image was chosen for the book in this episode; the licence of each scan is checked when the images are collected.[^206-27]",
        "No image of this episode is placed; Fig. 20.1 shows the head of the paper and Fig. 20.2 shows a portrait of Clausius.[^206-27]")
    sub("7", "No image was chosen for the book in this episode; the licence of each scan is checked when the images are collected.[^207-22]",
        "No image of this episode is placed; Fig. 20.1 shows the head of the paper.[^207-22]")
    sub("8", "No image was chosen for the book in this episode: a portrait of Buijs-Ballot and the head of p. 250 are candidates whose licence is read when the images are collected.[^208-20]",
        "Fig. 20.9 shows the head of p. 240 of the *Annalen* 103 and a portrait of Buijs-Ballot, whose maker is unknown.[^208-20]")
    sub("9", "Candidates for the book: the head of p. 239 with the title; p. 250 with the example and the number $61$; p. 258 with the date line \"Zürich den 14. August 1858\"; and a drawing of the cubic lattice with one sphere of action, to be made for the book, which is not made. The licence of each scan is read when the images are collected; the print is of 1858 and its author died in 1888 (to be checked at that time).[^209-33]",
        "Fig. 20.10 shows the head of p. 239 with the title. The page with the example and the number $61$ (p. 250) and the page with the date line \"Zürich den 14. August 1858\" (p. 258) were read on the image and are not shown. A drawing of the cubic lattice with one sphere of action is not made.[^209-33]")
    sub("5", "The licence of each scan was not checked here; it is checked when the images are collected. No portrait of Krönig was found.", "The licence of the head of p. 315 is given in the caption of Fig. 20.8. No portrait of Krönig was found.")
    sub("6", "No portrait of Clausius or Krönig was chosen here. The licence of each scan is checked when the images are collected.", "No image of this section is placed; the images of Clausius are in section 20.1 (Fig. 20.1 and Fig. 20.2).")
    sub("7", "No portrait or page head was chosen in this episode. The licence of each scan is checked when the images are collected.", "No image of this section is placed.")
    sub("8", "No portrait or page head was chosen here. The licence of each scan is checked when the images are collected.", "The licence of each image of Fig. 20.9 is given in its caption.")
    sub("9", "The licence of each file is not read here. Clausius died on 24 August 1888; a print of 1858 is in the public domain by age in the usual rules, to be checked for each file at collection.", "The licence of the head of p. 239 is given in the caption of Fig. 20.10; Clausius died on 24 August 1888.")
    # --- e6_figs END ---
    # --- e7_math BEGIN ---
    # ---------------- block M: Euler's number is the upright e in the math (N1 rule 1: the letter e is not used for two things)
    def _euler(m):
        return re.sub(r"(?<![A-Za-z\\])e(?=\s*\^)", lambda _: r"\mathrm{e}", m.group(0))
    EULER_N = gsub(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", _euler, flags=re.S)
    # --- e7_math END ---
    # --- e8_premises BEGIN ---
    # ---------------- block P: premises named at the steps of the two proofs of 20.9, and the forward pointer from 20.8 to (20.498)
    sub("9", "*Layer 2: the steps by hand.* The condition",
        "*Layer 2: the steps by hand.* Premises: P1, the filling of the example is one thousandth, which is the print's assumption (p. 250); P2, the relations (6) and (7) of the print; the relation $l=\\tfrac34 l'$ of (7) is proved in this chapter for equal speeds only ((20.492)) and is stated by the print for the general case ((20.485)); P3, the arithmetic of the decimal numbers, by hand. The condition")
    sub("9", "*Layer 2: the numbers, and the print's word \"überwiegende Mehrzahl\".* The values are",
        "*Layer 2: the numbers, and the print's word \"überwiegende Mehrzahl\".* Premises: P1, the law (5), $W=\\mathrm{e}^{-\\alpha x}$ ((20.489)), so that the share of the paths shorter than $x$ is $1-\\mathrm{e}^{-\\alpha x}$; P2, $x$ is $l'$, $2l'$, $3l'$ or $10l'$, with $\\alpha l'=1$ ((20.490)); P3, the values of the exponential function, by hand. The values are")
    sub("8", "Neither Buijs-Ballot nor Clausius gives this number in the pages read here. <!-- code: code/ch20/ep208_buijsballot.py §4 -->",
        "Neither Buijs-Ballot nor Clausius gives this number in the pages read here. Section 20.9 takes the number up again with stretches of different lengths in the law of the exponential ((20.498)): the length that is needed is then $2{,}26\\times10^{-4}$ m, half of this number. <!-- code: code/ch20/ep208_buijsballot.py §4 -->")
    # --- e8_premises END ---
    # --- e5_wording BEGIN ---
    # ---------------- block W: wording that the draft leaves unclear
    # a pointer to a part of the same section ("#### 3.") is written "part 3", so that it is not read as a section of the print or of the chapter
    PART_N = gsub(r"\bsection (\d) below", r"part \1 below", n=6)
    sub("1", "The sections that this episode read on the page image are these.", "The sections of the print that this section reads on the page image are these.")
    sub("3", "The factor of this section is the factor of section 3.", "The factor of this section is the factor of part 3 of the section.")
    sub("9", "the section 20.6 read the passage of 1857", "section 20.6 reads the passage of 1857")
    G("before an episode prints it", "before a section prints it", 1)
    # --- e5_wording END ---
    # --- e9_generic BEGIN ---
    # general rewrites that apply after the specific edits: working words of the section authors, program references, numbers
    def _units(m):
        return "<!-- code: code/ch20/units.py " + m.group(1).replace("ch20_modern_values.py", "code/ch20/ch20_modern_values.py") + " -->"


    GEN = {}
    GEN["units"] = gsub(r"\[units\.py ([^\]]*)\]", _units)
    GEN["codepart"] = gsub(r"`code/ch20/ep20\d_\w+\.py` section (\d+)", r"the program of this section, part \1")
    GEN["scriptpart"] = gsub(r"\b([Ss])cript §(\d+)", lambda m: ("Program" if m.group(1) == "S" else "program") + " part " + m.group(2))
    GEN["scripts"] = usub(r"\bscripts\b", "programs")
    GEN["script"] = usub(r"\bscript\b", "program")
    GEN["Script"] = usub(r"\bScript\b", "Program")
    GEN["episodes"] = usub(r"\bepisodes\b", "sections")
    GEN["episode"] = usub(r"\bepisode\b", "section")
    GEN["Episode"] = usub(r"\bEpisode\b", "Section")
    RENUM.update({
        "20.4a": "20.17", "20.5a": "20.18", "20.5b": "20.19", "20.6a": "20.20", "20.9a": "20.21", "20.10a": "20.22",
        "20.66a": "20.77", "20.66b": "20.78", "20.66c": "20.79", "20.68a": "20.80", "20.68b": "20.81",
        "20.121a": "20.143", "20.122a": "20.144", "20.122b": "20.145", "20.122c": "20.146", "20.123a": "20.147",
        "20.123b": "20.148", "20.124a": "20.149", "20.181a": "20.207", "20.190a": "20.208", "20.197a": "20.209",
        "20.245a": "20.266", "20.248a": "20.267", "20.255a": "20.268", "20.255b": "20.269"})
    sub("0", "for example (20.62a). Blocks", "for example a number with a letter after it. Blocks")      # the frame's example in the notation text (used for the seed only)
    GEN["renum"] = gsub(r"(?<![\d.])(20\.\d+[a-z])\b", lambda m: RENUM[m.group(1)])      # strict: an unknown letter number fails
    assert GEN == {"units": 21, "codepart": 28, "scriptpart": 22, "scripts": 1, "script": 6, "Script": 0, "episodes": 9,
                   "episode": 107, "Episode": 3, "renum": 64}, GEN
    # --- e9_generic END ---
    # EDITS-END

# ---------------------------------------------------------------- 2. head and the sections that move to the notation
head = EP["0"]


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
T_NOT, T_CON, T_UNC, T_NUM = ("Notation of the chapter", "Values that conflict", "Uncertainty: the method for each finding", "Numbering of the chapter")
sec_notation = hsec(head_main, T_NOT)
sec_conflict = hsec(head_main, T_CON)
sec_uncert = hsec(head_main, T_UNC)
sec_num = hsec(head_main, T_NUM)
for t in (T_NOT, T_CON, T_UNC, T_NUM, "Notes of the chapter head"):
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
    body = re.sub(r"^---\s*$", "", body, flags=re.M)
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


parts_joined = re.sub(r"\*\*\((20\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\(20\.\d+[a-z]?\)\*\*", text_body)) - len(re.findall(r"\*\*\(20\.\d+[a-z]?\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^200-n], then sections [^20k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {} if NOEDITS else dict(RENUM)
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch20" / f"ep20{k}.md").read_text(encoding="utf-8")
        for t in re.findall(r"\\tag\{([^}]*)\}", src):
            t2 = RENAMED_TAGS.get(t, t)
            assert out.count("\\tag{%s}" % t2) == 1, ("tag", t, t2, out.count("\\tag{%s}" % t2))
        for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
            assert ("[^%s]:" % nid) in out, ("note", nid)

if TO is not None:
    TO.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {TO}: {len(all_notes)} note definitions, {len(LOG)} edits, {n_unbolded} repeated bold labels made plain")
elif FORCE or not OUT.exists():
    OUT.write_text(out, encoding="utf-8", newline="\n")
    print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; PASS")
else:
    cur = OUT.read_text(encoding="utf-8")
    same = "identical to the file" if cur == out else "differs from the file (links, figures or repairs were added after assembly)"
    print(f"{OUT} exists and was not changed. Assembly in memory: {len(all_notes)} note definitions, "
          f"{len(LOG)} edits, {n_unbolded} repeated bold labels made plain; {same}; PASS")
