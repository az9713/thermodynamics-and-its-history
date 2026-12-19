r"""Break display equations that are wider than the text column into lines (gathered).
Layout only: each replacement only inserts a line break (\\) in place of a spacing command; no symbol or number changes.
The equations in SPEC are those that code/ch24/render_check.py listed as wider than the text column.
Usage: python -X utf8 code/ch24/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch24" / "chapter24.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# tag -> [(old, new), ...]; the old text is a spacing command (\qquad, \quad) and the text that follows it
SPEC = {
 # SPEC-BEGIN
 "24.3": [('\\{1,2\\};\\qquad\\bigl(\\ove', '\\{1,2\\}; \\\\ \\bigl(\\ove')],
 "24.4": [('\\{4,5\\};\\qquad\\bigl(\\ove', '\\{4,5\\}; \\\\ \\bigl(\\ove')],
 "24.11": [('^2}_{A};\\qquad\\text{equa', '^2}_{A}; \\\\ \\text{equa')],
 "24.8": [('t{days};\\qquad\\text{Maxw', 't{days}; \\\\ \\text{Maxw')],
 "24.61": [('t{days},\\qquad 8\\ \\mathrm', 't{days}, \\\\ 8\\ \\mathrm')],
 "24.64": [(' change}\\quad(\\text{suf', ' change} \\\\ (\\text{suf')],
 "24.72": [('psi_j=h,\\qquad \\varphi_1(', 'psi_j=h, \\\\ \\varphi_1(')],
 "24.73": [('neral)};\\qquad\\frac{2(3\\', 'neral)}; \\\\ \\frac{2(3\\')],
 "24.76": [('ement)},\\qquad c_nf(x_1,\\', 'ement)}, \\\\ c_nf(x_1,\\'), ('pendence step)}.', 'pendence} \\\\ \\text{step)}.')],
 "24.77": [('onstant}\\quad(\\text{cla', 'onstant} \\\\ (\\text{cla')],
 "24.78": [(' period, without al', ' period,} \\\\ \\text{without al'), ('is viva}\\ \\Longright', 'is viva} \\\\ \\Longright')],
 "24.121": [('m 17 Jun 1869)},\\ -', 'm 17 Jun} \\\\ \\text{1869)},\\ -')],
 "24.124": [('. 410)};\\quad\\text{(iii', '. 410)}; \\\\ \\text{(iii')],
 "24.127": [('ry form: "bis jetzt', 'ry form:} \\\\ \\text{"bis jetzt')],
 "24.141": [('ne time, not a time', 'ne time,} \\\\ \\text{not a time')],
 "24.132": [('(1-y^2);\\qquad\\text{time', '(1-y^2); \\\\ \\text{time')],
 "24.133": [('_\\lambda\\quad(\\text{"be', '_\\lambda \\\\ (\\text{"be')],
 "24.135": [('mpatible with the e', 'mpatible} \\\\ \\text{with the e')],
 "24.139": [('p. 711), proof not ', 'p. 711),} \\\\ \\text{proof not ')],
 "24.181": [('}\\ 1871,\\quad 16\\ \\mathr', '}\\ 1871, \\\\ 16\\ \\mathr')],
 "24.182": [("r 1866'' (p. 211)\\ ", "r 1866''} \\\\ \\text{(p. 211)\\ ")],
 "24.183": [('Punkten, in welchen', 'Punkten,} \\\\ \\text{in welchen')],
 "24.185": [('tzmann): ``kann und', 'tzmann):} \\\\ \\text{``kann und')],
 "24.186": [(' period; the defini', ' period;} \\\\ \\text{the defini')],
 "24.187": [(" ``meine Freude'', ", " ``meine} \\\\ \\text{Freude'', ")],
 "24.188": [('xchange; a citation', 'xchange;} \\\\ \\text{a citation')],
 "24.189": [('letters; a reply to', 'letters;} \\\\ \\text{a reply to')],
 "24.241": [('om 1 Nov 1871)},\\ +', 'om 1 Nov} \\\\ \\text{1871)},\\ +')],
 "24.243": [('with vis viva in }(', 'with vis} \\\\ \\text{viva in }(')],
 "24.244": [('isions;}\\quad\\text{not ', 'isions;} \\\\ \\text{not ')],
 "24.256": [('.001054;\\qquad\\text{pair', '.001054; \\\\ \\text{pair')],
 "24.247": [("'\\,d\\xi;\\qquad x'\\ge0,\\ \\", "'\\,d\\xi; \\\\ x'\\ge0,\\ \\")],
 "24.259": [('tial t}=\\int_{0}^{', 'tial t}= \\\\ \\int_{0}^{'), (r"x)-f(x,t)\,f(x',t)", r"x) \\ -f(x,t)\,f(x',t)")],
 "24.249": [(" \\ (13),\\qquad \\sqrt{xx'}", " \\ (13), \\\\ \\sqrt{xx'}")],
 "24.260": [('xi-d\\xi)\\ \\xrightarr', 'xi-d\\xi) \\\\ \\xrightarr')],
 "24.262": [('tial t}=\\int_{0}^{', 'tial t}= \\\\ \\int_{0}^{')],
 "24.264": [('y atoms: condition ', 'y atoms:} \\\\ \\text{condition ')],
 "24.317": [('{bounded below};\\ \\', '{bounded} \\\\ \\text{below};\\ \\')],
 "24.320": [(' to 306; sums follo', ' to 306;} \\\\ \\text{sums follo')],
 "24.311": [('c{3r}{2}\\quad(96),\\ \\te', 'c{3r}{2} \\\\ (96),\\ \\te')],
 "24.364": [('}{u_3^2}+\\bigl(B^{', '}{u_3^2} \\\\ +\\bigl(B^{')],
 "24.368": [('. }323);\\quad\\text{"vie', '. }323); \\\\ \\text{"vie')],
 "24.422": [('no day): "By the st', 'no day):} \\\\ \\text{"By the st')],
 "24.428": [('lich"}\\ \\ \\leftright', 'lich"}\\  \\\\ \\leftright')],
 "24.423": [('tion for different ', 'tion for} \\\\ \\text{different ')],
 "24.424": [('t. 1868; the print ', 't. 1868;} \\\\ \\text{the print ')],
 "24.425": [('stimmter Integrale"', 'stimmter} \\\\ \\text{Integrale"')],
 "24.426": [('tation.}\\quad\\text{Bolt', 'tation.} \\\\ \\text{Bolt')],
 "24.429": [('\\to 713,\\quad 25.9.1873 ', '\\to 713,} \\\\ \\text{25.9.1873 ')],
 "24.427": [('of 1871,\\quad(3) entrop', 'of 1871,} \\\\ \\text{(3) entrop')],
 # SPEC-END
}
done = skipped = 0
def fix(m):
    global done, skipped
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = tg.group(1) if tg and tg.group(1) in SPEC else None
    if key is None:
        return m.group(0)
    tag = tg.group(0)
    body = t.replace(tag, "").strip()
    wrapped = r"\begin{gathered}" in body
    if wrapped:   # a run after an earlier one: apply only the replacements that are not yet in the body
        body = body.replace("\\begin{gathered}", "", 1).replace("\\end{gathered}", "", 1).strip()
    n = 0
    for old, new in SPEC[key]:
        if new in body:
            continue
        assert body.count(old) == 1, (key, old, body.count(old))
        body = body.replace(old, new, 1)
        n += 1
    if wrapped and n == 0:
        skipped += 1
        return m.group(0)
    done += 1
    return f"$$\n\\begin{{gathered}}\n{body}\n\\end{{gathered}}\n{tag}\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_bytes(src.encode("utf-8"))
print(f"{done} equations wrapped; {skipped} already wrapped; {len(SPEC)} in the list PASS" if done + skipped == len(SPEC) else "FAIL: a listed equation was not found")
