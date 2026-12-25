"""Assemble ch02/chapter02.md from the 10 episode drafts and the chapter head of CH02-FRAME.md Part 1.
Usage (from ROOT): python -X utf8 code/ch02/assemble.py [--force]

Adapted from code/ch01/assemble.py. Order: chapter head (ep21.md head, then the frame sections
"Results that the chapter takes from outside", "Results that the chapter proves", "Units of the time"),
episodes 2.1 to 2.10, "Notation of the chapter" (frame Rules, symbols, p0 values, uncertainty = N1 to N4),
the hand-written end matter (N5, N6, Not found, Problems, Solutions), then every note definition.
Every edit of step 8 (joins, duplicates, headings, symbols, internal citations, contradictions) is an
(old, new) pair below; each asserts its count, so a draft that changes makes the script stop.
The drafts, the frame and chapter 1 are read only. The hand-written end matter is kept from the
existing chapter02.md between the two END MATTER markers; without --force the script refuses to run
when chapter02.md exists.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch02" / "chapter02.md"
START, END = "<!-- HAND-WRITTEN END MATTER START -->", "<!-- HAND-WRITTEN END MATTER END -->"
if OUT.exists() and "--force" not in sys.argv:
    sys.exit(f"{OUT} exists. Use --force to rebuild it (the end matter between the markers is kept).")
kept = ""
if OUT.exists():
    old = OUT.read_text(encoding="utf-8")
    if START in old:
        kept = old.split(START, 1)[1].split(END, 1)[0].strip("\n")

KEYS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
EP = {k: (ROOT / "ch02" / f"ep2{k}.md").read_text(encoding="utf-8") for k in KEYS}
FRAME = (ROOT / "ch02" / "CH02-FRAME.md").read_text(encoding="utf-8")
LOG = []


def sub(k, old, new, n=1):
    """Replace `old` by `new` in episode k; `old` must occur exactly n times."""
    c = EP[k].count(old)
    assert c == n, (k, c, n, old[:80])
    EP[k] = EP[k].replace(old, new)
    LOG.append(k)


def span(k, a, b, new):
    """Replace the text from anchor a through anchor b (inclusive) in episode k; a must occur once."""
    assert EP[k].count(a) == 1, (k, a[:60])
    i = EP[k].index(a)
    j = EP[k].index(b, i) + len(b)
    EP[k] = EP[k][:i] + new + EP[k][j:]


def note_add(k, nid, text):
    """Append text to the end of note [^nid] in episode k."""
    pat = re.compile(r"^(\[\^" + re.escape(nid) + r"\]:.*)$", re.M)
    assert len(pat.findall(EP[k])) == 1, nid
    EP[k] = pat.sub(lambda m: m.group(1).rstrip() + " " + text, EP[k])


def resub_in(k, a, b, pat, rep, n):
    """Regex-replace inside the span from anchor a to anchor b of episode k; exactly n replacements."""
    i = EP[k].index(a)
    j = EP[k].index(b, i)
    seg, c = re.subn(pat, rep, EP[k][i:j])
    assert c == n, (k, pat, c, n)
    EP[k] = EP[k][:i] + seg + EP[k][j:]


# ---------------------------------------------------------------- 1. joins and duplicates
sub("1", "Episode 2.2 begins on that day", "§2.2 begins on that day")
sub("2", 'Episode 2.1 ended with Papin placed as a tutor in a house in London in September 1675, and with Huygens\'s request that he be known "sur tout de Monsieur Boile". The next document of the record is the meeting of the Royal Society of 22 May 1679, at which Hooke',
    'Papin, placed as a tutor in London in September 1675, appears next in the record at the meeting of the Royal Society of 22 May 1679, at which Hooke')
span("3", "On 23 November 1687 (Old Style) the Council", "p. 553).[^23-1]",
     "The payment of 23 November 1687 (Old Style), with which §2.2 closes, ended Papin's work for the Royal Society; the minute sends him to a professorship at Marburg (Birch, *History*, vol. IV, p. 553).[^23-1]")
span("3", 'and on p. 501: "mihi tunc temporis', "Mr Colbert\").[^23-9]",
     "and on p. 501 he recalls that he lived with Huygens in the royal library and made the experiment before Colbert himself (quoted in §2.1).[^23-9]")
span("4", 'Papin recalled a trial "quod à me olim', "thought a grenade had burst.",
     "Papin recalled the trial under Huygens in which air was forced into a glass vessel until it held sixty times its quantity and the vessel burst (quoted in full in §2.1).")
span("7", "In a letter that the editors of Huygens date to 1694, Huygens wrote of a man", "(OCR).[^27-3]",
     "In a letter that the editors of Huygens date to 1694, quoted in §2.4, Huygens wrote that Papin had asked his help to leave his post at Marburg; the edition does not name the recipient (OCR).[^27-3]")
sub("5", "Episode 2.4 ended at Kassel", "§2.4 ended at Kassel")
sub("6", "Episode 2.5 ended in London", "§2.5 ended in London")
span("9", "Episode 2.8 ended on p. 533", "speaks in the first person: \"N. B.",
     "§2.8 ended on p. 533 of Desaguliers's *Course of Experimental Philosophy*, vol. II (London, 1744), with the bargain to draw water for Mr. Back of Wolverhampton.[^29-1] The same page carries the first dated act of this episode, the italic note in the first person that §2.8 quotes in full: \"N. B.")
span("9", "Desaguliers's book prints in the same note that Newcomen and Calley, \"not being", "(p. 533).[^29-32]",
     "Desaguliers's book prints on the same page that Newcomen and Calley found what they sought \"by Accident\" (p. 533; quoted in full in §2.8).[^29-32]")
span("10", "Episode 2.9 ended at York Buildings", "Desaguliers saw or learned it (§2.9).",
     "§2.9 ended at York Buildings, by the Thames in London, with Desaguliers's words of 1744 that Savery made steam there \"eight or ten times stronger than common Air\".[^210-1] They do not say how or when Desaguliers saw or learned it.")
span("10", "Desaguliers had printed that Newcomen and Calley were \"not being", "Powers\".[^210-4]",
     "Desaguliers's book had printed that Newcomen and Calley found the engine \"by Accident\", without the mathematics \"to calculate the Powers\" (§2.8).[^210-4]")
# Savery's letters: 2.5 said "not read"; 2.7 read the Register copy on the image
sub("5", "The letters themselves were not read for this book.[^25-36]",
    "The Register copy of the letter read on 18 May 1709 (RBO/9/82, p. 211) was read on the page image and is quoted in §2.7.[^25-36]")
# (2.184) is the measured finding; the steel-yard balance is (2.184a)
sub("10", "worked the engine ((2.184), §2.9)", "worked the engine ((2.184a), §2.9)")
sub("10", "at Griff and Washington (2.184). The cost", "at Griff and Washington (2.184a). The cost")
# (2.239) with the competing hundred of 120 lb (2.182)
sub("10", "= 344\\,064 \\text{ lb·ft} = 10.752 \\text{ horses} = 53.76 \\text{ men}.\n\\end{aligned} \\tag{2.239}\n$$",
    "= 344\\,064 \\text{ lb·ft} = 10.752 \\text{ horses} = 53.76 \\text{ men}.\n\\end{aligned} \\tag{2.239}\n$$\n\nWith the competing hundred of 120 lb of (2.182), the same product is $32 \\times 120 \\times 6 \\times 16 = 368\\,640$ lb·ft a minute, 11.52 horses or 57.60 men. <!-- code: code/ch02/problems.py, Problem 2.8 -->")

# (2.172) was a bare number at the end of a paragraph: make it a label, as the other numbered claims
sub("8", 'The Oxhufwud of Triewald stands where Barney engraves "near 13 Hogsheads". The sources give no conversion for the Oxhufwud. [open or not found] (2.172)',
    '**(2.172)** [open or not found] The Oxhufwud of Triewald stands where Barney engraves "near 13 Hogsheads". The sources give no conversion for the Oxhufwud.')

# ---------------------------------------------------------------- 2. headings (one style: "## 2.k Place, years. Title", #### numbered work)
sub("5", "## 2.5 Savery, London 1698 to 1702", "## 2.5 London, 1698 to 1702. Savery: water raised by fire without a piston")
sub("5", "**The model at the Royal Society.** ", "#### 1. The model at the Royal Society\n\n")
sub("5", "**Savery's argument.** ", "#### 2. Savery's argument: suction and forcing\n\n")
sub("5", "**The measure of the work.** ", "#### 3. The measure of the work: horses, money and coal\n\n")
sub("6", "## 2.6 Amontons, Paris, 20 June 1699", "## 2.6 Paris, 20 June 1699. Amontons: a mill moved by fire, counted in horses")
sub("6", "**(2.110) Exp. I:", "#### 1. Exp. I to IV: the spring of air and heat\n\n**(2.110) Exp. I:")
sub("6", "**(2.114) Exp. V:", "#### 2. Exp. V and VI: horses and men\n\n**(2.114) Exp. V:")
sub("6", "**(2.118a) The Problème", "#### 3. The Problème of the loaded wheel\n\n**(2.118a) The Problème")
sub("6", "**The fire mill.** ", "#### 4. The fire mill: the chain of the 39 horses\n\n**The fire mill.** ")

# ---------------------------------------------------------------- 3. symbols (Notation, N1 rule 1; the scripts keep the old letters, N6)
# 2.3: g(r) -> kappa(r) (g is the acceleration of a falling body in 2.2, 2.7, 2.9, 2.10)
resub_in("3", "### Work", "[^23-1]:", r"(?<![\\A-Za-z_{])g(?=\(|'|\$ has|\$ falls)", r"\\kappa", 12)
# 2.4: delta (fraction of the stroke) -> varepsilon (delta is the work per measure of fuel, N2)
resub_in("4", "### Work", "### Consequence", r"\\delta", r"\\varepsilon", 8)
# 2.7: A, B -> Y_1, Y_2 (A is an area, N2); alpha, beta -> xi_1, xi_2 (beta is the steam ratio, N2)
sub("7", "write $A = \\sqrt{3x}$, $B = \\sqrt{3x-1}$", "write $Y_1 = \\sqrt{3x}$, $Y_2 = \\sqrt{3x-1}$")
sub("7", "(6\\sqrt{x}B)", "(6\\sqrt{x}\\,Y_2)", 3)
sub("7", "(1/A + 1/B)/(A+B) = 3/(2AB)", "(1/Y_1 + 1/Y_2)/(Y_1+Y_2) = 3/(2Y_1Y_2)")
sub("7", "1/(2\\sqrt3AB)", "1/(2\\sqrt3\\,Y_1Y_2)")
sub("7", "6x/(6\\sqrt{x}\\,Y_2) = \\sqrt{x}/B", "6x/(6\\sqrt{x}\\,Y_2) = \\sqrt{x}/Y_2")
_i = EP["7"].index("**Lemma (chord bound).**"); _j = EP["7"].index("*Steps.*", _i)
_seg = EP["7"][_i:_j]
_seg, _na = re.subn(r"\\alpha(?![a-z])", r"\\xi_1", _seg)
_seg, _nb = re.subn(r"\\beta(?![a-z])", r"\\xi_2", _seg)
assert _na >= 10 and _nb >= 10, (_na, _nb)
EP["7"] = EP["7"][:_i] + _seg + EP["7"][_j:]
assert "\\beta" not in re.sub(r"<!--.*?-->", "", EP["7"], flags=re.S), "beta left in 2.7"
# 2.8: l (stroke in feet) -> h (N2)
_i = EP["8"].index("*Symbols.* $l$"); _j = EP["8"].index("### Consequence", _i)
def _ren_l(m):
    return re.sub(r"(?<![\\A-Za-z_{])l(?![A-Za-z_])", "h", m.group(0))
_seg = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", _ren_l, EP["8"][_i:_j], flags=re.S)
EP["8"] = EP["8"][:_i] + _seg + EP["8"][_j:]
assert not re.search(r"\$[^$]*(?<![\\A-Za-z_{])l(?![A-Za-z_])[^$]*\$", EP["8"][_i:_j]), "l left in 2.8"
# 2.9: c (coal burned per time) -> C (c is the pounds in a long hundred in the same section)
sub("9", "The coal is a rate, $c$ = (coal burned)/(time)", "The coal is a rate, $C$ = (coal burned)/(time)")
sub("9", "$Q_w/c$", "$Q_w/C$")
# 2.10: W (weight of the pump load) -> Q (weight lifted, N2; W is work)
_i = EP["10"].index("*The third gap: what makes (S) hold"); _j = EP["10"].index("$$\n\\ddot s = \\frac{f(s)}{M(h)}", _i)
def _ren_W(m):
    return re.sub(r"(?<![\\A-Za-z_])W(?![A-Za-z_])", "Q", m.group(0))
_seg, _nw = re.subn(r"\$\$.*?\$\$|\$[^$]*\$", _ren_W, EP["10"][_i:_j], flags=re.S)
EP["10"] = EP["10"][:_i] + _seg + EP["10"][_j:]
assert _nw >= 3, _nw
sub("10", "(1 - p_r(s)) - kW, \\qquad", "(1 - p_r(s)) - kQ, \\qquad")
sub("10", "$kW/A = (\\ell/h)", "$kQ/A = (\\ell/h)")
assert "the same for all; friction" in EP["10"]

# ---------------------------------------------------------------- 4. internal citations in the body
GEN = [  # (regex, replacement) over all episodes
    (r"\[assumption, frame, Units\]", "[assumption, chapter head, Units]"),
    (r"\(frame, Units\)", "(chapter head, Units)"),
    (r", frame, Units([;\]),])", r", chapter head, Units\1"),
    (r"CH02-FRAME, units table", "chapter head, Units"),
    (r"; frame, Units\]", "; chapter head, Units]"),
    (r"CH02-FRAME, notation rule (\d)", r"Notation, N1, rule \1"),
    (r"frame, Notation, rule (\d)", r"Notation, N1, rule \1"),
    (r"\(notation, rule (\d)\)", r"(Notation, N1, rule \1)"),
    (r"\(frame, Uncertainty\)", "(Notation, N4)"),
    (r"\(frame table, \$\\delta\$\)", r"(Notation, N2, $\\delta$)"),
    (r"\(frame table\)", "(Notation, N2)"),
    (r"p\. 111; frame table\)", "p. 111; Notation, N2)"),
    (r" \(tie event T\d+\)", ""),
]
for k in KEYS:
    for pat, rep in GEN:
        EP[k] = re.sub(pat, rep, EP[k])

sub("1", " (CH02-PLAN §10, rule 4).", ".")
sub("1", ' (REPORT 7.1, section 4, OC XXII: "Papin is not named in these passages").', ".")
note_add("1", "21-8", "That Papin is not named in these passages: REPORT 7.1, section 4.")
sub("1", " (REPORT 7.1, flag 8).[^21-11]", ".[^21-11]")
note_add("1", "21-11", "The small fractions: REPORT 7.1, flag 8.")
sub("1", " (tie T1 of REPORT 7.4; ledger 2:L-V2-5).", ".")
note_add("1", "21-6", "Tie T1 of REPORT 7.4; 2:L-V2-5.")
sub("2", " (tie T2 of REPORT 7.4).", ".")
note_add("2", "22-1", "Tie T2 of REPORT 7.4. REPORT 7.4 had the sentence \"plus de trois années\" from the OCR only; the page image of the edition confirms it word for word (CH02-PLAN §7).")
sub("2", "The record does not give its first day. REPORT 7.4 had the sentence from the OCR only; the image confirms it word for word (CH02-PLAN §7).",
    "The record does not give its first day. This is a correction to chapter 1, and this book states it here as a document: by Papin's letter of 25 May 1679 (*Œuvres complètes* VIII, p. 172, read on the page image), he had been with Boyle \"plus de trois années\", that is from 1676 or earlier. Chapter 1, §1.8, dates the work with Boyle only by the documents of 1679 to 1681 that it cites; chapter 1 is not changed, and its span is the span of those documents, not the first day of the work.")
sub("2", " (tie T9; ledger 2:L-V2-2).", ".")
note_add("2", "22-4", "Tie T9 of REPORT 7.4; 2:L-V2-2.")
sub("2", " (tie T10; ledger 2:L-V2-3).", ".")
note_add("2", "22-8", "Tie T10 of REPORT 7.4; 2:L-V2-3.")
sub("2", " (frame, Part 4, item 2).", ".")
sub("2", " (frame, Part 2, (2.24)).", ".")
sub("2", "pages 10, 14, 15, 17 and 18 were read on the page images by the writer of this episode, pp. 8, 19 and 20 by REPORT 7.1, and pp. 9, 11, 12, 13 and 16 in the OCR only",
    "pages 8, 10, 14, 15, 17, 18, 19 and 20 were read on the page images, and pp. 9, 11, 12, 13 and 16 in the OCR only")
sub("2", " found no pressure stated in multiples of the air (REPORT 7.1, P1687).", " found no pressure stated in multiples of the air.")
note_add("2", "22-7", "The search of the OCR for \"pressure\" and \"times\": REPORT 7.1, P1687.")
sub("2", "With the modern values of the frame [assumption:", "With modern values [assumption:")
sub("4", " (REPORT 7.1, flag 1).[^24-6]", ".[^24-6]")
sub("5", " (CH02-FRAME, Part 1)", " (chapter head)")
sub("5", ' (the ledger marks his horse rating "claim, no test reported")', "")
sub("7", "By the rule of ties (design 3.8) this is not a tie (CH02-PLAN §4, decision 4).",
    "By the rule of ties of this book (the two persons act on each other: employment, money, joint work, a visit, letters, a dispute answered in a document) this is not a tie.")
sub("8", " (Annex A 3.4).[^28-8]", ".[^28-8]")
note_add("8", "28-8", "Voice of the account: REPORT 7.4, Annex A, section 3.4.")
sub("8", " (REPORT 7.2, flag 5).", ".")
sub("8", "(modern densities, chapter head, units.py section 0)", "(modern densities, chapter head, Units)")
sub("8", "By decision 3 of CH02-PLAN §4, the record has", "So the record has")
sub("9", "By `BOOK-DESIGN.md` 3.8 joint work is a tie, and this book counts it as one (CH02-PLAN §4, decision 1).",
    "By the rule of ties of this book joint work is a tie, and the book counts it as one.")
sub("9", "The frame reads 112 lb; this book keeps that reading", "This book keeps the reading of 112 lb")
sub("9", "The four items of design 3.6 are taken in turn.", "The four items of a measured finding (Notation, N4) are taken in turn.")
sub("9", ' The fraction is printed 1/15 on the page image of p. 534 (seen by the main agent, CH02-PLAN, top, and again by this writer); REPORT 7.2 quotes it as "1/14", which is wrong.',
    " The fraction is printed 1/15 on the page image of p. 534.")
sub("9", "(ep29_sympy.py, S2, proves the identity for every $n, V_c, m, v_p$)", "(the identity holds for every $n, V_c, m, v_p$)")
sub("9", " This book uses the printed 38.2, as the frame does.", " This book uses the printed 38.2.")
sub("9", "[assumption: IAPWS-IF97 and modern water density, the frame's values]", "[assumption: IAPWS-IF97 and modern water density]")
sub("9", "(iii) The table itself, a test that the frame does not make:", "(iii) The table itself:")
sub("9", "This writer read them on the page image (leaf 678).", "They are read here on the page image (leaf 678).")
sub("9", "REPORT 7.2 and the frame (2.187) read the hour column as decimal hogsheads; the column head on the page does not permit that reading.",
    "The column head on the page does not permit a reading of the hour column as decimal hogsheads.")
note_add("9", "29-20", "REPORT 7.2 and the frame read the hour column as decimal hogsheads (\"149.62 against 149,40\").")
sub("9", "the frame's difference \"149.62 against 149,40\" comes from the decimal reading and is not in the table",
    "a difference of \"149.62 against 149,40\", which the decimal reading would give, is not in the table")
sub("9", "(leaves 412 to 414, read by this writer)", "(leaves 412 to 414)")
sub("9", "REPORT 7.2 had this article from the text layer only and called the 15 strokes an observed item; the image shows the difference of the two verbs.",
    "The page image shows the difference of the two verbs.")
sub("9", "if the 15 strokes are read as a count (the frame's choice),", "if the 15 strokes are read as a count,")
sub("9", "The label of the frame is kept: the 155 is", "The label is a second-hand figure: the 155 is")
sub("9", "(frame, chapter head).[^29-31]", "(chapter head).[^29-31]")
sub("9", "The figure of the frame, 25 pintes a stroke = 78.1 muids an hour, is not a second output figure",
    "A figure of 25 pintes a stroke = 78.1 muids an hour is not a second output figure")
sub("9", "the frame converts Bélidor's figures:", "this book converts Bélidor's figures:")
sub("9", " (CH02-PLAN §4, decision 2).", ".")
sub("10", "The frame fixes first the case of a constant accelerative force.", "Take first the case of a constant accelerative force.")
sub("10", "**Gap of the frame's form:**", "**Gap of this form:**")
sub("10", "The four items (design 3.6):", "The four items of a measured finding (Notation, N4):")
sub("10", " (REPORT 7.3, flag 3).[^210-21]", ".[^210-21]")
sub("10", "The frame (2.224) and REPORT 7.3 read (a) and (b) as two statements of one saving by the air, and compare $\\tfrac12 \\times 6 = 3$ with \"two and three\".[^210-21]",
    "Read as two statements of one saving by the air, (a) and (b) give $\\tfrac12 \\times 6 = 3$ against \"two and three\".[^210-21]")
sub("10", " (REPORT 7.3, measurement section).[^210-29]", ".[^210-29]")
sub("10", "(The frame prints 14.96 for $g$ = 32.2; the value is 14.954, which rounds to 14.95.)", "(The value for $g$ = 32.2 is 14.954, which rounds to 14.95.)")
note_add("10", "210-29", "The frame printed 14.96 for (2.232).")
sub("10", "The table was read again on the page image for this episode; every cell agrees with the transcription of REPORT 7.3.[^210-30]",
    "The table was read on the page image.[^210-30]")
sub("10", "That sentence was read on the page image for this episode (the frame and REPORT 7.3 have it from OCR).", "That sentence was read on the page image.")
sub("10", "the chapter uses it, as the frame fixes, as Smeaton's own statement", "the chapter uses it as Smeaton's own statement")
sub("10", "The criterion is the frame's. It is larger", "The criterion is this book's. It is larger")
sub("10", "REPORT 7.3 suggests details of the axle or the pulley of each set that are not printed;",
    "One possible cause is a detail of the axle or of the pulley of each set, which is not printed;")
sub("10", " (Annex B, T3).[^210-6]", ".[^210-6]")
sub("10", " reports no test (REPORT 7.3).[^210-21]", " reports no test.[^210-21]")

# notes that cited only internal files get the original sources
span("5", "[^25-1]: Episode 2.4 of this chapter; join table, CH02-FRAME.md, Part 3, row 2.4 → 2.5.", "row 2.4 → 2.5.", "[^25-1]: §2.4.")
span("5", "[^25-3]: CH02-FRAME.md, Part 3,", "Type H (the result of a search of the documents opened).",
     "[^25-3]: Type H (the result of a search of the documents opened): REPORT 7.4, ties found and not found; no document of 1695 to 1698 names Papin and Savery together.")
sub("5", "CH02-FRAME (2.90) and Part 4.4 call this quote", "The frame of this chapter called this quote")
sub("5", "CH02-FRAME note 20-7.", "Chapter head, note 20-7.")
sub("5", "CH02-FRAME note 20-10 and Part 4.1, item 13.", "Chapter head, note 20-10.")
sub("5", "CH02-FRAME note 20-3.", "Chapter head, note 20-3.")
sub("6", "CH02-FRAME, values of $p_0$.", "Notation, N3.")
sub("6", "[^26-35]: CH02-FRAME, Part 3, row 2.6 → 2.7; CH02-PLAN §10.4. The letters:", "[^26-35]: The letters:")
sub("9", " Used as [assumption], as in the frame, Part 2 (2.185).", " Used as [assumption].")
sub("9", "[^29-31]: Frame, chapter head, and its note [^20-10]:", "[^29-31]: Chapter head, note 20-10:")

# contradictions with the frame and between writers
sub("1", "Kassel and Münden: Papin 1707, preface p. 7 (IMG; 2:L-P16)", "Kassel and Münden: Papin 1707, preface p. 7 (1914 reprint of the pages of 1707, archive.org `nouvellemaniere00papigoog`; IMG; 2:L-P16)")
sub("4", "(Cassel, 1707), preface p. 9 (IMG; 2:L-P17)", "(Cassel, 1707), preface p. 9 (read in the 1914 reprint of the pages of 1707, archive.org `nouvellemaniere00papigoog`; IMG; 2:L-P17)")
sub("6", "and Papin 1707, preface (2:E46; see §2.7).", "and Papin 1707, preface, read in the 1914 reprint (2:E46; see §2.7).")

# ---------------------------------------------------------------- 5. head: ep21 head + frame Part 1 sections
e1 = EP["1"]
head, rest = e1.split("## 2.1 Paris, 1673 to 1675.", 1)
EP["1"] = "## 2.1 Paris, 1673 to 1675." + rest
part1 = FRAME.split("# Part 1. Chapter head (book text)", 1)[1].split("# Part 2.", 1)[0]
def fsec(title, nxt):
    return part1.split(title, 1)[1].split(nxt, 1)[0].strip()
outside = fsec("### Results that the chapter takes from outside", "### Results that the chapter proves")
proves = fsec("### Results that the chapter proves", "### Units of the time")
units = fsec("### Units of the time", "### Notation of the chapter")
notation = fsec("### Notation of the chapter", "### Values of $p_0$, by author")
p0 = fsec("### Values of $p_0$, by author", "### Uncertainty: the method for each measured finding")
unc = fsec("### Uncertainty: the method for each measured finding", "<!-- Notes of Part 1 -->")
fnotes = re.findall(r"^\[\^20-1[12]\]:.*$", part1, flags=re.M)
assert len(fnotes) == 2


def fsub(s, old, new):
    assert s.count(old) == 1, old[:70]
    return s.replace(old, new)


proves = fsub(proves, "| (2.222) | Blake: at equal content, the strokes in a given time grow as the diameter | [derivation inside the model] | 2.10 |",
              "| (2.222), (2.223a) to (2.223d) | Blake: at equal content, the descents in a given time grow as the diameter under a constant accelerative force, or under the similarity (S) with a moving mass in proportion to the area of the piston; with a fixed part of the cycle the gain is smaller | [derivation inside the model]; [exact theorem with its conditions] | 2.10 |")
proves = fsub(proves, "| (2.233) | Smeaton's Table I: 13 of 27 rows differ from their own products by more than 0.5 % | [comparison by this book] | 2.10 |",
              "| (2.233) | Smeaton's Table I: 13 of 27 rows differ from their own products by more than 0.5 %; 6 of them also lie beyond the bound of their printed digits | [comparison by this book] | 2.10 |")
units = fsub(units, "| long hundred | Desaguliers p. 482 | not defined | 112 lb is the book's reading [reconstruction by this book]: only it gives \"between 11 and 12 Pounds\" (2.181) |",
             "| long hundred | Desaguliers p. 482 | not defined | 112 lb is kept on the numbered line (2.181) [reconstruction by this book]; a hundred of 120 lb also gives \"between 11 and 12 Pounds\", and it gives exactly the 5800 lb of p. 468: a competing reading (2.182) |")
units = fsub(units, " [units.py §3, §4] |", " <!-- code: code/ch02/units.py §3, §4 --> |")
units = fsub(units, " [units.py §0] |", " <!-- code: code/ch02/units.py §0 --> |")
p0 = fsub(p0, " [units.py §9] |", " <!-- code: code/ch02/units.py §9 --> |")
unc = fsub(unc, "Design 3.6 rule 6: the first method in the list", "A measured finding has four items: (1) the measurement equation, (2) the data, (3) the author's inference, in his words, (4) the uncertainty. The uncertainty uses the first method in the list")
unc = fsub(unc, "five pints ±½ pint gives $\\beta$ = 2426.7 to 2966.0 on his own data [units.py §9].",
           "five pints ±½ pint gives $\\beta$ = 2426.7 to 2966.0 on his own data <!-- code: code/ch02/units.py §9 -->.")
unc = fsub(unc, "| Bélidor, Fresnes (2.197) | (d) | 15 strokes ±½; 2 muids ±½ muid a day. Bélidor states",
           "| Bélidor, Fresnes (2.197) | (a) gives no number; (d) on the printed figures | The observed item is the equal times of rise and descent (art. 1314), with no number. The 15 strokes are a rule (\"ordinairement\", art. 1314), and the 155 muids an inference from it (art. 1320); read as a count, 15 ± ½ strokes give 149.8 to 160.2 muids an hour. 2 ± ½ muids of coal a day. Bélidor states")
unc = fsub(unc, "| Fitz-Gerald 1757 (2.224) | (a): his two statements, \"between two and three bushels\" in 6 hours and \"half a bushel in the hour\" | 2 to 3 bushels per 6 h. The cause was withdrawn by its author (2.225): a separate line |",
           "| Fitz-Gerald 1757 (2.224) | (a) for statement (a), \"between two and three bushels\" less in 6 hours, with a weaker coal; statement (b), \"half a bushel in the hour\" less than the attendant used, has one value | 2 to 3 bushels per 6 h for (a). The two statements measure two different changes (§2.10). The cause was withdrawn by its author (2.225): a separate line |")
unc = fsub(unc, "\"the greatest being about 1-8th of the quantity in question\" (p. 123, OCR; page image not seen) | 1/8 of each quantity, as Smeaton states it |",
           "\"the greatest being about 1-8th of the quantity in question\" (p. 123, read on the page image) | 1/8, as Smeaton states it; it bounds the departure of his effects from his maxims, not the error of one reading |")
notation = fsub(notation, "Layer 2 uses the temperature $T$ of a wall in °C, with modern data, only in (2.69).",
                "Layer 2 uses the temperature $T$ of a wall in °C, with modern data, only in (2.69) and (2.70).")
notation = notation.replace("**Rules.**", "### N1. Rules").replace("**Table of symbols.**", "### N2. Table of symbols\n\nThese symbols have one meaning in the whole chapter.")
assert "### N1. Rules" in notation and "### N2. Table of symbols" in notation

headtext = head.split("# Chapter 2.", 1)
assert len(headtext) == 2
head = "# Chapter 2." + headtext[1].rstrip()
head += ("\n\n### Results that the chapter takes from outside\n\n" + outside +
         "\n\n### Results that the chapter proves\n\n" + proves +
         "\n\n### Units of the time\n\n" + units + "\n")

# ---------------------------------------------------------------- 6. split notes, concatenate
def split_notes(text):
    body, notes, cur = [], [], None
    for line in text.splitlines():
        if re.match(r"\[\^[^\]]+\]:", line):
            cur = [line]; notes.append(cur); continue
        if cur is not None and line.startswith("    "):
            cur.append(line); continue
        cur = None
        body.append(line)
    return "\n".join(body), ["\n".join(n) for n in notes]

parts, all_notes = [head], []
hb, hn = split_notes(head)
parts = [hb]
all_notes += hn + fnotes
for k in KEYS:
    body, notes = split_notes(EP[k])
    body = re.sub(r"^<!-- Notes of episode 2\.\d+ -->\s*$", "", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append(body)
    all_notes += notes

ids_def = [re.match(r"\[\^([^\]]+)\]:", n).group(1) for n in all_notes]
assert len(ids_def) == len(set(ids_def)), "a note id is defined twice"
notation_block = ("## Notation of the chapter\n\nThe notation is fixed for the whole chapter. N1 to N4 are the rules, the table of symbols, "
                  "the values of $p_0$ and the uncertainty methods; N5 lists the equation numbers that stand out of order; "
                  "N6 adds the letters that the sections introduce.\n\n" + notation +
                  "\n\n### N3. Values of $p_0$, by author\n\n" + p0 +
                  "\n\n### N4. Uncertainty: the method for each measured finding\n\n" + unc)
out = ("\n\n".join(parts) + "\n\n" + notation_block + "\n\n" + START + "\n" + kept + "\n" + END +
       "\n\n<!-- Notes of the chapter: head [^20-n], then episodes [^2k-n] and [^210-n] -->\n\n" + "\n\n".join(all_notes) + "\n")

# every tag and every note of the drafts is in the chapter
for k in KEYS:
    src = (ROOT / "ch02" / f"ep2{k}.md").read_text(encoding="utf-8")
    for t in re.findall(r"\\tag\{([^}]*)\}", src):
        assert out.count("\\tag{%s}" % t) == 1, ("tag", t)
    for nid in re.findall(r"^\[\^([^\]]+)\]:", src, flags=re.M):
        assert ("[^%s]:" % nid) in out, ("note", nid)
OUT.write_text(out, encoding="utf-8")
print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words with notes and comments; {len(LOG)} single edits PASS")
