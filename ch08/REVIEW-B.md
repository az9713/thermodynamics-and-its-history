# Review B of chapter 8 (reviewer V-B, independent)

Files read: `ch08/chapter08.md` (commit 25bcbda), `ch08/BRIEF.md`, `ch08/img/MANIFEST.md`, the end of `ch07/chapter07.md`, `PIPELINE.md` (stage V, W1b), `BOOK-DESIGN.md` Part 2, `ch06/REVIEW-B.md` (form).
Sources used: `EVIDENCE.md` PART 13, `LEDGER.md` from line 8377, `LIVES.md` part 3 to 5, archive.org page images (Phil. Trans. 87 pp. 233; 88 pp. 87, 93, 99; Davy 1799 p. 19 and the Addenda; Ellis pp. 241, 548, 564; Guizot p. 418), the Commons and Library of Congress records of the images.
Method: I reran the four `code/ch08` check scripts (all print PASS). I recomputed 69 weekdays (69 of 69 agree). I compared about 17 quotations and numbers on page images. I read §8.1 to §8.6, §8.7 (first part), §8.8, §8.9, and about 20 notes. I did not read every note and every problem line (see section 6).

## 1. Verdicts

| Axis | Score (0 to 4) | Reason |
|---|---|---|
| E evidence | 3 | Text, quotes and numbers check out. Two caption facts do not (B1, B2). |
| T ties | 4 | Ties are dated and typed; the Blagden end date is in non-blocking item N4. |
| L lives | 4 | Each of the four lives has marks, dated rows and a Not found list. |
| W weave | 3 | The four marks join the text, but the joins to chapter 7 and chapter 9 are thin (N3). |
| O order | 4 | Units, notation, problems and solutions agree with the text. |
| Reader surface | 2 | Working-process words in 7 places (B3). |

Verdict: FAIL. Blocking defects: 3 (B1, B2, B3). Each fix is a text replacement. No section needs a rewrite.

## 2. Axis E checks

Usual stories tested against the text. All four are handled correctly.

| Story | What the chapter does | Result |
|---|---|---|
| Rumford "measured the mechanical equivalent" | Gives the 1798 paper's counts (2 h 30 min, "one horse") and says it prints no force, work or ratio. Gives the 1034 foot-pounds as Joule's of 1849 to 1850 (§8.9, (8.361)). | Pass |
| Rumford or Davy "disproved caloric" | Reports Rumford's argument on capacity (p. 87, image compared: 837 grains, 1/948, 66360 degrees) and says it is an argument against one supposition. Does not say "disproved". | Pass |
| Davy's ice "in a vacuum" | Quotes Davy p. 19 ("a vacuum nearly perfect was, I believe, made"), image compared. Says the vacuum is Experiment III and that the story of ice rubbed in a vacuum has no print earlier than Joule's in the record read. | Pass |
| The marriage and the separation | Gives 24 Oct 1805 and 22 Oct per Guizot (p. 418, image compared), 30 June 1809 with one source, and says the civil act and the deed were not found. No motive is invented. | Pass |

Quotation spot-check (page images):

| Item | Place | Result |
|---|---|---|
| Rumford on Lavoisier and caloric | Phil. Trans. 87 p. 233 | Agrees with the chapter |
| 837 grains, 1/948, 948 and 66360 degrees | Phil. Trans. 88 p. 87 | Agrees |
| Pp. 93 and 99 of volume 88 | Phil. Trans. 88 | Agree |
| Davy "nearly perfect", "Caloric then was collected by friction" | Davy 1799 p. 19 | Agrees |
| Ellis pp. 241, 548, 564; Guizot p. 418 | images | Agree |

The automatic quotation matcher gave 319 unmatched strings. Most are mispaired quotation marks, readings of page images that are not in EVIDENCE, or the chapter's own translations. I did not count these as defects. I relied on the image comparisons above.

Image licence check (W1b: public domain only; no CC BY, BY-SA, BY-NC, CC0; no jstor-* scan):

