r"""Symbol scan of ch15/chapter15.md (adapted from code/ch14/symbol_scan.py).

Run from ROOT: python -X utf8 code/ch15/symbol_scan.py [FILE] [--inventory] [--declared] [--context]

Lists every letter in the math of the sections, the problems and the solutions (HTML comments, figures and
quotations removed) and checks N1 rule 1: each letter is declared in N2 (whole chapter) or in N6 for the
section where it is used; a numeral or a word in the subscript names a case of a declared letter; the
operator letters (pi, d of a differential, Delta, delta, i) are allowed; Euler's number is the upright \mathrm{e},
so an italic e that stands as Euler's number (e^x, 1/e) fails in every section; a script letter (mathcal A) is its
own letter (calA) and is never read as A. With --inventory it prints, for each undeclared letter, the sections
where it is used (the draft of N6); with --context it adds one example line for each. N6 has one row for the
letters of the points of the figures of the print (a to n) in four sections: that row relaxes the scan for those
letters in those sections (ASSEMBLY.md, section 6). Prints the undeclared uses, then PASS or FAIL.
"""
import re
import sys
from collections import defaultdict

_args = [a for a in sys.argv[1:] if not a.startswith("--")]
PATH = _args[0] if _args else "ch15/chapter15.md"      # a build in a scratch folder can be given
raw = open(PATH, encoding="utf-8").read()
text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), raw, flags=re.S)
text = re.sub(r"<figure.*?</figure>", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
lines = text.split("\n")

GREEK = ("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi "
         "varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi "
         "Sigma Upsilon Phi Psi Omega ell").split()


def section_of_lines():
    sec, out = "head", []
    for l in lines:
        m = re.match(r"^## (15\.\d+)\b", l)
        if m:
            sec = m.group(1)
        elif l.startswith("## "):
            sec = l[3:].strip().split()[0].lower()      # notation, not, problems, solutions
        out.append("notes" if l.startswith("[^") else sec)
    return out


SEC = section_of_lines()


def norm_sub(s):
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    s = re.sub(r"\\(?:rm|mathrm|text)\s*\{?([^{}]*)\}?", r"\1", s)
    return s.replace("{", "").replace("}", "").replace(" ", "")


def read_group(s, i):
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 0, i
        while j < len(s):
            depth += {"{": 1, "}": -1}.get(s[j], 0)
            if depth == 0:
                return s[i:j + 1], j + 1
            j += 1
        return s[i:], len(s)
    if s[i] == "\\":
        m = re.match(r"\\[A-Za-z]+|\\.", s[i:])
        return m.group(0), i + len(m.group(0))
    return s[i], i + 1


def tokens(math):
    s = math.strip("$")
    s = re.sub(r"\\mathcal\s*\{?([A-Za-z])\}?", lambda m: "\\cal" + m.group(1), s)   # \mathcal W is the letter calW, not W
    s = re.sub(r"\\(?:text|textrm|operatorname|mathrm|mathbf)\s*\{(?:[^{}]|\{[^{}]*\})*\}", " ", s)      # one level of nested braces: \text{0{,}37}
    s = re.sub(r"\\mathrm\s*[A-Za-z]", " ", s)
    s = re.sub(r"\\begin\{array\}\{[lcr|]*\}", " ", s)
    s = re.sub(r"\\tag\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(?:begin|end)\{[A-Za-z*]+\}", " ", s)
    s = re.sub(r"\\(?:tfrac|frac|dfrac)\s*\{\s*\d+\s*\}\s*\{\s*\d+\s*\}", " ", s)
    s = re.sub(r"\b(?:ln|exp|log|max|min|sup|inf|lim|sin|cos|tan|arg)\b", " ", s)
    out, i = [], 0
    while i < len(s):
        c, key = s[i], None
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", s[i:])
            if not m:
                i += 2
                continue
            name, j = m.group(1), i + len(m.group(0))
            if name in GREEK or re.fullmatch(r"cal[A-Z]", name):
                key = "\\" + name
            elif name == "rm":
                m2 = re.match(r"\s*[A-Za-z]+", s[j:])
                i = j + (len(m2.group(0)) if m2 else 0)
                continue
            else:
                i = j
                continue
            i = j
        elif c.isascii() and c.isalpha():
            m = re.match(r"[A-Z]{2,}", s[i:])
            if m:
                i += len(m.group(0))
                continue
            key, i = c, i + 1
        else:
            i += 1
            continue
        k = i
        while k < len(s) and s[k] in " '":
            k += 1
        if k < len(s) and s[k] == "_":
            grp, k2 = read_group(s, k + 1)
            key, i = key + "_" + norm_sub(grp), k2
        out.append(key)
    return out


MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]*?(?<!\\)\$", re.S)
QUOTE = re.compile(r'"[^"\n]*"|“[^”\n]*”')
offs = [0]
for l in lines:
    offs.append(offs[-1] + len(l) + 1)


