r"""Break display equations of ch08/chapter08.md that are wider than the text column into lines (adapted from code/ch03/break_wide.py).
Layout only: each replacement inserts a line break (\\), an alignment mark (&) or a closing and reopening \text{...};
no symbol or number changes. Each changed block is asserted equal to its old form after the layout tokens are removed.
SPEC lists the blocks. It is empty until code/ch08/render_check.py lists the equations wider than the column (the list names
the \tag); for each one, add  "tag": (env, [(old, new), ...])  where env is gathered or aligned and each old occurs once in the block.
Usage: python -X utf8 code/ch08/break_wide.py [path]   (default ch08/chapter08.md; idempotent: a block already broken is skipped)
"""
import re, sys, pathlib
NL = r" \\ "
# tag -> (environment, [(old, new), ...])
SPEC = {   # the three blocks of the first render_check run (column 832 px): 857, 931 and 891 px
 "8.101": ("gathered", [(r"\text{lb-degrees}, \qquad \frac{Q}", r"\text{lb-degrees}," + NL + r"\frac{Q}")]),
 "8.140": ("gathered", [(r"\text{divisions}, \qquad \frac{\Delta m}{W}", r"\text{divisions}," + NL + r"\frac{\Delta m}{W}")]),
 "8.261": ("gathered", [("\\text{min},\\qquad\n\\tau_2", "\\text{min}," + NL + "\\tau_2"), ("\\text{min},\\qquad\nr =", "\\text{min}," + NL + "r =")]),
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
    P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / "ch08" / "chapter08.md"
    run(P, SPEC)
    print("PASS" if SPEC else "PASS (SPEC is empty: no equation listed yet)")
