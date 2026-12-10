# Checks of chapter 17 (step 8, assembly), 2026-12-10

Each script was run from ROOT with `python` (environment `PYTHONUTF8=1`). The `ep17*` check scripts read the episode files `ch17/ep17k.md`, which the assembly did not change; the edits of step 8 are in `ch17/chapter17.md` only. All 22 scripts of the episodes and the frame also printed PASS before the assembly (baseline run).

| Script | Result | Last line printed |
|---|---|---|
| `code/ch17/ep171_check_file.py` | PASS | PASS |
| `code/ch17/ep171_numbers.py` | PASS | PASS (65 checks) |
| `code/ch17/ep171_sympy.py` | PASS | PASS (28 identities) |
| `code/ch17/ep172_check.py` | PASS | PASS |
| `code/ch17/ep172_numbers.py` | PASS | PASS |
| `code/ch17/ep172_sympy.py` | PASS | PASS |
| `code/ch17/ep173_check.py` | PASS | PASS |
| `code/ch17/ep173_numbers.py` | PASS | PASS |
| `code/ch17/ep173_sympy.py` | PASS | PASS |
| `code/ch17/ep174_check.py` | PASS | PASS |
| `code/ch17/ep174_numbers.py` | PASS | PASS |
| `code/ch17/ep174_sympy.py` | PASS | PASS |
| `code/ch17/ep175_numbers.py` | PASS | PASS |
| `code/ch17/ep175_sympy.py` | PASS | PASS |
| `code/ch17/ep176_algebra.py` | PASS | PASS |
| `code/ch17/ep176_numbers.py` | PASS | PASS |
| `code/ch17/ep177_check.py` | PASS | PASS |
| `code/ch17/ep177_numbers.py` | PASS | PASS |
| `code/ch17/ep177_sympy.py` | PASS | PASS |
| `code/ch17/ep178_numbers.py` | PASS | PASS |
| `code/ch17/ep178_sympy.py` | PASS | PASS |
| `code/ch17/units.py` | PASS | PASS |
| `code/ch17/problems.py` | PASS | PASS (52 checks) |
| `code/ch17/xref_check.py` | PASS | PASS (124 tags, 108 cited numbers, 51 section flags, 308 notes, 464 note uses) |
| `code/ch17/build_html.py` | PASS | wrote ch17/chapter17.html (567403 bytes, 3506 math items) PASS |

`code/ch17/assemble.py` built the first draft of `chapter17.md` (PASS); it refuses to overwrite the edited file without `--force`.

Limits of `xref_check.py`: the forbidden-phrase scan skips text inside quotation marks, and prints each skipped hit (three: "obviously" twice in Thomson's quotes, "clearly" once in the translation of a Clausius quote). The join test of CH17-PLAN §10 (person, dated document, numbered result or the steam) was done by reading the 7 pairs of paragraphs, not by script.
