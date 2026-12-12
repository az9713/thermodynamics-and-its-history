"""usage: python -X utf8 -I findleaf.py TEXTFILE PATTERN  -> prints leaf numbers (form feed split) whose text matches PATTERN (regex, case-insens)"""
import sys, re
t = open(sys.argv[1], encoding="utf8", errors="replace").read().split("\f")
for i, p in enumerate(t, 1):
    if re.search(sys.argv[2], p, re.I):
        print("leaf", i, "|", re.sub(r"\s+", " ", p.strip())[:100])
