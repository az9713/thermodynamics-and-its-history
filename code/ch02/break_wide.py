r"""Break display equations of ch02/chapter02.md that are wider than the text column into lines (adapted from code/ch01/break_wide.py).
Layout only: each replacement inserts a line break (\\), an alignment mark (&) or a closing and reopening \text{...};
no symbol or number changes. The five blocks are the overflow list of code/ch02/render_check.py (column 832 px):
(2.26) 869 px, (2.142) 926 px, (2.148) 1016 px, (2.225) 833 px, (2.235) 845 px.
Each changed block is asserted equal to its old form after the layout tokens are removed.
Usage: python -X utf8 code/ch02/break_wide.py   (idempotent: a block already broken is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch02" / "chapter02.md"
src = P.read_text(encoding="utf-8")
NL = r" \\ "
# tag -> (environment, [(old, new), ...])
SPEC = {
 "2.26": ("gathered", [(r"; \qquad t = 4", ";" + NL + "t = 4"), (r"; \qquad 6 \text", ";" + NL + r"6 \text")]),
 "2.142": ("gathered", [(r";\qquad z\!\left(\tfrac{V_0}{3}", ";" + NL + r"z\!\left(\tfrac{V_0}{3}"), (r",\quad 64 - 16", "," + NL + "64 - 16")]),
 "2.148": ("aligned", [(r"t = \int", r"t &= \int"), (r" = \frac{V_0}{32\sqrt2\,a_M}\int", NL + r"&= \frac{V_0}{32\sqrt2\,a_M}\int"),
                       (r" = \frac{V_0}{32\sqrt2\,a_M}\cdot", NL + r"&= \frac{V_0}{32\sqrt2\,a_M}\cdot")]),
 "2.225": ("gathered", [(r", air passed through the water, is withdrawn", r", air passed through the water,}" + NL + r"\text{is withdrawn")]),
 "2.235": ("gathered", [(r"; \quad 73.45 \times 17.25", ";" + NL + r"73.45 \times 17.25")]),
}
def layout_free(t):
    t = re.sub(r"\\(begin|end)\{(gathered|aligned)\}", "", t)
    t = re.sub(r"\s+", "", t)
    for tok in ("\\\\", "&", "}\\text{", "\\qquad", "\\quad"):
        t = t.replace(tok, "")
    return t
done = 0
def fix(m):
    global done
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = tg.group(1) if tg else None
    if key not in SPEC:
        return m.group(0)
    env, reps = SPEC[key]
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
    done += 1
    return f"$$\n{body} {tag}\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_text(src, encoding="utf-8")
blocks = {}
for b in re.findall(r"\$\$(.+?)\$\$", src, flags=re.S):
    tg = re.search(r"\\tag\{([^}]*)\}", b)
    if tg and tg.group(1) in SPEC:
        blocks[tg.group(1)] = b
left = [k for k, (e, r) in SPEC.items() if "\\begin{" + e + "}" not in blocks[k]]
print(f"broken {done}; still unbroken {left}")
assert not left and len(blocks) == len(SPEC)
print("PASS")
