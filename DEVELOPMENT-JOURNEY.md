# Development Journey — "Heat, steam and atoms, 1660 to 1911", a 39-chapter history and textbook made with agents

**Dates:** 2026-12-09, 07:48 to 2026-12-22, 14:23 (local time; the first prompt and the last book commit)
**Deliverable:** `ch01/chapter01.html` to `ch39/chapter39.html` in this private repository. The book has no title and no start page.
**Brief:** the first prompt, word for word, with one local path removed:

> "read everything in [an earlier textbook project]. then propose 20 book topics that exceed the scope of the [earlier] project. need not be science and can span multiple domains."

**Last book commit:** `d4e0b84` (Chapter 39). **Last handoff commit:** `5cd5357`.

**Personal data.** Names of private persons, account names, email addresses, home-folder paths, session links and unrelated projects are left out of this document. "The owner" is the person who directed the work. Quotations of the owner are word for word, except for text in square brackets.

**Sources of this document.** The work took 20 Claude Code sessions with content and one Codex session. Almost all of it is older than the context in which this document was written, so the document is a reconstruction. A script extracted each owner message, each main-session reply, each tool error and each token count from the session transcripts. These were read with the git history (732 commits), `HANDOFF.md`, `PIPELINE.md`, `BOOK-DESIGN.md`, `BOOK-SPEC.md` and the review files. Sections 1 to 3 rest on a nearly full reading of the early replies. Sections 4 to 6 rest partly on shortened extracts and keyword searches of the three largest sessions. The transcripts of the 709 subagents were counted, not read.

---

## 1. The brief — what was actually being asked

The first prompt did not ask for this book. It asked for 20 topics. The book came from five corrections by the owner in one day (2026-12-09).

1. **Twenty topics.** The first list had 20 unrelated subjects. The recommendation was "multiple discovery".
2. **The fields must cross.** The owner answered: "those five or fields must be somehow related or cross-over else they are just independent, disjointed stories. i want to surface little-known cross-overs. you must provide evidence that there are cross-overs". The recommendation failed this rule. Four agents tested 81 claims: 55 confirmed, 25 confirmed in part, 1 not found. Of 20 rebuilt candidates, 17 passed.
3. **The people must cross, not only the ideas.** The owner asked about topic 2 (weather prediction to fractals): "does topic 2 have that. If not it degenerates to chain of paper citations". It did. Its two central persons never met; one paper joined them.
4. **Chemists, then engine builders.** The owner proposed the chemists around Dalton and Mendeleev, then asked if the engine builders and the thermodynamicists belong in the same story or in a second book. One agent found 22 documented relations, and 18 of them crossed between the two groups. That result decided for one book.
5. **Depth.** I recommended a plain-language history, because the subject was the relations between people. The owner rejected this:

> "I intend this book is both an epic and a science text: a historical epic documenting the struggle, rivalry, friendship, ups and downs for the scientist and engineers and an in-depth advanced post-graduate rigorous textbook in the science involved. the textbook sections should be theoretical and mathematical with every step of every proof worked out. there wont be any qualitative, handwaving description of the science involved. original papers published by the mentioned scientists should be cited."

The next message gave the design task: "weave the epic and the hard science threads so that they interwine effortlessly. come up with a plan first. design a rubric on how to judge such books. the rubric should be made of a smallest set of orthogonal axes/features".

**Constraints that a reader of the book cannot see:**

- "one question/step at a time. i am context poor with book writing". I broke this rule once, on the same day, with two questions in one reply. The owner corrected it.
- Replies to the owner are in ASD-STE100 Simplified Technical English. A focus mode shows the owner only the last message of each turn.
- A minimalism mode for code ("ponytail") was on in at least the last session: the smallest script that works.
- A "coach" hook watched the context size and demanded `/clear` above 150,000 tokens. It shaped the first four days (section 4.4).

## 2. Cold start — from an empty folder to a method

At the start the project folder was empty and was not a git repository. After about four and a half hours, the only record of the research was one conversation of about 362,000 tokens. The first saved step was therefore not book text. It was `EVIDENCE.md` (the reports, copied word for word by a script) and `HANDOFF.md` (the resume file).

