"""Episode 17.1: check of the file ch17/ep171.md (frame Part 3.3, repeated by the writer).

Checks: every \\tag is inside the block (17.1)-(17.19) of frame 3.1 (letters
allowed only on 17.19); no tag twice; the fixed numbers of frame Part 4.1 are
present; every [^171-n] used is defined and every definition is used; every
"code:" path exists; forbidden phrases outside quotes; the word count of the
prose (LaTeX, comments and notes not counted). Prints PASS.
Run: python code/ch17/ep171_check_file.py
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
text = open(os.path.join(ROOT, "ch17", "ep171.md"), encoding="utf8").read()
fails = []

tags = re.findall(r"\\tag\{17\.(\d+)([a-z]?)\}", text)
nums = [int(n) for n, _ in tags]
for n, letter in tags:
    if not (1 <= int(n) <= 19) or (letter and int(n) != 19):
        fails.append("tag out of block: 17.%s%s" % (n, letter))
if len(nums) != len(set(nums)):
    fails.append("a tag is used twice")
fixed = {1, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 18, 19}
missing = fixed - set(nums)
if missing:
    fails.append("fixed numbers missing: %s" % sorted(missing))
print("tags:", ", ".join("17.%d" % n for n in nums))

body, _, notes = text.partition("\n---\n")
used = set(re.findall(r"\[\^(171-\d+)\](?!:)", body))
defined = set(re.findall(r"^\[\^(171-\d+)\]:", notes, flags=re.M))
if used - defined:
    fails.append("notes used, not defined: %s" % sorted(used - defined))
if defined - used:
    fails.append("notes defined, not used: %s" % sorted(defined - used))
print("notes used %d, defined %d" % (len(used), len(defined)))

for path in set(re.findall(r"code: (code/ch17/[\w./]+\.py)", text)):
    if not os.path.exists(os.path.join(ROOT, path)):
        fails.append("missing script " + path)

no_quotes = re.sub(r"\"[^\"]*\"", "", body)
for bad in ("it can be shown", "it is easy to see", "obviously", "see another book", "clearly"):
    if bad in no_quotes.lower():
        fails.append("forbidden phrase outside a quote: " + bad)

prose = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
prose = re.sub(r"\$\$.*?\$\$", " ", prose, flags=re.S)
prose = re.sub(r"\$[^$]*\$", " ", prose)
words = re.findall(r"[A-Za-z\u00C0-\u024F][A-Za-z\u00C0-\u024F'\-]*", prose)
all_words = len(re.findall(r"\S+", re.sub(r"<!--.*?-->", " ", body, flags=re.S)))
print("words of prose (no LaTeX, no notes): %d; tokens of the body with LaTeX: %d" % (len(words), all_words))
print("words of the notes: %d" % len(re.findall(r"\S+", notes)))

if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
