"""Build ch25/chapter25.html (dark, MathJax) from ch25/chapter25.md.
Usage: python code/ch25/build_html.py
Math in $$...$$ and $...$ is protected from Markdown, then emitted as \\[...\\] and \\(...\\).
"""
import html, re, pathlib
import markdown

ROOT = pathlib.Path(__file__).resolve().parents[2]


def build(src, title="Chapter 25. Mendeleev: the periodic law"):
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
    # A display equation alone in a paragraph: drop the <p> wrapper.
    body = re.sub(r"<p>\s*(\\\[.*?\\\])\s*</p>", r"\1", body, flags=re.S)

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><title>{html.escape(title)}</title>
<style>
body{{background:#0f172a;color:#e2e8f0;font:17px/1.65 Georgia,'Times New Roman',serif;max-width:52rem;margin:2rem auto;padding:0 1.2rem}}
h1,h2,h3{{font-family:system-ui,sans-serif;color:#fb923c;line-height:1.25}} h2{{border-top:1px solid #334155;padding-top:1.2rem;margin-top:2.5rem}}
h3{{color:#2dd4bf}} a{{color:#2dd4bf}} p,li{{color:#cbd5e1}}
table{{border-collapse:collapse;margin:1rem 0;font-size:.9em;display:block;overflow-x:auto}} th,td{{border:1px solid #334155;padding:.35rem .55rem;vertical-align:top}} th{{background:#1e293b}}
blockquote{{background:#1e293b;border-left:3px solid #fb923c;margin:1rem 0;padding:.5rem 1rem}}
.footnote{{font-size:.88em;color:#94a3b8;border-top:1px solid #334155;margin-top:3rem}} code{{color:#fbbf24}}
mjx-container[display="true"]{{min-width:0!important;max-width:100%;overflow-x:auto;overflow-y:hidden}}
@media(max-width:600px){{mjx-container[display="true"]{{font-size:85%!important}}mjx-container:not([display]){{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:middle}}}}
figure{{margin:1.8rem 0;text-align:center}} figure img{{max-width:100%;height:auto;border-radius:4px}} figure.gallery{{display:flex;flex-wrap:wrap;max-width:100%;justify-content:center;align-items:flex-end;gap:.6rem}} figure.gallery a{{display:block;flex:1 1 0;min-width:0}} figure.gallery a img{{width:100%;max-width:480px}} figure.gallery img{{width:0;min-width:0;height:auto;max-height:420px;object-fit:contain}} figure.gallery img:only-of-type{{max-width:480px}} figure.gallery figcaption{{flex-basis:100%}}
figcaption{{font-size:.88em;color:#94a3b8;text-align:left;margin-top:.5rem;line-height:1.5}}
</style>
<script>window.MathJax={{tex:{{inlineMath:[['\\\\(','\\\\)']],displayMath:[['\\\\[','\\\\]']],tags:'none'}},svg:{{fontCache:'global'}}}};</script>
<script defer src="../vendor/mathjax-3.2.2-tex-mml-svg.js"></script>
</head><body>
{body}
</body></html>
"""
    assert not re.search(r"MATHX\d+X", page), "unrestored math"
    return page


def main():
    chapter = ROOT / "ch25" / "chapter25.md"
    out = chapter.with_suffix(".html")
    page = build(chapter.read_text(encoding="utf-8"))
    out.write_text(page, encoding="utf-8", newline="\n")
    print(f"wrote {out} ({len(page.encode('utf-8'))} bytes) PASS")


if __name__ == "__main__":
    main()
