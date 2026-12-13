r"""Break display equations of ch11/chapter11.md that are wider than the text column into lines (adapted from code/ch12/break_wide.py).
Layout only: each replacement inserts a line break (\\), an alignment mark (&) or a closing and reopening \text{...};
no symbol or number changes. Each changed block is asserted equal to its old form after the layout tokens are removed.
SPEC lists the blocks. It is empty until code/ch11/render_check.py lists the equations wider than the column (the list names
the \tag); for each one, add  "tag": (env, [(old, new), ...])  where env is gathered or aligned and each old occurs once in the block.
Usage: python -X utf8 code/ch11/break_wide.py [path]   (default ch11/chapter11.md; idempotent: a block already broken is skipped)
The file is read with CRLF read as LF and written with LF (see add_links.py).
"""
import re, sys, pathlib
NL = r" \\ "
# tag -> (environment, [(old, new), ...])
SPEC = {
    # width in px at the first run of render_check.py with an empty SPEC (column 832): 11.91a 861, 11.310 873, 11.314 1036, 11.361d 924, 11.365 938
    "11.91a": ("gathered", [(r"\qquad\text{(the terms", r" \\ \qquad\text{(the terms")]),   # the \qquad stays: layout_free removes "}\text{" before "\qquad", so a bare \text would not compare equal
    "11.310": ("gathered", [(r"\quad v_{21}=\frac{9549.6}", r" \\ v_{21}=\frac{9549.6}")]),
    "11.314": ("gathered", [(r"\qquad v_N(16)", r" \\ v_N(16)")]),
    "11.361d": ("gathered", [(r"\qquad v_N^2=2", r" \\ v_N^2=2")]),
    "11.365": ("gathered", [(r"\qquad 337.144", r" \\ 337.144")]),
}
def layout_free(t):
    t = re.sub(r"\\(begin|end)\{(gathered|aligned)\}", "", t)
    t = re.sub(r"\s+", "", t)
    for tok in ("\\\\", "&", "}\\text{", "\\qquad", "\\quad"):
        t = t.replace(tok, "")
    return t
def run(P, spec):
    src = open(P, encoding="utf-8", newline="").read().replace("\r\n", "\n")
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
    open(P, "w", encoding="utf-8", newline="\n").write(src)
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
    P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / "ch11" / "chapter11.md"
    run(P, SPEC)
    print("PASS" if SPEC else "PASS (SPEC is empty: no equation listed yet)")
