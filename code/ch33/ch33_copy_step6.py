"""Archive the four Chapter 33 source reports, copy their ledger rows, and add two late source tasks (Part 38).

Run once. A second run changes nothing. --source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 37. Step 6 reports for chapter 33"
LATE = "# PART 38. Small source tasks (dated additions)"
LATE_TASKS = (
    ("Chapter 30, source task for section 30.5: the dissociation dispute of 1888", "ch30/ch30-zpc1888.md"),
    ("Late source task of Chapter 31", "ch31/ch31-late.md"),
)
LEDGER = '# Chapter 33, "Radiation and the second law"'
LIVES = "# Chapter 33 persons"
TASKS = (
    ("lives", "People, ties and images", "V", 10),
    ("laws", "Kirchhoff, Stefan, Bartoli, Boltzmann", "K", 13),
    ("wien", "Wien, Paschen, Lummer and Pringsheim", "W", 14),
    ("planck", "Planck on radiation, and Boltzmann's replies", "P", 16),
)


def ledger_rows(content, prefix, expected):
    """Return (text, count). Rows are headings, bullets or table rows."""
    key = rf"L33-{prefix}(\d+)"
    forms = (
        # ### L33-N01 ... up to the next heading
        re.findall(rf"^(### {key}\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S),
        # - **L33-N01 [D, R1]**. ... with any indented continuation lines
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
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch33")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    reports = {}
    for task, *_ in TASKS:
        path = args.source / f"ch33-{task}.md"
        assert path.exists(), f"missing report: {path.name}"
        reports[task] = read(path)
        assert reports[task].splitlines()[0] == "STATUS: COMPLETE", f"not complete: {path.name}"

    existing = read(args.target / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "36"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and "
                "with the two reports of Chapter 31 on Planck and on the lives, and corrected on 2026-12-22, before this "
                "copy; CH33-PLAN.md section 10 lists the corrections. The briefs were written before the research and are "
                "not changed. \"Not opened\" says that no agent read the item; it does not say that the item is missing.",
                "Older rows of this file are not changed. Read them with these corrections. D:Boltzmann:R13: the cylinder "
                "has black walls and two pistons (Ann. 22, p. 294); pp. 293 to 294 also support a false conjecture on the "
                "spectrum. E:Planck:R4: the claim of May 1899 was corrected in March 1900 (Ann. 1, pp. 730 to 731), a new "
                "argument was put in its place (pp. 731 to 733), and its premise was doubted on 19 October 1900. Lummer "
                "and Pringsheim, Verh. DPG 2, 163 to 180: the lecture is of 2 February 1900, the print is Nr. 12a, later "
                "than 18 September 1900 (REPORT 37.3, section K)."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 37."]
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 37.{index} {title} (file ch33-{task}.md)", reports[task]))
        rows, number = ledger_rows(reports[task], prefix, count)
        total += number
        ledger.extend((f"## {title}", rows))
    evidence.append("## Chapter 33 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    late = [read(ROOT / ".ignore/step6" / name) for _, name in LATE_TASKS]
    assert all(text.splitlines()[0] == "STATUS: COMPLETE" for text in late)
    evidence.extend((LATE, "Added on 2026-12-22. These reports were made after Parts 34 and 35, which stay unchanged. In "
                     "REPORT 38.2 a line 'Differs from' names a statement of an earlier report that it changes.",
                     "In Part 34 the count '43 of 86 rows differ by more than 5 per cent' is 42 (one row is at exactly 5 per cent)."))
    for index, ((title, name), text) in enumerate(zip(LATE_TASKS, late), 1):
        evidence.extend((f"## REPORT 38.{index} {title} (file {Path(name).name})", text))
    report = reports["lives"]
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 37.1.",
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
        print(f"{name} {action} Chapter 33 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in [*reports.values(), *late])
    print(f"Four reports, six briefs, two late reports and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
