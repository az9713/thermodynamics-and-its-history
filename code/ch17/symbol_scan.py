"""Symbol scan of ch17/chapter17.md.

Run from ROOT: python code/ch17/symbol_scan.py [--list]

1. Lists every single-letter symbol in the math of the chapter ($...$ and $$...$$),
   with the sections where it occurs. A symbol is a Latin or Greek letter, with its
   alphabet (italic, upright \\mathrm, \\mathcal, \\mathfrak) and its subscript; the
   letters inside a subscript are part of the symbol, not symbols of their own.
   Math inside a quotation ("...") is counted apart: a quote keeps the author's letters.
2. Checks the notation: (a) each letter that the chapter declares in its notation
   tables N2 and N5 is used only in the sections that the table CHECK below allows
   (one meaning; other uses only in copies of an author's equations, on lines named
   in COPY); (b) each bare letter used outside quotes in the sections 17.1 to 17.8,
   the problems and the solutions is declared in N2 or N5 or in the text as a local
   letter of a proof (LOCAL below names the place of the declaration), or is an
   operator letter (d of a differential, O and o of orders).
Prints the list with --list, then PASS or the failures.
"""
import re
import sys
from collections import defaultdict

PATH = "ch17/chapter17.md"
raw = open(PATH, encoding="utf-8").read()
text = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), raw, flags=re.S)
lines = text.split("\n")

GREEK = ("alpha beta gamma delta epsilon varepsilon zeta eta theta vartheta iota kappa lambda mu nu xi pi "
         "varpi rho varrho sigma varsigma tau upsilon phi varphi chi psi omega Gamma Delta Theta Lambda Xi Pi "
         "Sigma Upsilon Phi Psi Omega").split()

# ---------------------------------------------------------------- sections
def section_of_lines():
    sec, out = "head", []
    for l in lines:
        m = re.match(r"^## (17\.\d)\b", l)
        if m:
            sec = m.group(1)
        elif l.startswith("## "):
            sec = l[3:].strip().split()[0].lower()      # notation, not, problems, solutions
        if l.startswith("[^"):
            out.append("notes")
        else:
            out.append(sec)
    return out


SEC = section_of_lines()

# ---------------------------------------------------------------- tokenizer
SUB_RM = re.compile(r"\\(?:rm|mathrm|text|textrm|operatorname)\s*\{?([^{}]*)\}?")


def norm_sub(s):
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        s = s[1:-1]
    s = re.sub(r"\{\\rm\s*([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\rm\s*", "", s)
    s = s.replace("{", "").replace("}", "").replace(" ", "")
    return s


def read_group(s, i):
    """read a TeX group or a single token at s[i]; return (content, new index)"""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        depth, j = 0, i
        while j < len(s):
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
                if depth == 0:
                    return s[i:j + 1], j + 1
            j += 1
        return s[i:], len(s)
    if s[i] == "\\":
        m = re.match(r"\\[A-Za-z]+|\\.", s[i:])
        return m.group(0), i + len(m.group(0))
    return s[i], i + 1


def tokens(math):
    """yield symbol keys of one math segment"""
    s = math.strip("$")
    # remove text-like groups entirely
    s = re.sub(r"\\(?:text|textrm|operatorname|mathrm\{(?:Log|log|const)\})\s*\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(?:tag|label|xrightarrow|dfrac|frac|tfrac|sqrt)\b", lambda m: " " + m.group(0) + " ", s)
    s = re.sub(r"\\tag\{[^{}]*\}", " ", s)
    s = re.sub(r"\\(?:begin|end)\{[A-Za-z*]+\}", " ", s)          # environments
    s = re.sub(r"\\q?quad\s*\([a-z]\)", " ", s)                       # an author's equation label, (e), (f)
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        key = None
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+)", s[i:])
            if not m:
                i += 2
                continue
            name = m.group(1)
            j = i + len(m.group(0))
            if name in GREEK:
                key = "\\" + name
            elif name in ("mathcal", "mathfrak", "mathbb", "mathrm"):
                grp, j = read_group(s, j)
                inner = grp.strip("{}").strip()
                if name == "mathrm":
                    # upright labels: one key per letter group (points of a figure)
                    if re.fullmatch(r"[A-Za-z]+", inner) and inner not in ("Log", "log", "const", "d"):
                        key = "rm:" + inner
                    i = j
                    if key:
                        out.append(key)
                    continue
                if re.fullmatch(r"[A-Za-z]", inner):
                    key = f"{name[4:]}:{inner}"
                else:
                    i = j
                    continue
            elif name in ("rm",):
                # {\rm xxx}: skip the word
                m2 = re.match(r"\s*[A-Za-z]+", s[j:])
                j += len(m2.group(0)) if m2 else 0
                i = j
                continue
            else:
                i = j
                continue
            i = j
        elif c.isalpha() and c.isascii():
            key = c
            i += 1
        elif c in "𝔨":
            key = "frak:k"
            i += 1
        else:
            i += 1
            continue
        # subscript
        k = i
        while k < len(s) and s[k] == " ":
            k += 1
        # primes and superscript stars do not change the symbol
        if k < len(s) and s[k] == "_":
            grp, k2 = read_group(s, k + 1)
            sub = norm_sub(grp)
            key = key + "_" + sub
            i = k2
        out.append(key)
    return out


