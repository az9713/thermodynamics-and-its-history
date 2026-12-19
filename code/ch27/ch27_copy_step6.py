"""Integrate the complete Chapter 27 reports and their evidence rows."""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / ".ignore" / "step6" / "ch27"
PART = "# PART 31. Step 6 reports for chapter 27"
LEDGER = '# Chapter 27, "Gibbs: the equilibrium of heterogeneous substances"'
LIVES = "# Chapter 27 persons"
TASKS = {
    "surfaces": ("State diagrams, reciprocal relations and the common plane", "S", 9),
    "equilibrium": ("Variations, potentials, phase count and electrical work", "E", 17),
    "mixing": ("Mixing of ideal gases", "M", 4),
    "lives": ("Lives, casts, letters, publication and documentary images", "V", 12),
}


def rows(report, prefix, count):
    if prefix in "SV":
        header = next(line for line in report.splitlines() if line.startswith("| ID |"))
        items = re.findall(rf"^\| L27-{prefix}\d+ \|[^\n]+", report, re.M)
        ids = [int(item.split("-")[1].split()[0][1:]) for item in items]
        assert ids == list(range(1, count + 1))
        rule = "|" + "|".join("---" for _ in header.strip("|").split("|")) + "|"
        return "\n".join((header, rule, *items))
    parts = re.findall(rf"^### (L27-{prefix}\d+)\n(.*?)(?=^#{{1,3}} |\Z)", report, re.M | re.S)
    assert [identifier for identifier, _ in parts] == [f"L27-{prefix}{i}" for i in range(1, count + 1)]
    return "\n\n".join(f"### {identifier}\n{body.rstrip()}" for identifier, body in parts)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true", help="Validate inputs and show destination ranges")
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]
    reports = {task: read(SOURCE / f"ch27-{task}.md") for task in TASKS}
    assert all(report.startswith("STATUS: COMPLETE\n") for report in reports.values())
    briefs = {name: read(SOURCE / f"{name}.md") for name in (
        "BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task in TASKS)
    )}
    existing = read(ROOT / "EVIDENCE.md")
    assert PART in existing or re.findall(r"^# PART (\d+)\. Step 6 reports", existing, re.M)[-1] == "30"
    evidence = [PART, "The four reviewed source reports and six briefs follow from `.ignore/step6/ch27/`."
                " The chapter’s intake rows use the prefix `27:` in project references."]
    ledger = [LEDGER, "The full reports and source limitations are in `EVIDENCE.md` Part 31."]
    for index, (task, (title, prefix, count)) in enumerate(TASKS.items(), 1):
        evidence.extend((f"## REPORT 31.{index} {title} (file `ch27-{task}.md`)", reports[task]))
        ledger.extend((f"## {title}", rows(reports[task], prefix, count)))
    evidence.append("## BRIEFS of the Chapter 27 step 6 agents")
    for name, content in briefs.items():
        evidence.extend((f"### {name}.md", content))
    lives_body = reports["lives"].split("\n## V1.", 1)[1].split("\n## V7.", 1)[0]
    lives = [LIVES, "The witnesses and chronology are in `EVIDENCE.md` REPORT 31.4.", "## V1." + lives_body]

    destinations = (("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives))
    prepared = [(name, *prepare(ROOT / name, marker, content)) for name, marker, content in destinations]
    for name, line, content in prepared:
        if content and not args.dry:
            with (ROOT / name).open("ab") as handle:
                handle.write(content)
        status = ("would append" if args.dry else "appended") if content else "already holds"
        print(f"{name} {status} Chapter 27 at line {line}")
    if not args.dry:
        archived = read(ROOT / "EVIDENCE.md").split(PART, 1)[1]
        assert all(content.rstrip("\n") in archived for content in (*reports.values(), *briefs.values()))
    print("4 reports, 6 briefs and 42 ledger entries: PASS")


if __name__ == "__main__":
    main()
