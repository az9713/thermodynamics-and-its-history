# HANDOFF — Thermodynamics and its history

**Read HANDOFF.md first, then the applicable project instructions.** [HANDOFF-HISTORY.md](HANDOFF-HISTORY.md) is archival.

## Current state (verified 2026-12-26 UTC)

**Phase 9 is paused. Wait for an explicit resume request before continuing the audit.**

The active project is Phase 9, independent mathematical verification across 39 chapters. Preserve historical mathematical notation, including barred logarithms, decimal punctuation, symbols, units and sign conventions. Keep documented source errors visible and explain recomputations separately. Correct errors made by the book itself.

- [README](README.md) links the [reader](https://az9713.github.io/thermodynamics-and-its-history/) and [Phase 9 ledger](https://az9713.github.io/thermodynamics-and-its-history/phase9.html). All 39 chapter pages are part of the site.
- Local and remote `main` matched at [642fe52](https://github.com/az9713/thermodynamics-and-its-history/commit/642fe5239089a4e813982e49ae8bfbabad10ab1c) on 2026-12-26 UTC. The push included `587d3f9`, which corrected the Chapter 19 source note and review. The stated temperature gives 42141/493.2 ≈ 85.44 and 366.7 − 42141/493.2 ≈ 281.26. The chapter’s `ep199_manual.py` passed 48 checks.
- `642fe52` synchronized the report and all three affected CSV files with source revision `587d3f9` for entries 19.4590 and 19.4591. It also committed [code/phase9_steam.py](code/phase9_steam.py) as a draft. The draft remains outside the registered checks.
- The local build validated 48 pages and 40,410 indexed passages. [Pages](https://github.com/az9713/thermodynamics-and-its-history/actions/runs/51878392131) succeeded and all 137 deployed files matched the build. [Book checks](https://github.com/az9713/thermodynamics-and-its-history/actions/runs/51878392060) were still running at the last status check. Verify the final result before relying on it.

### Ledger checkpoint

[phase9-verification.csv](phase9-verification.csv) covers the 23,414 comparisons left after four earlier passes over 29,152 pairs. The fifth pass has 15,506 entries with findings and **7,908 open**. Of the findings, 13,896 are labeled calculation. Other findings include historical discrepancies, premises, indices and repetitions. A closed entry does not necessarily mean an independent proof. The earlier pass in `phase9-examples.csv` still reports 23,414 by design.

| Chapter | 19 | 22 | 28 | 29 | 24 | 27 | 26 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Open pairs | 864 | 868 | 886 | 958 | 966 | 1,068 | 1,083 | 1,215 |

The other 31 chapters have zero open pairs in this ledger. Recount from the repository root with the following command.

```sh
awk -F, '$5=="open"{n[$1]++} END{for(i in n)print i,n[i]}' phase9-verification.csv | sort -n
```

## Next task

**Once resumed, finish validation of Chapter 19’s steam-engine draft.** The last partial test had 251 pairs left before the final block was added. The full draft test was suspended before its result was confirmed. No Chapter 19 draft findings have been counted yet.

1. Inspect `git status -sb`, the two CSV rows changed in `642fe52` and the tracked draft. Use the dependencies in [.github/workflows/checks.yml](.github/workflows/checks.yml). Run the draft in isolation as described below. If it stalls, isolate the slow expression. Large fractional powers in the pressure fit are one possible cause. Use high-precision evaluation for numerical checks and retain exact algebra where practical.

2. Check each group against the actual displays, especially grouped inputs, the 2B temperature difference (34.32 versus 34.323), historical versus recomputed efficiency, and the corrected footnote. Split groups where the residuals do not substantiate every assigned pair. Resolve duplicate or missing coordinates. The target after all 864 are supported is **7,044 open**, subject to review.
3. Follow the `brownian` and `dissipation` examples in [code/phase9_cases.py](code/phase9_cases.py). Import `steam` and call `steam(case,given)` once. Add a linked worked example in [phase9.html](phase9.html). After reviewing the affected displays, regenerate the source fingerprint in [code/phase9_verify.py](code/phase9_verify.py). Retain the guard. Run the audit scripts in CI order and check the resulting diffs.
4. Continue the remaining chapters in the table. Keep the chapter Markdown, corresponding episode, HTML and numerical checks consistent. For new chapter corrections, commit the sources first and pin that revision in the site generator, report and ledger reader. Preserve unrelated edits. Update the README and report totals. Adapt the Chapter 26 open-filter expectations in `code/check_reader.cjs` when that chapter closes, and test the zero-open state at the end.
5. When publication resumes, run `python code/qa.py --full --browser` with the workflow dependencies. Review diffs and reproducibility before committing and pushing. Keep HTML dark, mobile-readable and linked prominently from README. Preserve existing Pages content. Verify both GitHub workflows and run `python code/check_live.py` after deployment. Report remaining uncertainty, including any source measurements that could only be treated as inputs. Downloadable PDF and EPUB editions were not regenerated in this pass.

## Reproducing the draft checks

- Use the registration helpers in `code/phase9_cases.py` to call `steam(case,given)` in isolation. Compare the registered triples with the open Chapter 19 rows in `phase9-verification.csv`. A bare span ID denotes pair 1. A dotted ID identifies another pair. Keep the explicit IDs in the draft so later status changes cannot remove checks.
- Recover surrounding text from the generated `_site/phase9-19.json`, chapter sources and inventory functions. The verifier computes SHA-256 over `repr((key,tex)).encode()` for registered cases or premises in chapter, span and pair order. Review unexpected changes before updating the expected digest.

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
