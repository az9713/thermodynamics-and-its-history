"""Archive the four Chapter 29 source reports and copy their ledger rows.

Run once. A second run changes nothing. --source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 33. Step 6 reports for chapter 29"
LEDGER = '# Chapter 29, "Van \'t Hoff: chemical dynamics and osmotic pressure"'
LIVES = "# Chapter 29 persons"
TASKS = (
    ("dynamics", "Rates, mobile equilibrium and the work of affinity", "D", 17),
    ("osmotic", "Reversible osmotic pressure and the empirical coefficient", "O", 23),
    ("measurements", "The osmotic-pressure comparisons", "M", None),
    ("lives", "People, meetings, correspondence and images", "V", None),
)


def ledger_rows(content, prefix, expected):
    """Return (text, count). Rows are headings, bullets or table rows."""
    key = rf"L29-{prefix}(\d+)"
    forms = (
        # ### L29-O01 ... up to the next heading
        re.findall(rf"^(### {key}\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S),
        # - **L29-D01 [D, R3]**. ... with any indented continuation lines
        re.findall(rf"^([-*] \**{key}\b[^\n]*(?:\n[ \t]+[^\n]*)*)", content, re.M),
        re.findall(rf"^(\| *\**{key}\b[^\n]*)", content, re.M),
    )
    for index, items in enumerate(forms):
        numbers = [int(number) for _, number in items]
        if numbers and numbers == list(range(1, (expected or len(numbers)) + 1)):
            rows = [text.rstrip() for text, _ in items]
            if index == 2:  # keep the table's header and rule
                lines = content.splitlines()
                first = lines.index(rows[0])
                rows = lines[first - 2:first] + rows
            return ("\n\n" if index == 0 else "\n").join(rows), len(numbers)
    raise AssertionError((prefix, [[int(n) for _, n in items] for items in forms]))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch29")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    reports = {}
    for task, *_ in TASKS:
        path = args.source / f"ch29-{task}.md"
        assert path.exists(), f"missing report: {path.name}"
        reports[task] = read(path)
        assert reports[task].splitlines()[0] == "STATUS: COMPLETE", f"not complete: {path.name}"

    existing = read(args.target / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "32"

    evidence = [PART, "Four original-source reports and the six briefs."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 33."]
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 33.{index} {title} (file ch29-{task}.md)", reports[task]))
        rows, number = ledger_rows(reports[task], prefix, count)
        total += number
        ledger.extend((f"## {title}", rows))
    evidence.append("## Chapter 29 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 33.4.",
             report[report.index("\n## "):].strip()]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 29 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
