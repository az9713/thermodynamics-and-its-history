r"""Link the archive.org item ids that ch16/chapter16.md prints in backticks (adapted from code/ch15/add_links.py).
Usage: python -X utf8 code/ch16/add_links.py [path]   (default ch16/chapter16.md; idempotent: a second run adds 0)

In a note (a line that starts with "[^16") or in the body, each `id` of the table IDS below becomes [`id`](https://archive.org/details/id).
Item links only. The notes print leaves (leaf = page + an offset that differs from item to item); the page index of the
archive.org viewer is another number, and no mapping has been proved for all of these scans, so no page link is made.
The chapter prints 10 archive ids in backticks (found with a regex over the whole file: the set of backticked strings of the notes and of
the body was printed and read). Each id was opened once at https://archive.org/metadata/<id> in this stage and answered with a title:
  collectedpapersi00thomuoft                      Collected papers in physics and engineering (James Thomson)
  lifelettersofjam00shaiuoft                      Life and letters of James David Forbes
  lifeofwilliamtho01thomuoft                      The life of William Thomson, Baron Kelvin of Largs (Thompson, 1910)
  londonedinburg3371850lond                       London, Edinburgh and Dublin Philosophical Magazine (vol. 37, 1850)
  londonedinburghp33lond                          London and Edinburgh Philosophical Magazine (vol. 33, 1848)
  mathematicalphys01kelv                          Mathematical and physical papers (Thomson, vol. 1, 1882)
  mathematicalpro03englgoog                       Proceedings of the Cambridge Philosophical Society (Google scan)
  per_proceedings-...1848-1849_2_33               Proceedings of the Royal Society of Edinburgh 1848-1849, vol. 2 issue 33
  per_proceedings-...1850_2_36                    Proceedings of the Royal Society of Edinburgh 1850, vol. 2 issue 36
  transactionsofro16roy                           Transactions of the Royal Society of Edinburgh (vol. 16)
None of the ten carries a licence URL or a rights field in its metadata. The links are links to the item pages: no file of these items is
copied into this book, and no page of them is an image of it. None is a `jstor-*` item.
Not linked on purpose: ledger ids (`16:L-...`, `16:A16-...`, `13:L-...`, `T-V..` and the like), the paths of saved files (`code/...`, `table2.csv`),
and the text `sim_cambridge-and-dublin-mathematical-journal_...1850_5`, which is a cut id with three dots and no item that this book opened.
The run asserts that the backticked strings that look like archive ids are all in IDS, that every id of IDS is used, and that no link is
nested. The file is written with LF line ends (newline="\n").
"""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch16" / "chapter16.md"
AO = "https://archive.org/details/"
IDS = """collectedpapersi00thomuoft lifelettersofjam00shaiuoft lifeofwilliamtho01thomuoft londonedinburg3371850lond londonedinburghp33lond
mathematicalphys01kelv mathematicalpro03englgoog
per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-socie_1848-1849_2_33
per_proceedings-of-the-royal-society-of-edinburgh_proceedings-of-the-royal-society-of_1850_2_36
transactionsofro16roy""".split()
alt = "|".join(re.escape(i) for i in sorted(IDS, key=len, reverse=True))
TICKED = re.compile(r"(?<!\[)`(" + alt + r")`(?!\]\()")
def do_line(line, count):
    def f(m):
        count[0] += 1
        return f"[`{m.group(1)}`]({AO}{m.group(1)})"
    return TICKED.sub(f, line)
with open(P, encoding="utf-8", newline="") as fh:
    src = fh.read()
# The working copy can have CRLF line ends (git autocrlf=true on this machine; the blob in git has LF). Read them as LF.
src = src.replace("\r\n", "\n")
assert "\r" not in src, "the chapter file has a lone CR character"
count = [0]
lines = [do_line(l, count) for l in src.split("\n")]
with open(P, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines))
c2 = [0]
assert [do_line(l, c2) for l in lines] == lines and c2[0] == 0, "not idempotent"
notes = [l for l in lines if l.startswith("[^16")]
LIKE = re.compile(r"(?<!\[)`([^`]+)`(?!\]\()")
loose = sorted({m for l in lines for m in LIKE.findall(l)})
archive_like = [m for m in loose if re.fullmatch(r"[A-Za-z0-9_\-]{11,}", m) and not m.startswith("code/")
                and not re.match(r"\d+:", m) and not re.match(r"T-V\d+", m)]
assert not archive_like, archive_like
urls = re.findall(r"\]\(https://archive\.org/details/([^)/]+)\)", "\n".join(lines))
assert all(u in IDS for u in urls), [u for u in urls if u not in IDS]
assert set(urls) == set(IDS), sorted(set(IDS) - set(urls))
assert not any("jstor" in i for i in IDS), "a jstor item"
assert not re.search(r"\[[^\]]*\[[^\]]*\]\(", "\n".join(lines)), "nested link"
inbody = [l for l in lines if not l.startswith("[^16") and "archive.org/details/" in l]
print(f"links added {count[0]}; item links in the chapter {len(urls)} (in notes {sum(len(re.findall('archive.org/details/', l)) for l in notes)}, in the body {sum(len(re.findall('archive.org/details/', l)) for l in inbody)}); notes {len(notes)}; ids in the table {len(IDS)}")
print("PASS")
