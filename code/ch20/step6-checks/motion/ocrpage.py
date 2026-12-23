"""Print the OCR text of one page of the paper (pp. 353-380). Usage: ocrpage.py N
Page starts: marker lines found in the OCR (page number alone on a line); 368 and 373 by position estimate."""
import re, sys
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/motion/")
t = open(S + "paper_ocr.txt", encoding="utf8").read()[:52330]
marks = {353: 0}
for m in re.finditer(r"^\s*(3[5-8]\d)\s*$", t, re.M):
    marks[int(m.group(1))] = m.start()
# missing markers: split the gap in the middle of the page-size
for p in range(354, 381):
    if p not in marks:
        a = marks[p - 1]
        b = None
        for q in range(p + 1, 382):
            if q in marks:
                b = marks[q]; break
        marks[p] = a + (b - a) // (q - p + 1)
marks[381] = 52330
n = int(sys.argv[1])
print(f"--- OCR p. {n} (chars {marks[n]}-{marks[n+1]}) ---")
print(t[marks[n]:marks[n + 1]])
print("PASS")
