"""Merge part files into the report. usage: python -X utf8 -I merge.py [--final]
Writes ch21-sunto.md from parts-sunto/*.md (sorted by name), LF only, no BOM.
Line 1 is STATUS: PARTIAL unless --final is given (then STATUS: COMPLETE)."""
import sys, glob, os
ROOT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/")
parts = sorted(glob.glob(ROOT + "parts-sunto/*.md"))
status = "STATUS: COMPLETE" if "--final" in sys.argv else "STATUS: PARTIAL"
body = []
for p in parts:
    t = open(p, encoding="utf-8", newline="").read()
    if t.startswith("\ufeff"):
        t = t[1:]
    t = t.replace("\r\n", "\n").replace("\r", "\n")
    assert not t.lstrip().startswith("STATUS:"), p
    body.append(t.rstrip("\n") + "\n")
out = status + "\n\n" + "\n".join(body)
with open(ROOT + "ch21-sunto.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
b = open(ROOT + "ch21-sunto.md", "rb").read()
print("parts:", len(parts), "bytes:", len(b), "CR:", b.count(b"\r"), "BOM:", b[:3] == b"\xef\xbb\xbf", "line1:", out.split("\n")[0])
