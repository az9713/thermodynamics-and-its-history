"""Archive the four Chapter 34 source reports and copy their ledger rows and lives (Part 40).

Run it after Part 39 (Chapter 35) is in place. A second run changes nothing.
--source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 40. Step 6 reports for chapter 34"
LEDGER = '# Chapter 34, "Planck 1900: the energy element and the count of atoms"'
LIVES = "# Chapter 34 persons"
TASKS = (
    ("formula", "Rayleigh, Lummer and Pringsheim, Planck in October, Rubens and Kurlbaum", "F", 29),
    ("element", "Planck's energy element and count", "E", 20),
    ("constants", "The constants h and k and the atomic numbers", "N", 14),
    ("lives", "People, ties and images", "V", 11),
)
# The Chapter 35 block must stand first in each shared file.
GATES = (("EVIDENCE.md", "# PART 39"), ("LEDGER.md", "# Chapter 35"), ("LIVES.md", "# Chapter 35"))


def ledger_rows(content, prefix, expected):
    found = re.findall(rf"^(### L34-{prefix}(\d+)\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S)
    numbers = [int(number) for _, number in found]
    assert numbers == list(range(1, expected + 1)), (prefix, numbers)
    return "\n\n".join(text.rstrip() for text, _ in found)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch34")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    for name, gate in GATES:
        assert re.search(rf"^{gate}\b", read(args.target / name), re.M), f"{name}: '{gate}' is not there yet"

    reports = {task: read(args.source / f"ch34-{task}.md") for task, *_ in TASKS}
    for task, text in reports.items():
        assert text.splitlines()[0] == "STATUS: COMPLETE", f"not complete: {task}"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and with "
                "Chapter 33, and corrected on 2026-12-22, before this copy; CH34-PLAN.md section 10 lists the corrections. "
                "The briefs were written before the research and are not changed.",
                "\"Not opened\" in a report says that this one task did not read the item. It does not say that the item is "
                "missing, and another report of this part can have read it: Sitzungsber. Berlin 1900, 929-941, and Verh. DPG 2, "
                "202, are read in REPORT 40.1; Boltzmann 1877, 428, in REPORT 40.2; Kurlbaum 1898 in REPORT 40.3; the Nobel "
                "lecture and Verh. DPG 2, 235, in REPORT 40.4.",
                "Older parts of this file are not changed. Read them with these corrections. E:Planck:R7: O. E. Meyer's "
                "640 x 10^21 is a number per gram of hydrogen, not per gram-molecule. B:Rayleigh:R8: the paper of January 1900 "
                "does not speak of radiation. REPORT 37.1: \"the one letter found is Boltzmann's thanks for the 1900 paper\" is a "
                "statement of a catalogue; no letter was read, and the letter is known from Planck's lecture of 1920. Image "
                "L33-I3 (Couprie, died 1962) does not meet the image rule."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 40."]
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 40.{index} {title} (file ch34-{task}.md)", reports[task]))
        ledger.extend((f"## {title}", ledger_rows(reports[task], prefix, count)))
    evidence.append("## Chapter 34 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    body = report[report.index("\n## "):report.index("\n## Ledger entries")].strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 40.4; its ledger rows are in LEDGER.md.", body]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 34 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {sum(count for *_, count in TASKS)} ledger entries: PASS")


if __name__ == "__main__":
    main()
