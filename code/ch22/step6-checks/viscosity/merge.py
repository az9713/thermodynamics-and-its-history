"""merge.py [final]: join the part files into ch22-viscosity.md (LF only, no BOM). Line 1 is STATUS: PARTIAL until 'final'."""
import sys, glob, os
ROOT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch22/")
parts = sorted(glob.glob(ROOT + "parts-viscosity/p*.md"))
body = []
for p in parts:
    with open(p, encoding="utf-8", newline="") as f:
        t = f.read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
status = "STATUS: COMPLETE" if (len(sys.argv) > 1 and sys.argv[1] == "final") else "STATUS: PARTIAL"
out = status + "\n\n" + "\n".join(body)
with open(ROOT + "ch22-viscosity.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
b = open(ROOT + "ch22-viscosity.md", "rb").read()
print(status, len(parts), "parts", len(b), "bytes", "CR:", b.count(b"\r"), "BOM:", b[:3] == b"\xef\xbb\xbf")
print("PASS" if b.count(b"\r") == 0 and b[:3] != b"\xef\xbb\xbf" else "FLAG")
