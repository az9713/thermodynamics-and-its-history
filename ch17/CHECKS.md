# Checks of chapter 17 (step 8, assembly, and the repairs after REVIEW-CODEX.md), 2026-12-10

**Run after the final repair pass (FIXES.md, section "Final repair pass"), 2026-12-10.** From ROOT, with `python -B` (`PYTHONUTF8=1`, `PYTHONDONTWRITEBYTECODE=1`), on the final `chapter17.md`; each exited 0.

| Script | Result | Last line printed |
|---|---|---|
| `code/ch17/fix_checks.py` | PASS | PASS (254 checks): 141 of the first repairs (strings of items 2, 5, 6 and Solution 17.7 updated to the new text) and 113 of the final pass |
| `code/ch17/xref_check.py` | PASS | tags 124, cited numbers 108, flags 59, note definitions 308, note uses 475; PASS |
| `code/ch17/problems.py` | PASS | PASS (52 checks) |
| `code/ch17/units.py` | PASS | 34 of 34 checks pass; PASS |
| `code/ch17/symbol_scan.py` (new) | PASS | symbols 261; declared in N2/N5 180; checked for one meaning 17; N5 rows checked against their sections 37; PASS. `--list` prints each symbol with its sections |
| `code/ch17/build_html.py` | PASS | wrote ch17/chapter17.html (593212 bytes, 3757 math items) PASS |

The `ep17*` scripts were not run again in this pass: they read the episode drafts, which did not change. `symbol_scan.py` was tested on copies of the chapter: unchanged, PASS; with one mutation each ($\tau^*$ in §17.4, $\lambda$ at 1546 and at 1556, italic $bk$, $\iint_G$ at 619, $c$ in (17.124)), FAIL in all six.

**Run after the repairs (FIXES.md), 2026-12-10.** All 26 scripts below were run again from ROOT with `python -B` (`PYTHONUTF8=1`, `PYTHONDONTWRITEBYTECODE=1`) on the repaired `chapter17.md`; each exited 0 and printed PASS. New script: `code/ch17/fix_checks.py`, PASS (141 checks). `xref_check.py` now reports 124 tags, 108 cited numbers, 55 section flags, 308 notes, 467 note uses, and the same three skipped hits inside quotes. `build_html.py` wrote `ch17/chapter17.html` (584004 bytes, 3682 math items).

What tests the chapter text: only `fix_checks.py` and `xref_check.py` read `ch17/chapter17.md`. The `ep17*` check scripts still read the episode drafts `ch17/ep17k.md`, which are superseded and were not changed; their PASS shows that the algebra and numbers inside the scripts hold, not that the printed chapter agrees with them. `fix_checks.py` closes this gap for the repaired statements: for each it asserts that the old printed text is absent, that the new printed text is present, and that the printed expression or number is right.

The table below is the run of the assembly (before the repairs); the results after the repairs are the same, except the counts given above.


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
| `code/ch17/fix_checks.py` (after the repairs) | PASS | PASS (141 checks) |

`code/ch17/assemble.py` built the first draft of `chapter17.md` (PASS); it refuses to overwrite the edited file without `--force`.

Limits of `xref_check.py`: the forbidden-phrase scan skips text inside quotation marks, and prints each skipped hit (three: "obviously" twice in Thomson's quotes, "clearly" once in the translation of a Clausius quote). The join test of CH17-PLAN §10 (person, dated document, numbered result or the steam) was done by reading the 7 pairs of paragraphs, not by script.
