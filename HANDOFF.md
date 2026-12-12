# HANDOFF — resume point for the history book

**Read this file first in each new session.** The standing rules are in `~/.claude/CLAUDE.md` (loaded automatically).
This file gives the current state and the next step. It does not repeat the evidence: open `EVIDENCE.md` for that.

## The book in three sentences

- One book on heat, steam and atoms, from 1660 to 1911 (first main result: Boyle 1662). No title yet.
- The story thread is the relations between the people: joint work, teaching, patronage, quarrels. A citation is never shown as a relation.
- **Since 2026-12-09 the book has two threads that must be woven together:** a documented historical epic of the people, and a rigorous post-graduate textbook with every step of every proof. It is not a plain-language history. See "What is decided and what is not".
- It ends at Planck 1900 and the Solvay conference 1911. That is where the user's other project starts (chapter C01 of `~\Downloads\einstein_sean_carroll`, a quantum physics textbook).

## Rules the user set for this book

1. Fields in one book must be joined by real cross-overs. Each cross-over needs evidence.
2. The people must cross paths (collaboration, rivalry). Citations alone are not sufficient. **Relaxed on 2026-12-09: not all people need to cross paths, but some must. See question 2 below.**
3. **One question or one step at a time.** The user said on 2026-12-09: "i am context poor with book writing". Explain each step in plain words before you ask for a decision. Do not send a list of decisions.
4. Evidence standard, taken from the Carroll project ("Similarity does not prove influence"): each relation needs one source and one short quote, with a label. The labels are: document of the time, later recollection, historian's argument.
5. **The episodes of a chapter must not read as disjointed.** The user wrote on 2026-12-09, when accepting the plan of chapter 17: "do not make the 8 episodes read like disjointed." The design for it (6 rules and 1 check; the main agent's interpretation) is `CH17-PLAN.md` section 10. Apply it to each chapter.

## Current state (see "Next task" for chapter 17, ninth session; the list below is from the seventh session)

- Folder `~\Downloads\my_history_book` holds 10 working files and the folder `code/ch17/step6-checks/` (verified by listing at the end of the seventh session). It is a git repository with a private GitHub copy (see "Storage").
  - `heat-atoms-network.html` — the relationship map. Its script holds two arrays: `N` (54 map points for 55 people, with period, field and contribution) and `E` (60 relations, with type, one-sentence text and evidence label). This is the structured list of people and relations.
  - `EVIDENCE.md` (1750 lines) — 11 research reports and my main replies of the first session, copied verbatim. **Part 1 is lines 18 to 460.** Part 2 (from line 461) is about other book topics. Part 3 (from line 1462) holds the prior-art reports of plan step 2. **Part 4 (from line 1753, about 3160 lines) holds the 8 step 5 reports.** **Part 5 (from line 5076; added in the seventh session) holds the 4 step 6 reports of chapter 17 (`## REPORT 5.1` to `5.4`) and the briefs of the step 6 agents. The file now has 9,772 lines and 1.6 MB.**
  - `BOOK-DESIGN.md` (582 lines) — Part 1 the plan (short form), Part 2 the rubric (written 2026-12-09, **accepted by the user on 2026-12-09**), Part 3 the design (written 2026-12-09 in the fourth session, from line 346; **accepted by the user on 2026-12-09**).
  - `BOOK-SPEC.md` (sixth session) — the governing specification: question, scope, level rule, order rule, the two contracts in short, the overlap with the other book, the sample chapter, size estimate. The user made no separate statement on it.
  - `CHAPTER-LIST.md` (sixth session) — 39 chapters in 6 parts, with the persons and levels at its end. **Accepted by the user on 2026-12-09 ("accept but subject to future changes").**
  - `check_chapters.py` (sixth session) — checks `CHAPTER-LIST.md` against the step 5 rows in `EVIDENCE.md`. Run `python check_chapters.py` after each change of the list. `--ids` prints the 338 result IDs.
  - `LEDGER.md` (seventh session; 81 KB) — the evidence ledger of the book (design 3.7). It holds the 63 ledger rows and the 19 tie events of chapter 17, copied by script from the step 6 reports, and the class decisions of the main agent.
  - `LIVES.md` (seventh session; 28 KB) — the life sheets (design 3.5) of Clausius, Rankine and Thomson, copied by script from the lives report.
  - `CH17-PLAN.md` (seventh session; 28 KB) — the plan of chapter 17: what step 6 changes in the chapter entry, the results taken from chapters 13 to 16, the 8 episodes, the proofs that step 8 must add, the differences between first printings and reprints, the not-found list, the timeline 1847 to 1852.
  - `code/ch17/step6-checks/` — 24 Python scripts of the step 6 agents (algebra checks with SymPy, number checks, download and crop helpers). They read files of a scratch folder that can be gone; the checks of the numbers are the part to keep for step 8.
  - `HANDOFF.md` — this file.
- The map is published as a private artifact: (private link removed) (slug `b56f6037-697c-4bae-8a7d-ffc2a3d2224c`, version `1796845899-f961`). To republish, use `publish_files` with that slug and that base version.
- No book text exists. The specification and the chapter list exist (step 7, sixth session); the user accepted the chapter list on 2026-12-09, subject to future changes. For chapter 17 only, the episode plan, the ledger rows and three life sheets exist (step 6, seventh session); the user did not review them. The rubric is in `BOOK-DESIGN.md` Part 2 (accepted by the user on 2026-12-09). The design is in `BOOK-DESIGN.md` Part 3 (accepted by the user on 2026-12-09).
- Plan steps 1 and 2 are done. Their results are in this file and in `EVIDENCE.md` Part 3. Plan step 3 is done: the user wrote "accept" on 2026-12-09. Plan step 4 is done: the user wrote "accept" on 2026-12-09. Plan step 5 is done (fifth session, 2026-12-09). Plan step 7 is done (sixth session, 2026-12-09): the user wrote "accept but subject to future changes".
- Storage (since 2026-12-09, eighth session; user's choice): the folder is a git repository, branch `main`, with a private GitHub copy at the private repository on GitHub. `.gitignore` leaves out `.ignore/` (the user's terminal copies). Commit and push at the end of each session; check with `git status` and `git log origin/main -1`.
- The folder also holds `.ignore/cc1_book.txt`, `cc2_book.txt`, `cc3_book.txt`: terminal copies of earlier sessions, saved by the user. Do not load them into context.

## What is decided and what is not

Decided by the user:
- The story is heat, steam and atoms. The user asked for the people list and the map for it.
- **Depth, evidence, lives (decided 2026-12-09, second session).** The user rejected my recommendation of a plain-language history. The user's statement, verbatim:
  > "I intend this book is both an epic and a science text: a historical epic documenting the struggle, rivalry, friendship, ups and downs for the scientist and engineers and an in-depth advanced post-graduate rigorous textbook in the science involved. the textbook sections should be theoretical and mathematical with every step of every proof worked out. there wont be any qualitative, handwaving description of the science  involved. original papers published by the mentioned scientists should be cited. If in any doubt , refer to ~\Downloads\einstein_sean_carroll for reference and exceed its quality."
- My reading of that statement (told to the user, not objected to yet):
  - Old decision 1 (depth): full derivations, every step. Stricter than the Carroll choice: no qualitative science text.
  - Old decision 3 (evidence rule): yes. The original-publication and historical contracts of the Carroll `book-spec.md` apply.
  - Old decision 4 (lives, document images): yes. Carroll `book-spec.md` section "Lives and documentary images" applies.
  - Experimental results are not proofs. They get the measurement model, the inference and the uncertainty, with the label "measured finding" (Carroll `book-spec.md`, "Mathematical contract"). A regularity that had no derivation before 1911 (periodic law, valence) stays as data. No proof is invented.
- Do not argue again for a plain-language book.

- **Design task (given 2026-12-09, second session).** The user's statement, verbatim:
  > "your responsibility is to design this book which likely is the first book of its kind in human history. weave the epic and the hard science threads so that they interwine effortlessly. come up with a plan first. design a rubric on how to judge such books. the rubric should be made of a smallest set of orthogonal axes/features, and how to score along each axes. then design this book along these axes. AMIAQ"
  - AMIAQ means: ask the questions about decisions first, then work. **It does not set aside rule 3.** I asked two questions in one reply and the user corrected me on 2026-12-09: "one question/step at a time". Ask question 1, wait, then ask question 2.
  - The design is the agent's responsibility. Decide design points yourself, state them, and let the user correct them. Ask only what the user alone can decide.
  - "First book of its kind" is the user's estimate. It is not checked. The plan has a prior-art step to check it.

Design defaults I told the user on 2026-12-09 (mine, the user can change them):
- **Scope levels: three, as in the Carroll book** (core, supporting, brief). The test for "core" is that a published quantitative argument or measurement exists to reconstruct. The map's field letter is not the test. Draft split, from general knowledge, not checked in sources:
  - **Superseded by step 7 (see "Plan step 7 result"): 37 core map points; Papin is core.** Core, 32 map points (draft before step 7): Boyle, Black, Watt, Lavoisier, Laplace, Rumford, Cavendish, Dalton, Gay-Lussac, Avogadro, Dulong & Petit, Regnault, Mayer, Joule, Rankine, Thomson, Clausius, Carnot, Clapeyron, Cannizzaro, Mendeleev, Ramsay, Rayleigh, Loschmidt, Boltzmann, Maxwell, Gibbs, Arrhenius, van 't Hoff, Nernst, Einstein, Planck.
  - Supporting, 17 (draft before step 7; now 16, Papin is core): Huygens, Papin, Savery, Newcomen, Priestley, Berthollet, Davy, Trevithick, Berzelius, Liebig, Clément, Newlands, L. Meyer, Kekulé, Couper, Ostwald, Haber.
  - Brief, 5: Hornblower, Giddy, Wöhler, Lecoq, Winkler.
- One book across all five periods (the user wrote "this book"). No cap on length, as in Carroll `book-spec.md` line 21.
- Each result with a gap in its original proof gets two layers: the original argument with the gap named, and a modern proof with explicit assumptions (Carroll `book-spec.md` line 17).
- The plan, the rubric and the design go into one file, `BOOK-DESIGN.md`, in this folder.

Questions (both answered):
1. **Reader's start level. ANSWERED 2026-12-09.** The user's answer, verbatim: "A but we should NOT assume absolute zero knowledge. we can assume readers being aware of say laws of thermodynamics, vaguely." Choice A was: PhD-level mathematics and classical mechanics; the book builds thermodynamics, statistical mechanics and chemistry in the order of discovery. My reading of the added condition (told to the user): the reader has heard of the main results and their names, so the book does not introduce them as unknown ideas. No proof relies on that prior awareness: each result is still stated exactly and proved in full.
2. **Conflict between rule 2 and complete proofs. ANSWERED 2026-12-09.** The user's answer, verbatim: "Ok. Not all people in the book need to cross paths.  But some of them should else the story is not interesting." **This relaxes rule 2.** My reading (told to the user): the proof chain is always complete. A person whose result the book proves can be a character without a documented tie; the book then says "no tie found" and invents none. The story must still have enough documented ties to carry it: the 60 map relations are that base. Rule 4 is unchanged: each relation the book claims needs one source and one quote.
   - The user added on 2026-12-09, verbatim: "I just don't want them to be related by citations". Meaning: a citation is never shown as a relation between two people. A relation in the story is a personal tie with a document. A person with no personal tie can be in the book; the book states that plainly.

## Next task

**Sixteenth session (2026-12-11/12): user decisions: (1) "yes, correct chapter 1": DONE, commit 3a63467 (chapter 1 §1.8 adds the letter of 25 May 1679, OC8 p. 172, start 1676 or earlier; chapter 2 line 291, `CHAPTER-LIST.md` chapters 1 and 2, map file aligned; the published map artifact NOT republished). (2) "approved chapter02.html". (3) "keep symbol_scan.py". (4) Not answered and now decided by the main agent under the user's "you dont need to stop and ask me questions": image licences (b) keep the nine PD-by-age items with their notices in the captions; B-N22 (c) stays as written. (5) Goal: "complete Chapter 3 using all completed chapters as the bar ... work till chapter 3 is done and spin up a separate agent to review." No questions to the user until chapter 3 is done. Step 6 for chapter 3 DONE (commit 1b7556d): 4 reports in `EVIDENCE.md` PART 8 (REPORT 8.1 Black from line 15559, 8.2 thermo 16733, 8.3 Bernoulli/Cavendish/Hales 17565, 8.4 lives 18292); `LEDGER.md` from line 2832 (cite `3:L-B3-1`); `LIVES.md` from line 599; scripts `code/ch03/step6-checks/`. User rule (2026-12-11): subagents on sonnet or haiku where suitable (memory `prefer-sonnet-haiku.md`). DONE also (commit b8c158f): `CH03-PLAN.md` (10 episodes 3.1 to 3.10; 5 page-image checks agree), `CHAPTER-LIST.md` chapter 3 updated (check_chapters OK), `ch03/img/` 22 PD images + MANIFEST (11 PD items got HTTP 429: retry in the figures step; CC BY/BY-SA not used), `ch03/BRIEF.md`. Frame DONE (`ch03/CH03-FRAME.md`, 26,178 words; `code/ch03/units.py` PASS 300). Episodes DONE: `ch03/ep31.md` to `ep310.md` (93,008 words; all scripts PASS; reports in `ch03/AGENT-REPORTS.md`). RUNNING: assembly agent (sonnet) writes `ch03/chapter03.md`, `ch03/ASSEMBLY.md`, `code/ch03/assemble.py`, `xref_check.py`, `symbol_scan.py`, `problems.py`. If the session ended before it reported: check `ch03/ASSEMBLY.md` exists, else rerun. Next: figures + images (retry 11 PD items with HTTP 429) + links + HTML (copy `code/ch02/build_html.py`, `add_links.py`, `add_figures.py`, `break_wide.py`, `render_check.py`, `figures.py`), then review (separate agents, sonnet), one repair pass. Then: 5 episode agents (sonnet, 2 episodes each, files `ch03/ep31.md` to `ep310.md`), then assembly, figures/links/HTML (copy `code/ch02/` scripts), review, one repair; as chapter 2 (BRIEF, frame, images, episodes, assembly, figures/links/HTML, review, one repair).**

**Fifteenth session (2026-12-11/12): chapter 2 is WRITTEN, REVIEWED ONCE AND REPAIRED ONCE (goal "finish chapter 2"). START HERE: the user reads `ch02/chapter02.html` (serve ROOT with `python -m http.server`, open `/ch02/chapter02.html`) and gives comments or approval; and decides: (a) the chapter 1 correction: OC8 p. 172 on the image says Papin was with Boyle "plus de trois années" by 25 May 1679, so from 1676 or earlier; `CHAPTER-LIST.md` chapter 1 visitor-tie line and chapter 1 §1.8 say "1679 to 1681" and "the old 1676 to 1679 has no document" (not changed; chapter 2 line ~291 states the document); (b) image licences: six Phil. Trans. scans with a JSTOR non-commercial notice, three IA items with no rights field (Savery 1702, Desaguliers 1744, Bélidor 1739), all PD by age; (c) review B-N22: five tie events count the Royal Society as a body like a person; (d) keep or delete `code/ch02/symbol_scan.py` (added by the repair agent). Then chapter 3 (39 chapters in all, 6 parts; chapters 1 and 2 written). The question already put to the user at the end of the fifteenth session: "may I correct chapter 1 to say that Papin worked for Boyle from 1676 or earlier?" (unanswered). Session-transient: a local `python -m http.server 8800` served the chapter; it does not survive; restart it to view. Agent note: helper agents that a background agent spawns send their idle reports to the main session, not to their parent; relay them with SendMessage or the parent waits forever.** Files in `ch02/`: `chapter02.md` (99,278 words with notes; 257 notes; the book text; NEVER rerun `code/ch02/assemble.py --force`: it rebuilds from the drafts and removes figures, links and all repairs), `chapter02.html` (36 figures: 7 drawn SVG + 29 blocks with all 64 images of `img/`, captions keep MANIFEST caveats, nothing from `img/doubt/`; 219 of 257 notes linked, 14 wrong hand page links repaired by scandata leaf rules), `BRIEF.md`, `CH02-FRAME.md`, drafts `ep21.md` to `ep210.md` (superseded), `AGENT-REPORTS.md`, `ASSEMBLY.md` (§12 links, §13 figures), `REVIEW-A.md` (opus: P FAIL 3, 11 blocking), `REVIEW-B.md` (sonnet: E3 T3 L3 W4 O3, FAIL, 6 blocking), `FIXES.md` (17 of 17 blocking fixed; about 32 of 49 non-blocking applied, the rest listed with reasons). Checks run by the main agent after the repair: every `code/ch02` script prints PASS (units 185, ep2k_* , problems, xref_check, symbol_scan, add_links no change); render_check PASS per the repair agent (0 MathJax errors; render_check now detects `data-mjx-error`; it had printed PASS with 4 errors before). Corrections found and recorded: Amontons p. 121 prints "¾ de lieuë" (not ¼): 14 400 pieds, ratio 6.4, fits "environ la sixième partie"; correction lines appended under the rows in `EVIDENCE.md` (8) and `LEDGER.md` (2), no row rewritten. Desaguliers p. 534 prints 1/15. Papin 1707 archive item is the 1914 reprint. Hales–Fitz-Gerald tie (D, 2:L-T16) now in `CH02-PLAN.md` §4. Open: `code/ch01/render_check.py` likely has the same MathJax-detection fault (chapter 1 "0 MathJax errors" may be unproven); episode scripts test the drafts' numbers, not the chapter text; equation numbers frame-fixed, 55 out of order (N5); no second review after the repair (user rule).

**Fourteenth session, later: the user set the goal "finish chapter 2" (read as acceptance of the 10 episodes). Step 8 for chapter 2 STARTED: `ch02/BRIEF.md` written; background agents: frame (opus, writes `ch02/CH02-FRAME.md`, `code/ch02/units.py`) and images (sonnet, `ch02/img/` + MANIFEST). Next: 5 episode agents (2 episodes each), assembly (`ch02/chapter02.md`), figures + links + HTML (copy `code/ch01/build_html.py`, `add_links.py`, `add_figures.py`, `break_wide.py`, `render_check.py`), reviews A (opus, proofs) and B (sonnet, history), one repair pass.**

**Fourteenth session (2026-12-11): step 6 for chapter 2 is DONE. `CH02-PLAN.md` is written (10 episodes, section 10 joins, not-found list, timeline). START HERE: the user answers ONE question: accept the 10 episodes of `CH02-PLAN.md`? If yes: step 8 for chapter 2, first the frame (adapt `ch01/BRIEF.md` to `ch02/BRIEF.md`; one Opus agent writes `ch02/CH02-FRAME.md`), then episodes, assembly, figures and images, one review, one repair pass.** Done this session: (1) 5 items compared on 6 page images: 4 agree; 1 differs: Desaguliers 1744 p. 534 prints "about 1/15 of the Atmosphere", REPORT 7.2 wrote "1/14" (no ledger row carries it). (2) `code/ch02/ch02_copy_step6.py` copied 184 ledger rows and the tie events into `LEDGER.md` and the life sheets into `LIVES.md` (row ids repeat prefixes of other chapters: cite as `2:L-P1`). (3) `CHAPTER-LIST.md` chapter 2: inputs, visitor tie and sources lines changed; `python check_chapters.py` shows no error. Main-agent decisions (in `CH02-PLAN.md` section 4; the user can change them): Desaguliers–Newcomen 1726 is a tie (joint work, D); Desaguliers–Savery 1744 is a tie with label R (quote the printed words); Papin–Savery is two judgements, no tie; the old line "No documented tie joins Savery or Newcomen to a scientist" is replaced. The Newcomen "measured finding" is relabelled: only Beighton's steam experiment and Bélidor's observed Fresnes items stay measured findings. **Correction owed to chapter 1 (approved), not made:** Papin to Huygens, 25 May 1679 (OC8 pp. 172 to 173, OCR only): "plus de trois annees" with Boyle. Open the image first; if confirmed, the chapter 1 line "the old '1676 to 1679' has no document" is wrong as worded; tell the user before any change.

**Chapter 1 is APPROVED by the user (2026-12-11, thirteenth session): "approve chapter 1. keep cork-1630.jpg. proceed to next chapter".** The user keeps `cork-1630.jpg` (credit line stays). Next: chapter 2, step 6 (sources), then `CH02-PLAN.md` for the user's acceptance. **Step 6 for chapter 2: the 4 reports are COMPLETE and copied into `EVIDENCE.md` PART 7 (REPORT 7.1 Papin/Huygens, 7.2 engines, 7.3 tests, 7.4 lives with annexes A to C; briefs at the end; all 10 files checked contained by script). START HERE (next session): (1) compare about 4 items with the page image yourself: one Papin 1690 number (Acta 1690 p. 412 "triplicata" with 2000 to 8000; scan `s1id13206560`), one engine number (Beighton's steam volume in Desaguliers 1744 pp. 533 to 534: printed 13,338 against 2,669 on the printed data; `courseofexperime00john_0`), Papin 1688 p. 501 (Huygens, Colbert), Gerland 1881 on the Münden boat ("Sage"); (2) write `CH02-PLAN.md` like `CH01-PLAN.md` (episodes, section 10 joins, not-found list, timeline); (3) update `CHAPTER-LIST.md` chapter 2 and run `python check_chapters.py`; (4) ask the user ONE question: accept the episodes? Main findings to carry: Papin 1688 exists (Acta Sept. 1688 pp. 497 to 501); Papin 1681 gives pressures as multiples of the air ("eight times"); Huygens 1693 prints 1800 livres on 1 pied, no Papin, no "40 chevaux"; Papin 1690 p. 412 "triplicata" but numbers follow the square ratio (1695 reprint: "duplicata"); `nouvellemaniere00papigoog` is a 1914 reprint, NOT 1707 (label every Papin 1707 item as reprint); Barney 1719 numbers are handwriting on the SMG copy, Triewald 1734 p. 4 prints the same; Beighton/Desaguliers steam figure 5 times too large on its own data; Bélidor 9165 should be 9462; Barney and Beighton images CC BY-NC-SA only (not usable under the PD rule); only portrait of Papin with an inscription: Engelhard, Marburg, 1689; no Newcomen portrait known. Main-agent decision still open: the plan line "No documented tie joins Savery or Newcomen to a scientist" (the lives report calls it false: Desaguliers 1726 PT 34 p. 82 names Newcomen; Desaguliers 1744 p. 466 says he knew Savery; Savery FRS 1706 and his 1709 letter to Harris are REC only). By the book rule a naming in print is judgement in print, not a tie; "knew Savery" needs its quote checked. Earlier note:** **Step 6 for chapter 2 STARTED 2026-12-11:** briefs in `.ignore/step6/ch02/` (BRIEF-common, BRIEF-paper, TASK-papin, TASK-engines, TASK-tests, TASK-lives; not in git until copied into `EVIDENCE.md` Part 7). Four background agents: s6-papin (opus; Papin 1681/1688/1690/1695/1707, Huygens 1673/1693), s6-engines (opus; Savery, Newcomen, Beighton, Barney, Switzer, Triewald, Bélidor, Desaguliers: the measured finding), s6-tests (opus; Amontons 1699, Blake, Fitz-Gerald, Smeaton), s6-lives (sonnet). Reports go to `.ignore/step6/ch02/ch02-*.md`. Each step 5 result ID of chapter 2 is in exactly one task. After the reports: copy reports and briefs into `EVIDENCE.md` by script; compare about 4 items with the page image (one Papin 1690 number, one engine number); write `CH02-PLAN.md`; update `CHAPTER-LIST.md`, run `python check_chapters.py`; then ask the user to accept the episodes (stop point).