**An early wrong claim:** I had told the owner that there were nine research reports, and that each of the 60 relations would have its own source link. The transcript held eight reports, and a script found links for 52 of the 60 relations.

The plan had nine steps. Each step ended with an "accept" from the owner.

| Step | Result | Date |
|---|---|---|
| 1 | Benchmark: nine properties that the earlier textbook project measures, and three that it does not | 12-09 |
| 2 | Prior art: 17 books profiled, 14 more looked at. "First of its kind" was not refuted. No book was opened in full | 12-09 |
| 3 | Rubric of seven axes, scored 0 to 4: Proof, Evidence, Lives, Ties, Weave, Order, Span | 12-09 |
| 4 | Design: the episode (situation, work, consequence) as the unit of the book | 12-09 |
| 5 | Inventory by 8 agents: 270 publication rows, 344 result rows, about 190 pages or quotes compared with page images | 12-09 |
| 7 | Specification and list of 39 chapters | 12-09 |
| 6 | Sources opened in full, once for each chapter | from 12-09 |
| 8 | Sample chapter (Chapter 17, "Two laws") | 12-09 to 12-10 |
| 9 | The rest | 12-10 to 12-22 |

Step 7 came before step 6 because the owner accepted a change of order: chapter list first, then sources one chapter at a time. Source access was tested before it was needed. Old sources in the public domain opened. A modern edition in copyright failed, and this limited the letters that the book can quote.

Git started late, at 23:00 on 2026-12-09, with a private remote copy (`b2b926d`, 35 files). Until then one disk held everything.

## 3. Design decisions

**A tie is not a citation.** Three classes join two persons: a tie (they acted on each other, with a document), a judgement in print, and a use of work. Only a tie is shown as a relation. Without this rule the book becomes the "chain of paper citations" that the owner had rejected. The cost is visible in the text: "no tie found" is written where the search found none.

**The episode.** Seventeen books showed five ways to arrange history and mathematics: separate parts, appendices, boxes, alternating sections, and the same passages. The book uses the last one. Boxes, derivation appendices and separate life pages were rejected, because reviewers had named the poor join as the fault of several of those books.

**Seven axes and a floor, no sum.** A sum lets one high score hide a missing thread. All 21 pairs of axes were tested for overlap. Independent review, saved code and file format are not axes, because a judge cannot see them in a book. They became methods.

**Two layers for a proof with a gap.** The original argument stands with its gap named. A modern proof with explicit assumptions follows. An experiment is not a proof: it gets a measurement equation, data, inference and uncertainty.

**Core persons by a science test.** The first test ("published a quantitative argument") did not separate the levels: an estimated 40 non-core persons passed it. The replacement is: core means author of a main result of a chapter. It gave 38 persons.

**Time order, with Chapter 17 first.** Chapter 17 was the sample because it has three derivations, quoted ties and a cross-over. It depends on chapters that did not exist then. That caused later corrections when Chapters 13 and 15 were written.

**Length.** The plan was 12,000 to 20,000 words for one chapter. Chapter 17 came out at about 80,000, counted with LaTeX and notes. The owner removed the limit: "Do not limit yourself by number of words. each chapter can be as long as needed."

**One review, one repair.** Chapter 17 had two review rounds and two repair passes. The owner then set the rule: "from now on, do review only upon the completion of a chapter. do not do review for every step." The consequence is stated in each repair record: **no repair pass was reviewed again.**

**Image rules came one refusal at a time.** Public domain by age, or an explicit public-domain mark. Added later: no Creative Commons files, no `jstor-*` scans, no Gallica files, no files that are public domain in the United States only. Images already placed were removed or replaced: 15 JSTOR scans in Chapters 2 and 3, one figure in Chapter 7, two images in Chapter 9.

**Deliberately not built:** a plain-language edition, an index, a public website, a second review, continuous integration, and a proof for a regularity that had none before 1911 (periodic law, valence).

## 4. The core problem — keeping many agents truthful across lost context

