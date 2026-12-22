"""Archive the four Chapter 32 source reports and copy their ledger rows.

Run once. A second run changes nothing. --source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 36. Step 6 reports for chapter 32"
LEDGER = '# Chapter 32, "Argon"'
LIVES = "# Chapter 32 persons"
TASKS = (
    ("nitrogen", "Rayleigh and the two densities of nitrogen, 1892 to 1905", "N", 13),
    ("argon", "Rayleigh and Ramsay, Argon, 1895", "A", 16),
    ("companions", "Helium, neon, krypton, xenon, radium and the emanation", "C", 20),
    ("lives", "People, ties and images", "V", 15),
)


def ledger_rows(content, prefix, expected):
    """Return (text, count). Rows are headings, bullets or table rows."""
    key = rf"L32-{prefix}(\d+)"
    forms = (
        # ### L32-N01 ... up to the next heading
        re.findall(rf"^(### {key}\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S),
        # - **L32-N01 [D, R1]**. ... with any indented continuation lines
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
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch32")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    reports = {}
    for task, *_ in TASKS:
        path = args.source / f"ch32-{task}.md"
        assert path.exists(), f"missing report: {path.name}"
        reports[task] = read(path)
        assert reports[task].splitlines()[0] == "STATUS: COMPLETE", f"not complete: {path.name}"

    existing = read(args.target / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "35"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another "
                "and corrected on 2026-12-22, before this copy; CH32-PLAN.md section 10 lists the corrections. The "
                "briefs were written before the research and are not changed. One line of TASK-argon.md is out of "
                "date: 1·66 is the theoretical ratio 5/3 and the printed conclusion (\"practically 1·66 : 1\", "
                "p. 231). Measured were 1·644 and 1·61 (pp. 230 to 231), later 1·641, 1·629 and 1·659 (p. 239).",
                "Older rows of this file are not changed. Read them with these corrections. B:Ramsay:R1: \"one "
                "atom\" also needs the premise on rotation (p. 235), and the atomic weight 40 also needs the density. "
                "B:Rayleigh:R3: the density 20·6 is the first estimate only. B:Ramsay:R2: 19·63 and 20·38 are single "
                "weighings that were not used for the result 19·9. Row P3 of Ramsay: Part I of the helium paper is "
                "pp. 81 to 89. B:Rayleigh:R9 is read (Phil. Trans. A 204, 351 to 372). Row 16 of the ties, Mendeleev "
                "and Ramsay: a private letter and a judgement in print, withdrawn later; a public disagreement of the "
                "two from 1895 to 1903 is not shown (REPORT 36.4)."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 36."]
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 36.{index} {title} (file ch32-{task}.md)", reports[task]))
        rows, number = ledger_rows(reports[task], prefix, count)
        total += number
        ledger.extend((f"## {title}", rows))
    evidence.append("## Chapter 32 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 36.4.",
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
        print(f"{name} {action} Chapter 32 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
