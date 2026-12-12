r"""Link the source titles in the notes of ch02/chapter02.md to online scans (adapted from code/ch01/add_links.py).
Usage: python -X utf8 code/ch02/add_links.py [path]   (default ch02/chapter02.md; idempotent: a second run adds 0)

Scan ids: only ids printed in the notes or in EVIDENCE.md Part 7 (REPORT 7.1 section 2, REPORT 7.2 section 2,
REPORT 7.3 section 2). Each archive.org id was checked on 2026-12-11 with https://archive.org/metadata/ID
(title | date):
  s1id13206540            Acta eruditorum. 1688 | 1688
  s1id13206560            Acta eruditorum. 1690 | 1690
  oeuvrescomplte07huyg    Oeuvres completes de Christiaan Huygens, t.7 | 1888 (series date)
  oeuvrescomplte08huyguoft / 09huyguoft / 10huyguoft   Oeuvres completes, vols 8, 9, 10 | 1888 (series date)
  leibnizensundhu00leibgoog  Leibnizens und Huygens' Briefwechsel mit Papin, nebst der Biographie Papin's | 1881
  courseofexperime00john_0   A course of experimental philosophy, Vol. 2 | 1744
  nouvellemaniere00papigoog  Nouvelle maniere pour lever l'eau par la force du feu | 1707 (the scan is the 1914 reprint)
  bub_gb_q2EVAAAAQAAJ     The History of the Royal Society of London ... (Birch, vol. IV) | 1757
  bub_gb_evu0Wb0tgWQC     Divers ouvrages de mathematique et de physique ... | 1693 (second copy bub_gb_KmiYwpSNOL8C, not linked)
  histoiredelacad99laca / 02laca / 05laca   Histoire de l'Academie royale des sciences (annees 1699, 1702, 1705) | no date
  architecturehydr22beli  Architecture hydraulique, v.2, pt.2 | 1737 (title page 1739, note 29-8)
  bim_eighteenth-century_the-miners-friend-or-a_savery-thomas_1702   The miners friend | 1702
  bim_eighteenth-century_an-introduction-to-a-gen_switzer-stephen_1729_2   An introduction to a general system of hydrostaticks, 2 | 1729
  bim_early-english-books-1641-1700_a-continuation-of-the-ne_papin-denys_1687   A continuation of the new digester of bones | 1687
  bim_early-english-books-1641-1700_a-continuation-of-new-ex_boyle-robert_1682   A continuation of New experiments | 1682
  philosophicaltra3417roya   Philosophical transactions, v.34 (1726-1727) | 1728
  b30330245               A new digester or engine for softening bones | 1681
  reportslatejohn00smeagoog  Reports of the late John Smeaton | 1812
  jstor-102623 (Savery 1699), jstor-105042 (Blake 1751), jstor-105085 (Smeaton 1752), jstor-105235, jstor-105270,
  jstor-105322 (Fitz-Gerald 1757-58), jstor-105363 (Smeaton 1759): titles and years agree with the notes.
Other URLs, from the record: MDZ https://www.digitale-sammlungen.de/en/view/bsb10843010 (Fasciculus 1695; REPORT 7.1),
DBNL .../huyg003oeuv22_01_0109.php (OC XXII; REPORT 7.1), digitaltmuseum.se/0211815733156 (Triewald 1734; REPORT 7.2),
makingscience.royalsociety.org/items/rbo_9_82 (hand link of note 27-10). Each answered HTTP 200 (digitaltmuseum 301).

The "leaf" printed in a note is the leafNum of the scan (as in /page/leafN.jpg); the viewer link /page/nK uses
another index: K = position of the leaf among the leaves that scandata.xml marks for the access formats.
Proof per item: scandata.xml, and the image nK byte-identical to leaf(K + off) (w300 images, md5) at the leaves:
  off 1 (n = leaf - 1): s1id13206540 (524, 528, 673), s1id13206560 (436, 440, 442), leibnizensundhu00leibgoog
    (121, 354, 413), nouvellemaniere00papigoog (13, 28, 73), histoiredelacad05laca (162, 166), architecturehydr22beli
    (400, 414), philosophicaltra3417roya (94), b30330245 (22, 40), reportslatejohn00smeagoog (36, 195),
    oeuvrescomplte08huyguoft (190, 191; no scandata; leaf 479 is NOT n478), oeuvrescomplte09huyguoft (190, 479; no scandata)
  off 0 (n = leaf): bub_gb_q2EVAAAAQAAJ (284, 560), bub_gb_evu0Wb0tgWQC (7, 327), the Savery 1702 scan (41, 76),
    the Switzer scan (79, 96), the Papin 1687 scan (1, 2)
  runs from scandata (first leaf, last leaf, off): courseofexperime00john_0 (all 45 runs, table DES;
    bytes at 390, 579, 676), oeuvrescomplte07huyg (375-688: 13; bytes at 525, 547), histoiredelacad99laca (1-65: 1;
    68-135: 3; 138-173: 5; 176-235: 7; 238-435: 9; 438-486: 11; bytes at 45, 135, 282, 299), histoiredelacad02laca (190-518: 7; bytes at 331, 335)
A page link is built from the leaf printed in the note (primary input). Where the item has a page rule (leaf = page + c,
from the record and checked against every printed leaf: the script asserts that a page of the clause gives the printed
leaf), a page without a printed leaf is linked by the rule. Otherwise the item is linked. JSTOR "PDF p." and MDZ
"canvas" are not mapped: item links.
Hand links already in the notes: a link to an id is not added again in that note. A hand link /page/nK whose K is the
first leaf printed after it (the writer took n = leaf) is repaired to the viewer index of leaf K ("repaired"); after
the repair K differs from that leaf, so a second run repairs 0.
Page rules (leaf = page + c) and their source: Acta 1688/1690, Papin 1681, Papin 1707, Divers 1693, Mem. 1702, Switzer:
REPORT 7.1/7.2/7.3 leaf rules; OC VII, Birch IV, Histoire 1699 and 1705, Belidor, Desaguliers, Reports 1812, Gerland:
the item's _page_numbers.json (or, for Gerland, the printed leaves 121 to 413), each run agreeing with every leaf
printed in the notes; Mem. 1699 (Amontons): from the printed leaves only (the page file is wrong after p. 112);
Savery 1702 (no page file): read on the images, pp. 4-10 = n13-n19, plate n20-n22, pp. 11-77 = n(p + 12).
Sample check (2026-12-11): the image nK of the link, w800, top cropped with PIL and read; page seen = page cited:
  s1id13206540/n527 p. 501 | s1id13206560/n439 p. 412 | leibnizensundhu00leibgoog/n353 p. 339, n94 p. 80 (page rule),
  n411 p. 397 | courseofexperime00john_0/n632 p. 533, n543 p. 466, n367 p. 312, n546 p. 469 (page rule) |
  oeuvrescomplte07huyg/n534 p. 499 | oeuvrescomplte08huyguoft/n189 p. 172 | bub_gb_q2EVAAAAQAAJ/n560 p. 553 |
  Savery 1702 n13 p. 4, n19 p. 10, n31 p. 19, n47 p. 35, n88 p. 76 (the first rule, p + 12 throughout, opened p. 7
  for p. 4: corrected) | Switzer n96 p. 342 | architecturehydr22beli/n413 p. 324 | histoiredelacad99laca/n135
  Histoire p. 104 (page rule), n291 Mem. p. 126 | histoiredelacad02laca/n324 p. 155 | histoiredelacad05laca/n164 p. 153
  | nouvellemaniere00papigoog/n12 first page of the preface (p. 7, unnumbered), n29 p. 22 | b30330245/n21 p. 2 (faint)
  | reportslatejohn00smeagoog/n194 p. 148.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch02" / "chapter02.md"
AO = "https://archive.org/details/"
ECCO, EEB = "bim_eighteenth-century_", "bim_early-english-books-1641-1700_"
DES = [(1, 16, 1), (18, 39, 2), (42, 63, 4), (65, 72, 5), (74, 93, 6), (95, 102, 7), (104, 139, 8), (141, 150, 9),
 (152, 161, 10), (163, 174, 11), (176, 191, 12), (193, 204, 13), (206, 217, 14), (219, 224, 15), (226, 241, 16),
 (243, 246, 17), (248, 265, 18), (267, 280, 19), (282, 323, 20), (325, 362, 21), (364, 377, 22), (379, 454, 23),
 (456, 469, 24), (471, 484, 25), (486, 503, 26), (505, 522, 27), (524, 527, 28), (529, 534, 29), (536, 543, 30),
 (545, 550, 31), (552, 555, 32), (557, 566, 33), (568, 573, 34), (575, 576, 35), (578, 605, 36), (607, 608, 37),
 (610, 614, 38), (616, 626, 39), (628, 629, 40), (631, 640, 41), (642, 657, 42), (659, 660, 43), (662, 713, 44),
 (715, 730, 45)]   # courseofexperime00john_0: all runs of scandata.xml (leaf - n)
# key -> (id or full URL, viewer runs [(first leaf, last leaf, leaf - n)], page rule [(first page, last page, leaf - page)])
S = {
 "acta88": ("s1id13206540", [(1, 712, 1)], [(497, 501, 27), (643, 643, 30)]),
 "acta90": ("s1id13206560", [(1, 670, 1)], [(408, 410, 26), (411, 414, 28)]),
 "oc7": ("oeuvrescomplte07huyg", [(375, 688, 13)], [(329, 543, 48)]),
 "oc8": ("oeuvrescomplte08huyguoft", [(190, 191, 1)], []),
 "oc9": ("oeuvrescomplte09huyguoft", [(190, 479, 1)], []),
 "oc10": ("oeuvrescomplte10huyguoft", [], []),
 "oc22": ("https://www.dbnl.org/tekst/huyg003oeuv22_01/huyg003oeuv22_01_0109.php", [], []),
 "gerland": ("leibnizensundhu00leibgoog", [(1, 423, 1)], [(80, 398, 15)]),
 "desag": ("courseofexperime00john_0", DES,
           [(301, 376, 78), (465, 490, 113), (519, 568, 143)]),
 "p1707": ("nouvellemaniere00papigoog", [(1, 78, 1)], [(7, 17, 6), (18, 28, 8)]),
 "birch4": ("bub_gb_q2EVAAAAQAAJ", [(0, 572, 0)], [(1, 565, 7)]),
 "birch3": ("bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_3", [(0, 600, 0)], [(485, 491, 3)]),   # note 22-9 (repair 2026-12-11): n = leaf, as in ch01 notes 18-3, 18-4
 "divers": ("bub_gb_evu0Wb0tgWQC", [(0, 528, 0)], [(320, 321, 7)]),
 "mem99": ("histoiredelacad99laca", [(1, 65, 1), (68, 135, 3), (138, 173, 5), (176, 235, 7), (238, 435, 9), (438, 486, 11)], [(112, 112, 170), (114, 124, 172), (125, 126, 174)]),
 "hist99": ("histoiredelacad99laca", [(1, 65, 1), (68, 135, 3), (138, 173, 5), (176, 235, 7), (238, 435, 9), (438, 486, 11)], [(2, 35, 30), (45, 101, 34), (102, 123, 36)]),
 "mem02": ("histoiredelacad02laca", [(190, 518, 7)], [(136, 329, 176)]),
 "hist05": ("histoiredelacad05laca", [(1, 501, 1)], [(2, 154, 12)]),
 "belidor": ("architecturehydr22beli", [(1, 578, 1)], [(309, 337, 90)]),
 "savery": (ECCO + "the-miners-friend-or-a_savery-thomas_1702", [(0, 97, 0)], [(4, 10, 9), (11, 77, 12)]),
 "switzer": (ECCO + "an-introduction-to-a-gen_switzer-stephen_1729_2", [(0, 267, 0)], [(325, 346, -246)]),
 "cont87": (EEB + "a-continuation-of-the-ne_papin-denys_1687", [(0, 136, 0)], []),
 "boyle82": (EEB + "a-continuation-of-new-ex_boyle-robert_1682", [], []),
 "phil34": ("philosophicaltra3417roya", [(1, 423, 1)], []),
 "p1681": ("b30330245", [(1, 82, 1)], [(2, 20, 20)]),
 "reports": ("reportslatejohn00smeagoog", [(1, 565, 1)], [(2, 421, 47)]),
 "fasc": ("https://www.digitale-sammlungen.de/en/view/bsb10843010", [], []),
 "triewald": ("https://digitaltmuseum.se/0211815733156", [], []),
 "sav99": ("jstor-102623", [], []), "blake": ("jstor-105042", [], []), "sm52": ("jstor-105085", [], []),
 "fg57a": ("jstor-105235", [], []), "fg57b": ("jstor-105270", [], []), "fg58": ("jstor-105322", [], []),
 "sm59": ("jstor-105363", [], []),
}
EXTRA = {"https://makingscience.royalsociety.org/items/rbo_9_82"}   # hand link, kept as it is
def url(sid, n=None):
    if sid.startswith("http"):
        return sid
    return AO + sid + (f"/page/n{n}" if n is not None else "")
def to_n(key, leaf):
    for lo, hi, off in S[key][1]:
        if lo <= leaf <= hi:
            return leaf - off
    return None
AUTH = r"Papin|Huygens|Savery|Desaguliers|Switzer|Bélidor|Belidor|Amontons|Smeaton|Blake|Fitz-Gerald|Gerland|Birch|Triewald|Oldenburg|Leibniz|Boyle|Fontenelle|Fouchy|Mariotte|Farey|Barney"
PAGE = re.compile(r"\bpp?\. (\d+)\b")
LEAF = re.compile(r"\b(?:leaf|leaves|images?) n?(\d+)\b")
CHECKED, PAGED = [], []
def clause(text, end):
    """The source clause after the title: it ends at ';', at 'Type ', or at the name of another source."""
    return re.split(r";|\bType |\.\s+(?=(?:[A-Z]\. ){0,2}(?:" + AUTH + r")\b)|\bAs note\b", text[end:end + 260], maxsplit=1)[0]
def link(key):
    sid, runs, rule = S[key]
    def f(m, text):
        if not runs:
            return url(sid)
        seg = clause(text, m.end())
        lf = LEAF.search(seg)
        pages = [int(p) for p in PAGE.findall(seg[:lf.start()] if lf else seg)]
        if lf:
            leaf = int(lf.group(1))
            n = to_n(key, leaf)
            if n is None:
                return url(sid)
            ruled = [p for p in pages if any(lo <= p <= hi for lo, hi, _ in rule)]
            if ruled:   # the page rule must give the printed leaf for some page of the clause
                assert any(p + c == leaf for p in ruled for lo, hi, c in rule if lo <= p <= hi), (key, pages, leaf)
            CHECKED.append((key, leaf))
            PAGED.append((key, pages[:1], leaf, n))
            return url(sid, n)
        for p in pages[:1]:
            for lo, hi, c in rule:
                if lo <= p <= hi:
                    n = to_n(key, p + c)
                    if n is not None:
                        PAGED.append((key, [p], p + c, n))
                        return url(sid, n)
        return url(sid)
    return f
B = r"(?:\s\(1\d{3}\))?"
OCT = r"\*Œuvres complètes de Christiaan Huygens\*, (?:tome|vol\.) "
RULES = [
 (r"\"Excerpta ex[^\"]*\"|\"Additamentum ad disquisitionem[^\"]*\"|Papin 1688\b", link("acta88")),
 (r"\"Nova methodus ad vires motrices[^\"]*\"|Papin 1690\b", link("acta90")),
 (OCT + r"VII\b|\*Œuvres complètes\* VII\b", link("oc7")),
 (OCT + r"VIII\b|\*Œuvres complètes\* VIII\b", link("oc8")),
 (OCT + r"IX\b|\*Œuvres complètes\* IX\b", link("oc9")),
 (OCT + r"X\b|\*Œuvres complètes\* X\b", link("oc10")),
 (OCT + r"XXII\b|\*Œuvres complètes\* XXII\b|\bOC XXII\b", link("oc22")),
 (r"(?:E\. )?Gerland, \*Leibnizens und Huygens' Briefwechsel mit Papin[^*]*\*|Gerland 1881\b", link("gerland")),
 (r"(?:J\. T\. )?Desaguliers, \*A Course of Experimental Philosophy\*(?:, vol\. II)?|Desaguliers 1744\b", link("desag")),
 (r"(?:D\. )?Papin, \*Nouvelle maniere pour lever l'eau par la force du feu\*|Papin 1707\b", link("p1707")),
 (r"(?:T\. )?Birch, \*The History of the Royal Society of London\*, vol\. IV", link("birch4")),
 (r"\*Divers ouvrages de mathematique et de physique[^*]*\*", link("divers")),
 (r"(?:G\. )?Amontons, \"Moyen de substituer commodement[^\"]*\"|Amontons, \"Moyen de substituer[^\"]*\"|Amontons 1699\b", link("mem99")),
 (r"\*Histoire\* 1699|\*Histoire de l'Académie royale des sciences\*, année 1699", link("hist99")),
 (r"\"Discours sur quelques propriétés de l'Air[^\"]*\"|\*Histoire de l'Académie royale des sciences\*, année 1702", link("mem02")),
 (r"\"Eloge de M\. Amontons\"|\*Histoire\* 1705|\bEloge\b(?= \(note 26-4\)|, pp?\.)", link("hist05")),
 (r"(?:B\. F\. de )?Bélidor, \*Architecture hydraulique[^*]*\*(?:, tome (?:II|second))?|Bélidor 1739\b", link("belidor")),
 (r"(?:T\. )?Savery, \*The Miners Friend[^*]*\*" + B + r"|Savery 1702\b", link("savery")),
 (r"(?:S\. )?Switzer, \*An Introduction to a General System of Hydrostaticks and Hydraulicks\*(?:, vol\. 2)?|Switzer 1729\b", link("switzer")),
 (r"(?:D\. )?Papin, \*A Continuation of the New Digester of Bones\*", link("cont87")),
 (r"(?:R\. )?Boyle, \*A Continuation of New Experiments Physico-Mechanical[^*]*\*", link("boyle82")),
 (r"\"An account of several experiments concerning the water in pipes\"", link("phil34")),
 (r"(?:D\. )?Papin, \*A New Digester or Engine for Softning Bones\*", link("p1681")),
 (r"\*Reports of the late John Smeaton\*|Reports 1812\b", link("reports")),
 (r"(?:D\. )?Papin, \*Fasciculus dissertationum[^*]*\*|\*Fasciculus\* 1695", link("fasc")),
 (r"(?:M\. )?Triewald, \*Kort Beskrifning[^*]*\*|Triewald 1734\b(?! pp?\. 6)", link("triewald")),
 (r"\*Phil(?:\. Trans\.|osophical Transactions)\* 21, Numb\. 253|\bPhil\. Trans\. 21, Numb\. 253", link("sav99")),
 (r"\"The best Proportions for Steam-Engine Cylinders[^\"]*\"|Blake 1751\b", link("blake")),
 (r"\"An Engine for raising Water by Fire[^\"]*\"", link("sm52")),
 (r"\"Experiments on applying the Rev\. Dr\. Hales's Method[^\"]*\"|Fitz-Gerald 1757 \(February\)", link("fg57a")),
 (r"Fitz-Gerald 1757 \(November\)", link("fg57b")),
 (r"\"An experimental Enquiry concerning the natural Powers of Water and Wind[^\"]*\"|Smeaton 1759\b", link("sm59")),
]
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
HAND = re.compile(r"\]\(https://archive\.org/details/([^/)]+)/page/n(\d+)\)")
KEY_OF = {}
for k, v in S.items():
    KEY_OF.setdefault(v[0], k)
def repair(line, rep):
    """Hand link /page/nK where K is the first leaf printed after the link (the writer took n = leaf):
    point it to the viewer index of leaf K. After the repair K is no longer that leaf (off > 0), so a rerun repairs 0."""
    def f(m):
        key = KEY_OF.get(m.group(1)); k = int(m.group(2))
        lf = re.search(r"\b(?:leaf|leaves) (\d+)", line[m.end():])
        if key is None or line[2:line.index("]")] in FIX or not lf or int(lf.group(1)) != k or to_n(key, k) in (None, k):
            return m.group(0)
        assert to_n(key, k) < k and key in S, (m.group(1), k)    # the leaf is in a proven run of the item
        rep.append((m.group(1), k, to_n(key, k)))
        return m.group(0).replace(f"/page/n{k})", f"/page/n{to_n(key, k)})")
    line = HAND.sub(f, line)
    for note, (old, new) in FIX.items():   # hand links on the second leaf printed (the rule above takes the first)
        if line.startswith(f"[^{note}]:") and f"/page/n{old})" in line:
            assert re.search(rf"\bleaves [^;)]*\b{old}\b", line) and new == old - 1, (note, old)   # leaf printed; gerland / p1707 off 1
            rep.append((note, old, new)); line = line.replace(f"/page/n{old})", f"/page/n{new})")
    return line
FIX = {"27-9": (373, 372), "27-13": (28, 27), "27-26": (413, 412)}   # leaves 373, 28, 413 printed; viewer index = leaf - 1
def do_note(line, count, rep):
    line = repair(line, rep)
    have_ids = {u.split("/page/")[0] for u in re.findall(r"\]\(https://archive\.org/details/([^)]+)\)", line)}
    have_ids |= set(re.findall(r"\]\((https?://(?!archive\.org)[^)]+)\)", line))
    for pat, fn in RULES:
        spans = [m.span() for m in LINK.finditer(line)] + [m.span() for m in re.finditer(r"`[^`]*`", line)]
        out, pos = [], 0
        for m in re.finditer(pat, line):
            if any(a <= m.start() < b for a, b in spans) or line[m.start() - 1:m.start()] in ("`", "["):
                continue
            k1, k2 = len(PAGED), len(CHECKED)
            u = fn(m, line)
            if u.replace(AO, "").split("/page/")[0] in have_ids:   # the note already links this item by hand
                del PAGED[k1:], CHECKED[k2:]
                continue
            out.append(line[pos:m.start()] + f"[{m.group(0)}]({u})"); pos = m.end(); count[0] += 1
        line = "".join(out) + line[pos:]
    return line
src = P.read_text(encoding="utf-8")
count, rep = [0], []
lines = [do_note(l, count, rep) if l.startswith("[^2") else l for l in src.split("\n")]
out = "\n".join(lines)
P.write_text(out, encoding="utf-8")
n_paged, n_checked = len(PAGED), len(CHECKED)
c2, r2 = [0], []      # idempotency: a second pass over the output changes nothing
again = [do_note(l, c2, r2) if l.startswith("[^2") else l for l in lines]
assert again == lines and c2[0] == 0 and not r2, ("not idempotent", c2, r2, [a for a, b in zip(again, lines) if a != b][:2])
notes = [l for l in lines if l.startswith("[^2")]
urls = re.findall(r"\]\((https?://[^)]+)\)", "\n".join(notes))
ok = {v[0] for v in S.values()} | EXTRA
assert all((u.split("/details/")[1].split("/page/")[0] if "archive.org/details/" in u else u) in ok for u in urls), \
    [u for u in urls if (u.split("/details/")[1].split("/page/")[0] if "archive.org/details/" in u else u) not in ok]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
def in_ticks(l):
    ticks = [m.span() for m in re.finditer(r"`[^`]*`", l)]
    return any(a < m.start() < b or a < m.end() - 1 < b for m in LINK.finditer(l) for a, b in ticks)
assert not any(in_ticks(l) for l in notes), "link inside backticks"
withlink = sum("](http" in l for l in notes)
paged = sum("/page/n" in u for u in urls)
print(f"links added {count[0]}; hand links repaired {len(rep)} {rep}")
print(f"links in notes {len(urls)} ({paged} to a page); notes {len(notes)}; with a link {withlink}")
def leaf_ok(l):   # page links of the note that open a leaf printed in the same note
    leaves = {int(x) for g in re.findall(r"\b(?:leaf|leaves|images?) (n?\d+(?:(?:, | and |, and | to )n?\d+)*)", l)
              for x in re.findall(r"\d+", g)}
    return sum(any(to_n(KEY_OF[i], L) == int(k) for L in leaves) for i, k in re.findall(r"details/([^/)]+)/page/n(\d+)\)", l))
print(f"page links built by this run {n_paged} (from a printed leaf: {n_checked}; the others by a page rule); "
      f"page links in notes that open a leaf printed in the note: {sum(leaf_ok(l) for l in notes)}")
if "](https://archive.org/details/s1id13206540" not in src:   # first run on this chapter
    assert count[0] > 0, "first run added no link"
print("PASS")
