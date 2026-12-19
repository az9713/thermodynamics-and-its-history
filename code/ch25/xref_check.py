"""Check episode order, equation anchors, notes and publication hygiene."""

from collections import Counter
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[2]
PATH = ROOT / "ch25/chapter25.md"
TAG = re.compile(r"\\tag\{(\d{1,2}\.\d{1,3}[a-z]?)\}")
LABEL = re.compile(r"\*\*\((\d{1,2}\.\d{1,3}[a-z]?)\)")
REF = re.compile(r"\(((?:[1-9]|[1-3]\d)\.\d{1,3}[a-z]?)\)")
SECTION = re.compile(r"^## (\d{1,2}\.\d+)\b", re.M)
DEFINITION = re.compile(r"^\[\^([^\]\n]+)\]:([^\n]*)", re.M)
TYPE = re.compile(r"\bType [DRH]\b|Not a claim about the past")
COMMENT = re.compile(r"<!--.*?-->", re.S)
MATH = re.compile(r"\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$", re.S)
QUOTE = re.compile(r'“[^”\n]*”|„[^“\n]*“|"[^"\n]*"|«[^»\n]*»')
WORK = re.compile(
    r"\b(?:EVIDENCE\.md|LEDGER\.md|LIVES\.md|HANDOFF\.md|CH25-PLAN\.md|"
    r"CH25-FRAME\.md|BRIEF\.md|L-L25-[A-Z]\d+|"
    r"\b(?:S6[abc]|W[1-4][ab]?|V-[AB])\b|"
    r"\b(?:step 6|step 8|report 29\.\d+)\b)",
    re.I,
)


def earlier_reference_data(chapter):
    chapter_id = f"{chapter:02d}"
    older = ROOT / f"ch{chapter_id}/chapter{chapter_id}.md"
    other = older.read_text(encoding="utf-8")
    return set(TAG.findall(other) + LABEL.findall(other)), set(SECTION.findall(other))


def check(path):
    md = COMMENT.sub("", path.read_text(encoding="utf-8"))
    sections = list(SECTION.finditer(md))
    errors = []
    if [match.group(1) for match in sections] != [f"25.{episode}" for episode in range(1, 9)]:
        errors.append("The eight episode headings must appear once and in order.")
    tags = TAG.findall(md)
    duplicates = [tag for tag, count in Counter(tags).items() if count > 1]
    if duplicates:
        errors.append(f"Duplicate equation tags: {duplicates}")
    tags_by_episode = {}
    for episode, heading in enumerate(sections, 1):
        end = sections[episode].start() if episode < len(sections) else len(md)
        tags_by_episode[episode] = TAG.findall(md, heading.end(), end)
        for tag in tags_by_episode[episode]:
            number = int(re.search(r"\.(\d+)", tag).group(1))
            if not 60 * (episode - 1) < number <= 60 * episode:
                errors.append(f"Equation {tag} outside the reserved numbers of episode {episode}")
    anchors, chapter_sections = set(tags + LABEL.findall(md)), set(SECTION.findall(md))
    other_chapters = {}
    for ref in set(REF.findall(MATH.sub("", md))):
        chapter = int(ref.split(".")[0])
        if chapter == 25:
            target = anchors
        elif chapter < 25:
            if chapter not in other_chapters:
                other_chapters[chapter] = earlier_reference_data(chapter)
            target = other_chapters[chapter][0]
        else:
            target = set()
        if ref not in target:
            errors.append(f"Equation reference {ref} has no anchor")
    for ref in set(re.findall(r"§+(\d{1,2}\.\d+)", md)):
        chapter = int(ref.split(".")[0])
        if chapter == 25:
            target = chapter_sections
        elif chapter < 25:
            if chapter not in other_chapters:
                other_chapters[chapter] = earlier_reference_data(chapter)
            target = other_chapters[chapter][1]
        else:
            target = set()
        if ref not in target:
            errors.append(f"Section reference {ref} has no anchor")
    definitions = DEFINITION.findall(md)
    counts = Counter(key for key, _ in definitions)
    uses = set(re.findall(r"\[\^([^\]\n]+)\](?!:)", md))
    for key, definition in definitions:
        if counts[key] > 1 or key not in uses or not TYPE.search(definition):
            errors.append(f"Duplicate, unused or untyped note: {key}")
        if not re.fullmatch(r"25[0-8]-\d+", key):
            errors.append(f"Unexpected note identifier: {key}")
    for key in uses - counts.keys():
        errors.append(f"Note {key} is referenced but undefined")
    for number, line in enumerate(md.splitlines(), 1):
        # Remove quoted language and link targets before checking reader prose.
        prose = re.sub(r"\]\([^)]+\)", "]", QUOTE.sub("", line))
        token = WORK.search(prose)
        if token:
            errors.append(f"Line {number} contains working text {token.group(0)!r}")
    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"{len(sections)} episodes, {len(tags)} tagged equations, {len(definitions)} notes: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(check(Path(sys.argv[1]) if len(sys.argv) > 1 else PATH))