The mathematics was not the limiting problem. The project needed about 700 agents that could not remember each other, and a record in which one false sentence could spread to later chapters.

### 4.1 The shape of the pipeline

`PIPELINE.md` was written on 2026-12-11, after three chapters, when the owner set the goal of the whole book.

```
S6a briefs -> S6b source reports -> S6c merge into EVIDENCE / LEDGER / LIVES
   -> W1a frame, W1b images -> W2 episodes + check scripts -> W3 assembly
   -> W4 figures, links, HTML -> V-A and V-B reviews -> R repair -> commit, HANDOFF
```

- **Shared memory is files.** `EVIDENCE.md` (19.7 MB) has the reports word for word. `LEDGER.md` (7.1 MB) has one row for each claim about the past. `LIVES.md` (1.8 MB) has life sheets. `HANDOFF.md` has the state.
- **One writer for shared files.** Only one merge (S6c) runs at a time. Only the main session commits.
- **Each printed number has a script.** The repository tracks 1,731 Python files with 182,644 lines. Most are check scripts.
- **The page is static HTML** with a local copy of MathJax in `vendor/`. Chapters are Markdown; `build_html.py` makes the page; a headless browser checks it.

### 4.2 The page image is the only witness

The largest source of false statements was machine-read text. The rule "a quote goes into the text only after a comparison with the page image" came from these events:

- A report said that the Lavoisier–Laplace memoir does not name Wilcke. The page image has a footnote that names him, printed "M. Vilke". The text search had missed the spelling. From then on, "this name is absent" from a text search counts as not proved.
- A stopped agent guessed that a pressure in Clausius's table was a misprint. Regnault prints the same value.
- A search report gave "1/14" where Desaguliers prints "1/15".
- Machine-read text gave 15 February 1783 for Watt's preface. The image reads 13.

The work also found faults in the originals: arithmetic faults in Boyle's tables, four misprints in Thomson 1851, a result five times too large in the Desaguliers account of Beighton's steam volume. The chapters print the original value and the recomputed value.

### 4.3 One fact that was "corrected" in the wrong direction

The first map said that Papin worked with Boyle from 1676 to 1679. The Chapter 1 sources had documents only for 1679 to 1681. I changed the dates in the chapter list and republished the map. Chapter 1 then said that the earlier date "has no document", and the owner approved it. The next day a Chapter 2 writer read Papin's letter of 25 May 1679: "plus de trois années" with Boyle. The work had started in 1676 or earlier. Chapter 1 was corrected (`c0d2b11`). The online map was not changed again and still shows the wrong dates.

Rule learned: "no document found" is a statement about the search, not about the past.

### 4.4 Context, handoffs and the hook

In the first four days each step ended with a handoff and `/clear`. On 2026-12-13 the owner asked: "is it possible not to pause the development due to handof and clear ?" The cause was the coach hook, and also my obedience to it. The harness already compacts a full context into a summary. The hook got a project-level override: two messages changed, a backup kept, both directions tested. The last session then ran through 19 compactions.

`HANDOFF.md` became the weak point of its own method. It grew to 159 KB and kept old "START HERE" markers. On 2026-12-15 its "Current state" section still said that no book text existed, although 20 chapters were complete.

### 4.5 Phases of production

| Phase (local time) | Work | Agents | Result |
|---|---|---|---|
| 12-09 to 12-10 | Chapter 17, sample | Opus and Sonnet; Codex CLI for the first review | Approved 12-10 |
| 12-10 to 12-11 | Chapters 1, 2, 3 | Mostly Opus, then Sonnet and Haiku for Chapter 3 | Chapters 1 and 2 approved; Chapter 3 read |
| 12-11 to 12-14 | Chapters 4 to 20; Chapter 21 in review | Sonnet and Haiku; from 12-12 at most 2 at a time | 16 chapters (Chapter 17 already existed) |
| 12-14 to 12-18 | Pause by the owner | none | — |
| 12-18 to 12-19 | Chapters 21 to 24; Chapter 25 sources | One Sonnet agent, with a review helper on Opus | 4 chapters |
| 12-19, 13:01 to 14:56 | Chapters 25 to 27; start of 28 and 29 | Codex: a main session and 8 subagents | 3 short chapters |
| 12-19 to 12-21 | Pause by the owner | none | — |
| 12-21, 15:31 to 12-22, 14:23 | Chapters 28 to 39 | 249 subagent transcripts, up to 17 in work at one time | 12 chapters |

