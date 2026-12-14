r"""Check the links of code/ch21/add_links.py against archive.org, Google Books and Zenodo (needs the network).
Archive.org: a rule names an item and a LEAF (the leaf of the image service: .../page/leafN_wW.jpg; leaf = printed page + offset,
see add_links.py). The link must carry the VIEWER index N (https://archive.org/details/ID/page/nN), and N is not always the leaf:
in the Comptes rendus 10 it is leaf - 31, in tome 12 leaf - 1 (chapter 18 had 50 of 76 links wrong when N was taken as the
leaf). N is found here as the index whose page image is the same file as the image of the leaf (the two images are compared by
MD5 at the first width that both have).
Second check, for an item with an ID_page_numbers.json that numbers the leaf: the printed page that the file gives for the leaf
must be the printed page of the rule. A leaf that the file does not number is not checked here; the item CR13 is skipped (its
file is 2 leaves off: it numbers leaf 1239 as p. 1179 where the image of leaf 1241 shows it). Every offset was also read on the
header of the page image (14 Dec 2026: CR10 n667 = p. 658, CR12 n65 = p. 56, CR13 leaf 1241 = p. 1179, CR11 leaf 75 = p. 65,
CR46 leaf 1163 = p. 1157, CR47 leaf 384 = p. 378, ANN leaf 479 = p. 469, PIRIA leaf 53 = p. 50).
Google Books (Il Nuovo Cimento 7, id VQOrAAAAIAAJ): for each page label PAn of a rule the viewer page of that label must give
the signed image URL of the same label (the viewer shows the page); the labels 321 and 327 were also read on the image.
Zenodo items: the page must answer 200.
Third check: every https link in the notes of ch21/chapter21.md is the URL that add_links.py builds for a rule, and every rule has
its link in the chapter. Every identifier is validated (letters, digits, dot, hyphen, underscore; Zenodo digits) before it goes
into a request.
Usage: python -X utf8 code/ch21/check_links.py [--table]   (--table prints the TABLE for add_links.py; otherwise it asserts)
Prints PASS only when all checks pass.
"""
import sys, re, json, hashlib, pathlib, tempfile, time, urllib.request, urllib.error, concurrent.futures
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import add_links as AL
CACHE = pathlib.Path(tempfile.gettempdir()) / "ch21_check_links"; CACHE.mkdir(exist_ok=True)
ID_RE = re.compile(r"[A-Za-z0-9._-]+")
PN_SKIP = {"CR13"}
UA = {"User-Agent": "book-ch21-client"}
UAG = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"}

def safe(i):
    assert ID_RE.fullmatch(i), ("bad archive identifier", i)
    return i

def get(u, headers=UA):
    last = None
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=headers), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 403):
                raise
            last = e
        except urllib.error.URLError as e:
            last = e
        time.sleep(3 * (k + 1))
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
def viewer_index(i, lf):
    order = [LASTD[i]] if i in LASTD else []
    order += sorted(range(-3, 101), key=lambda d: (abs(d - 0.5), d))      # leaf - N: 0 to 100 first, then -3 to -1
    for d in order:
        if lf - d >= 0 and same(i, f"leaf{lf}", f"n{lf - d}"):
            LASTD[i] = d
            return lf - d
    raise AssertionError(("no viewer index with the image of the leaf", i, lf))

def gb_label(n):
    """The viewer of Google Books must give the signed image URL of the label PAn."""
    assert isinstance(n, int) and 1 <= n <= 9999
    f = CACHE / f"gb.PA{n}.ok"
    if f.exists():
        return f.read_text() == "1"
    lab = f"PA{n}"
    page = get(f"https://www.google.com/books/edition/_/{AL.GBID}?hl=en&gbpv=1&pg={lab}", UAG).decode("utf-8", "replace")
    ok = re.search(r"books/content\?id=" + AL.GBID + r"&amp;pg=" + lab + r"&amp;img=1&amp;zoom=\d&amp;hl=en&amp;sig=[A-Za-z0-9_-]+", page) is not None
    f.write_text("1" if ok else "0")
    time.sleep(1)
    return ok

def main():
    assert ID_RE.fullmatch(AL.GBID)
    table, problems = {}, []
    todo = sorted({(key, AL.leaf(key, page)) for _, _, key, page in AL.RULES if key in AL.ITEMS and page is not None}, key=lambda k: (k[0], k[1]))
    def one_item(key):          # the leaves of one item run in order (LASTD remembers the last offset); the items run side by side
        return {(k, lf): viewer_index(safe(AL.ITEMS[k]), lf) for k, lf in todo if k == key}
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        for part in ex.map(one_item, sorted({k for k, _ in todo})):
            table.update(part)
    for nid, text, key, page in AL.RULES:
        if key not in AL.ITEMS or page is None or key in PN_SKIP or key == "LEHR" and not isinstance(page, int):
            continue
        L = pn(safe(AL.ITEMS[key]))
        if L:
            num = {e["leafNum"]: e["pageNumber"].upper() for e in L if e["pageNumber"]}
            got = num.get(AL.leaf(key, page))
            if got is not None and got != str(page):
                problems.append(f"{nid} {text!r}: leaf {AL.leaf(key, page)} is printed page {got!r} in the file, the rule says p. {page}")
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
    labels = sorted({page for _, _, key, page in AL.RULES if key == "GB"})
    for n in labels:
        if not gb_label(n):
            problems.append(f"Google Books gives no image for the label PA{n}")
    for key, u in AL.EXT.items():
        if key.startswith("Z"):
            assert re.fullmatch(r"https://zenodo\.org/records/\d+", u), u
            if not get(u):
                problems.append(f"{u}: empty answer")
    text = AL.P.read_bytes().decode("utf-8")
    want = {AL.url(key, page) for _, _, key, page in AL.RULES}
    have = set(re.findall(r"\]\((https://[^)\s]*)\)", text))
    for u in sorted(have - want):
        problems.append(f"link in chapter21.md that no rule builds: {u}")
    for u in sorted(want - have):
        problems.append(f"link of a rule that chapter21.md lacks: {u}")
    for u in have:
        if "/details/" in u:
            assert ID_RE.fullmatch(u.split("/details/")[1].split("/")[0]), u
    for p in problems:
        print("FAIL", p)
    assert not problems, f"{len(problems)} problems"
    print(f"{len(table)} (item, leaf) page links, {len(labels)} Google Books labels and {len(have)} distinct link targets checked PASS")

if __name__ == "__main__":
    main()
