"""Count Davy's key words in the 1799 essay (Beddoes, Contributions) from the archive.org OCR text.
usage: python -X utf8 -I words_scan.py
Reads leaftext.json (list, index = leaf; heat essay: leaf = printed page + 25 for pp. 5 to 33).
Long s in the OCR is replaced by s. OCR counts are approximate: a hit is a pointer for the page image, not a proof.
Also checks the arithmetic of the numbers in Experiment II. Last line: PASS.
"""
import json, re

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/davy/")
leaves = json.load(open(SCR + "leaftext.json", encoding="utf8"))
T = [re.sub(r"\s+", " ", t.replace("\u017f", "s")) for t in leaves]

WORDS = {
    "caloric": r"[Cc]aloric",
    "repulsion": r"[Rr]epulsion",
    "repulsive": r"[Rr]epulsive",
    "motion": r"\bmotion",
    "vibration": r"vibrat",
    "phosoxygen": r"[Pp]hos-?oxygen",
    "light": r"\b[Ll]ight",
    "capacity": r"capacit",
    "capability of temperature": r"capability of temperature",
    "matter of heat": r"matter of heat",
    "Rumford": r"Rumford",
}
HEAT = range(30, 59)      # printed pp. 5 to 33 (leaf = page + 25)
ESSAY = range(30, 174)    # whole first essay, leaves only

def pages(rx, rng):
    r = re.compile(rx)
    out = []
    for i in rng:
        n = len(r.findall(T[i]))
        if n:
            out.append((i - 25, n))
    return out

print("word | total in pp. 5-33 | first page | pages (page:count) | total in whole essay (leaves 30-173)")
for name, rx in WORDS.items():
    h = pages(rx, HEAT)
    e = pages(rx, ESSAY)
    tot_h = sum(n for _, n in h)
    tot_e = sum(n for _, n in e)
    first = h[0][0] if h else None
    print("%-26s | %3d | first p. %s | %s | %d" % (name, tot_h, first, " ".join("%d:%d" % x for x in h), tot_e))

# checks against facts read on the page images (not OCR)
assert pages(r"[Cc]aloric", [37])[0][0] == 12          # p. 12 uses "caloric"
assert pages(r"parallelop", [41]), "Experiment II should be on p. 16 (leaf 41)"
assert pages(r"[Rr]epulsive motion", HEAT), "p. 17 or later uses repulsive motion"
assert not pages(r"Rumford", HEAT), "Rumford is not named in pp. 5-33"

# arithmetic of Experiment II, numbers as printed: 6 in long, 2 in wide, 2/3 in thick
vol = 6 * 2 * (2 / 3)
print("Experiment II ice block volume per piece: 6 x 2 x 2/3 = %.1f cubic inches (printed: no mass, no time)" % vol)
assert abs(vol - 8.0) < 1e-9
# temperature rise printed in Experiment II: ice at 29 (no scale printed), water at 35 (no scale printed)
print("Printed 29 -> 35: difference 6 degrees of an unnamed scale; ice melts at 32 only on Fahrenheit.")
assert 35 - 29 == 6
# Davy's note-book, as printed 1836 (Memoirs vol. 1, p. 69): "In August, 1799 ... About twenty months ago, I began the study of chemistry"
m = 8 + 12 * 1799 - 20
print("August 1799 minus 20 months = year %d month %d (December 1797)" % ((m - 1) // 12, (m - 1) % 12 + 1))
assert ((m - 1) // 12, (m - 1) % 12 + 1) == (1797, 12)
# Rumford's paper read 25 January 1798 (step 5 / brief), Beddoes's April 1798 letter: interval in months
print("25 Jan 1798 to April 1798: 2 to 3 months (letter day not printed)")
print("PASS")
