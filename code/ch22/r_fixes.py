r"""Stage R of chapter 22: the repairs of ch22/REVIEW-A.md and ch22/REVIEW-B.md, made in ch22/chapter22.md.
Each edit is (label, old text, new text); the old text must occur exactly once. A second run finds every new text and changes
nothing. The wording of the replacements is the wording that the reviews give, except where ch22/FIXES.md says otherwise.
Usage: python -X utf8 code/ch22/r_fixes.py
"""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = ROOT / "ch22" / "chapter22.md"
text = P.read_bytes().decode("utf-8")
E = []


def e(label, old, new):
    E.append((label, old, new))


# ---------------------------------------------------------------- A-B1: the letter of 30 May 1859 prints the factor 1/3 (Memoir vol. 2 p. 9)
e("A-B1 22.191",
  r"""**(22.191) The letter of 1859 has no factor $\tfrac13$.** [comparison by this book; PRINTED, Stokes, *Memoir*, vol. 2, p. 10, IMG; RECOMPUTED] The letter of 30 May 1859 prints "$\mu = MN\ell v = Mv/(\sqrt2\,\pi s^2)$" (the print has the Greek letter and a bar over the root; the formula was read on the image). This is (22.186) without the factor $\tfrac13$. If the same number $\sqrt{\mu/\rho} = .116$ and the speed 1505 feet per second were put into it, then $\ell = \mu/(\rho v) = 0.013456/18\,060$ inch $= 7.4508\times10^{-7}$ inch and $1/\ell = 1\,342\,152$, which is three times the $447\,384$ of (22.189): the path would be three times shorter. Gap: the letter does not say what $\mu$ is the coefficient of in the lines read, and it prints no number of Stokes or of a path in them; the comparison is of the formulae, and it does not say what Maxwell used in 1859. <!-- code: code/ch22/ep224_friction.py -->""",
  r"""**(22.191) The factor $\tfrac13$ in the letter of 1859.** [comparison by this book; PRINTED, Stokes, *Memoir*, vol. 2, pp. 9 and 10, IMG; RECOMPUTED] The letter of 30 May 1859 has the result with its factor. On p. 9 it says "I find for the force on unit of area" $F = \tfrac13MN\ell v\,\dfrac{du}{dr}$. It continues "Now you put" $F = \mu\,\dfrac{du}{dr}$, and it then prints $\mu = MN\ell v = \rho\ell v$. The factor $\tfrac13$ is lost between these two lines. The formula of p. 10, "$\mu = MN\ell v = Mv/(\sqrt2\,\pi s^2)$" (the print has the Greek letter and a bar over the root), does not have it either. The numbers of p. 9 are $\sqrt k = 930$ and $v = 1505$ feet per second, "$\sqrt{\mu/\rho} = .116$ in inches & seconds", $\ell = 1/447000$ of an inch, and 8,077,000,000 collisions per second for each particle. With the factor, $\ell = 3\times0.013456/18\,060$ inch, so $1/\ell = 447\,384$. Without it, $\ell = 7.4508\times10^{-7}$ inch and $1/\ell = 1\,342\,152$. **The printed $1/447000$ is the value with the factor.** The line for $\mu$ is therefore a slip, and the calculation of the path does not contain it. Gap: the manuscript was not seen, so this book does not say whether the slip is in the letter or in the print of 1907. <!-- code: code/ch22/ep224_friction.py -->""")
e("A-B1 caption", "The formula on this page has no factor 1/3. A print of 1907",
  "The formula on this page has no factor 1/3; the force on p. 9 of the same letter has it (22.191). A print of 1907")
e("A-B1 N3",
  r"""The letter of 30 May 1859 prints $\mu = M N \ell v = \rho \ell v$ with no factor 1/3; with that formula and $\sqrt{\mu/\rho} = .116$ the mean path would be **1/1 342 152** inch, three times shorter than the **1/447000** that the same page prints""",
  r"""The letter of 30 May 1859 prints the force with the factor, $F = \tfrac13MN\ell v\,du/dr$ (p. 9), and then $\mu = MN\ell v = \rho\ell v$ without it (pp. 9 and 10). Its path **1/447000** inch (p. 9) agrees with the form with the factor (**1/447 384**) and not with the form without it (**1/1 342 152**)""")
e("A-B1 22.38",
  "Result 4 of the abstract, the laws of diffusion, is not in the pages of the letter read.",
  "Result 4 of the abstract, the laws of diffusion, has a counterpart in the letter: the foot of p. 9 says that \"The rate of diffusion of gases depends on more particles passing a given plane in one direction than another\", and p. 10 names the experiments of Graham. The letter does not print the absolute rate of diffusion that the abstract says can be calculated.")
e("A-B1 22.181a", "$\\mu/\\rho = (.116)^2 = 0.013456$ square inch per second. <!-- code: code/ch22/ep224_friction.py -->",
  "$\\mu/\\rho = (.116)^2 = 0.013456$ square inch per second. The letter of 30 May 1859 prints the unit: \".116 in inches & seconds\" (*Memoir*, vol. 2, p. 9). <!-- code: code/ch22/ep224_friction.py -->")
