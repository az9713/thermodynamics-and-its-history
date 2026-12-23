"""Chapter 27 equation tags. Read only; reads the section files that exist, so it can run during the writing.

Tests: each tag is in the range of its section (60 numbers each) and the tags rise in reading order;
a tag may have a letter, as (27.242a); each reference (n.m) has a tag; the FIXED tags exist,
because later chapters cite them.
"""

from pathlib import Path
import re

N = 27
FIXED = ['242', '244', '245', '254', '361', '363', '423', '424']
FOLDER = Path(__file__).resolve().parents[2] / f"ch{N}"


def key(tag):
    return int(re.match(r"\d+", tag)[0]), re.sub(r"\d", "", tag)


texts = {k: re.sub(r"<!--.*?-->", "", (FOLDER / f"ep{N}{k}.md").read_text(encoding="utf-8"), flags=re.S)
         for k in range(1, 9) if (FOLDER / f"ep{N}{k}.md").is_file()}
faults, tags = [], {}
for k, text in texts.items():
    own = re.findall(rf"\\tag\{{{N}\.(\d+[a-z]?)\}}", text)
    for tag in own:
        if tag in tags:
            faults.append(f"duplicate ({N}.{tag}) in {N}.{tags[tag]} and {N}.{k}")
        tags[tag] = k
        if (key(tag)[0] - 1) // 60 + 1 != k:
            faults.append(f"{N}.{k}: ({N}.{tag}) is outside its range")
    faults += [f"{N}.{k}: ({N}.{b}) after ({N}.{a})" for a, b in zip(own, own[1:]) if key(b) <= key(a)]
    displays, numbered = len(re.findall(r"\$\$.*?\$\$", text, re.S)), len(own)
    print(f"{N}.{k}: {numbered} tags, {displays} displays" + (f", ({N}.{own[0]}) to ({N}.{own[-1]})" if own else ""))
for k, text in texts.items():
    for ref in sorted(set(re.findall(rf"\({N}\.(\d+[a-z]?)\)", re.sub(r"\$\$.*?\$\$", "", text, flags=re.S)))):
        if ref not in tags:
            faults.append(f"{N}.{k}: ({N}.{ref}) has no tag")
faults += [f"({N}.{tag}) is cited by a later chapter and is absent" for tag in FIXED if tag not in tags]
print("\n".join(faults))
print("FAIL" if faults else "PASS")
raise SystemExit(bool(faults))
