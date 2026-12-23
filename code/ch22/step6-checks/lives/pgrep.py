"""Search an archive.org OCR text that has no form feeds and print each hit with the printed page of the nearest running head before it.
usage: python -X utf8 -I pgrep.py ID REGEX [CTX_CHARS] [MAXHITS]
Running-head patterns (OCR; tests, not findings): "NNN JAMES CLERK MAXWELL", "CHAP. XI.] TITLE NNN", and for the Stokes Memoir "TITLE NNN" or "NNN TITLE" at a page head
are not reliable: for items other than the Life the page is the last bare number of 1 to 3 digits on a line before the hit (page 'near').
Scratch text: ~/AppData/Local/Temp/claude/s/ch22/lives/ID_djvu.txt (made by ia.py txt). Last line PASS."""
import re, sys, bisect
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/")
i, rx = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 150
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 60
assert re.fullmatch(r"[A-Za-z0-9._-]+", i)
t = open(OUT + i + "_djvu.txt", encoding="utf-8", errors="replace").read()
marks = []
for m in re.finditer(r"(?m)^\s*(\d{1,3})\s+(?:JAMES CLERK MAXWELL|[A-Z][A-Z ,.'&;:-]{6,})\s*(?:\[CHAP\.[^\]]*\])?\s*$", t):
    marks.append((m.start(), int(m.group(1))))
for m in re.finditer(r"(?m)^\s*(?:CHAP\.\s*[IVXL]+\.\]|\[?[A-Z][A-Z ,.'&;:-]{6,})\s+(\d{1,3})\s*$", t):
    marks.append((m.start(), int(m.group(1))))
marks.sort()
pos = [p for p, _ in marks]
n = 0
last = -10**9
for m in re.finditer(rx, t, re.I):
    if m.start() - last < ctx:
        continue
    last = m.start()
    n += 1
    k = bisect.bisect_right(pos, m.start()) - 1
    pg = marks[k][1] if k >= 0 else None
    if n <= mx:
        print("[off %d, page head %s]" % (m.start(), pg), repr(re.sub(r"\s+", " ", t[max(0, m.start() - ctx):m.end() + ctx])))
print("hits (spaced %d chars): %d" % (ctx, n))
print("PASS")
