"""Chapter 28 checks: structure, declared symbols, and no working names in reader text."""

from pathlib import Path
import re
import runpy
import sys
import traceback

CODE = Path(__file__).resolve().parents[1]
QUOTE = re.compile(r'“[^”\n]*”|„[^“\n]*“|"[^"\n]*"|«[^»\n]*»')
# Case-sensitive: "Evidence" in a paper title is allowed.
WORKING = re.compile(
    r"EVIDENCE|LEDGER|LIVES\.md|HANDOFF\.md|BRIEF\.md|-PLAN\b|-FRAME\b|code/ch|"
    r"\b\d{1,2}:L-[A-Z0-9-]+|\bL-L?2[89]-[A-Z]?\d+|prints PASS|[Tt]his program"
)


def working_names(text):
    found = []
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    for number, line in enumerate(text.splitlines(), 1):
        prose = QUOTE.sub("", re.sub(r"\$[^$]*\$", "", line))
        prose = re.sub(r'\]\(https?://(?:[^()\s]|\([^()\s]*\))*\)|https?://\S+', "]", prose)
        for match in WORKING.finditer(prose):
            found.append((number, match[0]))
    return found


EQ_OR_NUMBER = re.compile(
    r"(Eqs?\.\s*(?:\(\d+\.\d+[a-z]?\)(?:\s*(?:–|-|,|and|to)\s*)?)+)|\((\d+\.\d+[a-z]?)\)")


def table_numbers(text):
    """In a table row a bracketed number is data, not a reference, unless "Eq." stands before it.
    (A number that is an existing tag would pass the reference test in any case.)"""
    return "\n".join(
        EQ_OR_NUMBER.sub(lambda m: m[1] or m[2], line) if line.startswith("|") else line
        for line in text.split("\n"))


def local_rows(text, number=28):
    """Give END-MATTER's per-section symbol tables the row form that check_symbols reads."""
    table = text.split("## Symbols used in individual sections\n", 1)
    if len(table) == 1:
        return text
    head, rest = table
    body, _, tail = rest.partition("\n## ")
    rows, section = [], None
    for line in body.splitlines():
        if match := re.match(rf"### §({number}\.\d)", line):
            section = match[1]
        elif section and line.startswith("| ") and not line.startswith("| Symbols"):
            symbols = line.split("|")[1]
            rows += [f"| {section} |{symbols}|", f"| Problems |{symbols}|", f"| Solutions |{symbols}|"]
    return f"{head}## Symbols used in individual sections\n" + "\n".join(rows) + f"\n## {tail}"


def numbered(text, number=28):
    """END-MATTER writes "**Problem N.n."; check_structure counts lines that start "n. "."""
    return re.sub(rf"^\*\*(?:Problem|Solution) {number}\.([1-8])\.", r"\1. **", text, flags=re.M)


def main(number=28):
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else CODE.parent / f"ch{number}/chapter{number}.md"
    text = source.read_text(encoding="utf-8")
    shared = runpy.run_path(str(CODE / "ch26" / "chapter_checks.py"))

    def controls():
        assert not any(ord(c) < 32 and c not in "\n\t" for c in text), "control character"

    def names():
        # Remove HTML tags first, so attribute quoting does not count as quoted text.
        # Keep relative link targets and alt text; drop only the tag syntax around them.
        found = working_names(re.sub(r'(?:alt|href|src)="([^"]*)"|</?[a-z]+|/?>', r" \1 ", text))
        assert not found, "working names (line, token): " + str(found)
        print("No working names in text or notes: PASS")

    checks = (
        controls,
        lambda: shared["check_structure"](table_numbers(numbered(text, number)), number),
        lambda: shared["check_symbols"](
            local_rows(text, number).replace("### Starting quantities", "### Notation and units"), number),
        names,
    )
    failed = 0
    for label, check in zip(("controls", "structure", "symbols", "names"), checks):
        try:
            check()
        except (AssertionError, IndexError, ValueError, OSError) as error:
            failed += 1
            if not str(error):
                where = traceback.extract_tb(error.__traceback__)[-1]
                error = AssertionError(f"{Path(where.filename).name}:{where.lineno}: {where.line}")
            print(f"FAIL {label}: {type(error).__name__}: {error}")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
