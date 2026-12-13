# Chapter 15 review, reviewer V-B: axes E, T, L, W, O

Scope. Reviewer V-B, alone, no subagent. I read `ch15/chapter15.md` in these parts: lines 1 to 160, 186 to 227, 315 to 361, 440 to 457, 476 to 487, 528 to 564, 633 to 660, 741 to 806, 816 to 1050, 1108 to 1330, and notes 150-1 to 151-5. I did not read the Work and proof parts of 15.3 to 15.6 line by line, and I did not read notes 152-1 to 158-n. I read `PIPELINE.md`, `HANDOFF.md` lines 1 to 75, `BRIEF.md`, `ASSEMBLY.md`, `FIGURES.md`, `img/MANIFEST.md`, and the Mayer, Joule, Helmholtz and tie parts of `LIVES.md` and `LEDGER.md`. I did not open `REVIEW-A.md`. I wrote no other file in ROOT. Scratch files are in `~\AppData\Local\Temp\claude\s\ch15\`. I started one server (`python -m http.server 8825`, PID 31760) for the render check and stopped it by that PID; no process of that port remains.

## 1 Verdict

| Axis | Score now | Score after the fixes in section 5 | Note |
|---|---|---|---|
| E, claims with source, place and label | 4 | 4 | All 65 weekday phrases are right. 53 day counts re-computed: 0 differ. 14 quotes compared (5 on page images): all agree in sense; 3 small defects in section 6. Dates 1865/1866, 1882/1883, 1868/1869, "Maiheft" are stated with their sources. |
| T, ties | 3 | 4 | Section 15.8 is correct and careful. Three places call a citation or a printed dispute a "tie" (B6). One of them contradicts line 101. |
| L, lives | 3 | 4 | Birth, death, family and work are present for Mayer, Joule and Helmholtz. Joule after 1850 and Helmholtz after 1847 are thin, and the marriage of Joule is declared "not told" (N10). No blocking defect. |
| W, links and joins | 3 | 4 | `xref_check.py` PASS (130 anchors, 51 notes, joins 0 to 8). Reader-visible working names stay in 4 equation sentences, 8 captions, 1 line reference and 2 "decision" tags (B1 to B5). |
| O, uses, notation, problems | 4 | 4 | `symbol_scan.py` PASS (0 undeclared uses). `problems.py` PASS (53 checks). 8 problems with solutions. D15.1 to D15.6 are listed for chapter 17. Small wording items in N5 and N6. |

Verdict: **FAIL**, 6 blocking defects (B1 to B6). All six are wording fixes in `chapter15.md`, `FIGURES.md` and the HTML. None needs new research. After the fixes the verdict is PASS.

## 2 Axis E: what I checked

Rerun scripts (they write nothing): `code/ch15/xref_check.py` PASS; `code/ch15/symbol_scan.py` PASS; `code/ch15/problems.py` PASS. `code/ch15/render_check.py` with `RENDER_PORT=8825`: PASS (39 images, 22 figures, no overflow, 0 MathML errors, no bad image).

HTML (`chapter15.html`, 470 052 bytes), read by script: 39 `img` tags, 39 distinct files, all present in `img/`, all with alt text; no image file unused; 22 `figure` and 22 `figcaption`; 236 ids, 0 duplicate; 118 internal links, 0 broken; 57 external links (29 `commons.wikimedia.org`, 28 `archive.org`), none to jstor, Gallica or BnF; 0 raw `$$`, 0 backticks, 0 `[^` left over; 0 HTML comments in the visible text; MathJax, viewport and `color-scheme` present. The same working phrases as in the Markdown stay in the HTML (see B1 to B5).

### 2.1 Quotes against the record (14, 5 on page images)

| # | Line | Quote or claim | Source | Check | Result |
|---|---|---|---|---|---|
| 1 | 101, 202 | Mayer to Baur, 16 Aug 1841: "bekam ich keine Antwort ... monierte am 3. Juli abermals umsonst ... alles vergeblich" | Weyrauch p. 126 to 127 | OCR; LEDGER T-M1 | agrees |
| 2 | 110 | Mayer to Baur, 17 Jul 1842: Liebig "in einem verbindlichen Schreiben mir seine vollkommene Zustimmung ausdrückte" | Weyrauch p. 134 | page image, `pg\mayer_p134.jpg` | agrees. The same page says "im Maiheft" (N2). |
| 3 | 925 to 929 | Mayer's letter of 17 Sep 1858 from Karlsruhe: "Vorgestern auf dem Bahnhofe in Bruchsal wurde ich von Sicherer Liebig vorgestellt ..." | Weyrauch p. 477 | page image, `pg\mayer_p477.jpg` | agrees |
| 4 | 539 to 560 (section 15.5) | Helmholtz 1847 table: 0,904 | pamphlet p. 37 | page image, `pg\helm_p37.jpg` | agrees |
| 5 | 690 to 705, 1144 | Joule 1850, Table IX: 772.692; 773.762 (air) and 772.814 (vacuo), series 2 | Phil. Trans. 140 p. 82 | page image, `pg\joule1850_p82.jpg` | agrees. The unit text differs from the 1878 unit (N4). |
| 6 | 450 | Joule 1845, Phil. Mag. 27 p. 205: letter of 6 Aug 1845, Oak Field | archive.org | page image, `pg\joule1845_p205.jpg` | agrees |
| 7 | 804 | Joule, Comptes rendus 29: "on doit toujours être satisfait de partager l'honneur" | Comptes rendus | OCR (no page-image leaf map) | agrees; the Joule sentence at 802 is cut (N3) |
| 8 | 755, 832 | Mayer, Comptes rendus: Joule's merits "m'inspirent une grande estime" | Comptes rendus | OCR | agrees |
| 9 | 921 | Liebig to Mohr, 1 Dec 1867: "weder Poggendorff noch ein andrer drucken wollte, und dass man ihn für einen Narren in Heidelberg und Karlsruhe erklärte" | Weyrauch pp. 414 to 415 | OCR; LEDGER T-M4 | agrees |
| 10 | 1008 | Mayer to Clausius, 18 Jul 1864: "was mich nun natürlich ..." | Weyrauch p. 374 | page image (the end of the letter) | agrees |
| 11 | 1014 | Tyndall, 11 Jan 1866: "That you, in a small provincial town ... astonishing" | Weyrauch p. 374 to 375 | image for the date; OCR for the text | agrees |
| 12 | 1010 | Tyndall's letter date: "11th January 1866" | Weyrauch p. 374 | page image | agrees; day of week Thursday, 1315 days after 6 Jun 1862: correct |
| 13 | 548 | Koenigsberger: the wedding "could not take place until Helmholtz received some permanent appointment" | Koenigsberger p. 37 | OCR; LIVES HL5 | agrees |
| 14 | 539 | "gelesen in der Sitzung der Physikalischen Gesellschaft zu Berlin am 23sten Juli 1847" | title page, leaf 9 | page image (FIGURES) | agrees |

### 2.2 Dates (more than 10 checked, all agree)

Weekday phrases: 65 distinct dated phrases checked by `wd.py`; 0 wrong. Day counts: 53 counts from the chapter recomputed by `days.py`; 0 differ (for example 349 days from 16 June 1841 to 31 May 1842; 13 332 days from 31 May 1842 to 30 November 1878; 13 022 days from 31 May 1842 to 24 January 1878; 1879, 716, 682, 233, 1911, 1315 days; lives 23 126, 25 859 and 26 671 days). Flags kept in the text with both dates and sources: Innsbruck 1868 (Koenigsberger) against Saturday 18 September 1869; Helmholtz ennobled 1882 against 1883; Colding 1863 against January 1864; Tyndall 1865 against 1866; the year of the letter to Baur 1841 and not 1842.

One count is wrong: line 1114 gives Mayer's age at death as "63 years and 4 months". From 25 November 1814 to 20 March 1878 the span is 63 years, 3 months and 23 days (N7).

### 2.3 Ties and labels (the T axis)

Section 15.8 follows the rule that a tie needs a source, a quote and a D, R or H label, and that a citation is not a tie. Each of these carries source, quote and label:

- Karlsruhe, 15 to 17 September 1858: "tie by presence" (line 940), letter of Mayer to his wife, D.
- Clausius and Mayer, 15 and 24 June 1862 (T-T1, T-T2), D.
- Tyndall and Mayer, 31 May and 17 June 1863, and 11 January 1866 (T-T3, T-T4), D.
- Innsbruck, 18 September 1869: "a tie by presence and nothing more" (line 1022), R (Pfaundler).
- Liebig's judgements of 1858 and 1867: "not a tie of Liebig with Mayer" (line 906).
- Reusch, 26 April 1854: "no tie of Mayer with Helmholtz; a third man names both" (line 945).
- Poggendorff: "no tie is found" and "no answer", not "refused" (lines 101, 107).
- The committee of 1870 named in the paper of 1878: "a tie by a shared appointment" (line 1034), D.

Three places break the rule (B6). Citations are correctly called "citations" at lines 223, 327 (partly), 350, 400, 427, 452, 474, 533, 539, 622, 674, 1313.

### 2.4 Reading labels

IMG and OCR labels are present in the notes (for example 151-1, 151-2, 151-5). The Comptes rendus items are OCR only; the chapter says so. Mayer 1842 p. 240 is read on the MDZ image; the chapter shows no image of it because the licence field is NoC-NC (correct under the W1b rules).

## 3 Joins (axis W)

- `xref_check.py`: PASS. Joins 0 to 8 present. 130 anchors, 51 notes, 26 numbers out of order (the script reports this as allowed).
- Back links to chapters 7, 8, 13 and 14 are at lines 47 and 48 and in notes 151-3 and 156-2; "From chapter 13" and "Regnault 436.08" agree with `ch14` (LEDGER `14:L-G14-22`).
- Forward links: chapter 17 holds Oxford (23 to 29 June 1847), Chamonix (Sunday 29 August 1847), the visit of May 1852, the Holtzmann and Clausius letters (T-C1), and D15.1 to D15.6 (line 1170 and note 150-6). The chapter 17 text is not complete; I could not check D15.1 to D15.6 on the other side. The chapter 16 join is provisional, as the handoff says.
- Defect: line 650 and note 156-4 give "chapter 17 (line 1889)". That is a line number of a working file (B3).

## 4 Images (29 listed files)

Rules of W1b: public domain by age or by a public-domain mark; no CC BY, BY-SA, BY-NC or CC0; no `jstor-*`; no Gallica or BnF; no PD-US-only. Google Books scans are allowed (decision of chapter 10).

- Commons licence fields (`extmetadata`) read for 28 of the 29 listed Commons files: all "Public domain" or a PD template; none CC. The 29th (the Schadow file) returned HTTP 429 twice and I did not read it; I did not retry a third time. The caption has the PD claim, and the HTML link goes to the right Commons page.
- 28 archive.org links in the HTML go to 20 distinct items (Weyrauch, Reynolds, Koenigsberger, the Helmholtz facsimile, the volumes of the Philosophical Magazine, the Comptes rendus, and others). I read the metadata of the main items with `ia.py`: no `licenseurl` on the three biographies, as the notes say. None is jstor, Gallica or BnF. I did not read the metadata of all 20.
- Every caption states a caveat (identity from the file title; age; "a small file"; "Google scan of a Brussels facsimile of 1966"). The Rade photograph: death 1931 with PD-old-100-1923 is a tag that rests on the date of the print, and the caption has no life-plus-100 caveat (Collier's caption does) (N9).
- `helmholtz-photo-1848.jpg` has no MANIFEST row, as FIGURES.md decision 2 says. The caption says so in working words (B2). Add a MANIFEST row (N8).
- The archive.org page images (title page of the pamphlet and others) come from prints more than 100 years old; the items carry no licence field. The book accepts Google scans on this basis (decision of chapter 10).

## 5 Blocking defects

A blocking defect is a sentence that a reader of the printed chapter cannot follow, or that states something the record contradicts. Each fix is a wording fix. Edit `chapter15.md`, then rebuild `chapter15.html` and rerun `xref_check.py`, `symbol_scan.py`, `problems.py` and `render_check.py`.

### B1 (axis W) Working words "fixed numbers of the chapter" and "are added", 4 places

Same defect as ch14 B4. A reader does not know what a "fixed number" is or what "added" means. The lines say that equations are numbered and then added, which is a statement about the build. Lines 119, 227, 361, 456.

| Line | Old | New |
|---|---|---|
| 119 | Equations (15.1) to (15.8) are fixed numbers of the chapter, and (15.9) to (15.17) are added. | Equations (15.1) to (15.8) state the results of this section. Equations (15.9) to (15.17) are the proofs and the further results. |
| 227 | Equations (15.61) to (15.70) are fixed numbers of the chapter, and (15.71) to (15.80) are added. | Equations (15.61) to (15.70) state the results of this section. Equations (15.71) to (15.80) are the proofs and the further results. |
| 361 | Equations (15.121) to (15.129) are fixed numbers of the chapter. Equations (15.130) to (15.136) are added. | Equations (15.121) to (15.129) state the results of this section. Equations (15.130) to (15.136) are the proofs and the further results. |
| 456 | Equations (15.181) to (15.187) are fixed numbers of the chapter, and (15.188) to (15.196) are added. | Equations (15.181) to (15.187) state the results of this section. Equations (15.188) to (15.196) are the proofs and the further results. |

Before you apply the new text, read each block of "added" equations and confirm that it holds proofs or further results. If a block holds only a table of data, write "the data" in place of "the proofs and the further results". The first lines of sections 15.1 to 15.4 and 15.6 to 15.8 carry the same kind of sentence if the line numbers of that sentence are not in the list above: run `grep -n "fixed numbers" ch15/chapter15.md` and `grep -n "are added" ch15/chapter15.md` after the edit. Both must return 0 lines.

### B2 (axis W) Working vocabulary in reader captions: "the list", "this stage", "decision of 2026-12-12", 8 captions

The captions of the figures say "the list of images says", "by the list", "the list gives", "Caveat of the list:", "the list adds", "read in this stage", "The list of images has no table row for this file", "the list found no other scan". The reader has no "list of images". The words "decision of 2026-12-12, chapter 10" point to a working note. Lines 11, 96, 125, 216, 343, 545, 554, 1044 (and the same text in `FIGURES.md` and in `chapter15.html`).

| Line | Old | New |
|---|---|---|
| 11 | The list of images says that it is an engraved emblem page and not a survey. | It is an engraved emblem page and not a survey. |
| 96 | dated 1820 to 1825 by the list; | dated 1820 to 1825 in the description of the file on Commons; |
| 125 | the list gives the year 1878 for this print and no month, so that the caption does not say | the description of the file gives the year 1878 for this print and no month, so that the caption does not say |
| 216 | Caveat of the list: Collier's death year, 1934, is from the English Wikipedia | Caveat: Collier's death year, 1934, is from the English Wikipedia |
| 343 | by Wilhelm Trautschold according to the list, from a later book; the list adds that Hofmann | by Wilhelm Trautschold according to the description of the file, from a later book; the same description adds that Hofmann |
| 545 | public domain by the Commons fields (read in this stage: licence "Public domain", "author died more than 70 years ago") | public domain by the Commons fields (licence "Public domain", "author died more than 70 years ago") |
| 545 | The list of images has no table row for this file; the date 1848 is the description of the file page, and no source that the chapter reads dates the picture. | The date 1848 is the description of the file page, and no source that the chapter reads dates the picture. |
| 554 | the list found no other scan of that print. The item has no licence field; the Google note is a request for non-commercial use and not a licence (decision of 2026-12-12, chapter 10). | no other scan of that print is known to this book. The item has no licence field; the Google note is a request for non-commercial use and not a licence. |
| 1044 | The list notes that the file is a scan of the Met Museum and that the licence is the Commons one (PD-old). | The file is a scan of an object of the Met Museum, and the licence on Commons is PD-old. |

Check: `grep -n -i "the list\|this stage\|decision of 20" ch15/chapter15.md ch15/chapter15.html ch15/FIGURES.md` returns 0 lines in caption text. Keep the MANIFEST rows as they are; they are working files.

### B3 (axis W) A line number of a working file in the reader text

Line 650 and note 156-4 (line 1383). "chapter 17 (line 1889)" and "chapter 17, line 1889" point to line 1889 of a file the reader does not have. Also, the line moves when chapter 17 is edited.

| Line | Old | New |
|---|---|---|
| 650 | are told in chapter 17 (line 1889) and are not repeated here. | are told in chapter 17 and are not repeated here. |
| 1383 | Chapter 8 (pp. 61 to 64 of the paper) and chapter 17, line 1889 (Thomson's unit and 772.123), not repeated here. | Chapter 8 (pp. 61 to 64 of the paper) and chapter 17 (Thomson's unit and 772.123), not repeated here. |

### B4 (axis W) "(decision D2)" in two places

Lines 755 and 832. "D2" is the name of a working decision. In this chapter "D15.1 to D15.6" are results for chapter 17, so "D2" also reads as a result number and misleads.

| Line | Old | New |
|---|---|---|
| 755 | Second, the book gives no verdict on priority (decision D2): it gives | Second, the book gives no verdict on priority: it gives |
| 832 | and a law shown by experiment (decision D2). | and a law shown by experiment. |

### B5 (axis E and W) A reference to the writing history in the text of 15.8

Line 1010. "The year 1865 stands in an earlier note of the record" is about the writing history of the book. The reader has no "earlier note of the record". The page image prints "11th January 1866" (checked on `pg\` and in section 2.1).

| Old | New |
|---|---|
| The year 1865 stands in an earlier note of the record, and the year 1866 stands on the page. The book writes 1866. | The year on the page is 1866, and the book writes 1866. |

Optional, not blocking: line 3 has the correction note "(Tyndall's letter, 1866 and not 1865)" and line 1207 has "the year 1865 against 1866 for Tyndall's letter". Line 1207 is in the end matter and states a discrepancy with its source, which is acceptable. Line 3 is the same kind of correction note; delete it if the 1865 is not in a source that the reader sees (N11).

### B6 (axis T) Three places call a citation or a printed dispute a "tie"

The rule of the chapter (line 878, and the rule of the pipeline) is: a tie is a letter in which each side writes to the other, or a meeting that a document of the time reports; a citation is not a tie. Three sentences break it. The first contradicts line 101.

**B6a, line 202.** Old:

> Mayer's ties of these years are two: an editor who printed his paper and whose letter is lost, with Mayer's own words of 17 July 1842 as the document of the time, and a journal editor to whom he wrote three times in 1841 and who sent no answer that any document shows. None is found with Joule.

Line 101 says: "no tie between the two men is found" for Mayer and Poggendorff, and LEDGER T-M1 classes the 1841 acts as "no tie found (acts of one side only)". New:

> Mayer has one tie in these years: with the editor Liebig, who printed his paper; the letter of Liebig is lost, and Mayer's own words of 17 July 1842 are the document of the time. To the editor Poggendorff he wrote three times in 1841 and no document shows an answer, so the book finds no tie with him. None is found with Joule.

**B6b, line 755.** Old:

> First, the three documents of 1848 and 1849 are one tie of the kind "a dispute in print in two directions": Mayer writes, Joule answers by name, and Mayer answers by name. The record has no letter between Mayer and Joule and no meeting. No personal contact between Mayer and Joule was found.

The same paragraph says that no letter and no meeting exist, which is the definition of "no tie" on line 878. New:

> First, the three documents of 1848 and 1849 are a dispute in print in two directions: Mayer writes, Joule answers by name, and Mayer answers by name. This is not a personal tie. The record has no letter between Mayer and Joule and no meeting. No personal contact between Mayer and Joule was found.

**B6c, line 856.** Old:

> The paper of Joule and Thomson on the air engine is a tie of the kind "joint paper"; the record has only the two footnotes of this note for it, and chapter 17 holds the record of the two men.

The chapter holds only two footnotes that name the paper; that is a citation. The documented tie of Joule and Thomson (Oxford, 23 to 29 June 1847, T-J1; Chamonix, 29 August 1847, T-J2) is in chapter 17. New:

> The paper of Joule and Thomson on the air engine is named in these two footnotes, and this is a citation. The documented ties of the two men, at Oxford and at Chamonix in 1847, are told in chapter 17.

After the three edits, `grep -n -i "tie of the kind" ch15/chapter15.md` returns 0 lines. Check that line 1313 (note 150-3), line 1168 and the table at line 940 stay as they are: they already follow the rule. Note the label of the committee tie at line 1034: "a tie by a shared appointment ... (D)". The source is a document of 1877 that one member wrote; each side did not write to the other. Keep the tie only if you add "no letter between the members is read". I leave it as non-blocking (N12), because the sentence has a source, a quote and a label.

## 6 Non-blocking items

N1. Translations without the tag. The convention of the chapter is "(translation by this book)" after each German or French quote that the book translates. These blocks have the translation but not the tag (rule 3): lines 335, 337, 442, 775 to 802, 818 to 822, 844 to 856. Add the tag at the first translation of each paragraph.

N2. Line 110 and note 151-1 leave the Heft of Mayer's paper undecided ("Which Heft holds the paper is not decided"). Mayer's own letter of 17 July 1842 (Weyrauch p. 134, seen on the page image) says "im Maiheft", a source of the time (D) and first hand. Add one sentence: "Mayer himself writes on 17 July 1842 that the paper stands 'im Maiheft' (p. 134, IMG, type D)", and keep the printer's line "3. Heft" as the competing reading.

N3. Line 802. The quote of Joule begins "Je ferai observer ..." with a capital and omits "et". The print continues the sentence "... en 1842, et je ferai observer". Write "[...] et je ferai observer" or quote from "et". The sense does not change.

N4. Line 1144 and limit (1) of the caption of the figure "fig-ten": the unit "60° to 61°, weighed in air" is the definition of the 1878 paper. Table IX of 1850 (p. 82, seen on the image) says "weighed in vacuo" and the temperature range "55° and 60°". If the text gives the 1850 number 772.692 in this unit, write the 1850 definition for 1850 and the 1878 one for 1878.

N5. Line 348 uses "obligations" for the results that chapter 17 takes from this chapter. Use "results" (as D15.1 to D15.6 are called at line 1170). Lines 1223 and 1227 use the word "block" in the table of the end matter; rename the column "Equations" or "Range".

N6. Notes use ledger and tie ids (`T-M1`, `15:L-M15-1`). Ch14 accepted this. I keep it non-blocking and leave one line for the reader in the preface of the notes that says that these are the book's own identifiers.

N7. Line 1114. "63 years and 4 months" for Mayer at death: write "63 years, 3 months and 23 days" (25 November 1814 to 20 March 1878).

N8. `img/MANIFEST.md` has no row for `helmholtz-photo-1848.jpg` (FIGURES.md decision 2). Add the row with licence "Public domain", source "Koenigsberger 1906 (archive.org `hermannvonhelmho00koenuoft`), Commons file Helmholtz_1848.jpg", and the caveat of the caption.

N9. Rade photograph, death 1931, tag PD-old-100-1923: the caption has no life-plus-100 caveat, and Collier's caption (line 216) has one. Add "Rade died in 1931, so this is public domain by the age of the print and not by the author's date" if that matches the Commons page; I did not read the Commons page of Rade in this pass.

N10. Lives. Joule: 1850 to 1889 has the medals, the pension and the illness in the life sheet (LIVES JL16 to JL30) but the chapter gives few of them. The marriage of Joule is "not told here" (lines 450, 1262, 1363); LIVES JL10 gives three accounts of the date (June 1847, 18 August 1847, and "a week or so" after Oxford) that disagree. The chapter could state the disagreement in one sentence with the three sources. Helmholtz: the marriage of 26 August 1849 (HL10), the move to Königsberg (1849), Bonn (1855), Heidelberg (1858), Berlin (1871) and the ennoblement (1882) are in LIVES; the chapter has the ennoblement flag but not the posts. This is not blocking because the brief limits each life to what the argument needs.

N11. Line 3 "(Tyndall's letter, 1866 and not 1865)" is a correction note of the writing process. Delete it.

N12. Line 1034, tie by shared appointment (see B6). Add "no letter between the members is read".

N13. The Helmholtz title page (Fig. in 15.5) is a page of the 1966 Brussels facsimile, taken from a Google scan. The caption says so. A reader may ask whether a facsimile of 1966 has its own copyright; the caption says "not a separate scan of the print of 1847". Keep it, and add one clause: "the facsimile adds no text to the page".

## 7 What already works

- Dates: all 65 weekday phrases, 53 day counts and the three life spans recompute without difference.
- Five page images agree with the text: Weyrauch p. 477 (Bruchsal letter), Helmholtz p. 37 (0,904), Joule 1850 p. 82 (Table IX), Weyrauch p. 134 (letter to Baur), Phil. Mag. 27 p. 205.
- 28 of 29 Commons licence fields read: all public domain.
- Section 15.8: every tie has source, quote and label; the Karlsruhe and Innsbruck meetings are "by presence"; Liebig's judgements are not ties; the Poggendorff case is "no answer", not "refused", on the evidence of Mayer's letter of 16 August 1841.
- The competing dates are kept with sources (1865/1866, 1882/1883, 1868/1869, Colding 1863/January 1864).
- Notation is declared before use (`symbol_scan.py` 0 undeclared); eight problems with solutions, 53 checks pass (`problems.py`).
- The "Not found" list has 8 items and names what was not read.
- The HTML renders: no overflow, no MathML error, no broken image, no broken internal link.

## 8 Doubts (things I did not settle)

D1. I did not read the Work and proof parts of 15.3 to 15.6 line by line, nor notes 152-1 to 158-n. A working name or a citation named a tie could stand there. The `grep` passes (working names, "tie", "list", "decision", "line NNNN") covered the whole file and found the items above; they cannot find a wrong number inside a derivation. The scripts `problems.py` and `symbol_scan.py` cover the numbers.
D2. The Commons licence of the Schadow file: HTTP 429 twice; not read.
D3. The Comptes rendus quotes are checked on OCR text only. The djvu text has no page breaks, so I could not map a leaf to a page and open the image.
D4. Mayer 1842 p. 240: the MDZ scan has the licence NoC-NC; I could not use it as an image source for my check and relied on the chapter's statement that all eight pages were read on the images.
D5. The join with chapter 16 is provisional (chapter 16 is not complete), and I did not read chapter 17 in this pass, so D15.1 to D15.6 are checked on this side only.
D6. B1: I do not know the content type of every "added" block without reading the work parts. The new text in B1 says "the proofs and the further results"; confirm it for each of the four blocks before you apply it.