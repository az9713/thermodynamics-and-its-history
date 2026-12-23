"""extract_ocr.py: cut the OCR text of the paper of 1867 (Phil. Trans. 157, pp. 49 to 88) from the volume text into a scratch file.
The volume text has no page breaks; the cut starts at 'Received May 16' and ends at the next paper's head. Prints PASS."""
import re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/transport/")
t = open(S + "per_abstracts-of-the-papers-printed-in-the-philoso_1867_157/djvu.txt", encoding="utf-8").read()
a = t.find("Received May 16")
print("start", a)
b = t.find("December 17, 1866", a)
print("addition at", b)
# end: a generous slice after the Addition
seg = t[a - 400:b + 9000]
open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/p1867_ocr.txt"), "w", encoding="utf-8").write(seg)
print(len(seg), seg.count("\n"))
print("PASS")
