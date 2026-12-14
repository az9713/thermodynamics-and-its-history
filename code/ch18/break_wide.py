r"""Break display equations that are wider than the text column into lines (gathered/aligned).
Layout only: each replacement only inserts line breaks (\\, &) or moves a separator; no symbol or number changes.
Usage: python code/ch18/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch18" / "chapter18.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# key (tag or unique substring) -> (env, [(old, new), ...])
SPEC = {
 "18.241": ("gathered", [(r";\quad ", ";" + NL)] * 4),
 "18.246": ("gathered", [(r":\quad\frac{H_1-H_2}", ":" + NL + r"\frac{H_1-H_2}"), (r"=0,\quad \frac{H_1}{\tau_1}", "=0," + NL + r"\frac{H_1}{\tau_1}")]),
 "18.301": ("gathered", [(r";\quad \text{1 May}\to\text{15 Jun 1854}", ";" + NL + r"\text{1 May}\to\text{15 Jun 1854}")]),
 "18.302": ("gathered", [(r"\theta_2:\ \frac{", r"\theta_2:" + NL + r"\frac{"), (r",\ \text{the same", "," + NL + r"\text{the same")]),
 "18.304": ("gathered", [(r";\qquad \frac{h_{\text{out}}}", ";" + NL + r"\frac{h_{\text{out}}}")]),
 "18.312": ("gathered", [(r":\quad 7315.44", ":" + NL + "7315.44")]),
 "18.374": ("gathered", [(r";\qquad \text{value of the passage", ";" + NL + r"\text{value of the passage")]),
 "18.392": ("gathered", [(r",\qquad N=\frac{100}", "," + NL + r"N=\frac{100}")]),
}
done = 0
def fix(m):
    global done
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = next((k for k in SPEC if (tg and tg.group(1) == k) or (not k[0].isdigit() and k in t)), None)
    if key is None or r"\begin{gathered}" in t or r"\begin{aligned}" in t:
        return m.group(0)
    env, reps = SPEC[key]
    tag = tg.group(0) if tg else ""
    body = t.replace(tag, "").strip() if tag else t.strip()
    for old, new in reps:
        assert old in body, (key, old)
        body = body.replace(old, new, 1)
    done += 1
    return f"$$\n\\begin{{{env}}}\n{body}\n\\end{{{env}}}" + (f"\n{tag}" if tag else "") + "\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_bytes(src.encode("utf-8"))
print(f"wrapped {done} of {len(SPEC)}")
