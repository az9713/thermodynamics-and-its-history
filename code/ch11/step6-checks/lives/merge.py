"""Merge part files into the report. Usage: python -X utf8 -I merge.py STATUS  (PARTIAL|COMPLETE)"""
import sys, glob, os
OUT = (__import__('os').path.expanduser('~') + "/Downloads/my_history_book/.ignore/step6/ch11/ch11-lives.md")
parts = sorted(glob.glob((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch11/lives/part*.md")))
body = "".join(open(p, encoding="utf-8").read().rstrip("\n") + "\n\n" for p in parts)
open(OUT, "w", encoding="utf-8").write("STATUS: " + sys.argv[1] + "\n\n" + body)
print(len(parts), "parts", os.path.getsize(OUT), "bytes")
print("PASS")
