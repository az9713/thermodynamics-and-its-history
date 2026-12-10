# BOOK-DESIGN — plan, rubric and design for the heat, steam and atoms book

Status on 2026-12-09: Part 1 (plan) is copied from `HANDOFF.md`. Part 2 (rubric) is written. The user accepted the seven axes on 2026-12-09 with the word "accept". Part 3 (design) was written on 2026-12-09 in the fourth session. The user accepted Part 3 on 2026-12-09 with the word "accept".

Words used in this file:
- **people-content**: sentences that give a dated act of a named person. The act can be a life event, a tie event, or an act of work (a measurement, a lecture, a paper sent).
- **science-content**: sentences and equations that state or derive a result.
- **nd**: no data. `EVIDENCE.md` Part 3 has no line for this cell.
- **[R]**: the research agent gave this from recollection, not from a page.

---

# Part 1. The plan

The full text of the plan is in `HANDOFF.md`, section "Next task". Short form:

1. Read the Carroll benchmark. DONE.
2. Prior-art check. DONE.
3. Design the rubric. DONE. It is Part 2 below. Accepted by the user on 2026-12-09.
4. Design the book along the axes of the rubric. DONE. It is Part 3 below. Accepted by the user on 2026-12-09.
5. Make the contribution inventory for each core person. NEXT. Not started.
6. Open the sources in full.
7. Write the book specification and the chapter outline.
8. Write one sample chapter.
9. Write the rest.

---

# Part 2. The rubric

## 2.1 What the rubric judges

The rubric judges one kind of book: a book that tells the history of a science through its people and also teaches that science with proofs.

The rubric scores only properties that a judge can find in the book. It does not score how the book was made. Example: "a second model checked each proof" is a method. A judge cannot find it in Truesdell or Pais. Methods go into Part 3 (design) as the mechanisms that produce a score.

Each scorecard starts with a header. The header is not scored:
- the unit that was scored (whole book, or one named part);
- the start level of the reader that the book states (if the book states none, the level that the judge inferred);
- the number of main persons, the number of derived results, the word count;
- for each score, one label: "checked in the book" or "estimate, not checked".

## 2.2 The seven axes in one table

| Axis | The question it answers | What the judge counts |
|---|---|---|
| **P Proof** | Is each step of each result in the book? | Gaps in a sample of 10 results |
| **E Evidence** | Is each claim about the past tied to a document? | Source, type and quote for a sample of 20 claims |
| **L Lives** | Is each main person a full person, not a name on a result? | 4 marks for each of 5 main persons |
| **T Ties** | Do the persons act on each other in the text? | Tie events for each person and for each chapter |
| **W Weave** | Are the people and the science in the same sections, and does each one move the other? | Share of content that sits together, and links in 5 sections |
| **O Order** | Does each term, symbol and result come before its first use? | Forward uses in 3 sections |
| **S Span** | How much time and how many fields does the book cover without a hole? | Years, fields, cross-overs |

All numbers in the scales below (sample sizes, thresholds) are my choices. They do not come from a source.

## 2.3 Where the 12 inputs of plan step 1 went

Plan step 1 gave nine properties that the Carroll standard measures and three that it does not measure. Each one has a place.

| Input | Place in the rubric | Reason |
|---|---|---|
| 1. Proof completeness | Axis P | |
| 2. Claim status labels | Inside P and E | A wrong label is a gap: an approximation shown as exact is a P gap; a later recollection shown as a document of the time is an E fault. No book can be right on P and E and wrong on labels. |
| 3. Original argument against modern repair | Split: P and E | "What the 1850 paper argued" is a claim about the past: E. "The repair is complete" is a proof: P. |
| 4. Source trail | Axis E | |
| 5. Relation evidence | Split: E and T | That a tie is in the text: T. That the tie has a document: E. |
| 6. Lives and document images | Axis L (lives). Images: not an axis | An image is one form of evidence. E counts it. |
| 7. Independent verification | Not an axis. Goes to Part 3 as a mechanism | A judge cannot find it in the book. Its effect is found: step (d) of the P procedure and the 5-claim check of the E procedure. |
| 8. Numbers and figures from executed code | Not an axis. Goes to Part 3 as a mechanism | Same reason. Its effect is found in P: a printed number that the reader cannot recompute is a gap. |
| 9. Reader surface (HTML, MathJax, glossary, solutions) | Order O gets "problems with complete solutions". The file format is not an axis | The format does not change what the book says. |
| 10. The weave (not measured by Carroll) | Axis W | |
| 11. Story quality (not measured by Carroll) | Axes L and T | Stakes, setback and change over a life: L. Conflict and friendship: T. |
| 12. Teaching order against time order (not measured by Carroll) | Axis O | |

One axis has no input in that list: **S Span**. Reason: the other six axes are rates. A rate does not see size. Without Span, a 30-page book with one full proof and one full life gets the top score on six axes. The user's word "epic" is a statement about size.

## 2.4 The axes

### P — Proof

- **Unit:** a result. A result is an equation, law or theorem that the book gives as established.
- **Sample:** 10 results.
- **Count 1:** `r` = the share of the 10 results that have a derivation in the book. For a measured finding, the derivation is the account of the measurement.
- **Count 2:** `g` = the mean number of gaps for each derived result. These are gaps:
  - (a) a step that the stated reader cannot do in one elementary operation;
  - (b) a lemma, an assumption or a domain condition that the proof uses and does not state;
  - (c) a result that the proof uses, that the book does not prove, and that is above the start level ("see another book" is this gap);
  - (d) a step that is wrong (the judge derives 3 of the 10 results again to find these);
  - (e) an approximation given as exact;
  - (f) for a measured finding, each missing item of these four: measurement equation, data, inference, uncertainty;
  - (g) a printed number that the reader cannot compute again from what the book gives.
- **P does not count** where in the book a proof is. That is axis O.

| Score | Condition |
|---|---|
| 0 | `r` < 0.1. Results are in words or are bare formulas. |
| 1 | 0.1 ≤ `r` < 0.5. |
| 2 | `r` ≥ 0.5, but `r` < 0.9 or `g` > 2. Or the book sends the reader to other books for main results. |
| 3 | `r` ≥ 0.9 and `g` ≤ 2, and not score 4. |
| 4 | `r` = 1 and `g` = 0 in the sample. |

