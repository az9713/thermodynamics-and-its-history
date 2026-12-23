"""Print a region of an archive.org OCR text (whitespace joined).
usage: python -X utf8 -I show.py ID START END      (character offsets; from pgrep.py or dlgrep.py). Last line PASS."""
import re, sys
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/")
i = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
t = open(OUT + i + "_djvu.txt", encoding="utf-8", errors="replace").read()
print(re.sub(r"\s+", " ", t[int(sys.argv[2]):int(sys.argv[3])]))
print("PASS")
