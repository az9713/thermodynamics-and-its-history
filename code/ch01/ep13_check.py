# code/ch01/ep13_check.py -- the check of CH01-FRAME.md Part 3.3, repeated on ch01/ep13.md.
# Checks: each [^13-n] used has one definition and each definition is used; each definition
# has a type letter D, R or H and a label IMG, OCR, REC or SEC; each \tag{1.k} is in the block
# (1.30) to (1.39) and appears once; the fixed numbers (1.30), (1.31), (1.32) are present;
# each status label in square brackets on a numbered statement begins with a label of the brief;
# numbered results appear in increasing order; word count (notes and comments not counted).
# Run:  python -X utf8 code/ch01/ep13_check.py      (prints PASS at the end)
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
text = io.open(os.path.join(ROOT, "ch01", "ep13.md"), encoding="utf-8").read()

LABELS = ["definition", "model of the time, later rejected", "axiom", "assumption",
          "exact theorem with its conditions", "approximation with its range",
          "derivation inside the model", "derivation with data of other persons", "measured finding",
          "historical claim", "open or not found", "comparison by this book", "reconstruction by this book"]
n = 0


def check(cond, label):
    global n
    assert cond, "FAILED: " + label
    n += 1


lines = text.split("\n")
defs = {}
body = []
for ln in lines:
    m = re.match(r"^\[\^(13-\d+)\]: (.*)$", ln)
    if m:
        check(m.group(1) not in defs, "one definition for " + m.group(1))
        defs[m.group(1)] = m.group(2)
    else:
        body.append(ln)
body_text = "\n".join(body)
used = set(re.findall(r"\[\^(13-\d+)\]", body_text))
check(used == set(defs), "notes used = notes defined: missing %s, unused %s"
      % (sorted(used - set(defs)), sorted(set(defs) - used)))
nums = sorted(int(k.split("-")[1]) for k in defs)
check(nums == list(range(1, len(nums) + 1)), "notes numbered 1..N")
for k, v in defs.items():
    check(re.search(r"Type [DRH]\b", v) is not None, "type letter in " + k)
    check(re.search(r"\b(IMG|OCR|REC|SEC)\b", v) is not None, "reading label in " + k)
print("notes: %d defined, all used, each with a type letter and a reading label" % len(defs))

tags = re.findall(r"\\tag\{(1\.\d+)\}", text)
check(len(tags) == len(set(tags)), "no tag twice")
for t in tags:
    k = int(t.split(".")[1])
    check(30 <= k <= 39, "tag in block: " + t)
print("tags:", tags)

# numbered statements: bold (1.3k), Statement (1.3k), Lemma (1.3k)
stated = re.findall(r"(?:\*\*|Statement |Lemma )\(1\.(3\d)\)", body_text)
order = []
for s in stated:
    if s not in order:
        order.append(s)
check(order == sorted(order, key=int), "numbered results in increasing order: %s" % order)
for k in ("30", "31", "32"):
    check(k in order, "fixed number (1.%s) present" % k)
check([int(x) for x in order] == list(range(30, 30 + len(order))), "numbers used without a gap")
print("numbered results in order:", ["(1.%s)" % x for x in order])

# status label on each statement line
for ln in body:
    m = re.search(r"(?:\*\*|\*\*Statement |\*\*Lemma )\(1\.(3\d)\)", ln)
    if m and (ln.startswith("**")):
        lab = re.search(r"\[([^\]]+)\]", ln)
        check(lab is not None, "status label on the line of (1.%s)" % m.group(1))
        check(any(lab.group(1).startswith(L) for L in LABELS), "label of the brief at (1.%s): %s"
              % (m.group(1), lab.group(1)))
print("each numbered statement line carries a status label of the brief")

for bad in ("it can be shown", "it is easy to see", "obviously", "see another book"):
    check(bad not in text.lower(), "forbidden phrase: " + bad)
check(text.count("## 1.3 ") == 1 and all(h in text for h in ("### Situation", "### Work", "### Consequence")),
      "episode form")

prose = re.sub(r"<!--.*?-->", " ", body_text, flags=re.S)
prose = re.sub(r"\$\$.*?\$\$", " ", prose, flags=re.S)
prose = re.sub(r"\[\^13-\d+\]", " ", prose)
words = re.findall(r"[A-Za-zÀ-ÿæœÆŒũ'’]+", prose)
print("words (body, notes and comments not counted, display math removed): %d" % len(words))
notes_words = len(re.findall(r"[A-Za-zÀ-ÿæœÆŒũ'’]+", " ".join(defs.values())))
print("words in the notes: %d" % notes_words)
print("\n%d checks. PASS" % n)
