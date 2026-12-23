"""Merge the parts of the report: python -X utf8 -I merge.py PARTIAL|COMPLETE
Reads head.md and p1.md ... p9.md from the scratch folder and writes ch10-later.md."""
import sys, os, re
scr = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/later/")
out = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch10/ch10-later.md")
status = sys.argv[1]
parts = [open(scr + "head.md", encoding="utf-8").read()]
for i in range(1, 20):
    f = scr + "p%d.md" % i
    if os.path.exists(f):
        parts.append(open(f, encoding="utf-8").read())
text = "STATUS: %s\n" % status + "\n".join(parts)
open(out, "w", encoding="utf-8", newline="\n").write(text)
print(out, len(text.encode("utf-8")), "bytes;", len(parts) - 1, "parts")
print("PASS")