The owner chose the speed at each point: "you can spin up more agents to parallelize tasks", then "use no more than 2 subagents from here on", then "the agent should try to finish the whole book", and last "Spin up as many subagents as needed to finish the book."

**The Codex phase explains an open question in the repository.** The findings report of 2026-12-21 noted that Chapters 25 to 27 name Codex as a reviewer, and that no permission was on record. The Codex transcript settles this. The owner started that session and wrote: "Spin up as many subagents with appropriate (model, effort) to complete the book from where it was left off as stated in HANDOFF.md."

## 5. Tools and features used

| Tool | What it did in this project |
|---|---|
| Claude Code main session | Plans, decisions, merges, commits. Fable 5.2 for steps 1 to 7, then Opus 5.5, then Opus 5.6 from 12-21 |
| Subagents | 709 transcripts. Almost all production text from 12-12 on is by Sonnet |
| Codex CLI and Codex app | First review of Chapter 17; Chapters 25 to 27 and the start of 28 and 29 |
| Advisor tool | Consulted before and after the design steps. One advice changed a report: an agent checked its quotes again and found three paraphrases in quotation marks |
| SymPy, NumPy, exact fractions | Derivation steps, table values, unit conversions |
| Headless browser | `render_check.py`: equation width, MathJax errors, broken images; from Chapter 28 at 1400, 768 and 390 px |
| PyMuPDF | PDF pages to images, because `pdftoppm` was not installed |
| archive.org, HathiTrust, BSB, e-rara, Wikimedia Commons | Page scans and images |
| git and a private GitHub repository | 732 commits; one branch; no pull request |
| Skills | `handoff-after-clear` at most session ends in the first days; `dispatching-parallel-agents` once; `dev-journey` for this file |

**Load-bearing scripts:** `check_chapters.py` (chapter list against inventory), and in each `code/chNN/`: `assemble.py`, `figures.py`, `add_figures.py`, `build_html.py`, `render_check.py`, plus the episode scripts. Never run `assemble.py --force` in the older chapters: their repairs exist only in `chapterNN.md`, and the command overwrites them.

## 6. What went wrong, and the fixes

**Text and layout**

1. **"Finished" without a look at the page.** I reported Chapter 17 as finished at 02:27 on 2026-12-10 and said that I had not opened the HTML in a browser. The owner sent screenshots: equation numbers overlapped the formulas. 31 equations were too wide, the notes had no links, and there were no figures. All three were added the same day, and `render_check.py` was written. Rule learned: a page is not checked until it is rendered.
2. **The render check had the same blind spot at another width.** Until Chapter 24 it tested the desktop width only. On 2026-12-21 a measurement at 390 px showed Chapters 1 to 24 to be 281 to 512 px too wide. This is not repaired.
3. **No chapter with separate proof and history reviews passed both at the first review.** For Chapters 2 to 16 and 18 to 24 the reviews found 177 blocking defects. Chapter 17 had 18 in its first review. Chapters 37, 38 and 39 had 15, 11 and 13. Typical defects: an unstated assumption, one symbol with two meanings, a page number off by one, a claimed tie with no document.
4. **A wrong formula in a frame.** The Chapter 1 frame used the factor V₀/V for the barometer error. An episode writer proved that |1 − V₀/V| is correct. Rows outside the bound changed from 5 to 2.
5. **Reviewers were also wrong.** One reviewer said that a volume of 93.4 liters did not follow from the paper. It does: 96 liters at 20° become 93.4 liters at 12°. In the Chapter 3 repair, two replacement texts from reviewers said more than the source. Repair agents therefore test each finding before they apply it.

**Agents and services**

