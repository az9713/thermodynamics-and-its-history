"""Build the Chapter 28 reading copy with the existing dark MathJax template."""

from pathlib import Path
import re
import runpy
import sys


def main():
    code = Path(__file__).resolve().parents[1]
    build = runpy.run_path(str(code / "ch25" / "build_html.py"))["build"]
    chapter = Path(sys.argv[1]) if len(sys.argv) > 1 else code.parent / "ch28/chapter28.md"
    text = chapter.read_text(encoding="utf-8")
    # The vendored single-file MathJax has no boldsymbol extension; \mathbf needs none.
    text = re.sub(r"\\boldsymbol(?=[ {]*[A-Za-z])", r"\\mathbf", text)
    page = build(text, text.splitlines()[0].removeprefix("## "))
    output = chapter.with_suffix(".html")
    output.write_text(page, encoding="utf-8", newline="\n")
    print(f"Wrote {output.name} ({len(page.encode('utf-8'))} bytes): PASS")


if __name__ == "__main__":
    main()
