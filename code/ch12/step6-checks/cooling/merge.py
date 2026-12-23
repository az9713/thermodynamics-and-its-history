"""merge.py [COMPLETE]: concatenate part files P*.md from the scratch folder into the report file.
Line 1 = STATUS: PARTIAL (or COMPLETE if the argument is given)."""
import sys, glob, os
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/cooling/parts/")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch12/ch12-cooling.md")
status = "STATUS: COMPLETE" if (len(sys.argv) > 1 and sys.argv[1] == "COMPLETE") else "STATUS: PARTIAL"
parts = sorted(glob.glob(S + "P*.md"))
body = "\n\n".join(open(p, encoding="utf-8").read().strip("\n") for p in parts)
open(OUT, "w", encoding="utf-8", newline="\n").write(status + "\n\n" + body + "\n")
print(status, len(parts), "parts", os.path.getsize(OUT), "bytes")