| Image | Basis today | Result |
|---|---|---|
| Gainsborough, Fogg 1783 | Commons "Public domain" | Pass |
| Kellerhoven profile | Commons "Public domain" (PD-Art) | Pass; caption error B2 |
| Woburn, Boston Public Library, 1930 | Commons "Public domain" | Pass; see N2 |
| Woburn, HABS 1940 | Commons "Public domain" | Pass |
| Gillray 1802 | Commons "Public domain"; LoC "No known restrictions on publication" | Pass; date error B1 |
| Lawrence 1821 (RS.9343) | Commons "Public domain" | Pass |
| Pickersgill copy 1831 (RIIC 0061) | Commons "Public domain" | Pass |
| Tab. IV plate (archive.org `philtrans03748212`) | Public Domain Mark; no notice | Pass |

No jstor-* image is used as a figure. No CC licence appears in any caption.

## 3. Blocking defects

### B1. Fig. 8.9: the date of the imprint is 23 May 1802, not 25 May (line 512; `ch08/img/MANIFEST.md` line 53)

The caption says the imprint reads "Pub. May 25, 1802" and that the date is "16 days after Rumford left England on 9 May 1802". The LoC record (LCCN 94509819, item 94509819) reads "Pubd. by H. Humphrey, 1802 May 23d." At 1536 pixels the digit after "May" is a hand-cut figure that I cannot settle by eye, so the caption cannot say "seen on the page image" for 25. 9 May to 23 May is 14 days; 9 May to 25 May is 16 days. The caption states a figure that the record contradicts.

Old (line 512):
`the imprint at the lower right reads "Pub. May 25, 1802" (seen on the page image), 16 days after Rumford left England on 9 May 1802 (§8.6).`

New:
`the imprint at the lower right gives the day of publication as 23 May 1802 (the Library of Congress record reads "1802 May 23d."; the figure on the image is small and was not read with certainty), 14 days after Rumford left England on 9 May 1802 (§8.6).`

Also change `ch08/img/MANIFEST.md` line 53 to the same date. The 14-day interval is 23 May minus 9 May.

### B2. Fig. 8.1: the holder of the Kellerhoven image is stated on the Commons page (line 19; `ch08/img/MANIFEST.md` line 26)

The caption says "the holder is not stated". The Commons page for the file names the National Portrait Gallery, London (NPG 1332, "Purchased, 1902") as the holder. A caption must give the holder when the source gives it.

Old (line 19):
`the holder is not stated, and the Commons page carries the usual note`

New:
`the Commons page names the National Portrait Gallery, London (NPG 1332, purchased 1902) as the holder, and carries the usual note`

Change `ch08/img/MANIFEST.md` line 26 to `- Holder: National Portrait Gallery, London, NPG 1332 (Commons credit).`

### B3. Working-process words in the body and the notes (7 places)

The reader surface may carry ids such as `8:L-V8-4`. It may not carry words about how the chapter was made ("the record of this section", "was not opened again", "the outline of this book holds", "the record read").

1. Line 512 (Fig. 8.9 caption), last sentence before the link.
   Old: `The chapter has no text on this lecture (`
   New: `(`
   (Delete the sentence. Join it to the link text so that the caption ends with the link.)

2. Line 1211 (note 85-11).
   Old: `the image of p. 15 was read for the record of this section and was not opened again here, so the lines of p. 15 are paraphrased except the words "partially or wholly oxydated".`
   New: `the lines of p. 15 are paraphrased, except the words "partially or wholly oxydated", which are quoted from the image.`

3. Line 1255 (note 86-10).
   Old: `p. 320 was compared word for word for the record of this section and was not opened again.`
   New: `p. 320 was compared word for word with the image.`

