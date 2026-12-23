r"""Check every archive.org /page/ link of chapters 1 to 17 (needs the network). Written 2026-12-14 from code/ch18/check_links.py.
Why: the links of some chapters were built as /page/nLEAF, but the viewer index N of archive.org is not always the leaf
(in chapter 18 it differed by 1 to 13 for 50 of 76 links). Two forms of link exist in chapters 1 to 17:
  /page/nN  (chapters 1 and 2)  N is a viewer index. The note that holds the link names what it meant:
              - a viewer index printed in the note ("leaf n4", "leaves n253, n254", "page n261"): N must be one of them;
              - a leaf printed in the note ("leaf 373", "leaves 373 and 374", "image 12"): the check finds the viewer
                index whose page image has the same MD5 as the image of that leaf (compared at the first width that
                both have) and demands that it is N;
              - else the printed page that the note cites (first "p. N" after the link): the leaf of that page comes from
                the page-number file of the item (ID_page_numbers.json), then the same MD5 test.
            The leaf or index belongs to the first page cited after the link (a leaf printed after a later page is not used).
            A leaf that the viewer hides gives "item link". A link whose note gives none of these, or whose page the file
            cannot map, is "unchecked" (it is not counted as wrong; it is listed).
  /page/P   (chapter 17)  P is a printed page number. The check demands that the page-number file of the item has a leaf
            with the number P (the viewer finds the page by that number).
Every archive identifier is validated (letters, digits, dot, hyphen, underscore; first character a letter or digit) before it
goes into a request. Responses are cached in ~/AppData/Local/Temp/claude/s/links/ (page images as their MD5).
HTTP 429 (and 5xx, and time-outs) is retried after a wait.
Usage (from ROOT):  python -X utf8 -I code/check_links_all.py [NN ...] [--list] [--table]
  no NN: chapters 1 to 17;  --list prints every wrong or unchecked link;
  --table prints the (item, leaf) -> viewer index table of the chapters named (for add_links.py).
Exit code 1 when a link is wrong.
"""
import sys, re, json, time, hashlib, pathlib, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parents[1]
CACHE = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/links")); CACHE.mkdir(parents=True, exist_ok=True)
ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")

def safe(i):
    assert ID_RE.fullmatch(i), ("bad archive identifier", i)
    return i

def get(u):
    """GET; waits and retries on HTTP 429, 5xx and time-outs; raises HTTPError for the other 4xx."""
    for attempt in range(8):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "book-link-check"}), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                wait = int(e.headers.get("Retry-After", "0") or 0) if e.headers else 0
                time.sleep(max(wait, 20 * (attempt + 1)))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(("no answer", u))

_pn = {}
def pn(i):
    """The page-number list [{leafNum, pageNumber}] of the item, or None when the item has no such file."""
    safe(i)
    if i not in _pn:
        f = CACHE / f"{i}.pn.json"
        if not f.exists():
            try:
                f.write_bytes(get(f"https://archive.org/download/{i}/{i}_page_numbers.json"))
            except urllib.error.HTTPError:
                f.write_text("null", encoding="utf-8")
        d = json.loads(f.read_text(encoding="utf-8"))
        _pn[i] = None if d is None else d.get("pages", d)
    return _pn[i]

_md5 = {}
def md5(i, form, w):
    k = (safe(i), form, w)
    if k not in _md5:
        f = CACHE / f"{i}.{form}.w{w}.md5"
        if f.exists():
            _md5[k] = f.read_text() or None
        else:
            try:
                _md5[k] = hashlib.md5(get(f"https://archive.org/download/{i}/page/{form}_w{w}.jpg")).hexdigest()
            except urllib.error.HTTPError:
                _md5[k] = None            # no such page index, or no such width for this page
            f.write_text(_md5[k] or "")
    return _md5[k]

def same(i, a, b):
    for w in (200, 400, 600, 100, 1000):
        ha, hb = md5(i, a, w), md5(i, b, w)
        if ha is not None and hb is not None:
            return ha == hb
    return False

