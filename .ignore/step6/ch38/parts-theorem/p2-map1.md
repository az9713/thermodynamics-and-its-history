## 4. Page map (N06). All pages IMG (GDZ, 1000 px; leaf = page + 6)

### pp.1-2 (leaves 7-8)
- does: the problem. Berthelot equated chemical energy and heat; the "Thomsonsche Regel" (printed "Thomson") said cell work = heat. Maximum work measured from equilibria and cells does not equal the heat. Helmholtz said this most clearly; he had earlier (1847) conjectured the Thomson rule, and in 1882 (Ges. Abhandl. II, 958) formulated the relation.
- quote p.1: "Für die Beziehungen zwischen chemischer Energie und Wärmeentwicklung bei chemischen Prozessen glaubte bekanntlich Berthelot eine sehr einfache Lösung gefunden zu haben, indem er beide Größen einander gleichsetzte."
- eq.(1): A - U = T dA/dT.  eq.(2): A = U (only if A does not depend on T; then U also does not depend on T, which the specific heats in general do not allow).
- assumption: none new. (1) follows from the two laws.
- the constant: "wenn etwa A = f(T) eine Lösung der Gleichung (1) wäre, so ist A = f(T) + BT, worin B eine beliebige Konstante bedeutet, ebenfalls eine Lösung". Check: LHS grows by BT, RHS grows by T·B. follows.
- quote p.2: "ohne Hinzufügung neuer Annahmen lediglich mit Hülfe der mechanischen Wärmetheorie läßt sich die Beziehung zwischen A und U nicht gewinnen. Aber eine naheliegende Betrachtung dürfte auf einem einfachen Wege zu einer neuen Hypothese führen und das bisherige Beobachtungsmaterial scheint, wie ich weiter unten ausführlich darlegen möchte, die Zulässigkeit jener Hypothese zu bestätigen."
- translation (agent): "without adding new assumptions, with the help of the mechanical theory of heat alone, the relation between A and U cannot be obtained. But an obvious consideration should lead by a simple road to a new hypothesis, and the observations so far seem, as I shall set out below, to confirm that the hypothesis is admissible."
- names: Berthelot, Thomson, Helmholtz (use of work / history).

