r"""Break display equations of ch03/chapter03.md that are wider than the text column into lines (adapted from code/ch02/break_wide.py).
Layout only: each replacement inserts a line break (\\), an alignment mark (&) or a closing and reopening \text{...};
no symbol or number changes. Each changed block is asserted equal to its old form after the layout tokens are removed.
SPEC lists the blocks. It is empty until code/ch03/render_check.py lists the equations wider than the column (the list names
the \tag); for each one, add  "tag": (env, [(old, new), ...])  where env is gathered or aligned and each old occurs once in the block.
Usage: python -X utf8 code/ch03/break_wide.py [path]   (default ch03/chapter03.md; idempotent: a block already broken is skipped)
"""
import re, sys, pathlib
NL = r" \\ "
# tag -> (environment, [(old, new), ...])
SPEC = {   # the four blocks of the first render_check run on the ten drafts (column 832 px): 892, 1129, 953, 892 px
 "3.17": ("gathered", [(r",\quad \frac{146}{12}", "," + NL + r"\frac{146}{12}")]),
 "3.26": ("gathered", [(r";\qquad 32 - 15", ";" + NL + "32 - 15"), (r"\text{days} = \text{13", r"\text{days}" + NL + r"= \text{13")]),
 "3.242": ("gathered", [("\\qquad\n1771", NL + "1771")]),
 "3.238": ("gathered", [(",\\qquad\n\\frac{1250}", "," + NL + r"\frac{1250}")]),
}
def layout_free(t):
    t = re.sub(r"\\(begin|end)\{(gathered|aligned)\}", "", t)
    t = re.sub(r"\s+", "", t)
    for tok in ("\\\\", "&", "}\\text{", "\\qquad", "\\quad"):
        t = t.replace(tok, "")
    return t
def run(P, spec):
    src = P.read_text(encoding="utf-8")
    done = [0]
    def fix(m):
        t = m.group(1)
        tg = re.search(r"\\tag\{([^}]*)\}", t)
        key = tg.group(1) if tg else None
        if key not in spec:
            return m.group(0)
        env, reps = spec[key]
        if "\\begin{" + env + "}" in t:
            return m.group(0)          # already broken
        tag = tg.group(0)
        body = t.replace(tag, "").strip()
        old = body
        for a, b in reps:
            assert body.count(a) == 1, (key, a)
            body = body.replace(a, b, 1)
        body = f"\\begin{{{env}}}\n{body}\n\\end{{{env}}}"
        assert layout_free(body) == layout_free(old), (key, "a symbol changed")
        done[0] += 1
        return f"$$\n{body} {tag}\n$$"
    src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
    P.write_text(src, encoding="utf-8")
    blocks = {}
    for b in re.findall(r"\$\$(.+?)\$\$", src, flags=re.S):
        tg = re.search(r"\\tag\{([^}]*)\}", b)
        if tg and tg.group(1) in spec:
            blocks[tg.group(1)] = b
    left = [k for k, (e, r) in spec.items() if k not in blocks or "\\begin{" + e + "}" not in blocks[k]]
    print(f"broken {done[0]}; still unbroken {left}")
    assert not left
    return done[0]
if __name__ == "__main__":
    P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / "ch03" / "chapter03.md"
    run(P, SPEC)
    print("PASS" if SPEC else "PASS (SPEC is empty: no equation listed yet)")