**Twelfth session (2026-12-11): chapter 1 is WRITTEN, REVIEWED ONCE AND REPAIRED ONCE (user: "please complete Chapter 1"). START HERE: the user reads `ch01/chapter01.html` (serve ROOT with `python -m http.server`, open `/ch01/chapter01.html`) and gives comments or approval; then start the next chapter (recommendation: chapter 2, time order).** Files: `ch01/chapter01.md` (73,037 words with notes; 207 notes; the book text; NEVER rerun `code/ch01/assemble.py --force`, it overwrites the edits), `chapter01.html` (24 figures incl. 35 public-domain images, `ch01/img/MANIFEST.md`; 180+ notes linked to scans), `CH01-FRAME.md`, drafts `ep11.md` to `ep18.md` (superseded), `AGENT-REPORTS.md` (every agent's report), `ASSEMBLY.md`, `REVIEW-A.md` (opus, proofs/numbers: FAIL 3/4, 4 blocking), `REVIEW-B.md` (sonnet, history: E 4 PASS, T PASS, L 2, W 3, O 3 FAIL, 5 blocking), `FIXES.md` (all 9 blocking repaired; items left listed there). Checks (run 2026-12-11 by the main agent): all scripts in `code/ch01/` print PASS (units, ep1k_*, problems, symbol_scan, figures 65 checks); render_check PASS (0 wide equations, 0 MathJax errors, 0 bad images). Not done, by the user's rule: no second review after the repair, axis scores after repair not measured. Open: joins 1.6→1.7 and 1.7→1.8 stay "two dates only" (searched, `FIXES.md`); 1.5→1.6 now rests on Birch minutes; new 1680-1703 events not in the timeline figure; episode scripts test the drafts, not chapter01.md; equation numbers out of order inside some episodes (frame-fixed). Corrections found in step 8 and made in the record: frame bound factor |1 − V0/V| (not V0/V); Boyle 1673 is 10 gains, 1 loss; Papin used his own pump (LEDGER L-V16 corrected). User decision open: `cork-1630.jpg` is PD by age but Commons carries a CC BY 4.0 credit tag (credit printed). Map artifact republished with Papin 1679 to 1681 (version `1796986246-4bb0`).

**Eleventh session (2026-12-10): step 6 for chapter 1 is DONE, and the user ACCEPTED the 8 episodes of `CH01-PLAN.md` ("Ok", 2026-12-10). START HERE: step 8 for chapter 1, first the frame: adapt `ch17/BRIEF.md` to `ch01/BRIEF.md`, then one Opus agent writes `ch01/CH01-FRAME.md` (as chapter 17, item 2 of "How chapter 17 was made"). Then episodes, assembly, figures and images, one review, one repair pass.** The Papin dates are corrected to 1679 to 1681 in `CHAPTER-LIST.md` and in the local map file (type D); the published map artifact is NOT republished yet. Three agents (opus, opus, sonnet) wrote 3 COMPLETE reports, now in `EVIDENCE.md` Part 6 (REPORT 6.1 to 6.3, with the briefs). `LEDGER.md` has 60 new rows (L-B, L-P, L-V) and 11 tie events; `LIVES.md` has the sheets of Boyle and Hooke and 5 short lives (copied by `code/ch01/ch01_copy_step6.py`). Agent scripts: `code/ch01/step6-checks/`. The main agent compared 4 items on page images: 4 of 4 agree. Main findings: Boyle states no law (a "Hypothesis", credited to Towneley); three arithmetic faults in his condensation table; "Mr. G." is not named Greatorex in print; the Papin window "1676 to 1679" is not confirmed (documents: 1679 to 1681; the map and `CHAPTER-LIST.md` must change); main-agent decision: Boyle and Linus is a tie (dispute in print in two directions).

**Chapter 17 is APPROVED by the user (2026-12-10, tenth session): "I approv chapter 17."** START HERE: start the next chapter (recommendation: chapter 1). The user's three new rules of the same day, verbatim:
1. "Length - 4x the planned 12,000-20,000 words is no problem. Do not limit yourself by number of words. each chapter can be as long as needed." (This replaces the size of `BOOK-SPEC.md`.)
2. "Images: the more the better. include pictures of the scientists' families, of conferences, of institutions they worked for or their childhood homes etc." (Public-domain only, sources in an `img/MANIFEST.md` per chapter, as in chapter 17.)
3. "Review: can be on a chapter by chapter or multiple chapter basis or even at a broader scope or coarser granularity." (Reviewers stay on Claude models.)

**Chapter 17 is written, reviewed and repaired (ninth session, 2026-12-09 to 2026-12-10). The user reads it next: `ch17/chapter17.html` (open in a browser; MathJax from `vendor/`). The user said on 2026-12-10: "please finish chapter 17 and we will move on to other chapters". START HERE: ask the user for comments on chapter 17, then start the next chapter. Recommendation of the main agent: chapter 1 (time order; chapter 17 depends on 1, 4, 9, 11, 13 to 16). For each chapter: step 6 (sources), then frame, episodes, assembly, then ONE review and ONE repair pass.**

**Tenth session (2026-12-10): the user's three requests on chapter 17 are done.** (1) Layout: 31 display equations were wider than the text column (832 px); each is now broken into lines (`code/ch17/break_wide.py`, layout only, no symbol or number changed). `code/ch17/render_check.py` renders the page in headless Chrome (needs a local http server on the root, e.g. `python -m http.server 8791`) and prints PASS: 0 wide equations, 0 MathJax errors, 19 images loaded. (2) Links: `code/ch17/add_links.py` links the source titles in the notes to archive.org scans (page link `/page/N` when the page is in the scan; tested on Annalen 79 p. 369), a DOI or a PDF; 286 of 308 notes have a link, the other 22 cite only project files or sources with no recorded scan. Each identifier is from the record or from the archive.org search API, checked with the metadata API. (3) Figures: 11 figures (Fig. 17.1 to 17.11), inserted by `code/ch17/add_figures.py` (numbers by order of appearance). 5 are drawn by `code/ch17/figures.py` from numbers printed in the chapter (timeline, cycle a-b-c-d, Carnot against Clausius, values of J, h of saturated steam); 6 are galleries of 14 public-domain images (portraits, places, three first pages) with sources in `ch17/img/MANIFEST.md`. Open items from the manifest: four portraits rest on one Commons or library caption only (Clausius, Joule, Clapeyron, Thomson); the place views are from 1829, 1845 and about 1870, not 1850. No review was run for these changes (user's rule: one review per chapter).

