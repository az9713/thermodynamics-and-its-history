# REVIEW-B, chapter 21: Cannizzaro and the congress of Karlsruhe

Stage V-B. Reviewer: the main session of 2026-12-18 (not the writer of the chapter; the writers were sonnet agents). No subagent was used. REVIEW-A (2026-12-14) was read first so that this file does not repeat it. Numbers B1, B2 and N1 to N7 below are the numbers of this file; REVIEW-A numbers are written "A-B1" and so on.

Files read: `chapter21.md` (21.6 in full, 21.8 in full, 21.9 sections 3 to 5, 21.7 the notes and the passages on the long paper), the notes 216-1 to 216-13, 217-1 to 217-12, 218-1, 219-1, `REVIEW-A.md`, `ch20/REVIEW-B.md` (form), `PIPELINE.md`, `HANDOFF.md`. Changed: this file only. No commit of the chapter. No server started. Page images were fetched into the session scratch folder (`.../scratchpad/hist/`) and are not part of the book.

## 1. Verdict

**REVISE. 2 blocking defects, 7 non-blocking items.** Both blocking items are small text edits. Every other quotation that I compared agrees with its page image, letter by letter, apart from the punctuation points in N2. No image must be removed.

| Axis | Result | Blocking | Non-blocking |
|---|---|---|---|
| E, evidence | 29 page images opened. 1 transcribed name differs from the print (a list of 45 names). 1 statement of dependence between three prints is given as printed fact, and the print differs from it | B1, B2 | N1 to N5 |
| T, text | Derivations not re-examined in this file (REVIEW-A checked them) | none | none |
| L, licences | Not re-examined. Zenodo items are read for text only, as the chapter says | none | none |
| W, links, joins | Every link that I opened shows the page that the note names. The "leaf" numbers in the notes follow three rules, and for 2 items (Annales 53, Meyer) they differ by 3 from the link | none | N6 |
| O, order | No new item | none | N7 |

## 2. Page images opened (REVIEW-A did not open these)

| Source | Pages | Used for | Result |
|---|---|---|---|
| Kekulé, *Annalen* 104 (Zenodo 1427096, CC0 deposit, text reading only) | printed pp. 133, 150 | 21.6: footnote on carbon, "vierbasisch oder vieratomig", CH₄ and CCl₄; date line "Heidelberg, 15. August 1857." | PASS. The date line is on p. 150 and the next paper starts below it. The print has "läfst" (long s) and the chapter writes "lässt", as its rule N1 says |
| Kekulé, *Annalen* 106 (Zenodo 1427102) | printed pp. 153, 154, 155, 159 | 21.305 to 21.307: the sentence "In ähnlicher Weise ...", "stets 4 Atome", the eight formulae, "sechsatomig", "n (4 − 2) + 2 = 2 n + 2", "Für n = 5 ... = 12", the names of the lists; date line "Heidelberg, 16. März 1858." | PASS. All quotations and the two lists by name agree. The four types and eight examples of p. 154 agree with 21.306 |
| *Revue germanique* 11 (`revuegermanique00onzigoog`, viewer index n = page + 6) | pp. 727, 728, 729, 730, 731, 732 | 21.421 to 21.431 | PASS for the text of the circular, the aims, the sessions, the five and three propositions, the debate, the votes, the summing up of Dumas, "L. Grandeau". FAIL for one name: B1 |
| *Moniteur scientifique* 2 (`lemoniteurscient2185unse`, viewer index n = page + 17; the chapter's leaf = n + 1) | pp. 984, 985 | 21.425 to 21.427, 21.432 | PASS. "Lundi 9 septembre", "Mardi 9 septembre", "banquet de 120 couverts", the five questions, "Persoz" |
| *Chemical News* 2 (`chemicalnewsand05croogoog`) | p. 226 | 21.425, 21.431, Fig. 21.4 | PASS for "120 persons" and "Monday the 3rd of September". The print differs from the chapter's account of its source: B2 |
| Couper, *Annales de chimie* 53 (`s696id13664690`, n = page + 7) | pp. 469, 473, 479, 483 | 21.366, 21.382 | PASS. See N5 for one omitted sentence. pp. 473 and 483 agree with the quotations of 21.382 |
| L. Meyer 1864 (`b22371333`, n = page + 5) | pp. 29, 42, 52, 106 | 21.485, 21.500, 21.501, 21.502 | PASS. See N3 for p. 52 |
| Cannizzaro, memoir of Piria 1883 (`sullavitaesulle00pirigoog`, n = page + 2) | pp. 51, 53, 54, 55 | 21.488, 21.486, 21.487 | PASS. See N4 for p. 51 |
| Wurtz 1869 (`histoiredesdoctr00wurt`, n = page + 13) | p. 231 | 21.489 | PASS, letter by letter |
| Faraday Lecture, *J. Chem. Soc.* 25 (`sim_journal-of-the-chemical-society-1862_1872_25`) | p. 946 | 21.490 | PASS. |

Not opened by me: Kekulé 1857 pp. 129, 130, 132, 145 and 1858 pp. 129, 136, 143; Revue p. 726; Moniteur p. 986; Annales pp. 477, 478; Meyer pp. 24 and 145; memoir pp. 50, 52, 56 and 72; Faraday pp. 941, 947, 955 and pp. 948 to 967; Wurtz other pages; Thorpe. Those quotations rest on the writers' reading and on REVIEW-A (which opened Meyer p. 33, Couper's note and the reply).

