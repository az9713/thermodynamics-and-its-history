# Publishing the reading edition

[Book](https://az9713.github.io/thermodynamics-and-its-history/) · [Search](https://az9713.github.io/thermodynamics-and-its-history/search.html) · [Glossary](https://az9713.github.io/thermodynamics-and-its-history/glossary.html) · [Interactive diagrams](https://az9713.github.io/thermodynamics-and-its-history/lab.html)

## Phase 5 · Finding a passage

The chapter menus link to 340 numbered sections and to the notation, problems, solutions and notes. A keyboard skip link goes directly to the chapter title. The 51 glossary entries in [reader/glossary.txt](reader/glossary.txt) use modern meanings. Each entry links to a historical discussion.

[Search](https://az9713.github.io/thermodynamics-and-its-history/search.html?q=porous+plug) matches phrases without regard to case or accents in the chapter text, captions, tables, TeX source and notes. Searching one chapter loads only its index. The first whole-book search fetches about 18 MB before compression, split across 39 files. A partial result names the chapters that failed to load. Scanned images themselves are outside the text index. The [source finder](https://az9713.github.io/thermodynamics-and-its-history/sources.html) includes selected OCR matches.

Chapter and note links retain their existing IDs. New passage IDs follow document order and may change after edits. Cite a numbered section, equation or note for long-term reference.

## Phase 6 · Interactive diagrams

| Model | Independent check |
| --- | --- |
| [Gas compression](https://az9713.github.io/thermodynamics-and-its-history/lab.html#pressure) | A constant product of 600 kPa·L gives 200 kPa at 3 L. |
| [Melting ice](https://az9713.github.io/thermodynamics-and-its-history/lab.html#ice) | Melting 20 g at 334 J/g takes 6.68 kJ. |
| [Carnot limit](https://az9713.github.io/thermodynamics-and-its-history/lab.html#engine) | With reservoirs at 600 and 450 K, at most 25 J of each 100 J becomes work. |
| [Mixing gases](https://az9713.github.io/thermodynamics-and-its-history/lab.html#mixing) | At equal fractions, mixing one mole of two distinct ideal gases gives R ln 2 times one mole. |
| [Osmotic pressure](https://az9713.github.io/thermodynamics-and-its-history/lab.html#osmotic) | An ideal 20 mmol/L solution at 300 K gives about 49.89 kPa. |
| [Random walks](https://az9713.github.io/thermodynamics-and-its-history/lab.html#walk) | After 400 independent zero-mean steps of variance 1.4, the rms displacement is √560 length units. |

Each curve is a model prediction with stated assumptions. Use the slider or arrow keys, compare the numerical result with the graph, then try the linked chapter exercise.

## Phase 7 · Build and check

Start at the repository root in a clean checkout with Python 3.12 and Node.js 24. The basic build uses only the standard libraries. It expects no existing `_site` directory. Move a previous build aside before repeating it.

```sh
python3 code/qa.py
python3 -m http.server --directory _site --bind 127.0.0.1 8000
```

Open [the local reader](http://127.0.0.1:8000/). Search needs HTTP. The build checks calculations in the exercises, six diagram models, the 333 problem and solution pairs, the source ledgers, search anchors, local links and dark mode. The Pages workflow runs these checks before upload. For a full run, use a fresh checkout or move the previous output aside first.

```sh
python3 -m venv .ignore/venv
source .ignore/venv/bin/activate
python -m pip install -r requirements-checks.txt
npm install --prefix .ignore/browser --no-package-lock --no-save playwright@1.62.1
export NODE_PATH="$PWD/.ignore/browser/node_modules"
.ignore/browser/node_modules/.bin/playwright install webkit
python code/qa.py --full --browser --baseline 63470cc
```

The optional baseline comparison needs local history. Omit it for a shallow checkout or if intentionally changing mathematical text. The separate Book checks workflow runs the full calculation and browser tests on pushes to main and pull requests. It runs independently of the Pages deployment. WebKit tests use simulated iPhone dimensions, including the expanded chapter menus and exercise panels. The tests also check keyboard navigation from §17.3 to its footnote and back.

[verify_book.py](code/verify_book.py) selects the current entry points for each chapter, including the Chapter 26 runner. Running every Python file indiscriminately would also execute legacy checks and manuscript generators. The [independent checks](code/independent_science.py) cover selected scientific arguments. Successful scripts alone cannot establish correctness of every derivation.

The review and earlier phase reports describe the revisions they examined. The 39 manuscripts and tracked HTML remain the inputs. Edit reader tools in `reader/`, practice text in `study/` and the assembly logic in `code/`. Only generated reading assets go into `_site`.

## Phase 8 · Reading edition 1

[Download the PDF or EPUB](https://github.com/az9713/thermodynamics-and-its-history/releases/tag/reading-v1). Both editions contain the 39 chapters, chapter practice, 333 numbered problems with solutions, 1,304 image references and 6,248 notes. Search, the glossary, comparison routes and slider controls are web features. The offline files expand the chapter examples and hints. External citations and links to full-size scans require a connection.

| Format | Best for | File |
| --- | --- | --- |
| PDF | Fixed pages, equations, illustrations and printing. Use the contents or the 39 chapter bookmarks. The footer counts within each chapter. | 4,427 pages, 656 MB |
| EPUB | Adjustable type size and reflow. Equations require a MathML-capable reader. Wide tables and equations may need landscape orientation. | 85,430 MathML expressions, 426 MB |

On iPhone, download the EPUB in Safari. Open the file in Files, tap Share and choose Books. For either format, allow enough storage for the download and the reader’s imported copy. Use the website if you only need a single chapter.

The first exports use the chapter text from `4f63496`. The later reader menus and search anchors do not change the chapter text. Rebuilding with a different Chrome version, font set or platform can change pagination. The file digests below identify the published downloads.

```text
ab2ac3ef57300d06922d4fc5f725407142948f3ae68dbfc86edf22490efd2893  thermodynamics.pdf
a13ff9ed73296fd537dd74481127667df3190eb68bd668cbf9102b6f7d164bea  thermodynamics.epub
```

### Rebuilding the files

Build the site and set up the Python and Playwright environments above. The renderer uses locally installed Google Chrome by default. To use Playwright Chromium instead, install it with the same Playwright executable and set `CHROME_CHANNEL=chromium`. Run the following commands from the repository root. Output goes to `.ignore/editions/` and replaces earlier generated copies there.

```sh
python -m pip install -r code/editions/requirements.txt
node code/editions/render.cjs
python code/editions/pdf.py
python code/editions/epub.py
python code/editions/check.py
java -Xmx2600m -jar /path/to/epubcheck.jar .ignore/editions/thermodynamics.epub
```

The [renderer](code/editions/render.cjs) uses the bundled MathJax to obtain native MathML for EPUB and vector equations for the print layout. The [PDF assembler](code/editions/pdf.py) resolves each chapter’s named destinations before merging so repeated names point into the correct chapter. The [EPUB assembler](code/editions/epub.py) embeds images locally, strips scripts and writes the package, navigation and spine. The [package check](code/editions/check.py) inspects chapter coverage, local resources and destinations.

EPUBCheck 5.4.0 reported zero errors and warnings. The PDF check found 16,890 internal links with in-range destinations, 7,530 external link annotations and no text-empty pages. Link counts do not certify external sites or destination semantics. Sample pages were inspected visually. No exhaustive page-by-page proofing, physical iPhone test, subject-expert sign-off or independent rights clearance was performed. See [the project’s rights statement](README.md#rights) and each chapter’s image manifest before reusing material.

### Publication checks

After a deployment run `python code/check_live.py` from the checkout containing the matching build. The script compares the deployed HTML, JSON indexes, scripts and stylesheets byte for byte, retrying with the revision in the query string for stale caches. It does not download the full image library. Use `python code/check_live.py --downloads` to also check the public file signatures and sizes against the local exports. Compare the release digests before announcing an edition.
