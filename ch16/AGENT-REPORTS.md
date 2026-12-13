# Chapter 16: agent reports

## W2 ep161 + ep162 (sonnet, 2026-12-13)

ep161.md (16.1)-(16.8) plus letter numbers (16.3a-e, 16.5a), notes [^161-1]-[^161-4], ep161_numbers.py PASS 102; ep162.md (16.61)-(16.69) plus (16.65a-c, 16.66a), notes [^162-1]-[^162-3], ep162_numbers.py PASS 42. No BOM, no CR. Chapter-wide xref check not run (manual scan for working words and Type labels only).

Frame errors corrected in text (page images checked): (16.6) and (16.61) labels changed from [measured finding] to [derivation with numerical data] and [historical claim]; the -273 footnote on p. 316 is attached to "less for high than for low temperatures", .366 has no source printed there; (16.7) row 100 is the value at 99.5 deg; (16.5) print uses theta for the first scale and t for the second.

Doubts: 1849 correction (Proc. RSE 2 p. 199) quotes "known experiments, adduced by Mr Joule"; those words are not on pp. 313-317 as read. 17 January 1845 not seen on Thompson p. 97; the 1 235-day count rests on it. Birth date 26 June 1824 has no page read. Only Proc. Camb. Phil. Soc. p. 64 read on image; the abstract pp. 64-71 by the record only. Table II (p. 561) read through the record. The 1881 formula against Table II assumes T = 273 + t, not stated in the note.

FIX AT ASSEMBLY:
1. 135.7 metre-kilogrammes (Note) vs 136.06 (Proc. RSE 2 abstract sums, 446.4 ft-lb) vs 132.80 (Account, 435.695 ft-lb); the 1881 note says the 1848 table is repeated "reduced from metres to feet" in sec. 38; no cause claimed.
2. Frame wording "step 6", "frame agent" must not reach the book text.
3. Frame note [^160-1] still says leaf rule "page - 259"; settled rule is page - 263.
Not in the record: Steele's tables; the source page of the 1849 quoted Joule words; any tie to Black.

## W2 ep163 + ep164 (sonnet, 2026-12-13)

ep163.md, ep163_numbers.py PASS 65; ep164.md ~10,500 words, (16.181)-(16.200) plus extras (16.201)-(16.210), notes [^164-1]-[^164-6], ep164_numbers.py PASS 404 (also runs units.py). Account pp. 549-550, 552-554, 556, 558-561, 563, 565-569, 571-574 read on images.

Not found: Gordon's side of the tie; any source for 8 1/2 pounds of steam per pound of coal; text of pp. 561-562 and 564 (define W and H); the cause of five rows of Table I, of Table III, and of the abstract's numbers. Not re-read: Proc. RSE 2 p. 244, Clausius p. 507, reprint notes, chapter-17 values, Regnault tables.

Doubts: the air entry in the sec. 43 table has two one-digit readings; both printed, neither decided. Modern J (1400.7), 372.9 duty and 67.8 per cent are additions of this book, labelled as such.

FIX AT ASSEMBLY:
1. Frame (16.182) says density .036869 is "at 0 deg"; the sec. 36 formula puts it at 100 deg and 760 mm; the text uses 100 deg.
2. Add two misprint flags: "3 1/2 temperatures" for atmospheres (p. 571 footnote dagger), and "131" for 121 (p. 572 footnote *).
3. Frame says Table III's coefficient column is below the formula "for t >= 100 deg"; it is below from 20 deg; the text says so.
4. Air entry flag in the frame: the misprint may be in 4.377 or in .383.
5. Extras (16.201)-(16.210) not in ascending order of position; renumber if wanted.
6. In ep163 proof items are called "item N", not "step N".

## W2 ep165 + ep166 (sonnet, 2026-12-13)

ep165.md ~10,600 words, notes 165-1 to 165-5, ep165_numbers.py PASS 84; ep166.md ~5,600 words, notes 166-1 to 166-4, ep166_numbers.py PASS 45. No BOM, no CR; working-word scan found only the ordinary word "report".

Not found: raw readings of the test of 21 January 1850, the pressure-gauge calibration, repeat readings; sizes of gm and hn in James Thomson's figure; sources of 1.087, 4925, 4.97; Faraday's answers, any Gordon letter, Art. XLVIII of the reprint; images of reprint pp. 119-129 (machine text only) and pp. 157-160, 162, 163.

Doubts: Phil. Mag. footnote "February 1850" vs sitting 21 January 1850, unresolved; year 1892 of the peerage not on the page (rests on weekdays only); .2713 as the part of the heat turned into work is the book's reading; modern values (J = 1400.7, 372.9, slope .00752) not in the record, marked.

FIX AT ASSEMBLY:
1. Proc. RSE 2 leaf rule: leaf = page - 263, not -259.
2. "no printed calibration of the pressure gauge": the thermometer tube has a "rough calibration".
3. Thompson (1910) also uses the word "prediction".
4. Reprint p. 155 note ends "= 1/5.49 x 1390" on the image; machine text drops it.
5. Frame 16.308 ("reprint not reached") is outdated: reprint = Math. J. text plus the restored footnote.
6. Frame 16.306 "32 and 30 years": the 1851 notes are 2 years after the first printing, the 1881 notes 32.
7. Date 10 Feb 1881 on p. 156 is 268 days before 5 Nov 1881; no explanation found.
8. For chapter 17 (main session): peerage gazetted 23 Feb, not "1 Jan. 1892"; four rows from machine text to image: Thompson pp. 97, 133, 184, 220.
9. Thomson-Maxwell tie "asks Maxwell to make specimens" has no document; kept out of the text.


## W3 assembly (sonnet, 2026-12-13)

chapter16.md built by code/ch16/assemble.py (165 edits, 31 notes, 51,128 words without comments); xref_check, symbol_scan, problems (37 checks), units and ep161 to ep166 numbers scripts all PASS. Details and the list for the main session: ch16/ASSEMBLY.md.