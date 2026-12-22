# Chapter 34 repairs, part 3 (34.7, 34.8, end matter, figures)

One line for each review item: review, number: status (line). A1, A2 = REVIEW-A1/A2; B1, B2, B3 = REVIEW-B1/B2/B3. "fix-1" and "fix-2": the item is in a file of that agent; see FIXES-1.md and FIXES-2.md.

## REVIEW-A1

- A1 to A5: fix-1
- A6 unit of c_2 in the symbol table: done (END-MATTER.md:16)
- A7: fix-1
- A8, A9: fix-2
- A10: fix-1
- A11: fix-2

## REVIEW-A2

- A1 (34.363): done: derivation with cos and projected area F; integral over the strip gives F/f = 1.0052; added that p. 750 gives F in closed form and writes this as equation (2) (ep347.md:50)
- A1, found in the test: p. 750 says the point-source error of the diaphragm is below 1 per mille; an integral over disk and strip gives 0.27 percent; stated in the text (ep347.md:61)
- A2 ratio q: text fix-2; symbol table done (END-MATTER.md:65)
- A3 premises of the pair count: done; largest division points to 34.5 part 9; the gas side is stated as an assumption, not as "as the largest row does in 34.5", because 34.5 shows no such thing for rows (ep348.md:90)
- B1 to B4: fix-2
- B5 7.062, print 7,061: done (ep347.md:170, :228)
- B6 0.07826: done (ep347.md:253)
- B7 0.45 and 0.49 percent: done (ep347.md:114, :296)
- B8 printed a and b give 0.9511: done (ep347.md:288)
- B9, B10: fix-2
- B11 alpha/e = 4.30: done (ep348.md:184)
- B12 caption of Fig. 34.36: done, one edit with B3 N8 (add_figures.py:145, FIGURES.md:114)
- B13 caption of Fig. 34.28, (34.301): done (add_figures.py:136, FIGURES.md:84)
- B14 radiation energy held apart: done (ep348.md:89)

## REVIEW-B1

- B-1 and items 1 to 6: fix-1
- 7 caption of Fig. 34.5: done; wording is "falls short of the observed intensities by 40 to 50 percent of their value", because p. 171 gives the difference as a percent of the observed value (MANIFEST.md:19)

## REVIEW-B2

- B1: fix-2
- B2 caption of Fig. 34.27: done, no month of issue (MANIFEST.md:56); sentence in 34.6: fix-2
- N1, N2: fix-2
- N3: text fix-2; captions of Figs. 34.17 and 34.19 need no change
- N4 to N14: fix-2

## REVIEW-B3

- B1 caption of Fig. 34.42: done (MANIFEST.md:76)
- B2 Jaeger and Diesselhorst: done, with 4.30 in place of 4.31 (A2 B11); footnote on p. 577 viewed (ep348.md:184)
- B3, B4 chapter head: sent to fix-1; the new text is in CH34-FRAME.md:5, :15
- N1 Richarz: done (ep348.md:206)
- N2 "more direct methods": done (ep348.md:206)
- N3 Nobel lecture and the explanation on k: done; checked in the machine text of the book; note 348-17 now names p. 148 (ep348.md:210, :218)
- N4 condition on the Meyer finding: done (ep348.md:222)
- N5 other error sources: done; "name", not "examines", because the paper treats two of them in another place; new note 347-20 (ep347.md:101, :348)
- N6 "Not found": done (END-MATTER.md:114)
- N7: 34.6 sent to fix-2 (done, ep346.md:237); head sent to fix-1 (done, CH34-FRAME.md:13)
- N8 captions 34.36 and 34.27: done (see above)
- N9 (34.378), (34.421), (34.424): done (ep347.md:285, ep348.md:24, :52); (34.245), (34.253), (34.254), (34.304), (34.311): fix-2
- N10 three Guttstadt plans: not placed, as decided. Reichsanstalt: not placed in 34.7; the one cleared picture in ch31 to ch35 (postcard of 1913) is already Fig. 33.23

## Other points of the task

- From fix-2: "Not found", January 1901, aligned with 34.6 part 7 (END-MATTER.md:113). No file of this part repeats the old heading of 34.6.

- Copyright sentences in captions: none found in add_figures.py or in the captions of chapter34.md.
- chapter34.md and chapter34.html: not touched; they need the rebuild.

## Checks

- ep347_constants.py (new assertions), ep348_atoms.py (new assertions), solutions.py, figures.py, tag_check.py: PASS. figures.py was run into a scratch folder; its 10 drawings are byte-identical to ch34/fig.
- All 42 figure anchors of add_figures.py still occur in the section files.
