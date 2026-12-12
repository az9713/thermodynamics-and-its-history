"""usage: python -X utf8 -I pgrep.py FILE REGEX [CONTEXT_LINES]
Print matching lines with the nearest preceding running head that carries a page number
(pattern: line with 1-3 digits at start or end that also has letters, e.g. '68  Memoirs  of' or 'Dr.  Priestley.  69')."""
import sys, re
lines = open(sys.argv[1], encoding="utf8", errors="replace").read().split("\n")
rx = re.compile(sys.argv[2], re.I)
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 0
head = re.compile(r"^\s*(\d{1,3})\s+[A-Za-z][A-Za-z ,.]{4,40}\s*$|^\s*[A-Za-z][A-Za-z ,.&]{4,40}?\s+(\d{1,3})\s*$")
page = "?"
for i, l in enumerate(lines):
    m = head.match(l)
    if m: page = m.group(1) or m.group(2)
    if rx.search(l):
        print(f"[p.{page} line {i+1}]")
        for j in range(max(0, i-ctx), min(len(lines), i+ctx+1)):
            print("   ", lines[j][:140])
