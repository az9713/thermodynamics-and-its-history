r"""Break display equations of ch01/chapter01.md that are wider than the text column into lines (adapted from code/ch17).
Layout only: each replacement inserts a line break (\\, &, \quad) or moves a separator to a new line, or (1.141) moves
the middle column of a row under the first; no symbol or number changes.
Usage: python code/ch01/break_wide.py   (idempotent: a block already broken is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch01" / "chapter01.md"
src = P.read_text(encoding="utf-8")
NL = r" \\ "
# tag -> (env or None, [(old, new), ...]); env None: the block is already aligned, only breaks are added
SPEC = {
 "1.1": ("gathered", [(r";\qquad ", ";" + NL)] * 3),
 "1.10": ("gathered", [(r",\qquad ", "," + NL)] * 2),
 "1.11": ("gathered", [(r",\quad ", "," + NL)] * 2),
 "1.15": ("gathered", [(r":}\quad ", ":}" + NL)]),
 "1.34": ("gathered", [(r",\qquad ", "," + NL)]),
 "1.45": ("gathered", [(r"; \quad ", ";" + NL)] * 3),
 "1.50": ("gathered", [(r", \qquad ", "," + NL)] * 2),
 "1.52": ("gathered", [(r"; \qquad ", ";" + NL)]),
 "1.54": ("gathered", [(r", \qquad ", "," + NL)] * 2),
 "1.74": ("gathered", [(r"; \qquad ", ";" + NL)]),
 "1.77": ("gathered", [(r"; \qquad ", ";" + NL)]),
 "1.83": ("gathered", [(r";\ \text{in general", ";" + NL + r"\text{in general")]),
 "1.103": ("gathered", [(r" is the sealed vessel weighed", "}" + NL + r"\text{is the sealed vessel weighed")]),
 "1.125": ("gathered", [(r" \ \Longrightarrow\ (x + 11)^2", NL + r"\Longrightarrow\ (x + 11)^2")]),
 "1.140": ("gathered", [(r"; \quad \text{under (H)", ";" + NL + r"\text{under (H)"), (r"; \qquad n_w = 50", ";" + NL + "n_w = 50")]),
 "1.72": (None, [(r";\ \ \epsilon \text{ from }", ";\\\\\n&\\epsilon \\text{ from }"), (r", \text{ and from } -13.79", ",\\\\\n&\\quad\\text{and from } -13.79")]),
 "1.76": (None, [(r";\ \text{with } V_0 = 1 ", ";\\\\\n&\\quad\\text{with } V_0 = 1 "), (r";\ \text{with } V_0 = 24 ", ";\\\\\n&\\quad\\text{with } V_0 = 24 ")]),
 "1.100": (None, [(r"III): } \gamma", "III): }\\\\\n&\\quad\\gamma"), (r"open): } \gamma \text{ from } \tfrac{3}{1285}", "open): }\\\\\n&\\quad\\gamma \\text{ from } \\tfrac{3}{1285}"),
                  (r"; \qquad \text{coral", ";\\\\\n&\\text{coral")]),
 "1.141": ("array", [(r" \ (\text{or } +1.36", "\\\\\n\\qquad\\qquad (\\text{or } +1.36")]),
 r'\text{BC} = \text{"The Mercurial Standard"}': ("gathered", [(r",\quad ", "," + NL)] * 2),   # untagged block (Power's names)
}
done = 0
def fix(m):
    global done
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = tg.group(1) if tg else next((k for k in SPEC if not k[0].isdigit() and k in t), None)
    if key not in SPEC:
        return m.group(0)
    env, reps = SPEC[key]
    if (reps and reps[0][0] not in t) or (env == "array" and "{array}{ll}" in t):
        return m.group(0)          # already broken
    tag = tg.group(0) if tg else ""
    body = t.replace(tag, "").strip() if tag else t.strip()
    if env == "array":             # row "A & B & C" -> "A & C \\ \qquad B &": the long middle cell goes under the first
        rows = body.split("\n")[1:-1]
        out = []
        for r in rows:
            a, b, c = [x.strip() for x in r.rstrip("\\").rstrip().split(" & ")]
            b = b.replace(r";\ ", ";\\\\\n\\qquad ")      # a long cell goes on to a further row at its ';'
            out.append(f"{a} & {c}\\\\\n\\qquad {b} & \\\\")
        out[-1] = out[-1][:-2].rstrip()
        body = "\\begin{array}{ll}\n" + "\n".join(out) + "\n\\end{array}"
    for old, new in reps:
        assert old in body, (key, old)
        body = body.replace(old, new, 1)
    if env in ("gathered",):
        body = f"\\begin{{{env}}}\n{body}\n\\end{{{env}}}"
    done += 1
    return f"$$\n{body} {tag}".rstrip() + "\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_text(src, encoding="utf-8")
blocks = {}
for b in re.findall(r"\$\$(.+?)\$\$", src, flags=re.S):
    tg = re.search(r"\\tag\{([^}]*)\}", b)
    k = tg.group(1) if tg else next((k for k in SPEC if not k[0].isdigit() and k in b), None)
    if k in SPEC:
        blocks[k] = b
left = [k for k, (e, r) in SPEC.items() if (r and r[0][0] in blocks[k]) or (e == "array" and "{array}{lll}" in blocks[k])]
print(f"broken {done}; still unbroken {left}")
assert not left
print("PASS")