4. Line 1367 (note 89-19).
   Old: `the link between this section and chapter 9 is the design of this book. The facts are those that the outline of this book holds for chapter 9: it names Davy as supporting person, gives the rise of temperature of air by compression (read 1800) among its inputs, and records, as a tie of the relationship map of the book, that Joule had lessons from Dalton from 1834 to 1837 (Type H; not opened for this section). Not found for this section:`
   New: `the link between this section and chapter 9 is the plan of this book. Chapter 9 names Davy as supporting person, takes the rise of temperature of air by compression (read 1800) as one of its inputs, and uses the tie that Joule had lessons from Dalton from 1834 to 1837 (Type H; the source of that tie is not given here). Not found:`
   (Also change `in the record read` in the same note to `among the sources read`.)

5. Line 754: `The record read holds no document` -> `The sources that this book read hold no document`.
6. Line 834: `that the record read holds is Joule's` -> `in the sources that this book read is Joule's`.
7. Line 855: `the first print of the join that the record read holds` -> `the first print of the join in the sources that this book read`.

Non-blocking wording in the same class: the phrase "for this section" appears in 30 places (lines 421, 539, 570, 578, 696 and notes). Most are plain scope statements. Check them at the next pass.

## 4. Joins

| Join | Result |
|---|---|
| End of chapter 7 (`ch07/chapter07.md` lines 1063 to 1069) to the head of chapter 8 | Consistent. Chapter 7 says chapter 8 "starts from experiments of Rumford of 1798". §8.1 begins in 1796 and 1797 (gift of 1796, letter of 1797). See N3. |
| §8.7 to §8.8 | The letter of 22 Jan 1804 to Sarah carries the join. Weekdays agree. |
| §8.9 to chapter 9 | Stated as a plan of the book (note 89-19; wording fixed in B3). |

## 5. Non-blocking items

- N1. 42 notes carry no literal IMG, OCR or SEC token. The text gives the label in the sentence, so I did not block. Add the label to each note at the next pass.
- N2. Fig. 8.3 (Woburn, 1930): the caption should name its basis: the Commons {{PD-US}} tag and the Boston Public Library "No Known Copyright" statement.
- N3. Chapter 7 says chapter 8 "starts from experiments of 1798". Change to "starts from the gift of 1796 and the experiments of 1797 and 1798" in `ch07/chapter07.md`, or leave it and add a clause in §8.1. Two dates only: keep it to the two.
- N4. "8 March 1806" for the end of the Blagden tie (line 704) was not checked against `LEDGER.md`. Check it.
- N5. I did not compare Phil. Trans. 87 p. 249 and Joule p. 62 on an image. The Joule leaf (`philtrans1401roya`, leaf 86) returned HTTP 404 from the archive.
- N6. §8.7 gives a spread of eleven trials (54 1/2 to 56 minutes) from OCR text. The chapter says so; a page image check would remove the caveat.
- N7. `d` limits (data bound) are stated in each worked example I read. I did not recheck all of them.

## 6. What I did not do

- I did not read §8.4 body (lines 336 to 414), the notation (868 to 1008), the Problems (1024 to 1045) or most notes line by line. The scripts print PASS for them.
- I did not check the Commons pages of the other six images for named holders in the same way as the Kellerhoven page. They read "Public domain" through the API.
- I did not edit any file except this one. I did not touch `REVIEW-A.md`. I did not commit.

## 7. Report

Chapter 8, review B: verdict FAIL, 3 blocking defects. Every fix is a text replacement given above with exact Old and New text.
- B1: Fig. 8.9 gives 25 May 1802 and "16 days"; the Library of Congress record reads 23 May, which is 14 days after 9 May.
- B2: Fig. 8.1 says the Kellerhoven holder "is not stated"; the Commons page names the National Portrait Gallery, London (NPG 1332).
- B3: working-process words in 7 places (caption of Fig. 8.9, notes 85-11, 86-10, 89-19, and lines 754, 834, 855).

The text, the quotations, the numbers and the four usual stories pass. All 8 images meet the public-domain rule today. Scores: E 3, T 4, L 4, W 3, O 4, reader surface 2.
