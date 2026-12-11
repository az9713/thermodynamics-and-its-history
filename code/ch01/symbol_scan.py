"""Symbol scan of ch01/chapter01.md (adapted from code/ch17/symbol_scan.py).

Run from ROOT: python code/ch01/symbol_scan.py [--list]

1. Lists every symbol in the math of the chapter ($...$ and $$...$$, HTML comments removed): a Latin or
   Greek letter with its subscript (the letters inside a subscript are part of the symbol). Math inside
   a quotation ("...") is counted apart: a quote keeps the author's letters.
2. Checks one symbol, one meaning (Notation, N1, rule 1):
   (a) REGISTRY: each letter whose meaning the reviews found doubled has one meaning and the sections
       where it may occur; a use in another section is a failure;
   (b) each bare letter or subscripted symbol used outside quotes in the episodes, the problems and the
       solutions is declared in N2 or N7, or is an operator letter, or a local letter of one proof (LOCAL);
   (c) each registry symbol has exactly one row in N2 or N7 (first column);
   (d) the old forms that the repair of 2026-12-11 renamed are absent from the math.
Prints the list with --list, then PASS or the failures.
"""
import re
import sys
from collections import defaultdict

PATH = "ch01/chapter01.md"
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
        m = re.match(r"^## (1\.\d)\b", l)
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