e("A-B1 22.189", "The print gives no unit for $.116$ and no source for 930.",
  "Part I gives no unit for $.116$ and no source for 930; the letter of 1859 prints the unit (22.191).")
e("A-B1 table", "no unit printed | the unit is the inch and the second (the only reading that gives the print's $1/447\\,000$)",
  "no unit printed; the letter of 1859, p. 9, prints \"in inches & seconds\" | the unit is the inch and the second (the only reading that gives the print's $1/447\\,000$)")
e("A-B1 22.5 label", "vol. 2, p. 8 (head and first paragraph) and p. 10, IMG; type R for the print of 1907]",
  "vol. 2, pp. 8 to 10 (the head and first paragraph on p. 8, the numbers on p. 9, the sentences on p. 10), IMG; type R for the print of 1907]")
e("A-B1 note 221-10", "the sentences quoted on p. 10 (leaf [26](https://archive.org/details/memoirscientific02stokuoft/page/n23)), read",
  "the numbers and the force with its factor on p. 9 (leaf 25) and the sentences quoted on p. 10 (leaf [26](https://archive.org/details/memoirscientific02stokuoft/page/n23)), read")
e("A-B1 note 224-6", "), IMG; the date line and the sentence on the formula were read on the image",
  "), IMG, and p. 9 (leaf 25), IMG; the date line, the force with the factor and the sentence on the formula were read on the image")

# ---------------------------------------------------------------- A-B2: the printed pages 85 to 87 do not carry the withdrawn result
e("A-B2 l819", "The pages 85 to 87 carry a first result for the temperature of a column of gas under gravity, which an Addition of Monday 17 December 1866 withdraws.",
  "The paper as sent to the Royal Society also had a result for the temperature of a column of gas under gravity. The printed pages 85 to 87 have the corrected equation, and an Addition of Monday 17 December 1866 tells what was changed.")
e("A-B2 l825", "Section 22.8 ended on the pages 85 to 87 of the paper, which carry a first result for the temperature of a column of gas under gravity. Maxwell withdrew that result in an Addition that the print dates \"December 17, 1866\".",
  "Section 22.8 ended on the pages 85 to 87 of the paper. The paper as sent to the Royal Society gave a column of gas under gravity a temperature that is greater above than below, and the abstract of May 1866 prints that result (22.487a). The printed pages have the corrected equation (147), with an Addition that the print dates \"December 17, 1866\".")
e("A-B2 l895a", "The Addition of Monday 17 December 1866 withdraws two results. The first, that a column of gas cools with height",
  "The Addition of Monday 17 December 1866 tells of two earlier results and withdraws the one that was in the paper as sent. The first, which Maxwell says that he replaced when he found one of his mistakes, that a column of gas cools with height")
e("A-B2 l895b", "The second, that the column is warmer above, came from one factor",
  "The second, that the column is warmer above, was in the paper as sent and in the abstract; it came from one factor")

# ---------------------------------------------------------------- A-B3: a false conflict of two numbers
e("A-B3 N3", "Mean decrement **.1588574** printed against **.1589191** recomputed.",
  "Mean decrement **.1588574**: the rule of p. 253 read with \"second and fourth\" gives **.15885738**, in agreement; read with the printed words \"second and third\" it gives **.14299**.")
e("A-B3 22.241d", "The mean of the four printed decrements of the table is $0.1589191$, which is not the printed mean; this is the reason of the difference that was found earlier in this section, and the rule above explains it.",
  "The mean of the four printed decrements of the table is $0.1589191$. It is the result of a different rule, and it is not an error of the print.")

# ---------------------------------------------------------------- A-B4: a premise of the proof of the final state
e("A-B4 premises", "(22.123b) The proof in the smallest setting.** [derivation; Layer 2; RECOMPUTED] Premises (a) and (b).",
  "(22.123b) The proof in the smallest setting.** [derivation; Layer 2; RECOMPUTED] Premises (a) and (b), and a third one that the print does not name: (d) the mean is taken over one impact of every pair, with no weight for the speed of approach.")
e("A-B4 weighted", "The program checks the reflection on an exact example,",
  r"""Premise (d) is not necessary for the result. The rate of the impacts of the geometry $\mathbf u$ is proportional to $s = \mathbf u\cdot\mathbf q$ for $s > 0$ (the speed of approach, the sign of $\mathbf u$ being taken so that $s > 0$ is approach) and is zero for $s \le 0$. Let $w(s)$ be this weight. For components with the law (22.19), $\langle w\,s\,q\rangle = \langle w\,s^2\rangle\,C\mathbf u/(\mathbf u^{\mathsf T}C\mathbf u)$. The weighted change of $\langle qq^{\mathsf T}\rangle$ is $-2\big(\mathbf u\langle wsq\rangle^{\mathsf T} + \langle wsq\rangle\mathbf u^{\mathsf T}\big) + 4\langle ws^2\rangle\mathbf u\mathbf u^{\mathsf T}$, and it vanishes only if $C\mathbf u$ is parallel to $\mathbf u$, the same condition [derivation]. The program checks the reflection on an exact example,""")

