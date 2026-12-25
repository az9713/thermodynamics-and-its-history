# Phase 2 · Historical sources and corrections

[Search the book’s notes](https://az9713.github.io/thermodynamics-and-its-history/sources.html) · [Read the book](https://az9713.github.io/thermodynamics-and-its-history/)

This review started at `f9946c9`. It covers footnote structure across all 39 chapters and selected comparisons with print. **Most quotations still await direct comparison with the relevant edition.** Neither OCR nor a working link establishes that an author made the claim attributed to them.

## What the pages say

- **Black, 1803.** [Page 158](ch03/img/black-1803-p158.jpg) gives 162 degrees in four minutes, or 40½ per minute. There are two uses of 810. One follows from the first trial under a constant heating assumption. The average near the bottom refers to further experiments. [Note 38-4](https://az9713.github.io/thermodynamics-and-its-history/ch03/chapter03.html#fn:38-4) preserves that distinction and now links the scan.
- **Carnot, 1824.** [Page 38](ch13/img/carnot-1824-p38-proposition.jpg) begins mid-sentence. The introduction beginning “Ainsi nous sommes conduits” starts on that same page. Section 13.2 now locates it there, identifies the divided word as *calorique* and restores the paired wording “soit … soit” in the comparison of working substances. [Note 132-4](https://az9713.github.io/thermodynamics-and-its-history/ch13/chapter13.html#fn:132-4) links to the original.
- **Gibbs, 1902.** [Page 33](ch35/img/gibbs-1902-p033-canonical.jpg) separates normalization in (89) from the canonical distribution in (90)–(92). Notes 352-4 and 352-6 point to the correct page. The two additional premises belong to the textbook.
- **Einstein, 1905.** [Page 549](ch37/img/annalen-1905-p549-einstein.jpg) leaves the identification with Brownian motion open. The German sentence in note 371-2 about a failed prediction agrees with the print. The next note now targets p. 550 within its cited range.

## Reading the timeline and reviews

The Brussels meeting ended in November 1911. The opening of Chapter 39 now labels §39.8 as an epilogue extending to January 1912. Chapter 26 identifies the 1913 Nobel lecture as Onnes’s retrospective account.

The reviews in Chapters 25–27 now link to the last committed chapter before each report and to the repaired rewrite. The unnumbered A and B reports and original fixes concern superseded drafts. Git history alone cannot identify uncommitted copies a reviewer may have read. Chapter 35’s references to (27.363) resolve to the entropy of mixing in §27.7. A historian and a physicist have yet to sign off independently.

## How to interpret the counts

- All 6,248 note IDs agree between Markdown and HTML. Of those notes, 3,191 contain external links and 1,631 include Internet Archive page links. Many others give a print citation or refer to an earlier note.
- The [page ledger](archive-pages.csv) records 71 upgraded notes in 13 chapters. Each row identifies the scan edition by item ID, the printed page label, the metadata leaf, the mapping source and check date. The note retains the bibliographic citation. All 62 distinct new page URLs returned HTTP 200 to HEAD requests. An archive can still show a borrowing screen or a different image.
- Of 75 archive items sampled, 59 supplied usable page maps. Only unique labels were used. A printed page, a scan leaf and a viewer position can differ. For example, note 47-2 gives leaf 164 for p. 145 but the [map](https://archive.org/download/asystemmechanic03wattgoog/asystemmechanic03wattgoog_page_numbers.json) gives 166. Note 79-7 gives 318 for p. 266 but the [map](https://archive.org/download/b3377965x/b3377965x_page_numbers.json) gives 316. Both retain volume links pending inspection of the type and pagination.
- The [scan ledger](scan-matches.csv) contains 240 phrase matches from 228 notes in 28 chapters, linking to 113 distinct image names. Apple Vision processed a sample of 531 images. The comparison used quoted spans of 30–400 characters, normalized Unicode with NFKC, lowercased the text and retained only letters and digits. It required at least 28 retained characters and a contiguous match in one image among the sampled scans in that chapter. Titles count. Repeated phrases can occur in several notes. Punctuation, missing spaces, translation accuracy and context require human review. A missing match says nothing about accuracy.

## Recheck

Run `python3 code/check_sources.py` from the repository root. It checks note IDs, local HTML fragments, the recorded page links, phrase presence and image files. It does not download new metadata or rerun OCR. With a clean output directory, `python3 code/build_pages.py` also checks that the matched images are included in the published site and generates the searchable index. After reassembling early chapters, check the ledger again because some legacy link scripts emit volume URLs.

The 533 existing script checks passed. The Phase 1 independent selections and 3,305 display comparisons passed. Mobile WebKit checks covered all chapters at seven widths. The source finder was tested at five widths with pagination, filtering, no results and links to the book and scans.
