"""Count of words in the OCR of Thomson 1848 (Phil. Mag. 33, pp. 313-317). OCR counts, not image counts (the OCR has 'ceconomy' for 'oeconomy')."""
import re
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/scale/")
t = re.sub(r"[ \t]+", " ", open(S + "pm33.txt", encoding="utf8").read())
a = t.find("On an Absolute Thermometric Scale founded"); b = t.find("ON A SINGULAR", a)
s = t[a:b].lower()
assert 10000 < len(s) < 30000
counts = {}
for w in ["energy", "entropy", "first law", "thermodynamic", "efficiency", "kelvin", "joule", "conserv", "permanen", "dynamical",
          "absolute", "work", "mechanical effect", "motive power", "caloric", "labouring force", "economy", "infinite", "transmission",
          "engine", "degree", "unit of heat", "force", "power"]:
    counts[w] = len(re.findall(w, s)); print(w, counts[w])
assert counts["energy"] == counts["entropy"] == counts["thermodynamic"] == counts["efficiency"] == counts["kelvin"] == counts["conserv"] == 0
print("PASS")