# ---------------------------------------------------------------- B-B1: licence statements of two notes
e("B-B1 222-9", "The scan has a licence that limits reuse to text. Type D, IMG and OCR as stated.",
  "The item has the Public Domain Mark 1.0; Fig. 22.5 is an image of p. 21 of this scan. Type D, IMG and OCR as stated.")
e("B-B1 223-2", "The scan limits reuse to text, and no image of it is used. The misprint",
  "The item has the Public Domain Mark 1.0. The misprint")

# ---------------------------------------------------------------- B-B2: pages 23, 32 and 34 of Part II were read on the image
e("B-B2 l261", "Of these, the heads of XIV, XV and XVII, and the pages 22, 23, 25, 28 and 32, are known from machine text only; the other pages were read on the image.",
  "Of these, the heads of XIV and XVII, and the pages 22, 25 and 28, are known from machine text only; the other pages were read on the image.")
e("B-B2 l276", "The page 32 is known from machine text only. At the top of p. 33:",
  r"""Page 32 (IMG) gives the calculation. The energy of a particle is $E = \tfrac12\beta Mv^2$, "where $\beta$ is a coefficient, the experimental value of which is 1.634". With $J$ the mechanical equivalent of heat and $q$ "the transfer of heat in thermal units", the print has (60) $Jgq = -\tfrac34\,\beta plv\,\dfrac1T\dfrac{dT}{dx}$. Its inputs are $J = 772$ foot-pounds, $p = 2116$ pounds to the square foot, $l = 1/400000$ inch, $v = 1505$ feet per second and $T = 522$, "or 62° Fahrenheit". The result is (61) $q = (T' - T)/(40000\,x)$ for a stratum of air "$x$ inches thick". Recomputation from these inputs, with $g$ taken as the acceleration of gravity that turns the pressure in pounds into poundals, gives 41,303 in place of 40,000 [comparison by this book]. <!-- code: code/ch22/ep223_heats.py --> The print then takes a table of resistances from "Prof. Rankine's work on the Steam-engine, p. 259", "as computed from a Table of conductivities deduced by M. Peclet from experiments by M. Despretz": gold, platinum and silver 0.0036, copper 0.0040, iron 0.0096, lead 0.0198, brick 0.3306, and "Air by our calculation" 40000. The quotient $40000/0.0040$ is $10\,000\,000$. The page ends: "It appears, therefore, that the resistance of a stratum of air to the conduction of heat is about 10,000,000 times greater than", and p. 33 goes on. At the top of p. 33:""")
e("B-B2 l278", "its equations are on p. 35, and p. 34 is known from machine text only)", "its equations run from p. 34 to p. 35)")
e("B-B2 l362", "the first printing has no word \"times\". Gaps: **no test of the number 10,000,000 is printed**;",
  "the first printing has no word \"times\" on p. 37, and p. 32 has \"about 10,000,000 times greater than that of a stratum of copper of equal thickness\". Gaps: **the calculation of the number is printed on p. 32 (22.66e), and no experiment on the conduction of air is printed beside it**;")
e("B-B2 222-9", "Pages read on the image: 21, 24, 26, 27, 29, 30, 31, 33, 35, 36 and 37. Pages known from machine text only: 22, 23, 25, 28, 32, 34; the heads of XIV, XV and XVII are from machine text.",
  "Pages read on the image: 21, 23, 24, 26, 27 and 29 to 37. Pages known from machine text only: 22, 25 and 28; the heads of XIV and XVII are from machine text.")

# ---------------------------------------------------------------- B-B3, B-B4, A-N16: Clausius 1862 (22.365)
e("B-B3 22.365",
  "Clausius gives no number for copper; his numbers for lead (1400) and the note (7000 for copper) give a ratio of $5.0$ between the conductions of copper and of lead that this book does not check. Whether the two oversights that Clausius names are in Maxwell's calculation is not decided here; the page of Rankine was not opened.",
  r"""Clausius gives no number for copper. The table that Maxwell prints on p. 32 of Part II (22.66e) has 0.0198 for lead and 0.0040 for copper, a ratio of 4.95, and $1400\times4.95 = 6930$, which agrees with the "about 7000" of the note. The same page supports the two statements of Clausius in part. It cites "Prof. Rankine's work on the Steam-engine, p. 259", so the source is the one that Clausius names. Its number for air, 40000, comes from a speed in feet per second, so it refers to a second, and it is divided by the table's 0.0040 with no factor of time. If the table refers to an hour, as Clausius says, the quotient must be divided by 3600, and also by 0.4536 for the second oversight: $10\,000\,000/(3600\times0.4536) = 6124$ for copper, and $40000/(0.0198\times3600\times0.4536) = 1237$ for lead, against the 1400 of Clausius, who uses his own number for air [comparison by this book]. <!-- code: code/ch22/ep227_clausius.py --> Open: the page of Rankine was not opened, so the hour as his unit of time and the factor 0.4536 rest on Clausius.""")
