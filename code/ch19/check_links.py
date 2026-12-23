r"""Check the page links of code/ch19/add_links.py against archive.org (needs the network).
For an item with an ID_page_numbers.json: the leaf of the printed page is read from the file, the leaves next to it must
carry the next pages, and the viewer index N is the index whose page image is the same file as the image of that leaf.
For the items without that file the offsets of add_links.py are used (they were read on page images).
Usage: python code/ch19/check_links.py [--table]    (--table prints the TABLE for add_links.py; otherwise it asserts equality)
"""
import sys, json, hashlib, pathlib, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import add_links as AL
CACHE = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/w4")); CACHE.mkdir(parents=True, exist_ok=True)
PN = {"A3", "A4", "A79", "PM12", "PT144", "T20", "PAT", "TH1", "TH2", "INST", "MAN", "MISC", "PAMB39"}
FIXED_OFFSET = {"INST": 17}                      # the item holds three volumes: the leaf = page + 17 of the first one
OFFSET_N = {"PAMB48": 19, "HIRN62": 28, "HIRN65": 22, "BUL": 18}      # N = page + offset (read on page images)
SPECIAL_N = {("HIRN58", "21"): 33, ("HIRN58", "22"): 34, ("PRS21", "i"): 12, ("PRS21", "ii"): 13}

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "book-w4-client"}), timeout=120).read()

def pn(i):
    f = CACHE / f"{i}.pn.json"
    if not f.exists():
        f.write_bytes(get(f"https://archive.org/download/{i}/{i}_page_numbers.json"))
    d = json.loads(f.read_bytes())
    return d.get("pages", d)

_md5 = {}; LASTD = {}
def md5(i, form, w):
    k = (i, form, w)
    if k not in _md5:
        try:
            _md5[k] = hashlib.md5(get(f"https://archive.org/download/{i}/page/{form}_w{w}.jpg")).hexdigest()
        except urllib.error.HTTPError:
            _md5[k] = None            # no such page index, or no such width for this page
    return _md5[k]

def same(i, a, b):
    """True when the images a and b of the item are the same file (compared at the first width that both have)."""
    for w in (200, 400, 600, 100, 1000):
        ha, hb = md5(i, a, w), md5(i, b, w)
        if ha is not None and hb is not None:
            return ha == hb
    return False

def leaf_of(key, page):
    i = AL.ITEMS[key]; L = pn(i)
    num = {e["leafNum"]: e["pageNumber"].upper() for e in L if e["pageNumber"]}
    exact = [k for k, v in num.items() if v == page.upper()]
    if key in FIXED_OFFSET and page.isdigit():
        leaf = int(page) + FIXED_OFFSET[key]
        assert not exact or leaf in exact, (key, page, exact)
    elif len(exact) == 1:
        leaf = exact[0]
    elif not exact and page.isdigit():
        near = sorted((abs(int(v) - int(page)), k - int(v)) for k, v in num.items() if v.isdigit() and abs(int(v) - int(page)) <= 6)
        assert near and len({o for _, o in near[:2]}) == 1, (key, page, near[:3])
        leaf = int(page) + near[0][1]
    elif not exact and not page.isdigit():            # a roman page that the file does not number: offset of the nearest roman neighbours
        rv = lambda s: sum({"I": 1, "V": 5, "X": 10, "L": 50}[c] * (1 if i + 1 < len(s) and {"I": 1, "V": 5, "X": 10, "L": 50}[s[i + 1]] <= {"I": 1, "V": 5, "X": 10, "L": 50}[c] or i + 1 == len(s) else -1) for i, c in enumerate(s))
        near = sorted((abs(rv(v) - rv(page.upper())), k - rv(v)) for k, v in num.items() if not v.isdigit() and set(v) <= set("IVXL"))
        assert near and len({o for _, o in near[:3]}) == 1, (key, page, near[:3])
        leaf = rv(page.upper()) + near[0][1]
    else:
        raise AssertionError((key, page, exact))
    if page.isdigit() and num.get(leaf) == page:      # the neighbours carry the next pages
        for d in (-1, 1):
            if (leaf + d) in num and num[leaf + d].isdigit():
                assert int(num[leaf + d]) == int(page) + d, (key, page, leaf, d, num[leaf + d])
    return leaf

def n_of(key, page):
    if (key, page) in SPECIAL_N:
        return SPECIAL_N[(key, page)]
    if key in OFFSET_N:
        return int(page) + OFFSET_N[key]
    if key == "HIRN58":
        return int(page) + 10
    i = AL.ITEMS[key]; leaf = leaf_of(key, page)
    order = [LASTD[i]] if i in LASTD else []
    order += sorted(range(-3, 81), key=lambda d: (abs(d - 0.5), d))      # leaf - N: 0 to 80 first, then -3 to -1
    for d in order:
        if leaf - d >= 0 and same(i, f"leaf{leaf}", f"n{leaf - d}"):
            LASTD[i] = d
            return leaf - d
    raise AssertionError(("no viewer index with the image of the leaf", key, page, leaf))

def main():
    table = {}
    for _, _, key, page in AL.RULES:
        if (key, page) not in table:
            table[(key, page)] = n_of(key, page)
    if "--table" in sys.argv:
        print("TABLE = {")
        for k in sorted(table, key=lambda x: (x[0], int(x[1]) if x[1].isdigit() else -1, x[1])):
            print(f"    {k!r}: {table[k]},")
        print("}")
        return
    assert table == AL.TABLE, [k for k in table if AL.TABLE.get(k) != table[k]]
    print(f"{len(table)} (item, page) links checked against archive.org PASS")

if __name__ == "__main__":
    main()
