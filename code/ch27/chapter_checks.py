"""Verify Chapter 27's reading manuscript using the book's chapter checks."""

from pathlib import Path
import runpy
import sys


def main():
    code = Path(__file__).resolve().parents[1]
    checks = runpy.run_path(str(code / "ch26" / "chapter_checks.py"))
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else code.parent / "ch27/chapter27.md"
    text = source.read_text(encoding="utf-8")
    assert not any(ord(character) < 32 and character not in "\n\t" for character in text)
    checks["check_structure"](text, 27)
    checks["check_symbols"](text, 27)


if __name__ == "__main__":
    main()
