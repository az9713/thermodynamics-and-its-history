r"""Chapter 39 equation tags (39.1) to (39.540). Read only.
The numbers of the prints, as "(1)" or "(5a)", have no chapter part and are not read as references.

Lists duplicate tags, tags outside the range of their section, tags out of reading order and
references without a tag. A display of another section may be cited by number.
Lists also formula numbers that are not \tag{39.n}: a typed "(39.n)" in a display, \eqno, and a tag of
another form. A typed number such as "(5a)" at the end of a display line is listed apart, to be looked at.
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
TAG = re.compile(r"\\tag\{39\.(\d+)\}")
# the reference forms of renumber.py
MORE = r"(?:\s*(?:,|and|to)\s*39\.\d+|\s*(?:[–-]|--)\s*(?:39\.)?\d+)*"
REF = re.compile(rf"\(39\.\d+\)(?:\s*[–-]\s*\(39\.\d+\))?|\(39\.\d+{MORE}\)"
                 rf"|\b(?:[Ee]qs?\.|[Ee]quations?)(?:\s+after)?\s+39\.\d+{MORE}")
DISPLAY = re.compile(r"\$\$.*?\$\$", re.S)
OTHER_TAG = re.compile(r"\\tag\*?\{([^}]*)\}")
TYPED = re.compile(r"(?:\\text\{\s*)?\(39\.\d+\)")
PRINT = re.compile(r"(?:\\q?quad|\\hfill|\\text\{)\s*\(\d{1,3}[a-z']?\)")
NUMBER = re.compile(r"(?<=39\.)\d+|(?<=[–-])\d+(?![\d.])")


def owner(n):
    return (n - 1) // 60 + 1


def main():
    texts = {k: (ROOT / f"ch39/ep39{k}.md") for k in range(1, 10)}
    texts = {k: p.read_text(encoding="utf-8") for k, p in texts.items() if p.is_file()}
    absent = [k for k in range(1, 10) if k not in texts]
    tags, faults, waiting, typed = {}, [], [], []
    for k, text in texts.items():
        values = [int(n) for n in TAG.findall(text)]
        for n in values:
            if n in tags:
                faults.append(f"duplicate tag (39.{n}) in 39.{tags[n]} and 39.{k}")
            tags[n] = k
            if owner(n) != k:
                faults.append(f"39.{k}: tag (39.{n}) is outside its range")
        for a, b in zip(values, values[1:]):
            if b <= a:
                faults.append(f"39.{k}: tag (39.{b}) after (39.{a}), out of reading order")
        first = 60 * (k - 1) + 1
        if values and sorted(values) != list(range(first, first + len(values))):
            faults.append(f"note: 39.{k}: tags are not consecutive from (39.{first})")
        for match in DISPLAY.finditer(text):
            body = TAG.sub("", match[0])
            where = f"ep39{k}.md:{text.count(chr(10), 0, match.start()) + 1}"
            faults += [f"{where}: \\tag{{{t}}} is not of the form 39.n" for t in OTHER_TAG.findall(body)]
            faults += [f"{where}: \\eqno in a display"] if "\\eqno" in body else []
            faults += [f"{where}: typed number {t} in a display, not as \\tag" for t in TYPED.findall(body)]
            typed += [f"{where}: {t}" for t in PRINT.findall(body)]
        print(f"39.{k}: {len(values)} tags" + (f", (39.{min(values)}) to (39.{max(values)})" if values else ""))

    files = [ROOT / f"ch39/ep39{k}.md" for k in texts] + [ROOT / "ch39/CH39-FRAME.md"]
    files += sorted((ROOT / "code/ch39").glob("ep39*_*.py"))
    for path in files:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = TAG.sub("", line)
            line = re.sub(r"(EXERCISE|[Ee]xercise|Solution|Problem|[Uu]nits)\s*\(?39\.\d\)?", "", line)
            for match in REF.finditer(line):
                numbers = [int(n) for n in NUMBER.findall(match[0])]
                if len(numbers) == 2 and numbers[0] % 60 == 1 and numbers[1] == numbers[0] + 59:
                    continue  # the allocation of a section
                for n in sorted(set(numbers)):
                    where = f"{path.name}:{number}: (39.{n})"
                    if n not in tags:
                        (waiting if owner(n) in absent else faults).append(f"{where} has no tag")

    print(f"{len(tags)} tags; sections absent: {', '.join(f'39.{k}' for k in absent) or 'none'}")
    for title, items in (("faults", faults), ("references into absent sections", waiting)):
        if items:
            print(f"{title} ({len(items)}):\n  " + "\n  ".join(items))
    if typed:
        print("numbers typed in displays, to look at (a print's number is allowed):\n  " + "\n  ".join(typed))
    print("PASS" if not faults and not waiting else "FAIL")


if __name__ == "__main__":
    main()
