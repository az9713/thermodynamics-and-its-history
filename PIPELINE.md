# Pipeline for one chapter (chapters 4 to 39)

Set on 2026-12-12 (seventeenth session) for the user's goal: "complete the rest of the chapters. verify only upon completion of each chapter, by a separate agent with sonnet or haiku model."
It repeats the method of chapter 3. Each agent prompt names a stage of this file and the chapter number N. `NN` is N with two digits (04, 05, ... 39). ROOT = `~\Downloads\my_history_book`.

## Rules for every agent

1. Read `ROOT/HANDOFF.md` lines 1 to 75 (the rules of the book), then the stage below. Do not spawn subagents.
2. Write only the files that your stage names. Never edit another chapter's files. Never run any `assemble.py --force`.
3. Models: the main session gives each agent sonnet or haiku. Never Fable.
4. Shell: if Git Bash fails, use PowerShell. Edit UTF-8 files only with Python (`python -X utf8`), never with PowerShell Get-Content/Set-Content.
5. Downloads go to `~/AppData/Local/Temp/claude/s/chNN/` (make it), never into ROOT.
6. The model for every stage is chapter 3. Find its file with Glob, read it, and adapt it. Do not copy its content.
7. End with a report of under 300 words: files written, scripts and whether each printed PASS, what the record did not have, every doubt.
8. Do not ask the user questions. Decide, write the decision and its reason into your file, and go on.

## Stage S6a: briefs for the source search

Input: `CHAPTER-LIST.md` entry of chapter N; the step 5 rows of its result ids in `EVIDENCE.md` Part 4 (from line 1753; grep the ids); the chapter 3 briefs in `EVIDENCE.md` (grep `^## BRIEFS of the chapter 3 step 6 agents`; about 270 lines).
Write in `ROOT/.ignore/step6/chNN/`: `BRIEF-common.md`, `BRIEF-paper.md`, and 2 to 4 `TASK-<name>.md` files (one or more paper tasks, and one `TASK-lives.md` for lives, timeline, ties and public-domain images). Each result id of the entry is in exactly one task. Adapt the "Traps" section to the years of the chapter. Each task names its report file `ROOT/.ignore/step6/chNN/chNN-<name>.md` and its script folder `ROOT/code/chNN/step6-checks/<name>/`.

## Stage S6b: one source search (one agent per task file)

Read `BRIEF-common.md`, then `BRIEF-paper.md` (paper tasks) and your `TASK-<name>.md`. Open the first printings (archive.org route of the brief; page images with the Read tool). Write the report in the form of `EVIDENCE.md` REPORT 8.1 (chapter 3). The first line of the report is `STATUS: COMPLETE` only when it is complete; write the report file in parts as you go, so a stop does not lose it.

## Stage S6c: integrate step 6 (only one S6c runs at a time: it edits shared files)

1. Write `code/chNN/chNN_copy_step6.py` from `code/ch03/ch03_copy_step6.py`. It copies the reports and the briefs word for word into `EVIDENCE.md` as the next `# PART` (grep `^# PART` for the last number), the ledger rows and tie events into `LEDGER.md` (cite as `N:L-...`), and the lives into `LIVES.md`. It asserts each report starts with `STATUS: COMPLETE`. Run it once.
2. Compare 4 items (a number, a quote, a date, a tie quote) with the page image yourself. Write the result into the plan.
3. Write `ROOT/CHNN-PLAN.md` with the sections of `CH03-PLAN.md` (1 changes to the entry, 2 results from earlier chapters, 3 episodes, 4 ties and main-agent decisions, 5 proofs to add, 6 first printings, 7 not found, 8 not done, 10 continuity, 9 timeline). Read the last section of the chapter before (N-1) so the first episode picks up from it.
4. Add "Corrected by step 6" lines to the chapter N entry of `CHAPTER-LIST.md`. Run `python check_chapters.py`; it must show no error.
5. Write `ROOT/chNN/BRIEF.md` from `ch03/BRIEF.md`, with the chapter's persons, line ranges of the new PART, the ledger and lives ranges, the values that conflict, and the scratch folder of rule 5.

## Stage W1a: frame

Read `chNN/BRIEF.md` and `CHNN-PLAN.md`, and `ch03/CH03-FRAME.md` as the model of form. Write `chNN/CHNN-FRAME.md` (chapter head, notation, a fixed block of equation numbers per episode, note ids `[^Nk-n]`, the join table) and `code/chNN/units.py` (prints PASS). Episode files are `chNN/epNk.md` (example: `ch04/ep41.md`, `ch04/ep410.md`, `ch12/ep121.md`).

