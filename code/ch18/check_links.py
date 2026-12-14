r"""Check the page links of code/ch18/add_links.py against archive.org (needs the network).
A rule of add_links.py names an archive.org item and a LEAF (the leaf of the image service: .../page/leafN_wW.jpg). The
link must carry the VIEWER index N (https://archive.org/details/ID/page/nN), and N is not always the leaf: in some items
it differs by 1 to about 7. N is found here as the index whose page image is the same file as the image of the leaf
(the two images are compared by MD5 at the first width that both have).
Second check, for an item with an ID_page_numbers.json: the printed page that the file gives for the leaf must be the first
page that the text of the rule names (for example "pp. 475 to 482" gives 475). A rule that names no page is not checked.
Third check: every archive.org link in ch18/chapter18.md is the URL that add_links.py builds for it.
Every archive identifier is validated (letters, digits, dot, hyphen, underscore) before it goes into a request.
Usage: python -X utf8 code/ch18/check_links.py [--table]   (--table prints the TABLE for add_links.py; otherwise it asserts)
"""
import sys, re, json, hashlib, pathlib, tempfile, urllib.request, urllib.error
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import add_links as AL
CACHE = pathlib.Path(tempfile.gettempdir()) / "ch18_check_links"; CACHE.mkdir(exist_ok=True)
ID_RE = re.compile(r"[A-Za-z0-9._-]+")

def safe(i):
    assert ID_RE.fullmatch(i), ("bad archive identifier", i)
    return i

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "book-ch18-client"}), timeout=60).read()

def pn(i):
    """The page-number list of the item, or None when the item has no such file."""
    safe(i)
    f = CACHE / f"{i}.pn.json"
    if not f.exists():
        try:
            f.write_bytes(get(f"https://archive.org/download/{i}/{i}_page_numbers.json"))
        except urllib.error.HTTPError:
            f.write_text("null", encoding="utf-8")
    d = json.loads(f.read_text(encoding="utf-8"))
    return None if d is None else d.get("pages", d)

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
    order = [LASTD[i]] if i in LASTD else []
    order += sorted(range(-3, 41), key=lambda d: (abs(d - 0.5), d))      # leaf - N: 0 to 40 first, then -3 to -1
    for d in order:
        if leaf - d >= 0 and same(i, f"leaf{leaf}", f"n{leaf - d}"):
            LASTD[i] = d
            return leaf - d
    L = pn(i)
    if L is not None and leaf not in {e["leafNum"] for e in L}:
        return None      # the item hides this leaf in the viewer (it is not in the page-number file): the link goes to the item
    raise AssertionError(("no viewer index with the image of the leaf", i, leaf))

def first_page(text):
    m = re.search(r"\bpp?\.\s*(\d+)", text) or re.match(r"(\d+) to \d+$", text)
    return m.group(1) if m else None

def main():
    table, problems = {}, []
    for nid, text, sid, leaf in AL.RULES:
        i = safe(sid)
        if leaf is None:
            continue
        if (sid, leaf) not in table:
            table[(sid, leaf)] = viewer_index(i, leaf)
        page, L = first_page(text), pn(i)
        if page and L and table[(sid, leaf)] is not None:
            num = {e["leafNum"]: e["pageNumber"].upper() for e in L if e["pageNumber"]}
            got = num.get(leaf)
            if got is None:       # a leaf that the file does not number (a first page): read it from the nearest numbered digit leaf
                near = sorted((abs(k - leaf), k) for k, v in num.items() if v.isdigit() and abs(k - leaf) <= 3)
                got = str(int(num[near[0][1]]) + leaf - near[0][1]) if near else None
            if got != page.upper():
                at = [k for k, v in num.items() if v == page.upper()]
                problems.append(f"{nid} {text!r}: leaf {leaf} is printed page {num.get(leaf)!r}, the text names p. {page}; the file has it at leaf {at}")
    if "--table" in sys.argv:
        print("TABLE = {")
        for k in sorted(table):
            print(f"    {k!r}: {table[k]},")
        print("}")
        for p in problems:
            print("# NOTE", p)
        return
    wrong = sorted(k for k in table if AL.TABLE.get(k) != table[k])
    for k in wrong:
        problems.append(f"TABLE {k}: add_links.py has {AL.TABLE.get(k)}, the viewer index is {table[k]}")
    # every link of the chapter must be the URL that add_links.py builds
    text = AL.P.read_bytes().decode("utf-8")
    want = {AL.url(sid, leaf) for _, _, sid, leaf in AL.RULES}
    have = set(re.findall(r"\]\((https://archive\.org/details/[^)\s]*)\)", text))
    for u in sorted(have - want):
        problems.append(f"link in chapter18.md that no rule builds: {u}")
    for u in sorted(want - have):
        problems.append(f"link of a rule that chapter18.md lacks: {u}")
    for p in problems:
        print("FAIL", p)
    assert not problems, f"{len(problems)} problems"
    print(f"{len(table)} (item, leaf) page links and {len(have)} distinct link targets checked against archive.org PASS")

if __name__ == "__main__":
    main()