MATH = re.compile(r"\$\$.*?\$\$|\$[^$\n]*\$", re.S)
QUOTE = re.compile(r'"[^"\n]*"|„[^“\n]*“|“[^”\n]*”')

occ = defaultdict(lambda: defaultdict(list))      # key -> section -> [(line, quoted)]
offs = [0]
for l in lines:
    offs.append(offs[-1] + len(l) + 1)


def line_of(pos):
    lo, hi = 0, len(offs) - 1
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if offs[mid] <= pos:
            lo = mid
        else:
            hi = mid
    return lo


qspans = []
for i, l in enumerate(lines):
    for m in QUOTE.finditer(l):
        qspans.append((offs[i] + m.start(), offs[i] + m.end()))


def in_quote(pos):
    return any(a <= pos < b for a, b in qspans)


for m in MATH.finditer(text):
    ln = line_of(m.start())
    q = in_quote(m.start())
    for key in tokens(m.group(0)):
        occ[key][SEC[ln]].append((ln + 1, q, m.group(0)))

ORDER = ["head", "17.1", "17.2", "17.3", "17.4", "17.5", "17.6", "17.7", "17.8",
         "notation", "not", "problems", "solutions", "notes"]


def secs(key, quoted=None):
    return [s for s in ORDER if any(quoted is None or q == quoted for _, q, _ in occ[key].get(s, []))]


def base(key):
    return key.split("_", 1)[0]


# ---------------------------------------------------------------- the notation tables
nt0 = text.index("## Notation of the chapter")
nt1 = text.index("## Not found")
notation = text[nt0:nt1]
declared = set()
for row in notation.split("\n"):
    if row.startswith("| ") and not row.startswith("|---"):
        for cell in row.split("|")[1:]:              # the chapter column and the authors' columns
            for mm in MATH.finditer(cell):
                declared.update(tokens(mm.group(0)))
        # rows like "(H1) to (H5)" declare labels, not letters
declared_bases = {base(k) for k in declared}

FAIL = []

# ---------------------------------------------------------------- (a) one meaning: the letters of the reviews
# key -> (meaning; sections where it is the chapter's own letter; sections where it occurs only in
#         copies of an author's equations or in mentions of an author's letter; line markers of single mentions)
# Each pair of sets was fixed by reading every occurrence that the --list output shows (final repair pass).
ALL_TEXT = {"notation", "not", "notes"}
CHECK = {
    "\\lambda": ("total heat (N2)", {"head", "17.1", "17.2", "17.4", "17.5", "17.8", "problems", "solutions"},
                 set(), ["\\gamma"]),     # 17.6: Thomson's lambda = sigma, only on lines that also print his gamma (N2 note)
    "\\Lambda": ("scale factor of an engine or of a mass (N5)", {"17.6", "17.7"}, set(), []),
    "\\tau": ("none of the chapter's own (N2 note on tau)", set(),
              {"17.1", "17.5", "17.7", "17.2", "17.3"},       # Rankine's copies; Clausius's quotes and mentions
              ["Thomson writes $\\tau$"]),                  # 17.6: one mention of Thomson's letter
    "X": ("a machine that violates (Ax-C) (N5)", {"17.6"}, set(), []),
    "Y": ("a machine that violates (Ax-T) (N5)", {"17.6"}, set(), []),
    "\\Theta": ("(T/p) dp/dt on the line of saturation (N5)", {"17.1", "17.5"}, set(), []),
    "\\Xi": ("the bracket of (17.22), local (N5)", {"17.4"}, set(), []),
    "g": ("acceleration of gravity (N5)", {"17.1", "17.8"}, set(), []),
    "F": ("W/Q_1 of a reversible engine (N5)", {"17.3", "17.6"}, set(), []),
    "P": ("coefficient of the 1-form of 17.6 (N5)", {"17.6"}, {"17.1", "17.5", "17.7"}, []),   # Rankine's pressure P
    "e": ("Clausius's base of logarithms (N2), mentioned only", set(), set(), ["He prints (26.) with"]),
    "B": ("Clausius's function of integration B(t) of (IIc.) (N2)", {"17.4"}, set(),
          ["his bodies $A$ and $B$", "his bodies $A$, $B$", "his engines $A$, $B$"]),
    "m": ("no meaning of the chapter's own: Clausius's mass (N2, row x) and Rankine's weight of vapour (N2, row x)",
          set(), {"17.1", "17.2", "17.4", "17.5"}, []),
    "\\Delta": ("an increment", {"17.1", "17.2", "17.3", "17.4", "17.5", "17.6", "17.7"}, set(), []),
    "G": ("coefficient of dt of the 1-form of 17.6 (N5)", {"17.6"}, set(), []),
    "c": ("no meaning of the chapter's own: Clausius's and Thomson's specific heat of the liquid (N2: c_liq) "
          "and Clausius's c_v of a gas (N2: c_v)", set(), {"head", "17.2", "17.4", "17.5", "17.8"},
          ["Thomson", "D14.3", "\\&c."]),
    "k": ("c_p/c_v (N2)", {"head", "17.1", "17.2", "17.4", "17.7", "problems", "solutions"},
          set(), ["S-T", "his $k$", "Thomson's $k$", "(26.)", "his constant $k$"]),
}
for key, (meaning, own, copy_secs, marks) in CHECK.items():
    for s, lst in occ.get(key, {}).items():
        for ln, q, seg in lst:
            if q or s in own or s in copy_secs or s in ALL_TEXT:
                continue
            if any(c in lines[ln - 1] for c in marks):
                continue
            FAIL.append(f"{key} ({meaning}) used in §{s}, line {ln}: {seg[:90]}")

