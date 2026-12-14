r"""Break display equations that are wider than the text column into lines (gathered).
Layout only: each replacement only inserts a line break (\\) in place of a spacing command; no symbol or number changes.
The 4 equations are those that code/ch21/render_check.py listed as wider than the column of 832 pixels (938 to 1119 pixels):
tags 21.130, 21.136, 21.421 and 21.484.
Usage: python -X utf8 code/ch21/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch21" / "chapter21.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# tag -> [(old, new), ...]; the old text is a spacing command (\qquad, \quad) and the text that follows it
SPEC = {
 "21.130": [(r"\quad\text{for the six compounds", NL + r"\text{for the six compounds")],
 "21.136": [(r";\quad e(\mathrm K)", ";" + NL + r"e(\mathrm K)")],
 "21.421": [(r"; \qquad \text{Sat. 16 June 1860}", ";" + NL + r"\text{Sat. 16 June 1860}")],
 "21.484": [(r", \qquad 298 + 610", "," + NL + "298 + 610")],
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