e("B-B4 22.365", "He adds that the phenomenon \"kann man sogar ... als einen neuen Bestätigungsgrund für die Hypothese anführen\" (can even be cited as a new ground of confirmation of the hypothesis).",
  "He adds: \"Ja man kann hiernach sogar dieselbe Erscheinung, welche mit besonderem Nachdrucke gegen die Hypothese geltend gemacht wurde, als einen neuen Bestätigungsgrund für die Hypothese anführen.\" (translation by this book: \"Indeed one can, after this, even cite the same phenomenon, which was urged with special emphasis against the hypothesis, as a new ground of confirmation for the hypothesis.\")")
e("A-N16 22.365", "Open: **the page 405 was read in machine text only; the number 4356 there is most likely a misreading of the 4536 of Clausius, and an image is needed.**",
  "The image of p. 405 has .4356, \"the ratio of the English pound to the kilogramme\", with \"1400 times\" and \"about 7000 times\". Clausius prints 0,4536, which is the right value, so the note of 1890 has two digits in the wrong order.")
e("A-N16 22.365b", "in the machine text of that page the number printed after \"have still to be multiplied by\" reads 4356, the figures 4 3 5 6 are the figures of 0.4536 in a different order, and the note says",
  "on the image of that page the number printed after \"have still to be multiplied by\" reads .4356, the figures 4 3 5 6 are the figures of 0.4536 in a different order, and the note says")
e("A-N16 not found", "which this book does not recompute; the numbers \"4356\" of the note of Niven, which stand on machine text only.", "which this book does not recompute; p. 259 of Rankine's work on the steam-engine, which was not opened.")
e("A-N16 note 223-7", "reprint vol. 1 p. 405, footnote, machine text only; the fractions in that note are damaged in the machine text, and the numbers 4356, 1400 and 7000 are legible.",
  "reprint vol. 1 p. 405, footnote, IMG; the note has 5/12 in place of 1/2.")

# ---------------------------------------------------------------- B-B5, B-B6, B-B7, B-B8
e("B-B5", "- Named only: Bernoulli, Herapath, Joule, Krönig (named on p. 19 of Part I); Jochmann (named by Clausius as the author of objections); Poisson, Forbes, Everett, Graham's source Brande, Peclet, Rankine, Regnault (inputs of the paper of 1867).",
  "- Named only: Bernoulli, Herapath, Joule, Krönig (named on p. 19 of Part I); Rankine, Peclet and Despretz (the sources of the table of resistances on p. 32 of Part II; Clausius names the first two again in 1862); Jochmann (named by Clausius as the author of objections); Poisson, Forbes, Everett, Rankine, Regnault, and Brande's Journal as the place of a print of Graham (the paper of 1867).")
e("B-B6 head", "Maxwell measures the friction of air in 1865 and 1866, compares it with Meyer's value,",
  "Maxwell measures the friction of air in 1865, reads the result on 8 February 1866, compares it with Meyer's value,")
e("B-B6 rule", "**It does not write that the experiment of 1866 tested the law of speeds**: it tested",
  "**It does not write that the experiments of 1865 tested the law of speeds**: they tested")
e("B-B7 a", "It differs from the lecture in four numbers.", "Two of its numbers differ from those of the lecture.")
e("B-B7 b", "The abstract says that \"experiments, in which the temperature ranged from 50 to 185 F., agreed with the theory to within 0.8 per cent.\"; this figure",
  "The abstract says: \"Experiments, in which the temperature ranged from 50° to 185° F., agreed with the theory to within 0.8 per cent.\"; this figure")
e("B-B7 label", "pp. 14 to 17, IMG for pp. 16 and 17]", "pp. 14 to 17, IMG for pp. 15 and 17]")
e("B-B7 c", "The abstract gives the page of Meyer's paper in Poggendorff's *Annalen* 113 as \"p. 383\" and the lecture's note gives \"p. 55\".",
  "The abstract cites Meyer's paper in Poggendorff's *Annalen* 113 at \"p. 383\", and the lecture's note cites it at \"p. 55\". The two do not conflict: the paper \"Ueber die Reibung der Flüssigkeiten\" is printed in three parts, which begin on pp. 55, 193 and 383 (machine text of the volume).")
e("B-B7 d", "[comparison by this book] This book does not decide which print has the printer's slip in each case, and it uses the lecture's numbers.",
  "[comparison by this book] This book does not decide which print is wrong on the probable error and on the temperature coefficient, and it uses the lecture's numbers.")
