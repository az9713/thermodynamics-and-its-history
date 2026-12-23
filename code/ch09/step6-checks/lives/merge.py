"""merge the part files p*.md of the scratch folder into the report. python -X utf8 -I merge.py PARTIAL|COMPLETE ; PASS last"""
import sys, glob, os
P = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/parts/")
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch09/ch09-lives.md")
st = sys.argv[1]
assert st in ("PARTIAL", "COMPLETE")
files = sorted(glob.glob(P + "p*.md"))
body = "\n\n".join(open(f, encoding="utf-8").read().strip() for f in files)
open(OUT, "w", encoding="utf-8").write("STATUS: " + st + "\n\n" + body + "\n")
print(len(files), "parts;", os.path.getsize(OUT), "bytes;", [os.path.basename(f) for f in files])
print("PASS")
