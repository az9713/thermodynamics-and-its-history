r"""Check the links of code/ch22/add_links.py against archive.org (needs the network).
1. Every item identifier exists (https://archive.org/metadata/ID answers with a title).
2. Every (item, leaf) of a rule gets its VIEWER index N: the index whose page image is the same file as the image of the leaf
   (the two images are compared by MD5 at the first width that both have). --table prints the TABLE for add_links.py; the plain
   run asserts that TABLE is right.
3. Every archive.org link in the notes of ch22/chapter22.md is a URL that add_links.py builds, and every rule and every item
   named in backticks has its link in the chapter.
Usage: python -X utf8 code/ch22/check_links.py [--table]. Prints PASS only when all checks pass.
"""
import sys, re, json, hashlib, pathlib, tempfile, time, urllib.request, urllib.error
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import add_links as AL
CACHE = pathlib.Path(tempfile.gettempdir()) / "ch22_check_links"
CACHE.mkdir(exist_ok=True)
UA = {"User-Agent": "book-client"}


def get(u):
    last = None
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code in (404, 403):
                raise
            last = e
        except urllib.error.URLError as e:
            last = e
        time.sleep(3 * (k + 1))
    raise last


def md5(i, form, w):
    f = CACHE / f"{AL.safe(i)}.{form}.w{w}.md5"
    if f.exists():
        return f.read_text() or None
    try:
        h = hashlib.md5(get(f"https://archive.org/download/{i}/page/{form}_w{w}.jpg")).hexdigest()
    except urllib.error.HTTPError:
        h = None
    f.write_text(h or "")
    return h


def same(i, a, b):
    for w in (200, 400, 600, 100, 1000):
        ha, hb = md5(i, a, w), md5(i, b, w)
        if ha is not None and hb is not None:
            return ha == hb
    return False


LASTD = {}


def viewer_index(i, lf):
    order = [LASTD[i]] if i in LASTD else []
    order += sorted(range(-3, 101), key=lambda d: (abs(d - 0.5), d))
    for d in order:
        if lf - d >= 0 and same(i, f"leaf{lf}", f"n{lf - d}"):
            LASTD[i] = d
            return lf - d
    raise AssertionError(("no viewer index with the image of the leaf", i, lf))


def main():
    problems = []
    for iid in list(AL.ITEMS.values()) + AL.ITEMS_ONLY:
        d = json.loads(get(f"https://archive.org/metadata/{AL.safe(iid)}"))
        if not d.get("metadata", {}).get("title"):
            problems.append(f"item {iid}: no title in the metadata")
    need = sorted({(k, lf) for _, ph, k in AL.RULES for lf in AL.leaves(ph)}, key=lambda x: (x[0], x[1]))
    table = {}
    for k, lf in need:
        table[(k, lf)] = viewer_index(AL.safe(AL.ITEMS[k]), lf)
    if "--table" in sys.argv:
        print("TABLE = {")
        for k in sorted(table):
            print(f"    {k!r}: {table[k]},")
        print("}")
        return
    for k in sorted(table):
        if AL.TABLE.get(k) != table[k]:
            problems.append(f"TABLE {k}: add_links.py has {AL.TABLE.get(k)}, the viewer index is {table[k]}")
    text = AL.P.read_bytes().decode("utf-8")
    notes = "\n".join(l for l in text.split("\n") if re.match(r"\[\^22\d+-\d+\]:", l))
    have = set(re.findall(r"\]\((https://archive\.org/[^)\s]*)\)", notes))
    want = {AL.url(k, lf) for k, lf in need} | {AL.AO + i for i in list(AL.ITEMS.values()) + AL.ITEMS_ONLY}
    for u in sorted(have - want):
        problems.append(f"link in chapter22.md that no rule builds: {u}")
    for u in sorted(want - have):
        problems.append(f"link of a rule that chapter22.md lacks: {u}")
    for p in problems:
        print("FAIL", p)
    assert not problems, f"{len(problems)} problems"
    print(f"{len(table)} (item, leaf) page links and {len(have)} distinct link targets checked PASS")


if __name__ == "__main__":
    main()