### pp.3-4 (leaves 9-10)
- does: restricts to homogeneous gas equilibria; writes the formulas.
- reaction ν1A1 + ν2A2 + ... = ν1'A1' + ...; eq.(3) K = c1^ν1 c2^ν2.../c1'^ν1'...
- convention (p.3, spaced type): reactions are always written so that left to right gives off heat.
- eq.(4) Q = R T^2 dlnK/dT (van 't Hoff, "Reaktionsisochore"). Sign check: K is reactants/products, so for an exothermic reaction K rises with T. follows.
- eq.(5) Q = Q_0 + TΣνα + T^2Σνβ + ...   eq.(6) dQ/dT = ΣνC_v = Σνα + 2TΣνβ + ... ("nach dem ersten Wärmesatz"). Σ runs left minus right. follows.
- LIMIT stated p.4: "Die Frage allerdings, ob sich die spezifischen Wärmen vom absoluten Nullpunkte an durch eine nach ganzen Potenzen von T fortschreitende Reihe ausdrücken lassen und ob nicht insbesondere dafür besser späterhin eine andersartige Temperaturfunktion eingesetzt werden wird, scheint mir noch offen zu bleiben. Zur Zeit fehlt es offenbar an hinreichenden Beobachtungsmaterial" ("The question whether the specific heats from absolute zero on can be expressed by a series in whole powers of T, and whether a different function of temperature will later be put in, seems to me still open", agent).
- eq.(7) ln K = -Q_0/RT + (Σνα/R) ln T + (Σνβ/R) T + ... + J. follows from (4),(5).
- eq.(5a) λ - RT = λ_0 + T(α - α_0) + T^2(β - β_0); (6a) C_v - c_0 = α - α_0 + 2T(β - β_0); (7a) ln ξ = -λ_0/RT + ((α-α_0)/R) ln T + ((β-β_0)/R) T + i. follows.

### p.5 (leaf 11): THE POSTULATE. Section "1. Ermittelung der Integrationskonstante für gasförmige Systeme."
- argument (not a proof): A and U differ moderately at not too high T; gases and dilute solutions must be left out (A depends on concentration, Q does not); in galvanic cells with only solids and very concentrated solutions A-U is strikingly small; also ideal concentrated solutions (Nernst, Wied. Ann. 53, 57, 1894).
- quote: "Schon lange war mir nun in dieser Hinsicht aufgefallen, daß bei galvanischen Kombinationen, bei welchen in der Gleichung des stromliefernden chemischen Prozesses nur feste Körper und sehr konzentrierte Lösungen vorkommen, die Unterschiede zwischen A und U auffällig klein sind"
- quote: "So drängte sich die Annahme auf, daß in solchen Fällen in der nächsten Nähe des absoluten Nullpunktes ein völliges Zusammenfallen beider Größen stattfindet, und es würde als Grenzgesetz"
- eq.(8): lim dA/dT = lim dQ/dT für T = 0.  "sich ergeben."
  - AS PRINTED: the equality of the two limits, written with Q. It does NOT print "= 0".
- domain: "Betrachten wir also eine Reaktion zwischen lauter festen oder flüssigen, in reinem Zustande befindlichen Substanzen" (example: solid or supercooled liquid water from solid or liquid H2 and O2).
- eq.(9): A = RT(Σν ln ξ - ln K), by isothermal reversible distillation into an equilibrium box. follows.

### p.6 (leaf 12): the constant is fixed
- U = Q - Σν(λ - RT); eq.(10) U = Q_0 - Σν(λ_0 - α_0 T - β_0 T^2). follows from (5), (5a).
- eq.(11): -dA/dT = Σνα_0 + Σνα_0 ln T + R(J - Σνi) + 2TΣνβ_0. Checked: follows.
- eq.(12): dU/dT = Σνα_0 + 2TΣνβ_0. follows.
- step: for A and U to have the same definite limit, Σνα_0 ln T may not become infinite: eq.(13) Σνα_0 = 0 "und gleichzeitig auch ln T·Σνα_0 = 0".
- quote: "die Regel von Kopp, daß die Molekularwärmen additiv sind, würde also streng beim absoluten Nullpunkte gelten, und zwar sowohl für flüssige (amorphe) wie feste Körper."
- then dU/dT → 0 by (12),(13), and by (8) dA/dT → 0, so eq.(14) J = Σνi.
- quote (spaced type): "die jeder einzelnen Substanz eigentümlich sind und durch an jeder einzelnen Substanz auszuführende Messungen ermittelt werden können."
- gap: the step "dA/dT and dU/dT both go to zero" uses the power series (5), which p.4 leaves open. "Same limit" alone, with a ln T term absent, gives B = Σνα_0 = 0 (agent check).

### p.7 (leaf 13)
- dA/dT = -2TΣνβ_0, dU/dT = +2TΣνβ_0: both go to 0 and A, U run symmetrically near T=0. follows.
- says higher powers of T change nothing.
- "Fundamentalhypothese"; the solution in principle is obtained "die Richtigkeit unserer Fundamentalhypothese vorausgesetzt".
- predecessors: Boltzmann (Wied. Ann. 22, 64, 1882): a kinetic treatment can in principle go beyond the heat laws, no usable result so far. Le Chatelier, "Les équilibres chimiques" (1888), p.184, long quotation in German: the constant is probably a definite function of physical properties of the reacting substances. Nernst: "Nach Abschluß der obigen Rechnung fand ich in dem Werke ..." and "Mit diesen Worten hat der berühmte französische Chemiker nicht nur das hier behandelte Problem aufs Schärfste formuliert, sondern wohl auch (vergl. besonders auch S. 204) den Weg zur Lösung desselben geahnt."
- class: Le Chatelier = judgement in print (praise; no answer seen).

### p.8 (leaf 14)
- "das neue von mir benutzte Wärmetheorem ... auch auf andern Gebieten vielleicht sich fruchtbar erweisen wird."
- Haber, quote: "Ferner möchte ich erwähnen, daß Haber in seinem kürzlich erschienenen sehr bemerkenswerten Werke „Thermodynamik technischer Gasreaktionen“ ebenfalls das hier behandelte Problem deutlich formuliert und, wenigstens für einzelne Fälle, den Versuch einer Lösung gemacht hat. Doch scheinen mir seine Ausführungen in wesentlichen Punkten von den meinigen verschieden zu sein; insbesondere ist nach meinen Formeln die Integrationskonstante nicht etwa für Gasreaktionen, die ohne Aenderung der Molekülzahl verlaufen, notwendig gleich Null, wie es Haber vermutet."
- class: judgement in print.
- Section "2. Ueber die Berechnung von Dampfdruckkurven." p = ξRT gives eq.(15) ln p = -λ_0/RT + ((R+α-α_0)/R) ln T + ((β-β_0)/R) T + i + ln R. follows.
- corresponding states p/π = f(T/τ); van der Waals (Continuität, p.147).
