r"""Link the archive.org item ids that the notes of ch09/chapter09.md print in backticks (adapted from code/ch08/add_links.py).
Usage: python -X utf8 code/ch09/add_links.py [path]   (default ch09/chapter09.md; idempotent: a second run adds 0)

A note is a line that starts with "[^9". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id),
and each `https://archive.org/details/id` in backticks becomes a link to itself.
Item links only. The notes print leaves (leaf = page + offset, with a different offset for each item); the viewer index
/page/nK of the archive.org viewer is another number, and no K has been proved for these scans, so no page link is made.
The ids are those that the 130 notes print in backticks (found with a regex over the notes; the list was printed and read,
and each id was opened once at https://archive.org/metadata/<id>: all 9 answered with a title; none is a `jstor-*` item).
Not linked on purpose: ledger ids (`9:L-T9-18` and the like), file names, and any id outside the notes (there is none).
The run asserts that every archive-like id in a note is in IDS and that no link is nested.
The file is written with LF line ends (newline="\n"), as the chapter file has them.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch09" / "chapter09.md"
AO = "https://archive.org/details/"
IDS = """b33286206_0001 bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_5 historyofchemist02thomuoft
memoirslifeands00henrgoog memoirsofliterar01lite newviewoforigino00rosc researcheschemic00davy s3id13528460
systemofchemistr03thomuoft""".split()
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
with open(P, encoding="utf-8", newline="") as fh:
    src = fh.read()
assert "\r" not in src, "the chapter file has CR characters"
count = [0]
lines = [do_note(l, count) if l.startswith("[^9") else l for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^9") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^9")]
# every archive-like id in backticks in a note is in IDS (an id outside the table would stay unlinked)
LIKE = re.compile(r"`((?:b\d{7,8}x?(?:_\d{4})?|bim_[a-z0-9_.\-]+|bub_gb_[A-Za-z0-9_\-]+|jstor-\d+|dli\.ernet\.\d+|BIUSante_\w+|histoiredelacad\w+|observationsetm\w+|philosophicaltra\d+roya|s3id\d+|ElementschemicaVol\w+|[A-Za-z]+\d{2}[A-Za-z]{3,}\d*(?:_\d+)?))`")
unknown = sorted({i for l in notes for i in LIKE.findall(l) if i not in IDS and "/" not in i and not i.endswith("md") and not i.endswith("py")})
assert not unknown, unknown
assert not any("jstor-" in i for i in IDS), "a jstor item"
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
