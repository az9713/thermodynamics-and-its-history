"""vol20_search.py: search the OCR of the Philosophical Magazine vol. 20 (two scans) for Clausius, Maxwell, Graham and heads of Parts II and III; print counts and contexts."""
import re, json
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/law1860/")
for id_ in ["londonedinburghd20lond", "bub_gb_UFRGAAAAcAAJ"]:
    t = open(SCR + id_ + "/djvu.txt", encoding="utf-8", errors="replace").read()
    print("=====", id_, len(t))
    for w in ["Clausius", "Claussens", "Clausi", "Maxwell", "Graham", "Brande", "Concluded from", "unqualified", "decisive against", "ascertained fact", "olefiant", "Regnault", "Dulong"]:
        ms = [m.start() for m in re.finditer(w, t)]
        print(w, len(ms), ms[:30])
print("PASS")
