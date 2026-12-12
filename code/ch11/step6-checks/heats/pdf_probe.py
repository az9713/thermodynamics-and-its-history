"""Probe a PDF: page count, whether a text layer exists, and pages whose text matches words. Usage: pdf_probe.py FILE word1 word2 ..."""
import sys, re, fitz
f = sys.argv[1]
words = sys.argv[2:]
d = fitz.open(f)
print("pages", len(d))
n_text = 0
hits = {w: [] for w in words}
for i, p in enumerate(d):
    t = p.get_text()
    if len(t.strip()) > 50:
        n_text += 1
    for w in words:
        if re.search(w, t, re.I):
            hits[w].append(i)
print("pages with text", n_text)
for w, v in hits.items():
    print(w, len(v), v[:60])
