r"""Check the page links of code/ch20/add_links.py against archive.org (needs the network).
A rule of add_links.py names an archive.org item (an item key) and a LEAF (the leaf of the image service:
.../page/leafN_wW.jpg). The link must carry the VIEWER index N (https://archive.org/details/ID/page/nN), and N is not always
the leaf: in some items it differs by 1 to about 7 (chapter 18 had 50 of 76 links wrong when N was taken as the leaf). N is
found here as the index whose page image is the same file as the image of the leaf (the two images are compared by MD5 at the
first width that both have).
Second check, for an item with an ID_page_numbers.json that numbers the leaf: the printed page that the file gives for the
leaf must be the first page that the text of the rule names (for example "pp. 475 to 482" gives 475). A rule whose text names
no page, or a leaf that the file does not number, is not checked here (the offsets of the leaves were read on page
headers; see add_links.py). The file of the item F13 (Fortschritte XIII) is skipped: it numbers leaf 326 as page 283 where
the page image of leaf 325 shows p. 282.
Third check: every archive.org link in ch20/chapter20.md is the URL that add_links.py builds for a rule, and every rule has
its link in the chapter.
Every archive identifier is validated (letters, digits, dot, hyphen, underscore) before it goes into a request.
Usage: python -X utf8 code/ch20/check_links.py [--table]   (--table prints the TABLE for add_links.py; otherwise it asserts)
Prints PASS only when all checks pass.
"""
import sys, re, json, hashlib, pathlib, tempfile, urllib.request, urllib.error, concurrent.futures
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import add_links as AL
CACHE = pathlib.Path(tempfile.gettempdir()) / "ch20_check_links"; CACHE.mkdir(exist_ok=True)
ID_RE = re.compile(r"[A-Za-z0-9._-]+")
PN_SKIP = {"F13"}

def safe(i):
    assert ID_RE.fullmatch(i), ("bad archive identifier", i)
    return i

def get(u):
    last = None
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "book-ch20-client"}), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 403):
                raise
            last = e
        except urllib.error.URLError as e:
            last = e
        import time; time.sleep(3 * (k + 1))
    raise last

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

LASTD = {}      # item -> last offset leaf - N (each item is handled by one thread only)
def viewer_index(i, leaf):
    order = [LASTD[i]] if i in LASTD else []
    order += sorted(range(-3, 41), key=lambda d: (abs(d - 0.5), d))      # leaf - N: 0 to 40 first, then -3 to -1
    for d in order:
        if leaf - d >= 0 and same(i, f"leaf{leaf}", f"n{leaf - d}"):
            LASTD[i] = d
            return leaf - d
    raise AssertionError(("no viewer index with the image of the leaf", i, leaf))

def first_page(text):
    m = re.search(r"\bpp?\.\s*(\d+)", text) or re.match(r"(\d+) to \d+$", text)
    return m.group(1) if m else None

def main():
    table, problems = {}, []
    todo = sorted({(key, leaf) for _, _, key, leaf in AL.RULES if leaf is not None}, key=lambda k: (k[0], k[1]))
    def one_item(key):          # the leaves of one item run in order (LASTD remembers the last offset); the items run side by side
        return {(k, lf): viewer_index(safe(AL.ITEMS[k]), lf) for k, lf in todo if k == key}
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for part in ex.map(one_item, sorted({k for k, _ in todo})):
            table.update(part)
    for nid, text, key, leaf in AL.RULES:
        i = safe(AL.ITEMS[key])
        if leaf is None:
            continue
        page, L = first_page(text), (None if key in PN_SKIP else pn(i))
        if page and L:
            num = {e["leafNum"]: e["pageNumber"].upper() for e in L if e["pageNumber"]}
            got = num.get(leaf)
            if got is not None and got != page.upper():
                problems.append(f"{nid} {text!r}: leaf {leaf} is printed page {got!r} in the file, the text names p. {page}")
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
    text = AL.P.read_bytes().decode("utf-8")
    want = {AL.url(key, leaf) for _, _, key, leaf in AL.RULES}
    have = set(re.findall(r"\]\((https://archive\.org/details/[^)\s]*)\)", text))
    for u in sorted(have - want):
        problems.append(f"link in chapter20.md that no rule builds: {u}")
    for u in sorted(want - have):
        problems.append(f"link of a rule that chapter20.md lacks: {u}")
    for u in have:
        assert ID_RE.fullmatch(u.split("/details/")[1].split("/")[0]), u
    for p in problems:
        print("FAIL", p)
    assert not problems, f"{len(problems)} problems"
    print(f"{len(table)} (item, leaf) page links and {len(have)} distinct link targets checked against archive.org PASS")

if __name__ == "__main__":
    main()
