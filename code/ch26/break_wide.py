"""Wrap selected Chapter 26 display equations while preserving their terms."""

from argparse import ArgumentParser
from pathlib import Path
import re


MANUSCRIPT = Path(__file__).resolve().parents[2] / "ch26" / "chapter26.md"
WRAPS = {
    "26.3": (
        r"\frac{1}{\delta}=",
        r"\qquad l=\frac{17000",
        r"\\" + "\n" + r"&l=\frac{17000",
        r"&=\frac{V_{0,{\rm air}}",
    ),
}


def wrap(text):
    seen = set()
    changed = []

    def edit(match):
        tex = match[1]
        tag = re.search(r"\\tag\{(26\.\d+)\}", tex)
        if not tag or tag[1] not in WRAPS:
            return match[0]
        number = tag[1]
        seen.add(number)
        begin, marker, separator, first_equals = WRAPS[number]
        if separator in tex and r"\begin{aligned}" in tex:
            return match[0]
        assert tex.count(begin) == 1 and tex.count(marker) == 1, number
        content, tag_tail = tex[:tag.start()].strip(), tex[tag.start():]
        content = content.replace(begin, begin[:-1])
        content = content.replace(r"\frac{V_{0,{\rm air}}", first_equals, 1)
        content = content.replace(marker, separator)
        changed.append(number)
        return "$$\n\\begin{aligned}\n" + content + "\n\\end{aligned}\n" + tag_tail + "$$"

    new = re.sub(r"\$\$(.*?)\$\$", edit, text, flags=re.S)
    assert seen == WRAPS.keys(), "all targeted display tags must occur"
    return new, changed


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="check a separate assembled input without modifying it")
    parser.add_argument("--check", action="store_true", help="verify that the reading manuscript is already wrapped")
    args = parser.parse_args()
    target = args.preview or MANUSCRIPT
    text = target.read_text(encoding="utf-8")
    new, changed = wrap(text)
    assert wrap(new) == (new, []), "equation wrapping must be idempotent"
    if args.check:
        assert not changed, changed
    if changed and not args.preview:
        target.write_text(new, encoding="utf-8", newline="\n")
    print(f"{len(changed)} display equations {'would wrap' if args.preview else 'wrapped'}: PASS")


if __name__ == "__main__":
    main()
