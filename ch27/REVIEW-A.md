> **Superseded draft.** The last chapter version committed before this file appeared was [`90119d1`](https://github.com/az9713/thermodynamics-and-its-history/blob/90119d1/ch27/chapter27.md). See the [repaired rewrite at `ea784ca`](https://github.com/az9713/thermodynamics-and-its-history/blob/ea784ca/ch27/chapter27.md) before acting on these findings.

# Chapter 27 review A — proofs, measurements and numbers

**Frozen W4 verdict — P3.** The numerical values of all eight answers agree with independent calculations. The general claim about attaining a lower energy bound needs qualification. Two dimensional issues affect the ideal-gas section. The notation table and a first-print equation locator also need repairs.

## 1. Scope and method

I reviewed the head, eight episodes, captions, notation, open items, all eight problems and solutions and 60 source notes of the assembled chapter. Line numbers below refer to the 947-line Markdown file. I worked alone as a fresh Codex reviewer. A model different from the writers' was not established. I used PIPELINE stage V-A, CH27-PLAN, the brief and frame, BOOK-DESIGN §§2.4, 3.6 and 3.12 and BOOK-SPEC §6.

- Markdown SHA-256 is `e5db43020444a67793867cf9b2018a8e4b6e40ed2f975d9038ab93eace840d6d`.
- HTML SHA-256 is `0c616a533d77ea8fe385f84f16fa555851d2ccd2a9155462aaa25d16f721576d`.

I used independent symbolic and rational calculations in memory, reran the nonwriting checks, checked the two versions against each other and compared selected claims with the saved first-print page images. The table covers every numbered display. Each row groups related steps into a result. I count each defect once at its source, including the repeated unit error in Solution 7. All 20 results have an argument or a measurement account. A1–A3 give three proof gaps, $r=20/20=1$, $g=3/20=0.15$. A4 and A5 are consistency and citation repairs outside that count. Chapter acceptance requires zero gaps.

## 2. Independent results

| Group and lines | Derivation or check | Finding |
|---|---|---|
| 1. 62–74, (27.1–2) | On a fixed-mass reversible branch, substituting both transfers yields $dU=T\,dS-p\,dV$. The two isothermal integrals give the exact rectangle work when the four legs exist. | Pass |
| 2. 81–93, (27.3–4) | The line integral gives $\oint T\,dS=\iint dT\wedge dS$. A clockwise rectangle in $(V,p)$ with widths 2 and 1 gives work 2. The squared-pressure diagram area is 10. | Pass |
| 3. 97–117, (27.5–6) | For Hessian entries $a,b,c$ in the order $ss,sv,vv$, matrix inversion gives the four left sides $b,-b/c,-b/a,b/(ac-b^2)$. The signed right sides agree wherever the corresponding coordinates exist. | Pass |
| 4. 138–156, (27.61–63) | Positive weights give common $u_s=T_0$, $u_v=-p_0$. Varying the weight equates intercepts. Summing the supporting inequalities proves the minimum along the contact segment. | A1 |
| 5. 160–174, (27.64–65) | Eliminating $ds$ at fixed $T$ gives $a_{vv}=u_{vv}-u_{sv}^2/u_{ss}$. The strict quadratic criterion requires $u_{ss}>0$. | Pass |
| 6. 178–196, (27.66–67) | Put $x=v-2,\ y=s-3-x/2$. Then $u=47+20y+y^2+(x^2-1)^2$. Both contacts have $(T,p)=(20,10)$ and energy 47. Midpoint energy 48, latent heat 20, Hessian determinants $16,-8,16$. The two integrals of $p-10$ are $-1,+1$. | Pass |
| 7. 222–238, (27.121–122) | With $z=-u$ the supporting inequality reverses. The grazing ray gives $d_z/d_v=p$ or $d_z/d_s=-T$ in the indicated sections. | Pass |
| 8. 248–279, (27.123–124) | Column determinant $-4$. Solving at $(23/6,5/3)$ gives fractions $1/6,1/3,1/2$. Energies $47,47,87$ average to 67. Bounded intensives imply $T\Delta s-p\Delta v\to0$ on coalescence. | Pass |
| 9. 311–326, (27.181–182) | Integrate $U_S$ at the displaced internal coordinates. The sign reversal needs the stated available connected interval and positive temperature. | Pass |
| 10. 330–376, (27.183–185) | Subtracting the two energy gradients and separately the two entropy gradients gives both sets of coefficients. A one-sided addition to A costs $2000(0.005)=10$ J at fixed entropy and gives $-1/30$ J/K at fixed energy, to first order. | Pass |
| 11. 378–390, (27.186) | The expansion of $200\log(1+q/60000)+300\log(1-q/90000)$ for constant capacities gives $-1/216000$ J/K at quadratic order for $q=10$ J. The exact logarithmic value is about $-4.6294582\times10^{-6}$ J/K, consistent with the stated remainder. | Pass |
| 12. 410–453, (27.241–244) | Independently tested a homogeneous example with a nonzero mixed derivative. For $M=m+w$, use $U=M\exp[(S+V)/M]+V^2/(2M)-6V+m^2/(2M)$ in scaled units. Then $V=M(6-p-T)$ and $S=M\log T-V$. Substitution gives $G_m=U_m$ under the respective constraints and $U=G-TG_T-pG_p$. | Pass |
| 13. 457–475, (27.245–248) | Euler differentiation cancels the amount differentials. $V\,dp=S\,dT+\sum m_i\,d\mu_i$ recovers the density formula, with the independence condition in line 471. | Pass |
| 14. 479–517, (27.249–253) | Differentiating $S-U/T$ and $S-(U+Apv)/T$ yields the opposite signs of the mechanical terms. Substitution of $v=(k-k')T/(Ap)$ into the latter gives $-T\psi'_{\mathrm M,p}=Av$ and $T^2\psi'_{\mathrm M,t}=U+Apv$. | Pass |
| 15. 521–530, (27.254) | Reversible isothermal work equals $-\Delta F$. With a constant pressure load and only expansion work the reservoir entropy loss is $(\Delta U+p_0\Delta V)/T_0$, giving the asserted sign of $\Delta G$. | Pass |
| 16. 551–607, (27.301–308) | Independent phase normals and full-rank composition matching yield the same dimension. For the pure examples the slope is $1/2$, determinant 3, competitor excess $-3\tau/2$. | Pass |
| 17. 611–664, (27.309–315) | For common tangent slope $h$, $z_\alpha=b_\alpha+h/4$. Matching intercepts gives $h=-2\tau+4\pi$, confirming both composition rates. Minors $-1/2$ and 8. The singular example, elimination of extra potentials, restricted salt case and support test respect the stated ranks and balances. | Pass |
| 18. 680–715, (27.361–364) | Fixed constituent masses cancel the entropy constants. The equal-volume result is $(pV/T)\log 2$. For 1 and 2 mol the coefficient of $R(1\,\mathrm{mol})$ is $1.90954250488444$. Combining like gas at equal density gives zero. | A2, A3 |
| 19. 733–764, (27.421–424) | At constant pressure $G_q=-E$ and $S_q=E_T$ with $p$ fixed. In the rigid case use $F$ at fixed $V$. Checked the pressure term with a test $G$ containing $pq$, for which $V_q$ is nonzero. | Pass |
| 20. 766–775, (27.425) | The negative relative temperature slope gives signed heat received/work $-0.2384$. The reciprocal magnitude is 4.19463087248. Rounding the input alone gives $[0.2235,0.2533]$. | Pass |

## 3. Blocking repairs

**A1. Line 156, convex envelope and attainment, P(b).** The infimum over finite mixtures need not be accessible. For example, add $(v-1)(v-2)^2(v-3)^2$ to the stated plane on $1<v<13/4$. It is supported at 2 and 3. At mean volume $3/2$, a mixture at the same specific entropy of volumes $1+\epsilon$ and 2, with first weight $1/[2(1-\epsilon)]$, has excess energy $\epsilon(1-\epsilon)(2-\epsilon)^2/2\to0$. No mixture with that mean can have zero excess.

Replace the last general claim by a short proof. On the convex hull let $f$ be the infimum at each pair of mean coordinates. The plane bounds $f$ below and single states give $f\le u$ on every branch. Combining two finite mixtures within $\epsilon$ of their infima and letting $\epsilon\to0$ proves convexity. Every convex minorant is at most every trial weighted energy by convexity, hence at most $f$. This identifies the lower convex envelope. The contact segment attains the bound, while at other points an infimum can be approached without being attained.

**A2. Lines 680–684 and 795, P(b).** State that $c_i$ is a constant specific heat at fixed volume. Its units are J/(kg K) in coherent units. A heat capacity already contains the mass factor. Specify the ideal assumption that the constituent entropies add at common temperature and accessible volume. To reconstruct (27.361), for a pure portion at fixed mass use $dU_i=m_i c_i\,dT$ and $p_i=m_i a_i T/v$. Then $dS_i=m_i[c_i\,dT/T+a_i\,dv/v]$. Integrate from fixed reference temperature and specific volume, absorbing the reference terms into $H_i$. Only the volume term survives the comparison.

**A3. Lines 705–707 and 826, P(d).** The head assigns $R$ units of J/(mol K). Thus $\Delta S/R$ is an amount. Use $\Delta S/[R(1\,\mathrm{mol})]=\log(27/4)\simeq1.90954$ in (27.364). In Solution 7 use $\Delta S=R(1\,\mathrm{mol})\log(256/27)\simeq2.24934\,R(1\,\mathrm{mol})$. The dimensionless logarithms and both numerical evaluations are correct.

**A4. Lines 36, 791–795, symbol meanings.** Give $x_i$ as a phase mass fraction in §27.3 and a species mole fraction in §27.7. In §27.5 give $M_i$ as molar mass and $W$ as total work delivered. In §27.6 give $q$ as the mass fraction of water in a compound and $d\xi$ as the compound mass formed. Define $\tau,\pi$ as the two offsets. Remove obsolete symbols such as $w,\lambda$ from the §27.3 row. The automatic scan checks symbol coverage only.

**A5. Line 931, note 277-4.** The printed (297) is on [p. 227](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=247) and (298) on [p. 229](https://archive.org/download/transactionsconn03conn/transactionsconn03conn.pdf#page=249). The intervening page discusses distinguishability in prose. Cite the two correct pages separately.

## 4. Problems and continuity

1. Hot and cold transfers $+620,-600$ J give 20 J, then 10 J with the narrower interval.
2. The second weight is $3/4$, the minimum 47 and the excess $9/16$.
3. Solving the affine system gives $(1/2,1/4,1/4)$ and $(-1/2,1,1/2)$. Only the first point is feasible.
4. At fixed total energy the increase is $1/480$ J/K. At fixed total entropy the alternative variation lowers energy by $2/3$ J to first order.
5. Integration on the positive pressure interval gives $RT\log(p_2/p_1)$ per mole.
6. Four intensives and three independent rows give dimension one. A dependent row prevents the regular inference.
7. Pressure fractions $3/4,1/4$, entropy coefficient $2.24934057847523$, same gas zero. See A3.
8. Signed ratio $-0.15$, magnitude bounds $[0.135,0.165]$.

The final question of §26.8 leads to the new exchange coordinates. The argument through all eight sections carries the support construction into component transfer, phase counting, ideal mixing and reversible electrical work, then passes the entropy direction to Chapter 28. The chronology is intelligible across the Massieu retrospective.

## 5. Source and script checks

I compared the reciprocal signs with Maxwell's first edition p. 167 and the drawing with his fourth edition pp. 195, 197–198, 207–208. I checked Gibbs II pp. 315, 319, 386, 392, 394 and 402, Gibbs III pp. 109–110, 142–143, 152–153, 157, 217, 227–229 and 520, the 1906 edition pp. 87–88, Massieu pp. 859–860 and 1059, Helmholtz p. 26 and Planck's note 28 on p. 78 against local images. The two first-print Gibbs defects and the doubled French heading are present. The measured finding has an equation, the three reported percentages, an inference and a conditional printed-digit bound. The original voltages, repeats and calibration remain unavailable. The 298 K substitution is editorial. Both Massieu dates were Mondays 35 days apart. The Berlin reading fell on Thursday.

All four source checks, all eight episode checks, `solutions.py`, `chapter_checks.py`, `add_figures.py --check`, `check_links.py` in both local modes and `render_check.py` printed PASS. I started and stopped a loopback server for the rendering test. The HTML equals an in-memory build. All 61 displayed and 642 inline formulas match the decoded HTML in order. Chrome rendered all displays and loaded 17 images at 1400, 768 and 390 px with no page overflow or MathJax errors. The respective numbers of locally scrollable displays were 0, 1 and 56. I inspected the plotted construction and verified its values independently. I did not run write-mode programs or repeat the remote availability probe.

## 6. Nonblocking improvements

- Lines 146 and 185–191. Point to the entropy premise in §26.3 and the positive-temperature comparison in §27.4. To exhibit a locally stable yet globally inferior state, take $(s,v)=(21/8,5/4)$. Here $q''=11/4$ and $\det H_u=11/2$. A mixture with weight $1/8$ at the second contact lowers energy by $49/256$ at the same totals.
- Lines 222 and 770. Positive rescalings preserve the signs of the reflected slopes. The reflection itself reverses both. For the cell, state explicitly that the printed signed derivative is negative and that $1:4.2$ refers to the magnitude of released heat.
- Line 811. Call the triangle coordinates translated, scaled coordinates so that the zeros need not denote zero physical volume.
