# HANDOFF — resume point for `thermodynamics-and-its-history`

**Read this file first in each new session.** The standing rules are in `~/.claude/CLAUDE.md`, which loads automatically. This repository has no `CLAUDE.md` of its own. Old states are in `HANDOFF-HISTORY.md`; do not resume from that file.

## Current state (verified 2026-12-23)

- **The book is complete, and the owner closed the project on 2026-12-23.** All 39 chapters are written, reviewed once and repaired once. Read `chNN/chapterNN.html`; the text is in `chNN/chapterNN.md`.
- Subject: heat, steam and atoms, from Boyle 1662 to the Solvay conference of 1911. Two threads are woven together: a documented history of the people, and a post-graduate textbook with each step of each proof. The book has no title.
- Size: 2,770,753 words with formulas and notes, 3,314 numbered equations, 6,248 notes.
- Last work: Chapters 25, 26 and 27 rewritten (`ec062d7`, `244dee8`, `ea784ca`), the citation of (27.363) in Chapter 35 corrected (`ad1a506`), the git history rewritten, `DEVELOPMENT-JOURNEY.md` extended (`df6e74c`), the repository renamed (`d0f5b47`), `README.md` and GitHub Pages added (`001665a`, `8757715`).
- Git: one branch, `main`, in the GitHub repository `thermodynamics-and-its-history`, which is public since 2026-12-23: each push is visible to everyone at once. The owner chose this name on 2026-12-23; the old name was `my-history-book`. The local folder is still `my_history_book`, because 139 tracked files, 49 of them Python scripts, use that path. This file is tracked and pushed.
- GitHub Pages serves only Chapters 27 and 37: `https://az9713.github.io/thermodynamics-and-its-history/ch27/chapter27.html` and `https://az9713.github.io/thermodynamics-and-its-history/ch37/chapter37.html`. The root address has no page (404). The workflow `.github/workflows/pages.yml` copies them with their pictures and MathJax, and runs after each push that changes them. `README.md` shows both chapters with screenshots from `readme/`.
- Only on the owner's computer: most raw source notes in `.ignore/` (37 MB; git tracks only 515 files of this folder).

**Git history.** The history was rewritten on 2026-12-23, and each commit number changed. Commit numbers in the files are the new ones. Do not push an old clone: make a new one. The local memory note `old-history-exposure` has the details and a decision of the user: do not raise this subject again unless the user asks. Do not clear the local reflog without a yes from the user.

## Next task

**No task is open.** Do what the user asks. Do not start any item below without a yes from the user.

| Optional item | What is known |
|---|---|
| Phone layout of Chapters 1 to 24 (recommended first: it affects 24 of 39 chapters) | At 390 px the pages are 281 to 512 px too wide (measured 2026-12-21). A tested CSS repair corrected the width but moved inline formulas off the text line. Check: no page is wider than 390 px, and inline formulas stay on the line |
| Internal working names in the visible text of older chapters | File names and ledger ids that a reader must not see |
| Web start page for the 39 chapters, and a book title | `README.md` lists the chapters, but there is no HTML start page. The README uses the repository name as its heading. The title is the user's decision |
| License for the text and the code | None is chosen; the README says so. The user decides |
| Wide formulas of Chapter 28; "per cent" in Chapter 29 (57 lines) | Layout and spelling only |
| Chapter 33: `chapter_checks.py` fails in two places | Note 333-25 has no type label; symbol `d` is not declared in Section 33.6 |
| Einstein letters in archived copies of a closed site | The user has not answered. Treat this as "no" |
| Eight leftover files in the main folder | `c141.jpg`, `l357.jpg`, `p36.jpg`, `chk1.py`, `ostwfiles.json`, `ep115.md`, `ep164_p2.md`, `image_table.py`. Search the scripts for these names before you delete them |

## Rules of the user for this book

1. One question or one step at a time. Explain in plain words first.
2. At most five agents at one time (2026-12-23). Agents run on Sonnet or Haiku; use Opus only with a reason; never Fable. Set the `model` parameter on each call.
3. One review for each complete chapter, then one repair pass. No review for each step.
4. No word limit for a chapter. Many public-domain images.
5. The relations between the people need evidence. A citation is not a relation. The sections of a chapter must not read as separate stories.
6. When a site refuses a request, do not go around it with another tool. Sites that refused include Gallica pictures and `dwc.knaw.nl`.
7. No personal data in tracked files or commit messages: no name, no email address, no home-folder path, no session link. The account name is permitted only in the address of the repository and of its pages. The author address is the no-reply address in the local git settings.
8. US spelling and "percent" in our own text.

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

## Workflow provenance and evidence

- Skills used on 2026-12-22 and 2026-12-23: `dev-journey` and `handoff-after-clear`. Earlier use is in `HANDOFF-HISTORY.md`, section "Workflow provenance".
- Checked on 2026-12-23: the text checks of Chapters 25 to 39 (only 33 fails); all checks of Chapter 26, with the page at 1400, 768 and 390 px; the author address, commit messages and file tree of the new history in a new copy from GitHub; both live pages at 1400 and 390 px (no formula error, no broken picture) and the README on GitHub.
- Not checked: no repair pass had a second review. No record shows that a person has read Chapters 4 to 16 or 18 to 39. In Chapter 26, 4 of 139 source links did not answer.

## Session-transient scratch

The four pictures in `readme/` are browser screenshots (Playwright, 1100 × 1000 px) of fig27-1, fig27-9, fig37-33 and fig37-9 in the chapter pages. If these figures or the counts of a chapter change, make the screenshots again and correct the numbers in `README.md`.

The scripts of the history rewrite were in a temporary folder and are not in git. The method, if it is needed again: write a clean version of each affected file content into a clone, map old to new content numbers, run `git filter-repo` with that map and a message filter, compare the newest tree and the commit count, scan all contents, and push with `--force-with-lease`. Then replace the commit numbers that the files cite. `DEVELOPMENT-JOURNEY.md` section 7.5 has the steps.
