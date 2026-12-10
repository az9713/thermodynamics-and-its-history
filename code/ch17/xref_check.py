"""Cross-reference check of ch17/chapter17.md.
Usage (from ROOT): python code/ch17/xref_check.py
Checks: (1) every \\tag{17.n} is unique; (2) every (17.n) cited in the text is a tag;
(3) every flag "(proved in §17.k ...)" / "(defined in §17.k ...)" next to a number (17.n)
points to the block of 17.k (CH17-FRAME.md, Part 3.1); (4) every [^x] used is defined
once and every definition is used; (5) no forbidden phrase outside quoted text.
HTML comments are removed before the scan. Prints PASS or the failures.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
raw = (ROOT / "ch17" / "chapter17.md").read_text(encoding="utf-8")
text = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
fails = []

def num(s):  # "17.19a" -> (19, "a")
    m = re.match(r"17\.(\d+)([a-z]?)$", s)
    return int(m.group(1)), m.group(2)

# (1) tags
tags = re.findall(r"\\tag\{(17\.\d+[a-z]?)\}", text)
dup = sorted({t for t in tags if tags.count(t) > 1})
if dup: fails.append(f"duplicate tags: {dup}")
tagset = set(tags)

# (2) citations
body = re.sub(r"\\tag\{17\.\d+[a-z]?\}", "", text)
cited = set(re.findall(r"\((17\.\d+[a-z]?)\)", body))
missing = sorted(cited - tagset, key=num)
if missing: fails.append(f"cited but not tagged: {missing}")

# (3) flags
BLOCK = {1: (1, 19), 2: (20, 39), 3: (40, 59), 4: (60, 79), 5: (80, 99), 6: (100, 129), 7: (130, 149), 8: (150, 169)}
nflags = 0
for m in re.finditer(r"\((?:proved|defined|derived) in §17\.(\d)([^)]*)\)", body):
    k = int(m.group(1)); nflags += 1
    inside = re.findall(r"17\.(\d+)", m.group(2))
    before = re.findall(r"\(17\.(\d+)[a-z]?\)", body[max(0, m.start() - 25):m.start()])
    nums = [int(x) for x in inside] or [int(x) for x in before[-1:]]
    for n in nums:
        lo, hi = BLOCK[k]
        if not lo <= n <= hi:
            fails.append(f"flag §17.{k} next to (17.{n}), outside block {lo}-{hi}: ...{body[max(0,m.start()-40):m.end()]}...")

# (3b) "(17.n) of §17.k", "(17.n) (§17.k)", "§17.k, (17.n)", "§17.k, eq. (17.n)": n in the block of k
pat = (r"\(17\.(\d+)[a-z]?\),? (?:of|in) §17\.(\d)|\(17\.(\d+)[a-z]?\) \(§17\.(\d)\)"
       r"|§17\.(\d), \(17\.(\d+)[a-z]?\)|§17\.(\d), eq\. \(17\.(\d+)\)")
for m in re.finditer(pat, body):
    g = m.groups()
    for n_, k_ in [(g[0], g[1]), (g[2], g[3]), (g[5], g[4]), (g[7], g[6])]:
        if n_:
            nflags += 1
            lo, hi = BLOCK[int(k_)]
            if not lo <= int(n_) <= hi:
                fails.append(f"section reference outside block: {m.group(0)}")

# (4) notes
defs = re.findall(r"^\[\^([^\]]+)\]:", text, flags=re.M)
uses = re.findall(r"\[\^([^\]]+)\](?!:)", text)
d2 = sorted({d for d in defs if defs.count(d) > 1})
if d2: fails.append(f"notes defined twice: {d2}")
undef = sorted(set(uses) - set(defs))
if undef: fails.append(f"notes used, not defined: {undef}")
unused = sorted(set(defs) - set(uses))
if unused: fails.append(f"notes defined, not used: {unused}")

# (5) forbidden phrases, outside quotes
FORB = ["it can be shown", "it is easy to see", "obviously", "clearly", "see another book", "left as an exercise"]
quote_re = re.compile(r'"[^"\n]*"|„[^“\n]*“|»[^«\n]*«|“[^”\n]*”')
unquoted = quote_re.sub(" ", text)
excluded = []
for ph in FORB:
    for m in re.finditer(re.escape(ph), unquoted, flags=re.I):
        fails.append(f"forbidden phrase '{ph}': ...{unquoted[max(0,m.start()-60):m.end()+20]}...")
    for q in quote_re.findall(text):
        if ph in q.lower():
            excluded.append(f"'{ph}' inside a quote: {q[:90]}")

print(f"tags {len(tags)}, cited numbers {len(cited)}, flags {nflags}, note definitions {len(defs)}, note uses {len(uses)}")
for e in excluded: print("excluded (quoted text):", e)
if fails:
    for f in fails: print("FAIL:", f)
    sys.exit(1)
print("PASS")
