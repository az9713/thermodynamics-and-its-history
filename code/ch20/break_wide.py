r"""Break display equations that are wider than the text column into lines (gathered).
Layout only: each replacement only inserts a line break (\\) in place of a spacing command; no symbol or number changes.
The 14 equations are those that code/ch20/render_check.py listed as wider than the column of 832 pixels (849 to 1140 pixels).
Usage: python -X utf8 code/ch20/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch20" / "chapter20.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# tag -> [(old, new), ...]; the old text is a spacing command (\qquad, \quad, \ \ ) and the number or symbol that follows it
SPEC = {
 "20.148": [(r",\qquad q=", "," + NL + "q=")],
 "20.126": [(r",\qquad \sqrt{\frac63}", "," + NL + r"\sqrt{\frac63}")],
 "20.127": [(r",\qquad 60+461", "," + NL + "60+461")],
 "20.128": [(r",\quad \frac{21904000}{521}", "," + NL + r"\frac{21904000}{521}")],
 "20.135": [(r",\quad \frac{156593}{493}", "," + NL + r"\frac{156593}{493}")],
 "20.136": [(r",\qquad 1122+30", "," + NL + "1122+30")],
 "20.133": [(r",\qquad 3653+306", "," + NL + "3653+306")],
 "20.190": [(r"\quad(\text{printed", NL + r"(\text{printed")],
 "20.197": [(r",\qquad \frac{6054.75", "," + NL + r"\frac{6054.75")],
 "20.209": [(r",\qquad \sqrt{6gh}", "," + NL + r"\sqrt{6gh}")],
 "20.314": [(r",\qquad \frac{3\times9{,}80896\times10333}{1{,}293187}", "," + NL + r"\frac{3\times9{,}80896\times10333}{1{,}293187}")],
 "20.315": [(r",\qquad T=273:", "," + NL + "T=273:")],
 "20.369": [(r";\qquad \frac{qc'}", ";" + NL + r"\frac{qc'}")],
 "20.494": [(r",\qquad l'=1333", "," + NL + "l'=1333")],
}
done = skipped = 0
def fix(m):
    global done, skipped
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = tg.group(1) if tg and tg.group(1) in SPEC else None
    if key is None:
        return m.group(0)
    if r"\begin{gathered}" in t:
        skipped += 1
        return m.group(0)
    tag = tg.group(0)
    body = t.replace(tag, "").strip()
    for old, new in SPEC[key]:
        assert body.count(old) == 1, (key, old, body.count(old))
        body = body.replace(old, new, 1)
    done += 1
    return f"$$\n\\begin{{gathered}}\n{body}\n\\end{{gathered}}\n{tag}\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_bytes(src.encode("utf-8"))
print(f"{done} equations wrapped; {skipped} already wrapped; {len(SPEC)} in the list PASS" if done + skipped == len(SPEC) else "FAIL: a listed equation was not found")
