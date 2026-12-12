r"""Link the archive.org item ids that the notes of ch04/chapter04.md print in backticks (adapted from code/ch03/add_links.py).
Usage: python -X utf8 code/ch04/add_links.py [path]   (default ch04/chapter04.md; idempotent: a second run adds 0)

A note is a line that starts with "[^4". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = the leafNum of /page/leafN.jpg, with a different offset for each item); the viewer
index /page/nK of the archive.org viewer is another number, and no K has been proved for these scans, so no page link is made.
The ids are those that the 132 notes print in backticks (found with a regex over the notes; the list was printed and read);
the run asserts that every archive-like id in a note is in IDS and that no link is nested.
Not linked on purpose: a backticked id outside the notes (one in section 4.8), the URL template with `leaf<N>` in a note, and
`s2id13383430` (not an archive.org item).
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch04" / "chapter04.md"
AO = "https://archive.org/details/"
IDS = """asystemmechanic01wattgoog asystemmechanic03wattgoog courseofexperime00john_0 india.history.resource.111621
india.history.resource.111682 india.history.resource.91575 reportslatejohn01smeagoog treatiseonsteame01fareuoft""".split()
TICKED = re.compile(r"(?<!\[)`(" + "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True)) + r")`(?!\]\()")
def do_note(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    return TICKED.sub(f, line)
src = P.read_text(encoding="utf-8")
count = [0]
lines = [do_note(l, count) if l.startswith("[^4") else l for l in src.split("\n")]
P.write_text("\n".join(lines), encoding="utf-8")
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^4") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^4")]
# every archive-like id in backticks in a note is in IDS (an id outside the table would stay unlinked)
LIKE = re.compile(r"`((?:india\.history\.resource\.\d+|[a-z]+\d{2}[a-z]{3,}goog|[a-z]+\d{2}[a-z]+\d*(?:_\d+)?|jstor-\d+|b\d{7,8}[0-9x]?_\d{4}|bim_[a-z0-9_.\-]+|bub_gb_[A-Za-z0-9_\-]+))`")
SKIP = {"s2id13383430"}
unknown = sorted({i for l in notes for i in LIKE.findall(l) if i not in IDS and i not in SKIP and "." not in i and "/" not in i and not i.endswith("md") and not i.endswith("py")})
assert not unknown, unknown
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
