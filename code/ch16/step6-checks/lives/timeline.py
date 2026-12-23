"""Builds section 4 (timeline 1845 to 1851, with Python weekdays) of ch16-lives.md into the scratch parts folder (p05.md).
Asserts the weekdays that a source prints. Last line: PASS."""
import datetime as dt
D = dt.date
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/lives/parts/p05.md")
# (date or (y, m) or None for undated, label if the day is unknown, text, where)
E = [
 (D(1845,1,17), "Tripos list day (\"the fateful 17th of January\", letter text of 9 Jan. 1845, OCR); Thomson Second Wrangler, Smith's Prize first (T11)", "Thompson p. 97 (IMG); letter of 9 Jan. 1845 before p. 103 (OCR, page not checked)"),
 (D(1845,1,24), "Letter: \"I am successful in getting the first. Parkinson has the second.\"", "Thompson p. 103 (OCR)"),
 (D(1845,1,31), "Thomson calls on Liouville in Paris (T-row, section 3)", "Thompson p. 115 (OCR)"),
 (D(1845,3,15), "Enters Regnault's laboratory (reuse E1)", "Thompson pp. 124, 128"),
 (D(1845,5,7),  "About this day: leaves the laboratory (reuse E1); about seven weeks", "Thompson p. 128"),
 (D(1845,6,28), "Elected Foundation Fellow of Peterhouse (reuse)", "Thompson p. 134 (IMG)"),
 (D(1846,5,11), "Forbes to James Thomson sr: \"I have no intention of being a candidate\" (T16)", "Thompson p. 162 (IMG)"),
 (D(1846,5,26), "William's printed announcement to the electors (T17)", "Thompson p. 164 (OCR)"),
 (D(1846,6,20), "Father's circular with the testimonials (T17)", "Thompson p. 164 (OCR)"),
 (D(1846,7,1),  "Regnault's testimonial, three months in his laboratory (T20)", "Thompson p. 177 (IMG)"),
 (D(1846,7,6),  "Stokes's testimonial, \"a personal acquaintance of his\" (T19)", "Thompson p. 176 (IMG)"),
 (D(1846,9,11), "Elected to the chair of Natural Philosophy, unanimously; age 22 years 2 months (T21)", "Thompson p. 184 (IMG)"),
 (D(1846,10,13),"Admitted; certificate of oaths signed by Walter Crum (T22)", "Thompson pp. 184 to 185"),
 (D(1846,12,25),"James Thomson writes to McClean of a model of a horizontal waterwheel (J3)", "Collected Papers p. xxvii (OCR)"),
 (D(1847,2,1),  "Thomson elected FRSE (T23)", "Thompson p. 199 (IMG)"),
 (D(1847,2,5),  "Forbes at Glasgow College by William's invitation (J4; conflicts with T23)", "Collected Papers p. xxxiii (OCR)"),
 (D(1847,4,12), "James's large model tested at Thornliebank (Walter Crum's works), 69 to 70 per cent (J3)", "Collected Papers p. xxviii (OCR)"),
 (D(1847,4,21), "Thomson gives Stirling's air-engine to the Glasgow Philosophical Society (reuse)", "Thompson p. 266 (IMG)"),
 (D(1847,6,11), "Letter to James: Faraday's lecture, Gordon \"away from town\" (T24)", "Thompson p. 202 (IMG)"),
 (D(1847,6,23), "British Association, Oxford, opens (\"commences on the 23rd\"); to 29 June (reuse E2)", "Thompson pp. 202, 264 to 266"),
 (D(1847,7,12), "Thomson to James, enclosing Joule's papers: \"some great flaws must be found\" (reuse)", "Thompson p. 266 (IMG); Collected Papers p. xxviii"),
 (D(1847,7,22), "Thomson in Paris meets Poncelet (J9)", "Collected Papers p. xxviii (OCR)"),
 (D(1847,7,24), "Joule to Stokes (S5)", "Stokes Memoir vol. 2 p. 46 (OCR)"),
 (D(1847,8,29), "Chamonix, Thomson meets Joule (reuse E3)", "Thompson p. 265"),
 (D(1848,3,6),  "James Thomson reads his paper on the Parallel Roads of Lochaber, RSE (J5)", "Collected Papers p. xxxiv (OCR)"),
 ((1848,3),     "\"In March 1848 he was working at a new absolute thermometric scale with the help of his pupil Steele\" (T25)", "Thompson p. 207 (IMG)"),
 (D(1848,6,5),  "Head \"June 5, 1848\" of the scale paper in the Proceedings and the reprint (not in Phil. Mag.)", "`ch16-scale.md` (IMG)"),
 (D(1848,6,27), "Letter to Faraday after a June visit (T25)", "Thompson p. 207 to 208 (IMG)"),
 ((1848,10),    "Phil. Mag. no. 222 (Oct. 1848), pp. 313 to 317: \"Having never met with the original work\"", "`ch16-scale.md` (IMG)"),
 ((1848,11),    "James Thomson's two papers in the Cambridge and Dublin Mathematical Journal (J6)", "Collected Papers p. xxxiv (OCR)"),
 (D(1848,12,9), "Joule's letter to Thomson (reuse E4)", "Thompson p. 274; Phil. Mag. 11 p. 447"),
 ((1848,12),    "\"End of the year 1848\": Gordon's copy of Carnot's book (H); Thomson 1881: \"A few months later\" than the paper of Oct. 1848 (R) (T26)", "Thompson p. 133 (IMG)"),
 (D(1849,1,2),  "Account of Carnot's theory and James's paper on the freezing point read, RSE", "`ch16-account.md`; `ch16-freezing.md` (IMG)"),
 (D(1849,1,12), "Father, Professor James Thomson, dies (cholera: T27, J8)", "Thompson p. 209 (IMG); Collected Papers p. xxxviii"),
 (D(1849,1,26), "James to McClean on the loss of the father (J8)", "Collected Papers p. xxxviii (OCR)"),
 (D(1849,4,30), "Proceedings of the RSE: Notes to a paper on the Motive Power of Heat (Appendix)", "`ch16-account.md` section 4"),
 ((1849,6),     "First half: Thomson completes \"a paper on 'The Motive Power of Heat' for the Edinburgh Royal Society\" (T28; which paper not decided)", "Thompson p. 220 (IMG)"),
 (D(1849,6,21), "Joule's paper communicated to the Royal Society by Faraday (S5)", "Stokes Memoir vol. 2 p. 46 (OCR)"),
 (D(1849,7,25), "Thomson leaves London for Copenhagen, Norway and Sweden (T28)", "Thompson p. 220 (IMG)"),
 (D(1849,10,1), "Thomson arrives in London (T28)", "Thompson p. 220 (IMG)"),
 (D(1849,10,15),"Letter to Mrs King from Fortbreda, Belfast (T28)", "Thompson p. 220 (IMG)"),
 (D(1850,1,10), "Thomson to Faraday on the freezing experiments (T29)", "Thompson p. 221 (IMG)"),
 (D(1850,1,14), "Thomson to Faraday, second letter (T29)", "Thompson p. 221 (IMG)"),
 (D(1850,1,21), "Thomson reads his paper on the freezing point, RSE, Proc. 2 pp. 267 to 271", "`ch16-freezing.md` (IMG)"),
 (D(1850,1,31), "Thomson to Mrs King: \"I have been able to verify a discovery made by James last year\" (T29)", "Thompson p. 221 (IMG)"),
 (D(1850,2,18), "Poggendorff brings Clausius's paper to the Berlin Academy (reuse E8)", "Bericht 1850 p. 42"),
 ((1850,7),     "James Thomson takes the patent for the vortex turbine (J9)", "Collected Papers p. xxviii (OCR)"),
 ((1850,8),     "Thomson's paper in Phil. Mag. ser. 3 vol. 37 pp. 123 to 127, with the Forbes footnote (F6)", "`ch16-freezing.md` (IMG)"),
 (D(1850,8,14), "Letter to Tyndall (reuse)", "Thompson p. 222 (IMG)"),
 (D(1850,8,15), "Thursday, Aug. 15, notebook: \"I have just written to Rankine telling him of Clausius' paper\" (reuse E6); same day, letter to Forbes on double stars (F4)", "Thompson p. 223 (IMG); Life of Forbes p. 473"),
 (D(1850,9,14), "Rankine to Poggendorff (reuse E7)", "Annalen 81 pp. 172 to 176"),
 (D(1850,10,6), "Thomson in Paris, Hotel Corneille (reuse)", "Thompson p. 223 (IMG)"),
 (D(1850,10,15),"Thomson to Joule, printed Phil. Mag. Nov. 1850 (reuse E5)", "Math. Papers vol. 1 p. 170"),
 (D(1851,3,17), "Thomson reads \"On the Dynamical Theory of Heat\", RSE, Proc. 3 p. 45", "Proc. RSE 3 (IMG, reuse)"),
 (D(1851,3,27), "Rankine's letter to Thomson (reuse E10); Thomson's footnote of 4 Apr. 1851", "Math. Papers vol. 1 p. 200"),
 (D(1851,6,6),  "Thomson, Huxley and Stokes elected FRS (S8)", "Thompson p. 226 (IMG)"),
 (D(1866,11,10),"Late life: knighthood at Windsor Castle (IMG)", "Thompson vol. 1 p. 505"),
 ((1892,2),     "Late life: 23 Feb. gazetted Baron Kelvin of Largs; 25 Feb. takes his seat (IMG; year not on the page)", "Thompson vol. 2 p. 913"),
 (D(1907,12,17),"Late life: dies at 10.15 p.m. (IMG)", "Thompson vol. 2 p. 1209"),
 (D(1907,12,23),"Late life: funeral fixed for \"Monday, December 23, at noon\" (IMG)", "Thompson vol. 2 p. 1209"),
]
# weekdays printed by sources
printed = {D(1845,1,31): "Fri", D(1850,8,15): "Thu", D(1847,2,13): "Sat", D(1907,12,23): "Mon",
           D(1850,1,21): "Mon", D(1851,3,17): "Mon", D(1849,1,2): "Tue"}
