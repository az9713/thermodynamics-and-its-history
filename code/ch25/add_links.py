"""Repair chapter source links whose scan leaves differ from viewer indexes."""
from pathlib import Path
import re


CHAPTER = Path(__file__).resolve().parents[2] / "ch25" / "chapter25.md"
AO = "https://archive.org/details/"
CR = "comptes-rendus-hebdomadaires-academie-des-sciences_"
REPRINT = "dasnatrlichesys00seubgoog"

# Each correction is scoped to the label as well as the URL. The viewer index
# for one page is sometimes the old scan leaf number for a different page.
PAGE_LINKS = {
    "254-2": {"pp. 18–19": (REPRINT, 21, 20)},
    "254-3": {"p. 10": (REPRINT, 13, 12)},
    "254-4": {"p. 11": (REPRINT, 14, 13)},
    "254-5": {"p. 16": (REPRINT, 19, 18)},
    "255-2": {"Table II, p. 56": (REPRINT, 59, 58)},
    "255-4": {"p. 95": (REPRINT, 98, 97)},
    "255-5": {"p. 94": (REPRINT, 97, 96)},
    "255-6": {"96": (REPRINT, 99, 98)},
    "256-1": {"p. 493": (CR + "1875-09-20_81_12", 9, 8)},
    "256-4": {"p. 1037": (CR + "1876-05-01_82_18", 31, 30)},
}


def viewer_url(item, index):
    return f"{AO}{item}/page/n{index}/mode/1up"


def repair(text):
    updated = []
    count = 0
    found = set()
    for line in text.splitlines(keepends=True):
        note = re.match(r"\[\^(25[0-8]-\d+)\]:", line)
        if note:
            for label, (item, leaf, index) in PAGE_LINKS.get(note[1], {}).items():
                old = f"[{label}]({viewer_url(item, leaf)})"
                fixed = f"[{label}]({viewer_url(item, index)})"
                assert line.count(old) + line.count(fixed) == 1, (note[1], label)
                count += line.count(old)
                line = line.replace(old, fixed)
                found.add((note[1], label))
        updated.append(line)
    assert len(found) == sum(len(notes) for notes in PAGE_LINKS.values())
    result = "".join(updated)
    assert re.sub(r"\]\(https://[^)\s]+\)", "](URL)", result) == re.sub(
        r"\]\(https://[^)\s]+\)", "](URL)", text
    )
    return result, count


def main():
    original = CHAPTER.read_text(encoding="utf-8")
    result, count = repair(original)
    if count:
        CHAPTER.write_text(result, encoding="utf-8", newline="\n")
    print(f"{count} source page links corrected; link labels and prose preserved: PASS")


if __name__ == "__main__":
    main()