New rules of the user (2026-12-10, also in memory `review-at-chapter-end.md`):
- "do review only upon the completion of a chapter. do not do review for every step."
- "use Claude models (Opus, Sonnet, Haiku) for review. Do not use Fable unless told to do so. Do not use Codex unless told to do so." This replaces gate 7 (Codex).

**How chapter 17 was made (the method to repeat).** All files are in `ch17/` and `code/ch17/`.
1. `ch17/BRIEF.md`: the shared rules for all writer agents (notes with D/R/H, quotes, status labels, proof layers, scripts for each number). Reuse it for the next chapter with the file names changed.
2. Frame (one Opus agent): `ch17/CH17-FRAME.md`, with the chapter head, the notation, fixed equation blocks for each episode, the note id scheme `[^17k-n]` and the join table.
3. Episodes (6 Opus agents in parallel, each from the frame): `ch17/ep171.md` to `ep178.md`, with check scripts `code/ch17/ep17*.py`. These drafts are superseded by `chapter17.md`, and the `ep17*` scripts test the drafts, not the chapter.
4. Assembly (one Opus agent): `ch17/chapter17.md`, with the joins, duplicates removed, the notation table, the list "Not found" (59 items), 7 problems with solutions (`code/ch17/problems.py`).
5. Review 1 (Codex, before the new rule): `ch17/REVIEW-CODEX.md`, FAIL, P3 E3 W4 O3, with 18 blocking defects. All 18 were repaired (`ch17/FIXES.md`). Thomson's letter of 15 Oct 1850 was opened in its English first printing (Phil. Mag. ser. 3, vol. 37, No. 251, Nov. 1850, pp. 386 to 389). LEDGER E5 was updated.
6. Review 2 (Sonnet; Codex reached its usage limit): `ch17/REVIEW-2-PARTIAL.md`, `REVIEW-2A.md` (proofs: 15 of 18 repairs correct, 7 blocking defects), `REVIEW-2B.md` (E3, W4, O3; 10 blocking defects). The final repair pass accepted 37 items, rejected 1 and left 4 unchanged (`ch17/FIXES.md`, section "Final repair pass"). Joule's account of the 1847 meeting (R, Thompson p. 264) is now in the text next to Thomson's.
7. Agent reports: `ch17/AGENT-REPORTS.md`.

