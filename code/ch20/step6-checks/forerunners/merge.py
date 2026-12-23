"""Merge the part files of task forerunners into ch20-forerunners.md (LF only, no BOM).
Usage: python -X utf8 -I merge.py [COMPLETE|PARTIAL]. Parts are taken in sorted order of file name. Prints PASS last."""
import glob, os, sys
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch20/")
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
assert status in ("COMPLETE", "PARTIAL")
order = sorted(os.path.basename(f) for f in glob.glob(D + "parts-forerunners/p*.md"))
body = []
for name in order:
    t = open(D + "parts-forerunners/" + name, encoding="utf8", newline="").read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
out = "STATUS: " + status + "\n\n" + "\n".join(body)
open(D + "ch20-forerunners.md", "wb").write(out.encode("utf8"))
chk = open(D + "ch20-forerunners.md", "rb").read()
assert b"\r" not in chk and not chk.startswith(b"\xef\xbb\xbf")
print("parts:", len(order), order)
print("bytes:", len(chk), "lines:", chk.count(b"\n"), "first line:", chk.split(b"\n")[0].decode())
print("PASS")
