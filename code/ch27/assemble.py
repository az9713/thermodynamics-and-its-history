"""Assemble Chapter 27 and preserve any separately edited reading manuscript."""

from argparse import ArgumentParser
from pathlib import Path
import runpy


def assemble():
    here = Path(__file__).resolve()
    common = runpy.run_path(str(here.parents[1] / "ch26" / "assemble.py"))
    chapter = here.parents[2] / "ch27"
    title = "## Chapter 27. Gibbs and the equilibrium of heterogeneous substances"
    return chapter, common["assemble"](chapter, title, 27)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, help="Write to a separate new preview path")
    args = parser.parse_args()
    chapter, text = assemble()
    target = args.preview or chapter / "chapter27.md"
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
