# ch03: image licence fix (2026-12-12)

Rule: no archive.org `jstor-*` page scan is used as an image (their notice limits reuse to non-commercial purposes). Format: file | old source | new source | licence. Every new image is the full-size page image of the item, resized to 2000 px on the long side (JPEG 85), written over the old file under the same name. No figure was removed.

- `newton-1701-pt270-p824.jpg` | jstor-102813 leaf 1 | philtrans07084697 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `newton-1701-pt270-p825.jpg` | jstor-102813 leaf 2 | philtrans07084697 page image 1 | Public Domain Mark 1.0 (record licenseurl), no notice
- `taylor-1723-pt32-p291.jpg` | jstor-103619 leaf 1 | philtrans06725368 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `fahrenheit-1724-pt33-plate.jpg` | jstor-103744 leaf 1 | philtrans02211855 page image 8 | Public Domain Mark 1.0 (record licenseurl), no notice
- `fahrenheit-1724-pt33-p78.jpg` | jstor-103744 leaf 2 | philtrans02211855 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `cavendish-1783-pt73-p303.jpg` | jstor-106496 leaf 1 | philtrans03035957 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `cavendish-1783-pt73-p312.jpg` | jstor-106496 leaf 10 | philtrans03035957 page image 9 | Public Domain Mark 1.0 (record licenseurl), no notice
- `richmann-death-1755-pt49-p61.jpg` | jstor-104909 leaf 1 | philtrans04619227 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `richmann-death-1755-pt49-p69.jpg` | jstor-104909 leaf 9 | philtrans04619227 page image 8 | Public Domain Mark 1.0 (record licenseurl), no notice

Also changed: `ch03/img/MANIFEST.md` (9 entries, licence rule line, problems bullet); the six figure captions (img-newton-1701, img-taylor, img-fahrenheit, img-richmann-death, img-cavendish-1783-p303, -p312) in `ch03/FIGURES.md` and `ch03/chapter03.md`; `flex` of the nine `<img>` tags; `ch03/chapter03.html` rebuilt.
Fig. 3 for Fahrenheit: the caption now says what the plate shows (comet Figs. 1 to 5, glass ball Fig. 6; p. 80 cites "Fig. 6"); the alt text changed with it. The new records carry the date 1753 for the Newton, Taylor and Fahrenheit papers: not their date. The captions say so.
Not changed: `code/ch03/get_ia_images.py` still lists the `jstor-*` items for these nine files. Do not rerun it: it would overwrite the new files with the old ones. Notes that cite `jstor-*` as the copy read are citations, not images.
Checks (python -X utf8 -I): units, symbol_scan, xref_check, problems, add_links, add_figures (47 figures, 68 of 68 files), break_wide, build_html, 18 ep scripts, render_check: all PASS (0 overflow, 0 MathJax errors, 0 bad images, 0 wide blocks; 83 images).