LASTD = {}
def viewer_index(i, leaf):
    """The viewer index N whose page image is the image of the leaf; None when the viewer hides the leaf."""
    order = []
    if i in LASTD:
        d0 = LASTD[i]
        order = [d0] + [d0 + s * k for k in range(1, 8) for s in (1, -1)]       # the offset changes slowly along a book
    order += sorted(range(-3, 150), key=lambda d: (abs(d - 0.5), d))             # leaf - N: 0 upwards first, then -3 to -1
    seen = set()
    for d in order:
        if d in seen:
            continue
        seen.add(d)
        if leaf - d >= 0 and same(i, f"leaf{leaf}", f"n{leaf - d}"):
            LASTD[i] = d
            return leaf - d
    L = pn(i)
    if L is not None and leaf not in {e["leafNum"] for e in L}:
        return None
    if all(md5(i, f"leaf{leaf}", w) is None for w in (200, 400, 600)):
        return None      # the image service has no such leaf
    raise AssertionError(("no viewer index with the image of the leaf", i, leaf))

# Page images read by eye on 2026-12-14 (viewer index -> printed page seen), for items whose page-number file maps no page:
EEB = "bim_early-english-books-1641-1700_"
DEF, HOO, LIN = EEB + "a-defence-of-the-doctrin_boyle-robert_1662", EEB + "micrographia-or-some-_hooke-robert_1665", EEB + "tractatus-de-corporum-in_hall-francis_1661"
ECCO_SW = "bim_eighteenth-century_an-introduction-to-a-gen_switzer-stephen_1729_2"
SAV = "bim_eighteenth-century_the-miners-friend-or-a_savery-thomas_1702"
BI3 = "bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_3"
EYE = {(DEF, 71): 58, (DEF, 73): 60, (DEF, 74): 61, (DEF, 76): 63, (DEF, 77): 64, (DEF, 78): 65,
       (HOO, 352): 222, (HOO, 355): 225, (HOO, 357): 227, (LIN, 39): 24, (LIN, 110): 95, (BI3, 102): 101, (BI3, 488): 485,
       ("boyleeffluviums", 206): "title page", ("scientificpapers01joul", 363): 328,
       ("nouvellemaniere00papigoog", 12): 7, ("nouvellemaniere00papigoog", 14): 9, ("nouvellemaniere00papigoog", 20): 15,
       ("nouvellemaniere00papigoog", 29): 22, ("nouvellemaniere00papigoog", 30): 23,
       ("leibnizensundhu00leibgoog", 94): 80, ("leibnizensundhu00leibgoog", 353): 339, ("leibnizensundhu00leibgoog", 399): 385,
       ("leibnizensundhu00leibgoog", 411): 397, ("s1id13206560", 435): 410, ("philosophicaltra3417roya", 93): 82,
       (ECCO_SW, 79): 325, (SAV, 13): 4, (SAV, 19): 10, (SAV, 31): 19, (SAV, 47): 35, (SAV, 88): 76}

# ---- the text of the notes
AUTH = (r"Papin|Huygens|Savery|Desaguliers|Switzer|Bélidor|Belidor|Amontons|Smeaton|Blake|Fitz-Gerald|Gerland|Birch|Triewald|"
        r"Oldenburg|Leibniz|Boyle|Fontenelle|Fouchy|Mariotte|Farey|Barney|Power|Hooke|Linus|Waller|Thomson|Rankine|Clausius|Joule|Tait|Thompson")
PAGE = re.compile(r"\bpp?\. \(?(\d+|[ivxl]+)\b")
LEAFN = re.compile(r"\b(?:leaf|leaves|images?|pages?)\s+(n\d+(?:(?:, | and |, and | to )n\d+)*)")      # viewer indices
LEAF = re.compile(r"\b(?:leaf|leaves|images?) (\d+)\b")                                               # leaf numbers
LEAFS = re.compile(r"\b(?:leaf|leaves|images?) (\d+(?:(?:, | and |, and | to )\d+)*)\b")                   # all the leaf numbers of a list
LINK_RE = re.compile(r"(?:\]\(|href=\")(https://archive\.org/details/([^/)\"\s]+)/page/(n?)(\d+))[)\"]")
ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50}
def roman(s):
    v = prev = 0
    for c in reversed(s.lower()):
        x = ROMAN[c]; v = v - x if x < prev else v + x; prev = max(prev, x)
    return v
