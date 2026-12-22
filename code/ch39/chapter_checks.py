"""Chapter 39 checks: the Chapter 28 checks for chapter number 39 and nine sections.

A bracketed decimal such as "(1.61)" is read as a number, not as an equation reference, if its
whole part is below 10, no "Eq." stands before it, and the earlier chapter has no such tag.
Each one is listed, so that a wrong reference does not pass without notice.
"""

from pathlib import Path
import re

CODE = Path(__file__).resolve().parents[1]


def load(path, changes, **names):
    """The names of an older script, with the listed changes to its source."""
    source = path.read_text(encoding="utf-8")
    for old, new in changes:
        assert old in source, (path.name, old)
        source = source.replace(old, new)
    space = {"__file__": str(path), "__name__": "older", **names}
    exec(compile(source, str(path), "exec"), space)
    return space


SHARED = load(CODE / "ch26" / "chapter_checks.py", (
    ("range(1, 9)", "range(1, 10)"), ("[0-8]-", "[0-9]-"), ('([1-8])\\. ', '([1-9])\\. '),
    ('list("12345678")', 'list("123456789")'), ("8 episodes", "9 sections"), ("8 solutions", "9 solutions"),
    ("assert tags and all(", "assert all(")))  # §39.1 has no numbered display
BASE = load(CODE / "ch28" / "chapter_checks.py", (
    ('shared = runpy.run_path(str(CODE / "ch26" / "chapter_checks.py"))', "shared = SHARED"),
    ("([1-8])", "([1-9])"),
    # comments go first: the older code removes every ">" before it looks for them
    ("""r" \\1 ", text))""", """r" \\1 ", re.sub(r"<!--.*?-->", lambda m: "\\n" * m[0].count("\\n"), text, flags=re.S)))""")),
    SHARED=SHARED)
BASE["WORKING"] = re.compile(BASE["WORKING"].pattern + r"|\bL39-[RMOV]\d+|\bREPORT 44(\.\d)?\b")

DECIMAL = re.compile(r"(?<![\w}])\(([1-9])\.(\d{1,3})\)")
_table_numbers = BASE["table_numbers"]


def is_tag(chapter, ref):
    try:
        return ref in SHARED["REFERENCE"]["earlier_reference_data"](chapter)[0]
    except FileNotFoundError:
        return False


def plain_numbers(text):
    found = []

    def one(match):
        ref = f"{match[1]}.{match[2]}"
        before = match.string[max(0, match.start() - 12):match.start()]
        if re.search(r"(Eqs?\.|[Ee]quations?|–|and|,)\s*$", before) or is_tag(int(match[1]), ref):
            return match[0]
        found.append(ref)
        return ref

    math = SHARED["REFERENCE"]["MATH"]
    parts, done = [], 0
    for span in math.finditer(text):  # formulas and their tags stay as they are
        parts += [DECIMAL.sub(one, text[done:span.start()]), span[0]]
        done = span.end()
    parts.append(DECIMAL.sub(one, text[done:]))
    if found:
        print("note: read as decimals, not as equation references:", ", ".join(found))
    return "".join(parts)


BASE["table_numbers"] = lambda text: plain_numbers(_table_numbers(text))

# A line-break length such as \\[4pt] is layout, not the symbols p and t.
_local_rows = BASE["local_rows"]
BASE["local_rows"] = lambda text, number: _local_rows(re.sub(r"\\\\\[\d+pt\]", r"\\\\", text), number)

if __name__ == "__main__":
    BASE["main"](39)