e("B-B8 l663", "One more critic of the law of 1860 has not yet been read: Clausius, who in 1862 treated the conduction of heat. The next section reads him.",
  "One more critic of the paper of 1860 has not yet been read: Clausius, who in January 1862 printed a paper on the conduction of heat and judged the calculation of Maxwell in it. The next section reads him.")
e("B-B8 l669a", "Section 22.6 ended with two critics of the law of 1860.", "Section 22.6 ended with two critics of the paper of 1860.")
e("B-B8 l669b", "His letter of Wednesday 25 April 1860 corrected the mean relative speed of Part I (section 22.2), and no printed answer to it was found.",
  "His letter of Wednesday 25 April 1860 gave another mean relative speed, $\\tfrac43$ in place of $\\sqrt2$, for molecules of one speed (section 22.2), and no printed answer to it was found.")

# ---------------------------------------------------------------- A non-blocking
e("A-N1", "Clausius answers in print on 25 April 1860 and again in 1862.", "Clausius answers in a letter dated 25 April 1860, printed in June 1860, and again in 1862.")
e("A-N2", "The first printed exchange of the chapter runs in one direction.", "The first printed judgement of the chapter runs in one direction.")
e("A-N3", "covers a factor of $2.46$, which is the ratio $.0003/1.064\\times10^{-4} = 2.8$ of his viscosity to that of Stokes, divided by the ratio of the speeds.",
  "covers a factor of $2.46$. Meyer's inputs are $\\eta = 0.0003$, $770\\rho = 1$ and $u = 480$ m per second, so $\\ell = 3\\eta/(\\rho u) = 0.000144$ mm, which he prints as $0.00014$. His $\\eta/\\rho$ is $2.66$ times the $\\mu/\\rho = (.116)^2$ square inch per second of Maxwell, his speed is $1.046$ times $1505$ feet per second, and $2.66/1.046 = 2.54$; the rounding to $0.00014$ brings it to $2.46$.")
e("A-N5", "With $\\phi$ the angle between the original direction and the direction after impact,",
  "With $\\phi$ the print's angle $APa$ between the original direction, drawn back from the point of impact, and the direction after impact (the path turns through $\\pi - \\phi$),")
e("A-N5 N6", "$\\phi$ the angle between the direction before and after an impact (N2 gives $\\phi$ another meaning)",
  "$\\phi$ the print's angle $APa$ between the original direction, drawn back from the point of impact, and the direction after impact (N2 gives $\\phi$ another meaning)")
e("A-N6", "the net transfer across the plane per path is the same $MB(z + z')$.",
  "the net transfer across the plane per pair of one path downward and one path upward is the same $MB(z + z')$.")
e("A-N8", "a ratio $1.0278$ over a pressure ratio of $59.8$ is $s = 0.0068$,", "the ratio $1.0278$ over the pressure ratio $25.58/0.56 = 45.7$ is $|s| = 0.0072$,")
e("A-N9 22.8", "$s = \\ln1.2624/\\ln1.2617 = 1.0025$", "$s = \\ln1.2624/\\ln1.2617 = 1.0023$")
e("A-N10", "1.011 to 1.016 with the Leahy factor", "1.011 to 1.017 with the Leahy factor")
e("A-N11 a", "with the assumptions (a) to (f) of the report;", "with the assumptions (a) to (c) of (22.182) to (22.184);")
e("A-N15", "The last sentence", "The last sentence") if False else None
e("A-N17 a", "Kensington, W., 28th January 1862\"", "Kensington, London, W., 28th January 1862\"")
e("A-N17 b", "Gap: the sentences were read on the machine text only; the *Life* has no more of the letter in the lines read.",
  "The letter goes on (p. 332, IMG): \"This seems rather a curious result, and an additional phenomenon, explained by the 'collision of particles' theory of gases. Still one phenomenon goes against that theory - the relation between specific heat at constant pressure and at constant volume, which is in air = 1.408, while it ought to be 1.333.\" This is a fourth wording by Maxwell of the result of (22.128), dated 1862.")
e("A-N17 c", "p. 332, machine text; type D for the letter, type R for the print of 1882] A letter printed", "p. 332, IMG; type D for the letter, type R for the print of 1882] A letter printed")
e("A-N17 d", "p. 332, machine text, [`lifeofjamesclerk00campuoft`](https://archive.org/details/lifeofjamesclerk00campuoft); the date line and the sentence were not read on the image.",
  "p. 332, IMG, [`lifeofjamesclerk00campuoft`](https://archive.org/details/lifeofjamesclerk00campuoft); the date line and the sentences were read on the image.")
e("A-N17 e", " The letter is read on machine text only. Type D for the letter; type R for the print of 1882; OCR only.", " Type D for the letter; type R for the print of 1882.")
e("A-N17 128", "This book prints the three and does not choose among them.",
  "A fourth wording is in the letter of 28 January 1862 (22.193): \"Still one phenomenon goes against that theory\". This book prints the three and does not choose among them.")