**State of chapter 17 at the end of the ninth session (checked by the main agent: the scripts were run).** `chapter17.md` has 79,623 words (wc, with mathematics and notes), 308 notes and 124 numbered equations. These checks print PASS: `fix_checks.py` (254 checks on the printed text), `xref_check.py`, `problems.py` (52), `units.py` (34), `symbol_scan.py`, `build_html.py`. **Not done:** no review after the final repair pass, by the user's rule. The axis scores after the repairs are not measured. The HTML file was not opened in a browser, so MathJax errors are not checked. Open items: leaf 496 ("December 1850") was not read again; the month of Thomson's second note is not in the record; `symbol_scan.py` does not check the letters that N2 declares for the whole chapter. The planned size (12,000 to 20,000 words) is exceeded by about 4 times: the proofs carry most of the length. The user decides if this is the wanted size. Read `CH17-PLAN.md` first, section 10 above all: it is the design that makes the 8 episodes one story. Explain in plain words.

Step 8 in short: write chapter 17 from the page maps in `EVIDENCE.md` Part 5 (REPORT 5.1 to 5.3; find a page with `grep -n "^p. 503" EVIDENCE.md`) and from `CH17-PLAN.md`, `LEDGER.md`, `LIVES.md`. Read the skills `stem-textbook`, `rigorous-explainer` and `science-editor` first. Section 5 of `CH17-PLAN.md` lists 8 proofs that the text must add and 4 numbers that have two values. Give the long reading to subagents on opus or sonnet; keep the main context small.

- "Subject to future changes" means: the list is the working plan, not a fixed contract. For each change, edit `CHAPTER-LIST.md`, run `python check_chapters.py`, and update the numbers in "Plan step 7 result" below.
- Open before step 8: the prose voice of the story thread (`BOOK-SPEC.md` section 10); the reviewer on a different model (gate 7); the backup (gate 8).

The working folder `.ignore/step5/` is deleted (18:37). Before the deletion, a script confirmed that each of the 8 report files is contained in `EVIDENCE.md` Part 4, word for word. The three shared brief files are at the end of `EVIDENCE.md` (heading `## BRIEFS of the step 5 agents`). All 8 agents had stopped.

**Gate 5 result (access test): PASS for public-domain sources, FAIL for modern editions in copyright.** 4 of 5 targets opened in full and were compared with the page scan. Route that works: `curl` on archive.org (`ID_djvu.txt` for the text, then `/download/ID/page/leafN_w1000.jpg` or `/page/nN_w1000.jpg` for the scan (`_w1300` gave two truncated images), then the Read tool on the image). Two agents disagree on `leafN` against `nN`: test the two forms on one known page of each item. WebFetch gets 403 on HathiTrust, Gallica, Wiley, Google Books. Gallica text mode and HathiTrust page text open with the Exa fetch tool only. The Read tool cannot open a PDF page here (`pdftoppm` is not installed); PyMuPDF renders a page to an image. OCR text is not safe to quote without the scan. Old letter books change and cut the letters (Knott 1911 against the manuscript). Details: `EVIDENCE.md` REPORT 4.1.

**Gate 6 result (early tie search): `a` goes from 17 to 24 of 32 by the old standard; 7 of 32 have quotes.** Details in "Plan step 5 result".


Step 5 in short: for each of the 32 core map points, list the original papers (title in the original language, journal, volume, pages, year) and the results that the book must derive. Give the web research to background agents and copy each report into `EVIDENCE.md` when its notice arrives. Step 5 also gives: the three-field label of each person, the start year (1662 or about 1690), the candidates for the hole 1712 to 1760, and persons who are not on the map.

The user asked on 2026-12-09: "now write the book ? any other gating items". The agent answered: not yet. The gates before the first chapter text, as told to the user:

1. Step 5, the inventory, for the whole book. **DONE.**
2. Step 7, the book specification and the chapter list. **DONE; accepted 2026-12-09, subject to future changes.**
3. **DONE 2026-12-09 (seventh session).** Step 6 for the sample chapter only: open its sources in full. The evidence gate of `BOOK-DESIGN.md` 3.7 permits no claim without a source and no tie without a quote.
4. Step 8, the sample chapter, and the user's approval.

Gates that the plan did not name (the agent found them on 2026-12-09):

5. **DONE, see "Next task" (pass for public-domain sources, fail for editions in copyright).** **Source access test.** Two search tools failed in the second session (archive.org search-inside, Google Books API). It is not known if the agent can open the original papers and letters in full. Test it in step 5 with 3 sources. If it fails, E4 and T fail.
6. **DONE, see "Plan step 5 result" (`a` = 24 of 32 by map text, 7 of 32 with quotes).** **Early tie search** for the 10 core persons with no tie event (`BOOK-DESIGN.md` 3.8). `a` is 0.53 against a limit of 0.5. Run it with step 5, not after it.
7. **Reviewer: Claude models only (user, 2026-12-10); Codex only if the user says so. Old note:** Codex CLI works (tested 2026-12-09, eighth session; usage limit reached 2026-12-10, open again 16 Dec 2026). codex-cli 0.160.1, logged in with ChatGPT, not on PATH: call `& "$env:APPDATA\npm\codex.cmd" exec --skip-git-repo-check -s read-only "<prompt>"` in PowerShell. A one-word test took more than 180 s but returned "OK", exit code 0. Run it in the background. Prose voice: decided, see `BOOK-SPEC.md` section 10. Backup (gate 8): DONE, local git plus a private GitHub copy (see "Storage").
8. **Backup. DONE (eighth session):** local git plus a private GitHub copy (see "Storage").
9. **Size and cost.** The Carroll project has 649,406 words in 75 chapters. This book also has 32 full lives. The user decides on the full run after the sample chapter.

**Plan order: ANSWERED 2026-12-09, the user chose A.** Order A: steps 5 and 7 for the whole book; then step 6 and the text one chapter at a time, with the sample chapter first. (Order B was the plan as written: step 6 for the whole book before step 7.)

The plan told to the user on 2026-12-09:
1. **DONE.** Read the benchmark: Carroll `spec/verification-protocol.md`, `spec/house-style.md`, and the accepted Chapter 1 (find it with a targeted Glob, not a recursive listing). Output: the list of properties that the Carroll standard measures.
2. **DONE.** Prior-art check: find 6 to 10 existing books that join history and hard science on heat and atoms. Candidates from recollection, not checked: Truesdell, "The Tragicomical History of Thermodynamics 1822–1854"; Brush, "The Kind of Motion We Call Heat"; Cardwell, "From Watt to Clausius"; Kuhn, "Black-Body Theory and the Quantum Discontinuity"; Pais, "Subtle is the Lord". Purpose: test the "first of its kind" estimate, and get calibration points for the rubric.
3. **DONE, accepted by the user 2026-12-09.** Design the rubric. Inputs: the nine Carroll properties and the three unmeasured ones (step 1 result), and the calibration points (step 2 result). Write it into `BOOK-DESIGN.md`. Each axis gets: a definition, the thing to count in a sample, a scale of 0 to 4 with a description for each score, and the scoring procedure. Orthogonality test: for each pair of axes A and B, name one book that is high on A and low on B, and one that is low on A and high on B. If no such book can exist, merge the two axes. Minimality test: if an axis is removed, two different books must become equal on the rubric. Score the books of step 2 and Carroll Chapter 1 as a test. Scores of books that were not opened in full are estimates: label them "not checked". **Stop for the user's review.**
4. **DONE, accepted by the user 2026-12-09.** Design the book along the axes. For each axis: the target score and the mechanism that produces it (structure of the weave, levels of people, chapter template, evidence system, notation, verification). **Stop for the user's review.**
5. **DONE 2026-12-09 (result below; reports in `EVIDENCE.md` Part 4).** Make the contribution inventory: for each core person, the original papers and the results to derive. The map's `N` array is not this inventory (example: it lists Laplace for celestial mechanics, not for his heat work).
6. **DONE for chapter 17 on 2026-12-09 (seventh session; result below; not reviewed by the user).** After step 7, one chapter at a time (order A). Open the sources in full. Search the two gaps and the links between periods.
7. **DONE 2026-12-09 (sixth session); accepted by the user, subject to future changes.** The book specification and the chapter list: `BOOK-SPEC.md`, `CHAPTER-LIST.md`. Result below.
8. Write one sample chapter for the user's approval.
9. Write the rest.

If the user asks for something else, that takes precedence.

## Plan step 1 result: the Carroll benchmark (done 2026-12-09)

