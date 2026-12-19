r"""Break display equations that are wider than the text column into lines (gathered).
Layout only: each replacement only inserts a line break (\\) in place of a spacing command; no symbol or number changes.
The equations in SPEC are those that code/ch22/render_check.py listed as wider than the text column.
Usage: python -X utf8 code/ch22/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch22" / "chapter22.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# tag -> [(old, new), ...]; the old text is a spacing command (\qquad, \quad) and the text that follows it
SPEC = {
 # SPEC-BEGIN
 "22.122": [(r",\quad \Delta\mathbf V_2", "," + NL + r"\Delta\mathbf V_2")],
 "22.122a": [(r",\qquad \kappa", "," + NL + r"\kappa")],
 "22.301c": [(r" = NA\mu\{", NL + r"= NA\mu\{")],
 "22.481": [(r"\overline{\xi^2\zeta^2}\big) - \beta\big(", r"\overline{\xi^2\zeta^2}\big)" + NL + r"- \beta\big(")],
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
