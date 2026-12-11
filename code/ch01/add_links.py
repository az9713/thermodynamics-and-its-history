r"""Link the source titles in the notes of ch01/chapter01.md to online scans (adapted from code/ch17/add_links.py).
Usage: python code/ch01/add_links.py   (idempotent: text already inside [...](...) is skipped; a second run adds 0)

Each scan id is from the record: EVIDENCE.md Part 6 (REPORT 6.1 section 2, REPORT 6.2 sections 2 and 2b,
REPORT 6.3) and the notes of the chapter ("Scan: archive.org `...`"). Each was checked on 11 Dec 2026 with the
archive.org metadata API (title, date) and its page-number file; the check script is not part of the book:
  b30331171_0002   Power, Experimental philosophy, 1664          page file: p. 59-181, leaf = p + 32
  ..._new-experiments-physico-_boyle-robert_1660   Boyle 1660    page file: 4 runs (below)
  ..._a-defence-of-the-doctrin_boyle-robert_1662   Defence 1662  no page file; leaf = p + 13 (notes, pp. 57-67, IMG)
  ..._tractatus-de-corporum-in_hall-francis_1661   Linus 1661    no page file; n = p + 15 (notes, pp. 24-25, 95-96, IMG)
  ..._micrographia-or-some-_hooke-robert_1665      Hooke 1665    no page file; leaf = p + 130 (REPORT 6.2, pp. 222-228, IMG)
  boyleeffluviums  Boyle, tracts of 1673 (Fire and Flame)        n = p + 215 (notes, pp. 38-41, 61-62, IMG)
  b30523242        Birch, Life of Boyle, 1744                    page file: p. 2-456, leaf = p + 12
  b30454621_0001   Posthumous works of Hooke (Waller), 1705       page file: p. iv-xxvi, leaf = p + 12
  ..._birch-thomas_1756_1 / _3   Birch, History of the Royal Society, vols. 1 and 3
  ..._a-continuation-of-new-ex_boyle-robert_1682   Continuation 1682 (notes cite signatures: item link only)
  ..._a-new-digester-or-engine_papin-denys_1681    Papin 1681    page file: p. 2-50, leaf = p + 9
  jstor-101665     "Some Optical Assertions Concerning the Rain-Bow", Phil. Trans. 1675 (catalogue record)
  Mariotte 1679: DOI 10.3931/e-rara-15393 (REPORT 6.2, 2b); doi.org answers 302 to the e-rara record.
The viewer index n of archive.org equals the leaf for the scans "bim_*" and "boyleeffluviums", and is leaf - 1
for the Wellcome scans "b30*" (b30331171_0002, b30523242, b30454621_0001) (checked: the image n(K) is byte-identical to leaf(K) or leaf(K+1)).
A page link (/page/nK) is added only when the cited page lies in a run above; otherwise the item is linked.
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch01" / "chapter01.md"
AO = "https://archive.org/details/"
EEB = "bim_early-english-books-1641-1700_"
S = {  # key -> (scan id, [(first page, last page, n - page)], roman pages?)
 "b1660": (EEB + "new-experiments-physico-_boyle-robert_1660", [(1, 15, 33), (17, 87, 35), (100, 209, 25), (210, 399, 27)]),
 "def": (EEB + "a-defence-of-the-doctrin_boyle-robert_1662", [(57, 67, 13)]),
 "linus": (EEB + "tractatus-de-corporum-in_hall-francis_1661", [(24, 96, 15)]),
 "power": ("b30331171_0002", [(59, 181, 31)]),
 "hooke": (EEB + "micrographia-or-some-_hooke-robert_1665", [(222, 228, 130)]),
 "b1673": ("boyleeffluviums", [(38, 64, 215)]),
 "life": ("b30523242", [(2, 456, 11)]),
 "waller": ("b30454621_0001", [(4, 26, 11)]),          # roman pages only (p. iv ...)
 "hist1": ("bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_1", [(3, 507, 5)]),
 "hist2": ("bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_2", []),   # links written by hand (repair of 2026-12-11)
 "hist3": ("bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_3", [(197, 509, 3)]),
 "cont": (EEB + "a-continuation-of-new-ex_boyle-robert_1682", []),
 "papin": (EEB + "a-new-digester-or-engine_papin-denys_1681", [(2, 50, 9)]),
 "ptr": ("jstor-101665", []),
}
DOI = "https://doi.org/10.3931/e-rara-15393"
ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50}
def roman(s):
    v = prev = 0
    for c in reversed(s):
        x = ROMAN[c]; v = v - x if x < prev else v + x; prev = max(prev, x)
    return v
def page_after(text, end):
    """First 'p. N' or 'pp. N' after the title, inside the same source clause: the clause ends at ';',
    at 'Type ' (the type letter of the note) or at the name of another author."""
    seg = re.split(r";|\bType |\.\s+(?=(?:R\. |T\. |H\. |F\. |E\. |D\. )?(?:Boyle|Power|Hooke|Mariotte|Linus|Birch|Waller|Papin)\b)",
                   text[end:end + 120], maxsplit=1)[0]
    m = re.search(r"\bpp?\. \(?(\d+|[ivxl]+)\b", seg)
    if not m:
        return None, False
    g = m.group(1)
    lf = re.match(r"\)?(?:(?!\bpp?\. )[^;]){0,40}?\b(?:leaf|leaves) n?(\d+)", seg[m.end():])   # a leaf printed after this page, before any other page
    LEAF.append(int(lf.group(1)) if lf else None)
    return (int(g), False) if g.isdigit() else (roman(g), True)
LEAF, CHECKED = [], []
def link(key):
    sid, runs = S[key]
    def f(m, text):
        pg, rom = page_after(text, m.end())
        if pg is not None and rom == (key == "waller"):
            for lo, hi, off in runs:
                if lo <= pg <= hi:
                    n = pg + off
                    if LEAF and LEAF[-1] is not None:   # the note prints the leaf: the link must open it
                        assert n == LEAF[-1] - (1 if sid.startswith("b30") else 0), (sid, pg, n, LEAF[-1])
                        CHECKED.append(n)
                    return AO + sid + f"/page/n{n}"
        return AO + sid
    return f
def hist(m, text):
    return link("hist" + m.group("vol"))(m, text)
B = r"(?:\s\(1\d{3}\))?"            # an optional year in brackets after the title
RULES = [
 (r"(?:R\. )?Boyle, \*New Experiments Physico-Mechanicall[^*]*\*|\*New Experiments Physico-Mechanicall[^*]*\*|Boyle 1660\b", link("b1660")),
 (r"(?:R\. )?Boyle, \*(?:A )?Defence[^*]*\*" + B + r"|\*Defence\*" + B + r"|Boyle 1662\b", link("def")),
 (r"(?:F\. )?Linus, \*Tractatus de [Cc]orporum [Ii]nseparabilitate[^*]*\*|Linus 1661\b", link("linus")),
 (r"(?:H\. )?Power, \*Experimental Philosophy[^*]*\*" + B + r"|\*Experimental Philosophy[^*]*\*" + B + r"|Power \(1664\)|Power 1664\b", link("power")),
 (r"(?:R\. )?Hooke, \*Micrographia[^*]*\*" + B + r"|\*Micrographia[^*]*\*" + B, link("hooke")),
 (r"(?:R\. )?Boyle, \*(?:New Experiments, To make the Parts of )?Fire and Flame[^*]*\*" + B
  + r"|Boyle, \*(?:A Discovery of the )?Perviousness of Glass[^*]*\*" + B + r"|\*Fire and Flame\*" + B + r"|Boyle 1673\b", link("b1673")),
 (r"(?:E\. )?Mariotte, \*Essays de phisique[^*]*\*|Mariotte 1679\b", lambda m, t: DOI),
 (r"(?:T\. )?Birch, \*(?:The )?Life(?: of the Honourable Robert Boyle)?\*" + B + r"|\*The Life of the Honourable Robert Boyle\*" + B, link("life")),
 (r"Waller \(1705\)|Waller 1705\b|\*The Posthumous Works of Robert Hooke\*" + B, link("waller")),
 (r"(?:T\. )?Birch, \*(?:The )?History(?: of the Royal Society(?: of London)?)?\*(?: \([^)]*\))?,? vol\. (?P<vol>[13])\b", hist),
 (r"(?:R\. )?Boyle, \*(?:A )?Continuation[^*]*\*" + B, link("cont")),
 (r"(?:D\. )?Papin, \*A New Digester[^*]*\*" + B, link("papin")),
 (r"\"Some Optical Assertions Concerning the Rain-Bow \.\.\.\"", link("ptr")),
]
LINK = re.compile(r"\[[^\]]*\]\([^)]*\)")
def do_note(line, count):
    for pat, fn in RULES:
        spans = [m.span() for m in LINK.finditer(line)]
        out, pos = [], 0
        for m in re.finditer(pat, line):
            if any(a <= m.start() < b for a, b in spans) or line[m.start() - 1:m.start()] == "`":
                continue
            out.append(line[pos:m.start()] + f"[{m.group(0)}]({fn(m, line)})"); pos = m.end(); count[0] += 1
        line = "".join(out) + line[pos:]
    return line
src = P.read_text(encoding="utf-8")
count = [0]
lines = [do_note(l, count) if l.startswith("[^1") else l for l in src.split("\n")]
out = "\n".join(lines)
P.write_text(out, encoding="utf-8")
notes = [l for l in lines if l.startswith("[^1")]
urls = re.findall(r"\]\((https?://[^)]+)\)", "\n".join(notes))
ids = {v[0] for v in S.values()}
assert all(u == DOI or u.split("/details/")[1].split("/page/")[0] in ids for u in urls), "unknown id"
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
withlink = sum("](http" in l for l in notes)
paged = sum("/page/n" in u for u in urls)
print(f"links added {count[0]}; links in notes {len(urls)} ({paged} to a page); notes {len(notes)}; with a link {withlink}")
print(f"page links checked against a leaf printed in the note: {len(CHECKED)}")
print("PASS")
