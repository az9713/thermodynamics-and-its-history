# Phase 4 · Prose and editorial consistency

[Read the revised book](https://az9713.github.io/thermodynamics-and-its-history/) · [Study guide](https://az9713.github.io/thermodynamics-and-its-history/study.html)

This pass began at `63470cc`. It revises the openings of all 39 chapters and selected passages, headings and notes. A line-by-line copyedit of every chapter remains open.

## What changed for readers

- Each online chapter puts its main question directly below the title, before practice and the lists of people, places and dates. The question and the practice exercise serve different purposes. For example, [Chapter 18](https://az9713.github.io/thermodynamics-and-its-history/ch18/chapter18.html) asks what happens to gas flowing through a plug. The exercise asks what happens to entropy when heat flows between reservoirs.
- Chapters 18–25 break long introductory paragraphs into shorter arguments. Chapter 18 distinguishes flow through a plug from free expansion, states the conditions for constant enthalpy and then introduces the temperature scale. Chapter 23 distinguishes Loschmidt’s published diameter from a number density given in the abstract.
- The ten section headings in [Chapter 14](https://az9713.github.io/thermodynamics-and-its-history/ch14/chapter14.html) separate the topic from the historical date and place. [Section 14.4](https://az9713.github.io/thermodynamics-and-its-history/ch14/chapter14.html#144-paris-1843-to-1845-the-minister-the-commission-the-large-apparatus-a-printed-memoir-of-magnus-izarn-and-thomson) introduces Regnault, his assistants, Thomson’s letters and the effect of Magnus’s memoir. The original section addresses remain valid.
- [Chapter 29](https://az9713.github.io/thermodynamics-and-its-history/ch29/chapter29.html) uses “percent” in the author’s prose, captions and image descriptions. The five retained instances of “per cent” occur in quoted labels or translations. The rule is deliberately confined to this chapter pending quotation review elsewhere.
- The reading edition turns 99 references to calculation files into descriptive links. The manuscripts keep the file names for researchers.

## Research appendix · Editorial provenance

Chapters 1 and 2 contained instructions and accounts of who checked individual images. The revised notes retain the evidence, including limitations such as an unread scan or a missing second reading. Reports, check assignments and earlier wording remain available at the revision examined.

| Passage | Decision and archived evidence |
| --- | --- |
| [Note 10-9](https://az9713.github.io/thermodynamics-and-its-history/ch01/chapter01.html#fn:10-9) | The biographical report supplied no dates for Papin. Dates proposed during preparation were unverified. The [original note](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/ch01/chapter01.html#L3105) points to [the earlier task record](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/EVIDENCE.md#L11795) and distinguishes the planning categories for Papin from the evidence for life dates. |
| [Note 11-19](https://az9713.github.io/thermodynamics-and-its-history/ch01/chapter01.html#fn:11-19) | The location “Boyle's rooms” is an editorial interpretation. The [earlier Chapter 1 notes](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/ch01/chapter01.md) preserve the working labels and image-check history. |
| [Note 14-12](https://az9713.github.io/thermodynamics-and-its-history/ch01/chapter01.html#fn:14-12) | The second reading used a full-size crop of leaf 73. The [original chapter plan](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/CH01-PLAN.md) records the review process. |
| [Note 28-9](https://az9713.github.io/thermodynamics-and-its-history/ch02/chapter02.html#fn:28-9) | A biographical check covered leaves 675 and 676. A separate reading of other lines on p. 533 supplied no independent check of this particular wording. See the [original notes](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/ch02/chapter02.md) and [research reports](https://github.com/az9713/thermodynamics-and-its-history/blob/63470cc/ch02/AGENT-REPORTS.md). |

## Reproduce the checks

From the repository root, run these commands with a clean output directory and local Git history including the Phase 3 revision.

```sh
python3 code/build_pages.py
python3 code/check_editorial.py 63470cc
python3 code/verify_book.py
python3 code/independent_science.py
python3 code/check_practice.py
node code/check_mobile.cjs
```

The editorial comparison found the original 19,500 IDs, 21,947 links and 1,304 image references in the built chapter pages. The 85,508 detected math spans matched in order. This count includes inline notation. Separately, all 3,305 tagged displays matched between the Markdown and HTML chapters.

The quotation check compares single-line spans inside straight or curly double quotation marks after removing HTML tags. It cannot detect all quotations or establish accuracy against a printed source. Chapter 14’s transition check now treats an italic dateline as part of the heading. A test copy with the commission and date removed from §14.4 still failed both checks as intended.

All 533 repository scripts passed, as did the practice checks and the independent scientific selections. WebKit simulations covered all chapters at seven widths. No physical iPhone was used.
