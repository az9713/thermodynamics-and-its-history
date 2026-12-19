"""Check symbols in Chapter 25 against its chapter and local notation."""

from collections import defaultdict
from pathlib import Path
import re
import sys


PATH = Path(__file__).resolve().parents[2] / "ch25/chapter25.md"
MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$", re.S)
FORMAT = re.compile(r"\\(?:text|mathrm|mathbf|operatorname)\s*\{(?:[^{}]|\{[^{}]*\})*\}|\{\\rm\s+[A-Za-z]+\}")
COMMAND = re.compile(r"\\([A-Za-z]+)|([A-Za-z])")
GREEK = {"alpha", "beta", "gamma", "delta", "epsilon", "varepsilon", "theta", "lambda",
         "mu", "nu", "pi", "rho", "sigma", "phi", "varphi", "omega", "Delta"}


def symbols(expression):
    expression = re.sub(r"\\(?:begin|end|tag)\{[^{}]*\}", "", expression)
    expression = re.sub(r"\\mathcal\s*\{([A-Z])\}", r"\1", expression)
    expression = FORMAT.sub("", expression)
    expression = re.sub(r"\\(?:mathrm|mathbf|mathbb)\s*[A-Za-z]", "", expression)
    expression = re.sub(r"_\s*(?:\{[^{}]*\}|[A-Za-z0-9]+)", "", expression)
    for command, letter in COMMAND.findall(expression):
        if letter or command in GREEK:
            yield letter or "\\" + command


def main(path):
    chapter = path.read_text(encoding="utf-8")
    chapter = re.sub(r"<!--.*?-->|<figure.*?</figure>", "", chapter, flags=re.S)
    notation = chapter.split("### Notation and units", 1)[1].split("\n## ", 1)[0]
    declared = {
        key
        for line in notation.splitlines()
        if line.startswith("| ") and not line.startswith("|---")
        for expression in MATH.findall(line.split("|")[1])
        for key in symbols(expression)
    }
    declared.update({"\\pi", "\\Delta"})
    local = defaultdict(set)
    for line in chapter.splitlines():
        match = re.match(r"^\| (25\.\d+|Solutions) \| (.*?) \|", line)
        if match:
            local[match.group(1)].update(
                key for expression in MATH.findall(match.group(2)) for key in symbols(expression)
            )
    undeclared = defaultdict(set)
    sections = re.split(r"^## (.+)$", chapter, flags=re.M)
    for title, prose in zip(sections[1::2], sections[2::2]):
        if title == "Symbols used in individual sections":
            continue
        section = title.split()[0]
        prose = re.sub(r"^\[\^.*$", "", prose, flags=re.M)
        for expression in MATH.findall(prose):
            undeclared[section].update(set(symbols(expression)) - declared - local[section])
    errors = {section: sorted(keys) for section, keys in undeclared.items() if keys}
    if errors:
        print(f"Undeclared symbols: {errors}")
        return 1
    print("No undeclared mathematical symbols: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else PATH))
