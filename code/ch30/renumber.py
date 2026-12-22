"""Put the Chapter 30 equation tags into reading order and change every reference.

Usage: python -X utf8 code/ch30/renumber.py [--check] [--root FOLDER] [--partial]

Section k owns the tags (30.60k-59) to (30.60k); they are numbered in the order of the \\tag
commands in ch30/ep30k.md. References are changed in ch30/ep30k.md (comments included),
ch30/CH30-FRAME.md and code/ch30/ep30k_*.py (comments and strings only). Forms that change:
\\tag{30.n}, (30.n), (30.n)-(30.m), (30.n-m), (30.n, 30.m), "eq. 30.n, 30.m".
Any other bare 30.n whose number moves is listed and left alone.

--check    print the plan, write nothing
--partial  allow missing sections and references to tags that do not exist
"""

from argparse import ArgumentParser
import io
from pathlib import Path
import re
import sys
import tokenize

SPAN = 60
DASH = "-–"
MORE = rf"(?:\s*(?:,|and|to)\s*30\.\d+|\s*(?:[{DASH}]|--)\s*(?:30\.)?\d+)*"
REFERENCE = re.compile(
    rf"\\tag\{{30\.\d+\}}"
    rf"|\(30\.\d+{MORE}\)"
    rf"|\b(?:[Ee]qs?\.|[Ee]quations?)(?:\s+after)?\s+30\.\d+{MORE}")
NUMBER = re.compile(rf"(?<=30\.)\d+|(?<=[{DASH}])\d+(?![\d.])")
BARE = re.compile(r"(?<![\d.§])30\.(\d+)(?!\d)")
RANGE = re.compile(rf"30\.(\d+)\)?\s*(?:[{DASH}]|--)\s*\(?(?:30\.)?(\d+)")
SKIP_BARE = re.compile(r"(§|[Ss]ections?|[Pp]roblem|[Ee]xercise|EXERCISE|SYMBOLS OF|Local symbols of|Fig\.|#)\s*$")


def read(path):
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def regions(path, text):
    """Character spans where references may stand: all of a text, comments and strings of a script."""
    if path.suffix != ".py":
        return [(0, len(text))]
    starts = [0]
    for line in io.StringIO(text, newline="").readlines():
        starts.append(starts[-1] + len(line))
    wanted = {tokenize.COMMENT, tokenize.STRING, getattr(tokenize, "FSTRING_MIDDLE", -1)}
    return [(starts[t.start[0] - 1] + t.start[1], starts[t.end[0] - 1] + t.end[1])
            for t in tokenize.generate_tokens(io.StringIO(text, newline="").readline) if t.type in wanted]


def where(path, text, at):
    return f"{path.name}:{text.count(chr(10), 0, at) + 1}"


def section_range(a, b):
    """A row such as (30.301)-(30.360) names the allocation of a section, not equations."""
    return a % SPAN == 1 and b == a + SPAN - 1


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    mapping, problems, files = {}, [], []
    for k in range(1, 9):
        episode = args.root / "ch30" / f"ep30{k}.md"
        if not episode.is_file():
            print(f"missing: {episode.name}")
            if not args.partial:
                problems.append(f"{episode.name} does not exist")
            continue
        files.append(episode)
        files += sorted((args.root / "code/ch30").glob(f"ep30{k}_*.py"))
        low = SPAN * (k - 1) + 1
        tags = [int(n) for n in re.findall(r"\\tag\{30\.(\d+)\}", read(episode))]
        if len(set(tags)) != len(tags):
            problems.append(f"{episode.name}: duplicate tags {sorted({t for t in tags if tags.count(t) > 1})}")
        if bad := [t for t in tags if not low <= t < low + SPAN]:
            problems.append(f"{episode.name}: tags outside {low}-{low + SPAN - 1}: {bad}")
        if len(tags) > SPAN:
            problems.append(f"{episode.name}: more than {SPAN} tags")
        mapping.update({old: low + i for i, old in enumerate(tags)})
    files.append(args.root / "ch30" / "CH30-FRAME.md")

    dangling, outputs, bare, ranges = [], {}, [], []
    for path in files:
        text = read(path)
        pieces, done = [], 0
        covered = []
        for start, stop in regions(path, text):
            for match in REFERENCE.finditer(text, start, stop):
                covered.append(match.span())

        def new_number(match):
            return str(mapping.get(int(match[0]), int(match[0])))

        allocation = []
        for found in re.finditer(rf"\(30\.(\d+)\)[{DASH}]\(30\.(\d+)\)", text):
            if section_range(int(found[1]), int(found[2])):
                allocation.append(found.span())

        def exempt(span):
            return any(a <= span[0] and span[1] <= b for a, b in allocation)

        for start, stop in covered:
            if exempt((start, stop)):
                continue
            old = text[start:stop]
            for n in NUMBER.findall(old):
                if int(n) not in mapping:
                    dangling.append(f"{where(path, text, start)}: (30.{n}) has no \\tag")
            pieces += [text[done:start], NUMBER.sub(new_number, old)]
            done = stop
        new = "".join(pieces) + text[done:]
        if new != text:
            outputs[path] = new

        # ranges, also those written as two bracketed numbers: the set must stay contiguous
        for found in RANGE.finditer(text):
            a, b = int(found[1]), int(found[2])
            if any(s <= found.start() < t for s, t in covered) and a < b and not exempt(found.span()):
                moved = sorted(mapping.get(n, n) for n in range(a, b + 1) if n in mapping)
                if moved and moved != list(range(mapping.get(a, a), mapping.get(b, b) + 1)):
                    ranges.append(f"{where(path, text, found.start())}: range {a}-{b} is not a range after "
                                  f"renumbering (its equations become {moved})")
        for start, stop in regions(path, text):
            for match in BARE.finditer(text, start, stop):
                n = int(match[1])
                if (mapping.get(n, n) != n and not any(s <= match.start() < t for s, t in covered)
                        and not SKIP_BARE.search(text[max(0, match.start() - 24):match.start()])):
                    bare.append(f"{where(path, text, match.start())}: bare 30.{n} "
                                f"(would be 30.{mapping[n]}), not changed")

    changed = {old: new for old, new in mapping.items() if old != new}
    print(f"{len(mapping)} tags, {len(changed)} change")
    print("  " + ", ".join(f"{a}>{b}" for a, b in sorted(changed.items())))
    for title, items in (("references to missing tags", dangling), ("ranges to check by hand", ranges),
                         ("bare numbers", bare), ("errors", problems)):
        if items:
            print(f"{title} ({len(items)}):")
            print("  " + "\n  ".join(items))
    if args.check:
        print(f"--check: {len(outputs)} files would change: {[p.name for p in outputs]}")
        return 1 if problems or dangling else 0
    if problems or (dangling and not args.partial):
        print("FAIL: nothing written")
        return 1
    for path, new in outputs.items():
        with path.open("w", encoding="utf-8", newline="") as handle:
            handle.write(new)
    print(f"{len(outputs)} files written: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