def clause(text, end):
    """The source clause after a link: it ends at ';', at 'Type ', at the next link text '[' or at the name of another author."""
    return re.split(r";|\bType |\[(?!\d)|\.\s+(?=(?:[A-Z]\. ){0,2}(?:" + AUTH + r")\b)|\bAs note\b", text[end:end + 260], maxsplit=1)[0]

def intent(seg):
    """-> (intended, readings, leaves): intended = ('n', N) | ('leaf', K) | ('page', p, is_roman) | None;
    readings = every viewer index that the clause prints, leaves = every leaf number that it prints. A link is right when N is
    the viewer index of the intended leaf, of any leaf that the clause prints (a hand link may open the second page cited), or
    is a viewer index that the clause prints."""
    readings = {int(x) for g in LEAFN.findall(seg) for x in re.findall(r"\d+", g)}
    leaves = [int(x) for g in LEAFS.findall(seg) for x in re.findall(r"\d+", g)]
    pm = PAGE.search(seg)
    if pm:
        nxt = PAGE.search(seg, pm.end())
        tail = seg[pm.end():nxt.start() if nxt else len(seg)]
        ln, lf = LEAFN.search(tail), LEAF.search(tail)
        g = pm.group(1)
        pg = (int(g), False) if g.isdigit() else (roman(g), True)
        if ln and (not lf or ln.start() < lf.start()):
            return ("n", int(re.findall(r"\d+", ln.group(1))[0])), readings, leaves
        if lf:
            return ("leaf", int(lf.group(1))), readings, leaves
        return ("page", pg[0], pg[1]), readings, leaves
    ln, lf = LEAFN.search(seg), LEAF.search(seg)
    if ln and (not lf or ln.start() < lf.start()):
        return ("n", int(re.findall(r"\d+", ln.group(1))[0])), readings, leaves
    if lf:
        return ("leaf", int(lf.group(1))), readings, leaves
    return None, readings, leaves

def links_of(path):
    """[(line number, note id, URL, item, form, number, intended, readings)] for every archive.org /page/ link of the file."""
    raw = pathlib.Path(path).read_bytes().decode("utf-8")
    out = []
    for ln, line in enumerate(raw.split("\n"), 1):
        line = line.rstrip("\r")
        m0 = re.match(r"\[\^([^\]]+)\]:", line)
        for m in LINK_RE.finditer(line):
            if line[m.start()] == "h":      # <a href="..."> in a figure caption: the page is cited before the link
                before = line[max(0, m.start() - 160):m.start()]
                seg = ""
                for pm in PAGE.finditer(before):
                    seg = before[pm.start():]
            else:
                seg = clause(line, m.end())
            intended, readings, leaves = intent(seg)
            out.append((ln, m0.group(1) if m0 else "-", m.group(1), safe(m.group(2)), m.group(3), int(m.group(4)), intended, readings, leaves, line))
    return out

def norm(s):
    return re.sub(r"[()\s.]", "", s).upper()

def leaves_of_page(i, p, is_roman=False):
    """The leaves that the page-number file gives to the printed page p (None: no file)."""
    L = pn(i)
    if L is None:
        return None
    out = []
    for e in L:
        s = norm(e["pageNumber"] or "")
        if not s:
            continue
        if is_roman and re.fullmatch(r"[IVXL]+", s) and roman(s) == p:
            out.append(e["leafNum"])
        elif not is_roman and s.isdigit() and int(s) == p:
            out.append(e["leafNum"])
    return sorted(out)

def leaf_hit(item, leaves, num):
    """True when N is the viewer index of one of the leaves that the clause prints."""
    for K in leaves[:6]:
        try:
            if viewer_index(item, K) == num:
                return True
        except AssertionError:
            pass
    return False

