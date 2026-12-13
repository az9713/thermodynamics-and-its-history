"""Helper: write whitespace-flattened copies (*_flat.txt) of *_djvu.txt files in a folder. Usage: python -X utf8 -I flat.py FOLDER ID [ID ...]"""
import sys, re, os
d = sys.argv[1]
for i in sys.argv[2:]:
    t = open(os.path.join(d, i + "_djvu.txt"), encoding="utf-8").read()
    t = re.sub(r"\s+", " ", t)
    open(os.path.join(d, i + "_flat.txt"), "w", encoding="utf-8").write(t)
    print(i, len(t))
