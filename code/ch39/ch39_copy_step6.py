"""Archive the four Chapter 39 source reports and copy their ledger rows and lives (Part 44).

A second run changes nothing. If a report is edited after the copy, the script stops with an error.
--source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 44. Step 6 reports for chapter 39"
LEDGER = '# Chapter 39, "Brussels, 1911"'
LIVES = "# Chapter 39 persons"
TASKS = (
    ("radiation", "Radiation at Brussels, Planck's second theory, Poincaré", "R", 43),
    ("matter", "The reports of Jeans, Knudsen, Perrin, Nernst and Einstein", "M", 22),
    ("room", "The meeting, the other reports and the conclusions", "O", 42),
    ("lives", "The organisation, lives, ties and images", "V", 31),
)
# The Chapter 38 block must stand first in each shared file.
GATES = (("EVIDENCE.md", "# PART 43"), ("LEDGER.md", "# Chapter 38"), ("LIVES.md", "# Chapter 38"))


def ledger_rows(content, prefix, expected):
    found = re.findall(rf"^(### L39-{prefix}(\d+)\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S)
    numbers = [int(number) for _, number in found]
    assert numbers == list(range(1, expected + 1)), (prefix, numbers)
    return "\n\n".join(text.rstrip() for text, _ in found)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch39")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    for name, gate in GATES:
        assert re.search(rf"^{gate}\b", read(args.target / name), re.M), f"{name}: '{gate}' is not there yet"

    reports = {task: read(args.source / f"ch39-{task}.md") for task, *_ in TASKS}
    for task, text in reports.items():
        assert text.splitlines()[0] == "STATUS: COMPLETE", f"not complete: {task}"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and with "
                "Chapters 34 to 38, and corrected on 2026-12-22, before this copy; CH39-PLAN.md section 12 lists the "
                "corrections. The briefs were written before the research and are not changed.",
                "\"Not opened\" in a report says that this one task did not read the item. It does not say that the item is "
                "missing, and another report can have read it.",
                "No report rests on an archive copy (web.archive.org). The letters of Einstein, Lindemann, Planck, Marie Curie "
                "and Poincaré come from secondary pages: quote them only \"as quoted by\" that page.",
                "The proceedings are a print of 1912. Reports and discussions hold additions made after the meeting (pp. 221, 234, "
                "268, 300, 453). A statement \"at Brussels\" that rests on them needs that mark. Pages of Sommerfeld's report "
                "that were read only in machine text give no quotation before the page image is read.",
                "Older parts of this file are not changed. Read them with these corrections. E:Planck:R10: read on page images. "
                "The Brussels report states the mean energy with h nu/2 and does not derive it; the derivations are of 3 February "
                "1911, 13 July 1911 and January 1912, with three laws of emission. Poincaré's proof: first printed on 4 December "
                "1911 (Comptes rendus 153, 1103), then in the memoir of January 1912; both after the meeting. Perrin's table "
                "stands on p. 249 of the proceedings, not on p. 248. The quotations of step 5 from pp. 115 and 129 are confirmed "
                "word for word. Planck to Nernst, 11 June 1910: one sentence is now known in German, from a secondary page."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 44."]
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 44.{index} {title} (file ch39-{task}.md)", reports[task]))
        ledger.extend((f"## {title}", ledger_rows(reports[task], prefix, count)))
    evidence.append("## Chapter 39 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    # The ledger is section 7 of the report; sections 8 to 11 (images, usual stories, gaps, sites) stand after it.
    head, rest = report[report.index("\n## "):].split("\n## 7. Ledger entries", 1)
    body = (head + rest[rest.index("\n## 8."):]).strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 44.4; its ledger rows are in LEDGER.md.", body]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 39 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {sum(count for *_, count in TASKS)} ledger entries: PASS")


if __name__ == "__main__":
    main()