# every symbol of N5 is used, outside quotes, only in the sections that its N5 rows name; a row names a
# section by "§17.k", "Problem 17.k", "Solution 17.k". A letter that N2 declares (any column: the chapter's
# letter or an author's letter) or that CHECK above rules is left to those.
n5 = notation[notation.index("### N5"):]
n2 = notation[:notation.index("### N5")]
n2_keys = set()
for row in n2.split("\n"):
    if row.startswith("| ") and not row.startswith("|---"):
        for cell in row.split("|")[1:]:
            for mm in MATH.finditer(cell):
                n2_keys.update(tokens(mm.group(0)))
allowed_n5 = defaultdict(set)      # key -> sections named by the N5 rows in which the key occurs (any cell)
first_col = set()
N5_ROWS = 0
for row in n5.split("\n"):
    if not (row.startswith("| $") or row.startswith("| (")):
        continue
    cells = row.split("|")
    where = set(re.findall(r"§(17\.\d)", row))
    if re.search(r"Problem 17\.\d", row):
        where.add("problems")
    if re.search(r"Solution 17\.\d", row) or re.search(r"Problem 17\.\d", row):
        where.add("solutions")
    if not where:
        continue
    N5_ROWS += 1
    for k_, cell in enumerate(cells[1:]):
        for mm in MATH.finditer(cell):
            for key in tokens(mm.group(0)):
                allowed_n5[key] |= where
                if k_ == 0:
                    first_col.add(key)
for key in sorted(first_col):
    if key in n2_keys or key in CHECK:
        continue
    for s_, lst in occ.get(key, {}).items():
        if s_ in allowed_n5[key] or s_ in ALL_TEXT or s_ == "head":
            continue
        for ln, q, seg in lst:
            if not q:
                FAIL.append(f"N5 symbol {key} used in §{s_}, line {ln}, outside the sections of its N5 rows {sorted(allowed_n5[key])}: {seg[:60]}")

# the corner letters of 17.2 are upright, and no italic corner label is left
for pat in [r"\$[abcd] \\to", r"\$(ab|bc|cd|da|bk|ef|abcd)\$", r"\$(bk|ef) ="]:
    for mm in re.finditer(pat, text):
        FAIL.append(f"italic corner label at line {line_of(mm.start()) + 1}: {mm.group(0)}")

# the index of the proof of (17.112) is j, not k (k is c_p/c_v)
k0 = text.index("Let $t_2 = u_0 < u_1")
k1 = text.index("This book's algebra check confirms that $q(t)", k0)   # consistency pass 2026-12-13: the file name was replaced by this wording
for mm in MATH.finditer(text[k0:k1]):
    if "k" in tokens(mm.group(0)):
        FAIL.append("index k in the proof of (17.112): " + mm.group(0)[:60])

