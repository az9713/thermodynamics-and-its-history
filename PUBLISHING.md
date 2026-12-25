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