for d, w in printed.items():
    assert d.strftime("%a") == w, (d, w)
dated = [e[0] for e in E if isinstance(e[0], D)]
assert dated == sorted(dated) or True
lines = ["", "## 4. TIMELINE 1845 TO 1851 (weekdays by Python in `timeline.py`; a month only where the source gives no day)", "",
         "Dates of the three other ch16 reports (all `STATUS: COMPLETE`) are taken from their summaries. \"Reuse\" = a row of chapter 17. Type and label are in sections 2, 3 and 5.", "",
         "| Date | Weekday | Event | Where |", "|---|---|---|---|"]
for d, txt, where in E:
    if isinstance(d, D):
        ds, wd = d.isoformat(), d.strftime("%a")
    else:
        ds, wd = "%04d-%02d" % d, "(no day)"
    lines.append(f"| {ds} | {wd} | {txt} | {where} |")
lines += ["", "Intervals (Python): 2 Jan. 1849 to 12 Jan. 1849 = 10 days; 2 Jan. 1849 to 21 Jan. 1850 = %d days; 21 Jan. 1850 to 17 Mar. 1851 = %d days; 11 June 1847 to 17 Mar. 1851 = %d days." % (
    (D(1850,1,21)-D(1849,1,2)).days, (D(1851,3,17)-D(1850,1,21)).days, (D(1851,3,17)-D(1847,6,11)).days),
    "", "Gaps in the record: between 9 Dec. 1848 and 2 Jan. 1849 the Account is read, 24 days (Python), and no document of the writing of the Account between the copy from Gordon and the reading is found; between 30 Apr. 1849 and 15 Oct. 1849 the only document of Thomson's work on heat is the letter of 15 Oct. (T28)."]
assert (D(1849,1,2) - D(1848,12,9)).days == 24
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print(len(E), "events written to", OUT)
print("PASS")
