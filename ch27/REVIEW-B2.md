> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`77999f0`](https://github.com/az9713/thermodynamics-and-its-history/blob/77999f0/ch27/chapter27.md). See the [repaired rewrite at `ea784ca`](https://github.com/az9713/thermodynamics-and-its-history/blob/ea784ca/ch27/chapter27.md) before acting on these findings.

STATUS: COMPLETE

VERDICT: one repair pass is necessary. Blocking: 1. Non-blocking: 8.

# Chapter 27, review B2 (history and sources), sections 27.5 to 27.8

## Blocking

**1. Guthrie's Table XVI has the date of a different part of the paper.** ep276.md:191 and chapter27.md:2007; note ep276.md:321 and chapter27.md:3085.

What is wrong. The text says that on 12 June 1875 Guthrie laid before the Society the paper on solutions of common salt, with Table XVI. The date "Communicated June 12, 1875" is a footnote on p. 1. It belongs to part III (pp. 1-14, "A few special Cryogens and Cryohydrates": calcium chloride and mixed salts). Table XVI is on p. 59, in part IV (from p. 53, "Separation of Ice..."). Part IV has its own opening ("I propose in the present communication", § 124, p. 54), and no reading date was seen on it.

Evidence. Page images of pp. 1, 14, 53, 54, 59 of the Proceedings. Crossref gives for pp. 53-79 (doi:10.1088/1478-7814/2/1/305) the issue date November 1875. It gives May 1876 for the Philosophical Magazine printing, series 5, vol. 1, pp. 354-369 (doi:10.1080/14786447608639053). A search-engine extract of that printing shows § 123 to § 128 with Table XVI. The page images of the Magazine were not opened.

Replacement, body, for the sentence "On 12 June 1875 Frederick Guthrie laid before the Physical Society of London a paper on one such system.":

> Frederick Guthrie described one such system in a paper on salt solutions to the Physical Society of London, which the *Philosophical Magazine* printed in May 1876.

Replacement, start of note [^276-10] (up to "was not found),"; keep the page links that follow):

> [^276-10]: Type D. F. Guthrie, “On Salt Solutions and Attached Water”, part IV, *Proceedings of the Physical Society of London* 2, from p. 53 (no reading date is printed there; the date 12 June 1875 on p. 1 belongs to part III); also *Philosophical Magazine*, series 5, vol. 1 (May 1876), [pp. 354–369](https://doi.org/10.1080/14786447608639053).

Replacement, END-MATTER.md:110 (chapter27.md:2732), for "No printing date was found for the continuation of Guthrie’s paper,":

> No reading date was found for the part of Guthrie’s paper that holds Table XVI,

Replacement, img/MANIFEST.md:55, for "communicated 12 June 1875": "part IV of the paper, printed 1875-1876".

## Non-blocking

**2. The definition of t″ has lost its condition.** ep278.md:216, chapter27.md:2597. Gibbs says "highest temperature at which this heat can be obtained" only for a current that separates radicals whose reunion gives heat ([Q] negative), 1906 reprint p. 410. Replacement for "For processes spread over several temperatures ... could be obtained.":

> For processes spread over several temperatures he defines $t''$ by $[Q]/t''=\int d[Q]/t$. When the current separates radicals whose reunion gives out heat, this $t''$ is the highest temperature at which the whole of that heat could be obtained.

**3. "The letter to Lodge" does not say which letter.** ep278.md:212, chapter27.md:2593. Two letters exist, and the next sentence turns to the first one. The citation of pp. 24, 25 is in the second (reprint p. 412). Replacement for the first sentence:

> In his letter to Lodge of 21 November 1887 Gibbs cited the paper of 1882, pp. 24 and 25.

**4. A premise is called a conclusion.** ep278.md:79, chapter27.md:2450. The quoted sentence stands at the top of p. 513, before the water example. Replacement for "His conclusion covers chemical combination in general:":

> He had stated the general point before the example:

**5. Rayleigh's request is missing.** ep278.md:232, chapter27.md:2613. Klein, p. 45: Rayleigh wrote "urging him to expand on his ideas". Gibbs's "too long" answers that request. Replacement for the words "Lord Rayleigh wrote to Gibbs in 1892 that the memoir was":

> Lord Rayleigh wrote to Gibbs in 1892, urging him to expand on his ideas, that the memoir was

**6. The note on Verrill leaves out his time statement.** ep278.md:306, chapter27.md:3197. Verrill, p. 42: "Not long after the publication of his papers". Replacement for "It gives no date for the vote.":

> It puts the request “not long after the publication of his papers” and gives no date for the vote.

**7. Caption of Fig. 27.36 drops the condition "different kinds".** chapter27.md:2341 (alt) and 2342; img/MANIFEST.md:65. "Whatever the kinds of gas" can be read to include two masses of one gas, for which (298) does not apply. Replacement:

> Page 229 of the memoir (1876). Equation (298) gives the increase of entropy by the numbers of molecules of the two different gases that are mixed, whichever two different gases they are.

**8. Note 276-4 cites a page without the temperature condition.** ep276.md:309, chapter27.md:3073. The sentence says "at ordinary temperature". Page 117 has the vessel; p. 150 has the condition. Replacement:

> [^276-4]: Type D. Gibbs, [p. 117](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=137) for the vessel and [p. 150](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=170) for ordinary temperatures, images.

**9. Caption of Fig. 27.40.** chapter27.md:2564 (alt) and 2565; img/MANIFEST.md:73. Page 26 gives 0.08 for a preparation with powdered zinc salt and 0.03 for a strongly diluted solution. Replacement for "The lower paragraph compares Clark’s value with two zinc salt preparations.":

> The lower paragraph sets Clark’s 0.06 percent beside Helmholtz’s own 0.08 percent with powdered zinc salt and 0.03 percent in strongly diluted solution.

## The special questions

1. Rayleigh and Gibbs pp. 220, 510: the quoted words and the credit agree with the pages. No selective wall was seen on Rayleigh pp. 311-318; he uses condensation, quicklime and a gravity column. The text presents the walls as this book's arrangement.
2. Lodge letters: dates 8 January and 21 November 1887, equations (1)-(11), the citation of Helmholtz pp. 24, 25 and the quotations agree (items 2 and 3 excepted).
3. Helmholtz: the date (minutes, 2 February 1882), the quotations on pp. 23, 25, 26, 33, 37, 39, the three slopes, 1 : 4.2, the print faults on pp. 29, 32, 34, 35, and Planck pp. 36 and 78 agree.
4. Massieu: the dates agree with the Nivoit transcription; the memoirs agree with Comptes rendus 69 and 71; Gibbs's "appears to have been the first" agrees with reprint p. 358.
5. Rayleigh's letters: the text says "According to the historian Martin Klein", and note 278-35 and END-MATTER say that the letters were not read. The quoted words agree with Klein p. 45.
6. James Thomson: numbers and pages agree. Guthrie: the table values, p. 59 and p. 60 agree; the date does not (item 1).
7. Much more than 15 quotations were compared with page images (Gibbs, Rayleigh, Comptes rendus, Helmholtz, Lodge letters, Ostwald-Gibbs letters, Nature, Duhem, Thomson, Guthrie, Planck). No wording error was found.

The other items of "Not found" for 27.5, 27.7 and 27.8 agree with what the text and notes do. The new images in 27.5 to 27.8 are public domain by age according to MANIFEST.md, from archive.org or BBAW scans; no jstor or Gallica file is listed.

## Not checked

- The Philosophical Magazine pages of Guthrie's part IV (search extract and Crossref record only).
- Helmholtz pp. 30, 36 and 38 (so "no citation of Gibbs" is checked on the other pages of 22-39 only).
- The holding library of the Rayleigh scan on its archive.org item page, and a visual comparison of each image file with its source page.
- The CiNii record of the 1892 translation; William Thomson's paper of 1874 (end of 27.8).
- The sources that "Not found" names as not opened.
- The evidence reports in EVIDENCE.md were not compared one by one; the check went to the source pages.
