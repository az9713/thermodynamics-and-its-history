"""Merge the part files of task motion into ch20-motion.md (LF only, no BOM). Usage: python -X utf8 -I merge.py [COMPLETE|PARTIAL]. Prints PASS last."""
import glob, os, sys
D = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch20/")
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
assert status in ("COMPLETE", "PARTIAL")
order = ["p00-front.md"] + [os.path.basename(f) for f in sorted(glob.glob(D + "parts-motion/p4[0-7]-*.md"))] + \
        ["p48-sources-2-4.md", "p49-extras.md", "p50-ledger.md", "p51-end.md"]
body = []
for name in order:
    t = open(D + "parts-motion/" + name, encoding="utf8", newline="").read().replace("\r\n", "\n").replace("\r", "\n")
    body.append(t.rstrip("\n") + "\n")
out = "STATUS: " + status + "\n\n" + "\n".join(body)
raw = out.encode("utf8")
open(D + "ch20-motion.md", "wb").write(raw)
chk = open(D + "ch20-motion.md", "rb").read()
assert b"\r" not in chk and not chk.startswith(b"\xef\xbb\xbf")
print("parts:", len(order), "bytes:", len(chk), "lines:", chk.count(b"\n"), "first line:", chk.split(b"\n")[0].decode())
print("PASS")
