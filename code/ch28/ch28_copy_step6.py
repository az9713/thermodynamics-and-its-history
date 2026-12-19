"""Archive the four Chapter 28 source reports and copy their ledger rows."""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".ignore/step6/ch28"
PART = "# PART 32. Step 6 reports for chapter 28"
LEDGER = '# Chapter 28, "Reversal and probability"'
LIVES = "# Chapter 28 persons"
TASKS = (
    ("reversal", "Thomson, Loschmidt and reversal", "R", 12),
    ("counting", "Boltzmann's reply, the finite urn and the continuum measure", "P", 19),
    ("heats", "Sound measurements, heat ratios and Maxwell's ensemble", "H", 10),
    ("lives", "People, letters, chronology and visual witnesses", "V", None),
)


def ledger_rows(content, prefix, expected):
    table = re.findall(rf"^\| L28-{prefix}(\d+) \|[^\n]+", content, re.M)
    if table:
        lines = content.splitlines()
        first = next(i for i, line in enumerate(lines) if line.startswith(f"| L28-{prefix}"))
        items = [line for line in lines if line.startswith(f"| L28-{prefix}")]
        numbers = list(map(int, table))
        material = "\n".join((*lines[first - 2:first], *items))
    else:
        items = re.findall(rf"^### (L28-{prefix}(\d+))\n(.*?)(?=^#{{1,3}} |\Z)",
                           content, re.M | re.S)
        numbers = [int(number) for _, number, _ in items]
        material = "\n\n".join(f"### {key}\n{body.rstrip()}" for key, _, body in items)
    assert numbers and numbers == list(range(1, (expected or len(numbers)) + 1)), (prefix, numbers)
    return material, len(numbers)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]
    existing = read(ROOT / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "31"

    evidence = [PART, "Four original-source reports, the resolved print routes and six briefs."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 32."]
    reports = {}
    total = 0
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        name = f"ch28-{task}.md"
        report = read(SOURCE / name)
        assert report.splitlines()[0] == "STATUS: COMPLETE", name
        reports[task] = report
        evidence.extend((f"## REPORT 32.{index} {title} (file {name})", report))
        entries, number = ledger_rows(report, prefix, count)
        total += number
        ledger.extend((f"## {title}", entries))

    routes = read(SOURCE / "PRIMARY-PRINT-ROUTES.md")
    evidence.extend(("## First-print access", routes, "## Chapter 28 source briefs"))
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(SOURCE / f"{brief}.md")))
    lives_report = reports["lives"]
    life_material = lives_report[lives_report.index("\n## "):].strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md §32.4.", life_material]

    entries = [(name, *prepare(ROOT / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (ROOT / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already contains"
        print(f"{name} {action} Chapter 28 at line {line}")
    if not args.dry:
        archived = read(ROOT / "EVIDENCE.md").split(PART, 1)[1]
        assert all(report.rstrip() in archived for report in reports.values())
    print(f"Four complete research reports, six briefs and {total} ledger entries: PASS")


if __name__ == "__main__":
    main()
