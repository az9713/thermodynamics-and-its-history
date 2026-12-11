"""Assemble ch01/chapter01.md from the frame head and the 8 episode files.
Usage (from ROOT): python code/ch01/assemble.py [--force]

Adapted from code/ch17/assemble.py.
Order: chapter head (CH01-FRAME.md Part 1), episodes 1.1 to 1.8, then every
footnote definition ([^10-n] from frame Part 6, then [^1k-n] of each episode)
at the end of the file, so that the last paragraph of episode k and the first
paragraph of episode k+1 stand next to each other.
The edits of step 8 (joins, duplicates, chapter end) are made in chapter01.md
after this script; so the script refuses to overwrite chapter01.md without --force.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch01" / "chapter01.md"
if OUT.exists() and "--force" not in sys.argv:
    sys.exit(f"{OUT} exists; it holds the edits of step 8. Use --force to overwrite.")

def split_notes(text):
    """Return (body, notes): notes = footnote definitions with their continuation lines."""
    body, notes, cur = [], [], None
    for line in text.splitlines():
        if re.match(r"\[\^[^\]]+\]:", line):
            cur = [line]; notes.append(cur); continue
        if cur is not None and line.startswith("    "):   # indented continuation of a note
            cur.append(line); continue
        cur = None
        body.append(line)
    return "\n".join(body), ["\n".join(n) for n in notes]

frame = (ROOT / "ch01" / "CH01-FRAME.md").read_text(encoding="utf-8")
head = frame.split("# Part 1. Chapter head (book text)", 1)[1].split("# Part 2.", 1)[0].strip()
head = head.replace("## Chapter 1. The spring of the air", "# Chapter 1. The spring of the air", 1)
head = head.replace("<!-- word count of the question section: see Part 3.3 -->", "")
head_notes = re.findall(r"^\[\^10-\d+\]:.*$", frame.split("# Part 6.", 1)[1].split("# Part 7.", 1)[0], flags=re.M)

parts, all_notes = [head], list(head_notes)
for k in range(1, 9):
    text = (ROOT / "ch01" / f"ep1{k}.md").read_text(encoding="utf-8")
    body, notes = split_notes(text)
    body = re.sub(r"^---\s*$", "", body, flags=re.M)
    body = re.sub(r"^<!-- Notes of episode 1\.\d -->\s*$", "", body, flags=re.M)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append(body)
    all_notes += notes

ids_def = [re.match(r"\[\^([^\]]+)\]:", n).group(1) for n in all_notes]
assert len(ids_def) == len(set(ids_def)), "a note id is defined twice"
out = "\n\n".join(parts) + "\n\n<!-- Notes of the chapter: head [^10-n], then episodes [^1k-n] -->\n\n" + "\n\n".join(all_notes) + "\n"
ids_ref = set(re.findall(r"\[\^(\d+-\d+)\](?!:)", out))
assert ids_ref == set(ids_def), ("notes referenced and defined differ", ids_ref ^ set(ids_def))
OUT.write_text(out, encoding="utf-8")
print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words (with notes and comments) PASS")
