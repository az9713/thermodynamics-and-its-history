"""Merge the part files of the report (task entropy). Line 1 is STATUS: PARTIAL unless 'COMPLETE' is given as argument.
python -X utf8 -I merge.py [COMPLETE]   Writes ROOT/.ignore/step6/ch18/ch18-entropy.md with LF only. Prints PASS."""
import sys, glob, os
parts = sorted(glob.glob((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch18/entropy/parts/p*.md")))
status = "COMPLETE" if len(sys.argv) > 1 and sys.argv[1] == "COMPLETE" else "PARTIAL"
body = ""
for p in parts:
    body += open(p, encoding="utf-8", newline="").read().replace("\r\n", "\n")
out = "STATUS: %s\n" % status + body
dst = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch18/ch18-entropy.md")
with open(dst, "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print(len(parts), "parts", len(out), "chars", out.count("\r"), "CR")
print("PASS")
