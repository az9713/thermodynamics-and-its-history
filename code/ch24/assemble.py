"""Assemble ch24/chapter24.md from the chapter head (frame Part 1) and the 8 section drafts ch24/ep241.md to ep248.md.
Usage (from ROOT): python -X utf8 code/ch24/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch23/assemble.py. Order: chapter head (the book-text Part 1 of ch24/CH24-FRAME.md up to the head sections
that move to the notation), sections 24.1 to 24.8, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section authors could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter24.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter24.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter24.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter24.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch24" / "chapter24.md"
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

KEYS = [str(i) for i in range(1, 9)]
EP = {k: (ROOT / "ch24" / f"ep24{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch24" / "CH24-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 24. Boltzmann: equilibrium and the H-theorem"):_frame.index("\n# Part 2.")]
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


def nsub(k, nid, old, new, n=1):
    """Replace `old` by `new` inside the note [^nid] of section k only; `old` must occur n times in that note."""
    pat = re.compile(r"^\[\^" + re.escape(nid) + r"\]:.*$", re.M)
    m = pat.search(EP[k])
    assert m, nid
    c = m.group(0).count(old)
    assert c == n, (nid, c, n, old[:80])
    EP[k] = EP[k][:m.start()] + m.group(0).replace(old, new) + EP[k][m.end():]
    LOG.append(k)


def trans(k, q, en, n=None):
    """After each quotation that begins with "q (q = the first words) in section k and has no 'translation by this book'
    within the next 900 characters, put (translation by this book: "en"). At least one insertion (n = exact number)."""
    key = '"' + q
    out, pos, c, found = [], 0, 0, 0
    while True:
        i = EP[k].find(key, pos)
        if i < 0:
            break
        found += 1
        j = EP[k].index('"', i + len(key)) + 1
        out.append(EP[k][pos:j])
        if "translation by this book" not in EP[k][j:j + 900].split("\n")[0]:
            out.append(' (translation by this book: "' + en + '")')
            c += 1
        pos = j
    out.append(EP[k][pos:])
    assert found >= 1 and (n is None or c == n), (k, found, c, n, q[:60])
    EP[k] = "".join(out)
    LOG.append(k)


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
assert EP["0"].startswith("## Chapter 24. Boltzmann: equilibrium and the H-theorem")
sub("0", "## Chapter 24. Boltzmann: equilibrium and the H-theorem", "# Chapter 24. Boltzmann: equilibrium and the H-theorem")


# ---------------------------------------------------------------- 1. the edits of stage W3
if not NOEDITS:
    # EDITS-BEGIN
    # ---- Euler's number is the upright \mathrm{e} in the math of every section (rule 1 of N1; symbol_scan.py)
    _MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
    _n_e = [0]

    def _euler(m):
        t = m.group(0)
        t = re.sub(r"\\mathrm\s+e(?![A-Za-z])", lambda mm: "\\mathrm{e}", t)
        t2 = re.sub(r"(?<![A-Za-z\\])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t)
        t2 = re.sub(r"(?<=[A-Za-z])e(?=\s*\^)", lambda mm: "\\mathrm{e}", t2)
        t2 = re.sub(r"\\log_e\s*", lambda mm: "\\ln ", t2)
        _n_e[0] += (t2 != t)
        return t2
    for _k in ALL:
        EP[_k] = _MATH.sub(_euler, EP[_k])
    # ---- specific edits of stage W3 (each asserts its count)
    # head
    sub("0", "or that Maxwell and Boltzmann had any tie before the citations of 1868 and 1873.**", "or that a citation of one man by the other, in 1868 or in 1873, is a tie between Maxwell and Boltzmann (a citation is no tie).**")
    # image paths are working names; the figures are placed in a later stage
    gsub(r" \(IMG, `ch24/img/[^`]+`\)", " (IMG)", n=2)
    gsub(r"\(IMG, `ch24/img/[^`]+` and `ch24/img/[^`]+`\)", "(IMG)", n=1)
    gsub(r", image `ch24/img/[^`]+`", "", n=2)
    nsub("1", "241-3", "(IMG, `ch24/img/theory-of-heat-1871-p308-being.jpg` and a scan of p. 309 downloaded for this episode)", "(IMG for both pages)")
    nsub("1", "241-7", "(IMG, the image of p. 442 in `ch24/img`)", "(IMG)")
    # head notes
    nsub("0", "240-1", " The episode writer checks each title against its page image.", " The labels P1 to P4 stand for these four papers in the whole chapter. Type D for the prints; type R for the session date of P1.")
    rnote("0", "240-2", "The lives rest on web biographies of Boltzmann (WEB) and on the prints named in the sections: Boltzmann, born Tuesday 20 February 1844 in Vienna (WEB); the paper of 8 February 1866; assistant at the Physical Institute (head of P1, 1868); venia confirmed Thursday 19 March 1868 (WEB); ordinary professor at Graz Thursday 17 June 1869 (WEB); Berlin 1 November 1871 (WEB); appointed in Vienna Saturday 30 August 1873 (WEB). The ties of the chapter, each with one source and one short quote in the section that reads it: **Clausius and Boltzmann: a tie by two letters of 1871, known through Clausius's print, and a printed exchange; Maxwell and Tait: a tie by letters printed in 1911; Maxwell and Boltzmann: citations only, not a tie.** Type R for the dates marked WEB; type H for the arrangement of the ties.")
    rnote("0", "240-3", "The order of the sections is the order of the first print in each, with one exception: 24.4 stands after 24.3 although P3 (13 April 1871) is older than the note of 16 May 1871 by 33 days and P2 has no session date; the order puts the print of 16 May 1871 after the two papers that it follows in time. The days of the head are computed by the program<!-- code: code/ch24/units.py §1 -->: Wednesday 11 December 1867 to Thursday 8 October 1868, 302 days; to Thursday 13 April 1871, 1219 days from the letter (917 from P1); to Tuesday 16 May 1871, 33 days after P3; to Thursday 10 October 1872, 546 days after P3; to Monday 22 September 1873, 2112 days after the letter and 347 days after P4; to Thursday 25 September 1873, 3 days; to Thursday 9 April 1874, 196 days. Thursday 8 February 1866 to Wednesday 11 December 1867 is 671 days; Thursday 17 June 1869 to Thursday 13 April 1871 is 665 days. Type H.")
    sub("0", "| (24.1) to (24.8) |", "| (24.1) to (24.12) |", n=2)
    sub("0", "| (24.61) to (24.80) |", "| (24.61) to (24.86) |", n=2)
    sub("0", "| (24.121) to (24.141) |", "| (24.121) to (24.143) |", n=2)
    sub("0", "| (24.241) to (24.252) |", "| (24.241) to (24.264) |", n=2)
    sub("0", "| (24.301) to (24.312) |", "| (24.301) to (24.321) |", n=2)
    sub("0", "| (24.361) to (24.369) |", "| (24.361) to (24.383) |", n=2)
    sub("0", "| (24.421) to (24.427) |", "| (24.421) to (24.429) |", n=2)
    sub("8", "The sum 2112 + 3 + 196 is 2311 days from the letter of 1867 to that print.", "The sum of 2112, 3 and 196, which is 2311 days from the letter of 1867 to that print, is the one of (24.1).")
    # 24.1: the 302 days, the attribution of Nature 9 p. 441 to 442, the notes
    sub("1", "Three hundred and two days after the letter,", "302 days after the letter,")
    sub("1", "has no signature on pp. 441 and 442 (the signature is not on a page that was read); a source of the book gives William Thomson as its author.",
        "has no signature on pp. 441 and 442. The catalogue entry of the scan names William Thomson as the author (type R: an entry read in 2026, not a signature read on a page; the signature, if the print has one, would stand on pp. 443 or 444, which were not read), and the Catechism of Knott p. 215 says that Thomson gave the name (OCR text only).")
    rnote("1", "241-9", "*Nature* 9 pp. 441 to 442 (IMG; p. 441 was read from a scan of the issue; the page carries the notice \"© 1874 Nature Publishing Group\"). The title on p. 441 is \"Kinetic Theory of the Dissipation of Energy\"; the first sentence is \"In abstract dynamics an instantaneous reversal of the motion of every moving particle of a system causes the system to move backwards\". The author's name is not on these two pages. The catalogue entry of the scan in the Internet Archive (item paper-doi-10_1038_009441c0, read on 19 December 2026; the entry states that its data come from the Crossref interface) gives the creator as \"WILLIAM THOMSON\". The book has no print of the signature: it names William Thomson as the author on the authority of that entry and of the Catechism (type R), and not on a signature that it read. The sentence of p. 442 about \"an army of Maxwell's 'intelligent demons'\" is quoted here for the date only. Type D for the print; type R for the name of the author.")
    # 24.2: a stray punctuation, the cross references to notes by number
    sub("2", "the one of (24.76) to (24.78),; his stated reason", "the one of (24.76) to (24.78); his stated reason")
    sub("2", "(list in note 14)", "(the pages not opened are named in the Situation of this section)")
    sub("2", "Maxwell 1879 as in note 2.", "Maxwell 1879 as in the note on the session date.")
    sub("2", "The pages opened are those of note 14.", "The pages opened are those named in the Situation of this section.")
    sub("2", "named in note [^242-14]", "named in note [^242-14]")
    # 24.3: the two h and the sign of chi are explained in 24.2 (24.70) and in (24.140); this block keeps what is new
    span("3", "**(24.143) The two $h$ and the sign of $\\chi$ in this episode.**", "\\tag{24.143}$$",
         "**(24.143) The letters of this section.** [comparison by this book; RECOMPUTED] The constant $h$ is the one of the form with $mc^2/2$, as in the two prints of 1871; its relation to the $h$ of circles is (24.70). The sign of $\\chi$ is (24.140). The print writes the right-hand sides of its eq. (3) as $\\chi_k$ and $\\lambda_i$; this book writes $V_k$ and $L_i$ so that $\\chi$ keeps one meaning in this section. <!-- code: code/ch24/ep243_p2.py §5 -->\n$$\\chi_k\\mapsto V_k,\\qquad\\lambda_i\\mapsto L_i\\quad(\\text{letters of this book}).\\tag{24.143}$$")

    # 24.3 notes: a reading made once and not kept
    nsub("3", "243-10", "A reading of an OCR text of the second paper, made once and not kept, found no sentence that names Clausius (24.4).", "A machine reading of an OCR text of the second paper found no sentence that names Clausius (24.4); it is not a check on the page images.")
    # 24.4
    sub("4", "Thirty-three days after the day on which it was laid before the Academy, Thursday 13 April 1871, a note is signed at Graz, on Tuesday 16 May 1871 (24.181).",
        "A note is signed at Graz on Tuesday 16 May 1871 (24.181), 33 days after the day on which that paper was laid before the Academy, Thursday 13 April 1871.")
    sub("4", "The book makes no claim about the 15 pages of the note that it did not open.", "The book makes no claim about the 17 pages of the note that it did not open.")
    sub("4", "(b) A machine reading of an OCR text of the second paper of 24.3, made once while the print was read and not repeated for this file, found no sentence that names Clausius;", "(b) A machine reading of an OCR text of the second paper of 24.3 found no sentence that names Clausius (it is not a check on the page images);")
    sub("4", "it is not a check on the page images, and the OCR text was not kept.", "it is not a check on the page images.")
    sub("4", '"Zur Priorität der Auffindung der Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und dem Principe der kleinsten Wirkung",', '"Zur Priorität der Auffindung der Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und dem Principe der kleinsten Wirkung" (translation by this book: "On the priority of the discovery of the relation between the second law of the mechanical theory of heat and the principle of least action"),')
    sub("4", '"Bemerkungen zu der Prioritätsreclamation des Hrn. Boltzmann",', '"Bemerkungen zu der Prioritätsreclamation des Hrn. Boltzmann" (translation by this book: "Remarks on the claim of priority by Mr. Boltzmann"),')
    sub("4", '"von denen am Schlusse noch die Rede seyn wird" are', '"von denen am Schlusse noch die Rede seyn wird" (translation by this book: "of which mention will be made at the end") are')
    # 24.5
    sub("5", "The next print of this chapter is dated Thursday 10 October 1872. It is 546 days after the second paper of 24.3, and 344 days after Wednesday 1 November 1871, the day on which Boltzmann is in Berlin (WEB). It is also 1463 days after Thursday 8 October 1868 and 347 days before Monday 22 September 1873.[^245-1] It is \"Weitere",
        "The print of this section is dated Thursday 10 October 1872: 546 days after the second paper of 24.3, 1463 days after Thursday 8 October 1868 and 347 days before Monday 22 September 1873.[^245-1] It is \"Weitere")
    sub("5", "this book prints no plate of the scan, see [^245-1]).", "this book prints no plate of the scan).")
    sub("5", "depends on it.[^245-6]", "depends on it.")
    nsub("5", "245-6", "The pages not opened are in note [^245-12].", "The pages not opened are listed in the last note of the Situation of this section.")
    sub("5", "This corrects the statement that the assumption on the number of collisions is named only in 1895 to 1896: the print of 1872 states", "The print of 1872 itself states")
    # 24.6
    nsub("6", "246-8", "(\"Auflösung der Gleichung 81) und Berechnung der Entropie\") is not from an image opened here (read in step 6); p. 361 was not opened here.", "(\"Auflösung der Gleichung 81) und Berechnung der Entropie\"; translation by this book: \"Solution of equation 81) and computation of the entropy\") is quoted at second hand: p. 361 was not opened on an image for this section.")
    nsub("6", "246-8", "are also not from images opened here (read in step 6); this episode cites", "are also not from images opened for this section; this episode cites")
    nsub("6", "246-10", "(read in step 6; no page image opened)", "(no page image opened)")
    sub("6", "[^246-2] <!-- code: none (algebra and reading) -->", " <!-- code: none (algebra and reading) -->")
    sub("6", "The reverse direction is 24.263: for (16a) the bracket of (16) is zero.[^246-5]", "The reverse direction is 24.263: for (16a) the bracket of (16) is zero.")
    sub("6", "The middle of the footnote is not copied here. ", "The middle of the footnote is not copied here.")
    # 24.7
    gsub(r"step 0\.01", "step size 0.01", n=2)
    sub("7", '(d) Every $u_q>0$ (the print says "Selbstverständlich kann keine der drei Grössen negativ oder imaginär werden", p. 317;', '(d) Every $u_q>0$ (the print says "Selbstverständlich kann keine der drei Grössen negativ oder imaginär werden", p. 317; translation by this book: "Of course none of the three quantities can become negative or imaginary";')
    # 24.8
    sub("8", '**(24.428) What the words "my shortness" can be read against.**', '**(24.428) What the word "shortness" of the letter can be set against.**')
    sub("8", '"hat Maxwell die Wahrscheinlichkeit der verschiedenen Zustände bestimmt (phil. mag. march. 1868)"', '"hat Maxwell die Wahrscheinlichkeit der verschiedenen Zustände bestimmt (phil. mag. march. 1868)" (translation by this book: "Maxwell has determined the probability of the different states")')
    sub("8", '"so fand Maxwell, dass die Anzahl jener Moleküle"', '"so fand Maxwell, dass die Anzahl jener Moleküle" (translation by this book: "so Maxwell found that the number of those molecules")')
    sub("8", '"Der erste Beweis jedoch, den Maxwell für diese Formel gab, wird von ihm selbst als unrichtig bezeichnet"', '"Der erste Beweis jedoch, den Maxwell für diese Formel gab, wird von ihm selbst als unrichtig bezeichnet" (translation by this book: "The first proof, however, that Maxwell gave for this formula is described by himself as incorrect")')
    sub("8", '"Dies und nichts anderes ist von Maxwell bewiesen worden"', '"Dies und nichts anderes ist von Maxwell bewiesen worden" (translation by this book: "This and nothing else has been proved by Maxwell")')
    sub("8", '"Maxwell\'s Versuche, a priori zu beweisen, dass seine Lösung die einzige sei, fehlschlagen mussten"', '"Maxwell\'s Versuche, a priori zu beweisen, dass seine Lösung die einzige sei, fehlschlagen mussten" (translation by this book: "Maxwell\'s attempts to prove a priori that his solution is the only one had to fail")')
    sub("8", 'that its hypothesis "bei warmen Körpern erfüllt, ja dass sie überhaupt erfüllbar ist, noch nicht geliefert ist"', 'that its hypothesis "bei warmen Körpern erfüllt, ja dass sie überhaupt erfüllbar ist, noch nicht geliefert ist" (translation by this book: "is satisfied for warm bodies, indeed that it can be satisfied at all, has not yet been given")')
    sub("8", "The ties of the two men are citations: the table has no letter, visit or meeting between them before 9 April 1874.", "The two men have no tie in the sources read: the table has citations, and no letter, visit or meeting between them before 9 April 1874.")
    nsub("8", "248-1", "(the image prints no page number; note 5)", "(the image prints no page number; see (24.424))")
    nsub("8", "248-7", "The table was made from the pages of note 1 and from the pages read in 24.1 to 24.6.", "The table was made from the pages listed in the first note of this section and from the pages read in 24.1 to 24.6.")
    nsub("8", "248-7", "is a machine count, made once while the text was read in step 6, and not repeated for this file.", "is a machine count over the text of that edition; no page image was opened for it.")
    # the steps of this book
    gsub(r"\b([Tt])he steps of this book", lambda m: m.group(1) + "he book's steps", n=None)
    # a title of a print in a note: translations
    sub("2", '"Es ist von selbst klar, daß in diesem Falle jeder Punkt der Ebene als Ort für das Centrum irgend eines der elastischen Kreise und jede Richtung für die Geschwindigkeitsrichtung desselben gleich wahrscheinlich ist"', '"Es ist von selbst klar, daß in diesem Falle jeder Punkt der Ebene als Ort für das Centrum irgend eines der elastischen Kreise und jede Richtung für die Geschwindigkeitsrichtung desselben gleich wahrscheinlich ist" (translation by this book: "It is clear of itself that in this case every point of the plane is equally probable as the place of the center of any of the elastic circles, and every direction as the direction of its velocity")')
    sub("2", '"so fand Maxwell, dass die Anzahl jener Moleküle in der Volumeinheit, deren Geschwindigkeit zwischen"', '"so fand Maxwell, dass die Anzahl jener Moleküle in der Volumeinheit, deren Geschwindigkeit zwischen" (translation by this book: "so Maxwell found that the number of those molecules in the unit of volume whose velocity lies between")')
    sub("3", '"Es ist ersichtlich, dass diese Voraussetzung jede überhaupt denkbare Bedingung des Beginnes des Zusammenstosses als speciellen Fall enthält"', '"Es ist ersichtlich, dass diese Voraussetzung jede überhaupt denkbare Bedingung des Beginnes des Zusammenstosses als speciellen Fall enthält" (translation by this book: "It is evident that this assumption contains as a special case every conceivable condition of the beginning of the collision")')
    # inner quotation marks of a title inside a quotation: single marks
    sub("3", 'Abhandlung „über das Wärmegleichgewicht mehratomiger Gasmoleküle" gefunden habe', "Abhandlung ‚über das Wärmegleichgewicht mehratomiger Gasmoleküle‘ gefunden habe")
    sub("6", '„Analytischer Beweis des zweiten Hauptsatzes aus den Sätzen über Wärmegleichgewicht" (s. dort Gleichung 18)', "‚Analytischer Beweis des zweiten Hauptsatzes aus den Sätzen über Wärmegleichgewicht‘ (s. dort Gleichung 18)")
    sub("6", '„Analytical proof of the second law from the theorems on heat equilibrium" (see there equation 18)', "‚Analytical proof of the second law from the theorems on heat equilibrium‘ (see there equation 18)")

    # ---- generic rewrites that run last
    GEN = {}
    GEN["codeparen"] = gsub(r"\s*\(`code/(ch24)/(\w+\.py)`\)", lambda m: "<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["unitsprog"] = gsub(r"`code/ch24/units\.py` §(\d+[a-z]*)(?: and §(\d+[a-z]*))?", lambda m: "the program of dates and units<!-- code: code/ch24/units.py §" + m.group(1) + (" and §" + m.group(2) if m.group(2) else "") + " -->")
    GEN["units"] = gsub(r"\s*\[units\.py ([^\]]*)\]", lambda m: "<!-- code: code/ch24/units.py " + m.group(1) + " -->")
    GEN["progbare"] = gsub(r"`code/(ch24)/(ep24\d_\w+\.py)`", lambda m: "the program of this section<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["progother"] = gsub(r"`code/(ch24)/(\w+\.py)`", lambda m: "the program of this book<!-- code: code/" + m.group(1) + "/" + m.group(2) + " -->")
    GEN["scripts"] = usub(r"\bscripts\b", "programs")
    GEN["script"] = usub(r"\bscript\b", "program")
    GEN["episodes"] = usub(r"\bepisodes\b", "sections")
    GEN["Episodes"] = usub(r"\bEpisodes\b", "Sections")
    GEN["episode"] = usub(r"\bepisode\b", "section")
    GEN["Episode"] = usub(r"\bEpisode\b", "Section")
    # ledger ids become a comment (a list of ids, with the space before it and an optional full stop)
    GEN["ledger"] = gsub(r"[ \t]*`24:L-?[LH]?24-[A-Z]?\d+`(?:(?:,|[ \t]+and|[ \t]+to)[ \t]*`24:L-?[LH]?24-[A-Z]?\d+`)*\.?", lambda m: "<!-- ledger: " + re.sub(r"[`]", "", m.group(0)).strip().rstrip(".") + " -->")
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


parts_joined = re.sub(r"\*\*\((24\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\((24\.\d+[a-z]?)\)\*\*", text_body)) - len(re.findall(r"\*\*\((24\.\d+[a-z]?)\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^240-n], then sections [^24k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {} if NOEDITS else dict(RENUM)
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch24" / f"ep24{k}.md").read_text(encoding="utf-8")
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
