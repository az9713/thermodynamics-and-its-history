"""Assemble ch21/chapter21.md from the chapter head (frame Part 1) and the 9 section drafts ch21/ep211.md to ep219.md.
Usage (from ROOT): python -X utf8 code/ch21/assemble.py [--force] [--to FILE] [--no-edits] [--kept FILE]

Adapted from code/ch20/assemble.py. Order: chapter head (the book-text Part 1 of ch21/CH21-FRAME.md up to the head sections
that move to the notation), sections 21.1 to 21.9, the hand-written end matter (Notation of the chapter N1 to N6,
Not found, Problems, Solutions), then every note definition.
The head sections "Notation of the chapter" (rules and table of symbols), "Values that conflict", "Uncertainty" and
"Numbering of the chapter" are moved into the Notation of the chapter as N1 to N5 (first build only: they are then part
of the hand-written end matter). N6 (symbols that the sections add) is written by hand.
Every edit of stage W3 (joins, duplicates, headings, working names, corrections that the section authors could not see
across sections, the items of the FIX AT ASSEMBLY lists, the figures) is an (old, new) pair in the edit blocks of section 1 of this file;
each asserts its count, so a draft that changes makes the script stop. The drafts and the frame are read only.
The hand-written end matter is kept from the existing chapter21.md between the two END MATTER markers; before the first
write it can be given with --kept FILE (a scratch file). Without --force the script never overwrites chapter21.md: it
builds the text in memory, runs every assertion and compares the result with the file (prints PASS in both cases).
With --to FILE it writes the build to FILE. With --no-edits it builds the raw join of the drafts (use with --to).
chapter21.md was written by one plain run (the file did not exist). --force must never be used after that: the repairs
of stages W4, V and R are made in chapter21.md.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch21" / "chapter21.md"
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
EP = {k: (ROOT / "ch21" / f"ep21{k}.md").read_text(encoding="utf-8") for k in KEYS}
_frame = (ROOT / "ch21" / "CH21-FRAME.md").read_text(encoding="utf-8")
EP["0"] = _frame[_frame.index("## Chapter 21. Cannizzaro and the congress of Karlsruhe"):_frame.index("\n# Part 2.")]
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
assert EP["0"].startswith("## Chapter 21. Cannizzaro and the congress of Karlsruhe")
sub("0", "## Chapter 21. Cannizzaro and the congress of Karlsruhe", "# Chapter 21. Cannizzaro and the congress of Karlsruhe")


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
    # --- e1_words BEGIN --- working words of the section authors (draft terms; the generic block comes after)
    ORD = {"1": "first", "2": "second", "3": "third", "4": "fourth", "5": "fifth", "6": "sixth"}
    usub(r"\bPart ([1-6])\b", lambda m: "The " + ORD[m.group(1)] + " part", n=20)
    usub(r"\brecords (no vote|a vote|one vote|a debate|the claim)", r"reports \1", n=6)
    usub(r"\bThey record one vote", "They report one vote", n=1)
    G("(records 1427096 and 1427102)", "(items 1427096 and 1427102)")
    G("The records are deposits", "The items are deposits")
    G("Zenodo record ", "Zenodo item ", 2)
    gsub(r"catalogue record", "catalogue entry", n=5)
    G("known from the record only", "known from the catalogue entry only")
    G("The record is under a CC BY-SA", "The entry is under a CC BY-SA")
    G("the words of the record are the cataloguer's", "the words of the entry are the cataloguer's")
    usub(r" \(decision D\d+(?:\([ivx]+\))?\)", "", n=19)
    G("read on the image by the writer of that episode)", "read on the image)")
    usub(r"\bwriters\b", "authors")
    usub(r"\bwriter\b", "author")
    G(" A first list of names had Gerhardt 12 and Dumas 8, and the search of this episode gives 11 and 7. The difference is not explained. This book prints the two lists and does not choose a cause.", "")
    G("(a number printed to whole units has the step 1, and", "(a number printed to whole units is printed with a step of 1, and")
    G("claims two earlier passages,", "claims two passages of his earlier memoirs,")
    G("on the pages read again for this note", "on the pages read for this note")
    G("(21.138), IMG-IT in that episode, not re-read here)", "(21.138), IMG-IT in that episode)")
    G("this episode did not re-read the paper of 1850 and does not say", "this episode did not read the paper of 1850 and does not say")
    G("which reads in the machine text of a search result:", "which reads in the machine text of a web page found by search:")
    G("As the text of a search result gives them", "As the text of a web page found by search gives them")
    G("(the text of the search result has doubled letters", "(the text of that page has doubled letters")
    G("which reads, as quoted in a search result,", "which reads, as quoted in a web page found by search,")
    G("The text is machine text of a search result (OCR only)", "The text is machine text of a web page found by search (OCR only)")
    G("as quoted in the machine text of a search result (OCR only)", "as quoted in the machine text of a web page found by search (OCR only)")
    G("in the text of search results (SEC)", "in the text of web pages found by search (SEC)")
    G("The sources of this book give two months for the number:", "Two documents give two months for the number:")
    nsub("1", "211-2", "The sources of this book give May 1858 (a catalogue note) and 1 December 1858 (a date of the digitiser, as the sources of this book give it);", "A catalogue note gives May 1858 for the number, and a page of the digitiser gives 1 December 1858;")
    # translations of the quotations that have none (type: first words of the quotation, translation by this book)
    sub("3", '"Ciò fu proposto da Dumas nella sua classica memoria sur quelques points de la Théorie atomique (Annales de Chimie et de Physique Tom. 33, 1826)": "This was proposed by Dumas in his classical memoir ..."',
        '"Ciò fu proposto da Dumas nella sua classica memoria sur quelques points de la Théorie atomique (Annales de Chimie et de Physique Tom. 33, 1826)" (translation by this book: "This was proposed by Dumas in his classical memoir ...")')
    for _k, _q, _en in [
        ("5", "Recherches sur la chaleur spécifique des corps simples et des corps composés", "Researches on the specific heat of simple bodies and of compound bodies"),
        ("5", "elle pourra désormais servir de contrôle", "it will henceforth be able to serve as a control on the results of chemical analysis"),
        ("5", "PHYSIQUE CHIMIQUE.", "CHEMICAL PHYSICS. — Researches on the specific heat of simple bodies and of compound bodies; by Mr. V. Regnault, Mining Engineer. — First memoir"),
        ("5", "les minéralogistes savent très bien", "mineralogists now know very well, from the fine observations of Messrs. Gustave and Henri Rose"),
        ("5", "peut le remplacer en toutes proportions", "can replace it in all proportions in the fahlerz and in the bournonites"),
        ("5", "l'isomorphisme du chlorure de bismuth", "the isomorphism of bismuth chloride with antimony protochloride"),
        ("5", "PHYSIQUE. — Recherches", "PHYSICS. — Researches on the specific heat of simple bodies and of compound bodies; by Mr. V. Regnault. (Second memoir.) On the specific heats of solid and liquid compound bodies."),
        ("5", "la belle relation qu'ils avaient observée", "the fine relation that they had observed between the specific heat of simple bodies and their atomic weights"),
        ("5", "quand une mort prématurée", "when a premature death came to take him from science"),
        ("5", "sous le double point de vue", "from the double point of view of the atomic theory and of the theory of volumes"),
        ("5", "comprend, comme cas particulier", "includes, as a particular case, the law of Dulong and Petit"),
        ("5", "Recherches sur l'application de la chaleur spécifique", "Researches on the application of the specific heat of bodies to the determination of their so-called atomic weight"),
        ("5", "même Commission que pour le Mémoire", "same Commission as for the memoir of Mr. Regnault"),
        ("6", "Ueber die s. g. gepaarten Verbindungen und die Theorie", "On the so-called paired compounds and the theory of the polyatomic radicals"),
        ("6", "Ueber die Constitution und die Metamorphosen", "On the constitution and the metamorphoses of the chemical compounds and on the chemical nature of carbon"),
        ("6", "und, bei dem jetzigen Stand", "and, at the present state of chemical knowledge, for many cases possible"),
        ("6", "dass die Kohlenstoffatome selbst sich aneinander lagern", "that the carbon atoms themselves arrange themselves against one another"),
        ("6", "Lehrbuch der Organischen Chemie oder der Chemie", "Textbook of organic chemistry or of the chemistry of the carbon compounds by Dr. Aug. Kekulé, ordinary Professor of chemistry at the State University at Ghent. First volume. [...] Erlangen. Publisher Ferdinand Enke. 1861."),
        ("6", "dont on pourrait retrouver le germe", "of which the germ could be found in the works of Laurent, of Gerhardt and of Mr. Williamson"),
        ("7", "Je remonte aux éléments eux-mêmes", "I go back to the elements themselves, whose reciprocal affinities I study. This study suffices, in my view, for the explanation of all chemical combinations."),
        ("7", "La puissance de combinaison la plus élevée", "The highest combining power that is known for carbon is that of the second degree, that is to say 4"),
        ("7", "il trouve au carbone une physionomie", "he finds in carbon a particular physiognomy « in that it enters into combination with itself, a trait so characteristic that, according to him, it accounts for this important and still unexplained fact of the accumulation of molecules of carbon in organic combinations. In the compounds where 2, 3, 4, 5, 6, etc., molecules of carbon are bound together, it is carbon that serves as the link to carbon. »"),
        ("7", "A mon avis, elle rend compte", "In my opinion, it accounts for this important fact"),
        ("7", "Dans les composés où ... c'est le carbone", "In the compounds where ... it is carbon that serves as the link to carbon"),
        ("7", "Je crois que la seconde est signalée", "I believe that the second is pointed out here for the first time"),
        ("7", "Nous ne saurions lui accorder", "We cannot grant him that these properties are pointed out by him for the first time"),
        ("7", "M dans celle de M. Couper", "M in that of Mr. Couper, all the elements that belong to the first group"),
        ("7", "le germe dans les travaux de Laurent", "the germ in the works of Laurent, of Gerhardt and of Mr. Williamson"),
        ("8", "l'élégance et la pureté de diction", "the elegance and the purity of diction that formerly charmed his numerous and sympathetic audience at the Sorbonne"),
        ("8", "M. Boussingault propose M. Dumas", "Mr. Boussingault proposes Mr. Dumas, to whom the presidency is awarded by acclamation. The agenda being exhausted, the session is closed at three o'clock."),
        ("8", "Voici comment la *Revue germanique* rend compte", "Here is how the *Revue germanique* gives an account, after Mr. Grandeau, of the two sessions that ended the meeting of the chemists at Carlsruhe"),
    ]:
        trans(_k, _q, _en)
    sub("3", '"sur quelques points de la Théorie atomique" and', '"sur quelques points de la Théorie atomique" (translation by this book: "on some points of the atomic theory") and')
    sub("8", '("Three sessions sufficed, not to found all that, but to take the watchword for a next meeting")', '(translation by this book: "Three sessions sufficed, not to found all that, but to take the watchword for a next meeting")')
    sub("9", '(the mean values of the speeds stand in the inverse ratio of the square roots of the molecular weights)', '(translation by this book: "the mean values of the speeds stand in the inverse ratio of the square roots of the molecular weights")')
    # --- e1_words END ---
    # --- e2_decisions BEGIN --- decision numbers and other working labels of the drafts
    gsub(r" Decisions applied: D12 \([^\n]*?\) and D13 \([^\n]*?\)\.", "", n=1)
    gsub(r" Decisions applied: D4 \([^\n]*?\) and D20 \([^\n]*?\)\.", "", n=1)
    gsub(r" Decision D11: this book does not write", " This book does not write", n=1)
    gsub(r" Decision D5\(iii\): both documents", " Both documents", n=1)
    gsub(r" Decision D\d+ \(a name on a list is a place\)\.", "", n=1)
    gsub(r" Decision D\d+\.(?=\n|$| )", "", n=5)
    gsub(r"; see decision D13\.", ".", n=1)
    gsub(r"; decision D2\.", ".", n=1)
    gsub(r" \(D\d+\)", "", n=2)
    G("This is decision D5 applied to a difference of sources.", "This book gives both readings and does not choose.")
    G("no conversion; the sentence of decision D7 is written once, in 21.2", "no conversion; the sentence on the reference to half a molecule of hydrogen is written once, in 21.2")
    G(" (the first report of the lives said p. 985 for both)", "")
    G(" (the search of the text of the translation) against **12** and **8** in the first list of names.", " (the search of the text of the translation).")
    G("Friday 20 May 1910** (Zingales 2012 p. 80)", "Friday 20 May 1910** (Zingales 2012 p. 83)")
    sub("6", "„über die s. g. gepaarten Verbindungen und über die Theorie der mehratomigen Radicale\"", "„über die s. g. gepaarten Verbindungen und über die Theorie der mehratomigen Radicale“")
    sub("6", "for n = 2, ..., 7)", "for n = 2 to 7)")
    sub("8", "would adopt ((21.428)),.", "would adopt (21.428).")
    sub("5", "156,83 (13.80); chloride of magnesium, 116.955 against 118,54 (1.59); bromide of silver, 172.210 against 173,31 (1.10); chloride of potassium, 161.276 against 161,19 (0.086) and perchloride of tin, 119.686 against 119,59 (0.096)",
        "156,83 (difference 13.80); chloride of magnesium, 116.955 against 118,54 (difference 1.59); bromide of silver, 172.210 against 173,31 (difference 1.10); chloride of potassium, 161.276 against 161,19 (difference 0.086) and perchloride of tin, 119.686 against 119,59 (difference 0.096)")
    sub("6", "The head of the séance (p. 361) is described in note 1; the inference that p. 378 is in that séance is stated in (21.311).",
        "The head of the séance (p. 361) and the inference that p. 378 is in that séance are stated in (21.311).")
    sub("7", "See episode 21.6, note 13.", "See episode 21.6, the note on the extract of Couper's paper that begins \"Kekulé (Compt. rend. XLVII, 378) hat hervorgehoben\".")
    sub("7", "(note 10 there)", "(the note on names and relations there)")
    sub("7", "episode 21.6, notes 5 and 10.", "episode 21.6, the notes on the machine text and on names and relations.")
    # --- e2_decisions END ---
    # --- e3_types BEGIN --- every note says what kind of statement it is (type D, R, H or not a claim about the past)
    NCL = "Not a claim about the past."
    nsub("1", "211-8", "Type RECOMPUTED.", NCL + " RECOMPUTED.")
    nsub("1", "211-11", "Type OCR.", "Type D, OCR.")
    nsub("2", "212-9", "Type COMPUTED BY THIS BOOK.", NCL + " COMPUTED BY THIS BOOK.")
    nsub("4", "214-13", "Type COMPUTED BY THIS BOOK, from modern constants.", NCL + " COMPUTED BY THIS BOOK, from modern constants.")
    nsub("6", "216-5", "Type OCR.", "Type D, OCR.")
    for _k, _nid, _t in [
        ("0", "210-2", "Type R for the lives and their dates (secondary sources); the relations are labelled in each section."),
        ("0", "210-3", NCL),
        ("0", "210-4", NCL),
        ("6", "216-2", "Type D."), ("6", "216-4", "Type D."), ("6", "216-6", "Type D."), ("6", "216-8", "Type D."),
        ("6", "216-9", "Type D."), ("6", "216-10", "Type D."), ("6", "216-11", "Type D."),
        ("6", "216-12", "Type D for the printed inputs; the scale is COMPUTED BY THIS BOOK (" + NCL.rstrip(".") + ")."),
        ("6", "216-13", "Type D."),
        ("7", "217-2", "Type D."),
        ("7", "217-6", "Type D for the page; the sums are RECOMPUTED (" + NCL.rstrip(".") + ")."),
        ("7", "217-11", "Type D for the pairs; the check is a test by this book (" + NCL.rstrip(".") + ")."),
        ("7", "217-13", "Type D."), ("7", "217-15", "Type D."),
        ("7", "217-18", "Type R (a speech of 1890 on earlier years)."),
        ("7", "217-19", "Type R."), ("7", "217-20", "Type D."),
        ("7", "217-21", "Type D for the pages read; the counts are by this book."),
        ("8", "218-6", "Type D."), ("8", "218-8", "Type D."), ("8", "218-9", "Type D."),
        ("8", "218-12", "Type D for the print and for the letter of 1860 (the letter through secondary texts, SEC)."),
        ("8", "218-13", "Type D for the numbers of the prints and of the letter; the ratio 5/4 is COMPUTED BY THIS BOOK."),
        ("8", "218-15", "Type D."), ("8", "218-17", "Type D (a catalogue entry)."), ("8", "218-18", "Type D."),
        ("9", "219-2", "Type R."), ("9", "219-3", "Type R."), ("9", "219-4", "Type R."), ("9", "219-5", "Type R."),
        ("9", "219-6", "Type D."),
        ("9", "219-7", "Type D for the table; the check is by this book (" + NCL.rstrip(".") + ")."),
        ("9", "219-8", "Type D."),
        ("9", "219-9", "Type D for the pages; the proof is by this book (" + NCL.rstrip(".") + ")."),
        ("9", "219-11", "Type D for the extracts of the letter; type R for the words of the memoir that quotes them."),
        ("9", "219-13", "Type D for the extract and type R for the introduction."),
        ("9", "219-14", "Type R."), ("9", "219-15", "Type R."),
        ("9", "219-16", "Type D for the Sunto; type R for the later texts."),
        ("9", "219-17", "Type R."), ("9", "219-18", "Type R."), ("9", "219-19", "Type R."),
    ]:
        note_add(_k, _nid, _t)
    # --- e3_types END ---
    # --- e4_content BEGIN --- main-session decisions, earlier-chapter claims and head fixes
    # earlier chapters (checked by grep: ch20 closing paragraph and note 209-36; ch14; ch10)
    sub("1", "Chapter 20 ends by going back to this letter and gives four facts about it, which this episode does not repeat. A note of chapter 20 to its closing paragraph says that the chapter did not open the Italian page of 1858 on which the name of Clausius stands, and that it takes the words of that sentence as another source gives them. This episode reads the Italian p. 323 on the image (section 3) and says what the page prints.",
        "Chapter 20 ends by going back to this letter. It gives the date, Friday 12 March 1858, and the counts of 155 days to the paper of Clausius dated Saturday 14 August 1858 and of 190 days to the lecture at Karlsruhe. It says that the letter names Clausius once, in the words \"da Gay-Lussac a Clausius\", with no paper and no year, and that the meeting of naturalists and physicians at Karlsruhe in September 1858 is a different meeting from the congress of chemists at Karlsruhe in 1860. A note of chapter 20 says that the chapter did not open the Italian page of 1858 on which the name of Clausius stands, and that it takes the words of that sentence from another source. This episode reads the Italian p. 323 on the image (part 3 below) and says what the page prints.")
    sub("1", " Every claim about what an earlier chapter says is a quotation of that chapter, found again by search in its text before this episode prints it.", "")
    sub("1", "The first two counts are those of the closing paragraph of chapter 20, found there again by search; this episode gives them", "The first two counts are those of the closing paragraph of chapter 20; this episode gives them")
    sub("0", "- **From chapter 14.** Regnault's specific heats and his air. Chapter 21 does not use the air. The two notices of 1840 and 1841 are not in the results of chapter 14.",
        "- **From chapter 14.** Regnault's numbers for steam and his specific heat of air of 1853. Chapter 14 quotes Regnault's later words that his researches on the specific heats of solids and liquids were published in 1840 and in 1841; it does not read the two notices. Chapter 21 reads them in section 21.5 and does not use the air.")
    sub("3", "chapter 10 gives its words, (10.140) and (10.270), and does not prove it", "chapter 10 gives the words of Avogadro in (10.140) and (10.270) and the letter of Ampère in (10.240), and does not prove it")
    # head: Piria wrote three letters (the section on the later accounts reads three)
    sub("0", "Monday 4 January 1864 and Friday 3 March 1865 (two letters of Piria, quoted in 1883)", "Monday 4 January 1864, Friday 3 March 1865 and Saturday 8 April 1865 (three letters of Piria, quoted in 1883)")
    sub("0", "(teacher of Cannizzaro; two letters of 1864 and 1865)", "(teacher of Cannizzaro; three letters of 1864 and 1865)")
    sub("0", "two letters of Piria of 1864 and 1865, quoted in 1883", "three letters of Piria of 1864 and 1865, quoted in 1883")
    for _a, _b in [("(21.1) to (21.18)", "(21.1) to (21.22)"), ("(21.61) to (21.77)", "(21.61) to (21.81)"), ("(21.241) to (21.254)", "(21.241) to (21.261)"),
                   ("(21.301) to (21.318)", "(21.301) to (21.325)"), ("(21.361) to (21.380)", "(21.361) to (21.384)"), ("(21.481) to (21.498)", "(21.481) to (21.505)")]:
        assert _a in EP["0"], _a
        EP["0"] = EP["0"].replace(_a, _b)
    # section 21.8: the translation of 1984 is cited without its translators; the four signatories; the three letters of Piria
    sub("8", "in the English translation of Greenberg and Clark printed in Nye's collection of 1984 (this book read it as the page of a web version, without seeing the print)",
        "in an English translation of 1984 (this book read it as the page of a web version, without seeing the print)")
    nsub("8", "218-11", "The English translation by Greenberg and Clark of Wurtz's minutes, in Nye (ed.), *The Question of the Atom* (1984), read as a page of a web version, not as the printed book (SEC). The words in quotation marks are the translators' English.",
         "The English translation of 1984 of Wurtz's minutes, read as a page of a web version, not as the printed book (SEC). The words in quotation marks are the English of that translation.")
    sub("8", "no document read by this book ties him to Cannizzaro. Of Piria, the only documents of tie with Cannizzaro found are two letters, of Monday 4 January 1864 and Friday 3 March 1865, printed in Cannizzaro's memoir of 1883, and the second says",
        "no document read by this book shows a personal relation between him and Cannizzaro. Of Piria, the only documents that show a personal relation with Cannizzaro are three letters, of Monday 4 January 1864, Friday 3 March 1865 and Saturday 8 April 1865, printed in Cannizzaro's memoir of 1883 and read by this book on the page image (section 21.9), and the second says")
    sub("8", "it is a statement of Piria in 1865, about four and a half years after the congress, and it is type R.", "it is a sentence of a letter of Piria of 1865, about four and a half years after the congress, and it is type D (the letter as the print of 1883 gives it).")
    sub("8", "This is a tie by letter, known from the catalogue entry only.", "This is a letter, known from the catalogue entry only.")
    nsub("8", "218-17", "Relation: Cannizzaro to Kekulé, a tie by letter, one direction,", "Relation: Cannizzaro to Kekulé, a letter, one direction,")
    rnote("8", "218-16", "The four signatories. SEC for the list. The letters of Piria are quoted in Cannizzaro, *Sulla vita e sulle opere di Raffaele Piria* (Turin 1883), pp. 52 to 56; the extracts were read on the page image of the print of 1883 (section 21.9), and the weekdays are computed in the program of this section, part 1. Type D for the sentence of 1865, a sentence of a letter of Piria that the print of 1883 quotes (about four and a half years after the congress); type R for the memoir of 1883 as an account.")
    sub("8", "the pamphlet of the Sunto of 1858 that Cannizzaro is said to have distributed,", "the pamphlet of the Sunto of 1858 that Pavesi is said, in two entries of 1975 and 2014, to have handed out,")
    # symbols: Lemma L uses P_i for the numerators (N is the number of molecules in the same section); the display (21.136) has text, not letters
    _i = EP["3"].index("Lemma L.")
    _j = EP["3"].index("\n", _i)
    _seg = EP["3"][_i:_j]
    assert _seg.count("N_i") == 5 and _seg.count("N_1,\\dots,N_k") == 1, (_seg.count("N_i"), _seg.count("N_1,\\dots,N_k"))
    EP["3"] = EP["3"][:_i] + _seg.replace("N_1,\\dots,N_k", "P_1,\\dots,P_k").replace("N_i", "P_i") + EP["3"][_j:]
    sub("3", "e(\\mathrm{Hg}\\,{\\rm in\\ calomel})=1,\\ e(\\mathrm{Hg}\\,{\\rm in\\ the\\ sublimate})=2;", "e(\\mathrm{Hg}\\ \\text{in calomel})=1,\\ e(\\mathrm{Hg}\\ \\text{in the sublimate})=2;")
    sub("8", "to leave Carlsruhe that day", "to leave Karlsruhe that day")  # the print spells the town Carlsruhe only inside its quotations
    # --- e4_content END ---
    # --- e6_figs BEGIN ---
    # ---------------- block F: the 14 images of ch21/img in 8 figures + 1 (captions after img/MANIFEST.md; the width over the height sets the flex value)
    ASPECT = {
        "kekule-lehrbuch-1861-titlepage.jpg": 0.598,
        "couper-annales-53-1858-p469-head.jpg": 0.559, "couper-annales-53-1858-p480-formulae.jpg": 0.559, "couper-annales-53-1858-p481-formulae.jpg": 0.559,
        "revue-germanique-11-1860-p726-letter.jpg": 0.641, "revue-germanique-11-1860-p727-circular.jpg": 0.641,
        "moniteur-scientifique-1860-p984-congress.jpg": 0.713, "chemical-news-1860-p226-congress.jpg": 0.729,
        "meyer-modernen-theorien-1864-titlepage.jpg": 0.551, "meyer-modernen-theorien-1864-p106.jpg": 0.557,
        "meyer-portrait-hornung-1883.jpg": 0.671, "cannizzaro-orazione-1863-titlepage.jpg": 0.621,
        "wurtz-doctrines-1869-p231.jpg": 0.568, "faraday-jcs-1872-p941-head.jpg": 0.657,
    }
    FIGS_PLACED = []
    FIG_IDS = []

    def fig(k, anchor, fid, items, caption):
        """Put a figure block before the heading line `anchor` of section k. items = [(file, alt text)]."""
        FIG_IDS.append(fid)
        n = len(FIG_IDS)
        imgs = "".join('<img src="img/%s" alt="%s" style="flex:%s">' % (f, alt, ASPECT[f]) for f, alt in items)
        block = '<figure id="%s" class="fig gallery">\n%s\n<figcaption><strong>Fig. 21.%d.</strong> %s</figcaption>\n</figure>\n\n' % (fid, imgs, n, caption)
        old = "\n" + anchor + "\n"
        assert EP[k].count(old) == 1, (k, anchor)
        EP[k] = EP[k].replace(old, "\n" + block + anchor + "\n")
        FIGS_PLACED.extend(f for f, _ in items)
        LOG.append(k)

    fig("6", "#### 5. Names, the book of 1861 and the scale", "img-kekule-lehrbuch", [
        ("kekule-lehrbuch-1861-titlepage.jpg", "Printed title page of a German textbook of organic chemistry, with the name of the publisher and the year 1861, and a library stamp"),
    ], """Title page of A. Kekulé, <em>Lehrbuch der organischen Chemie oder der Chemie der Kohlenstoffverbindungen</em> (translation by this book: "Textbook of organic chemistry or of the chemistry of the carbon compounds"), Erster Band (Erlangen: Verlag von Ferdinand Enke, 1861), with a library stamp. The file is from Wikimedia Commons ("Kekulé, Friedrich August – Lehrbuch der Organischen Chemie, 1861 – BEIC 6594362"), a scan of the BEIC partnership. Public domain by age of the print (Kekulé died in 1896); the Commons template is PD-old-70-expired, and that tag is the uploader's claim. The text of this section was read in another copy, the scan of the Bavarian State Library (archive.org item <code>10073032bsb</code>).""")
    fig("7", "#### 2. The long paper, the argument, and the English print", "img-couper-annales", [
        ("couper-annales-53-1858-p469-head.jpg", "Printed first page of a paper in a French science periodical of 1858, with the name of the author below the title"),
        ("couper-annales-53-1858-p480-formulae.jpg", "Printed page of the same paper with text and drawn chemical formulae of wood spirit and of alcohol"),
        ("couper-annales-53-1858-p481-formulae.jpg", "Printed page of the same paper with drawn chemical formulae of alcohol and ether"),
    ], """Three pages of A.-S. Couper, "Sur une nouvelle théorie chimique" (translation by this book: "On a new chemical theory"), <em>Annales de chimie et de physique</em>, 3e série, tome 53 (Paris: Crochard, 1858; the paper of August 1858), from archive.org item <code>s696id13664690</code>. (1) P. 469 (leaf 479), the first page, with the header "(469)" and "Par M. A.-S. Couper" (translation by this book: "By Mr. A.-S. Couper"). (2) P. 480 (leaf 490): the text and the drawn formulae of wood spirit and of alcohol. (3) P. 481 (leaf 491): the drawn formulae of alcohol and ether, with the footer "Ann. de Chim. et de Phys., 3e série, t. LIII (Août 1858)" and the signature mark "31", which is a mark of the volume and not the page number. The formulae are shown as printed. Public domain by age of the print (Couper died in 1892); the rights field of the item reads Public Domain Mark 1.0.""")
    fig("8", "#### 1. The circular", "img-revue-germanique", [
        ("revue-germanique-11-1860-p726-letter.jpg", "Printed page with the head of a column headed with the town Carlsruhe and the date 5 September"),
        ("revue-germanique-11-1860-p727-circular.jpg", "Printed page with the introduction of a letter to the chemists of the various countries, with a blurred digit in the date"),
    ], """Pages 726 and 727 of the <em>Revue germanique</em>, volume 11 (1860), from a Google scan on archive.org (item <code>revuegermanique00onzigoog</code>). (1) P. 726 (leaf 732): the head of the "Courrier littéraire et scientifique", "Carlsruhe, le 5 septembre" (translation by this book: "Carlsruhe, the 5th of September"). (2) P. 727 (leaf 733): the letter introduced as "adressée le 1? juin dernier aux chimistes des divers pays" (translation by this book: "addressed on the 1? of last June to the chemists of the various countries"); the day digit is blurred on this scan, and section 21.8 gives both readings, 15 and 16 June. The report is signed L. Grandeau. Public domain by age of the print. The scan carries the status NOT_IN_COPYRIGHT; Google's usage note is a request and not a licence.""")
    fig("8", "#### 2. The three sessions in the print of 1860", "img-moniteur-chemical-news", [
        ("moniteur-scientifique-1860-p984-congress.jpg", "Printed page of a French journal with the heading Congrès des chimistes à Carlsruhe and a report in two columns"),
        ("chemical-news-1860-p226-congress.jpg", "Printed page of an English journal with the heading The Congress of Chemists at Carlsruhe and a numbered list of propositions"),
    ], """(1) P. 984 of the <em>Moniteur scientifique</em>, tome 2, 92nd livraison, 15 October 1860 (Paris: Quesneville), archive.org item <code>lemoniteurscient2185unse</code>, leaf 1002 (a Getty Research Institute scan): the header "CONGRÈS DES CHIMISTES", "CONGRÈS DES CHIMISTES A CARLSRUHE (GRAND-DUCHÉ DE BADE)", the first session as "Lundi 9 septembre" (translation by this book: "Monday 9 September", a date that section 21.8 shows to be an error of the print) and the banquet of 120 places ("banquet de 120 couverts"; translation by this book: "banquet of 120 covers"). (2) P. 226 of the <em>Chemical News</em> of 20 October 1860, a Google scan on archive.org (item <code>chemicalnewsand05croogoog</code>, leaf 558): "The Congress of Chemists at Carlsruhe", the list of propositions (1st to 5th), "Professor Kekulé spoke" and "Professor Cannizzaro ... combated the ideas of M. Kekulé"; the English text has a banquet laid for 120 persons and "Monday the 3rd of September". Public domain by age of the prints; the Moniteur item has no licence field, and the Google scan carries Google's usage note, a request and not a licence.""")
    fig("9", "#### 3. The book of Lothar Meyer, Breslau, 1864", "img-meyer-book", [
        ("meyer-modernen-theorien-1864-titlepage.jpg", "Printed title page of a German book of 1864 on the modern theories of chemistry, with the place Breslau and the publisher"),
        ("meyer-modernen-theorien-1864-p106.jpg", "Printed page of the same book with a paragraph and three numbered footnotes"),
    ], """Two pages of Lothar Meyer, <em>Die modernen Theorien der Chemie und ihre Bedeutung für die chemische Statik</em> (translation by this book: "The modern theories of chemistry and their significance for chemical statics") (Breslau: Verlag von Maruschke & Berendt, 1864), archive.org item <code>b22371333</code>. (1) The title page (leaf 4); the overlay "Digitized by the Internet Archive in 2015" of the archive is printed over the page. (2) P. 106 (leaf 114): the sentence that Cannizzaro, Kopp and Kekulé stated the view "fast gleichzeitig und unabhängig voneinander" (translation by this book: "almost at the same time and independently of one another"), with the footnotes *, ** and *** (the Sunto, Kopp, Kekulé). Public domain by age of the print (Meyer died in 1895); the rights field of the item reads Public Domain Mark 1.0.""")
    fig("9", "#### 3. The book of Lothar Meyer, Breslau, 1864", "img-meyer-portrait", [
        ("meyer-portrait-hornung-1883.jpg", "Black and white photograph of the head and shoulders of a man with a beard, on a card with a printed mount"),
    ], """Photograph of Lothar Meyer, head and shoulders, with the printed mount "W. Hornung, Jan. 11, 1883, Tübingen" (Wikimedia Commons file "Lothar Meyer 1883.jpg", 693 by 1033 pixels). The maker is the photographer Wilhelm Hornung (1834 to 1884, Wikidata Q2573309), so that the work is public domain by the age of its maker; the Commons tag is PD-old-100. Doubt: the link between this photographer and the studio at Tübingen rests on the Wikidata entry and its Commons category; the mount says Tübingen and its date, 11 January 1883, matches the Commons date.""")
    fig("9", "#### 4. The memoir of 1883 and the letters of Piria, 1864 and 1865", "img-cannizzaro-orazione", [
        ("cannizzaro-orazione-1863-titlepage.jpg", "Printed title page of an Italian inaugural oration of 1863 at the University of Palermo, with a handwritten note at the top right"),
    ], """Title page of S. Cannizzaro, <em>Orazione inaugurale per l'apertura degli studi dell'anno scolastico 1864 nella Regia Università di Palermo</em> (translation by this book: "Inaugural oration for the opening of the studies of the school year 1864 in the Royal University of Palermo") (Palermo: Tipografia Morvillo, 1863), archive.org item <code>orazioneinaugura00cann</code>, leaf 3 (a scan of the University of Illinois); a handwritten note stands at the top right. The text of this print is not read in this chapter. The page is shown as a print of Cannizzaro of 1863, the year before the first letter of Piria of 1864. Public domain by age of the print (Cannizzaro died in 1910); the item has no licence field.""")
    fig("9", "#### 5. Wurtz in 1869 and the Faraday Lecture of 1872", "img-wurtz-faraday", [
        ("wurtz-doctrines-1869-p231.jpg", "Printed page of a French book of 1869 on the history of chemical doctrines, with the header Doctrines actuelles"),
        ("faraday-jcs-1872-p941-head.jpg", "Printed first page of a lecture of 1872 in an English chemical journal, with a title and a heading"),
    ], """(1) P. 231 of Ad. Wurtz, <em>Histoire des doctrines chimiques</em> (translation by this book: "History of the chemical doctrines") (1869), archive.org item <code>histoiredesdoctr00wurt</code>, leaf 245 (a scan of the University of Toronto): the header "DOCTRINES ACTUELLES" and the sentence "a été énoncée pour la première fois en 1858 par M. Cannizzaro" (translation by this book: "was stated for the first time in 1858 by Mr. Cannizzaro"). (2) P. 941 of S. Cannizzaro, "Considerations on some Points of the Theoretic Teaching of Chemistry", the Faraday Lecture of Thursday 30 May 1872, <em>Journal of the Chemical Society</em>, volume 25, archive.org item <code>sim_journal-of-the-chemical-society-1862_1872_25</code>, leaf 954; the page number of the paper is read as printed (941). Public domain by age of the prints (Wurtz died in 1884, Cannizzaro in 1910); neither item has a licence field.""")
    assert sorted(FIGS_PLACED) == sorted(ASPECT), "every image of ch21/img is placed once"
    # --- e6_figs END ---
    # --- e9_generic BEGIN ---
    # general rewrites that apply after the specific edits: working words of the section authors, program references, numbers
    def _units(m):
        return "<!-- code: code/ch21/units.py " + m.group(1).replace("ch21_modern_values.py", "code/ch21/ch21_modern_values.py") + " -->"

    GEN = {}
    GEN["units"] = gsub(r"\[units\.py ([^\]]*)\]", _units)
    GEN["modern"] = gsub(r"\[ch21_modern_values\.py\]", "<!-- code: code/ch21/ch21_modern_values.py -->")
    GEN["progof"] = gsub(r"\b(program) `code/ch21/ep21\d_\w+\.py`", r"\1")
    GEN["progsec"] = gsub(r"`code/ch21/ep21\d_\w+\.py` §(\d+) and §(\d+)", r"the program of this section, parts \1 and \2")
    GEN["progsec1"] = gsub(r"`code/ch21/ep21\d_\w+\.py` §(\d+)", r"the program of this section, part \1")
    GEN["progbare"] = gsub(r"`code/ch21/ep21\d_\w+\.py`", "the program of this section")
    GEN["progmod"] = gsub(r"`code/ch21/ch21_modern_values\.py`", "the program of modern values<!-- code: code/ch21/ch21_modern_values.py -->")
    GEN["progmod2"] = gsub(r"`ch21_modern_values\.py`", "the program of modern values<!-- code: code/ch21/ch21_modern_values.py -->")
    GEN["scriptpart"] = gsub(r"\b([Ss])cript §(\d+)", lambda m: ("Program" if m.group(1) == "S" else "program") + " part " + m.group(2))
    GEN["scripts"] = usub(r"\bscripts\b", "programs")
    GEN["script"] = usub(r"\bscript\b", "program")
    GEN["Script"] = usub(r"\bScript\b", "Program")
    GEN["episodes"] = usub(r"\bepisodes\b", "sections")
    GEN["episode"] = usub(r"\bepisode\b", "section")
    GEN["Episode"] = usub(r"\bEpisode\b", "Section")
    print("GEN", GEN)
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


