r"""Break display equations that are wider than the text column into lines (gathered/aligned).
Layout only: each replacement only inserts line breaks (\\, &) or moves a separator; no symbol or number changes.
Usage: python code/ch17/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch17" / "chapter17.md"
src = P.read_text(encoding="utf-8")
Q = r"\qquad\text{["
NL = r" \\ "
# key (tag or unique substring) -> (env, [(old, new), ...])
SPEC = {
 r"\oint J\,\delta Q = \iint\left\{": ("aligned", [(r"\oint J\,\delta Q = ", r"\oint J\,\delta Q &= "), ("dT\\,dv\n= \\iint R", "dT\\,dv \\\\\n&= \\iint R")]),
 "17.8":  ("gathered", [(r"\qquad\Longrightarrow\qquad", NL + r"\Longrightarrow\quad ")]),
 "17.10": ("gathered", [(r"\qquad\Longrightarrow\qquad", NL + r"\Longrightarrow\quad ")]),
 "17.11": ("gathered", [(r"\qquad\Longrightarrow\qquad", NL + r"\Longrightarrow\quad ")]),
 "17.12": ("aligned", [(r"J\,h = c_{\rm r} + p", r"J\,h &= c_{\rm r} + p"), (r" = c_{\rm r}\Big\{", NL + r"&= c_{\rm r}\Big\{")]),
 r"L_1 - L_0 + K_L(\tau_1-\tau_0)": ("aligned", [(r"K_S = P_1", r"K_S &= P_1"), (r" + \int_{v_0}^{v_1}", NL + r"&\quad + \int_{v_0}^{v_1}")]),
 r"\frac{\delta m}{m} = -\frac{\mathfrak k\tau}{L}\left(N": ("gathered", [(";\\qquad\n", ";" + NL + "\n"), (";\\qquad\n", ";" + NL + "\n")]),
 "17.14": ("gathered", [(",\\qquad\n", "," + NL + "\n"), (",\\qquad\n", "," + NL + "\n")]),
 "17.16": ("gathered", [(r";\quad ", ";" + NL), (r";\quad ", ";" + NL)]),
 "17.19": ("gathered", [(r",\qquad ", "," + NL), (r",\qquad ", "," + NL)]),
 "17.40": ("aligned", [(r"\text{Carnot's assumption} \;=\;", r"\text{Carnot's assumption} &\;=\;"), (r" \;+\; \underbrace", NL + r"&\;+\; \underbrace")]),
 "17.41": ("gathered", [(r"change, heat cannot", r"change,}" + NL + r"\text{heat cannot")]),
 "17.42": ("gathered", [(r"\text{ is the same", NL + r"\text{is the same")]),
 "17.45": ("gathered", [(r"heat leaves a colder", r"heat}" + NL + r"\text{leaves a colder")]),
 "17.46": ("gathered", [(r":\quad ", ":" + NL), (r";\quad ", ";" + NL)]),
 "17.67": ("gathered", [(r",\qquad m_{26}", "," + NL + "m_{26}")]),
 "17.74": ("gathered", [(r" \qquad\text{against}\qquad ", NL + r"\text{against}\quad ")]),
 "17.78": ("gathered", [(r";\qquad \text{liquid", ";" + NL + r"\text{liquid")]),
 "17.82": ("gathered", [(Q, NL + r"\text{["), (r" = 423{\cdot}55", NL + r"= 423{\cdot}55")]),
 "17.84": ("gathered", [(Q, NL + r"\text{["), (r",\quad\text{against ", "," + NL + r"\text{against ")]),
 "17.83": ("gathered", [(Q, NL + r"\text{["), (r",\qquad 1 - m", "," + NL + "1 - m")]),
 "17.102": ("gathered", [(" (Thomson, ", "}" + NL + r"\text{(Thomson, ")]),
 "17.104": ("gathered", [(" (Clausius, in", "}" + NL + r"\text{(Clausius, in")]),
 "17.117": ("gathered", [(r" = 423.67", NL + "= 423.67")]),
 "17.141": ("gathered", [(r" \quad\text{against}\quad ", NL + r"\text{against}\quad ")]),
 "17.150": ("gathered", [(Q, NL + r"\text{[")]),
 "17.151": ("gathered", [(Q, NL + r"\text{["), (r" = 19{,}5", NL + "= 19{,}5")]),
 "17.152": ("gathered", [(Q, NL + r"\text{[")]),
 "17.153": ("gathered", [(Q, NL + r"\text{[")]),
 "17.154": ("gathered", [(r"\text{ more heat", NL + r"\text{more heat"), (Q, NL + r"\text{[")]),
 "17.157": ("gathered", [(r"both right. Friction", r"both right.}" + NL + r"\text{Friction"), (r"Clausius right. Dry", r"Clausius right.}" + NL + r"\text{Dry")]),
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
P.write_text(src, encoding="utf-8")
print(f"wrapped {done} of {len(SPEC)}")
