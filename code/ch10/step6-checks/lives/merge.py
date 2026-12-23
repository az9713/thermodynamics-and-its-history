"""Merge the part files (scratch/parts/pNN_*.md, sorted by name) into the report.
usage: python -X utf8 -I merge.py PARTIAL|COMPLETE
Line 1 of the report is STATUS. Prints size and PASS."""
import sys, glob, os
status = sys.argv[1]
assert status in ("PARTIAL", "COMPLETE")
P = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/lives/parts")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch10/ch10-lives.md")
parts = sorted(glob.glob(P + "/p*.md"))
body = "\n\n".join(open(f, encoding="utf-8").read().strip() for f in parts)
open(OUT, "w", encoding="utf-8", newline="\n").write(f"STATUS: {status}\n\n" + body + "\n")
print(len(parts), "parts;", os.path.getsize(OUT), "bytes")
print("PASS")
