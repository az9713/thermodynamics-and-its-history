"""Assemble Chapter 31. Never overwrites a manuscript that differs from the episodes."""

from argparse import ArgumentParser
from pathlib import Path
import runpy

CODE = Path(__file__).resolve().parents[1]
CHAPTER = CODE.parent / "ch31"
TITLE = "## Chapter 31. The second law: a principle or a probability"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="Write to a separate preview path")
    parser.add_argument("--source", type=Path, default=CHAPTER, help="Folder with frame, episodes, END-MATTER")
    args = parser.parse_args()
    if args.source != CHAPTER and not args.preview:
        parser.error("--source requires --preview")
    target = args.preview or CHAPTER / "chapter31.md"
    text = runpy.run_path(str(CODE / "ch26" / "assemble.py"))["assemble"](args.source, TITLE, 31)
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
