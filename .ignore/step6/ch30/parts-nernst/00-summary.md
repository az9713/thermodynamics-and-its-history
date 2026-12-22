## 1. Summary for the main agent

**1888, ZPC 2, 613–637 (dated July 1888).** Osmotic pressure drives each ion against its own friction; neutrality gives a potential; D follows. It is compared with 20 salts (pp.627–628). Section 8 (p.635) already gives the junction potential.

**1889, ZPC 4, 129–181 (dated May 1889).** Junction by reversible work (pp.136–139), liquid chains (pp.140–147), reversible electrodes and "Lösungstension" (pp.147–153), concentration cell (pp.154–160), Helmholtz (pp.162–165), two electrolytes (pp.165–169), thermocells (pp.169–176), general cells and close (pp.176–181).

**Extract, Sitzungsberichte 1889, 83–95** (presented by Helmholtz, 17 January). Earliest printing found of the cell theory and of "elektrolytische Lösungstension".

Ids: R1 = diffusion (1888); R2 = electrode, solution tension, no E°; R3 = junction and concentration cell. All three have chains (part F) and a modern proof (part E).

**Flags against the usual account, step 5 and the chapter entry**

1. The junction formula is in the **1888** paper, not first in 1889.
2. The earliest printing found of the cell theory is in the Sitzungsberichte (February 1889), before the ZPC memoir. Step 5 does not list this item.
3. "D = 2uvRT/(u+v)" is **not printed**; no R occurs. Printed: p₀ and 1.121 × 10⁻⁴, in cm² per day.
4. **No standard potential E° and no modern activity** occur. "Aktivitätskoeffizient" (1888) is Arrhenius's dissociated fraction.
5. Step 5 row R3 prints ln(p1/p2) for the concentration cell; p.154 prints ln(p₂/p₁).
6. The silver test "0.0608 V" recomputes to 0.0607 V.
7. The dependence on transport number and on the log of the concentration ratio is Helmholtz's (1877/1878). Do not credit it to Nernst.
8. **HCl data.** Tab. VI treats 0.086 normal HCl as equal in ion pressure to 0.1 normal salt. By 1890 HCl counted as only as dissociated as the salts; Nernst sent revised values to Planck (p.575). With that dissociation and an electrode term, the 1889 data fit within 0.002 V (agent). The combined cell (p.169) is then 8% above observation, against 3.6% as printed.
9. Print errors and author slips: 1888 p.629 says the potassium salts have larger k; the table shows all five smaller. Two "Diff." entries and one LiCl k₁₈ wrong; 0.0367 for 0.00367. 1889: ClO₃ 43 for 42; "KCl" for "HCl" (p.167); combined cell 0.0613 for 0.0607; NaOH thermocell quotient 0.91 for 0.74; exponent of 0·02542 (p.163).
10. 1888 multiplies Kohlrausch's mobilities by 1.16; 1889 does not. Kohlrausch's values are for m = 0.1, not limiting values.
11. Fick 1855 p.66 prints ∂y/∂t with a minus sign; the sign must be plus.
12. **Chapter entry.** "from Boltzmann's and Ostwald's laboratories": these papers show Ostwald as "Chef" (thanks, p.181). For Boltzmann they show only a citation (p.168); see the lives task. 1888 p.637 names Nernst with Hall and Ettingshausen on metals. The source line should add Sitzungsberichte 1889, 83–95.

**Agreement measured.** Diffusion: mean deviation 5.6% over 20 salts, mostly theory above measurement (14 of 20). Cells (Tab. V, conductivity ratio): within 2% for HCl, HBr, KCl, NaCl; about 3–9% for LiCl, NH₄Cl, NaBr, NaAc and NaOH (2.7%); 17% and 28% for the bracketed KOH and NH₄OH. Liquid chains: ratio good to 1%; absolute values 0.80 of eq.(4).

**Exact or approximate.** Exact as c → 0 with full dissociation and a constant mobility ratio. At 0.01–0.1 normal, approximate.

**Files.** Parts in `parts-nernst/`; scripts in `code/ch30/step6-checks/nernst/` (`diffusion_1888.py`, `numbers_1889.py`, `cells.py`).
