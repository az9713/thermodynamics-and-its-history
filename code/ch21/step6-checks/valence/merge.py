"""Merge the part files of the report ch21-valence.md (LF only, no BOM).
usage: python -X utf8 -I merge.py [COMPLETE]
Without the argument line 1 is "STATUS: PARTIAL"; with COMPLETE it is "STATUS: COMPLETE". Prints the size and checks CR and BOM."""
import sys, glob, os
ROOT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch21/")
parts = sorted(glob.glob(ROOT + "parts-valence/p*.md"))
status = "STATUS: COMPLETE" if len(sys.argv) > 1 and sys.argv[1] == "COMPLETE" else "STATUS: PARTIAL"
body = []
for p in parts:
    t = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
out = status + "\n\n" + "\n".join(body)
open(ROOT + "ch21-valence.md", "w", encoding="utf-8", newline="\n").write(out)
b = open(ROOT + "ch21-valence.md", "rb").read()
print(len(parts), "parts;", len(b), "bytes; CR:", b.count(b"\r"), "; BOM:", b[:3] == b"\xef\xbb\xbf", "; line 1:", status)
assert b.count(b"\r") == 0 and b[:3] != b"\xef\xbb\xbf"
print("PASS")
