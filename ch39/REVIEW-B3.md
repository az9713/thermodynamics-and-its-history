STATUS: COMPLETE
**Verdict: repair needed. Blocking: 2 (items 8, 9). Non-blocking: 22.** Item 1 (Ehrenfest) is the most important of the non-blocking items.

# Chapter 39, review B3 (history, thread, page): 39.8, 39.9, thread of the whole chapter, look of the page

Line numbers: section file first, then `chapter39.md` ("ch"). The section-file lines are the reference: ep396.md, ep397.md and two scripts changed during this review (not by this reviewer), and the ch lines are from the earlier build.

## 39.8

### Non-blocking

**1. Ehrenfest's result on the finite total is missing.** ep398.md:7 (ch 2210); part 6, ep398.md:84 (ch 2292); theorem 2, ep398.md:108 (ch 2316); table row, ep398.md:205 (ch 2428).
- What is wrong: ch39 does not name Ehrenfest. The text gives theorem 2 (a finite total requires a point weight at zero) only as Poincaré's, under "Whether they are necessary was open". A reader is likely to infer that the result was first obtained in December 1911. The text claims nothing for others and states no priority in words (searched ep398.md for others, independently, also found, same result, first).
- Evidence (page images opened): P. Ehrenfest, "Welche Züge der Lichtquantenhypothese spielen in der Theorie der Wärmestrahlung eine wesentliche Rolle?", Annalen der Physik 36 (1911), pp. 91–118, "Eingegangen 8. Juli 1911" (p. 118). §14 I (pp. 109–110): B) "Der eine Energiewert E=0 besitzt eine Wahrscheinlichkeit von derselben Größenordnung, wie im übrigen nur ein ganzes endliches Intervall von Energiewerten"; a fall not weaker than αν³e^(−hν/kT) requires G(E/ν)=0 for 0<E<hν. Beispiel III (p. 109) gives other weights that run like Planck's law at both ends. The premises differ from P1–P5: a weight independent of T and slow compression of radiation, no collisions. The text layer of the memoir does not hold "Ehrenfest"; the note of 4 December was not searched.
- Class: no false sentence. "Was open" is about equal steps, which Ehrenfest does not prove. An omitted relevant fact.
- Replacement. In ep398.md:7 replace "Whether they are necessary was open." with:
  "Whether they are necessary was only partly known. In a paper received by the *Annalen der Physik* on 8 July 1911, Paul Ehrenfest had asked which features of the quantum hypothesis the radiation itself requires. With a weight that does not depend on the temperature, and with the behavior of radiation under a slow compression, Ehrenfest found that a curve that falls fast enough for the total energy to stay finite requires a finite chance of the energy zero, and that a curve that falls as steeply as Wien's requires zero weight between 0 and $h\nu$. Ehrenfest also gave weights other than Planck's that behave as Planck's law does at both ends of the spectrum.[^398-21]"
  Add after the statement of theorem 2 (part 6): "The need for a point at zero had already been printed by Ehrenfest, from other premises (Situation)."
  New note: "[^398-21]: Type D. P. Ehrenfest, “Welche Züge der Lichtquantenhypothese spielen in der Theorie der Wärmestrahlung eine wesentliche Rolle?”, *Annalen der Physik* 36 (1911), 91–118, §14, [pp. 109–110](https://archive.org/details/sim_annalen-der-physik_1911_36_11/page/n120)." (Renumber if 398-21 is in use.)