6. **Wrong model by default.** The first four source agents of Chapter 17 ran on Fable for 42 minutes, because no `model` parameter was set. The owner stopped this: "do not use fable for subagents". A running agent cannot change its model, so four new agents took over the partial files.
7. **Usage limits.** Codex reached its limit during the second review of Chapter 17 (reset: 2026-12-16, 09:00). On 2026-12-12 at 06:37: `You've hit your weekly limit · resets Dec 16, 7pm` [time zone removed]. Four agents stopped in mid-task. About 50 minutes later the owner wrote that the limit was reset and set the cap of two agents. Partial files on disk made a restart possible.
8. **Stalls.** Agents stopped with "no progress for 600s". One had written nothing. New instruction: read large files in slices, write reports in parts.
9. **Service errors.** On the evening of 2026-12-21 at least 11 agents stopped because the service gave no answer (`No response from API`). One reviewer failed twice, and its findings were lost. New rule: restart once; after a second stop, give the rest to a new agent that reads the saved parts.
10. **Reports that change after "done".** Several agents changed their report files after the first completion notice. A script now compares each report with its copy. In Chapter 39 I gave the owner review counts from an early version of a file (2 and 9) and had to correct them (1 and 14).
11. **Two agents, one file.** A writer wrote over two files of another agent before it saw the owner line. It reported this itself, and the files were restored. In the shared scratch folder an agent overwrote a script of the main session; the Write tool stopped the wrong version before it ran. Fix: owner lines in files, one scratch folder for each agent.
12. **I ran a check script that also wrote.** It reset the first line of a finished report to "IN WORK". Rule learned: search a script for write calls before you run it as a check.

**Windows and the shell**

13. **`cp1252`.** Python output failed on the first day in `encodings\cp1252.py`. Fix: `python -X utf8` everywhere.
14. **PowerShell damaged two scripts.** An edit with a PowerShell command broke their special characters. Restoring them from git also removed one repair. It was made again by hand, and one check was lost: the script runs 172 checks, not 173.
15. **Git Bash stopped working:** `Claude Code did not run this command: the set-up that it runs before each command takes up nearly all that the shell on Windows accepts.` The work moved to PowerShell. The bash route worked again in later sessions; the cause was not established.
16. **Low memory.** The harness stopped the local web server twice while a session was idle. No work was lost.

**Sources and access**

17. **HTTP 429 from Wikimedia Commons** in many chapters. Fix: one request at a time, and a later retry. Some portraits were never viewed.
18. **HTTP 403** from doi.org, loc.gov and others. Rule: when a site refuses, do not go around it. Such links are reported as not confirmed.
19. **Page links that opened the wrong page.** In some scans the printed page number is not the scan position. 14 links of Chapter 2 were repaired. Similar links in Chapter 18 were suspected later.
20. **Einstein's letters.** An agent read them in archived copies of a site that now leads to a subscription database. I asked the owner and treated the answer as "no" until it comes. No chapter uses them.

**Near-misses**

- **Deletion through links.** On 2026-12-19, during an approved cleanup of scratch folders, one folder was listed as "exact copies" of repository files. It held links into the live repository. A look at the content before the deletion stopped it. 17 folders (8.06 GB) were deleted, and 1,555 scripts and notes were first copied and checked by hash. Some check scripts of Chapters 4 to 20 now need a new download of their page images.
- **Work with no copy.** On 2026-12-21 seven Chapter 28 drafts and the Chapter 29 reports existed on one disk only, because `.ignore/` is not in git. They were committed before new agents started (`b3d9a7f`).
- **A wrong picture.** The picture for Pfeffer's apparatus showed a page of text. The drawing was on the page before it.

**Fragility:** `figures.py` changes internal ids in at least one SVG file on each run. The online link test depends on sites that answer differently from day to day. Two scripts must never run again, because they remove later corrections: `code/ch35/step6-checks/gibbs/assemble_and_check.py` and `code/ch29/ch29_copy_step6.py` with force.

## 7. Verification

**Checked by observed effect**

