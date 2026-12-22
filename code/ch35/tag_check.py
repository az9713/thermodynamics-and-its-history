"""Chapter 35 equation tags (35.1) to (35.540). Read only.
Gibbs's own numbers, as "(205), p. 72", have no chapter part and are not read as references.

Lists duplicate tags, tags outside the range of their section, tags out of reading order, references
without a tag and references
without a tag. A display of another section may be cited by number.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
TAG = re.compile(r"\\tag\{35\.(\d+)\}")
# the reference forms of renumber.py
MORE = r"(?:\s*(?:,|and|to)\s*35\.\d+|\s*(?:[–-]|--)\s*(?:35\.)?\d+)*"
REF = re.compile(rf"\(35\.\d+\)(?:\s*[–-]\s*\(35\.\d+\))?|\(35\.\d+{MORE}\)"
                 rf"|\b(?:[Ee]qs?\.|[Ee]quations?)(?:\s+after)?\s+35\.\d+{MORE}")
NUMBER = re.compile(r"(?<=35\.)\d+|(?<=[–-])\d+(?![\d.])")


def owner(n):
    return (n - 1) // 60 + 1


def main():
    texts = {k: (ROOT / f"ch35/ep35{k}.md") for k in range(1, 10)}
    texts = {k: p.read_text(encoding="utf-8") for k, p in texts.items() if p.is_file()}
    absent = [k for k in range(1, 10) if k not in texts]
    tags, faults, waiting = {}, [], []
    for k, text in texts.items():
        values = [int(n) for n in TAG.findall(text)]
        for n in values:
            if n in tags:
                faults.append(f"duplicate tag (35.{n}) in 35.{tags[n]} and 35.{k}")
            tags[n] = k
            if owner(n) != k:
                faults.append(f"35.{k}: tag (35.{n}) is outside its range")
        for a, b in zip(values, values[1:]):
            if b <= a:
                faults.append(f"35.{k}: tag (35.{b}) after (35.{a}), out of reading order")
        first = 60 * (k - 1) + 1
        if values and sorted(values) != list(range(first, first + len(values))):
            faults.append(f"note: 35.{k}: tags are not consecutive from (35.{first})")
        print(f"35.{k}: {len(values)} tags" + (f", (35.{min(values)}) to (35.{max(values)})" if values else ""))

    files = [ROOT / f"ch35/ep35{k}.md" for k in texts] + [ROOT / "ch35/CH35-FRAME.md"]
    files += sorted((ROOT / "code/ch35").glob("ep35*_*.py"))
    for path in files:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = TAG.sub("", line)
            line = re.sub(r"(EXERCISE|[Ee]xercise|Solution|Problem|[Uu]nits)\s*\(?35\.\d\)?", "", line)
            for match in REF.finditer(line):
                numbers = [int(n) for n in NUMBER.findall(match[0])]
                if len(numbers) == 2 and numbers[0] % 60 == 1 and numbers[1] == numbers[0] + 59:
                    continue  # the allocation of a section
                for n in sorted(set(numbers)):
                    where = f"{path.name}:{number}: (35.{n})"
                    if n not in tags:
                        (waiting if owner(n) in absent else faults).append(f"{where} has no tag")

    print(f"{len(tags)} tags; sections absent: {', '.join(f'35.{k}' for k in absent) or 'none'}")
    for title, items in (("faults", faults), ("references into absent sections", waiting)):
        if items:
            print(f"{title} ({len(items)}):\n  " + "\n  ".join(items))
    print("PASS" if not faults and not waiting else "FAIL")


if __name__ == "__main__":
    main()