**2. ep398.md:9 (ch 2212).** "Nernst had passed on certain suggestions" and "and the answer had to be negative". Memoir p. 5: "M. Nernst m'avait communiqué certaines suggestions" (Nernst's own, not passed on) and "je dois dire tout de suite que j'ai été conduit à répondre négativement à la question posée par l'éminent physicien". Replace with "Nernst had given Poincaré certain suggestions" and "and Poincaré says at once that the work led to a negative answer to Nernst's question."

**3. ep398.md:5 (ch 2208).** Nernst's own caveat on p. 453 is missing; "M. Poincaré partage le même avis" answers it. Add after the sentence on Nernst's proposal: "Nernst added that one meets very great difficulties in trying to develop a new mechanics on such a basis."

**4. ep398.md:177 (ch 2400).** The quotation "Der Widerspruch … ist evident" stops before Planck's limitation on p. 643 (the contradiction is somewhat softened because equation (2) is used only for the mean energy). Add after the translation: "Planck adds that the contradiction is somewhat softened, because equation (2) is used only for the mean energy."

**5. ep398.md:196 (ch 2419).** From p. 653 the words "und auch die Quelle der radioaktiven Wirkungen bildet" are left out. Add after the sentence that reports p. 653: "Planck counts this remainder with the “latent” energy, which in the same words is also the source of the radioactive effects."

**6. ep398.md:207 (ch 2430).** "Both rest on exchange by collisions": the note (p. 1107) also says that the particular hypotheses made to simplify "ne sont pour rien dans ce résultat", without proof. Add: "The note says that the special hypotheses made for simplicity play no part in the result; it does not prove this."

**7. ep398.md:215 (ch 2438).** "under the same page": the question is on p. 451, the footnote on p. 453. Replace "finds a question in the discussion and, under the same page, part of an answer that came later" with "finds the question on p. 451 and, at the foot of p. 453, part of an answer that came later".

## 39.9

### Blocking

**8. Solvay's final address is cut so that its meaning changes.** ep399.md:82–84 (ch 2531–2533), line 86 (ch 2535), line 5 (ch 2444).
- What is wrong: the quotation stops at "la voie franche et nette". The sentence goes on: the way is the way to Solvay's own goal, not a way out of the difficulties of the council. The praise of the results before it is left out. "Solvay: that the general difficulties are not settled" repeats the cut. Line 5 says the pages print "no list of experiments", but p. 456 prints Solvay's wish for experiments.
- Evidence (page images pp. 455–456 opened): "Mais malgré cela, Messieurs, et malgré les beaux résultats obtenus par le « Conseil », vous n'aurez pas tranché les difficultés générales de l'heure présente, ni surtout indiqué la voie franche et nette qui conduit à la détermination exacte calculée des éléments primordiaux très simples, en fonctionnement simple, que le philosophe entrevoit comme constituant cet univers actif, également simple en son intégralité, vers lequel est dirigée mon étude personnelle".
- Replacement quotation: the sentence above, from "Mais malgré cela" to "mon étude personnelle".
- Replacement translation: "In this book's translation: but in spite of that, gentlemen, and in spite of the fine results obtained by the council, you will not have settled the general difficulties of the present hour, nor, above all, shown the open and clear way that leads to the exact calculated determination of the very simple primordial elements, simple in their working, that the philosopher glimpses as making up this active universe, also simple as a whole, toward which my own study is directed."
- Add after the sentence on 1913: "Solvay also expressed a wish, on p. 456, for experiments on the origin of the energy of Brownian motion and of radioactivity. Solvay was firmly of the view that this energy comes from the outer medium and not from the bodies themselves."
- Line 86: "Solvay: that the results are fine, that the general difficulties are not settled, and that Solvay's own convictions are unchanged."
- Line 5: replace "and no list of experiments to be made" with "and no program of experiments agreed by the members".

**9. Langevin is made to say that the known theory has Nernst's law.** ep399.md:76 (ch 2525).
- What is wrong: "The electromagnetic theory already has a mass that varies in the way that Nernst proposed." Nernst's law (pp. 452–453) has its own form and a new natural constant α. The print says "analogous", not the same.
- Evidence, p. 454: "une variation de la masse analogue à celle que propose M. Nernst".
- Replacement: "The electromagnetic theory, Langevin said, already has a variation of mass analogous to the one that Nernst proposes."

### Non-blocking

**10. Caption 39.39.** ch 2507 (alt), 2508; source `code/ch39/add_figures.py:25–26`. "the calculation failed": the footnote on p. 453 says the calculations "m'ont conduit à un résultat négatif". Replace with "Poincaré agrees to try Nernst's way first; the note at the foot of the page adds that calculations made later led to a negative result."

**11. ep399.md:17 (ch 2461).** "Poincaré made a second remark": it is the second paragraph of the same intervention on p. 451. Replace with "In the same intervention Poincaré went on:".

**12. ep399.md:9 (ch 2448).** "After the end of the meeting it sets out, question by question, what the thirty-nine chapters have shown" cannot be read, and the table cites no section of Chapters 2–9, 12, 13, 16, 19 or 23. Replace with "It sets out, question by question, what the book has shown for the main questions as they stood after the meeting, and by which kind of proof."

**13. ep399.md:124 (ch 2578).** "and not further" reads as a statement about the whole science. Replace the sentence with "This book has proved its volume correction for hard spheres at low density, and not further."

**14. ep399.md:128 (ch 2582).** "92 rows of a table": the rows are in the several tables of the letter (§21.3): write "92 rows of the tables". "tellurium, at 128": §25.3 prints "Te = 128?" with Mendeleev's question mark: write "tellurium, at 128 with Mendeleev's question mark".

**15. ep399.md:173 (ch 2632).** "The alpha particles of §37.8 come from the other world." The metaphor is Curie's and is not attributed here. Replace with "The alpha particles of §37.8 belong to what Curie there called a world apart."

**16. Note 399-26, ep399.md:290 (ch 3368).** The quoted sentence "between 4°,21 K. and 4°,19 K. …" is on p. 821, not p. 820. Replace "the values on [p. 820](…n271), the question of Langevin on [p. 821](…n272)" with "the figure on [p. 820](…n271), the quoted sentence and the question of Langevin on [p. 821](…n272)".

**17. Prizes in part 11.** ep399.md:181 (ch 2650) and 187 (ch 2656). The part gives the later or same-year prizes of Curie, Onnes, Nernst, Perrin and the prize of Planck, but not of Wien or Einstein. Evidence, api.nobelprize.org: Wien, Physics 1911 (awarded November 1911); Einstein, Physics 1921 (awarded 1922). Notes 399-17 and 399-25 already cite the two prize pages; only the text lacks the prizes. Line 181: replace "Wilhelm Wien died in Munich on 30 August 1928" with "Wilhelm Wien, who received the Nobel Prize in Physics for 1911, died in Munich on 30 August 1928". Line 187: replace "Albert Einstein died in Princeton on 18 April 1955." with "Albert Einstein, who received the Nobel Prize in Physics for 1921, died in Princeton on 18 April 1955." No new note.

**18. "Which constant?"** ep399.md:103 (ch 2552), and the box in Fig. 39.40 (`fig/question-map.svg`). The question has no sense alone, and in the figure nothing says which constant. Replace in both with "Which constant fixes an equilibrium?" (The source of the figure label was not found by a search of `code/ch39/*.py` for these words.)

## Thread of the whole chapter

Each section takes up the question at the end of the one before: 39.1 to 39.7 do, and 39.8 to 39.9 does. Chapter 38 leads to the chapter head (ch38/ep389.md, last part): pass. The repeated dates of the sessions at the start of 39.3 to 39.7 follow ch39/BRIEF.md line 20; not counted as an item. The head is true except for items 19 to 21.

### Non-blocking

**19. Head question.** ch 7. "What do the chemists and the physicists of heat agree on…": no section answers about chemists against physicists, and BRIEF.md line 44 says "No camps". Replace with "What was known of heat and matter when the council met at the end of 1911, and what was open?" (`CH39-FRAME.md`, head.)

**20. Head, Nernst and Poincaré.** ch 15; `CH39-FRAME.md:21`. "Nernst passed on a suggestion … Poincaré later wrote that it had decided the work": the suggestion was Nernst's own, and "m'ont déterminé à entreprendre ce travail" means that it led Poincaré to take up the work. Replace with "At Brussels Walther Nernst gave Henri Poincaré a suggestion for escaping the quanta, and Poincaré later wrote that this suggestion had led to taking up the work (§39.8)."

**21. Head, last paragraph.** ch 17. "the questions of the thirty-eight chapters before this one": see item 12. Replace with "the main questions of the chapters before this one".

**22. 39.7 to 39.8, and told twice.** ep398.md:5 (ch 2208), ep399.md:5 (ch 2444). 39.7 ends on "another weight"; 39.8 starts on differential equations, not at its dated act (BRIEF.md line 20), and on the same four pages with which 39.9 then starts. Add as the first sentences of 39.8: "On 4 December 1911 the Academy of Sciences in Paris received a note by Henri Poincaré that answers this question. The work had begun with a discussion at Brussels." (The mercury curve is told in §39.7 and again in the Consequence of 39.9 with new dates; no change asked.)

## Page, captions, images

**23. Caption 39.38.** ch 2457 (alt), 2458; source `ch39/img/MANIFEST.md:89`. "Poincaré and Brillouin on what the new researches put in question": Brillouin's part of p. 451 is about discontinuity. Replace with "The closing discussion opens: Poincaré on what the new researches put in question, and the start of Brillouin's summary." (non-blocking)

**24. Caption 39.16.** ch 1094; source `code/ch39/add_figures.py:86`. The four level lines carry numbers only, and neither picture nor caption says whose they are. Replace "four other values of the charge drawn as level lines" with "four other values of the charge from the table of §39.4, drawn as level lines". (non-blocking)

## Points asked, and what was found correct

- 39.8, Nernst's suggestion and Poincaré's words: quotations and translations agree with pp. 451–453.
- 39.8, note of 4 December 1911 and memoir of January 1912: dates, quotations, translations and page numbers agree, except items 2 to 7. Planck's paper: dates and quoted words agree (items 4, 5).
- 39.8, answers of Jeans and Planck: the chapter reports none. ep398.md and the memoir do not name Jeans. The scan text of the whole Annalen issue 37/4 holds no "Poincar". No claim in the text needs a correction.
- 39.8, others who found the same: see item 1 (Ehrenfest).
- 39.9, order of speakers (seven remarks, four persons) and the quotations of Poincaré, Brillouin, Langevin, Lorentz (p. 8), Planck (p. 108), Sommerfeld (p. 316), Curie (p. 385): agree, except items 8 and 9. Perrin's "67, perhaps 3 percent" agrees with p. 248; the discussion on pp. 251–253 has no dispute on the existence of molecules.
- Onnes, 25 November 1911: communication date and quoted words agree; 22, 31 and 257 days are correct.
- Deaths and stated prizes in part 11 agree with the reference pages (Solvay: Wikipedia, 26 May 1922, Ixelles).
- Tone of the exits: dates and facts, no praise or drama: pass.
- Later knowledge: marked (the sentence on the atom of 1913; part 11 by its title): pass.
- Last page: Boyle, p. 60 (stairs) and p. 62 (quotation) agree.
- Scan links in notes 398-* and 399-* and captions 39.34, 39.38, 39.39, 39.44, 39.45: the /page/nN numbers give the printed pages named.
- Search of ch 2204–2720 and notes 398/399 for OCR, ledger, frame, agent, .py, .md, British spellings: no hit.
- Page: `render_check.py` passes at 1400, 768, 390 px (46 images, none broken, no math errors). All 46 figures viewed at 390 px, and at 1400 px (Fig. 39.40 cropped at 1400; seen whole at 390). No label on a curve and no wrong placement seen. Page scans are not legible in the column and need the click to the full image: same style as earlier chapters.
- Table of 39.9 at 390 px: 352 of 352 px, no sideways scroll. Some other tables scroll sideways (accepted).
- Question map at 390 px: the smallest lines are about 8.5 px (scale 0.085 in a viewBox of width 345.6, shown at 352 px).

## Not checked

- Langevin's arrest in October 1940 (the reference site answered 403; not retried by another route).
- Agreement of ch39 with EVIDENCE.md PART 44 as a whole. (One spot check: EVIDENCE.md:110884 quotes Solvay with the same cut, so item 8 starts there; correct it too.)
- Scan links for the portraits (Figs. 39.41, 39.43) and in sections other than 39.8 and 39.9.
- Image rights beyond the entries of img/MANIFEST.md.
- Whether Jeans or Planck answered Poincaré after January 1912.
- Ehrenfest: only pp. 91, 109, 110, 116–118 seen as images; the rest by scan text in part. Whether Poincaré knew the paper.
- The Collected Papers of Einstein.
