"""Render the Chapter 26 reading copy with the book's dark MathJax template."""

from pathlib import Path
import runpy


def main():
    code = Path(__file__).resolve().parents[1]
    build = runpy.run_path(str(code / "ch25" / "build_html.py"))["build"]
    chapter = code.parent / "ch26" / "chapter26.md"
    html = build(chapter.read_text(encoding="utf-8"), "Chapter 26. The continuity of gas and liquid")
    output = chapter.with_suffix(".html")
    output.write_text(html, encoding="utf-8", newline="\n")
    print(f"Wrote {output.name} ({len(html.encode('utf-8'))} bytes): PASS")


if __name__ == "__main__":
    main()