e("A-N18", "and this book did not open them on the image.", "and pp. 332 and 342 were read on the image in the repair stage, and the name is on neither.")
e("A-N20 a", "The next paper of Maxwell on the theory of gases is the one that he reads on 31 May 1866,", "The next paper of Maxwell on the dynamical theory of gases is the one that he reads on 31 May 1866,")
e("A-N20 b", "The next paper of Maxwell on gases in the documents read is", "The next paper of Maxwell on the dynamical theory of gases in the documents read is")
e("A-N21", "Two columns of those gases in contact at the bottom", "Two columns, one of air and one of the gas with $\\beta = 1$, in contact at the bottom")
e("A-N22", "a test of the number 10,000,000 of the Report.", "a test of the number 10,000,000 of Part III, p. 37.")
e("A-N25", "This book's derivation is by the conservation of momentum and of living force.",
  "This book's derivation is by the conservation of momentum and of living force. Premise: the spheres are smooth, so the force of the impact acts only along the line of centres. The components perpendicular to that line do not change, and their living force cancels.")
e("A-N15 quote", "The sentence \"we are warranted in concluding that the viscosity is really proportional\"", "The sentence \"warrants us in concluding that the viscosity is really proportional\"")

# ---------------------------------------------------------------- B non-blocking
e("B-N1", "New Style. Weekdays and day counts are those of<!-- code: code/ch22/units.py §1 -->", "New Style. Weekdays and day counts are computed by this book<!-- code: code/ch22/units.py §1 -->")
e("B-N2 a", "that calls his first assumption \"precarious\" and replaces it.", "that says that his first assumption \"may appear precarious\" and replaces it.")
e("B-N4", "with which we are more familiar,", "with which we are more familar [sic],")
e("B-N5", "The words \"soll darstellen\" (is to represent)", "The words \"darstellen soll\" (is to represent)")
e("B-N6", "Five sentences of p. 51 name a living author.", "Five sentences of pp. 50 to 51 concern a living author; Herapath is named on p. 50.")
e("B-N7", "## 22.5 Thomson's problem of January 1865, and the apparatus", "## 22.5 Maxwell's problem for Thomson, January 1865, and the apparatus")
e("B-N9", "Public domain by age (Thomson died in 1907, the print is of 1910 and Thompson died in 1916).",
  "Public domain by age (Thomson died in 1907, the print is of 1910 and Thompson died in 1916). The photographer is not named in the book; the plate is by Emery Walker (died 1933).")
e("B-N10", "The abstract has eight numbered points (p. 16 is known from machine text only).", "The abstract has eight numbered points (pp. 15 to 16, IMG).")
e("B-N10 note", "read on the image; p. 16 is machine text only. The scan limits reuse to text. Type D, OCR for p. 16.", "read on the image; p. 16 was read on the image (leaf 352). The scan limits reuse to text. Type D, IMG.")
e("B-N11", "Part I of January 1860 ended its result on the friction of a gas with a sentence about the one experiment that its author knew, and with a question to Stokes in a letter of the year before (22.187 and 22.191a of section 22.4).",
  "Part I of January 1860 ended its result on the friction of a gas with a sentence about the one experiment that its author knew. A letter to Stokes of the year before had asked him a question on the same point (22.187 and 22.191a of section 22.4).")
e("B-N12", "Thursday 5 January 1865, and the railway day \"Jan 3\" is Tuesday 3 January 1865 if",
  "The letter is of Thursday 5 January 1865. The railway day \"Jan 3\" is Tuesday 3 January 1865 if")
e("B-N13", "The three days of the print are therefore", "The four days of the print are therefore")
e("B-N14 a", "that chapter reads the years 1868, 1867, 1871 and 1872.", "that chapter reads the years 1867, 1868, 1871 and 1872.")
e("B-N14 b ALL", "a value that no distribution of speeds without direction has.", "a value that no distribution of velocities that is the same in all directions has.")
e("B-N21", "The unit of the scale is not printed on that page.",
  "The unit of the scale is not printed on that page; p. 252 gives it: one division is 1'.7 of arc, read to tenths. If the last figure is a tenth, the first arc, 8309 - 1740 = 6569, is 656.9 divisions, or about 18 degrees 37', which is within the 19 degrees 36' of the scale [comparison by this book].")


# ---------------------------------------------------------------- more A non-blocking
e("A-N19", "and says \"I have done so as an exercise in mechanics.\" Gap: the print of 1907",
  "and says \"I have done so as an exercise in mechanics.\" The same page prints a judgement on Clausius: \"it is well to know that Clausius' (or rather Herapath's) theory is wrong\", with the editor's footnote \"i.e. inadequate\" (p. 10, IMG; private letter, type R for the print). Gap: the print of 1907")
e("A-N6 b", "and that it keeps it along the path.",
  "and that it keeps it along the path. The letter of 30 May 1859 states the assumption on p. 9 (IMG): \"their mean velocity, that of their centre of gravity, is that of the layer from which they started\".")
