"""Chapter 33 equation tags (33.1) to (33.540). Read only.

Lists duplicate tags, tags outside the range of their section, tags out of reading order, references
without a tag, and references to another section by a number that is not one of the fixed tags.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
FIXED = {1, 121, 181, 241, 421}
TAG = re.compile(r"\\tag\{33\.(\d+)\}")
# the reference forms of renumber.py
MORE = r"(?:\s*(?:,|and|to)\s*33\.\d+|\s*(?:[–-]|--)\s*(?:33\.)?\d+)*"
REF = re.compile(rf"\(33\.\d+\)(?:\s*[–-]\s*\(33\.\d+\))?|\(33\.\d+{MORE}\)"
                 rf"|\b(?:[Ee]qs?\.|[Ee]quations?)(?:\s+after)?\s+33\.\d+{MORE}")
NUMBER = re.compile(r"(?<=33\.)\d+|(?<=[–-])\d+(?![\d.])")


def owner(n):
    return (n - 1) // 60 + 1


def main():
    texts = {k: (ROOT / f"ch33/ep33{k}.md") for k in range(1, 10)}
    texts = {k: p.read_text(encoding="utf-8") for k, p in texts.items() if p.is_file()}
    absent = [k for k in range(1, 10) if k not in texts]
    tags, faults, waiting = {}, [], []
    for k, text in texts.items():
        values = [int(n) for n in TAG.findall(text)]
        for n in values:
            if n in tags:
                faults.append(f"duplicate tag (33.{n}) in 33.{tags[n]} and 33.{k}")
            tags[n] = k
            if owner(n) != k:
                faults.append(f"33.{k}: tag (33.{n}) is outside its range")
        for a, b in zip(values, values[1:]):
            if b <= a:
                faults.append(f"33.{k}: tag (33.{b}) after (33.{a}), out of reading order")
        first = 60 * (k - 1) + 1
        if values and sorted(values) != list(range(first, first + len(values))):
            faults.append(f"note: 33.{k}: tags are not consecutive from (33.{first})")
        print(f"33.{k}: {len(values)} tags" + (f", (33.{min(values)}) to (33.{max(values)})" if values else ""))

    files = [ROOT / f"ch33/ep33{k}.md" for k in texts] + [ROOT / "ch33/CH33-FRAME.md"]
    files += sorted((ROOT / "code/ch33").glob("ep33*_*.py"))
    for path in files:
        k = int(m[1]) if (m := re.match(r"ep33(\d)", path.name)) else None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = TAG.sub("", line)
            line = re.sub(r"(EXERCISE|[Ee]xercise|Solution|Problem)\s*\(?33\.\d\)?", "", line)
            for match in REF.finditer(line):
                numbers = [int(n) for n in NUMBER.findall(match[0])]
                if len(numbers) == 2 and numbers[0] % 60 == 1 and numbers[1] == numbers[0] + 59:
                    continue  # the allocation of a section
                ranged = len(numbers) == 2 and re.search(r"[–-]|\bto\b", match[0])
                for n in sorted(set(numbers)):
                    where = f"{path.name}:{number}: (33.{n})"
                    if n not in tags:
                        (waiting if owner(n) in absent else faults).append(f"{where} has no tag")
                    elif k and owner(n) != k and n not in FIXED:
                        faults.append(f"{where} is in a range of another section" if ranged else
                                      f"{where} is a number of another section that is not fixed")

    print(f"{len(tags)} tags; sections absent: {', '.join(f'33.{k}' for k in absent) or 'none'}")
    for title, items in (("faults", faults), ("references into absent sections", waiting)):
        if items:
            print(f"{title} ({len(items)}):\n  " + "\n  ".join(items))
    print("PASS" if not faults and not waiting else "FAIL")


if __name__ == "__main__":
    main()
