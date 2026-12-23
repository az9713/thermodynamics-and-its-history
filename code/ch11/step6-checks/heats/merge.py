"""Merge the report parts of the heats task into the report file.
Usage: python -X utf8 -I merge.py PARTIAL|COMPLETE
Reads head.md (summary, written last; a stub at first) and part1.md ... part9.md in the scratch folder."""
import sys, os, glob

S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/heats/")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch11/ch11-heats.md")
status = sys.argv[1] if len(sys.argv) > 1 else "PARTIAL"
head = open(S + "head.md", encoding="utf8").read() if os.path.exists(S + "head.md") else "# ch11-heats (task heats): report in parts\n\n(summary written at the end)\n"
parts = sorted(glob.glob(S + "part*.md"))
body = "\n\n".join(open(p, encoding="utf8").read().rstrip() + "\n" for p in parts)
open(OUT, "w", encoding="utf8", newline="\n").write("STATUS: " + status + "\n\n" + head.rstrip() + "\n\n" + body)
print(OUT, os.path.getsize(OUT), "bytes;", len(parts), "parts;", status)
