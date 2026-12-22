## Paper B1: Planck, Zeitschrift für physikalische Chemie 1 (1887)

### Head (all IMG)
- Title (p. 577, leaf 582): "Über die molekulare Konstitution verdünnter Lösungen. Von Max Planck."
- *Z. phys. Chem.* 1, pp. 577–582; first and last page seen. Leaf = page + 5.
- Dateline (p. 582, leaf 587): "Kiel, Oktober 1887."
- Date of reading, receipt date: none printed.
- Scan: https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1

### Page map (all six pages IMG)

**p. 577.** Opening: "Es ist in neuerer Zeit mehrfach darauf hingewiesen worden, dass die Frage nach der Konstitution der Moleküle gelöster Stoffe in verdünnten Lösungen ihre Beantwortung finden könne durch die Beobachtung der Dampfspannung beziehungsweise des Gefrierpunkts solcher Lösungen, insbesondere dass die konstatierten Abweichungen von dem Gesetze der molekularen Dampfdruck- oder Gefrierpunktserniedrigung in gewissem Zusammenhang stehen mit einer chemischen Veränderung (Zersetzung) der Moleküle des gelösten Stoffes". No names at "mehrfach darauf hingewiesen". Footnote 1 is by the EDITOR, not by Planck: "Vgl. indessen J. H. van't Hoff, diese Zeitschr. S. 496 und die S. 481 angeführten älteren Schriften desselben Verfassers. Der Herausgeber W. O." Footnote 2: "Raoult, Compt. rend. 95, 1030. 1882." Raoult's definition: molecular lowering = molecular weight × lowering for 1 part by weight in 100 parts of solvent.

**p. 578.** Raoult's values (two per solvent): acetic acid 39 or 19; formic 28 or 14; benzene 47 to 51 or 25; nitrobenzene 68 or 34; water "entweder 33 bis 43, meistens gegen 37 (ausnahmsweise 50) oder 17 bis 20, im Mittel 18·5". Raoult calls the larger number "normal" and explains the smaller by double molecules. Planck: Raoult gives no reason for this choice. A rational answer is in the theory of solutions from the two laws of the mechanical theory of heat, "die ich in einer kürzlich erschienenen Abhandlung entwickelt habe", footnote: "Planck, Wied. Ann. 32, p. 499, 1887. Ich beziehe mich um so ausdrücklicher auf jene Abhandlung, weil sonst die hier gezogenen Schlussfolgerungen wohl allzu gewagt erscheinen dürften. Übrigens ersehe ich aus dem 9. Heft dieser Zeitschr., das mir kurz nach der Absendung dieser Arbeit zuging, dass van't Hoff, von anderen Betrachtungen ausgehend, einen ganz ähnlichen Satz entwickelt hat (p. 497) und auch zu ähnlichen Schlussfolgerungen hinneigt (p. 501)."
Translation by the agent: "I refer the more expressly to that memoir because otherwise the conclusions drawn here might well seem too daring. Moreover I see from the 9th number of this journal, which reached me shortly after this work had been sent off, that van't Hoff, starting from other considerations, has developed a quite similar proposition (p. 497) and also inclines to similar conclusions (p. 501)."

**p. 579.** The proposition, taken from Wied. Ann. 32 (not derived here). n = "die Zahl der wirklich vorhandenen (gleichartigen oder ungleichartigen) Moleküle des gelösten Stoffes"; n₀ molecules of solvent; ϑ₀, ϑ absolute freezing temperatures of solvent and solution; Q₀ "die mechanisch gemessene Schmelzwärme eines Moleküls des Lösungsmittels":

[p579-1] ϑ₀ − ϑ = (ϑ₀²/Q₀)·(n/n₀).

Molecular weight here is the mass that as a perfect gas in volume 1 at temperature 1 exerts pressure 1 (so the gas constant is 1 in these units); H₂ = 242·10⁻¹⁰ in cm-g-s-°C. With M₀ the ordinary molecular weight (H₂ = 2) and q₀ the heat of fusion of 1 g in calories: Q₀ = q₀·42800·981·(M₀/2)·242·10⁻¹⁰ = q₀M₀/1·97. Recomputed 1.968. Raoult's molecular lowering:

[p579-2] T = M(ϑ₀ − ϑ) = 1·97·(ϑ₀²/q₀)·(nM)/(n₀M₀).

**p. 580.** nM is the mass of the dissolved substance only if each molecule has the normal weight M. In general the mass is nM/i, "wobei die Zahl i einen Massstab für den Grad der Zersetzung der gelösten Moleküle bildet": i = 1 normal; i = 2 if each molecule splits in two; i = ½ for double molecules. With nM/i : n₀M₀ = 1 : 100:

