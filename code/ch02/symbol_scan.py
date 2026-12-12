"""Symbol scan of ch02/chapter02.md (adapted from code/ch01/symbol_scan.py; repair of 2026-12-11, review B, B4).

Run from ROOT: python -X utf8 code/ch02/symbol_scan.py

Lists every letter in the math of the episodes, the problems and the solutions (HTML comments, figures and
quotations removed) and checks N1 rule 1 as reworded in the repair: each letter is declared in N2 (whole chapter)
or in N6 for the section where it is used; a numeral or a word in the subscript names a case of a declared letter;
Blake's figure letters in section 2.10 and the operator letters (pi, d of a differential, Delta, delta, e, i, o, ell)
are allowed. Prints the undeclared uses, then PASS or FAIL.
"""
import re
import sys
from collections import defaultdict

PATH = "ch02/chapter02.md"
raw = open(PATH, encoding="utf-8").read()
text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), raw, flags=re.S)
text = re.sub(r"<figure.*?</figure>", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)  # captions: checked by hand
lines = text.split("\n")

GREEK = ("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi "
         "varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi "
         "Sigma Upsilon Phi Psi Omega ell").split()


def section_of_lines():
    sec, out = "head", []
    for l in lines:
        m = re.match(r"^## (2\.\d+)\b", l)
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
    s = re.sub(r"\\(?:text|textrm|operatorname|mathrm)\s*\{[^{}]*\}", " ", s)
    s = re.sub(r"\\mathrm\s*[A-Za-z]", " ", s)                         # upright letter: a column or a point of an author
    s = re.sub(r"\\begin\{array\}\{[lcr|]*\}", " ", s)
    s = re.sub(r"\\tag\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(?:begin|end)\{[A-Za-z*]+\}", " ", s)
    s = re.sub(r"\((?:M[+−-]|H|[FGA]\d|v|vi|i{1,3}|iv)\)", " ", s)     # labels (M+), (H), (F1), (v) ...
    s = re.sub(r"\b(?:ln|exp|log|max|min|sup|inf|lim)\b", " ", s)
    out, i = [], 0
    while i < len(s):
        c, key = s[i], None
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", s[i:])
            if not m:
                i += 2
                continue
            name, j = m.group(1), i + len(m.group(0))
            if name in GREEK:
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
            # a run of capitals of two or more letters is a segment of an author's figure (AD, BC, NO): skip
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


# ---- chapter 2: declared letters by section (N1 rule 1 as reworded in the repair of 2026-12-11)
nt0, nt1 = text.index("## Notation of the chapter"), text.index("## Not found")
notation = text[nt0:nt1]
n2 = notation[notation.index("### N2"):notation.index("### N3")]
n6 = notation[notation.index("### N6"):]
glob = set()
for row in n2.split("\n"):
    if row.startswith("| ") and not row.startswith("|---"):
        for mm in MATH.finditer(row.split("|")[1]):
            glob.update(tokens(mm.group(0)))
local = defaultdict(set)          # symbol -> sections
for row in n6.split("\n"):
    if row.startswith("| §"):
        cells = row.split("|")[1:]
        secs = re.findall(r"§(2\.\d+)", cells[0])
        for mm in MATH.finditer(cells[1]):
            for k in tokens(mm.group(0)):
                local[k].update(secs)
# letters that are operators, prefixes or an author's letters of a figure
OPS = {"\\pi", "d", "\\Delta", "\\delta", "e", "i", "o", "\\ell"} - set()
AUTHOR = {"K", "O", "M", "B", "a", "n", "m", "c", "r", "k"}   # Blake's ak, an, mn, AK, O in §2.10 (N6, last line)
# problems and solutions take the letters of the section they name
PROB = {"problems": None, "solutions": None}
fails = []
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
            if sub and re.fullmatch(r"\\|[0-9,]+|max|min|horse|mill|d,[0-9]+|[0-9]+|m|i", sub):
                key2 = b if sub not in ("d,1", "d,2") else "t_d"
                if key2 in glob or (sc in local.get(key2, set())) or (sc in PROB and key2 in local):
                    continue
            if sc in PROB:
                if key in local:
                    continue
            elif sc in local.get(key, set()):
                continue
            if sc == "2.10" and key in AUTHOR and re.search(r"\$(akcr|an/AN|mn|an|ak|AK|K|O)\$|\\$(?:ak|an|mn)", seg):
                continue
            fails.append(f"{key} in {sc}, line {ln}: {seg[:90]}")
for f in sorted(set(fails)):
    print(f)
print(len(set(fails)), "undeclared uses")
print("PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
