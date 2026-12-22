"""Archive the four Chapter 37 source reports and copy their ledger rows and lives (Part 42).

A second run changes nothing. If a report is edited after the copy, the script stops with an error.
--source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 42. Step 6 reports for chapter 37"
LEDGER = '# Chapter 37, "The atoms counted"'
LIVES = "# Chapter 37 persons"
TASKS = (
    ("einstein", "Einstein 1905, 1906 and 1911, Sutherland, Smoluchowski 1906", "E", 39),
    ("perrin", "Perrin, Chaudesaigues and Dabrowski, 1908 to 1911", "P", 30),
    ("counts", "Rutherford and Geiger 1908, Regener 1909, Millikan 1911", "C", 12),
    ("lives", "People, ties and images", "V", 13),
)
# The Chapter 36 block must stand first in each shared file.
GATES = (("EVIDENCE.md", "# PART 41"), ("LEDGER.md", "# Chapter 36"), ("LIVES.md", "# Chapter 36"))


def ledger_rows(content, prefix, expected):
    found = re.findall(rf"^(### L37-{prefix}(\d+)\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S)
    numbers = [int(number) for _, number in found]
    assert numbers == list(range(1, expected + 1)), (prefix, numbers)
    return "\n\n".join(text.rstrip() for text, _ in found)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch37")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    for name, gate in GATES:
        assert re.search(rf"^{gate}\b", read(args.target / name), re.M), f"{name}: '{gate}' is not there yet"

    reports = {task: read(args.source / f"ch37-{task}.md") for task, *_ in TASKS}
    for task, text in reports.items():
        assert text.splitlines()[0] == "STATUS: COMPLETE", f"not complete: {task}"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and with "
                "Chapters 23, 29, 30 and 34 to 36, and corrected on 2026-12-22, before this copy; CH37-PLAN.md section 12 lists "
                "the corrections. The briefs were written before the research and are not changed.",
                "\"Not opened\" in a report says that this one task did not read the item. It does not say that the item is "
                "missing, and another report can have read it.",
                "Older parts of this file are not changed. Read them with these corrections. The priority case of the diffusion "
                "relation: Sutherland's paper is listed for 12 January 1904 in the report of the Dunedin meeting, whose imprint is "
                "Wellington 1905; no source read says that Sutherland was there; the formula D = RT/(6 pi eta a) stands on p. 119, "
                "with N in the lines before it for the molecules in a cubic centimetre; no priority claim goes beyond the printed "
                "dates. E:Einstein:R6: the error was found between 27 December 1910 and 12 January 1911 (letters, SEC); which "
                "derivative was wrong is an inference of the source task. E:Einstein:R7: the viscosity printed for 17 degrees, "
                "0,0135, is the value that the thesis gives for 9,5 degrees; with 0,011 the example gives 0.88 micrometre. "
                "E:Einstein:R8 is now read on page images; the height distribution stands on p. 376, dated December 1905. "
                "Smoluchowski's displacement is the larger one: over Einstein's it is the root of 64/27, for D and the mean square it "
                "is 64/27. Perrin's 70,5 is one series with no stated uncertainty. Rutherford and Geiger's 4,65 is half of the "
                "measured charge of the alpha particle, and the factor 2 is an inference."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 42."]
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 42.{index} {title} (file ch37-{task}.md)", reports[task]))
        ledger.extend((f"## {title}", ledger_rows(reports[task], prefix, count)))
    evidence.append("## Chapter 37 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    # The ledger is section 7 of the report; sections 8 to 11 (images, usual stories, gaps, sites) stand after it.
    head, rest = report[report.index("\n## "):].split("\n## 7. Ledger entries", 1)
    body = (head + rest[rest.index("\n## 8."):]).strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 42.4; its ledger rows are in LEDGER.md.", body]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 37 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {sum(count for *_, count in TASKS)} ledger entries: PASS")


if __name__ == "__main__":
    main()
