"""Archive the four Chapter 36 source reports and copy their ledger rows and lives (Part 41).

A second run changes nothing. If a report is edited after the copy, the script stops with an error.
--source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 41. Step 6 reports for chapter 36"
LEDGER = '# Chapter 36, "Light quanta and the failure of equipartition"'
LIVES = "# Chapter 36 persons"
TASKS = (
    ("modes", "Rayleigh and Jeans 1905, Lorentz, Lummer and Pringsheim 1908", "M", 22),
    ("quanta", "Einstein's light quanta of March 1905, with Lenard 1902", "Q", 21),
    ("later", "Einstein 1906, January 1909 and Salzburg, with Ritz", "F", 22),
    ("lives", "People, ties and images", "V", 13),
)
# The Chapter 34 block must stand first in each shared file.
GATES = (("EVIDENCE.md", "# PART 40"), ("LEDGER.md", "# Chapter 34"), ("LIVES.md", "# Chapter 34"))


def ledger_rows(content, prefix, expected):
    found = re.findall(rf"^(### L36-{prefix}(\d+)\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S)
    numbers = [int(number) for _, number in found]
    assert numbers == list(range(1, expected + 1)), (prefix, numbers)
    return "\n\n".join(text.rstrip() for text, _ in found)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch36")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    for name, gate in GATES:
        assert re.search(rf"^{gate}\b", read(args.target / name), re.M), f"{name}: '{gate}' is not there yet"

    reports = {task: read(args.source / f"ch36-{task}.md") for task, *_ in TASKS}
    for task, text in reports.items():
        assert text.splitlines()[0] == "STATUS: COMPLETE", f"not complete: {task}"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and with "
                "Chapters 33 to 35, and corrected on 2026-12-22, before this copy; CH36-PLAN.md section 12 lists the "
                "corrections. The briefs were written before the research and are not changed.",
                "\"Not opened\" in a report says that this one task did not read the item. It does not say that the item is "
                "missing, and another report can have read it: the letters in Nature of 1905 and Lorentz, Phys. Z. 9, 562, "
                "are read in REPORT 41.1; Planck's book of 1906, pp. 177-179 (the answer to Jeans), in REPORT 40.2.",
                "Older parts of this file are not changed. Read them with these corrections. B:Rayleigh:R7: the infinite total "
                "and the \"failure of the law of equipartition\" stand in the letter signed 6 May 1905 (issue of 18 May); the "
                "letter signed 7 July 1905 admits the factor 8 and says only that there must be \"some limitation\". "
                "E:Einstein:R3: section 2 of the paper is independent of Planck's theory only \"bis zu einem gewissen Grade\". "
                "E:Einstein:R4: the central sentence (p. 143) has the limit to the range of Wien's formula and the words \"so, "
                "wie wenn\". E:Einstein:R9: the paper of 1906 shows that the restriction of the energies is sufficient, not that "
                "it is necessary. E:Einstein:R11: the formula for the energy fluctuation is printed in the paper of January 1909 "
                "only; the Salzburg lecture prints the formula for the momentum; neither derivation uses the formula of 1904. "
                "The letter of Planck to Einstein of 6 July 1907: a German text is now known from secondary quotations, with "
                "variants (REPORT 41.4, T3)."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 41."]
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 41.{index} {title} (file ch36-{task}.md)", reports[task]))
        ledger.extend((f"## {title}", ledger_rows(reports[task], prefix, count)))
    evidence.append("## Chapter 36 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    body = report[report.index("\n## "):report.index("\n## Ledger entries")].strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 41.4; its ledger rows are in LEDGER.md.", body]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 36 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {sum(count for *_, count in TASKS)} ledger entries: PASS")


if __name__ == "__main__":
    main()
