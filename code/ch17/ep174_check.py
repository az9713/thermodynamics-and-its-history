"""Episode 17.4: form check of ch17/ep174.md (frame Part 3.3 rule for episode writers).

Checks: each \\tag is in the block (17.60)-(17.79) and used once; the fixed numbers of
frame Part 4.4 are present; each note marker [^174-n] has one definition and each
definition is used; cited numbers of other episodes are fixed numbers of the frame;
no forbidden phrase; no HTML except comments; word count of the text without notes.
Run: python code/ch17/ep174_check.py
"""
import re
import pathlib

root = pathlib.Path(__file__).resolve().parents[2]
text = (root / "ch17" / "ep174.md").read_text(encoding="utf-8")
frame = (root / "ch17" / "CH17-FRAME.md").read_text(encoding="utf-8")
ok = True


def fail(msg):
    global ok
    ok = False
    print("FAIL:", msg)


tags = re.findall(r"\\tag\{17\.(\d+)([a-z]?)\}", text)
nums = [int(n) for n, _ in tags]
print("tags:", ["17.%d" % n for n in nums])
for n in nums:
    if not 60 <= n <= 79:
        fail("tag 17.%d outside the block" % n)
if len(nums) != len(set(nums)):
    fail("a tag is used twice")
if nums != sorted(nums):
    fail("tags not in order of appearance")
fixed = [60, 61, 62, 63, 64, 65, 66, 67, 68, 70, 72, 73, 74, 75]
for n in fixed:
    if n not in nums:
        fail("fixed number 17.%d missing" % n)

body, _, notes = text.partition("<!-- Notes of episode 17.4 -->")
used = set(re.findall(r"\[\^(174-\d+)\](?!:)", body))
defined = re.findall(r"^\[\^(174-\d+)\]:", notes, flags=re.M)
if len(defined) != len(set(defined)):
    fail("a note is defined twice")
for u in used - set(defined):
    fail("note %s used, not defined" % u)
for d in set(defined) - used:
    fail("note %s defined, not used" % d)
print("notes used %d, defined %d" % (len(used), len(defined)))

# numbers of other blocks cited in the text must be fixed numbers of the frame
fixed_frame = set(re.findall(r"^\| \*{0,2}\((17\.\d+)\)", frame, flags=re.M))
fixed_frame |= set(re.findall(r"\((17\.\d+)\), \((17\.\d+)\)", frame) and
                   [x for pair in re.findall(r"\((17\.\d+)\), \((17\.\d+)\)", frame) for x in pair])
cited = set(re.findall(r"\((17\.\d+)\)", body))
for c in sorted(cited):
    n = int(c.split(".")[1])
    if 60 <= n <= 79:
        continue
    if c not in fixed_frame:
        fail("cited %s is not a fixed number of the frame" % c)
print("cited numbers of other episodes:", sorted(c for c in cited if not 60 <= int(c.split('.')[1]) <= 79))

for bad in ("it can be shown", "it is easy to see", "obviously", "see another book", "clearly"):
    if bad in text.lower():
        fail("forbidden phrase: " + bad)
html = re.findall(r"<(?!!--)[a-zA-Z/][^>]*>", text)
if html:
    fail("HTML outside comments: %s" % html[:3])

plain = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
plain = re.sub(r"\$\$.*?\$\$", " ", plain, flags=re.S)
plain = re.sub(r"\$[^$]*\$", " ", plain)
words = len(re.findall(r"[A-Za-zÄÖÜäöüß0-9][\w'’,.\-]*", plain))
print("words of the text (notes, comments and formulas not counted): %d" % words)
note_words = len(re.findall(r"[A-Za-zÄÖÜäöüß]+", notes))
print("words of the notes: %d" % note_words)
assert ok
print("PASS")