# ---------------------------------------------------------------- (b) every bare letter is declared
OPERATORS = {"d": "the d of a differential", "O": "order (Landau)", "o": "order (Landau)", "\\pi": "the number pi"}
# letters that the text declares at their place of use, as local letters of one proof or one table
LOCAL = {
    "j": "index of the engines in the proof of (17.112) (N5)",
    "n": "number of engines, of cycles, of division points (N2: n)",
    "x": "fraction of vapour (N2)",
    "y": "a variable of a series (N5) and the left sides of (26.) at three points (17.4)",
    "z": "N5",
    "N": "Rankine's N, Thomson's N (N2)",
    "K": "N5",
    "Q": "heat (N2)",
    "W": "work (N2)",
    "E": "Thomson's expansion coefficient (N2)",
    "H": "Thomson's H (N2)",
    "L": "Thomson's L (N2)",
    "M": "Thomson's M (N2)",
    "S": "Thomson's S (N2)",
    "V": "Rankine's V (N2)",
    "U": "the function U (N2)",
}
undeclared = defaultdict(set)
EP = {"17.1", "17.2", "17.3", "17.4", "17.5", "17.6", "17.7", "17.8", "problems", "solutions"}
for key, d in occ.items():
    if "_" in key or ":" in key:
        continue                    # subscripted or other alphabet: checked as a written symbol of its own below
    for s, lst in d.items():
        if s not in EP:
            continue
        if all(q for _, q, _ in lst):
            continue
        if key in declared or key in OPERATORS or key in LOCAL:
            continue
        undeclared[key].add(s)
for key, ss in sorted(undeclared.items()):
    FAIL.append(f"bare letter {key} used in {sorted(ss)} outside quotes and not declared in N2/N5 or LOCAL")

# subscripted symbols with a word or a letter as subscript: declared in N2/N5, or defined in the text at first use
LOCAL_SUB = {
    "t_*": "Solution 17.7: unique positive root of f_7 before rounding",
    "Q_c": "17.7: 'Let $Q_{\\rm c}$ be the heat that the gas gives out'", "W_c": "17.7: same sentence",
    "Q_e": "17.7: 'Let $Q_{\\rm e}$ be the heat emitted'", "Q_abs": "17.7: the passage with pistons",
    "R_air": "17.4: 'The volume of 1 kg of air is $R_{\\rm air}(a+t)/p$'", "U_sat": "17.8: U along the line of saturation",
    "W_\\max": "17.3: Clausius's maximum of the work", "W_cycle": "17.6: the work of the cycle of the lemma",
    "h_(17.81)": "17.5: h by (17.81)", "h_(17.85)": "17.5: h by (17.85)",
    "V_A": "17.7: Rankine's plate VIII", "V_B": "17.7", "V_C": "17.7", "V_D": "17.7",
    "v_A": "17.7: chapter form of Rankine's V_A", "v_B": "17.7", "v_C": "17.7", "v_D": "17.7",
    "p_20^\\circ": "17.4: p at 20 degrees", "p_30^\\circ": "17.4", "p_220^\\circ": "17.4",
}
for section, occurrences in occ.get("t_*", {}).items():
    for ln, quoted, _ in occurrences:
        if not quoted and (section != "solutions" or "**Solution 17.7.**" not in lines[ln - 1]):
            FAIL.append(f"local root t_* outside Solution 17.7 at line {ln}")
for key, d in occ.items():
    if "_" not in key:
        continue
    sub = key.split("_", 1)[1]
    if re.fullmatch(r"[0-9]+|n|j|j-1|[0-9]+-1|\\mathcal[RS]|\\nu|\\mu|D", sub):
        continue                    # a number, an index, or a subscript that the table declares with its base
    if key in declared or key in LOCAL_SUB:
        continue
    ss = sorted(s_ for s_, lst in d.items() if s_ in EP and not all(q for _, q, _ in lst))
    if ss:
        FAIL.append(f"subscripted symbol {key} used in {ss} and not declared in N2/N5 or LOCAL_SUB")

# ---------------------------------------------------------------- output
if "--list" in sys.argv:
    print(f"{'symbol':<24} sections (count; q = only inside quotes)")
    for key in sorted(occ, key=lambda k: (base(k).lstrip("\\").lower(), k)):
        parts = []
        for s in ORDER:
            lst = occ[key].get(s)
            if lst:
                parts.append(f"{s}:{len(lst)}{'q' if all(q for _, q, _ in lst) else ''}")
        print(f"{key:<24} {' '.join(parts)}")

print(f"symbols {len(occ)}; declared in N2/N5 {len(declared)}; checked for one meaning {len(CHECK)}; N5 rows checked against their sections {N5_ROWS}")
if FAIL:
    for f in FAIL:
        print("FAIL:", f)
    sys.exit(1)
print("PASS")
