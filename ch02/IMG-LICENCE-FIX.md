# ch02: image licence fix (2026-12-12)

Rule: no archive.org `jstor-*` page scan is used as an image (their notice limits reuse to non-commercial purposes). Format: file | old source | new source | licence. Every new image is the full-size page image of the item, resized to 2000 px on the long side (JPEG 85), written over the old file under the same name. No figure was removed.

- `papin-1685-pt178-tab3-plate.jpg` | jstor-102201 leaf 1 | philtrans07386997 page image 6 (turned 90 degrees) | Public Domain Mark 1.0 (record licenseurl), no notice
- `papin-1685-pt178-p1274-full-description.jpg` | jstor-102201 leaf 2 | philtrans07386997 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice
- `savery-1699-pt253-plate.jpg` | jstor-102623 leaf 1 | philosophicaltra2116roya leaf 210 (turned 90 degrees, binding edge cut; the plate is bound out of place in that copy) | public domain by holder statement of the Natural History Museum Library / BHL ("no longer under copyright protection"), no Public Domain Mark field, no notice; no philtrans* or paper-doi* item of this paper exists
- `savery-1699-pt253-p228.jpg` | jstor-102623 leaf 2 | philosophicaltra2116roya leaf 250 | same as the Savery plate
- `smeaton-1759-pt51-tab4.jpg` | jstor-105363 leaf 2 | philtrans04492943 page image 2 | Public Domain Mark 1.0 (record licenseurl), no notice
- `smeaton-1759-pt51-p100.jpg` | jstor-105363 leaf 1 | philtrans04492943 page image 0 | Public Domain Mark 1.0 (record licenseurl), no notice

Also changed: `ch02/img/MANIFEST.md` (6 entries, header, problem 1 and 8); the three figure captions Figs. 2.9, 2.17, 2.35 in `ch02/chapter02.md` and in `code/ch02/add_figures.py` (the JSTOR sentence and constant are gone); `flex` of the six `<img>` tags; `ch02/chapter02.html` rebuilt.
Fig. 2.9 caption: the engraver mark reads "M Burgesses sculp." on the new, clearer file; the old caption said "Michael Burghers" and is withdrawn. Fig. 2.17 caption: Fig. I and Fig. II are now described from the plate (Fig. II holds furnace A and boiler B).
Doubt: the Savery pair rests on a holder statement ("Public domain. The BHL considers ...") and not on a Public Domain Mark 1.0 field. Say if the book wants a Public Domain Mark copy only: then Fig. 2.17 is removed by an entry deletion in `code/ch02/add_figures.py` and `chapter02.md`.
Not changed: notes and one HTML comment that cite `jstor-*` items as the copy read (citations, not images); `code/ch02/add_links.py` still maps the ids.
Checks (python -X utf8 -I): units, symbol_scan, xref_check, problems, add_links, add_figures (36 figures, 64 of 64 files), break_wide, build_html, 15 ep scripts, render_check: all PASS (0 overflow, 0 MathJax errors, 0 bad images, 0 wide blocks; 71 images).
