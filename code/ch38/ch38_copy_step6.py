"""Archive the four Chapter 38 source reports and copy their ledger rows and lives (Part 43).

A second run changes nothing. If a report is edited after the copy, the script stops with an error.
--source and --target exist for tests on copies.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
import runpy


ROOT = Path(__file__).resolve().parents[2]
PART = "# PART 43. Step 6 reports for chapter 38"
LEDGER = '# Chapter 38, "Specific heats and the heat theorem"'
LIVES = "# Chapter 38 persons"
TASKS = (
    ("theorem", "Nernst 1906 and the ammonia dispute, 1906 to 1908", "T", 23),
    ("heats", "Weber 1875, Einstein 1907 and 1911", "H", 23),
    ("coldmeasure", "Nernst, Eucken, Koref and Lindemann, 1909 to 1911", "M", 19),
    ("lives", "People, ties and images", "V", 13),
)
# The Chapter 37 block must stand first in each shared file.
GATES = (("EVIDENCE.md", "# PART 42"), ("LEDGER.md", "# Chapter 37"), ("LIVES.md", "# Chapter 37"))


def ledger_rows(content, prefix, expected):
    found = re.findall(rf"^(### L38-{prefix}(\d+)\b.*?)(?=^#{{1,3}} |\Z)", content, re.M | re.S)
    numbers = [int(number) for _, number in found]
    assert numbers == list(range(1, expected + 1)), (prefix, numbers)
    return "\n\n".join(text.rstrip() for text, _ in found)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dry", action="store_true")
    parser.add_argument("--source", type=Path, default=ROOT / ".ignore/step6/ch38")
    parser.add_argument("--target", type=Path, default=ROOT)
    args = parser.parse_args()
    common = runpy.run_path(str(ROOT / "code/ch26/ch26_copy_step6.py"))
    read, prepare = common["read"], common["prepare"]

    for name, gate in GATES:
        assert re.search(rf"^{gate}\b", read(args.target / name), re.M), f"{name}: '{gate}' is not there yet"

    reports = {task: read(args.source / f"ch38-{task}.md") for task, *_ in TASKS}
    for task, text in reports.items():
        assert text.splitlines()[0] == "STATUS: COMPLETE", f"not complete: {task}"

    evidence = [PART, "Four original-source reports and the six briefs. The reports were compared with one another and with "
                "Chapters 30, 32 and 34 to 37, and corrected on 2026-12-22, before this copy; CH38-PLAN.md section 12 lists "
                "the corrections. The briefs were written before the research and are not changed.",
                "\"Not opened\" in a report says that this one task did not read the item. It does not say that the item is "
                "missing, and another report can have read it.",
                "\"HOLD: archive copy\" marks a text that was read only on a web.archive.org copy of the Princeton edition of "
                "Einstein's papers. The book does not quote it until the user decides.",
                "Older parts of this file are not changed. Read them with these corrections. E:Nernst:R4: the memoir is now read "
                "on page images. Its equation (8), p. 5, says lim dA/dT = lim dQ/dT for T = 0. It does not say that the two "
                "limits are zero (that follows if A and U also meet at zero: REPORT 43.1, 5.3); Nernst prints \"= 0\" on 17 February 1910 (Sitzungsber. Berlin 1910, p. 276). Planck's lecture of "
                "16 December 1911 has the entropy form; the third edition of the Thermodynamik was not opened. E:Nernst:R5 to R8: "
                "now read on page images, with tables. The values of 1910 were printed again in 1911 with a changed calibration "
                "(lead at the coldest point 5,61, then 5,50): the two sets are not one series. E:Nernst:R7: Nernst and Lindemann "
                "say that the formula with two terms was found by trial (1911, p. 496); an argument with half quanta follows on "
                "p. 500; where it was first printed is not settled. E:Nernst:R8: vanishing heats do not make the theorem hold "
                "without a further premise (REPORT 43.1, section 5). E:Einstein:R10: 1300 K is not printed; Einstein prints 11,0 "
                "micrometres, about 1325 K with his constant. E:Einstein:R12: now read on page images. The map, items 19 and 20: "
                "the English sentence on Haber is a shortened translation, the German text is in REPORT 43.4; and no document "
                "says that Nernst measured, or went to Zurich, in order to test Einstein's formula. In the Annalen of 1911, p. 395, "
                "Nernst names the test of the heat theorem as the occasion."]
    ledger = [LEDGER, "The reports with each claim's access level are in EVIDENCE.md Part 43."]
    for index, (task, title, prefix, count) in enumerate(TASKS, 1):
        evidence.extend((f"## REPORT 43.{index} {title} (file ch38-{task}.md)", reports[task]))
        ledger.extend((f"## {title}", ledger_rows(reports[task], prefix, count)))
    evidence.append("## Chapter 38 source briefs")
    for brief in ("BRIEF-common", "BRIEF-paper", *(f"TASK-{task}" for task, *_ in TASKS)):
        evidence.extend((f"### {brief}.md", read(args.source / f"{brief}.md")))
    report = reports["lives"]
    # The ledger is section 8 of the report; sections 9 to 12 (images, usual stories, gaps, sites) stand after it.
    head, rest = report[report.index("\n## "):].split("\n## 8. Ledger entries", 1)
    body = (head + rest[rest.index("\n## 9."):]).strip()
    lives = [LIVES, "Dated acts and figure candidates. The report is in EVIDENCE.md REPORT 43.4; its ledger rows are in LEDGER.md.", body]

    # Prepare all three before writing any, so an error changes nothing.
    entries = [(name, *prepare(args.target / name, marker, parts)) for name, marker, parts in (
        ("EVIDENCE.md", PART, evidence), ("LEDGER.md", LEDGER, ledger), ("LIVES.md", LIVES, lives)
    )]
    for name, line, data in entries:
        if data and not args.dry:
            with (args.target / name).open("ab") as stream:
                stream.write(data)
        action = ("would append" if args.dry else "appended") if data else "already copied:"
        print(f"{name} {action} Chapter 38 at line {line}")
    if not args.dry:
        archived = read(args.target / "EVIDENCE.md").split(PART, 1)[1]
        assert all(text.rstrip() in archived for text in reports.values())
    print(f"Four reports, six briefs and {sum(count for *_, count in TASKS)} ledger entries: PASS")


if __name__ == "__main__":
    main()