## 3. Blocking defects

**B1. A name in the list of the 45 signatories is transcribed with the wrong first letter.**
Location: `chapter21.md` line 1013, (21.423) (and the same text in `chapter21.html`, line 2181; and `code/ch21/ep218_karlsruhe.py` line 67).
Fault: the chapter says that the 45 names are given "with the print's spellings and initials", and writes "Kopp. H., Blasiwetz, Liebig (J. de)". The page image of p. 728 of the *Revue germanique* (leaf n734, third column, third row) prints "Hlasiwetz." with an H. I enlarged the line three times to confirm it. The chapter spells the other names as printed (Cannizaro, Fritzche, Kékulé, Engelhardt, Pebal). Heinrich Hlasiwetz is the chemist of the name.
Fix: in line 1013 replace `Blasiwetz` by `Hlasiwetz`; in `chapter21.html` line 2181 the same (the build script `build_html.py` regenerates it, or edit both); in `code/ch21/ep218_karlsruhe.py` line 67 replace `"Blasiwetz"` by `"Hlasiwetz"`. The count of 45 and the five columns of nine are correct on the image.

**B2. The chapter says that the *Chemical News* "renders the text of the *Moniteur* in English". The print does not say this.**
Location: `chapter21.md` line 1024 (21.425: the sentence "The *Chemical News* of Saturday 20 October 1860 ... renders the text of the *Moniteur* in English" and the sentence "The three prints give one account by one correspondent"); line 987 (head of 21.8: "the *Chemical News* of 20 October, which renders the *Moniteur*"). The caption of Fig. 21.4 (line 1017) claims no source and needs no change.
Fault: p. 226 of the *Chemical News* (read on the image, leaf 558) opens "The Congress of Chemists at Carlsruhe.--We are enabled to give the following summary of the proceedings at the above congress through the kindness of a correspondent." It names neither the *Moniteur* nor the *Revue*. It prints "Monday the 3rd of September" and "Tuesday the 4th of September", where the *Moniteur* prints "Lundi 9 septembre" and "Mardi 9 septembre". It has the Moigno remark (the meeting "by no means the least scientific, the least relished, nor, above all, the least substantial, as we learn from the Abbé Moigno"), the banquet "for 120 persons", the five questions in the order of the French prints, and the same speakers in the debate; it spells "Persoz" where the *Revue* has the misprint "Perzoz". These resemblances make a dependence on the *Moniteur* likely. It is an inference of the reader and not a printed fact. The chapter labels the sentence [PRINTED, IMG], and that label does not fit an inference.
Fix, in (21.425): replace "renders the text of the *Moniteur* in English; its p. 226 was read on the image, and its other pages were not used for a quotation in this section." by `gives the same account in English. Its p. 226 was read on the image: it says that it has the account "through the kindness of a correspondent" and names neither the *Moniteur* nor the *Revue*; its other pages were not used for a quotation in this section. Its order of the questions, its remark of the abbé Moigno and its banquet of 120 are those of the *Moniteur*, and it has the days "Monday the 3rd" and "Tuesday the 4th" where the *Moniteur* has "9". That it follows the *Moniteur* is this book's inference (label H) from these resemblances.` Replace "The three prints give one account by one correspondent, and this book counts them as one witness." by `The three prints give one account by one correspondent (for the *Chemical News* on the inference above), and this book counts them as one witness.` In the head of 21.8 (line 987) replace "which renders the *Moniteur*" by "which gives the same account in English and names no source".

## 4. Non-blocking items

**N1. (21.427) The fourth proposition has two forms in the prints, and the chapter does not say so.** The list read out on Tuesday (both prints) is "4° Faut-il supprimer le terme atome composé et le remplacer par les mots résidu ou radical?". Wurtz, when he turns to it, states it as "Faut-il remplacer le mot atome composé par l'une des expressions résidu ou radical ?" (Revue p. 731, read on the image; the *Chemical News* has the same two forms in English). The chapter quotes the sentence of Wurtz with an ellipsis exactly at that place. Add one sentence: `The proposition that Wurtz reads out is in other words than the fourth of the list (the print has "supprimer le terme" in the list and "remplacer le mot" in his sentence); this book does not decide if two texts were read.`

**N2. Commas added inside a quotation.** (21.428, line 1032): the print (Revue p. 732, read on the image) has "et que par conséquent on convienne d'employer" and the chapter has "et que, par conséquent, on convienne". (21.427, line 1030) quotes the *Moniteur* (label "*Moniteur* p. 985"), and agrees with it: the *Revue* has "d'accord, on pourrait donc", the *Moniteur* "d'accord. On pourrait donc", and the chapter has the *Moniteur*'s; the chapter should say that this clause is the *Moniteur*'s form. The rule of note 216-2 and 217-2 ("no other change in the letters of a quotation") covers letters and not commas; add "and the punctuation" to the rule or restore the print's commas.

