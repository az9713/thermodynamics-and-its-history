"""Restore intended aligned row breaks in Chapter 25 display equations."""
from pathlib import Path
import re


CHAPTER = Path(__file__).resolve().parents[2] / "ch25" / "chapter25.md"
ROW_BREAKS = { "25.121": 2, "25.123": 1, "25.181": 3, "25.182": 2,
               "25.185": 2, "25.302": 1, "25.303": 1 }
SINGLE_END = re.compile(r"(?<!\\)\\([ \t]*\n)")


def main():
    text = CHAPTER.read_text(encoding="utf-8")
    seen = set()
    changed = 0

    def edit(match):
        nonlocal changed
        tex = match[1]
        tag = re.search(r"\\tag\{(25\.\d+)\}", tex)
        if not tag or tag[1] not in ROW_BREAKS:
            return match[0]
        seen.add(tag[1])
        assert r"\begin{aligned}" in tex
        result, repaired = SINGLE_END.subn(lambda match: r"\\" + match[1], tex)
        assert repaired in (0, ROW_BREAKS[tag[1]]), (tag[1], repaired)
        changed += repaired > 0
        return "$$" + result + "$$"

    result = re.sub(r"\$\$(.*?)\$\$", edit, text, flags=re.S)
    assert seen == ROW_BREAKS.keys()
    if changed:
        CHAPTER.write_text(result, encoding="utf-8", newline="\n")
    print(f"{changed} display equations wrapped; equation content preserved: PASS")


if __name__ == "__main__":
    main()
