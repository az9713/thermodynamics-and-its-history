"""Assemble Chapter 25 from its head, eight episodes and end matter."""

from argparse import ArgumentParser
from pathlib import Path
import re
import sys


CHAPTER = Path(__file__).resolve().parents[2] / "ch25"
OUTPUT = CHAPTER / "chapter25.md"
TITLE = "## Chapter 25. Mendeleev: the periodic law"
NOTES = re.compile(r"^\[\^25\d-\d+\]:", re.M)


def read(name):
    return (CHAPTER / name).read_text(encoding="utf-8")


def split_notes(text, heading):
    body, separator, notes = text.partition(heading)
    if not separator or not NOTES.search(notes):
        raise ValueError(f"Missing definitions after {heading!r}")
    return body.strip(), notes.strip()


def assemble():
    frame = read("CH25-FRAME.md").split("# Part 2.", 1)[0]
    head, head_notes = split_notes(TITLE + frame.split(TITLE, 1)[1], "\n### Notes of the chapter head\n")
    sections, definitions = [head], [head_notes]
    for episode in range(1, 9):
        text = read(f"ep25{episode}.md")
        if not text.startswith(f"## 25.{episode} "):
            raise ValueError(f"Episode {episode} has an out-of-order or missing title")
        section, notes = split_notes(text, "\n### Notes\n")
        sections.append(section)
        definitions.append(notes)
    end_matter = read("END-MATTER.md").strip()
    return "\n\n".join((*sections, end_matter, *definitions)) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="Write to a new preview path")
    args = parser.parse_args()
    target = args.preview or OUTPUT
    chapter = assemble()
    if target.exists():
        if target.read_text(encoding="utf-8") == chapter:
            print(f"{target.name} already matches episode sources: PASS")
            return
        sys.exit(f"{target} differs from episode sources. Use a new preview path to compare.")
    with target.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(chapter)
    print(f"Assembled {target.name}: {len(chapter.splitlines())} lines; PASS")


if __name__ == "__main__":
    main()
