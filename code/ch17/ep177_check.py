"""Episode 17.7: check of the text ch17/ep177.md (frame Part 3.3 rules).

Checks: every [^177-n] used has a definition and every definition is used;
every \\tag{17.k} is in the block 17.130 to 17.149, appears once, and the tags
appear in increasing order; the fixed numbers of frame Part 4.7 are present;
word count of the text without notes, comments, displays and inline math.
Run: python code/ch17/ep177_check.py
"""
import re
import pathlib

root = pathlib.Path(__file__).resolve().parents[2]
s = (root / "ch17" / "ep177.md").read_text(encoding="utf-8")
fails = []

body, _, notes = s.partition("\n[^177-1]:")
notes = "[^177-1]:" + notes
used = set(re.findall(r"\[\^(177-\d+)\](?!:)", body))
defined = set(re.findall(r"^\[\^(177-\d+)\]:", notes, re.M))
print("notes used %d, defined %d" % (len(used), len(defined)))
if used != defined:
    fails.append("notes: used-not-defined %s, defined-not-used %s"
                 % (sorted(used - defined), sorted(defined - used)))

tags = [float(x) for x in re.findall(r"\\tag\{17\.(\d+)\}", s)]
print("tags:", [int(t) for t in tags])
if any(not (130 <= t <= 149) for t in tags):
    fails.append("tag outside block")
if len(tags) != len(set(tags)):
    fails.append("tag used twice")
if tags != sorted(tags):
    fails.append("tags not in order")
for k in (130, 131, 133, 134, 135, 136, 137, 138, 140, 141, 145, 146):
    if "17.%d" % k not in body:
        fails.append("fixed number 17.%d missing" % k)

text = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
text = re.sub(r"\$[^$]*\$", " X ", text)
text = re.sub(r"\[\^177-\d+\]", " ", text)
words = re.findall(r"[A-Za-z0-9\u00C0-\u024F'\u00B7.,;:()\u2013-]+", text)
words = [w for w in words if re.search(r"[A-Za-z0-9]", w)]
print("words in text (no notes, no displays): %d" % len(words))
nwords_notes = len(re.findall(r"\S+", notes))
print("words in notes: %d" % nwords_notes)
if not (3000 <= len(words) <= 5000):
    # The brief gives 3,000 to 5,000 words as a target, "completeness first":
    # reported, not a failure.
    print("NOTE: word count %d is outside the target 3000-5000" % len(words))

for f in fails:
    print("FAIL:", f)
assert not fails
print("PASS")