parts_joined = re.sub(r"\*\*\((21\.\d+[a-z]?)\)\*\*", _lab, text_body)
n_unbolded = len(re.findall(r"\*\*\((21\.\d+[a-z]?)\)\*\*", text_body)) - len(re.findall(r"\*\*\((21\.\d+[a-z]?)\)\*\*", parts_joined))

if kept is None:  # first build: seed
    seed = ("## Notation of the chapter\n\n### N1. Rules\n\n" + n1_rules +
            "\n\n### N2. Table of symbols\n\n" + n2_table +
            "\n\n### N3. Values that conflict\n\n" + sec_conflict +
            "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + sec_uncert +
            "\n\n### N5. Numbering\n\n" + sec_num + "\n\n### N6. Symbols that the sections add\n\n(stub)\n\n## Not found\n\n(stub)"
            "\n\n## Problems\n\n(stub)\n\n## Solutions\n\n(stub)")
    kept = seed

out = (parts_joined + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^210-n], then sections [^21k-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter (a tag or a note that an edit renames is listed in RENAMED)
RENAMED_TAGS = {} if NOEDITS else dict(RENUM)
if not NOEDITS:
    for k in KEYS:
        src = (ROOT / "ch21" / f"ep21{k}.md").read_text(encoding="utf-8")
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
