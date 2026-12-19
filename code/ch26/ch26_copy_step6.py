"""Copy the completed Chapter 26 research and validate the copy on reruns."""

import argparse
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".ignore" / "step6" / "ch26"
PART = "# PART 30. Step 6 reports for chapter 26"
LEDGER = '# Chapter 26, "The continuity of gas and liquid"'
LIVES = "# Chapter 26 persons"
TASKS = {
    "equation": "The virial, van der Waals's thesis, and Maxwell's review",
    "coexistence": "Andrews, James Thomson, and the equal-area rule",
    "mendeleev": "Heated liquids, gas normalization, and Boyle's law",
    "lives": "Lives, ties, chronology, and documentary images",
}
ROW_IDS = {
    "equation": [f"L-E26-{index}" for index in range(1, 16)],
    "coexistence": [f"L-C26-{index}" for index in range(1, 13)],
    "mendeleev": [f"L-C26-{index}" for index in range(30, 40)],
    "lives": [f"L-C26-{index}" for index in range(50, 56)],
}


def read(path):
    return path.read_text(encoding="utf-8-sig")


def rows(report, task):
    matches = re.findall(r"^### (L-[EC]26-\d+)\n(.*?)(?=^#{1,3} |\Z)", report, re.M | re.S)
    assert [identifier for identifier, _ in matches] == ROW_IDS[task], task
    return [f"### {identifier}\n{body.rstrip()}" for identifier, body in matches]


def section(report, title):
    header = f"## {title}"
    matches = re.findall(rf"^{re.escape(header)}\n.*?(?=^## |\Z)", report, re.M | re.S)
    assert len(matches) == 1, title
    return matches[0].rstrip()


def prepare(path, marker, parts):
    current = read(path)
    addition = "\n\n".join(part.rstrip("\n") for part in parts) + "\n"
    if marker in current:
        if current.count(marker) != 1 or addition not in current:
            raise ValueError(f"Existing Chapter 26 block is different in {path.name}")
        return current.split(marker, 1)[0].count("\n") + 1, b""
    if not current.endswith("\n"):
        raise ValueError(f"Final newline is missing in {path.name}")
    return current.count("\n") + 2, ("\n" + addition).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    args = parser.parse_args()
    reports = {task: read(SOURCE / f"ch26-{task}.md") for task in TASKS}
    for task, report in reports.items():
        if report.splitlines()[0] != "STATUS: COMPLETE":
            raise ValueError(f"Report is incomplete: {task}")
    briefs = {name: read(SOURCE / f"{name}.md")
              for name in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task in TASKS))}
    existing = read(ROOT / "EVIDENCE.md")
    last_part = re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1]
    assert last_part == "29" or PART in existing, "Review the shared part number"

    evidence = [PART, "The four complete source reports and their six briefs follow, "
                "copied from `.ignore/step6/ch26/`. Chapter ledger references begin with `26:L-`."]
    ledger = [LEDGER, "Cite the rows below with prefix `26:`. "
              "See `EVIDENCE.md` Part 30 for the full witnesses and their limitations."]
    for index, (task, title) in enumerate(TASKS.items(), 1):
        evidence.extend((f"## REPORT 30.{index} {title} (file `ch26-{task}.md`)", reports[task]))
        ledger.extend((f"## {title}", *rows(reports[task], task)))
    evidence.append("## BRIEFS of the chapter 26 step 6 agents")
    for name, brief in briefs.items():
        evidence.extend((f"### {name}.md", brief))
    lives = [LIVES, "Life sheets, timeline and image candidates from `EVIDENCE.md` REPORT 30.4."]
    lives.extend(
        section(reports["lives"], title)
        for title in ("Van der Waals, Andrews, Thomson and Kamerlingh Onnes", "Images for W1b", "Timeline")
    )

    entries = (("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives))
    prepared = [(ROOT / name, *prepare(ROOT / name, marker, parts)) for name, marker, parts in entries]
    for path, line, data in prepared:
        if not data:
            print(f"{path.name} already copied at line {line}")
        elif args.dry:
            print(f"{path.name} would append {len(data)} bytes at line {line}")
        else:
            with path.open("ab") as handle:
                handle.write(data)
            print(f"{path.name} appended {len(data)} bytes at line {line}")
    if not args.dry:
        integrated = read(ROOT / "EVIDENCE.md").split(PART, 1)[1]
        assert all(content.rstrip("\n") in integrated for content in (*reports.values(), *briefs.values()))
    print(f"{len(reports)} reports, {len(briefs)} briefs, {sum(map(len, ROW_IDS.values()))} ledger entries: PASS")


if __name__ == "__main__":
    main()
