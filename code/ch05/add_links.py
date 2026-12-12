r"""Link the archive.org item ids that the notes of ch05/chapter05.md print in backticks (adapted from code/ch04/add_links.py).
Usage: python -X utf8 code/ch05/add_links.py [path]   (default ch05/chapter05.md; idempotent: a second run adds 0)

A note is a line that starts with "[^5". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id),
and each `https://archive.org/details/id` in backticks becomes a link to itself.
Item links only. The notes print leaves (leaf = page + offset, with a different offset for each item); the viewer index
/page/nK of the archive.org viewer is another number, and no K has been proved for these scans, so no page link is made.
The ids are those that the 89 notes print in backticks (found with a regex over the notes; the list was printed and read, and
each id was opened once at https://archive.org/metadata/<id>: all 15 answered with a title).
The run asserts that every archive-like id in a note is in IDS and that no link is nested.
Not linked on purpose: ledger ids (`5:L-S5-1` and the like), file names (`EVIDENCE.md`, `code/ch05/...`), and any id outside the notes.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch05" / "chapter05.md"
AO = "https://archive.org/details/"
IDS = """BIUSante_43133x01 CarlWilhelmSche00Sche b22281824 b28037108 b30532401_0004
bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1767_56 bub_gb_PoBojwoQc-oC dli.ernet.161840
histoiredelacad74hist histoiredelacad75hist histoiredelacad77hist jstor-105491 jstor-106051 memoirsofdrjosep01prie observationsetm05pari
scientificpaper00cavegoog""".split()
alt = "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True))
TICKED = re.compile(r"(?<!\[)`(" + alt + r")`(?!\]\()")
URLTICK = re.compile(r"(?<!\[)`(" + re.escape(AO) + "(" + alt + r"))`(?!\]\()")
def do_note(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    def g(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({m.group(1)})"
    return TICKED.sub(f, URLTICK.sub(g, line))
src = P.read_text(encoding="utf-8")
count = [0]
lines = [do_note(l, count) if l.startswith("[^5") else l for l in src.split("\n")]
P.write_text("\n".join(lines), encoding="utf-8")
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^5") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^5")]
# every archive-like id in backticks in a note is in IDS (an id outside the table would stay unlinked)
LIKE = re.compile(r"`((?:b\d{7,8}(?:_\d{4})?|bim_[a-z0-9_.\-]+|bub_gb_[A-Za-z0-9_\-]+|jstor-\d+|dli\.ernet\.\d+|BIUSante_\w+|[A-Za-z]+\d{2}[A-Za-z]{3,}\d*(?:_\d+)?))`")
SKIP = set()
unknown = sorted({i for l in notes for i in LIKE.findall(l) if i not in IDS and i not in SKIP and "/" not in i and not i.endswith("md") and not i.endswith("py")})
assert not unknown, unknown
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
