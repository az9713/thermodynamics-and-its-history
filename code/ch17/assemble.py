"""Assemble ch17/chapter17.md from the frame head and the 8 episode files.
Usage (from ROOT): python code/ch17/assemble.py [--force]

Order: chapter head (CH17-FRAME.md Part 1), episodes 17.1 to 17.8, then every
footnote definition ([^170-n] from frame Part 6, then [^17k-n] of each episode)
at the end of the file, so that the last paragraph of episode k and the first
paragraph of episode k+1 stand next to each other.
The edits of step 8 (joins, duplicates, chapter end) are made in chapter17.md
after this script; so the script refuses to overwrite chapter17.md without --force.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "ch17" / "chapter17.md"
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

frame = (ROOT / "ch17" / "CH17-FRAME.md").read_text(encoding="utf-8")
head = frame.split("# Part 1. Chapter head (book text)", 1)[1].split("# Part 2.", 1)[0].strip()
head = head.replace("## Chapter 17. Two laws", "# Chapter 17. Two laws", 1)
head_notes = re.findall(r"^\[\^170-\d+\]:.*$", frame.split("# Part 6.", 1)[1].split("# Part 7.", 1)[0], flags=re.M)

parts, all_notes = [head], list(head_notes)
for k in range(1, 9):
    text = (ROOT / "ch17" / f"ep17{k}.md").read_text(encoding="utf-8")
    body, notes = split_notes(text)
    body = re.sub(r"^---\s*$", "", body, flags=re.M)          # separator before the notes of 17.1
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    parts.append(body)
    all_notes += notes

out = "\n\n".join(parts) + "\n\n<!-- Notes of the chapter: head [^170-n], then episodes [^17k-n] -->\n\n" + "\n\n".join(all_notes) + "\n"
OUT.write_text(out, encoding="utf-8")
print(f"wrote {OUT}: {len(all_notes)} note definitions, {len(out.split())} words (with notes and comments) PASS")
