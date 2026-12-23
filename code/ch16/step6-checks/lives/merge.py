"""Helper: merge report parts (scratch folder parts/pNN.md, sorted by name) into ROOT/.ignore/step6/ch16/ch16-lives.md.
Usage: python -X utf8 -I merge.py PARTIAL|COMPLETE
Writes LF line ends only; line 1 is 'STATUS: <arg>'. Prints size and the count of CR bytes (must be 0), then PASS."""
import sys, glob, os
status = sys.argv[1]
assert status in ("PARTIAL", "COMPLETE")
parts = sorted(glob.glob((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/lives/parts/p*.md")))
body = []
for p in parts:
    t = open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n").replace("\r", "\n")
    if t.startswith("STATUS:"):
        t = t.split("\n", 1)[1]
    body.append(t.rstrip("\n") + "\n")
out = "STATUS: " + status + "\n" + "\n".join(body)
dest = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch16/ch16-lives.md")
with open(dest, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
raw = open(dest, "rb").read()
print("parts", len(parts), "bytes", len(raw), "CR bytes", raw.count(b"\r"), "line1", raw.split(b"\n")[0].decode())
assert raw.count(b"\r") == 0
print("PASS")