T = 0·0197·(ϑ₀²/q₀)·i; (I) T norm. = 0·0197·ϑ₀²/q₀; (Ia) T/T norm. = i.

Heats of fusion: Pettersson, "Journ. f. pr. Chem. 24, 129, 293. 1881" (not opened by this agent).

**p. 581.** Table (column heads: Lösungsmittel | ϑ₀ | q₀ | T norm. | T):

| solvent | ϑ₀ | q₀ | T norm. | T (Raoult) | recomputed T norm. |
|---|---|---|---|---|---|
| Essigsäure | 290·2 | 44·34 | 37·5 | 36—40; 19 | 37.42 |
| Ameisensäure | 281·9 | 58·44 | 26·8 | 28; 14 | 26.79 |
| Benzol | 278·4 | 29·09 | 52·5 | 47—51; 25 | 52.49 |
| Nitrobenzol | 278·7 | 22·30 | 68·7 | 68; 34 | 68.62 |
| Wasser | 273·4 | 79·58 | 18·5 | 33—43; 17—20 | 18.50 |

Script `planck_zpc.py` (PASS). Acetic and nitrobenzene differ by 0.1 (arithmetic of the print); no effect on the argument. ϑ₀ of water is printed 273·4 (the modern value is 273.15; with it T norm. changes by 0.2 %).

His conclusion (p. 581, IMG): "Während jedoch für die ersten 4 Lösungsmittel, in Übereinstimmung mit der Annahme von Raoult, der grössere der beiden Werte von T den normalen darstellt, ist beim Wasser gerade das Umgekehrte der Fall. Hier behalten die Stoffe, welche die molekulare Gefrierpunktserniedrigung 18·5 liefern, ihr Molekulargewicht in der Lösung bei, während für die übrigen i nahe = 2 wird; d. h. sie erleiden in der Lösung eine Zersetzung, indem sich jedes Molekül in 2 spaltet." And: "In wässerigen Lösungen dagegen erleiden im Gegensatz zu Raoults Annahme die meisten mineralischen Stoffe eine Zersetzung, deren Grad durch den Wert von i bestimmt wird. Für die gelösten Barium- und Strontiumchlorüre fand Raoult z. B. die molekulare Gefrierpunktserniedrigung T ungefähr = 50. Daraus folgt i nahezu = 3, d. h. die Molekülzahl ist in der Lösung nahezu verdreifacht." (50/18.5 = 2.70.)
Translation by the agent: "In aqueous solutions, however, contrary to Raoult's assumption, most mineral substances undergo a decomposition whose degree is fixed by the value of i. For dissolved barium and strontium chloride Raoult found for example T about 50. From this follows i nearly 3, that is, the number of molecules in the solution is nearly tripled."
Also: where i is not an integer or its reciprocal, "muss man eine unvollständige Zersetzung resp. Verbindung der Moleküle in der Lösung annehmen"; some deviations may come from solutions that were not dilute enough.

**pp. 581–582.** The chief basis of the whole derivation is "dass sich beim Gefrieren das Lösungsmittel in reinem Zustand aus der Lösung abscheidet". i is identical with the i of van't Hoff ("Lois de l'équilibre chimique, Stockholm 1886"), "nur mit dem Unterschiede, dass ihre physikalische Bedeutung dort eine etwas andere ist". If the substance enters a reaction with i molecules instead of 1, "tritt daher die Zahl i von selber in den Exponenten der Guldberg-Waageschen Formel ein", and van't Hoff's special modification of that law is not needed. A purely physical process such as freezing gives "einen wesentlichen Einblick in die chemische Konstitution einer Lösung"; the vapour pressure can be used in the same way. The paper ends without a mention of conductivity.

### The questions
- **Split molecules: yes.** Words as above (p. 581), with Raoult's freezing data as the evidence.
- **Ions, charge, electrolysis, conductivity:** none of the words "Ion", "Elektrolyt", "Leitfähigkeit", "elektrisch" occurs on pp. 577–582 (six pages read on the image).
- **Arrhenius:** not named. **van 't Hoff:** named by Planck twice (p. 578 footnote, p. 582) and by the editor Ostwald (p. 577 footnote). **Raoult, Pettersson, Guldberg-Waage:** named.
- **What he does not say:** into what the molecules split. For a 1:1 salt i = 2 and for BaCl₂ i ≈ 3 fit ions, but Planck prints no such statement here.

OCR search of the djvu text from the title to the dateline: no "Jon", "Ion", "lektrol", "Leitf", "Arrhenius"; "Raoult" and "van't Hoff" occur.
