"""Archive the four Chapter 31 source reports and copy their ledger rows.

Run once. A second run changes nothing. --source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 35. Step 6 reports for chapter 31"
LEDGER = '# Chapter 31, "The second law: a principle or a probability"'
LIVES = "# Chapter 31 persons"
TASKS = (
    ("planck", "Planck on the second law, 1879 to 1897, and Clausius's last theory", "P", 23),
    ("recurrence", "Nature 1894 to 1895, Poincaré, Zermelo and Boltzmann", "R", 21),
    ("gastheory", "Boltzmann's Lectures on Gas Theory, 1896 and 1898", "G", 20),
    ("lives", "People, ties, Lübeck 1895 and images", "V", 16),
)


def ledger_rows(content, prefix, expected):
    """Return (text, count). Rows are headings, bullets or table rows."""
    key = rf"L31-{prefix}(\d+)"
    forms = (
        # ### L31-O01 ... up to the next heading
        re.findall(rf"^(### {key}\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S),
        # - **L31-D01 [D, R3]**. ... with any indented continuation lines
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
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch31")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    reports = {}
    for task, *_ in TASKS:
        path = args.source / f"ch31-{task}.md"
        assert path.exists(), f"missing report: {path.name}"
        reports[task] = read(path)
        assert reports[task].splitlines()[0] == "STATUS: COMPLETE", f"not complete: {path.name}"

    existing = read(args.target / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "34"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another "
                "and corrected on 2026-12-22, before this copy; CH31-PLAN.md section 10 lists the corrections. The "
                "briefs were written before the research and are not changed. Two lines of BRIEF-common.md are out of "
                "date: Burbury's letter is found (Nature 51, p. 78, 22 November 1894), and Poincaré's Theorem I speaks of "
                "some trajectories; the statement with probability zero is the corollary (REPORT 35.2).",
                "Older rows of this file are not changed. Read them with these corrections. D:Boltzmann:R14: the words "
                "\"extremely improbable, but never absolutely impossible\" (p. 415) are about dice. D:Boltzmann:R18: "
                "\"höchst wahrscheinlich\" (Gastheorie I, p. 21) is about the passage from order to disorder, and "
                "\"circular\" is too strong. D:Clausius:R11: the word virial is not in Sections I to IV of the third "
                "volume; the editors speak of inconsistencies and repetitions, with the content complete (p. IX). "
                "Row P6 of Boltzmann: the citation in Ann. 57, p. 773, reads \"76. p. 373\", not p. 378."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 35."]
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 35.{index} {title} (file ch31-{task}.md)", reports[task]))
        rows, number = ledger_rows(reports[task], prefix, count)
        total += number
        ledger.extend((f"## {title}", rows))
    evidence.append("## Chapter 31 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 35.4.",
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
        print(f"{name} {action} Chapter 31 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