e("A-N11 b", "the lecture tests the density over a ratio of 59.8 and finds L differing by 0.77 per cent", "the lecture tests the density over a ratio of 59.8 and finds L differing by 0.77 per cent in one pair of experiments (75 and 77)")
e("A-N23", "For two gases with particle masses $P$ and $Q$ at the same temperature, (22.29) gives",
  "Premise: equal temperature means equal mean living force of translation. For two gases with particle masses $P$ and $Q$ at the same temperature, (22.29) gives")
e("A-N13 b", "The print gives no spread of single experiments. Experiment 62",
  "The print gives no spread of single experiments. If the coefficients of rows 2 and 5 are reduced in the ratio of the recomputed $Q$ of case 2 (on the uncorrected $I$) to the printed $.007398$, with the print's $m$, $K_1$ and $K_2$, the two differences become $-0.3$ and $+0.2$ per cent [comparison by this book]. Experiment 62")
e("A-N9 prob", "equal $1.0025$; find $n$ from $n = (2\\cdot1.0025 + 3)/(2\\cdot1.0025 - 1)$", "equal $1.0023$; find $n$ from $n = (2\\cdot1.0023 + 3)/(2\\cdot1.0023 - 1)$")
e("A-N24 220-3", "the order is the choice of this book.", "the order is the choice of this book. Type H.")
e("A-N24 221-2", "A search of Part I for \"Cannizzaro\" and \"atomic weight\" and found 0 hits,", "A search of Part I for \"Cannizzaro\" and \"atomic weight\" found 0 hits,")


# ---------------------------------------------------------------- labels and code comments for the new numbers
e("R label 22.66e", "[historical claim; PRINTED, p. 31 to p. 33, IMG for the foot of p. 31 and the top of p. 33]", "[historical claim; PRINTED, p. 31 to p. 33, IMG; RECOMPUTED]")


# ---------------------------------------------------------------- the last non-blocking items of both reviews
e("B-N3 a", "so I am working it out again.\" No other document of Maxwell on Clausius",
  "so I am working it out again.\" The letter goes on (p. 336, IMG): \"Several experimental results have turned up lately, rather confirmatory than otherwise of that theory.\" It does not name the experiments. No other document of Maxwell on Clausius")
e("B-N3 b", "of 30 May 1859 (section 22.4). The index of the *Life*", "of 30 May 1859 (section 22.1). The index of the *Life*")
e("B-N8", "The letter links the problem to the calculation of the viscosity of the gas in the apparatus with the disc between two discs.[^225-6]",
  "The letter links the problem to the calculation of the viscosity of the gas in the apparatus with the disc between two discs. Fig. 9 of Plate IX of the lecture (Plate XXI of the first printing) shows a net of curves of the same kind as the first drawing of the letter; neither print says that the two drawings are of one problem.[^225-6]")
e("A-N14", "I have corrected them where they occur.\" The text of p. 263",
  "I have corrected them where they occur.\" The Note does not agree with the tables in two words: the equations in $m$ are in Table III, and a moment of inertia that is too large makes their coefficients too small, not too large [comparison by this book]. The direction of the correction of $\\mu$ is right. The text of p. 263")
e("B-N17 a", "The sign of eq. (7): $p^2 - q^2 = \\rho\\ell/\\mu$ (first printing) against $q^2 - p^2 = \\rho\\ell/\\mu$ (reprint, the derived one).",
  "The sign of eq. (7): $p^2 - q^2 = \\rho l/\\mu$ (first printing) against $q^2 - p^2 = \\rho l/\\mu$ (reprint, the derived one).")
e("B-N17 b", "(21 Sept. 1859 is the day that Part I's footnote names); the thread between Maxwell and Clausius is read in one account as one direction and in another as judgement in print on each side: the chapter writes \"judgement in print\" for each of the two prints and states no tie.",
  "(21 Sept. 1859 is the day that Part I's footnote names).")
e("B-N20 1", "(one speed for all, or the law of Prop. IV).", "(one speed for all, or the law of Prop. IV); the manuscript of the letter of 30 May 1859 and an answer of Stokes to it.")
e("B-N20 2", "an answer of Maxwell to the letter of Clausius of 25 April 1860 in the pages read.", "an answer of Maxwell to the letter of Clausius of 25 April 1860 in the pages read; the day of the reading at Oxford.")
e("B-N20 4", "the name of the experiment that the page calls \"the only experiment I have met with on the subject\".", "the name of the experiment that the page calls \"the only experiment I have met with on the subject\"; the sense of the $\\mu'$ of Stokes; the person to whom the letter of 28 January 1862 is addressed.")
e("B-N20 5", "the letters between Maxwell and Thomson of January 1865, which are not found.", "the letters between Maxwell and Thomson of January 1865, which are not found; Plate XXI of the first printing, which was not opened.")
e("B-N20 9", "the values of Everett.", "the values of Everett; the edition of the letters by Harman, which was not read.")