Read in full: `spec/book-spec.md`, `spec/verification-protocol.md`, `spec/house-style.md`, the head of `BOOK-STATE.yaml`. Measured by script: all files in `book/chapters`. Read as text from `chapters/ch01.html`: the lead, the start of section 1.3, the source notes. Not read: the `lives` pages, the other chapters.

State of the Carroll project (corrects the older line "one reviewed chapter"):
- `book/chapters` holds 75 HTML files: 649,406 words, 3,230 display equations, 169 figures (script count).
- `BOOK-STATE.yaml`: 64 chapters drafted, 56 reviewed, 1 completed (C01). `book/lives` holds 15 files.
- Chapter 1 (`ch01.html`): 5,399 words, 39 display equations, 303 inline formulas, 2 figures, 9 sections plus source notes.

The nine properties the Carroll standard measures:
1. Proof completeness: each step, each lemma, each domain condition. Nothing is left to an exercise or a citation.
2. Claim status: each claim has a label (definition, exact theorem, approximation, measured finding, historical claim, open problem).
3. Original against modern: the original argument is reconstructed, its gaps are named, the modern repair is labelled.
4. Source trail: original-language title, journal, volume, pages; which edition was inspected; quotes word for word.
5. Relation evidence: the type of tie, a dated document, competing accounts. No invented dialogue or motive.
6. Lives: a full-life portrait for each core person; document images with verified identity and reuse status.
7. Independent verification: a reviewer on a different model derives the result first, then compares. Proof, numbers, history and figures have separate statuses.
8. Numbers and figures: each printed number comes from saved, executed code; each figure comes from an equation or cited data.
9. Reader surface: dark HTML with MathJax, numbered equations, glossary, complete solutions.

What the Carroll standard does not measure (the places where this book can exceed it):
- **The weave.** In Chapter 1 the people are concentrated in section 1.1 (29 name mentions in 676 words; sections 1.2 to 1.6 have 3 to 5 each; rough script count over 11 surnames). The life portraits are separate linked pages in `book/lives`. The Carroll design links the story to the science. It does not weave them.
- **Story quality.** No rule measures whether the history reads as an epic (stakes, change over a life, conflict that the documents support).
- **Teaching order against time order.** The spec states the conflict but gives no measure.

## Plan step 6 result for chapter 17 (done 2026-12-09, seventh session; episode plan accepted by the user the same day)

The full text is `CH17-PLAN.md`, `LEDGER.md`, `LIVES.md` and `EVIDENCE.md` Part 5. Do not copy it here.

**How it was made.** Four agents on the session model (Fable) started at 19:40 and were stopped at 20:22 on the user's instruction ("do not use fable for subagents"). Four second agents (three on opus, the lives agent on sonnet) finished the same report files by 21:05. Each second agent compared 6 or 7 items of the first agent with the page image: 0 wrong readings in the 25 items; 13 other faults found and corrected outside these items (wrong page number, wrong class, a paraphrase in quotation marks, a missing paragraph, unchecked values). The main agent downloaded 10 page images itself (2 were the wrong page) and compared 8 quotes: 8 of 8 agree; 1 wrong item name in a ledger row corrected. This tests the copy of the words, not the claim built on them. The main agent read the summaries, the episode proposals and the input lists. It did not read the page maps. The reports and the briefs are in `EVIDENCE.md` Part 5, word for word (checked by script: all 10 files contained); the folder `.ignore/step6/` is deleted.

**Size.** Reports: Clausius 224 KB, Thomson 202 KB, Rankine 232 KB, lives 189 KB. Pages compared with the page image by the agents: Clausius 1850, 55 of 55; Clausius 1851, 11; Thomson 1851, 38 (pp. 261 to 298); Rankine, 76 page blocks in 6 papers. Ledger rows: 63. Tie events with a quote: 19 (14 in 1847 to 1852).