- For Chapters 28 to 39: assembly, chapter checks, link checks, tag checks, solutions, section scripts, and the page at 1400, 768 and 390 px. All printed PASS after the last rebuild of each chapter.
- For Chapters 1 to 27: each repair record states that its scripts and `render_check` passed. On 2026-12-21 a separate render test of all 27 pages found no MathJax error and no broken image.
- Online links were requested for Chapters 28 to 39. Chapter 39: 76 of 79 answer. Chapter 38: 84 of 97; the other 13 are refusals of doi.org (7) and loc.gov (6).

**Not checked**

- No repair pass had a second review, and no chapter was scored again after its repair. The target profile `P4 E4 L4 T3 W4 O4 S4` is a design target, not a measured result.
- The owner approved Chapters 1, 2 and 17 in writing and wrote "done reading" for Chapter 3. No record shows that a person has read Chapters 4 to 16 or 18 to 39.
- Writer and reviewer were often the same model, in different agents.
- Langevin's arrest in 1940 was not confirmed again (403). Lindemann's later life (38.7) rests on English Wikipedia only. Solvay's life facts were read through a search service. One article and one library exhibit for Chapter 39 were not opened.

**Measured size (2026-12-22, by script)**

| Quantity | Value |
|---|---|
| Chapters | 39 |
| Words in `chapterNN.md`, with LaTeX and notes | 2,642,759 |
| Mean, Chapters 1 to 24 / 25 to 27 / 28 to 39 | 81,542 / 19,968 / 52,154 |
| Numbered equations (`\tag`) | 3,048 |
| Notes | 5,803 |
| Image elements in the pages | 1,242 |

**Measured cost (from the usage records of the Claude transcripts; Codex is not included; some session time went to unrelated tasks)**

| Quantity | Value |
|---|---|
| Output tokens | about 80.1 million: 77.1 million by subagents, 3.0 million by the main sessions |
| Share of Sonnet in the output | about 86 percent |
| Cache-read tokens | about 14.7 billion |

A price is not given, because the work ran on a subscription and no invoice was read. The records can be lower than the true output if a stream stopped early.

## 8. Where things stand

**Complete:** all 39 chapters are written, reviewed once and repaired once, and pushed to the private repository. GitHub Pages is off, so there is no public link.

**Unfinished, with the reason**

| Item | Why it is open | What unblocks it |
|---|---|---|
| Phone layout of Chapters 1 to 24 | Found on 2026-12-21. A tested CSS repair corrected the width but moved inline formulas off the text line | The owner's yes |
| Internal working names in visible text of older chapters (file names, ledger ids) | The rule for reader text came later | The owner's yes |
| Start page for 39 chapters; title of the book | Never requested; the title is the owner's decision | The owner |
| Short form of Chapters 25 to 27: 4.1 times fewer words than Chapters 1 to 24, with an equal mean of numbered equations (58 against 59) | Written in about two hours by another tool. Fewer words do not prove a missing step, and nobody has tested this | A decision to extend or keep them |
| "per cent" in 57 lines of Chapter 29 | Spelling rule fixed after the build | The next rebuild |
| Relationship map | Shows the wrong Papin dates | A new version |
| Einstein letters in archived copies | Waits for an answer; treated as "no" | The owner |
| Eight leftover files at the repository root; the findings report | Never committed; not deleted without a request | The owner |

The book can be read without these items. The phone layout affects 24 of 39 chapters.

**Knowledge kept elsewhere:** `HANDOFF.md` (state and rebuild recipe), `PIPELINE.md` (stages for Chapters 4 to 39), `BOOK-DESIGN.md` and `BOOK-SPEC.md` (rubric and contract), `chNN/FIXES*.md` (each repair with its reason). The assistant's memory files hold six working rules for this book: one step at a time, no Fable for subagents, review at chapter end, length and images, relay helper reports, prefer Sonnet or Haiku.

**What I would do differently, from the evidence above**

1. Render the first page at desktop and phone width before any chapter is called finished.
2. Set the image licence rules and the list of words forbidden in reader text before Chapter 1.
3. Put the research folder in git from the first day.
4. Give each agent its own scratch folder and an owner line from the first parallel run.
5. Keep `HANDOFF.md` to the present state and move its history to another file.
