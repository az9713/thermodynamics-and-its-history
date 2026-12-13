r"""Insert the figures of ch16/FIGURES.md into ch16/chapter16.md, each after the paragraph that starts with its `after` text
(adapted from code/ch15/add_figures.py).
Usage: python -X utf8 code/ch16/add_figures.py [path [FIGURES.md]]   (default path ch16/chapter16.md; idempotent: a figure whose id
is in the file is skipped; numbers are reset each run)
FIGURES.md holds one block per figure:  ### id, then the lines  - section / - after / - lead / - files / - alts / - caption .
`files` and `alts` are lists separated by " ;; ", paths relative to ch16/ (img/NAME.jpg, fig/NAME.svg). `after` must start exactly
one line of the chapter; `section` (16.1 ... 16.6, or head = before "## 16.1") must be the section that line stands in.
The block is put after the whole paragraph (up to the next blank line) that starts with `after`.
Checks: every file exists; every file of ch16/img and every ch16/fig/*.svg is used once; numbers run 1..N.
The file is read with CRLF read as LF and written with LF (see add_links.py).
"""
import html, pathlib, re, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "ch16" / "chapter16.md"
F = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ROOT / "ch16" / "FIGURES.md"
D6 = ROOT / "ch16"    # img/ and fig/ are referenced from the folder of the HTML file, which is ch16/

WORKING = re.compile(r"list of (?:the )?images|image list|\bMANIFEST|\bmanifest|read in this stage|this stage|\bdecisions? (?:D)?\d|decision of|\bframe\b|\bstep\b|\bsteps\b|\bledger\b|\bbrief\b|\brecord\b|"
                     r"\bagent|\.md\b|\.py\b|EVIDENCE|HANDOFF|\bPLAN\b|\bscript\b|\bW[1234]\b|Commons API")

def parse(text):
    figs = []
    for blk in re.split(r"^### ", text.replace("\r\n", "\n"), flags=re.M)[1:]:
        fid, _, rest = blk.partition("\n")
        kv = dict(re.findall(r"^- (\w+): (.*)$", rest, flags=re.M))
        assert set(kv) == {"section", "after", "lead", "files", "alts", "caption"}, (fid, sorted(kv))
        files, alts = kv["files"].split(" ;; "), kv["alts"].split(" ;; ")
        assert len(files) == len(alts), fid
        for part in ("lead", "caption"):   # lesson of the review of chapter 15: no working-file wording in a caption or a lead sentence
            bad = WORKING.search(kv[part] if part == "lead" else kv[part] + " " + " ".join(alts))
            assert not bad, (fid, part, bad.group(0))
        assert '"' not in kv["lead"] and "$" not in kv["lead"], (fid, "a lead sentence holds no straight quote and no mathematics")
        figs.append((fid.strip(), kv["section"], kv["after"], kv["lead"], files, alts, kv["caption"]))
    return figs

def block(fid, files, alts, cap):
    def flex(x):   # flex-grow = width/height, so the images of one row get one height
        if x.endswith(".svg"):
            return ""
        w, h = Image.open(D6 / x).size
        return f' style="flex:{round(w / h, 3)}"'
    imgs = "".join(f'<img src="{x}" alt="{html.escape(a, quote=True)}"{flex(x)}>' for x, a in zip(files, alts))   # one line: numbering needs it
    cap = re.sub(r"\[([^\]]+)\]\((https?://[^ )]+)\)", r'<a href="\2">\1</a>', cap)
    cap = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", cap))
    cap = re.sub(r"`(.+?)`", r"<code>\1</code>", cap)
    cls = "fig" if files[0].endswith(".svg") else "fig gallery"
    return f'<figure id="{fid}" class="{cls}">\n{imgs}\n<figcaption>{cap}</figcaption>\n</figure>'

def section_of(lines, i):
    for j in range(i, -1, -1):
        m = re.match(r"## (16\.\d+)\b", lines[j])
        if m:
            return m.group(1)
    return "head"

def main():
    FIGS = parse(F.read_text(encoding="utf-8"))
    assert len({f[0] for f in FIGS}) == len(FIGS), "duplicate figure id"
    s = P.read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "\r" not in s, "a lone CR character"
    lines = s.split("\n")
    n = 0
    for fid, sec, anchor, lead, files, alts, cap in FIGS:
        if f'id="{fid}"' in s:
            continue
        hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
        assert len(hits) == 1, (fid, len(hits), anchor)
        i = hits[0]
        assert section_of(lines, i) == sec, (fid, sec, section_of(lines, i))
        while i + 1 < len(lines) and lines[i + 1].strip():   # the end of the paragraph
            i += 1
        lines[i + 1:i + 1] = ["", lead, "", block(fid, files, alts, cap)]
        s = "\n".join(lines); n += 1
    order = re.findall(r'<figure id="([^"]+)"', s)
    for k, fid in enumerate(order, 1):   # number by order of appearance; the lead sentence is the line 2 above the block
        s = re.sub(r'(Fig\. 16\.)(\{n\}|\d+)(?=[^\n]*\n\n<figure id="%s")' % re.escape(fid), r'\g<1>%d' % k, s)
        s = re.sub(r'(<figure id="%s"[^\n]*\n[^\n]*\n<figcaption><strong>Fig\. 16\.)(\{n\}|\d+)' % re.escape(fid), r'\g<1>%d' % k, s)
    open(P, "w", encoding="utf-8", newline="\n").write(s)   # LF
    srcs = re.findall(r'<img src="([^"]+)"', s)
    assert "Fig. 16.{n}" not in s, "unnumbered figure"
    assert len(order) == len(set(order)) == len(FIGS), "figure ids"
    assert all((D6 / x).exists() for x in srcs), [x for x in srcs if not (D6 / x).exists()]
    assert not any("doubt" in x for x in srcs), "doubt file used"
    assert len(srcs) == len(set(srcs)), "a file used twice"
    imgs = sorted("img/" + p.name for p in (D6 / "img").iterdir() if p.is_file() and p.suffix.lower() in (".jpg", ".png", ".gif"))
    figs = sorted("fig/" + p.name for p in (D6 / "fig").glob("*.svg"))
    unused = sorted(set(imgs + figs) - set(srcs))
    assert unused == [], unused
    nums = [int(x) for x in re.findall(r"<figcaption><strong>Fig\. 16\.(\d+)\.", s)]
    assert nums == list(range(1, len(order) + 1)), nums
    print(f"inserted {n}; figures {len(order)}; drawn {sum(x.startswith('fig/') for x in srcs)}; photographs and scans {sum(x.startswith('img/') for x in srcs)} of {len(imgs)}")
    print("PASS")

if __name__ == "__main__":
    main()
