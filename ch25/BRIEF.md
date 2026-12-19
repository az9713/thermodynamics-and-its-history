# Chapter 25 brief

Write the chapter as history and a graduate science text, using the technical and historical contracts in `BOOK-SPEC.md`, the episode order in `CH25-PLAN.md`, and the local notation and joins in `CH25-FRAME.md`. The central action is a change in what a table does. At first it groups existing observations. Later its empty places pose quantitative tests to other experimenters.

Read the relevant sections of `EVIDENCE.md` Part 29 or the four reports under `.ignore/step6/ch25/`. The evidence in the reports has page and viewer-index locations. The cache is `~/AppData/Local/Temp/claude/s/ch25/`. Each report's page map leads to its files. Run the relevant checks from `code/ch25/step6-checks/` and your own episode checker before handing over. Use a short original-language quotation checked on an image, a translation and a page citation for each personal tie used in the text. Name the type of evidence (Type D for a document of the time, Type R for later recollection, Type H for a historian's account). A judgment about a paper is evidence of a printed response. A letter requires evidence of a personal act.

Use the papers and minutes to establish a dated situation. Use reported recollections with attribution. Include the algebra and experimental inference in that situation and close by making the next open question concrete. Use the headings Situation, Work, Consequence and Notes. Each note must carry a type or “Not a claim about the past”. Cite laboratory figures by original publication, page and edition read. Cite historical names and dates by documentary source. Avoid internal file names in the reader text.

## Source and data conflicts

- The sheet and its attribution to 17 February OS, the meeting on 6 March OS, and the German abstract belong to separate events.
- The German and Russian 1869 versions differ in wording and in entries. The 1889 lecture is later testimony. Preserve the difference between the three records.
- Keep ordinals, counts of occupied cells, counts of element symbols, and values of atomic weights distinct. In particular, 66 printed cells include four anonymous numbers and one double entry.
- Newlands's 1864 value 73 survives in the 1884 reprint consulted in OCR. Treat the 1866 Chemical Society discussion as a documented encounter among participants. Characterizations of the reception require their own evidence.
- The K68 reprint of Meyer and Mendeleev supplies image readings. The earlier Annalen readings in the existing reports came from HathiTrust text view. Keep the editions distinct in each note.
- The gap weight and a numerical estimate produced by an explicit interpolation model are two different data columns. Mendeleev supplied a chemical judgment involving several analogues.
- Gallium 4.7 and 5.935 are separated by two published determinations. Predictions 6.0 and 5.9 are from different publications. Use true mass, density, temperature and chemical-form units from each print.
- In the germanium comparison, 1.9 at 0 °C and 1.887 at 18 °C are measurements or predictions with different reference conditions. The 100 °C estimate was qualified in the prediction. Preserve 86 °C and the difference of 14 °C.

## Deliverables

Write one file per episode, `ch25/ep251.md` through `ch25/ep258.md`, and its numerical and calendar checks as `code/ch25/ep25k_*.py`. Every script must end in PASS on the checked cases. The script reproduces any new numeric claim in the episode. Put remaining source gaps in the notes and flag them for assembly. Add public-domain images in the figure stage after recording provenance in the manifest.
