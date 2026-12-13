r"""Break display equations of ch14/chapter14.md that are wider than the text column into lines (adapted from code/ch13/break_wide.py).
Layout only: each replacement inserts a line break (\\), an alignment mark (&) or a closing and reopening \text{...};
no symbol or number changes. Each changed block is asserted equal to its old form after the layout tokens are removed.
SPEC lists the blocks. It is empty until code/ch14/render_check.py lists the equations wider than the column (the list names
the \tag); for each one, add  "tag": (env, [(old, new), ...])  where env is gathered or aligned and each old occurs once in the block.
Usage: python -X utf8 code/ch14/break_wide.py [path]   (default ch14/chapter14.md; idempotent: a block already broken is skipped)
The file is read with CRLF read as LF and written with LF (see add_links.py).
"""
import re, sys, pathlib
NL = r" \\ "
# tag -> (environment, [(old, new), ...])
SPEC = {
    # width in px at the first run of render_check.py with an empty SPEC (column 832); a size switch (\small = 0.85, \scriptsize = 0.7) is used
    # only where a line break is not possible (inside \sqrt{...}, or a table of 7 or 8 columns)
    "14.31": ("gathered", [(r",\qquad 0{,}392", r", \\ 0{,}392")]),                                  # 989
    "14.33": ("gathered", [(r"\qquad \frac{1}{0{,}00375}", r"\\ \frac{1}{0{,}00375}")]),             # 878
    "14.35": ("gathered", [(r")=(6,", r") \\ \qquad =(6,")]),                                      # 1083
    "14.36": ("gathered", [(r"\qquad 12\ \text{Apr}\to13", r"\\ 12\ \text{Apr}\to13")]),             # 847
    "14.37": ("gathered", [(r"\qquad \frac{0{,}367}{760}", r"\\ \frac{0{,}367}{760}")]),             # 907
    "14.38": ("gathered", [(r"}\quad\text{25 November", r"} \\ \text{25 November"),
                           (r"}\quad\text{13 December", r"} \\ \text{13 December")]),                # 1199
    "14.101": ("gathered", [(r"\qquad \frac{19{,}5396\times224{,}17}", r"\\ \frac{19{,}5396\times224{,}17}")]),  # 914
    "14.87": ("gathered", [(r"\qquad \frac{13{,}59593}{13{,}588597}", r"\\ \frac{13{,}59593}{13{,}588597}")]),   # 876
    "14.107": ("gathered", [(r"\begin{array}{c|ccc|ccc}", r"\scriptsize\begin{array}{c|ccc|ccc}")]),  # 1074
    "14.109": ("gathered", [(r";\qquad 0{,}00375\times292", r"; \\ 0{,}00375\times292")]),           # 948
    "14.111": ("gathered", [(r"\end{array},\quad \text{largest", r"\end{array}, \\ \text{largest")]),  # 1245
    "14.116": ("gathered", [(r"\qquad 2c\cdot100^2", r"\\ 2c\cdot100^2")]),                          # 933
    "14.224": ("gathered", [(r"\begin{array}{l|ccccccc}", r"\scriptsize\begin{array}{l|ccccccc}")]),   # 999
    "14.490": ("gathered", [(r"V=\sqrt{\frac{g\varpi}{b}", r"\small V=\sqrt{\frac{g\varpi}{b}")]),   # 920
    "14.504": ("gathered", [(r";\quad E=\frac", r"; \\ E=\frac")]),                                  # 1019
}
def layout_free(t):
    t = re.sub(r"\\(scriptsize|small)(?![A-Za-z])", "", t)      # size switch, before the blanks go
    t = re.sub(r"\\(begin|end)\{(gathered|aligned)\}", "", t)
    t = re.sub(r"\s+", "", t)
    for tok in ("\\\\", "&", "\\qquad", "\\quad", "}\\text{"):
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
    # MathJax has no \multicolumn: it draws the macro name in red. The header cells move to the middle column of each group; the words stay.
    mc_old = r"&\multicolumn{3}{c|}{\text{crystal}}&\multicolumn{3}{c}{\text{glass no. 5}}"
    mc_new = r"&&{\text{crystal}}&&&{\text{glass no. 5}}&"
    assert src.count(mc_old) <= 1 and re.sub(r"\\multicolumn\{3\}\{c\|?\}|&", "", mc_old) == mc_new.replace("&", "")
    src = src.replace(mc_old, mc_new)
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
    P = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[2] / "ch14" / "chapter14.md"
    run(P, SPEC)
    print("PASS" if SPEC else "PASS (SPEC is empty: no equation listed yet)")
