"""Archive the three Chapter 35 source reports in Part 39 and copy their ledger rows and lives. Part 40 is for Chapter 34.

Run once. A second run changes nothing. --source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 39. Step 6 reports for chapter 35"
LEDGER = '# Chapter 35, "Statistical mechanics"'
LIVES = "# Chapter 35 persons"
TASKS = (
    ("lives", "People, ties and images", "V", 14),
    ("gibbs", "Gibbs, Elementary Principles in Statistical Mechanics, 1902", "G", 19),
    ("einstein", "Einstein 1902 to 1904, with Hertz 1910 and the Ehrenfests", "E", 14),
)


def ledger_rows(content, prefix, expected):
    """Return (text, count). Rows are headings, bullets or table rows."""
    key = rf"L35-{prefix}(\d+)"
    forms = (
        # ### L35-N01 ... up to the next heading
        re.findall(rf"^(### {key}\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S),
        # - **L35-N01 [D, R1]**. ... with any indented continuation lines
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
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch35")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    reports = {}
    for task, *_ in TASKS:
        path = args.source / f"ch35-{task}.md"
        assert path.exists(), f"missing report: {path.name}"
        reports[task] = read(path)
        assert reports[task].splitlines()[0] == "STATUS: COMPLETE", f"not complete: {path.name}"

    existing = read(args.target / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. ", existing, re.M)[-1] == "38"

    evidence = [PART, "Three original-source reports and the five briefs. The reports were compared with one another "
                "and with the report of Chapter 34 on the constants, and corrected on 2026-12-22, before this copy; "
                "CH35-PLAN.md section 10 lists the corrections. The briefs were written before the research and are not "
                "changed. \"Not opened\" says that the agent of that report did not read the item; it does not say that "
                "the item is missing. Part 40 is reserved for Chapter 34."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 39."]
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 39.{index} {title} (file ch35-{task}.md)", reports[task]))
        rows, number = ledger_rows(reports[task], prefix, count)
        total += number
        ledger.extend((f"## {title}", rows))
    evidence.append("## Chapter 35 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 39.1.",
             # the report has level-1 part titles; LIVES.md keeps level 1 for the chapters
             re.sub(r"^# ", "## ", report[report.index("\n## "):].strip(), flags=re.M)]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 35 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Three reports, five briefs and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