**Main findings (each is a claim of an agent unless "seen by the main agent").**
- Poggendorff reported Clausius's paper to the Berlin Academy on 18 February 1850; Clausius did not read it (seen). Number 4 of the Annalen closed 3 May 1850 (seen); number 3 closed 12 April. Thomson's "May" fits number 4. The day of issue is not found.
- Clausius 1850: the cold-to-warm sentence is a step (p. 503). "Hauptsatz" and "Energie" occur 0 times. C = A(a + t) needs a third assumption. The number 437 fits density 0,622, not the stated 0,6235 (435.5).
- Rankine 1850 (44 pages, first read in step 6): first law from the molecular model, no second-law axiom, no Clapeyron equation, Clausius and Thomson not named. No value of the negative specific heat is printed. The efficiency formula of 1851 is eq. (66.), p. 208; the maximum is asserted, not proved.
- Thomson 1851: no absolute temperature, no energy function. The 1882 reprint differs from the first printing in 4 places; 3 misprints are in the two printings. The footnote with Rankine's letter of 27 March 1851 is in the first printing, p. 280, §42 (seen).
- **Step 5 found no exchange of Clausius and Thomson before 1856; step 6 found one in 1851:** a dispute in print (four documents, two directions; Thomson's note of 10 May 1851 seen). Clausius and Holtzmann also (1851). Clausius and Rankine: no tie found for 1850 to 1851.
- Holtzmann 1845 and Clausius 1851 are now opened (step 5 had no scan).
- Lives: the four marks of Clausius, Rankine and Thomson are filled by the report of the lives agent. Judgement of the main agent: "stakes" is weak for each of the three (no document states a gain or loss from the papers of 1850 and 1851), and Thomson's "change" depends on a sentence of Proc. RSE 3, p. 50, whose start the report cuts. Not decided: the year of Clausius's doctorate; Rankine's employer in 1849 to 1851.
- `a` with the quote gate, by hand: 10 of 37 = 0.27 if Thomson and Joule are added to the 8 (they now have 2 or more tie events with a quote). Not computed by script.

**Decisions of the main agent (the user can change each one).** 8 episodes (`CH17-PLAN.md` section 3). The book quotes the first printing, not the reprint. Clausius and Thomson 1851 is a tie; Clausius and Rankine 1850 to 1851 is judgement in print in two directions, not a tie. Poggendorff is a brief person of chapter 17. `CHAPTER-LIST.md`: the lines `persons`, `depends on` (now 1, 4, 9, 11, 13, 14, 15, 16), `visitor tie` and `sources` of chapter 17 are changed; `python check_chapters.py` gives the same numbers as before (338 rows, 39 chapters, no error).

**Weak points.** No reviewer on a different model. The main agent compared quotes on 8 of about 180 pages. Not opened: the first printing of Thomson's letter to Joule of 15 October 1850 (Phil. Mag. ser. 3, vol. 37, p. 387); the full sentence of Proc. RSE 3, p. 50. Two algebra steps of Clausius are checked with numbers only. The late life of Thomson is from OCR. Section 2 of the plan (results from chapters 13 to 16) is not checked at a source. The lives agent ran on sonnet.

## Plan step 7 result: the specification and the chapter list (written and accepted by the user on 2026-12-09, subject to future changes)

The full text is `BOOK-SPEC.md` and `CHAPTER-LIST.md`. Do not copy it here. The main agent made a digest of the 338 result rows by script and read it. It read the lists of persons, the Solvay section and the tie summaries of `EVIDENCE.md` Part 4. It opened no source. Each statement of science and history in the chapter list is a plan from the step 5 reports and from general knowledge.

**Decisions of the main agent (the user can change each one).**
- **39 chapters in 6 parts, in time order.** Order key: the date of the work of the first main result, with the type of the dating document and the date of the first print in the entry.
- **Level rule** (`BOOK-SPEC.md` section 5). The old test did not separate core from supporting: about 40 persons who are not core pass it. New rule: core = author of a main result of a chapter; a result that is an input, a parallel or a test of a main result gives the level "supporting". Applied to map and non-map persons in the same way. Result: **37 core map points (38 persons)**: the 32 stay; Papin, Helmholtz, van der Waals, Wien and Perrin enter. Each author of a joint main result is core; 3 co-authors stay supporting by a stated judgement (Meusnier, Travers, Lindemann). The script checks that each author of a main result is in the core table. 11 border cases stay supporting (list at the end of `CHAPTER-LIST.md`): Kirchhoff, D. Bernoulli, Krönig, L. Meyer, Smeaton, Poisson, Berzelius, Andrews, Stefan, Fahrenheit, Richmann. The choice of the main results is a judgement; a reviewer can dispute a border case.
- **Overlap with the other book:** its chapters 1, 2 and 3 (not only chapter 1; chapter 4 is after 1911, by its section titles). This book proves Planck 1900, Einstein 1905 and Einstein 1907 in full, in chapters 34, 36, 37, 38 (`BOOK-SPEC.md` section 8).
- **Sample chapter: chapter 17 "Two laws".** It does not test the four-item record of a measured finding. Alternatives: chapter 18 (has a measured finding, no cross-over) and chapter 3 (Black).
- **The hole 1712 to 1760** is closed inside chapters 2 and 3 (no separate chapter). Trevithick and the Cornish engines are the opening of chapter 13.
- The `book/` folder of the skill is not made yet. The prose voice is open.

**Numbers (script `check_chapters.py`, run at the end of the session; counts by hand are marked).**
- Result rows with an ID: 338. The agents counted 344: the 6 rows of report A section 4.2 have no ID. Publication rows found by the script: 264; the agents counted 270.
- Each of the 338 rows is in one chapter, except 1 row in the list "no chapter uses" (Boyle on cold, 1665). No row is in two chapters. No dependency points forward. No chapter has an earlier order key than the chapter before it.
- Largest interval between two dated items of the list: 8 years (limit 25). This counts items that are not opened (1717, 1719, 1727). With opened scans only, the step 5 value stays: 14 years.
- **`a`, two numbers, by hand.** Old standard (map text and step 5 events): 26 of 37 = 0.70 (before: 24 of 32 = 0.75). The 26 are the 24, Papin (2 events in the map text, type H) and Helmholtz (events with Mayer, Clausius and Planck in tie searches 1 and 2; counted from the headings, not from a full reading). With the gate "a tie needs a quote": 8 of 37 = 0.22 (before: 7 of 32 = 0.22). Van der Waals, Wien and Perrin have no tie event: no search was made.
- **`b` (the visitor rule), by script from the entries.** 32 of 39 chapters = 0.82 have a visitor tie in the map text or in step 5. 17 of 39 = 0.44 have one with a quote found in step 5. Chapters with none: 10, 11, 20, 21, 25, 35, 37. The `[quote]` marks were set by the main agent from the tie summaries; the quote status of the Cavendish events was not looked up.
- Cross-overs: 23 chapters name one. Each entry names a document; the documents were not opened for this purpose. Field "engine builder" is in chapters 2, 4, 6, 13, 14, 17, 19.
- Size: 470,000 to 780,000 words (planning estimate: 39 chapters of 12,000 to 20,000 words; no measurement).

**Weak points of the list.**
- Chapter 19 (the theory goes back to the engine) and chapter 16 (Thomson 1848 to 1849) have 2 inventory rows each. Chapter 19 keeps the field "engine builder" in the book after 1851; if step 6 finds no more results, it joins chapter 18.
- Not in the inventory: the Cornish engine reports (chapter 13), engine tests after 1850 (chapter 19), Joule's paper on the speed of gas particles (chapter 20), Poisson, Perrin's text, Kirchhoff's text.
- The source-status lines of chapters 29, 30, 31, 34 to 38 were compared with the page lists of report 4.2. The lines of the other chapters come from the legends of the reports and were not compared row by row.
- Correction to the fifth session: Thomson 1874 has an inventory row (`C:Thomson:R11`). One row is missing, not two.
- The level rule adds 5 full lives. The mean of the L marks (`m`) is not computed.

## Plan step 5 result: the contribution inventory (done 2026-12-09, fifth session)

The 8 agent reports are in `EVIDENCE.md` Part 4, word for word (search for `## REPORT 4.`; 3124 lines). Do not copy them here. The main agent read the summaries, the start-year part, the hole part, the lists of persons and the tie headings. It did not read the 270 publication rows one by one, and it verified no item in a source itself.

**Size (the agents' own counts).** Publication rows: A 90, B 49, C 57, D 34, E 40 = 270. Result rows: A 113, B 48, C 67, D 72, E 44 = 344. Group A includes 44 rows for the years 1660 to 1760.

**Quality of the labels.** In reports A, B, C, D and tie search 1, `[S]` means "read in the machine-read (OCR) text of an opened scan" unless the row says "page image". Report E uses `[S]` for "compared with the page image" and `[S-ocr]` for OCR only. Compared with the page image (state at 18:27): 4 items in the access test, 4 in B, 23 pages in C, 14 pages in D, 63 pages in E, 14 quotes in tie search 2. A compared 15 pages (17 rows; list in its section 4.6). Tie search 1 compared its 33 "seen" quotes with the page image (53 images; no quote was wrong; 6 page numbers and 1 address corrected). The comparisons found errors in the OCR: E changed 5 items (example: Smoluchowski 1906, p. 772, has √(27/64), the OCR has 27/64). A page number from OCR can be wrong by 1 page (report C). Label marks by exact string, not rows: A 189 `[S]`, 42 `[C]`, 96 `[R]`; D 109 `[S]`, 26 `[C]`, 119 `[R]`; E 61 `[S]`, 80 `[S-ocr]`, 68 `[C]`, 75 `[R]`. Read the legend at the head of each report before you rely on a label.

**Core test: all 32 core map points pass.** Three flags:
- Black passes with the magnesia paper of 1756 only. He printed nothing on latent heat or capacity for heat. First print found: an anonymous, unauthorised "Enquiry" of 1770. Full text: Lectures, 1803, posthumous, editor Robison.
- Watt (soft flag): his steam data, the 33,000 figure and the 1769 specification are in his notes to Robison's articles; first print 1818 (archive record only; the 1822 reprint was read).
- Cavendish passes with the papers of 1766 and 1784 (gases, water). His heat experiments were first printed in 1921.

**Field labels (the agents' proposals; three fields).**
- Engine builder: Watt; Rankine (with physicist of heat). No other core person.
- Chemist only: Cannizzaro, Ramsay, Arrhenius, van 't Hoff.
- Chemist and physicist of heat: Boyle, Black, Lavoisier, Cavendish, Dalton, Gay-Lussac, Avogadro, Dulong & Petit, Mendeleev, Loschmidt, Gibbs, Nernst.
- Physicist of heat only: Laplace, Rumford, Carnot, Clapeyron, Regnault, Mayer, Joule, Thomson, Clausius, Maxwell, Boltzmann, Rayleigh, Planck, Einstein.
- Consequence for axis S: the field "engine builders" has 2 core persons. It rests on supporting persons (Papin, Savery, Newcomen, Trevithick) and on persons not on the map (Smeaton, Beighton, Desaguliers, Bélidor).

**Start year (design decision of the main agent, 2026-12-09; the user can change it): 1662.** Facts from report A: the pressure–volume table is in Boyle's "Defence" of 1662 (seen); its absence from the 1660 edition is from an OCR search only; Boyle credits Towneley; Power and Towneley's experiments are dated 1661 and printed 1664; Hooke's table is printed 1665; Mariotte is 1679 (the usual date 1676 is not supported). 1690 is Papin's steam piston with numbers. Savery 1699 and 1702 print no measurement. Newcomen printed nothing; the first prints about his engine are engravings of 1717 and 1719 (records only) and books of 1729, 1734, 1739, 1744.

**The hole 1712 to 1760 can be closed with opened scans (design decision of the main agent: close it).** Opened: Brook Taylor 1723 (method of mixtures), Fahrenheit 1724 (boiling points, mercury thermometer), Boerhaave 1732, Daniel Bernoulli 1738 (Hydrodynamica, section 10, pp. 200–204: Boyle's law from moving particles), Bélidor 1739 (first printed engine performance with fuel: Fresnes), Martine 1740 (heating rates of mercury and water; Black cites him), Desaguliers 1744 (Newcomen's rule; Beighton's steam volume, which Watt later corrected by a factor of about 8), Richmann 1750 (mixture formula), Cullen 1756, Black 1756, Smeaton 1759 (definition of power). Largest interval between these: 14 years (1724 to 1738). The rubric's limit is 25 years. Not opened: Réaumur 1730, Celsius 1742, Krafft 1750, Hales 1727, Beighton 1717 and 1721.

**Persons not on the map whom the chain of results needs (levels not fixed; step 7 fixes them).** First candidates, each named by two or more reports or needed for a proof:
- Helmholtz (reports C, D, E and tie search 1; Nernst's two main results start from his work).
- Radiation before 1900: Kirchhoff 1860, Stefan 1879, Wien, Paschen, Lummer and Pringsheim, Rubens and Kurlbaum; Jeans.
- Theory of gases: Daniel Bernoulli, Herapath, Waterston, Krönig, van der Waals, O. E. Meyer, Kundt and Warburg, Zermelo, Poincaré, Burbury.
- Count of atoms after 1900: Perrin, Smoluchowski, Sutherland, Rutherford and Geiger, Millikan.
- Gas law and thermometry: Towneley and Power, Hooke, Mariotte, Amontons, Newton (cooling rule), Fahrenheit, Taylor, Martine, Richmann.
- Heat before 1800: Wilcke, Crawford, Irvine, Magellan, Delaroche and Bérard, Clément and Desormes (Clément is on the map), Robison (editor of Black and Watt), Southern.
- Engines: Beighton, Desaguliers, Bélidor, Smeaton.
- Equivalent of heat: Séguin, Colding, Holtzmann; James Thomson.
- Chemistry: Henry, Ampère, Charles (no publication found), Andrews, de Chancourtois, Odling.
- Tie partners only: Tait, Tyndall, Stokes, Lamé, Piria.
- Additions by the main agent: Rayleigh's oil-film paper (1890) and blue-sky paper (1899) serve question 2; report B left them out because the brief excluded his optics. Petit 1818 and Arago and Dulong 1830 serve question 1 (report B).

**Findings that contradict the usual statements (each is a claim of one agent; check it at the source before the book uses it).**
- `S = k log W` is printed in Planck 1901, not in Boltzmann 1877 (D; confirmed on the page image: Planck 1901, p. 556, "(3) S_N = k log W + const."). `k` is first printed on 14 Dec. 1900, p. 241 (E). The constant first appears as `b = 6.885e-27` on 18 May 1899 (E). The paper of 19 Oct. 1900 has the formula only.
- Loschmidt 1865 prints a diameter and no number per volume (D; English translation only). Thomson 1870 prints an upper limit; Maxwell 1873 prints 19e18 per cm³.
- The reversibility argument is in Thomson 1874 (Nature), two years before Loschmidt (D). Maxwell 1872 has "a being"; Thomson 1874 prints "demon" (D).
- van 't Hoff printed `d ln k/dT = A/T² + B` in 1884; Arrhenius 1889 gives the integrated form and cites him (E). Nernst 1889 has no `E°` (E).
- Gas expansion: Dalton read in Oct. 1801; Gay-Lussac read 31 Jan. 1802 and credits Charles; on p. 157 Charles is reported with a different expansion for the gases soluble in water; no publication by Charles found (B).
- Rayleigh 1900 has no constant; his constant of May 1905 is 8 times too large; he admits Jeans's correction in July 1905 (B).
- Entropy function by date of reading: Rankine 17 Jan. 1853 and 19 Jan. 1854, Thomson 1 May 1854, Clausius Dec. 1854, the name "Entropie" 1865. The order of printing in 1854 is open (C).
- Mayer 1842 prints 365 m with no calculation; the calculation (367 m) is in 1845 (C). The 1848 absolute scale is not the 1854 scale (C).
- Clausius 1850 gives the cold-to-warm statement as a step of an argument on p. 503, not as a stated law (access test).
- Rumford 1798 prints no work-to-heat ratio. Laplace 1816 states the sound theorem with no derivation and the ratio 1.5; the derivation and 1.3748 are in Mécanique céleste, book XII (A). The Lavoisier–Laplace memoir (read 18 June 1783, printed 1784) names Crawford and Kirwan; a footnote on p. 373, added after the reading, names Wilcke ("M. Vilke") and gives him the snow-melting idea first (page image). No "Black" was found, by OCR search only (A; the agent's first summary said "not Wilcke" and was wrong).
- **Each "name absent" or "table absent" statement in report A comes from an OCR search only and is not proved:** Boyle 1660 has no table; Mariotte does not name Boyle; no Black in the Lavoisier–Laplace memoir.

**Ties (gate 6).** Tie search 1: 36 events (33 quotes compared with the page image, 3 from a secondary page). New document: Thomson's diary, 14 Aug. 1850 (S. P. Thompson vol. 1, p. 222), a second document of the time for Maxwell–Thomson 1850. Tie search 2: 27 events (16 quotes at source, 14 of them compared with the page image; 8 from a secondary page; 3 with no quote).
- **Two numbers for `a`; give them together.** (1) By the old standard (map text for the 17 earlier persons, plus the new events): 7 of the 10 persons who had no tie event now have 2 or more events with a person on the map: Clausius, Maxwell, Planck, Rankine, Loschmidt, Mayer, Cavendish. `a` = 24 of 32 = 0.75 (before: 17 of 32 = 0.53). Score 4 needs 26. (2) By the gate of `BOOK-DESIGN.md` 3.7 (a tie needs a quote): **7 of 32 = 0.22**, because the 17 earlier persons have 0 quotes (0 of 60 map relations have a quote). Each of the 7 keeps 2 or more map-person events when the quotes from a secondary page are removed (count by the main agent from the event headings, not from a full reading). Quote standard of the 7: the quotes "seen" of all 7 are compared with the page image (tie search 1 at 18:35, tie search 2 at 18:20). Loschmidt: 2 of his 3 source-seen events are type R (Boltzmann's speeches of 1895).
- Not counted: Cannizzaro (Kekulé: one event with a quote from an English translation, one with no quote); Clapeyron (3 events, all with Lamé); Avogadro (5 events, all with persons not on the map: Plana, Faraday, Botto, Matteucci, de Saussure).
- Possible: 26 of 32 = 0.81 if Lamé and Piria enter the book as supporting persons and the Cannizzaro quotes are obtained. `b` is not counted again; it needs the chapter list.
- Weak points: Loschmidt's evidence is two speeches of Boltzmann of 1895; Maxwell–Gibbs (the cast) is type R only and its date disagrees with the letters of 1874–75; three print disputes are at the limit of the two-direction rule (Planck–Ostwald 1896, Clausius–Maxwell, Loschmidt–Boltzmann 1876–77).
- No tie found: Maxwell–Boltzmann; Planck–Clausius; Clapeyron–Carnot (school years 1816–1818 against 1812–1814); Cavendish–Watt in 1783–1784 (ties are from 1785); Mayer–Joule letter or meeting (print dispute 1848–1849 only); Cannizzaro–Mendeleev and Cannizzaro–Lothar Meyer (presence at Karlsruhe only); Cannizzaro–Avogadro; Avogadro–Ampère, Berzelius, Gay-Lussac, Dumas.
- The old search list of `BOOK-DESIGN.md` 3.8 is now answered for these pairs. Not searched: the 5 core persons with one tie event (Boyle, Laplace, Rumford, Dulong & Petit, Carnot).

**Check of two items between reports C and D (done by search of `inventory-D.md`).** Thomson 1874 (Nature 9, 441–444): report D opened it (OCR) and uses it in two attribution cases; it has no publication row in C or D. Joule's paper on the speed of gas particles (1848/1851): named by Clausius 1857; a note in C, no row in C or D. The two rows are missing from the inventory.

**Sources that the next step must open (largest gaps).**
- Vienna Sitzungsberichte: Boltzmann 1868, 1872 (H-theorem), 1877 (two papers); Loschmidt 1865, 1876; Stefan 1879. Zobodat and Phaidra have a robot check. Lead: report E gives an archive.org item for the Stefan volume (vol. 79); test archive.org for the other volumes.
- Nernst 1906 (catalogue record only); the text of Einstein 1907; Planck's dissertation; Verh. DPG vol. 1.
- Cannizzaro 1858 (Italian original); Mendeleev's sheet of 17 Feb. 1869 and his Russian papers.
- First printings of Mayer 1842 and 1845; Regnault 1842 and 1853.
- Wilcke 1772 and 1781; Celsius 1742; Amontons 1699; Papin 1688 and 1695; Huygens 1693; Watt's 1818 print.
- Modern letter editions in copyright are closed (Harman's Maxwell; Jungnickel and McCormmach's Cavendish; Cannizzaro; Avogadro 2016; the Einstein Papers site opened its start page only).

## Plan step 3 result: the rubric (written and accepted by the user on 2026-12-09)

The full text is `BOOK-DESIGN.md` Part 2. Do not copy it here. Summary:

- Seven axes, each scored 0 to 4: **P Proof** (each step is in the book), **E Evidence** (each claim about the past has a document), **L Lives** (each main person is a full person), **T Ties** (persons act on each other; a citation is not a tie), **W Weave** (people and science in the same sections, each moves the other), **O Order** (each thing comes before its first use), **S Span** (years and fields with no hole).
- The scores are a profile. They are not added. The **floor** is the lowest score. A book is "of this kind" when its floor is 3 or more.
- Not axes, moved to step 4 as mechanisms: independent verification, numbers and figures from saved code, the file format. Reason: a judge cannot find them in the book.
- Pair test (21 pairs): no merge needed. 6 pairs good, 4 pairs with one weak case (each contains E), 11 pairs by inference or constructed book (each pair that contains T or O).
- Test scores, all estimates from `EVIDENCE.md` Part 3: the highest floor of the 17 books is 2 (Mehra and Rechenberg, Longair). No book has floor 3.
- Carroll Chapter 1 (`ch01.html`, read in full as text by the main agent; nothing derived again, no source opened): `P3–4 E3 L0 T≥2 W3 O4` (L0 is for the chapter file only; the lives are on separate pages that were not read). With the life page `lives/planck.html` (5,983 words, 0 display equations, not read) W is about 1. The places to exceed Carroll: L, T, W, and one point on E (a word-for-word quote for each tie).
- Weak points: T and O have the least test data (the step 2 agents were not asked about tie events or forward uses; the O cells of the 17 books are inferred or nd). The low end of E is not tested by an examined book. The thresholds are the agent's choices, set after the reports were read.
- Step 4 inputs that follow from the Carroll test: lives must be in the chapters, not on separate pages (W); each derivation section needs a forward link and a return link (W); each tie needs a quote (E); each measured finding needs measurement equation, data, inference and uncertainty (P).

## Plan step 4 result: the design (written and accepted by the user on 2026-12-09)

The full text is `BOOK-DESIGN.md` Part 3 (sections 3.1 to 3.15). Do not copy it here. **The T counts, the start year and the hole in this summary are superseded in part by the step 5 result.** Summary:

- Target profile `P4 E4 L4 T3 W4 O4 S4`, floor 3. Each target is a design target; the evidence is not checked.
- **T is the one target below 4, and the present evidence is at the limit between score 2 and score 3.** The agent applied the three classes (below) to the 48 personal relations of the map, from the map text only, by script: 37 ties, 5 not ties (Watt–Lavoisier, Rumford–Lavoisier, Dalton–Berzelius, Cannizzaro–Meyer, Ostwald–Planck), 6 not clear (Watt–Cavendish, Watt–Davy, Liebig–Mayer, Mayer–Joule, Cannizzaro–Mendeleev, Kekulé–Couper). The map file is not changed.
  - `a` = 17/32 = 0.53 (core map points with 2 or more tie events in the 37 ties; 8 ties have two dated events in their map text). Sensitivity: 0.44 if the two events must be with two different persons; 0.56 if the 6 not-clear relations are ties. Score 3 needs 0.5, score 4 needs 0.8 (26 persons, 9 more).
  - Core persons with no tie event: Avogadro, Clapeyron, Rankine, Clausius, Maxwell, Loschmidt, Cavendish, Mayer, Cannizzaro, Planck. With one: Boyle, Laplace, Rumford, Dulong & Petit, Carnot.
  - `b` = 0.64 to 0.80 in a trial grouping of the map points into 25 groups. The grouping is not the chapter list and is not saved.
  - Search targets for step 6, from recollection, not checked: Maxwell–Thomson, Maxwell–Gibbs, Maxwell–Boltzmann, Rankine–Thomson, Clausius–Thomson, Loschmidt–Boltzmann, Planck–Boltzmann, Planck–Einstein, Nernst–Planck, Laplace–Berthollet, Rayleigh–Maxwell.
  - Start year: decided in step 7: chapter 1 starts with Boyle (1660 to 1662).
- **The episode** is the lowest-level section: situation (dated act, forward link), work (complete proof, not interrupted), consequence (next dated act, return link). No section is only life or only derivation. No boxes, no derivation appendices, no life pages.
- **Persons:** main persons = core persons (one list). The level sets the depth of the life, not the depth of the proof. The core test is the science test only; no person is removed to raise a score.
- **Three classes** for what joins two persons: tie (shown as an event with a quote; a dispute in print counts only if the other person answers), judgement in print, use of work. Only a tie is a relation. The 12 `cit` relations of the map are "use of work".
- **Evidence ledger with a gate:** a claim needs source and location; a tie or motive claim needs a quote. State now: 0 of 60 relations have a quote; of the 48 personal ties 17 D, 7 R, 23 H, 1 catalogue record.
- **Uncertainty for old data:** author's value, or scatter of reported values, or bound from the instrument, or bound from the printed digits; each with a label.
- **Order:** chapters in time order; dependency list, "definition of the time", flags, one notation, register, problems with solutions.
- **Span:** the hole 1712 to 1760 (48 years). Candidates to fill it, from recollection, not checked: Fahrenheit 1724, Bernoulli 1738, Richmann about 1750. The hole does not change the S score (1760 to 1911 = 151 years). S4 also needs a documented cross-over for each of the three fields: not checked.
- **Story line** (general knowledge, not checked): question 1 "how much work can heat give" (engine builders), question 2 "what is matter made of, can atoms be counted" (chemists); they join in the theory of gases; the joined theory fails at heat capacities and radiation; end at Solvay 1911.
- Part 3 also has: the chapter template (3.11), the acceptance check for one chapter (3.12), the comparison with Carroll (3.13), the risks (3.14).

## Plan step 2 result: the prior-art check (done 2026-12-09)

The three agent reports are in `EVIDENCE.md` Part 3, word for word (search for `# PART 3`). 17 books were profiled and 14 more were looked at briefly. The agents opened contents pages, prefaces, sample pages and reviews. No book was opened in full. Several mathematics grades are recollection and are labelled so in the reports.

- **"First of its kind" is not refuted.** No examined book joins documented lives with complete proofs on heat, steam and atoms. Limits: two search tools failed (archive.org search-inside, Google Books API); not examined: Whittaker, Magie, Rocke, Scerri, Brush "Kinetic Theory", Mach; Emch and Liu and Segrè were only identified.
- Calibration points for the rubric (grades as the reports give them):
  - Truesdell 1980: proofs "line by line", refers part of the analysis to his 1977 book; people: none ("Characters appear bereft of biography"); 1822 to 1854 only.
  - Darrigol 2018: author states he redid all calculations with few exceptions; one man, 1866 to 1898; life is a sketch; separate parts A, B, C.
  - Bailyn 1994: textbook in historical order with proofs (step level not verified); 2 to 3 pages per person; no Lavoisier, Dalton or Mendeleev section.
  - Weinberg 2021: history and derivations in the same passages; one clause of life per person; no steam engineers seen.
  - Müller 2007: narrative plus boxed mathematical Inserts with gaps; short sketches.
  - Cercignani 1998: sustained life of one man; mathematics in appendices, pp. 251 to 296; few original sources.
  - Pais 1982: about 20% biography in separately marked entries; sends the reader to standard texts for some mathematics.
  - Hanlon 2020: steam people and chemists both, with life stories; "This book is not a textbook."
  - Coopersmith 2010, Cardwell 1971: narrative, almost no equations.
  - Smith and Wise 1989: sustained life of Kelvin from archives; mathematics grade is recollection.
  - Mehra and Rechenberg 1982: full mathematics and portraits for 1900 to 1925; a reviewer: "less than successful in their integration of physics, physicists and context".
- Five ways the existing books arrange the two threads: separate parts (Brush, Darrigol, Hanlon); appendices (Cercignani); boxed inserts (Müller); marked alternating entries (Pais, Truesdell's "Critique" sections); same passages (Weinberg, with thin lives).
- Weaknesses that reviewers named, useful as the low end of rubric scales: no link between chapters (Brush); people without biography (Truesdell); focus blurred by general history (Cardwell); division into life and appendices not successful (Cercignani); few original sources for the life (Cercignani); integration not successful (Mehra and Rechenberg).

## Known weak points in the evidence

**Superseded in part by the step 5 result** (ties of the 10 persons; Carnot–Clapeyron; Maxwell–Gibbs; Maxwell–Boltzmann; Planck–Einstein; Nernst–Planck; the hole 1712 to 1760).

- The 60 map relations are built from the two Sonnet reports (25 and 22 numbered relations, plus their lists of people and of "idea only" links). The agents read search extracts. No source was opened in full, by the agents or by the main agent.
- Source coverage, counted by script on 2026-12-09: for 52 of the 60 map relations, the reports have a line that names both people and carries a source link. The count is rough. It does not prove that the link supports that exact claim. Some rows cover 3 or 4 people with one link (for example Thomson–Regnault–Rankine).
- These 8 map relations have **no source link of their own** in the reports. Find a source for each before the book uses it:
  - Black–Lavoisier (letters 1789–90; catalogue record named, no link)
  - Carnot–Watt and Carnot–Trevithick (Carnot's book names them; no link)
  - Carnot–Clapeyron (the report says "none found; not searched")
  - Avogadro–Dalton (the 1811 paper names Dalton; no link)
  - Avogadro–Cannizzaro (no link)
  - Thomson–Ramsay (six months in Kelvin's laboratory; no link)
  - Mendeleev–Newlands (1889 Faraday Lecture; no link)
- The contributions of the people are general knowledge, not checked.
- Only 4 personal relations join one period to the next: Davy–Dalton, Thomson–Ramsay, Boltzmann–Ostwald, Boltzmann–Arrhenius. No search was made specifically for more.
- Gap 1, 1712 to 1760: no documented tie from Newcomen or Savery to any scientist. The Hooke–Newcomen story rests on one claim from 1797.
- Gap 2, 1850 to 1880: no personal link from Clausius or Maxwell to Cannizzaro or Mendeleev. The only bridge is the two Meyer brothers.
- Not searched at all: Smeaton, Calley, Bramah.
- Candidate relation to verify, from recollection (the user asked about Gibbs on 2026-12-09): Maxwell–Gibbs. Maxwell made a plaster model of Gibbs's thermodynamic surface and sent a copy to him. Not on the map. No source opened.
- Not evidenced in the session, and so not on the map: Maxwell–Boltzmann, Planck–Einstein, Nernst–Planck.
- Secondary source only: Black's loan to Watt. Disputed: Mendeleev–Regnault.

## Workflow provenance

- First session, 2026-12-09: 8 background research agents. Six ran on the session model and checked the 20-topic list. Two ran on Sonnet and produced the Part 1 reports. Each was told to try to refute the claim, and that "not found" was an acceptable answer.
- Second session, 2026-12-09: 3 background `general-purpose` agents on the session model made the prior-art check (plan step 2). Each was told to try to refute "first of its kind". Their reports are `EVIDENCE.md` sections 3.1, 3.2, 3.3. The advisor tool was consulted twice (on how to read the user's depth statement, and on the reply with the plan).
- Third session, 2026-12-09: no background agents. The main agent read `EVIDENCE.md` Part 3, the three Carroll spec files and `ch01.html` (as plain text from a script), then wrote the rubric. The advisor tool was consulted before the writing and after it. No new web search was made.
- Fourth session, 2026-12-09: no background agents, no web search. The main agent read `BOOK-DESIGN.md` Part 2, the Carroll `book-spec.md` and the map arrays, counted the ties by script, and wrote `BOOK-DESIGN.md` Part 3. The advisor tool was consulted before the writing and after it.
- Plan step 1 was done by the main agent: three Carroll spec files read in full, chapter files measured by a script, parts of `ch01.html` read as text.
- Fifth session, 2026-12-09: 8 background `general-purpose` agents on the session model for step 5 (table in "Next task"). The advisor tool was consulted before the launch. The skill `superpowers:dispatching-parallel-agents` was read.
- Sixth session, 2026-12-09: no background agents, no web search. The main agent read `BOOK-DESIGN.md` Part 3, the Carroll `book-spec.md` and `house-style.md`, the section titles of Carroll chapters 1 to 3, the map relations, and a script digest of `EVIDENCE.md` Part 4. It wrote `BOOK-SPEC.md`, `CHAPTER-LIST.md` and `check_chapters.py`. The advisor tool was consulted before the writing and after it. The `book-writing` skill was loaded; `BOOK-SPEC.md` section 14 lists what was used.
- Seventh session, 2026-12-09: step 6 for chapter 17. 4 background agents on the session model (stopped after 42 minutes on the user's instruction), then 4 agents on opus (3) and sonnet (1). The advisor tool was consulted before the launch and before the end. 10 page images opened by the main agent. `s6b-lives` was idle at 21:16 (ListAgents); its report was copied after its `STATUS: COMPLETE` notice.
- Skills used: `handoff-after-clear` (this file, all five sessions). In the first session the artifact server's `guide` tool was read for page rules.
- Suggested for the next agent, not yet used: `science-editor`, `rigorous-explainer`, `stem-textbook` (before the sample chapter text). Read each one before you rely on it.
- The Carroll project is the quality reference that the user named: `~\Downloads\einstein_sean_carroll\book\spec\book-spec.md`, `verification-protocol.md`, `house-style.md`, and `book\chapters\ch01.html`. Do not run recursive listings on its `book/research`, `reviews` or `sources` folders: they exceeded a 120 s timeout.

## Session-transient scratch

- `EVIDENCE.md` was built by a script that copied text from the session record. The script is gone after the session. It is not needed again: edit `EVIDENCE.md` directly.
- The scratchpad scripts of the second session (`save_report.py`, `new_block*.md`, `step*.md`) only edited `HANDOFF.md` and `EVIDENCE.md`. They are not needed again.
- Fifth session: the folder `.ignore/step5/` (8 report files, 3 brief files, `sync.py`) is deleted; its content is in `EVIDENCE.md` Part 4. Rule that this session added: an agent can change its report file after its first notice (this occurred 8 times), so build the copy in `EVIDENCE.md` again from the files after the last agent stops, and compare before you delete.
- Seventh session: the page images and text files of the step 6 agents are in the session scratch folder (`...\Temp\claude\s\119032121578\scratchpad\s6\`), which a reboot can clear. They can be downloaded again from the URLs in `EVIDENCE.md` Part 5. A copy of `EVIDENCE.md` before Part 5 is there too (`main/EVIDENCE.before-part5.md`). Rule that this session added: give each report a `STATUS:` line in its first 3 lines, so that a new session can see if an agent finished.
- Third session: no scratch files. The edits to `BOOK-DESIGN.md` and `HANDOFF.md` were made by inline scripts. The Carroll chapter was read through a script that printed its text; nothing was saved.
- Fourth session: one scratch file (`part3.md`, the text of Part 3 before it went into `BOOK-DESIGN.md`). It is not needed again. The tie counts came from inline scripts on the `N` and `E` arrays; they can be made again from the map file.
- The output files of the background agents were empty (0 bytes). The reports existed only in the completion notices. Rule for the next time: copy each agent report into `EVIDENCE.md` when its notice arrives.
- Never load a `.jsonl` session record into context. If a detail is missing, search the record with a script that prints only the matching part.

## How to work

- Write to the user in ASD-STE100 plain language. Put all content in the final message of the turn.
- One step, one question. Explain first, then ask. AMIAQ in a prompt does not change this: ask the first question alone.
- The design is the agent's responsibility. Decide design points, state them, and ask only what the user alone can decide.
- **Subagents run on opus, sonnet or haiku, never on Fable (user's rule of 2026-12-09).** Set the `model` parameter on each Agent call; with no parameter the agent inherits Fable.
- Keep the context small: give web research to background agents and keep only their reports. The user's cost hook asks for `/clear` at each natural pause.
- Label each claim: checked in a source, or not checked.
- `EVIDENCE.md` is 1.6 MB (9,772 lines). Do not load it whole. Find a report with `grep -n "^## REPORT 4." EVIDENCE.md`, then read only the lines you need, or give the reading to a background agent.
