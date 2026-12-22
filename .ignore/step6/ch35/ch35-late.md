STATUS: COMPLETE

# Chapter 35, late source task

Access marks: `IMG` = read on the page image for this report; `OCR` = machine text only; `REC` = record only; `NO` = NOT OPENED (this does not mean "missing"). Run date 2026-12-22. Scans: `https://archive.org/details/<item>`; page image = `https://archive.org/download/<item>/page/nK_w1000.jpg`.

## 1. Boltzmann's paper on ensembles (1884; Crelle 98)

**Short answer.** Boltzmann names three things: Monode (the general stationary collection), Holode (the collection with density $e^{-h(\chi+\psi)}$) and Ergode (the Monode that only the energy equation restricts). For Holoden and Ergoden the paper states that the kinetic energy is an integrating denominator of the added heat, so the second-law analogy holds. A Holode matches Gibbs's canonical ensemble; an Ergode matches Gibbs's microcanonical ensemble. Gibbs's book of 1902 does not name this paper.

### 1.1 The printings

- **Read here:** L. Boltzmann, "Ueber die Eigenschaften monocyklischer und anderer damit verwandter Systeme", Journal für die reine und angewandte Mathematik (Crelle) 98, pp. 68-94, title p. 68 (`IMG`). Item `sim_journal-fuer-die-reine-und-angewandte-mathematik_1885_98`; K = page + 3. `IMG`: pp. 68, 75-81, 90. p. 82 and the text quoted as `OCR` were read in machine text; the other pages of the paper (§§ 1-2 after p. 68 in part, and pp. 83-89, 91-94) were not read for this report (the collected edition's end was sampled).
- p. 68, footnote (`IMG`): "Die ersten drei Paragraphen sind ein wenig veränderter Abdruck aus den Sitzungsber. der Wien. Akad. 110, p. 231—245, die übrigen sind neu." **Misprint:** "110" for 90. The collected edition prints "Wien. Ber. 90. S. 231. 1884".
- **Collected edition:** Wissenschaftliche Abhandlungen III (1909), No. 73, pp. 122-152, item `wissenschaftliche-abhandlungen` (`OCR`). Its footnote 1 (`OCR`): first three sections "beinahe gleichlautend in Wien. Ber. 90. S. 231. 1884"; announcements Wien. Anz. 21, p. 153 (17 July) and p. 171 (9 October 1884); "Diese Arbeit wurde in einem gewissen Sinne später berichtigt; siehe dieser Band Nr. 138." The text of No. 138 (Wien. Ber. 111, 1902, `OCR`) corrects the belt-pulley example of Crelle p. 87 (collected p. 143), on non-holonomic coordinates. It does not touch the definitions below.
- **Sitzungsberichte 90 (1884), p. 231 onward: `NO`.** So the words below are the words of Crelle 98 (printed 1884 and 1885). Do not say that they were compared with the Vienna printing.
- The paper ends "Graz, den 9. Oktober 1884" (collected edition, p. 152, `OCR`); the footnote on p. 68 dates the Berlin papers it answers to March 1884.
- Dating for the text: write "Boltzmann's paper of 1884, here from the reprint in Crelle 98".

### 1.2 The aim (p. 68, `IMG`)

> Der vollständigste mechanische Beweis des zweiten Hauptsatzes bestünde offenbar in der Darlegung, dass bei jedem beliebigen mechanischen Vorgange Gleichungen bestehen, welche denen der Wärmelehre analog sind.

Boltzmann says that this general proposition does not seem to be correct, and that the mechanical conditions of heat motion are not known. So the task is to find "alle Systeme, welche mit dem Verhalten warmer Körper mehr oder weniger Analogie zeigen". The paper credits Helmholtz (Berlin reports, 6 and 27 March 1884) with first putting the question this way, and takes up Helmholtz's "monocyklisch" systems.

### 1.3 Monode and Orthode (p. 75, `IMG`)

> Ich möchte mir erlauben, Systeme, deren Bewegung in diesem Sinne stationär ist, als monodische oder kürzer als Monoden zu bezeichnen. Sie sollen dadurch charakterisirt sein, dass die in jedem Punkte derselben herrschende Bewegung unverändert fortdauert, also nicht Function der Zeit ist, solange die äusseren Kräfte unverändert bleiben, und dass auch in keinem Punkte und keiner Fläche derselben Masse oder lebendige Kraft oder sonst ein Agens ein- oder austritt. Ist die lebendige Kraft integrirender Nenner des Differentiales $dQ$ der auf directe Steigerung der inneren Bewegung gerichteten Arbeit, so will ich sie als Orthoden bezeichnen. Für alle Orthoden gelten Gleichungen, welche denen der mechanischen Wärmetheorie vollkommen analog sind.

Meaning: a Monode is a stationary system (for example a ring of fluid, or a collection of copies). An Orthode is a Monode for which $dQ/L$ is an exact differential ($L$ = kinetic energy). The paper writes $dQ=d\Phi+dL+\Sigma P\,dp=2L\,d\log s$ ($\Phi$ = potential energy, $p$ = slow parameters).

### 1.4 Holode (§ 3, "1. Fall", pp. 76-78, `IMG`)

Setting (p. 76): a system with coordinates $p_1\dots p_g$, momenta $r_1\dots r_g$, kinetic energy $\psi$, potential energy $\chi$. Very many ($N$) copies, "jedes System von jedem andern völlig unabhängig" (p. 77). Their distribution is prescribed (p. 77):
$$dN=Ne^{-h(\chi+\psi)}\frac{\sqrt{\Delta}\,d\sigma\,d\tau}{\iint e^{-h(\chi+\psi)}\sqrt{\Delta}\,d\sigma\,d\tau},\qquad d\sigma=\Delta^{-1/2}dp_1\dots dp_g,\quad d\tau=dr_1\dots dr_g.$$

> Der Inbegriff aller dieser Systeme bildet eine Monode im früher definirten Sinne (vgl. hierüber namentlich Maxwell l. c.), und ich will die so definirte Gattung von Monoden mit dem Namen Holoden bezeichnen. Jedes der Systeme nenne ich ein Element der Holode.

**Proved (pp. 77-78):** total kinetic energy $L=Ng/2h$; total potential energy $\Phi=N\bar\chi$; then (p. 78)

> Die lebendige Kraft $L$ ist integrirender Nenner von $\delta Q$; alle Holoden sind daher orthodisch, und es müssen folglich auch die übrigen wärmetheoretischen Analogien bestehen.

with $s=h^{-1/2}\left(\int e^{-h\chi}d\sigma\right)^{1/g}e^{h\bar\chi/g}$ and $dQ=2L\,d\log s$. So the entropy analogue of the Holode is $2\log s$.

**Slip on p. 77 (`IMG`):** inside the Holode paragraph the print says "Die Bewegungsintensität der ganzen Ergode, also sowohl $L$ als auch $\Phi$ sind nur von $h$ und den $p_a$ abhängig". The sense needs "Holode". The collected edition also prints "Ergode" there (`OCR`). Do not quote this sentence as a statement on the Ergode.

### 1.5 Ergode (§ 3, "2. Fall", pp. 78-79, `IMG`)

First the general case: $N$ copies that all satisfy integrals $\varphi_1=a_1,\dots,\varphi_k=a_k$, with a prescribed density (determinant formula); this collection is called a Monode. Then (p. 79):

> Jedes einzelne System heisst wieder ein Element. Monoden, welche nur durch die Gleichung der lebendigen Kraft beschränkt sind, will ich als Ergoden, solche, welche ausser dieser Gleichung auch noch durch andere beschränkt sind, als Subergoden bezeichnen.

The Ergode is defined by the density $dN\propto dp_1\dots dp_g\,dr_1\dots dr_{g-1}/(\partial\psi/\partial r_g)$ on the surface of equal energy $\chi+\psi=(\Phi+L)/N$.

**Stated with formulas (p. 79):** $\Phi=N\int\chi\psi^{g/2-1}d\sigma/\int\psi^{g/2-1}d\sigma$, $L=N\int\psi^{g/2}d\sigma/\int\psi^{g/2-1}d\sigma$, and

> $L$ ist wieder integrirender Factor von $\delta Q$, die dazu gehörende Entropie ist $\log\left(\int\psi^{g/2}d\sigma\right)^{2/g}$

The word "Factor" is the print's; on p. 78 the Holode has "Nenner". The sense is integrating denominator.

**Limit of the proof.** The paper rests the ergode formulas on Boltzmann's paper of April 1871 (Vienna reports 63) and Maxwell 1878, extended to general coordinates (pp. 80-81). p. 81 (`IMG`): "Den ausführlichen Beweis werde ich in einer späteren Abhandlung mittheilen."

**Other names.** Planoden (p. 80, `IMG`): sub-ergodes with equal energy and equal constants of the three area (angular momentum) equations; "im allgemeinen nicht mehr orthodisch". p. 82 (`OCR`): one system that runs through all states compatible with the energy equation is called "Isomonode", with $N=1$.

**Ensemble and single system (p. 90, footnote, `IMG`):**

> Jedesmal, wenn jedes einzelne System der Monode im Verlaufe der Zeit alle an den verschiedenen Systemen gleichzeitig neben einander vorkommenden Zustände durchläuft, kann an Stelle der Monode ein einziges System gesetzt werden.

The same footnote adds two conditions: the slow parameters change so slowly that they are constant during the time the system needs for all its states, and they change uniformly in that time. It calls such a Monode "isodisch". p. 90 (body, `IMG`) gives a counterexample: the two-axle device of Fig. 1 is not an Ergode, because the velocities do not take all pairs of values that the energy equation allows. **Consequence for the text:** in this paper an Ergode is a collection of systems, not one trajectory. The replacement of the collection by one system is a separate condition, stated in a footnote and not proved for any gas.

### 1.6 What Gibbs's ensembles share with these (this report's reading, not a statement of either source)

| Boltzmann 1884 | Gibbs 1902 | Shared | Difference |
|---|---|---|---|
| Holode, $e^{-h(\chi+\psi)}$ | canonical, $e^{(\psi_G-\epsilon)/\Theta}$ (Gibbs ch. IV) | same density, $h=1/\Theta$; independent copies; thermodynamic analogy from averages | Boltzmann writes $dQ=2L\,d\log s$ with total $L$ of $N$ copies; Gibbs writes $d\bar\epsilon=-\Theta\,d\bar\eta+\dots$ per system. Gibbs's $\psi_G$ is a free energy, not Boltzmann's kinetic energy $\psi$ |
| Ergode | microcanonical (Gibbs ch. X) | uniform on the energy surface in the sense of a thin shell; temperature analogue from the mean kinetic energy | Boltzmann's entropy $\log(\int\psi^{g/2}d\sigma)^{2/g}$ is $(2/g)\log V$ plus a constant, where $V$ = phase volume inside the energy surface; Gibbs uses $\log V$ with $V$ for the volume (his pair $(e^{-\varphi}V,\log V)$, p. 178 region, REPORT 39.2) and takes it as less complete than the canonical pair |

The factor $2/g$ comes from the choice of the integrating denominator: $L$ total against the energy per degree of freedom. The check script tests the Holode and Ergode relations numerically for one oscillator.

### 1.7 Does Gibbs 1902 name the paper?

**No, in the places that name Boltzmann.** REPORT 39.2 (EVIDENCE.md Part 39): the preface (pp. vii-xii) names Boltzmann as a founder and for Jacobi's last multiplier; the footnotes on pp. 26, 69 and 167 cite only papers of 1871 (Vienna reports 63). The preface gives "perhaps first found" for the consideration of many systems to Boltzmann 1871, not 1884. The book has a table of contents; its text ends on p. 207 and no index of names or subjects follows in the scan `elementaryprinci00gibbrich`. A search of the whole machine text finds no "ergod", "holode", "Helmholtz", "Crelle", "monocycl", "1884" or "1885"; six lines name Boltzmann. Allowed sentence: "Gibbs's book does not cite the paper of 1884." Not allowed: "Gibbs did not know it". No source read here says either way.

## 2. The sections of *Gastheorie* II that Einstein cites (§§ 32-37, 42)

Edition read: L. Boltzmann, *Vorlesungen über Gastheorie*, II. Theil (Leipzig: Barth, 1898), item `vorlesungenber02bolt`; page p = image n(p+15). `IMG`: pp. 92, 95, 100, 103, 104, 106, 108, 111, 123, 125, 128. Other pages `OCR` (the equations in the machine text are garbled; take formulas only from the images).

Einstein's citations (ch35-einstein.md): 1902, p. 420: "§ 32 u. § 37"; p. 427: "§§ 33, 34, 42"; 1904, p. 358: "§ 42". Those statements come from that report. This report read the cited pages only.

### 2.1 §§ 32 and 33 (pp. 89-95): the ergodic distribution

§ 32, "Ergoden", takes an enormous number of equal mechanical systems, all with the same total energy and with different initial coordinates and momenta. It derives the condition that the distribution is stationary: the density, with the factor $p'_1$, may depend only on the "Invarianten", the functions of coordinates and momenta that stay constant during the motion. The simplest case puts that quantity equal to a constant. The last sentence of the section (p. 92, `IMG`):

> Ich habe mir einmal erlaubt, die durch diese Formel ausgedrückte Zustandsvertheilung unter einer unendlichen Anzahl von Systemen eine ergodische zu nennen.

So in 1898 "ergodisch" is the name of a distribution over infinitely many systems, not a property of one orbit. § 33 introduces the "Momentoide" $r_i$: linear combinations of the momenta that turn the kinetic energy into $2L=\alpha_1r_1^2+\dots+\alpha_\mu r_\mu^2$ with transformation determinant 1 (pp. 93-94, `OCR`), and writes the ergodic density in them (p. 95, eq. 96, `IMG`: $dN=\frac{C}{\alpha_1r_1}dp_1\dots dp_\mu\,dr_2\dots dr_\mu$).

### 2.2 § 34 (pp. 96-101) and § 35 (pp. 102-105): equipartition and the link to heat

§ 34 computes averages for the ergodic distribution: every momentoid has the same mean kinetic energy, $(E-V)/\mu$ at fixed coordinates (p. 100, eqs. 109, 110, `IMG`); for large $\mu$ the distribution of the energy of one momentoid tends to $e^{-x/2\xi}\,dx/\sqrt{2\pi\xi x}$ (eq. 108). The section ends (p. 101, `OCR`):

> Selbstverständlich ist diese Gleichheit des Mittelwerthes der jedem Momentoide entsprechenden lebendigen Kraft nur für die vorausgesetzte (ergodische) Zustandsvertheilung bewiesen.

§ 35, "Allgemeine Beziehung zum Temperaturgleichgewichte", argues from experience that a warm body left to itself reaches the same state from any start, so its averages equal those over infinitely many independent copies. It then says (p. 103, `IMG`):

> Es hat daher eine gewisse Wahrscheinlichkeit, dass die in § 34 gefundenen Mittelwerthe nicht bloss für den dort definirten Inbegriff von Systemen, sondern auch für den stationären Endzustand jedes einzelnen warmen Körpers gelten

That is a plausibility argument. The last lines of § 34 (p. 101, `OCR`) announce it as one that does not stay consistently on the mathematical standpoint but takes some facts of experience in advance. It draws from it Avogadro's law (p. 104, `IMG`) and says the thermal kinetic energy of a body would be temperature times number of momentoids times a universal constant (p. 104). p. 105 (`OCR`) notes that other constants of motion give other, non-ergodic, stationary distributions, and leaves them aside.

### 2.3 §§ 36 and 37 (pp. 105-110): polyatomic gases

§ 36 sets up a gas whose molecules are mechanical systems with $\mu$ generalized coordinates, with short times of interaction and possible external forces (p. 106, `IMG`). § 37 applies Kirchhoff's method: it assumes the distribution $dN_1=A_1e^{-2hE_1}dP_1\dots dq_\mu$ for molecules that are not interacting, $h$ the same for all kinds, and shows by conservation of phase volume and energy that free motion leaves it unchanged (p. 108, eq. 115, `IMG`: $dN_1=A_1e^{-2hE_1}\int dP_1\dots dQ_\mu$). Allowed quotation (p. 110, `OCR`): "die Zustandsvertheilung bleibt, soweit nur die intramolekulare Bewegung in Betracht kommt, stationär." §§ 38-41 treat the limits and collisions.

### 2.4 § 42 (pp. 122-126): mean kinetic energy of a momentoid

With the distribution of § 37 written in momentoids, $dn=A e^{-h(2V+\sum\alpha r^2)}dp\,dr$, (p. 123, eqs. 129 and 132, `IMG`) partial integration gives for every momentoid the same mean, $\tfrac12\overline{\alpha_ir_i^2}=1/4h$, the same for all gases in the vessel (pp. 123-125; p. 125 `IMG`: "Die jedem Momentoide entsprechende lebendige Kraft hat also im Mittel denselben Werth und zwar ist dieser für alle Gasarten gleich, da ja $h$ für alle Gasarten den gleichen Werth hat." — the first words of this sentence are on p. 124, `OCR`). The page defines degrees of freedom (p. 125, `IMG`): "Man nennt $\mu$ die Anzahl der Freiheitsgrade eines als mechanisches System aufgefassten Moleküles." It assumes that no equation connects the coordinates. A long footnote on p. 126 (`OCR`) applies the result to a solid of $n$ points with harmonic forces and gets the law of Dulong and Petit, and says that for diamond one must assume that some motions reach equilibrium too slowly to count.

**The letter $h$ has two scales.** In the 1884 paper the density is $e^{-h(\chi+\psi)}$ and $L=Ng/2h$. In *Gastheorie* II the density is $e^{-2hE}$ and the mean per momentoid is $1/4h$. So $h(1884)=2h(1898)$. Do not equate them.

**Difference that matters for 35.4 (reading of this report).** §§ 34 and 35 rest on the ergodic distribution (fixed energy, all states); § 42 rests on the exponential distribution of § 37, not on the ergodic one. Both give equal mean energy per momentoid. Einstein cites both kinds.

### 2.5 What Chapter 31 already used

Search of `ch31/` for "Gastheorie": From the footnotes of `ch31/chapter31.md`, Chapter 31 uses from Part II the preface (pp. V-VI), §§ 87-93 (pp. 252-265), §§ 43-45 (pp. 128-130, equation 138), §§ 62 and 74 (pp. 152-153, 177, 211-218), and the title page as Fig. 31.37. **It uses none of §§ 32-37 or § 42.** A search of `ch31/chapter31.md` for "ergod" and "Ergod" finds nothing.

## 3. The year of issue of the Ehrenfests' article

**Printed date of issue: 12 December 1911** (`IMG`). Item `p4encyklopdieder04akaduoft`, leaf n7, the page "Übersicht über die im vorliegenden vierten Teilbande von Band IV zusammengefassten Hefte und ihre Ausgabedaten": "Heft 6. 12. XII. 1911. Art. 32. P. und T. Ehrenfest: Begriffliche Grundlagen der statistischen Auffassung in der Mechanik. Inhaltsverzeichnis von Band IV, vierter Teilband." This is the publisher's list in the bound volume (volume title page, n6: "1907-1914"), not the cover of the Heft. The cover or title of the single Heft: `NO`.

**The other two dates.** "(Abgeschlossen im Dezember 1909, Nachträge abgeschlossen im September 1911.)" at the article head and in the volume's table of contents (`OCR`, line-for-line the same in the mirror `https://lorentz.leidenuniv.nl/IL-publications/sources/Ehrenfest_1911b.pdf`, search excerpt only). REPORT 39.3 (ch35-einstein.md) used the same scan for p. 72.

**Catalogues that say 1912** (`REC`, search excerpts): an antiquarian listing and the English translation's description give "Leipzig, Teubner, 1912" for the Heft; the MaRDI record gives 1912. The cover of the Heft was not seen, so a cover year 1912 is possible (compare section 4: issued December, imprint of the next year). **Allowed wording:** "issued 12 December 1911 (closed December 1909, additions September 1911)". This replaces the plan's "Not checked" for the year of issue.

## 4. The day of issue of Annalen der Physik 34, Heft 1

**30 December 1910** (`IMG`). Item `sim_annalen-der-physik_1911_34_1`, leaf n0 (cover of the Heft): "1911. No. 1. ... Vierte Folge. Band 34. Heft 1. ... (Ausgegeben am 30. Dezember 1910.)". The imprint on the same cover is "Leipzig, 1911". The volume's list of Hefte gives the same date (`OCR`, garbled). Einstein's remark (pp. 175-176, in the contents as No. 10) was therefore **issued on 30 December 1910**, in a volume dated 1911. It was received 30 November 1910 (ch35-einstein.md). This replaces the plan's "Not checked". Recommended citation: Ann. Phys. 34 (1911), 175-176, issued 30 December 1910.

## 5. Prints with 0.293 cm degree (or 2930 micron degree), 1899 to 1903

Einstein, Ann. 14, p. 362, prints $\lambda_m=0{,}293/T$ and cites nothing (REPORT 39.3). **This list gives prints, not Einstein's source. Name no source for Einstein.**

**Found with 0,293: one print.** M. Thiesen, "Ueber allgemeine Naturconstanten", Verhandlungen der Deutschen Physikalischen Gesellschaft 2 (1900), pp. 116 onward, presented 15 June 1900, item `verhandlungende01goog`, page p = image n(p+10). p. 117 (`IMG`):

> 5. Die Wellenlänge, welcher bei der Temperatur Eins die grösste Strahlungsenergie entspricht: $\tau=\tau_1$ cm . Grad; $\tau_1=0{,}293$; Log $\tau_1=\bar1{,}467$.

The page names no measurement for this value (on the same page Kurlbaum is named for the radiation density). Thiesen builds units from the laws of Boltzmann and Wien for total radiation and for the position of the maximum, after Planck's natural units (p. 116, `OCR`), and compares other constants with them. It is not a measurement paper.

**No print of 2930 micron degree was found** for this product.

**Nearby values.**

| Value ($\lambda_mT$) | Print | Access |
|---|---|---|
| 2920 (Paschen's own), beside 2940 of Lummer and Pringsheim | F. Paschen, Ann. 4 (1901), p. 286, article from p. 277, item `sim_annalen-der-physik_1901_4_2`, n55 | `IMG`; "nach meinen Messungen (vgl. p. 296), wenn die neue Temperaturcorrection angebracht wird" |
| 2921, 2915 (means of two tables) | the same article, later pages | `OCR` |
| 2904, 2907 (means and rows) | Berlin Sitzungsberichte 1899, item `sitzungsberichte1899deutsch` (Paschen's papers are in this volume) | `OCR`; pages and author of the rows not checked |
| 2891 | Paschen 1899 (ch33 reports) | from those reports |
| 2940 | Lummer and Pringsheim, Verh. 1 (1899), p. 218, and Verh. 2 (1900), p. 176 (ch33-wien.md, ch34 reports) | `IMG` in those reports; not opened again |
| 2940 | Lummer's report, Paris congress 1900, tome II, item `rapportsprsents01guilgoog` | `OCR`; page not identified |
| 2940 = 0,294 cm grad | Planck, Ann. 4 (1901), p. 563 (ch34 report; the same words in the machine text of `sim_annalen-der-physik_1901_4_3`) | from that report |
| 0,294 | P. Drude, Lehrbuch der Optik (1900), eq. (86), item `lehrbuchderopti00drudgoog` | `OCR`; page not identified |

0,293 cm degree is 2930 micron degree. It is 0.34 percent below 0,294 and 1.1 percent above the modern 0.2898 (modern value, not from a source). It lies between Paschen's 0,292 and the 0,294 of Lummer and Pringsheim; this is arithmetic, not evidence on how Einstein or Thiesen got it.

**Limits of the search.** Pattern search in machine text only, so a print with a garbled figure can be missed (a control: the table cells 2928 to 2980 of Lummer and Pringsheim were found only by a bare four-digit search). Searched: Verh. 1 and 2; Berlin Sitzungsberichte 1899; Annalen: 1899 vol. 69 (one Heft), 1900 vol. 1 (one Heft), 1901 vol. 4 (four Hefte) and vol. 6 (three Hefte), 1902 vol. 9 (two Hefte), 1903 vol. 12 (one Heft); Drude 1900; tomes I and II of the Paris congress reports of 1900. The bare four-digit search was run on Verh. 1 and 2, Sitzungsberichte 1899, Ann. 4 Heft 2 and the Paris tomes, not on the other Annalen Hefte or Drude. **`NO`:** the other Hefte and volumes of the Annalen, Verh. 1901-1903, Physikalische Zeitschrift, Kayser's Handbuch. "Not found" for those is not "not printed".

## Check

`code/ch35/step6-checks/late/check.py` (ends PASS, writes no file): numerical test, for one quartic oscillator, that $\delta Q/L$ equals $2\,d\log s$ for the Holode (p. 77-78) and equals the change of $\log(\int\psi^{g/2}d\sigma)^{2/g}$ for the Ergode (p. 79). It tests $g=1$ only. It also gives 0.42/0.293 = 1.43.
