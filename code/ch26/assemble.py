"""Assemble the eight Chapter 26 episodes without overwriting an edited chapter."""

from argparse import ArgumentParser
from pathlib import Path
import re


CHAPTER = Path(__file__).resolve().parents[2] / "ch26"
TITLE = "## Chapter 26. The continuity of gas and liquid"
NOTES = re.compile(r"^\[\^26[0-8]-\d+\]:", re.M)


def read(name):
    return (CHAPTER / name).read_text(encoding="utf-8")


def split_notes(text, heading):
    body, separator, notes = text.partition(heading)
    if not separator or not NOTES.search(notes):
        raise ValueError(f"Missing source notes after {heading.strip()!r}")
    return body.strip(), notes.strip()


def assemble():
    frame = read("CH26-FRAME.md").split("\n# Part 2.", 1)[0]
    start = frame.index(TITLE)
    chapter_head, notes = split_notes(frame[start:], "\n### Notes of the chapter head\n")
    sections, definitions = [chapter_head], [notes]
    for episode in range(1, 9):
        source = read(f"ep26{episode}.md")
        if not source.startswith(f"## 26.{episode} "):
            raise ValueError(f"Episode {episode} header missing or out of order")
        body, notes = split_notes(source, "\n### Notes\n")
        sections.append(body)
        definitions.append(notes)
    return "\n\n".join((*sections, read("END-MATTER.md").strip(), *definitions)) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="Write to a separate new preview path")
    args = parser.parse_args()
    target = args.preview or CHAPTER / "chapter26.md"
    text = assemble()
    if target.exists():
        if target.read_text(encoding="utf-8") != text:
            raise SystemExit(f"{target} differs from the episode sources. Use a new preview path.")
        print(f"{target.name} matches the episode sources: PASS")
        return
    with target.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"Assembled {target.name} with {len(text.splitlines())} lines: PASS")


if __name__ == "__main__":
    main()