## Stage W1b: images (haiku)

Read the image list in the lives report of the chapter (`EVIDENCE.md`, the new PART) and `ch03/img/MANIFEST.md`. Download public-domain images only (PD by age, or PD mark); no CC BY, CC BY-SA, CC BY-NC or CC0 (chapter 6 rule). No archive.org `jstor-*` page scans: their notice limits reuse to non-commercial purposes (decision 2026-12-12, ch06 REVIEW-B B1); find another scan of the same page. No file sourced from Gallica/BnF (same non-commercial terms; decision 2026-12-12, ch07). Google Books scans (archive.org items with Google's usage note) are allowed: the note is a request, not a licence, and the works are public domain; prefer a non-Google scan when one exists (decision 2026-12-12, ch10). No file that is public domain in the US only ({{PD-US}} by publication date, DPLA US-only); a US federal work ({{PD-USGov}}, e.g. HABS) is allowed, because no copyright arises in it (decision 2026-12-12, ch09 review). Retry an HTTP 429 after a wait. Write `chNN/img/` and `chNN/img/MANIFEST.md` (source URL, author, date, licence, caveat for each file). Aim for many: portraits, families, homes, institutions, title pages, apparatus plates.

## Stage W2: episodes (one agent per 2 episodes)

Read `chNN/BRIEF.md` all, the frame all, and your episodes in the plan. Write `chNN/epNk.md` for your episodes and their scripts `code/chNN/epNk_*.py` (each prints PASS). Follow the hard rules of the brief.

## Stage W3: assembly

Model: `ch03/ASSEMBLY.md` and `code/ch03/assemble.py`. Write `chNN/chapterNN.md` (joins, duplicates removed, notation, "Not found", problems with solutions), `chNN/ASSEMBLY.md`, `code/chNN/assemble.py`, `xref_check.py`, `symbol_scan.py`, `problems.py`. All print PASS. `xref_check.py` must also fail on a working name in the text or notes (EVIDENCE.md, REPORT, PART, LEDGER.md, LIVES.md, PLAN, frame, step, brief, agent, W2) and on a note without "Type D", "Type R" or "Type H" (or "Not a claim about the past"); model: `code/ch04/xref_check.py`. Ledger ids like `4:L-V4-12` may stay. Ordinary words of the period ("agent", "step", "part", "brief", "frame") inside a quotation from a source, or in their plain historical sense, are not working names: the check must skip quoted text, and no quotation may be moved out of the body to satisfy it. Also append the episode agents' reports, in short form, to `chNN/AGENT-REPORTS.md` if the main session gave them to you.

## Stage W4: figures, links, HTML

Copy and adapt from `code/ch03/`: `figures.py`, `add_figures.py`, `add_links.py`, `break_wide.py`, `build_html.py`, `render_check.py`. Write `chNN/FIGURES.md`, `chNN/fig/`. Use every image of `chNN/img/` once, with the manifest caveat in the caption. Run in this order: add_links, add_figures, break_wide, build_html, render_check (start `python -m http.server 88NN` from ROOT in the background; stop only the PID you started). render_check must print PASS (0 wide, 0 MathJax errors, 0 bad images). These scripts may change `chapterNN.md` only by inserting links and figures.

## Stage V: verification (two separate agents, sonnet or haiku; only on the complete chapter)

- V-A: `chNN/REVIEW-A.md`, axis P and the numbers, form of `ch03/REVIEW-A.md`.
- V-B: `chNN/REVIEW-B.md`, axes E, T, L, W, O, form of `ch03/REVIEW-B.md`.
Each reviewer writes only its review file, works alone, reruns the scripts that write nothing, recomputes the key numbers, and lists blocking defects with line and the fix.

## Stage R: one repair pass

Model: `ch03/FIXES.md`. Fix every blocking defect in `chNN/chapterNN.md`; apply non-blocking items where cheap and list the rest with reasons in `chNN/FIXES.md`. Rerun all `code/chNN` check scripts, then add_links, add_figures, break_wide, build_html, render_check. All PASS. No second review.

## Main session, after each stage

Commit (`git add` the chapter's files, `PIPELINE.md`, shared files) and push to `origin main`. After stage R: update the "Next task" of `HANDOFF.md` with one paragraph for chapter N.