### E — Evidence

- **Unit:** a claim about the past. It is a sentence that gives a past act, a date, a tie between persons, a motive, a quote, or the content of an original paper.
- **Sample:** 20 claims.
- **Count 1:** `f` = the share of claims that have a source and a location (page, section, date of letter) adjacent to the claim.
- **Count 2:** `p` = the share of those sources that are documents of the time (paper, letter, notebook, record).
- **Check:** open the source for 5 of the 20 claims. Compare.
- **E does not count** if the book has lives or ties. A book with no lives can have the top score (example: a history of papers).

| Score | Condition |
|---|---|
| 0 | `f` < 0.1. |
| 1 | 0.1 ≤ `f` < 0.3. Or the book has only a list of books at the end. |
| 2 | `f` ≥ 0.3, but `f` < 0.6 or `p` < 0.5. |
| 3 | `f` ≥ 0.6 and `p` ≥ 0.5, and not score 4. |
| 4 | `f` ≥ 0.9 and `p` ≥ 0.5, and all of these: each claim shows its type of evidence (document of the time, later recollection, historian's argument); each tie claim and each motive claim has a quote, word for word; where accounts disagree, the book gives each account; where no evidence exists, the book says so; the 5 checked claims agree with their sources. |

### L — Lives

- **Unit:** a main person. A main person is one that the book names as main. If the book names none: a person with a chapter or section of their own.
- **Sample:** 5 main persons (all of them if the book has fewer).
- **Marks:** each person gets 0 to 4 marks, 1 for each of these:
  - **whole life:** one or more dated events in the early life, in the working life and in the late life, apart from the papers;
  - **setback:** a failure, a loss or an exclusion, with its outcome;
  - **change:** the person's situation or view at two dates, and the two are different;
  - **stakes:** the text says what the person could gain or lose by the work.
- **Count:** `m` = the mean number of marks.
- **L does not count** sources (that is E) and does not count other persons (that is T).

| Score | Condition |
|---|---|
| 0 | `m` < 0.5. Persons are names on results. |
| 1 | 0.5 ≤ `m` < 1.5. |
| 2 | 1.5 ≤ `m` < 2.5. |
| 3 | 2.5 ≤ `m` < 3.5. |
| 4 | `m` ≥ 3.5. |

### T — Ties

- **Unit:** a tie event. It is a passage that shows two persons of the book who act on each other, with a date or a place. Examples: one teaches, employs or pays the other; they work together; they visit; they write letters; they quarrel; one judges the work of the other in person.
- **Not a tie event:** a citation. "A read the paper of B." This is the user's rule of 2026-12-09.
- **Count 1:** `a` = the share of the sampled main persons who have 2 or more tie events with other persons of the book.
- **Count 2:** `b` = the share of chapters in which a person from a different chapter acts in a tie event.

| Score | Condition |
|---|---|
| 0 | No tie events. Only the sequence of results joins the persons. |
| 1 | `a` < 0.25. Or the book names ties ("a student of") and shows no event. |
| 2 | `a` ≥ 0.25, but `a` < 0.5 or `b` < 0.5. |
| 3 | `a` ≥ 0.5 and `b` ≥ 0.5, and not score 4. |
| 4 | `a` ≥ 0.8 and `b` ≥ 0.8. |

### W — Weave

W measures the arrangement of the people-content and the science-content that the book has. It does not measure how much of each the book has, or how deep each is. A book with no derivations can have a high W. A book with no lives can have a high W.

- **Unit:** a section (the text below one lowest-level heading).
- **Count 1:** `c` = the smaller of two shares:
  - the share of the people-content (by words) that is in sections which also have science-content;
  - the share of the science-content (by results) that is in sections which also have people-content.
  - Estimate both shares from the contents page and a sample of 10 sections.
- **Count 2:** `d`. Take 5 sections that have both. In each, look for two links:
  - **forward link:** an act gives the question, the data or the assumption of the derivation;
  - **return link:** the result of the derivation causes the next act of a named person (a reply, an objection, a new measurement, a new post, a quarrel).
  - `d` = the share of the 5 sections that have both links.

| Score | Condition | Usual form |
|---|---|---|
| 0 | `c` < 0.1. | Separate volumes. Or one thread is not in the book. |
| 1 | 0.1 ≤ `c` < 0.3. | Separate parts, chapters, appendices or linked pages. |
| 2 | 0.3 ≤ `c` < 0.6. Or the two threads are in one chapter but in separate marked blocks. | Boxes; marked entries; a history section at the start of each chapter. |
| 3 | `c` ≥ 0.6, but `c` < 0.8 or `d` < 0.8. | Same sections. One thread does not change the other. |
| 4 | `c` ≥ 0.8 and `d` ≥ 0.8. | Same sections. Each thread moves the other. |

A proof must be complete without the story. The links are not steps of the proof. They are the reason for the proof (forward link) and the effect of the proof (return link).

### O — Order

- **Unit:** the first use of a term, a symbol or a result.
- **Sample:** 3 sections: one early, one in the middle, one late.
- **Count 1:** `u` = the mean number, for each section, of forward uses without a flag. A forward use is a term, symbol or result that the text uses before the book defines or proves it. A flag is a note that says where the definition or proof is.
- **Count 2:** notation: one symbol has one meaning in the whole book, and the book gives the relation to the symbols of each original paper. Yes or no.
- **Count 3:** problems with complete solutions. Yes or no.
- **O does not count** if a proof exists. That is axis P. Example: a result that is used in chapter 3 and proved in chapter 7 has no P gap and has one O fault.
- The conflict between time order and teaching order is found here: each place where the history puts a result before its proof is a forward use.

| Score | Condition |
|---|---|
| 0 | `u` > 10. Or the book defines no terms. |
| 1 | 5 < `u` ≤ 10. |
| 2 | 2 < `u` ≤ 5. |
| 3 | `u` ≤ 2, and not score 4. |
| 4 | `u` < 0.5, and notation = yes, and problems with solutions = yes. |

### S — Span

- **Count 1:** `Y` = the years from the first main event to the last. A hole stops the count. A hole is more than 25 years with no derived result and no main person.
- **Count 2:** `F` = the number of fields. A field is a group of persons that had its own training and its own journals or trade at that time. Examples: engine builders, chemists, physicists of heat.
- **Count 3:** cross-overs. A cross-over is a person who worked in two fields, or a result that two fields use, and the book says so.

| Score | Condition |
|---|---|
| 0 | One episode. `Y` < 5. |
| 1 | The work of one person. Or `Y` < 25. |
| 2 | One field, 25 ≤ `Y` < 75. |
| 3 | One field, `Y` ≥ 75. Or two or more fields, 25 ≤ `Y` < 75. Or two or more fields, `Y` ≥ 75, and one or more fields have no stated cross-over. |
| 4 | Two or more fields, `Y` ≥ 75, and each field has one or more cross-overs to a different field. |

S is the only axis that is not a rate. A larger span is not always better for a book. It is better for a book that claims to be an epic.

## 2.5 How to use the scores

1. Report the seven scores as a profile. Example: `P3 E3 L0 T? W2 O? S2`.
2. Do not add the scores. A sum lets a high score on one axis hide an absent thread.
3. Report the **floor**: the lowest of the seven scores.
4. A book is "of this kind" (epic and rigorous text in one) when its floor is 3 or more.
5. Take each sample by a rule that is set before the reading (example: each 40th page). Do not select the sample.

## 2.6 Orthogonality test

The test from the plan: for each pair of axes A and B, name one book that is high on A and low on B, and one book that is low on A and high on B. If no such book can exist, merge A and B.

Seven axes give 21 pairs. The scores in brackets are in the sequence (A, B). They are the estimates of section 2.8.

| Pair | High A, low B | Low A, high B | Quality of the test |
|---|---|---|---|
| P–E | Weinberg (3, 2) | Cardwell (0, 3); Brush (1, 3) | First case is weak (one point). Constructed clear case: a current graduate textbook with no source notes. |
| P–L | Truesdell (3, 0) | Hanlon (0–1, 3) | Good |
| P–T | Weinberg (3, 0–1 inferred) | Smith and Wise (1–2, 3 inferred) | Inferred |
| P–W | Darrigol (3, 1) | Coopersmith (0, 3) | Good |
| P–O | Darrigol (3, ≤2 inferred: the papers are in time order, one by one) | Constructed: a textbook in strict order that leaves steps to the reader | Inferred and constructed |
| P–S | Darrigol (3, 1) | Hanlon (0–1, 3–4) | Good |
| E–L | Kuhn (3, 0) | Hanlon (2, 3); Cercignani (2, 3) | Second case is weak (one point) |
| E–T | Kuhn (3, inferred low: the book follows papers, not persons) | Constructed: a life story from memory, with no notes | Inferred and constructed |
| E–W | Brush (3, 1); Darrigol (3, 1) | Weinberg (2, 3); Coopersmith (2, 3) | Second case is weak (one point) |
| E–O | Darrigol (3, ≤2 inferred) | Bailyn (1–2, 3 inferred); Weinberg (2, 3 inferred) | Inferred |
| E–S | Kuhn (3, 1) | Bailyn (1–2, 3); Hanlon (2, 3–4) | Second case is weak (one or two points) |
| L–T | Cercignani (3, 1–2) | Constructed: a history of one laboratory that records who worked with whom and gives no life | Half constructed |
| L–W | Cercignani (3, 1) | Kuhn (0, 3); Weinberg (1, 3) | Good |
| L–O | Constructed: a sustained life (as Smith and Wise, L 3–4, O nd) with the science in the sequence of the life | Weinberg (1, 3 inferred); Müller and Müller (1, 3 inferred) | Inferred and constructed |
| L–S | Smith and Wise (3–4, 1); Cercignani (3, 1) | Weinberg (1, 3–4) | Good |
| T–W | Constructed: Smith and Wise has T 3 (inferred) and W nd | Weinberg (0–1 inferred, 3) | Inferred and constructed |
| T–O | Constructed: Smith and Wise has T 3 (inferred) and O nd | Weinberg (0–1 inferred, 3) | Inferred and constructed |
| T–S | Smith and Wise (3 inferred, 1) | Weinberg (0–1 inferred, 3–4) | Inferred |
| W–O | Constructed: a woven history of papers that uses results before it explains them (Kuhn has W 3 [R], O nd) | Müller and Müller (2, 3 inferred); Bailyn (2, 3 inferred) | Inferred and constructed |
| W–S | Kuhn (3, 1) | Hanlon (1–2, 3–4) | Good |
| O–S | Constructed: a short textbook on one episode | Cardwell (≤2 inferred from "confusing fragmented compilations", 3–4) | Inferred and constructed |

Result: no pair must be merged. The 21 pairs divide as follows:
- 6 pairs have a good test from the examined books: P–L, P–W, P–S, L–W, L–S, W–S.
- 4 pairs have one weak case, where the two scores differ by one point: P–E, E–L, E–W, E–S. Each contains E. Reason: each examined book is a history and cites sources, so no examined book has E below 2 for certain. A book with no source notes (an ordinary textbook, a novel) is the clear low-E case. It is constructed, not examined.
- 11 pairs use an inference or a constructed book: each pair that contains T (P–T, E–T, L–T, T–W, T–O, T–S) and each pair that contains O (P–O, E–O, L–O, W–O, O–S, and T–O again).

**T and O are the axes with the least test data.** Reason: the research agents of plan step 2 were not asked to look for tie events or to count forward uses.
- For T, one reviewer line supports the separation of L and T: Cercignani has a sustained life of Boltzmann, and "many of his interactions with colleagues, such as Helmholtz and Mach, are quite under-represented" (`EVIDENCE.md` line 1523).
- For O, the report lines on Kuhn and Pais ("guidance through the technical complexities", "difficult for any reader without some acquaintance with theoretical physics", "directing the reader to standard texts") are about the start level and about P gap (c). They are not about order. Thus those two O cells are nd.
- The test of T and O on a real text is the Carroll chapter in section 2.8: the tie events and the forward uses could be counted there from the text.

## 2.7 Minimality test

The test from the plan: if an axis is removed, two different books must become equal on the rubric.

No two of the examined books are equal on six axes. Too many cells are nd. Thus each test below uses one real book and one constructed variant of it. The variant changes one property.

| Axis removed | Book | Constructed variant | Axis that moves |
|---|---|---|---|
| P | Müller 2007 | Each boxed Insert is completed to zero gaps | P only: 2 to 4 |
| E | Hanlon 2020 | Each footnote to a later book is replaced by the letter or paper | E only: 2 to 3 or 4 |
| L | Weinberg 2021 | Each one-clause sketch becomes a full life, at the same place in the text | L only: 1 to 4 |
| T | Cercignani 1998 | The meetings with Helmholtz and Mach are shown as events | T only: 1–2 to 3 |
| W | Cercignani 1998 | Each appendix derivation moves to the section where the life reaches that work | W only: 1 to 3 |
| O | Darrigol 2018 | The same calculations, in the sequence of their dependencies, in one notation, with problems | O only |
| S | Darrigol 2018 | The same method for each person from Carnot to Planck | S only: 1 to 3 |

Result: each axis separates a book from its variant. No axis can be removed.

## 2.8 Test scores

**All scores of the 17 books are estimates. They are not checked.** No book was opened in full. Each score comes from the report lines of `EVIDENCE.md` Part 3 that the last column gives. I made no new search in this step. A range shows that the lines disagree or that the level is not clear. "Inferred" shows that no report line measures the axis: the T cells come from what the reports say about the persons, and the O cells come from the statement that the book is a textbook for courses. A range such as "3–4" in column S shows that the cross-overs are not known. The floor uses only the cells that have data. An nd cell can only make a floor lower.

| Book | P | E | L | T | W | O | S | Floor | `EVIDENCE.md` lines |
|---|---|---|---|---|---|---|---|---|---|
| Truesdell 1980 | 3 | 3 | 0 | nd | 2 | nd | 2 | 0 | 1693–1698 |
| Darrigol 2018 | 3 | 3 | 1 | nd | 1 | nd | 1 | 1 | 1532–1538 |
| Bailyn 1994 | 2–3 | 1–2 | 2 | nd | 2 | 3 inferred | 3 | 1–2 | 1585–1591 |
| Weinberg 2021 | 3 | 2 | 1 | 0–1 inferred | 3 | 3 inferred | 3–4 | 0–1 | 1604–1610 |
| Müller 2007 | 2 | 2 | 1–2 | nd | 2 | nd | 3 | 1–2 | 1563, 1702–1708 |
| Cercignani 1998 | 1–2 | 2 | 3 | 1–2 | 1 | nd | 1 | 1 | 1517–1523 |
| Pais 1982 | 2 | 3 | 2–3 | nd | 2 | nd | 1 | 1 | 1499–1507 |
| Hanlon 2020 | 0–1 | 2 | 3 | nd | 1–2 | nd | 3–4 | 0–1 | 1614–1620, 1740 |
| Coopersmith 2010 | 0 | 2 | 2 | nd | 3 | nd | 3 | 0 | 1729–1734 |
| Cardwell 1971 | 0 [R] | 3 | 1–2 [R] | nd | nd | nd | 3–4 | 0 | 1720–1726 |
| Smith and Wise 1989 | 1–2 [R] | 3 | 3–4 | 3 inferred | nd | nd | 1 | 1 | 1546–1550 |
| Mehra and Rechenberg 1982 | 2–3 | 3 | 3 | nd | 2 | nd | 2 | 2 | 1624–1628 |
| Kuhn 1978 | 2 [R] | 3 | 0 [R] | nd | 3 [R] | nd | 1 | 0 | 1486–1492 |
| Longair 2020 | 2 [R] | 2 | 2 | nd | 2–3 | 2–3 inferred | 3 | 2 | 1471–1477 |
| Brush 1976 | 1 | 3 | 1 | nd | 1 | nd | 2 | 1 | 1711–1717 |
| Müller and Müller 2009 | 2–3 | 2 | 1 | nd | 2 | 3 inferred | 3 | 1 | 1594–1600 |
| Laidler 1993 | 1–2 | nd | 1–2 | nd | 1 | nd | 3–4 | 1 | 1633–1638 |

What the table shows:
- The highest floor is 2: Mehra and Rechenberg, and Longair. Bailyn and Müller 2007 get 2 only at the top of their ranges.
- No book has a floor of 3. This agrees with the result of plan step 2: "first of its kind" is not refuted. It does not prove it: the scores are estimates, and 6 books of the step 2 list were not examined.
- The lowest axis is different from book to book: L for Truesdell and Kuhn, P for Hanlon and Coopersmith, W for Cercignani and Brush, S for Darrigol and Pais.
- I set the thresholds after I read these reports. The agreement with step 2 is thus not an independent test.

### Carroll Chapter 1

Unit scored: the file `book/chapters/ch01.html` of the Carroll project. I read it in full on 2026-12-09 as plain text (5,391 words, 39 display equations; script count). I did not derive a result again. I did not open a source. These scores are thus "read in the book, not checked".

| Axis | Score | What I found |
|---|---|---|
| P | 3–4 | 7 named statements (1 reconstruction, 1 lemma, 5 propositions) and about 10 more derived equations. Each one has a derivation in the text. I found no missing step by reading. The one measured finding (the Rubens and Kurlbaum row, section 1.1) has data and inference. It has no measurement equation and the text says "No uncertainty model for those percentages is being inferred". By rule (f) that is 2 gaps for that result. Score 4 if that result is not in the sample, 3 if it is. |
| E | 3 | Almost each claim about the past has a source number and a page or section. 6 of 8 sources are of the time. The notes give the type of the other 2. The chapter text and its notes have 0 word-for-word quotes (found by my full read of the chapter). The tie claims (Paschen wrote to Planck; Kurlbaum reported the measurements made with Rubens) are paraphrases. Score 4 needs a quote for each tie claim. |
| L | 0 | The chapter has no life event of a person apart from the papers. The last line sends the reader to a separate page: "Read Planck's life portrait". |
| T | 2 or more | 2 tie events, both in section 1.1: the meeting of 19 October 1900, and the letter from Paschen. Each is one clause. The one main person (Planck) has 2 tie events, thus `a` = 1. Count `b` (ties between chapters) cannot be measured on one chapter. The score is 2 if `b` < 0.5 for the book, and 3 or 4 if not. |
| W | 3 | 8 of 9 sections have people-content and science-content. The people-content is almost all "Planck's paper of this date did this". Forward links are in sections 1.1 to 1.5. Return links are in 1.1 and 1.2 only. |
| O | 4 | 1 forward use without a flag in 9 sections (the "Lummer–Jahnke formula" is used in section 1.1 and not given). One notation, with the relation to Planck's symbols. Problems with complete solutions. |
| S | not scored | Span is a property of a book. The Carroll specification gives one field from about 1900 to after 1973: that is score 3 if the book reaches it. |

Profile of the chapter alone: `P3–4 E3 L0 T≥2 W3 O4`. The L score of 0 is for the chapter file only: the Carroll project puts the lives on separate pages, and I did not read those pages. It is not a score of the Carroll project.

The chapter and its life page together: the page `book/lives/planck.html` has 5,983 words, 0 display equations and 17 opening quotation marks (script count; I did not read the page). I estimate about 1,000 words of people-content in the chapter. Then `c` is about 1,000 / (1,000 + 5,983) = 0.14, and W is 1 for this unit. L is not scored, because I did not read the page. The estimate is rough: the life page has links to 5 chapters, so it is not for Chapter 1 only.

What this test shows:
- The Carroll standard is high on P, E and O. This agrees with what it measures.
- It can be exceeded on L, T and W. The lives are on separate pages. The chapter joins the papers to the mathematics. It does not join the persons to the mathematics.
- It can also be exceeded on E by one point: a quote for each tie.
- The rubric gave the benchmark a score below 4 on three axes for certain (E, L, W). P is below 4 if the measured finding is in the sample. T is not fixed. Thus the top of the scale is not "what Carroll does".

## 2.9 Known weak points of the rubric

- T and O have the least test data (section 2.6).
- The low end of E is not tested by an examined book (section 2.6).
- The thresholds are my choices. A judge with different thresholds gets different scores near the limits.
- Two judges can disagree on what a "gap" is (P) and on what a "main person" is (L). The header must give the start level and the list of main persons to decrease this.
- W needs the judge to mark each sentence as people-content, science-content or neither. This is slow. The sample of 10 sections makes it possible.
- S is a size, not a quality. The rubric uses it because the kind of book is defined by its size ("epic").
- The rubric does not score prose style. I found no way to count it that is independent of L, T and W.
- The scores of the 17 books are estimates from web pages and reviews.

---

# Part 3. The design

Status: written on 2026-12-09 (fourth session). This is plan step 4. **The user accepted it on 2026-12-09 with the word "accept".**

Each target in this part is a **design target**. The evidence behind it is **not checked**: no source was opened in full. The counts come from the `N` and `E` arrays of `heat-atoms-network.html` (script counts of 2026-12-09). Items with the label "[recollection]" come from my general knowledge. I did not check them in a source.

Part 3 does not contain: the list of papers and results for each person (plan step 5), the chapter list (plan step 7), the title.

## 3.1 The targets in one table

| Axis | Target | State of the evidence now | Main mechanism | Condition for the target |
|---|---|---|---|---|
| **P Proof** | 4 | No derivation is written. | Two layers for each result; four items for each measurement; a second model derives each result first (3.6) | Step 6 finds the data tables of the original measurements. |
| **E Evidence** | 4 | 0 of the 60 map relations have a quote. 17 of the 48 personal relations have the label "document of the time" (12 of the 37 that are ties, section 3.8). | The evidence ledger and its gate (3.7) | Step 6 opens each source in full. |
| **L Lives** | 4 | No life is researched. | The life is in the episodes; one life sheet for each main person (3.5) | Step 6 finds documents for a mean of 3.5 marks or more. |
| **T Ties** | **3**. Score 4 is possible only after step 6. | `a` = 0.53 (range 0.44 to 0.56). Score 3 needs 0.5 and score 4 needs 0.8. `b` = 0.64 to 0.80 in a trial. | The tie ledger, the citation rule, the visitor rule (3.8) | Score 3: step 6 confirms the present ties with documents. Score 4: step 6 finds ties for 9 more main persons. |
| **W Weave** | 4 | — | The episode: situation, work, consequence in one section (3.4) | Each link needs a document. A reference in the later paper to the earlier paper is such a document. |
| **O Order** | 4 | — | Dependency list, flags, one notation, problems with solutions (3.9) | None. |
| **S Span** | 4 | A hole of 48 years is in the map: 1712 to 1760. The cross-overs are not checked. | Three fields with cross-overs; the hole is filled or the span starts at 1760 (3.10) | Each of the three fields has a cross-over with a document. The hole does not change the score. |

Target profile: `P4 E4 L4 T3 W4 O4 S4`. Floor: 3. The rubric says that a book is "of this kind" when its floor is 3 or more.

**T is the one axis with a target below 4.** The reason is the evidence, not the design. On the present evidence T is at the limit between score 2 and score 3: `a` is 0.53 and the limit is 0.5. Section 3.8 gives the numbers.

## 3.2 The story line

The book follows two questions and three groups of persons.

- **Question 1: how much work can heat give?** The engine builders ask it (Savery, Newcomen, Watt, Trevithick). Carnot makes it a theory in 1824. Thomson and Clausius make it the two laws of heat.
- **Question 2: what is matter made of, and can the atoms be counted?** The chemists ask it (Lavoisier, Dalton, Avogadro, Cannizzaro, Mendeleev).
- **The two questions become one.** If heat is the motion of atoms, then the laws of heat are laws about very many atoms (Clausius, Maxwell, Boltzmann, Gibbs), and heat measurements can count the atoms (Loschmidt 1865).
- **The joined theory fails in two places:** the heat capacity of solids and gases, and the radiation of a hot body. Planck 1900, Einstein 1907 and Nernst are the answers to those failures. The book ends at the Solvay conference of 1911, where chemists and physicists of heat are in one room. The Carroll book starts there.

The three groups are the three fields of axis S: engine builders, chemists, physicists of heat. The book does not give each field its own part. The chapters are in time order, and the fields alternate. A chapter where a person or a result goes from one field to another is a **cross-over chapter**. Examples from the map (not checked): Black and Watt; Lavoisier and Laplace with the ice calorimeter; Dalton as the teacher of Joule; Dulong and Petit; Regnault's steam tables; Loschmidt; Gibbs and Ostwald; Nernst and Einstein.

This story line is from my general knowledge. Step 5 (the list of papers) tests it.

## 3.3 The persons

**One list, not two.** The rubric counts "main persons" for axes L and T. In this book the main persons are the core persons. No second list exists.

| Level | Test | Life in the book | Proof in the book |
|---|---|---|---|
| **Core** = main person | The person published a quantitative argument or a measurement that the book reconstructs. | Full life: all 4 marks of axis L. | Complete |
| **Supporting** | The person acts on a core person in a tie event, or made an apparatus or a result that a core result uses. | The events that touch the story, each with a date and a source. | Complete, for each result that the book uses |
| **Brief** | The person is in one or two events. | One or two sentences with a source. | Complete, for each result that the book uses |

Rules:
1. **The level sets the depth of the life. It does not set the depth of the proof.** Each result that the book uses is proved in full, for a person of any level.
2. The test for "core" is the science test only. The number of ties of a person does not change the level. I do not remove a person from the core list to increase `a` or `m`.
3. A core person with few life documents stays core. The book says what was not found. That person loses the mark on axis L.
4. The draft split is in `HANDOFF.md`: 32 core map points, 17 supporting, 5 brief. Step 5 can add persons who are not on the map. Step 6 fixes the levels.

## 3.4 The unit of the book: the episode (axis W)

**The lowest-level section of the book is an episode.** The book has no section that is only life and no section that is only derivation. The book has no boxes, no appendices for derivations and no separate life pages.

An episode has three blocks, in this sequence:

1. **Situation.** A dated act of a named person gives the question, the data or the assumption. Example of the form: "In 1845 Thomson worked in Regnault's laboratory in Paris and searched for Carnot's book. He did not find it." Each claim has a source. Each tie has a quote. This block is the **forward link** of the rubric.
2. **Work.** The result, stated exactly, with its status label. Then the argument of the original paper, in the notation of the book, with each gap named. Then the modern proof, if the original has a gap. The proof is not interrupted by the story. A long proof stays in one episode.
3. **Consequence.** The next dated act that the result caused: a reply, an objection, a new measurement, a new post, a quarrel, a patent. Each claim has a source. This block is the **return link** of the rubric. It gives the question of a later episode, and the text names that episode.

Rules for the links:
- A link is a claim about the past. It needs a document as each other claim does (3.7). If no document shows that act A caused act B, the text gives the two dates and does not write "because".
- **"X read the paper of Y" is an act of work. It is a valid link. It is never a tie.** The text says so on the first occurrence: "No personal contact between X and Y was found."
- A lemma that the proof needs goes into the Work block of the episode that first uses it.

How this gives W4: each section has people-content and science-content, so `c` is near 1. Each section has a place for the two links. A link is valid only with a document, so `d` depends on the evidence gate (3.7). A reference in the later paper to the earlier paper is a sufficient document for a "use of work" link. The acceptance check (3.12) counts the two numbers on all sections of a chapter.

## 3.5 The lives (axis L)

The life of a core person is not in one place. It is in the episodes where the life reaches the work.

- **Entrance.** The first episode of a person gives the early life: family, money, training, the route to this work.
- **Working episodes.** Each one gives the events of that time: post, income, health, family, friends, opponents.
- **Exit.** The last episode of a person gives the late life and the death. If the death of a person causes an act of a different person, the exit is in that episode.
- A life event goes into the Situation block or the Consequence block of an episode. It does not need a causal link to the result. The text invents no motive and no cause.

Mechanisms:
- **The life sheet.** One working table for each core person: dated events, the source of each, and the episode where each event is. The table shows the 4 marks of the rubric (whole life, setback, change, stakes). An empty mark is a search task for step 6. If the search finds no document, the book says so.
- **The lives index.** A page at the end of the book. For each person it lists the episodes in time order, as links. It contains no text of its own. Thus it does not lower `c`.
- **Document images** (letters, title pages, drawings of apparatus) are in the episode that uses them. Each image has identity, date, holder and reuse status, as the Carroll specification requires. No generated image of a document.

L4 needs a mean of 3.5 marks. Risk [recollection]: few life documents are known to me for Clapeyron, Loschmidt, Dulong and Petit.

## 3.6 The proofs (axis P)

1. **Start level** (decided by the user): PhD-level mathematics and classical mechanics. The reader knows the names of the main laws. No proof uses that awareness.
2. **Each claim has a status label:** definition; model of the time; exact theorem with its conditions; approximation with its range; measured finding; historical claim; open or not found.
3. **Two layers.** Layer 1 is the original argument: the steps of the paper, with page numbers, in the notation of the book. Each gap is named at the step where it is. Layer 2 is the modern proof with each assumption stated. If the original argument is complete, layer 2 is not written.
4. **A theory that was later rejected** (example: heat as a fluid) is derived inside its model, with the label "model of the time, later rejected". The book states where and when it failed.
5. **A measured finding has four items:** the measurement equation, the data from the original paper, the inference, the uncertainty.
6. **Uncertainty for old data.** Many papers before about 1850 give no uncertainty. The book uses the first method in this list that the paper permits, and names the method:
   - (a) the uncertainty that the author gave;
   - (b) the scatter of the repeated values that the paper reports (standard deviation of the mean), with the label "modern estimate from the reported values";
   - (c) a bound from the smallest division of the instrument that the paper describes, with the label "bound from the instrument";
   - (d) a bound from the last digit that the paper prints, with the label "bound from the printed digits".
   The difference from the modern value is given on a separate line. It is not the uncertainty.
7. **A regularity with no derivation before 1911** (periodic law, valence) stays as data with the label "measured finding". No proof is invented.
8. **Forbidden:** "it can be shown", "see another book", a step left as an exercise, a number that the reader cannot compute again.
9. **Each printed number and each figure** comes from saved code that was run. The code is kept with the chapter.
10. **Independent check.** A reviewer on a different model derives each result first, without the text, and then compares. The statuses for proof, numbers, history and figures are kept separately. This is a method, not an axis. Its effect is found by the rubric in rule (d) of axis P.

## 3.7 The evidence (axis E)

**The evidence ledger** is one working table for the book. One row is one claim about the past. Columns:
- the claim, in one sentence;
- the class: act, date, tie, motive, quote, content of a paper, cross-over;
- the source, with original-language title, and the location (page, section, date of letter);
- the type: **D** document of the time, **R** later recollection, **H** historian's argument;
- the quote, word for word, in the original language, and the English translation with the name of the translator;
- the edition that was opened, and the status: opened in full, or not opened.

**The gate.** A claim goes into the text only if its row has a source and a location. A tie claim and a motive claim also need the quote. The same gate serves axis T: a tie is shown as an event only when its row has a quote.

In the text:
- Each claim about the past has a note number adjacent to it. The note shows the type letter (D, R or H).
- A historian's argument is given as such: "Cardwell argues that …". It is not given as a fact.
- If two accounts disagree, the text gives the two accounts and the source of each.
- If the search found nothing, the text says so: "No letter between X and Y was found." The chapter end lists these statements.

State now: the ledger starts from the 60 map relations. 0 have a quote. Of the 48 personal relations: 17 D, 7 R, 23 H, 1 catalogue record only. 8 relations have no source link (list in `HANDOFF.md`). For E4, half or more of the sampled sources must be type D. Each claim about the content of an original paper is type D, so this is possible. For the ties, step 6 must search the document behind each H row.

## 3.8 The ties (axis T)

**The rule of the user:** a citation is never shown as a relation. The design uses three classes for what joins two persons:

| Class | Definition | In the book |
|---|---|---|
| **Tie** | The two persons act on each other: teaching, employment, money, joint work, a visit, letters, a quarrel in person. A dispute in print is a tie only if it goes in the two directions: A writes against B by name, and B answers in a document. | Shown as an event: date, place, act, and a quote from the document. Counts for T. |
| **Judgement in print** | A writes about the work of B by name. B does not answer, or no answer was found. | An act of work of A. The text says "no answer was found". Does not count for T. |
| **Use of work** | A uses a paper, a table or a machine of B. | An act of work of A. The text says "no personal contact was found". Does not count for T. |

The 12 relations of type `cit` on the map are "use of work". They stay on the map with their dashed style. In the book they are links between episodes (3.4), not ties.

**The counts now.** I applied the three classes to the 48 personal relations of the map, from the map text only. No document was opened.

- **37 are ties.** Their labels: 12 D, 5 R, 19 H, 1 catalogue record only.
- **5 are not ties by their own map text:** Watt–Lavoisier ("indirect only"), Rumford–Lavoisier (Lavoisier died in 1794; the marriage of 1805 was to his widow), Dalton–Berzelius ("no meeting was found"), Cannizzaro–Meyer (Meyer read a pamphlet), Ostwald–Planck (Planck opposed a theory in print).
- **6 are not clear:** Watt–Cavendish, Watt–Davy (through Beddoes and Watt's son), Liebig–Mayer (an editor printed a paper), Mayer–Joule (a dispute that other persons fought), Cannizzaro–Mendeleev (Mendeleev heard a speech), Kekulé–Couper.

The rubric counts tie events. One relation can have two dated events. 8 of the 37 ties have two dated events in their map text (example: Joule and Thomson met in 1847 and published jointly in 1853).

- **`a` = 17 of 32 = 0.53.** This is the count of the 32 core map points that have 2 or more tie events in the 37 ties. Score 3 needs 0.5. Score 4 needs 0.8, which is 26 persons.
- Sensitivity: 14 of 32 = 0.44 if the two events must be with two different persons. 18 of 32 = 0.56 if the 6 relations that are not clear are ties.
- **Core persons with no tie event: 10.** Avogadro, Clapeyron, Rankine, Clausius, Maxwell, Loschmidt, Cavendish, Mayer, Cannizzaro, Planck.
- **Core persons with one tie event: 5.** Boyle, Laplace, Rumford, Dulong and Petit, Carnot.
- `b`: I made a trial grouping of the 54 map points into 25 groups. It is not the chapter list. 18 of 25 groups have a tie to a person of a different group: 0.72. With the 6 relations that are not clear: 20 of 25 = 0.80. If the book has three more chapters with no map person: 0.64 and 0.71. Thus **`b` = 0.64 to 0.80**. Score 3 needs 0.5. Score 4 needs 0.8.
- The groups with no tie to a different group in each count: Carnot with Clément and Clapeyron; Clausius with Rankine; Maxwell; Loschmidt; Planck. These are the chapters on the two laws of heat, on the theory of gases and on radiation. They have the most proofs and the fewest documented ties.

**Thus the target is T3, and the present evidence is at the limit.** `a` = 0.53 is one person above 0.5 (16 of 32 is 0.50; 15 of 32 is 0.47). If step 6 finds no document for the ties of two of the 17 persons, T is 2.

**The condition for T4:** step 6 finds two documented tie events for 9 more core persons. Search targets [recollection, not checked]: Maxwell–Thomson, Maxwell–Gibbs, Maxwell–Boltzmann, Rankine–Thomson, Clausius–Thomson, Loschmidt–Boltzmann, Planck–Boltzmann, Planck–Einstein, Nernst–Planck, Laplace–Berthollet, Rayleigh–Maxwell. The first search goes to Clausius, Maxwell and Planck, because the story line of 3.2 goes through them.

Mechanisms:
- **The tie ledger.** The rows of class "tie" in the evidence ledger. Each row has one or more events: date, place, act, quote. It starts from the 37 ties of the count above; the 11 other personal relations of the map are search tasks.
- **Events, not names.** The text does not write "A was a student of B" as a fact with no event. It shows the event: the year, the place, what A did, what the document says.
- **The visitor rule.** Each chapter has one or more tie events in which a person of a different chapter acts. If none is documented, the chapter says so at its end.
- **No tie found.** A core person with no documented tie is in the book with complete proofs. The text says "no tie found" and gives what was searched.

## 3.9 The order (axis O)

**The chapters are in time order.** The time order and the teaching order disagree in some places (example: engines worked for 100 years before the theory of heat existed). The design does not move the history. It uses these mechanisms:

1. **The dependency list.** The head of each chapter lists the earlier results and definitions that the chapter uses, with section numbers.
2. **The definition of the time.** If the persons used a quantity before its modern basis existed (temperature before 1848, heat before 1850), the book defines the quantity as they measured it, with the label "definition of the time". A later episode gives the modern definition and proves where the two agree.
3. **Flags.** A term, symbol or result that the text uses before its definition or proof has a note with the section where the definition or proof is. The target is zero forward uses without a flag.
4. **One notation.** One symbol has one meaning in the whole book. Each chapter end has a table: symbol of the book, symbol of each original paper.
5. **The register.** A working table of each term, symbol and result with the section of its definition or proof. A script compares the register with the text before a chapter is accepted.
6. **Problems with complete solutions** at the end of each chapter. No proof of the main text is left to a problem.

## 3.10 The span (axis S)

- **Years.** First main event: Boyle 1662 (map period 1; Boyle is in the draft core list). Last: Solvay conference 1911. `HANDOFF.md` says "from about 1690". The start year is not decided: it is 1662 if Boyle stays core.
- **The hole.** The map has no derived result and no main person from Newcomen's engine (1712) to Black (about 1760). That is 48 years. The rubric's limit is 25 years.
  - Candidates to fill it [recollection, not checked; step 5 decides]: Fahrenheit's thermometer scale (1724), Daniel Bernoulli's derivation of the gas law from moving particles (1738), Richmann's formula for the temperature of a mixture (about 1750). The intervals would be 12, 14, 12 and 10 years.
  - Bernoulli alone is not sufficient: 1712 to 1738 is 26 years.
  - If the hole stays, the counted span is 1760 to 1911 = 151 years, and the chapters before 1760 are a prologue.
  - **The hole does not change the score.** Score 4 needs 75 years or more, two or more fields, and a cross-over for each field.
- **Fields: three.** Engine builders, chemists, physicists of heat. The map has only two field letters; step 5 assigns each person.
- **Cross-overs.** The map marks 18 of 54 points as "worked in both", 14 of them core. That mark is for two fields (heat and steam; atoms and chemistry), not for the three fields of this design, and it is not checked. S4 needs one or more cross-overs with a document for each of the three fields. Each cross-over that the book claims is a row of the evidence ledger (rule 1 of the user).
- No documented tie joins Savery or Newcomen to a scientist (Gap 1). The book says so. The persons of the filled hole can have no tie to the engine builders: the relaxed rule 2 permits this.

## 3.11 The chapter template

1. **Head** (short, not a section): years and places; the persons with their levels; the question of the chapter; the dependency list; the results that the chapter proves, each with its status label.
2. **Episodes** (the sections): each one has situation, work, consequence (3.4).
3. **Chapter end** (reference matter): the notes with sources, types and quotes; the notation table; the list "not found"; the problems; the complete solutions.

A chapter has one question. The first episode takes the question from the Consequence block of an earlier chapter. The last episode gives a question to a later chapter.

Methods that are not axes:
- Independent check by a different model (3.6 rule 10; for history: the reviewer opens the source and compares the quote).
- Numbers and figures from saved code (3.6 rule 9).
- Format: dark HTML with MathJax, numbered equations, one file for each chapter, as in the Carroll project.

## 3.12 The acceptance check for one chapter

A reviewer on a different model scores the chapter. Counts on all sections replace the samples where a script can count.

| Axis | Check on the chapter | Pass |
|---|---|---|
| P | Each result: derivation present, gaps counted by rules (a) to (g); 3 results derived again | `r` = 1, `g` = 0 |
| E | Each claim about the past against its ledger row; 5 sources opened | The conditions of score 4 |
| W | `c` and `d` on all episodes | `c` ≥ 0.8, `d` ≥ 0.8 |
| O | Forward uses without a flag, on all episodes; notation table; solutions | `u` < 0.5, yes, yes |
| T | The visitor rule | One or more tie events with a person of a different chapter, or the statement "none found" |
| L | For each core person whose exit is in this chapter: the 4 marks | Each mark has an event in the text, or the statement "not found" |
| S | Not checked on a chapter | — |

A chapter passes with P4, E4, W4 and O4. T and L are properties of the book. The chapter check records their counts, and the book-level values `a`, `b` and `m` are computed again after each chapter.

## 3.13 Where the design exceeds the Carroll standard

| Axis | Carroll Chapter 1 (section 2.8) | This design |
|---|---|---|
| L | 0 in the chapter; lives on separate pages | The life is in the episodes |
| W | 3; return links in 2 of 9 sections | A return link in each episode |
| T | 2 tie events, each one clause | Each tie is an event with a quote; a visitor in each chapter |
| E | 3; no word-for-word quote | A quote for each tie and each motive |
| P | 3–4; the measured finding has no uncertainty | Four items for each measurement, with a stated method for the uncertainty |
| O | 4 | Same mechanisms |

## 3.14 What can make a target fail

1. **T:** `a` is 0.53 against a limit of 0.5, and no tie has a document yet. If step 6 does not confirm the ties of two of the 17 persons, T is 2 and the floor is 2. If step 6 finds no ties for Clausius, Maxwell, Planck, Rankine, Clapeyron and Loschmidt, T cannot be 4. This is the largest risk to the floor.
2. **E:** letters are in archives that I cannot open. Then a tie has no quote and cannot be shown as an event. This lowers T also.
3. **L:** few life documents for some core persons.
4. **P:** the data table of an old measurement is not available. Then that measured finding has a gap.
5. **Size:** 32 full lives and complete proofs over about 250 years. The Carroll project has 649,406 words for one field. No length limit is set for this book.

## 3.15 Open points for later steps

- Step 5: the list of papers and results for each core person; the three-field label of each person; the candidates for the hole; persons who are not on the map.
- Step 6: map corrections to check against documents: the 5 relations that are not ties by their map text and the 6 that are not clear (3.8). The map file is not changed in this step. The documents and quotes for the 48 personal relations; the 8 relations with no source link; the search targets of 3.8; the life sheets.
- Step 7: the chapter list; the overlap with Carroll chapter C01 at Planck 1900 and Einstein 1907.
