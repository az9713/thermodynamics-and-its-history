"""Integrate the four Chapter 25 reports. Run with --dry to validate only."""

import argparse
from datetime import date
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".ignore/step6/ch25"
PART = "# PART 29. Step 6 reports for chapter 25"
LEDGER = '# Chapter 25, "Mendeleev: the periodic law"'
LIVES = "# Chapter 25 persons"
TASKS = {
    "table": "The sheet, Russian paper and German abstract of 1869",
    "predict": "The 1871 paper, gallium, scandium and germanium",
    "forerunners": "De Chancourtois, Newlands, Odling and Meyer",
    "lives": "Lives, ties, chronology and documentary images",
}
DATED = (
    (date(1862, 4, 7), 0),
    (date(1866, 3, 1), 3),
    (date(1869, 3, 1), 0),
    (date(1869, 3, 13), 5),
    (date(1869, 3, 18), 3),
    (date(1869, 4, 17), 5),
    (date(1875, 8, 27), 4),
    (date(1875, 11, 22), 0),
    (date(1875, 12, 6), 0),
    (date(1876, 5, 1), 0),
    (date(1876, 9, 18), 0),
    (date(1879, 3, 24), 0),
    (date(1879, 8, 18), 0),
    (date(1886, 2, 25), 3),
    (date(1886, 2, 26), 4),
    (date(1886, 2, 27), 5),
    (date(1889, 6, 4), 1),
)
INTERVALS = (
    (date(1869, 3, 1), date(1869, 3, 18), 17),
    (date(1869, 3, 13), date(1869, 3, 18), 5),
    (date(1869, 3, 18), date(1869, 4, 17), 30),
    (date(1875, 8, 27), date(1876, 5, 1), 248),
    (date(1876, 5, 1), date(1876, 9, 18), 140),
    (date(1879, 3, 24), date(1879, 8, 18), 147),
)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return handle.read()


def sections(report):
    headers = list(re.finditer(r"^## (.+)$", report, re.M))
    for index, header in enumerate(headers):
        end = headers[index + 1].start() if index + 1 < len(headers) else len(report)
        yield header.group(1), report[header.start():end].strip("\n")


def select(report, pattern):
    return [body for title, body in sections(report) if re.search(pattern, title, re.I)]


def read_reports():
    reports = {task: read(SOURCE / f"ch25-{task}.md") for task in TASKS}
    for task, report in reports.items():
        if report.splitlines()[0] != "STATUS: COMPLETE":
            raise ValueError(f"Report is incomplete: {task}")
        if "\r" in report:
            raise ValueError(f"Report must use LF: {task}")
    return reports


def make_evidence(reports, briefs):
    evidence = [
        PART,
        "The four reports and six task and shared brief files are copied from "
        "`.ignore/step6/ch25/`. Each report begins with `STATUS: COMPLETE`. "
        "Rows can be cited as `25:L-L25-T1`, `25:L-L25-P1`, `25:L-L25-F1` "
        "and by the row identifiers printed in the lives report. "
        "See `CH25-PLAN.md` for the source comparisons and publication decisions.",
    ]
    for index, (task, title) in enumerate(TASKS.items(), 1):
        evidence.extend((f"## REPORT 29.{index} {title} (file `ch25-{task}.md`)", reports[task]))
    evidence.append("## BRIEFS of the chapter 25 step 6 agents")
    for name, brief in briefs.items():
        evidence.extend((f"### {name}.md", brief))
    return evidence


def make_ledger(reports):
    ledger = [
        LEDGER,
        "The source texts and page maps are in `EVIDENCE.md` Part 29. "
        "A citation records use or judgment in print. A personal tie needs a documented act.",
    ]
    for task, prefix, count in (("table", "T", 15), ("predict", "P", 23), ("forerunners", "F", 15)):
        (rows,) = select(reports[task], r"\bledger rows\b")
        identifiers = re.findall(
            r"^(?:### |\| )L-L25-" + prefix + r"(\d+)(?:\s|$)", rows, re.M
        )
        assert list(map(int, identifiers)) == list(range(1, count + 1)), (task, identifiers)
        ledger.extend((f"## {TASKS[task]}", rows.replace("## ", "### ", 1)))
    ties = select(reports["lives"], r"\bties?\b|\bledger\b")
    identifiers = re.findall(r"^### L-L25-V(\d+)\b", "\n".join(ties), re.M)
    assert list(map(int, identifiers)) == list(range(1, 15)), identifiers
    return ledger + ties


def make_lives(report):
    lives = select(report, r"\blives\b|\bportrait|\bimage|\bchronolog|\btimeline|\bpeople\b")
    assert len(lives) == 3, "The lives report requires life sheets, dates and image candidates"
    return [LIVES, "Extracts from `EVIDENCE.md` REPORT 29.4. See the full report for limitations."] + lives


def prepare(path, marker, parts):
    """Validate existing append blocks before any file is edited."""
    previous = read(path)
    addition = "\n\n".join(parts) + "\n"
    if marker in previous:
        if addition not in previous:
            raise ValueError(f"An existing Chapter 25 block differs: {path.name}")
        return None
    if not previous.endswith("\n"):
        raise ValueError(f"Missing final newline: {path.name}")
    return ("\n" + addition).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args()
    for day, weekday in DATED:
        assert day.weekday() == weekday, day
    for start, end, days in INTERVALS:
        assert (end - start).days == days, (start, end)
    reports = read_reports()
    briefs = {
        name: read(SOURCE / f"{name}.md")
        for name in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task in TASKS))
    }
    last_part = re.findall(
        r"^# PART (\d+)\. Step 6 reports", read(ROOT / "EVIDENCE.md"), re.M
    )[-1]
    assert int(last_part) == 28 or PART in read(ROOT / "EVIDENCE.md")
    entries = (
        ("EVIDENCE.md", PART, make_evidence(reports, briefs)),
        ("LEDGER.md", LEDGER, make_ledger(reports)),
        ("LIVES.md", LIVES, make_lives(reports["lives"])),
    )
    prepared = [(ROOT / name, prepare(ROOT / name, marker, parts)) for name, marker, parts in entries]
    for path, data in prepared:
        if data is None:
            print(f"{path.name} already copied")
        elif args.dry:
            print(f"{path.name} would receive {len(data)} bytes")
        else:
            with path.open("ab") as handle:
                handle.write(data)
            print(f"{path.name}: appended {len(data)} bytes")
    if not args.dry:
        evidence = read(ROOT / "EVIDENCE.md").split(PART, 1)[1]
        assert all(content in evidence for content in (*reports.values(), *briefs.values()))
    print(f"{len(DATED)} weekdays and {len(INTERVALS)} intervals; PASS")


if __name__ == "__main__":
    main()
