r"""Break display equations that are wider than the text column into lines (gathered).
Layout only: each replacement only inserts line breaks (\\) in place of a spacing command; no symbol or number changes.
Usage: python code/ch19/break_wide.py   (idempotent: a block already wrapped is skipped)
"""
import re, pathlib
P = pathlib.Path(__file__).resolve().parents[2] / "ch19" / "chapter19.md"
src = P.read_bytes().decode("utf-8")
NL = r" \\ "
# tag -> (env, [(old, new), ...])
SPEC = {
 "19.132": ("gathered", [(r",\qquad ABGL=", "," + NL + "ABGL="), (r",\quad HGKE=", "," + NL + "HGKE=")]),
}
done = 0
def fix(m):
    global done
    t = m.group(1)
    tg = re.search(r"\\tag\{([^}]*)\}", t)
    key = tg.group(1) if tg and tg.group(1) in SPEC else None
    if key is None or r"\begin{gathered}" in t:
        return m.group(0)
    env, reps = SPEC[key]
    tag = tg.group(0)
    body = t.replace(tag, "").strip()
    for old, new in reps:
        assert old in body, (key, old)
        body = body.replace(old, new, 1)
    done += 1
    return f"$$\n\\begin{{{env}}}\n{body}\n\\end{{{env}}}\n{tag}\n$$"
src = re.sub(r"\$\$(.+?)\$\$", fix, src, flags=re.S)
P.write_bytes(src.encode("utf-8"))
print(f"wrapped {done} of {len(SPEC)}")
