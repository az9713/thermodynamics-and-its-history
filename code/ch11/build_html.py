"""Build ch11/chapter11.html (dark, MathJax) from ch11/chapter11.md (copied from code/ch11/build_html.py).
Usage: python -X utf8 code/ch11/build_html.py [input.md [output.html]]     (default: ch11/chapter11.md -> ch11/chapter11.html)
Math in $$...$$ and $...$ is protected from Markdown, then emitted as \\[...\\] and \\(...\\).
The HTML page loads ../vendor/mathjax-3.2.2-tex-mml-svg.js, images as img/NAME and fig/NAME (paths relative to the HTML file).
Differences from the ch11 builder: the title; a figure with one landscape image (ratio above 1.1) is read at the full column (no
such image in ch11); a figure with one page of print (the Annales, the Principia, the Journal de physique) is read at 560 px; a figure
with two or more page scans (the title leaf and a page of the Principia; the title leaf and a page of tome 23) gets the class "scans"
(rows of pages up to 620 px high, so that the page heads can be read).
"""
import html, re, sys, pathlib
import markdown

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch11" / "chapter11.md"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else SRC.with_suffix(".html")
src = open(SRC, encoding="utf-8", newline="").read().replace("\r\n", "\n")

store = []
def keep(tex, display):
    store.append((tex, display))
    return f"MATHX{len(store)-1}X"

# ponytail: regex math protection; a literal $ in prose must be written \$ .
src = src.replace(r"\$", "DOLLARX")
src = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(m.group(1), True), src, flags=re.S)
src = re.sub(r"(?<![\\$])\$([^\n$]+?)\$", lambda m: keep(m.group(1), False), src)
src = re.sub(r"<!--.*?-->", "", src, flags=re.S)

body = markdown.markdown(src, extensions=["footnotes", "tables", "toc", "attr_list"],
                         extension_configs={"toc": {"toc_depth": "2-2"}})
def put(m):
    tex, disp = store[int(m.group(1))]
    t = html.escape(tex.strip(), quote=False)
    return f"\\[{t}\\]" if disp else f"\\({t}\\)"
body = re.sub(r"MATHX(\d+)X", put, body).replace("DOLLARX", "$")
# A figure with one landscape image (flex ratio above 1.1) gets the class "wide". A figure with one page of print is read at 560 px.
PAGE = r"img/(?:annales-|principia-|journal-physique-|newton-)"
def widen(m):
    fig = m.group(0)
    ratios = re.findall(r'<img [^>]*style="flex:([\d.]+)"', fig)
    srcs = re.findall(r'<img src="([^"]+)"', fig)
    if len(ratios) == 1 and float(ratios[0]) > 1.1:
        fig = fig.replace("<img ", '<img class="wide" ', 1)
    elif len(ratios) == 1 and re.match(PAGE, srcs[0]):
        fig = fig.replace("<img ", '<img class="scan" ', 1)   # a page of print is read at 560 px, not at the 320 px of a portrait
    elif len(srcs) >= 2 and all(re.match(PAGE, x) for x in srcs):
        fig = fig.replace('class="fig gallery"', 'class="fig gallery scans"', 1)
    return fig
body = re.sub(r'<figure id="[^"]+" class="fig gallery">.*?</figure>', widen, body, flags=re.S)
# A display equation alone in a paragraph: drop the <p> wrapper.
body = re.sub(r"<p>\s*(\\\[.*?\\\])\s*</p>", r"\1", body, flags=re.S)

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><title>Chapter 11. Sound and the two specific heats of a gas</title>
<style>
body{{background:#0f172a;color:#e2e8f0;font:17px/1.65 Georgia,'Times New Roman',serif;max-width:52rem;margin:2rem auto;padding:0 1.2rem}}
h1,h2,h3{{font-family:system-ui,sans-serif;color:#fb923c;line-height:1.25}} h2{{border-top:1px solid #334155;padding-top:1.2rem;margin-top:2.5rem}}
h3{{color:#2dd4bf}} a{{color:#2dd4bf}} p,li{{color:#cbd5e1}}
table{{border-collapse:collapse;margin:1rem 0;font-size:.9em;display:block;overflow-x:auto}} th,td{{border:1px solid #334155;padding:.35rem .55rem;vertical-align:top}} th{{background:#1e293b}}
blockquote{{background:#1e293b;border-left:3px solid #fb923c;margin:1rem 0;padding:.5rem 1rem}}
.footnote{{font-size:.88em;color:#94a3b8;border-top:1px solid #334155;margin-top:3rem}} code{{color:#fbbf24}}
figure{{margin:1.8rem 0;text-align:center}} figure img{{max-width:100%;height:auto;border-radius:4px}} figure.gallery{{display:flex;flex-wrap:wrap;max-width:100%;justify-content:center;align-items:flex-end;gap:.6rem}} figure.gallery img{{width:0;min-width:0;height:auto;max-height:420px;object-fit:contain}} figure.gallery img:only-of-type{{max-width:320px}} figure.gallery img.wide:only-of-type{{width:100%;max-width:100%;max-height:none;flex:none}} figure.gallery img.scan:only-of-type{{width:100%;max-width:560px;max-height:none;flex:none}} figure.gallery.scans img{{max-height:620px}} figure.gallery figcaption{{flex-basis:100%}}
figcaption{{font-size:.88em;color:#94a3b8;text-align:left;margin-top:.5rem;line-height:1.5}}
</style>
<link rel="stylesheet" href="../reader/mobile.css">
<script defer src="../reader/mobile.js"></script>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']],tags:'none'}},svg:{{fontCache:'global'}}}};</script>
<script defer src="../vendor/mathjax-3.2.2-tex-mml-svg.js"></script>
</head><body>
{body}
</body></html>
"""
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
left = len(re.findall(r"MATHX\d+X", page))
assert left == 0, "unrestored math"
print(f"wrote {OUT} ({len(page)} bytes, {len(store)} math items) PASS")