def line_of(pos):
    lo, hi = 0, len(offs) - 1
    while lo < hi - 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if offs[mid] <= pos else (lo, mid)
    return lo


qspans = [(offs[i] + m.start(), offs[i] + m.end()) for i, l in enumerate(lines) for m in QUOTE.finditer(l)]
occ = defaultdict(lambda: defaultdict(list))
for m in MATH.finditer(text):
    ln = line_of(m.start())
    q = any(a <= m.start() < b for a, b in qspans)
    for key in tokens(m.group(0)):
        occ[key][SEC[ln]].append((ln + 1, q, m.group(0)))

# ---- declared letters
nt0, nt1 = text.index("## Notation of the chapter"), text.index("## Not found")
notation = text[nt0:nt1]
n2 = notation[notation.index("### N2"):notation.index("### N3")]
n6 = notation[notation.index("### N6"):] if "### N6" in notation else ""
glob = set()
for row in n2.split("\n"):
    if row.startswith("| ") and not row.startswith("|---"):
        for mm in MATH.finditer(row.split("|")[1]):
            glob.update(tokens(mm.group(0)))
glob |= {k.partition("_")[0] for k in list(glob) if "_" in k}      # a subscript of a declared letter names a case of it (rho_oxygen, m_A)
local = defaultdict(set)          # symbol -> sections
for row in n6.split("\n"):
    if row.startswith("| §"):
        cells = row.split("|")[1:]
        secs = re.findall(r"§(15\.\d+)", cells[0])
        for mm in MATH.finditer(cells[1]):
            for k in tokens(mm.group(0)):
                local[k].update(secs)
OPS = {"\\pi", "d", "\\Delta", "\\delta", "i"}      # e is NOT an operator letter: the italic e is the force of vapour (N2); Euler's number is the upright \mathrm{e} (N1 rule 8)
EULER = re.compile(r"(?<![A-Za-z\\])e\s*\^|1\s*/\s*e(?![A-Za-z])")      # an italic e used as Euler's number
for m in MATH.finditer(text):
    ln = line_of(m.start())
    if any(a <= m.start() < b for a, b in qspans) or SEC[ln] in ("notation", "head", "not"):
        continue
    if EULER.search(re.sub(r"\\mathrm\s*\{e\}", " ", m.group(0))):
        print(f"italic e as Euler's number in {SEC[ln]}, line {ln + 1}: {m.group(0)[:90]}")
        print("FAIL")
        sys.exit(1)
PROB = {"problems", "solutions"}
fails = []
inv = defaultdict(lambda: defaultdict(int))
ctx = {}
for key, bysec in occ.items():
    for sc, lst in bysec.items():
        if sc in ("notation", "notes", "not", "head"):
            continue
        for ln, q, seg in lst:
            if q:
                continue
            if key in glob or key in OPS:
                continue
            b, _, sub = key.partition("_")
            if sub or key.endswith("_"):
                key2 = b
                if key2 in glob or (sc in local.get(key2, set())) or (sc in PROB and key2 in local):
                    continue
            if sc in PROB:
                if key in local:
                    continue
            elif sc in local.get(key, set()):
                continue
            fails.append(f"{key} in {sc}, line {ln}: {seg[:90]}")
            inv[key][sc] += 1
            ctx.setdefault((key, sc), (ln, seg))
if "--declared" in sys.argv:
    for key in sorted(glob):
        bys = {s: len([1 for _, q, _ in lst if not q]) for s, lst in occ.get(key, {}).items() if s not in ("notation", "notes", "head", "not")}
        print(key, dict(sorted(bys.items(), key=lambda x: (x[0] in PROB, x[0]))))
    sys.exit(0)
if "--inventory" in sys.argv:
    for key in sorted(inv):
        print(key, {s: n for s, n in sorted(inv[key].items())})
        if "--context" in sys.argv:
            for s in sorted(inv[key]):
                ln, seg = ctx[(key, s)]
                l = lines[ln - 1]
                i = max(l.find(seg[:40]), 0)
                print(f"    [{s}] line {ln}: ...{l[max(0, i - 140):i + len(seg) + 30]}")
else:
    for f in sorted(set(fails)):
        print(f)
print(len(set(fails)), "undeclared uses")
print("PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