ORDER = ["head", "1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "1.8", "notation", "not", "problems", "solutions", "notes"]
EP = {"1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "1.8", "problems", "solutions"}
base = lambda k: k.split("_", 1)[0]

nt0, nt1 = text.index("## Notation of the chapter"), text.index("## Not found")
notation = text[nt0:nt1]
n2 = notation[notation.index("### N2"):notation.index("### N3")]
n7 = notation[notation.index("### N7"):]
declared, first_col = set(), defaultdict(int)
for tab in (n2, n7):
    for row in tab.split("\n"):
        if row.startswith("| ") and not row.startswith("|---"):
            cells = row.split("|")[1:]
            for n_, cell in enumerate(cells):
                for mm in MATH.finditer(cell):
                    ks = tokens(mm.group(0))
                    declared.update(ks)
                    if n_ == 0:
                        for k in set(ks):
                            first_col[k] += 1

FAIL = []
ALL = {"notation", "not", "notes", "head"}
# (a) registry: symbol -> (one meaning, sections where it may occur outside quotes)
REG = {
    "a": ("mass that the metal takes from inside the vessel (N7)", {"1.6"}),
    "\\alpha": ("cross-section of a thin column, local (N7)", {"1.3", "1.5"}),
    "A": ("none: N1 rule 1 forbids capital A to E as a symbol", set()),
    "g": ("acceleration of gravity (N2)", {"1.5"}),
    "\\chi": ("the quadratic of (1.134), local (N7)", {"1.7"}),
    "x": ("Mariotte's increase of the air (N2)", {"1.7", "problems", "solutions"}),
    "t": ("1/k in the lemma (logarithm), local (N7)", {"1.5"}),
    "\\theta_k": ("the four inputs of the proof of (1.46), local (N7)", {"1.4"}),
    "S_m": ("harmonic number (N7)", {"1.5"}),
    "S_N-1": ("harmonic number (N7)", {"1.5"}),
    "S_N": ("harmonic number (N7)", {"1.5"}),
    "H": ("none of its own: the hypothesis is the label (H), H_0 is the height", set()),
    "H_m": ("old name of S_m", set()),
    "\\mu": ("denominator of the last printed fraction, local (N7)", {"1.5"}),
    "s_1": ("term of a proportion, local (N7)", {"1.2", "1.7"}),
    "b": ("first-order bound on a residual (N7)", {"1.4", "1.5", "problems", "solutions"}),
    "c": ("height of the column in the bottle's tube (N7)", {"1.7"}),
    "d": ("depth of immersion (N2), or the d of a differential", {"1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "1.8", "problems", "solutions"}),
    "L": ("whole length of a straight tube (N2)", {"1.7", "problems", "solutions"}),
    "K": ("number of readings of the lemma (1.37), local (N7)", {"1.3"}),
    "\\delta": ("prefix of a bound, \\delta h etc. (N5)", {"1.2", "1.4", "1.5", "1.6", "1.7", "problems", "solutions"}),
    "\\Delta": ("prefix of a difference or an increment", {"1.2", "1.3", "1.5", "1.6", "1.7", "problems", "solutions"}),
    "q": ("push of the outer air on an open surface (N7)", {"1.3", "1.7", "problems", "solutions"}),
}
for key, (meaning, own) in REG.items():
    for s_, lst in occ.get(key, {}).items():
        for ln, q, seg in lst:
            if q or s_ in own or s_ in ALL:
                continue
            FAIL.append(f"(a) {key} ({meaning}) used in {s_}, line {ln}: {seg[:90]}")
# (b) every bare letter and subscripted symbol of the episodes is declared
OPERATORS = {"d": "differential", "e": "base of the natural logarithm", "\\pi": "the number pi", "i": "an index",
             "j": "an index", "k": "an index", "\\infty": "-"}
LOCAL = {
    "f": "auxiliary function (N7)",
    "s": "variable of integration (proofs of the lemma and of (a), §1.5)",
    "u": "N7", "w": "N7", "y": "N7", "\\xi": "N7", "\\lambda": "N7", "\\psi": "N7", "\\nu": "N7",
    "\\kappa": "N7", "\\zeta": "N7", "\\eta": "N7", "\\varphi": "N7", "\\varpi": "N7", "\\epsilon": "N2",
    "m": "mass in the units of §1.6 (N2: m_0)", "\\ell": "the extension of a slice (N2: ell_n)",
    "V_pred": "1.2: the volume predicted, defined in its sentence", "h_start": "1.1: the first reading, defined in its display",
    "h_end": "1.1: the last reading, defined in its display", "\\tau": "N7", "W": "N7 (W_1, W_2)", "Z": "N2", "P": "N7", "M": "-",
}
undeclared = defaultdict(set)
for key, d in occ.items():
    for s_, lst in d.items():
        if s_ not in EP or all(q for _, q, _ in lst):
            continue
        b_ = base(key)
        if key in declared or key in OPERATORS or key in LOCAL or key in REG:
            continue
        sub = key.split("_", 1)[1] if "_" in key else ""
        if sub and (b_ in declared or b_ + "_0" in declared or b_ in LOCAL or b_ + "_n" in declared) and \
                re.fullmatch(r"[0-9+\-]+|[ijknNPmrsRVK]|[ijkn][+\-]1|N-[0-9n]|top|Hg|\\mathrm\w*|[0-9]+[a-z]?|r|w|ad", sub):
            continue
        undeclared[key].add(s_)
for key, ss in sorted(undeclared.items()):
    lns = sorted({ln for s_ in ss for ln, q, _ in occ[key][s_] if not q})[:6]
    FAIL.append(f"(b) symbol {key} used in {sorted(ss)} (lines {lns}) outside quotes, not declared in N2/N7, LOCAL or OPERATORS")
# (c) one row each in N2 or N7
for key in ("a", "\\alpha", "\\chi", "x", "t", "\\theta_k", "S_m", "\\mu", "s_1", "b", "c", "K", "q", "L", "g"):
    if first_col.get(key, 0) != 1:
        FAIL.append(f"(c) {key} has {first_col.get(key, 0)} rows in the first column of N2/N7 (one is required)")
# (d) old forms absent
OLD = [r"g\(V\)", r"g\(\\eta", r"H_m\b", r"H_\{N-1\}", r"H_0H_N", r"cross-section \$A\$", r"cross-section \$a\$",
       r"\$a : b = c : d\$", r"a\\,\\tfrac bq", r"\\partial x_k", r"Put \$x = 1/k", r"\(V_k, h_k\)"]
for pat in OLD:
    for mm in re.finditer(pat, text):
        FAIL.append(f"(d) old form {pat} at line {line_of(mm.start()) + 1}")

if "--list" in sys.argv:
    for key in sorted(occ, key=lambda k: (base(k).lstrip("\\").lower(), k)):
        parts = [f"{s_}:{len(occ[key][s_])}{'q' if all(q for _, q, _ in occ[key][s_]) else ''}" for s_ in ORDER if occ[key].get(s_)]
        print(f"{key:<16} {' '.join(parts)}")
print(f"symbols {len(occ)}; declared in N2/N7 {len(declared)}; registry {len(REG)}")
if FAIL:
    for f in FAIL:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
