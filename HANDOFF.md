# HANDOFF — Thermodynamics and its history

**Read HANDOFF.md first, then the applicable project instructions.** [HANDOFF-HISTORY.md](HANDOFF-HISTORY.md) is archival.

## Phase 9 checkpoint · 2026-12-26 UTC

The [audit page](https://az9713.github.io/thermodynamics-and-its-history/phase9.html) covers all 29,152 extracted comparisons from 85,508 math spans in 39 chapters. The final ledger has zero unassigned pairs. [README](README.md) links the report and each chapter. The report pins the [audited chapter revision](https://github.com/az9713/thermodynamics-and-its-history/tree/f573969c7b8cd717fc6005893842a290c710d290). Use the [Actions history](https://github.com/az9713/thermodynamics-and-its-history/actions) to check Pages and Book checks for the commit you are reading.

### Interpreting coverage

- The earlier passes contributed 5,738 findings. The 23,414 rows marked open in the fourth pass feed [the fifth pass](phase9-verification.csv). Each row uses chapter, span and pair numbers. A bare span in a case denotes pair 1.
- Many pairs share evidence. A recorded finding can represent a premise, index, historical discrepancy or repeated step. The report separates these from the 39 selected derivation checks and 896 table-cell checks. It does not certify every derivation, prose claim, figure or source transcription.
- The last eight chapters in the queue were 17, 19, 22, 24 and 26–29. Their calculations are registered in [phase9_cases.py](code/phase9_cases.py). Chapter 19 uses [phase9_steam.py](code/phase9_steam.py). The other seven use phase9_chNN.py.
- Preserve historical notation, including barred logarithms, decimal conventions, units and signs. Retain historical discrepancies with an explanation. Correct the book’s own computations. The online text and Markdown include repairs that the earlier PDF and EPUB lack.

### Reproducing or extending the checks

1. Follow [the workflow](.github/workflows/checks.yml) with Python 3.12. Run the six audit scripts in order. Inspect changes to the CSV files and review any source fingerprint changes before accepting them.
2. The verifier hashes the full TeX of registered cases and premises in chapter, span and pair order. Keep explicit reference lists. A changed fingerprint requires comparing the expression with the test and its assumptions.
3. Run the book and mobile tests against a fresh site build. Keep the pinned chapter revision in the report, site builder and reader consistent. Check the deployed files with code/check_live.py after Pages succeeds.
4. For deeper verification, start with the shared evidence filter. Derive individual intermediate steps from their premises and check transcriptions against primary sources. Keep the distinction between coverage and independent proof.

## Book conventions

Use US spelling and “percent” in editorial text. Preserve historical quotations. Document relations between people with direct evidence. Respect access restrictions on source sites. Keep private information out of tracked files and commit messages.

## How to change a chapter

- **Chapters 25 to 39:** edit the section file `chNN/epNNk.md`, not `chapterNN.md`. Delete `chapterNN.md` and `.html` (they are in git), then run the scripts in `code/chNN/`: `assemble.py`, `add_figures.py`, `build_html.py`. For Chapter 26 use `write_chapter.py` in place of `assemble.py`.
- **Chapters 1 to 24:** the repairs exist only in `chapterNN.md`. Edit that file, then run `build_html.py`. Never run `assemble.py --force`: it removes the repairs.
- **Checks:** `chapter_checks.py` (for Chapter 26: `checks.py`), `check_links.py`, `solutions.py`, the section scripts, and last, alone, `render_check.py`. `figures.py` writes files: do not run it together with a check. It changes internal ids in some drawings; restore those files with git if no drawing changed.
- **Never run:** `code/ch35/step6-checks/gibbs/assemble_and_check.py`, or any `chNN_copy_step6.py`. They write over later corrections.
- **Do not change or delete**, because later chapters load them: `assemble.py`, `chapter_checks.py`, `ch26_copy_step6.py`, `check_links.py` and `render_check.py` in `code/ch26/`; `build_html.py`, `xref_check.py` and `symbol_scan.py` in `code/ch25/`; `INSPECT`, `Page` and `probe` in `code/ch27/`.
- **Keep number and content** of these equations, because later chapters cite them: (26.122), (26.243), (27.242), (27.244), (27.245), (27.254), (27.361), (27.363), (27.423), (27.424). Keep also the tags (26.121a) and (26.121b).

## Where to read things

- `DEVELOPMENT-JOURNEY.md`: the whole project from the first prompt, with decisions, errors, checks, size and cost.
- `PIPELINE.md`: the stages for a chapter. `BOOK-SPEC.md` and `BOOK-DESIGN.md`: the contract and the design. `CHAPTER-LIST.md`: the 39 chapters.
- `EVIDENCE.md` (19.8 MB), `LEDGER.md` (7.1 MB), `LIVES.md` (1.8 MB): sources, claims and lives. Search them; never load them whole.
- `chNN/FIXES*.md`: each repair and its reason. In Chapters 25 to 27, `REVIEW-A.md`, `REVIEW-B.md` and `FIXES.md` belong to the old text.
- `HANDOFF-HISTORY.md`: old states and the results of the plan steps. When another file names a section of `HANDOFF.md` that is not here, look there.
