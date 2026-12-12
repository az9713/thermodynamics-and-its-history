r"""Link the archive.org item ids that the notes of ch03/chapter03.md print in backticks (adapted from code/ch02/add_links.py).
Usage: python -X utf8 code/ch03/add_links.py [path]   (default ch03/chapter03.md; idempotent: a second run adds 0)

A note is a line that starts with "[^3". In it, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = the leafNum of /page/leafN.jpg); the viewer index /page/nK of the archive.org
viewer is another number (K = position among the leaves that scandata.xml marks), and no K has been proved for the scans of
chapter 3 as ch02 did for its own. A page link without that proof can open the wrong page, so none is made.
The ids are those that the ten episode drafts print in backticks (found with a regex over ep31.md to ep310.md);
the run asserts that every such id is in IDS and that the notes keep no id unlinked.
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch03" / "chapter03.md"
AO = "https://archive.org/details/"
IDS = """05397553.5833.emory.edu asystemmechanic01wattgoog b21517988_0001 b22014366_0003 b30353816 b30414313_0001 b30523680_0001 b3053219x_0001
bim_eighteenth-century_an-enquiry-into-the-gene_1770 bim_eighteenth-century_essays-medical-and-philo_martine-george-md-o_1740
bub_gb_VP5xrx373N4C commentariiacade14impe dlibra.bibliotekaelblaska.pl.010547-34_300.211284067 essayschieflyon00irvigoog
essaysobservatio00phil essaysobservatio02roya histoiredelacad02laca histoiredelacad03laca india.history.resource.111621
jstor-102813 jstor-103619 jstor-103730 jstor-103744 jstor-103751 jstor-103770 jstor-104909 jstor-106495 jstor-106496
novicommentariac01impe scientificpaper00cavegoog transactionsofro05murr transactionsofro07murr""".split()
TICKED = re.compile(r"(?<!\[)`(" + "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True)) + r")`(?!\]\()")
def do_note(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    return TICKED.sub(f, line)
src = P.read_text(encoding="utf-8")
count = [0]
lines = [do_note(l, count) if l.startswith("[^3") else l for l in src.split("\n")]
P.write_text("\n".join(lines), encoding="utf-8")
c2 = [0]
assert [do_note(l, c2) if l.startswith("[^3") else l for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^3")]
# every archive-like id in backticks in a note is in IDS (an id outside the table would stay unlinked)
LIKE = re.compile(r"`((?:jstor-\d+|b\d{7,8}[0-9x]?_\d{4}|bim_[a-z0-9_.\-]+|bub_gb_[A-Za-z0-9_\-]+|histoiredelacad\d+laca|transactionsofro\d+murr|[a-z]+\d{2}[a-z]{3,}goog))`")
unknown = sorted({i for l in notes for i in LIKE.findall(l) if i not in IDS})
assert not unknown, unknown
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(notes))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(notes)), "nested link"
print(f"links added {count[0]}; item links in notes {len(urls)}; notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