# ---------------------------------------------------------------- N6 rows for the letters of the new passages
e("R N6 rows", "| §22.9 | $\\delta_3$, $\\sigma$, $\\theta$, $t$ | $\\delta_3$ the print's symbol for the change of a quantity by the force; $\\sigma$ the ratio of Poisson; $\\theta$ the absolute temperature (N1, rule 7); $t$ the time |",
  "| §22.9 | $\\delta_3$, $\\sigma$, $\\theta$, $t$ | $\\delta_3$ the print's symbol for the change of a quantity by the force; $\\sigma$ the ratio of Poisson; $\\theta$ the absolute temperature (N1, rule 7); $t$ the time |\n"
  "| §22.2 | $J$, $g$, $l$ | in the print's formula (60) of Part II, p. 32: $J$ the mechanical equivalent of heat in foot-pounds, $g$ the print's letter in the product $Jgq$, which this book takes as the acceleration of gravity (the page does not say what it is), $l$ the print's mean path in inches (N1, rule 4 writes $\\ell$) |\n"
  "| §22.4 | $k$, $r$ | $k$ the print's pressure constant of the letter of 1859 and of Part I ($\\sqrt k = 930$ feet per second; N1, rule 5 writes $\\kappa$); $r$ the distance across the layers in the print's $du/dr$ |")


# ---------------------------------------------------------------- last small items
e("A-N24 645", "the absolute value of the viscosity.\" Table V ends", "the absolute value of the viscosity ...\" Table V ends")
e("B-N2 b", "the same law re-derived in 1867 with the earlier assumption called \"precarious\" |", "the same law re-derived in 1867 with the earlier assumption said \"may appear precarious\" |")
e("B-N2 c", "the word \"precarious\" is not in Parts I to III and is Maxwell's word of 1867 for this same step (section 22.8).", "the words \"may appear precarious\" are not in Parts I to III and are Maxwell's words of 1867 (p. 62) for this same step (section 22.8).")
e("A-N24 1004", "| §22.8 | $g$, $k$, $m$, $r$, $t$, $v$, $\\varepsilon$ | $v$ the speed of a molecule; $g_1 = \\ln f_1$, $g_2 = \\ln f_2$ and $g$ a positive constant;", "| §22.8 | $c$, $g$, $k$, $m$, $r$, $t$, $v$, $\\varepsilon$ | $v$ the speed of a molecule; $g_1 = \\ln f_1$, $g_2 = \\ln f_2$ and $c$ a positive constant;")

# ---------------------------------------------------------------- notation
e("B-N15 rule 1", "1. One symbol has one meaning in the chapter.", "1. One symbol has one meaning in the chapter, except where N6 gives a letter another meaning in one section.")
e("B-N15 rule 5", "the chapter writes $k$ only inside a quotation.", "the chapter writes $k$ only inside a quotation and in the sections that N6 names.")
e("B-N15 rule 7", "is the lecture's absolute temperature; In sections", "is the lecture's absolute temperature. In sections")
e("B-N16 a", "the slip $\\beta = .0027$ inch (p. 264); **the chapter writes $\\beta_s$ for the slip** |", "the slip $\\beta = .0027$ inch (p. 264) |")
e("B-N16 a2", "| $b$, $\\beta_s$ |", "| $b$, $\\beta$ |")
e("B-N16 b", "(XIII) to (XVIII) (pp. 47 to 53); the chapter writes $K_C$ |", "(XIII) to (XVIII) (pp. 47 to 53) |")
e("B-N18", "Part I numbers its equations (1) to (60) or so,", "The three Parts of 1860 number their equations in one series (Part I ends with (25), and p. 34 of Part III has (64)),")
e("B-N19 b", "in 22.1: the Gauss integral $\\int \\mathrm{e}^{-x^2/\\alpha^2}dx$; in 22.4: not used |", "in 22.1: the Gauss integral $\\int \\mathrm{e}^{-x^2/\\alpha^2}dx$ |")
e("B-N19 c", "the angle between the directions of two particles (as in N1, rule 7, the angle of an encounter) |", "the angle between the directions of two particles |")

for label, old, new in E:
    pass

ok = chg = 0
for label, old, new in E:
    if old == new:
        continue
    n = text.count(old)
    if (old not in text and new in text) or (old in new and new in text):
        ok += 1
    elif label.endswith(" ALL") and n >= 1:
        text = text.replace(old, new)
        chg += 1
    elif n == 1:
        text = text.replace(old, new)
        chg += 1
    elif n == 0 and text.count(new) >= 1:
        ok += 1
    else:
        print("FAIL", label, "old occurs", n, "times; new occurs", text.count(new))
        sys.exit(1)
P.write_bytes(text.encode("utf-8"))
print(f"{chg} edits applied; {ok} already applied; {len(E)} in the list PASS")
