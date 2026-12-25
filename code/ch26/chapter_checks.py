"""Check Chapter 26's final cross-references, declared symbols and worked problems."""

from collections import Counter, defaultdict
from pathlib import Path
import re
import runpy
import sys


ROOT = Path(__file__).resolve().parents[2]
REFERENCE = runpy.run_path(str(ROOT / "code/ch25/xref_check.py"))
SYMBOLS = runpy.run_path(str(ROOT / "code/ch25/symbol_scan.py"))


def check_structure(text, chapter_number=26):
    sections = list(REFERENCE["SECTION"].finditer(text))
    assert [item[1] for item in sections] == [f"{chapter_number}.{i}" for i in range(1, 9)]
    all_tags = REFERENCE["TAG"].findall(text)
    assert len(all_tags) == len(set(all_tags))
    for episode, start in enumerate(sections, 1):
        end = sections[episode].start() if episode < len(sections) else len(text)
        tags = REFERENCE["TAG"].findall(text, start.end(), end)
        assert tags and all(tag.startswith(f"{chapter_number}.") for tag in tags)
        values = [int(re.match(r"\d+\.(\d+)", tag)[1]) for tag in tags]
        assert values == sorted(values)
        assert all(60 * (episode - 1) < value <= 60 * episode for value in values)

    prose = REFERENCE["MATH"].sub("", text)
    prose = re.sub(r"\]\(https?://[^\s]+?\)", "]", prose)
    missing = set(REFERENCE["REF"].findall(prose)) - set(all_tags)
    for ref in sorted(missing):
        number = int(ref.split(".")[0])
        if number < chapter_number and ref in REFERENCE["earlier_reference_data"](number)[0]:
            continue
        raise AssertionError(f"Unresolved equation reference ({ref})")
    for ref in set(re.findall(r"§(\d{1,2}\.\d+)", prose)):
        number = int(ref.split(".")[0])
        targets = [item[1] for item in sections] if number == chapter_number else REFERENCE["earlier_reference_data"](number)[1]
        assert ref in targets, ref

    definitions = REFERENCE["DEFINITION"].findall(text)
    definition_counts = Counter(key for key, _ in definitions)
    uses = set(re.findall(r"\[\^([^\]\n]+)\](?!:)", text))
    assert set(definition_counts) == uses, (uses - definition_counts.keys(), definition_counts.keys() - uses)
    for key, definition in definitions:
        assert re.fullmatch(rf"{chapter_number}[0-8]-\d+", key) and definition_counts[key] == 1, key
        assert REFERENCE["TYPE"].search(definition) or "Types D and H" in definition, key
    problems, solutions = text.split("## Problems\n", 1)[1].split("## Solutions\n", 1)
    solutions = re.split(r"^\[\^", solutions, maxsplit=1, flags=re.M)[0]
    for listing in (problems, solutions):
        assert re.findall(r"^([1-8])\. ", listing, re.M) == list("12345678")
    print(f"8 episodes, {len(all_tags)} equations, {len(definitions)} notes and 8 solutions: PASS")


def check_symbols(text, chapter_number=26):
    def used(fragment):
        fragment = re.sub(r"\{\\rm\s+[^{}]*\}", "", fragment)
        return {key for expression in SYMBOLS["MATH"].findall(fragment) for key in SYMBOLS["symbols"](expression)}

    text = re.sub(r"<!--.*?-->|<figure.*?</figure>", "", text, flags=re.S)
    notation = text.split("### Notation and units", 1)[1].split("\n## ", 1)[0]
    declared = {"\\pi", "\\Delta", "e", "O", "o"}
    for row in notation.splitlines():
        if row.startswith("| "):
            declared.update(used(row.split("|")[1]))
    local = defaultdict(set)
    for key, symbols in re.findall(rf"^\| ({chapter_number}\.\d+|Problems|Solutions) \| (.*?) \|", text, re.M):
        local[key].update(used(symbols))
    errors = {}
    sections = re.split(r"^## (.+)$", text, flags=re.M)
    for title, body in zip(sections[1::2], sections[2::2]):
        key = title.split()[0]
        if not (key.startswith(f"{chapter_number}.") or key in {"Problems", "Solutions"}):
            continue
        body = re.sub(r"^\[\^.*$", "", body, flags=re.M)
        unknown = used(body) - declared - local[key]
        if unknown:
            errors[key] = sorted(unknown)
    assert not errors, f"Undeclared symbols: {errors}"
    print(f"Chapter {chapter_number} notation and local symbols: PASS")


def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ch26/chapter26.md"
    text = source.read_text(encoding="utf-8")
    assert not any(ord(character) < 32 and character not in "\n\t" for character in text)
    check_structure(text)
    check_symbols(text)


if __name__ == "__main__":
    # Current chapter uses the revised problem and notation tables.
    runpy.run_path(str(ROOT / "code/ch26/checks.py"), run_name="__main__")
