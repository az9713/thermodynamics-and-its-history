import sys, fitz
doc = fitz.open(sys.argv[1]); out = open(sys.argv[2], "w", encoding="utf-8")
for i, p in enumerate(doc):
    out.write(f"\n=====PAGE {i}=====\n"); out.write(p.get_text())
print(len(doc))