**N3. (21.500) The Gap says that p. 52 "gives no table of the thermal weights".** The page says: "In den in § 20 und 21 mitgetheilten Tabellen finden sich dieselben Werthe wie in der in § 28 verzeichnet für: Br, J, S, Se, Te, P, As, Hg, (Cd), Zn, Sb, Bi, Sn." The tables are in §§ 20, 21 and 28 (pages not read by this book). Reword: `the page points to the tables of §§ 20, 21 and 28, which this book did not read` in place of "it gives no table".

**N4. (21.488) The chapter says that the sentence of the memoir "goes on, on p. 51, to give reasons", and it skips two clauses of it.** On p. 51 the print has, after "le formule H₂ e Cl₂;": "nonostante che avesse accettato la bibasicità degli acidi solforico, carbonico ed ossalico, ed apprezzato gli argomenti che avean fatto proporre a Gerhardt come unica molecola i due così detti equivalenti d'acqua; pure per ragioni simili a quelle per cui quest'ultimo adoperò nel suo trattato di chimica organica la notazione in uso degli equivalenti, e perchè inoltre lo stesso Gerhardt aveva scosso (1) la base del suo edificio rinnegando la teoria di Avogadro e di Ampère ...". The chapter gives the reason of Gerhardt's denial of Avogadro and the reason from the specific heats. It drops the concession on bibasicity and the reason "similar to those for which Gerhardt used the notation of equivalents in his treatise of organic chemistry". Add them with a translation by this book, or write "the sentence has two more clauses, which this book does not quote".

**N5. (21.382 and note 217-9) Couper p. 483: the sentence before "Il faut donc" is omitted.** The print reads "On ne connaît pas de réaction où C² soit divisé en deux parties. Il faut donc, pour être conséquent, écrire avec Gerhardt C² simplement C". The "donc" refers to it. Add the sentence (translation by this book: "No reaction is known in which C² is divided into two parts.").

**N6. The "leaf" numbers in the notes follow three rules, and for two items they differ by 3 from the links.** The links are right: for every item I took n from the link, and the page that opened is the page that the note names. The notes say: Revue "leaf = printed page + 6" (link n = page + 6, so leaf = n); *Chemical News* leaf 558 (n558, leaf = n); Faraday "leaf = page + 13" (n = page + 13, leaf = n); *Moniteur* "+ 18" (n = page + 17, leaf = n + 1); Wurtz "+ 14" (n = page + 13, leaf = n + 1); memoir "+ 3" (n = page + 2, leaf = n + 1); *Comptes rendus* 46 and 47 "+ 6" (n = page + 5, leaf = n + 1); Annales 53 "+ 10" (n = page + 7, leaf = n + 3); Meyer "+ 8" (n = page + 5, leaf = n + 3). A reader who builds a URL from the stated offset of the last two items opens a page 3 away. Fix in notes 217-1, 218-1, 219-1 and in the figure captions: write `viewer index n = printed page + k` with the k above, and keep "leaf" only as a label; or make "leaf" mean n + 1 everywhere (Annales "+ 8", Meyer "+ 6", and one less for the Revue, the *Chemical News* and Faraday).

**N7. Not read by this reviewer, so not changed:** the two modern books on Mendeleev's letter (A-B2 stands; the choice (2) of REVIEW-A is the one that can be done without the books), and the Kekulé pages 129, 130, 132, 136, 143, 145.

## 5. Relations between people

No relation rests on a citation alone. Kekulé to Couper (reply, p. 378), Meyer to Cannizzaro (p. 42, p. 52, p. 106), Wurtz to Cannizzaro (p. 231), Piria to Cannizzaro (letters of 1864 and 1865 as the memoir prints them), the Revue's "combat" for the session of 4 September: each is a printed act or a printed judgement in one direction, with D or R as the chapter says. The 45 names are called a joint act, not a tie, as the chapter says. All agree with the images.

## 6. What I did not do

- I did not read the whole chapter (about 106,000 words). I read the head of 21.6, 21.6 in full, 21.8 in full, 21.9 sections 3, 4 and 5 and the notes that I name.
- I did not rerun the writing scripts. I did not rebuild the HTML. I did not run `check_links.py`.
- I did not re-judge the figures' licences (A-N15 stands).
- I did not open the pages in "Not opened by me" in section 2.

## 7. Report

REVISE. 2 blocking, 7 non-blocking. 29 page images opened (Kekulé 1857 and 1858, Revue, Moniteur, Chemical News, Annales, Meyer, memoir of 1883, Wurtz, Faraday).
Blocking: B1 (`Blasiwetz` for the printed `Hlasiwetz`, line 1013, HTML 2181, script line 67); B2 (the *Chemical News* is said to render the *Moniteur*; its p. 226 names no source, has the days 3 and 4, and gives the fifth proposition as a question; mark the dependence as an inference).
