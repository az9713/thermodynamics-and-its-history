"""Build the Chapter 26 reading copy with the existing dark MathJax template."""

from pathlib import Path
import runpy
import sys


def main():
    code = Path(__file__).resolve().parents[1]
    build = runpy.run_path(str(code / "ch25" / "build_html.py"))["build"]
    chapter = Path(sys.argv[1]) if len(sys.argv) > 1 else code.parent / "ch26" / "chapter26.md"
    text = chapter.read_text(encoding="utf-8")
    title = text.splitlines()[0].removeprefix("## ")
    html = build(text, title)
    output = chapter.with_suffix(".html")
    output.write_text(html, encoding="utf-8", newline="\n")
    print(f"Wrote {output.name} ({len(html.encode('utf-8'))} bytes): PASS")


if __name__ == "__main__":
    main()