def check(chapter):
    nn = f"{chapter:02d}"
    path = ROOT / f"ch{nn}" / f"chapter{nn}.md"
    res = {"checked": 0, "wrong": [], "unchecked": [], "table": {}, "n": 0, "by_note": 0, "by_eye": 0, "second": []}
    for ln, nid, url, item, form, num, intended, readings, leaves, line in links_of(path):
        res["n"] += 1
        if form == "":          # /page/P : a printed page number
            res["checked"] += 1
            L = pn(item)
            if L is None:
                res["wrong"].append((ln, nid, url, "the item has no page-number file", None))
            elif not any(norm(e["pageNumber"] or "") == str(num) for e in L):
                res["wrong"].append((ln, nid, url, f"the page-number file has no page {num}", None))
            continue
        # /page/nN
        if intended is None:
            if EYE.get((item, num)) == "title page" and "title page" in line:
                res["checked"] += 1; res["by_eye"] += 1
                continue
            if isinstance(EYE.get((item, num)), int) and re.search(rf"\bpp?\. {EYE[(item, num)]}\b", line):
                res["checked"] += 1; res["by_eye"] += 1      # the page image was read by eye and the note (outside the clause) cites that page
                continue
            res["unchecked"].append((ln, nid, url, "the note gives no leaf, no index and no page"))
            continue
        if intended[0] == "n":
            res["checked"] += 1; res["by_note"] += 1
            if num != intended[1] and num not in readings:
                res["wrong"].append((ln, nid, url, f"the note prints index n{intended[1]}; link has n{num}", intended[1]))
            elif num != intended[1]:
                res["second"].append((ln, nid, url, f"opens n{num}; the first index the note prints for it is n{intended[1]}"))
            continue
        if intended[0] == "leaf":
            cands = [intended[1]]
        else:
            if leaf_hit(item, leaves, num):      # the note prints a leaf (of a later page) and the link opens it
                res["checked"] += 1
                res["second"].append((ln, nid, url, f"opens the leaf that the note prints (leaves {leaves[:6]}), not the first page cited (p. {intended[1]})"))
                continue
            cands = leaves_of_page(item, intended[1], intended[2])
            if not cands and (item, num) in EYE:      # no page file or no such page: the page image was read by eye
                res["checked"] += 1; res["by_eye"] += 1
                if EYE[(item, num)] != intended[1]:
                    res["wrong"].append((ln, nid, url, f"the image n{num} shows p. {EYE[(item, num)]}, the note cites p. {intended[1]}", None))
                continue
            if cands is None:
                res["unchecked"].append((ln, nid, url, f"page {intended[1]}: the item has no page-number file")); continue
            if not cands:
                res["unchecked"].append((ln, nid, url, f"page {intended[1]}: the page-number file has no such page")); continue
        try:
            wants = [viewer_index(item, K) for K in cands[:6]]
        except AssertionError as e:
            res["unchecked"].append((ln, nid, url, f"{e.args[0][0]}, leaf {cands}")); continue
        for K, w in zip(cands, wants):
            res["table"][(item, K)] = w
        res["checked"] += 1
        if num not in wants and (num in readings or leaf_hit(item, leaves, num)):
            res["second"].append((ln, nid, url, f"opens a leaf or index that the note prints (leaves {leaves[:6]}, indices {sorted(readings)}), not the first one (viewer index {wants})"))
        elif num not in wants:
            res["wrong"].append((ln, nid, url, f"leaf {cands[:6]} (viewer index {wants}); link has n{num}", wants[0]))
    return res

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    chapters = [int(a) for a in args] or list(range(1, 18))
    bad = 0
    for c in chapters:
        r = check(c)
        print(f"ch{c:02d}: links {r['n']}, checked {r['checked']} ({r['by_note']} against an index printed in the note), "
              f"{r['by_eye']} by a page image read by eye, {len(r['second'])} open a second leaf that the note prints, wrong {len(r['wrong'])}, unchecked {len(r['unchecked'])}")
        if "--list" in sys.argv:
            for w in r["wrong"]:
                print("   WRONG", w)
            for u in r["unchecked"]:
                print("   unchecked", u)
            for u in r["second"]:
                print("   second-reading", u)
        if "--table" in sys.argv:
            print("TABLE = {")
            for k in sorted(r["table"]):
                print(f"    {k!r}: {r['table'][k]},")
            print("}")
        bad += len(r["wrong"])
    print("PASS" if not bad else f"FAIL {bad} wrong links")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
