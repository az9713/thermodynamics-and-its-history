## Part E. The modern proof that the chapter needs (agent; E.2 and E.3 checked in `cells.py`; E.4 by hand, its 1:1 case also in `cells.py`)

### E.1 Assumptions

| | Assumption | Kind | What Nernst has |
|---|---|---|---|
| A1 | Each ion is an ideal dilute solute: μ_i = μ_i° + RT ln c_i | approximation (limit c → 0) | p_i = p₀c_i (1888 p.615; 1889 p.131) |
| A2 | Speed = (D_i/RT) × force per mole; the same D_i for the osmotic force and the electric force: J_i = −D_i(∇c_i + z_i c_i F∇φ/RT) | model; the equality of the two frictions was justified later (Einstein 1905, later knowledge) | one force constant J per ion (1888 pp.618–621) |
| A3 | D_i does not depend on c; no ion acts on another except through φ; all salt is dissociated | approximation (limit c → 0) | stated, 1888 p.618 |
| A4 | Local neutrality Σ z_i c_i = 0 | approximation: holds over lengths much larger than the screening length | 1888 p.619, from "das Grundgesetz der Elektrostatik" |
| A5 | No net current: Σ z_i J_i = 0 | condition of the experiment | 1888 p.621, eq.(5) |
| A6 | No flow of the solvent | approximation | not stated |

A4 does not say that there is no field. The charges that make the field are too small to change the concentrations (Nernst puts them "auf der Oberfläche der diffundierenden Flüssigkeit", p.620; Planck 1890 criticises the assumption of no free charge in the interior).

### E.2 Diffusion of one salt M(ν+) X(ν−), charges z and −w, with ν+z = ν−w

c is the salt concentration, c+ = ν+c, c− = ν−c. D+, D− are the ion diffusivities.

1. Zero current, z J+ = w J−, gives D+(∇c + z c ∇ψ) = D−(∇c − w c ∇ψ), with ψ = Fφ/RT.
2. Therefore **∇φ = −(RT/F) · (D+ − D−)/(zD+ + wD−) · ∇ln c**.
3. Put this into J = J+/ν+: **J = −D ∇c with D = D+D−(z + w)/(zD+ + wD−)**.
4. For a 1:1 salt: D = 2D+D−/(D+ + D−). With D = RT × (mobility per mole) this is D = 2uvRT/(u + v). Nernst prints eq.(9), 1888 p.621, with p₀ and the factor 1.121 × 10⁻⁴; the letter R does not occur.

Status: exact theorem under A1–A6. Fick's law with a constant D is a result, not an assumption.

### E.3 The liquid junction

With the transference numbers t+ = zD+/(zD+ + wD−), t− = 1 − t+, step 2 reads ∇φ = −(RT/F)(t+/z − t−/w)∇ln c. The right side is a total differential, so the integral depends only on the two end concentrations and not on the shape of the boundary layer:

**φ(II) − φ(I) = (RT/F)(t+/z − t−/w) ln(c_I/c_II).**

1:1 salt: φ(II) − φ(I) = (RT/F) (u − v)/(u + v) ln(c_I/c_II). With c_I > c_II and u > v the dilute side is positive (1889 p.139). Status: exact theorem under A1–A6 for ONE electrolyte at two concentrations. It was first printed, as the earliest printing that this search found, in 1888 eq.(16), p.635, with 0.0235 V (the value at 0°).

The same junction for two different 1:1 electrolytes with a common anion, at equal total concentration c (Planck 1890 did the general case; 1889 prints no formula): the total c stays constant, so zero current gives ∇ψ = −(D1 − D2)∇c1/((D1 − D2)c1 + (D2 + D−)c). Integration from c1 = c (side I) to c1 = 0 (side II):

**φ(II) − φ(I) = (RT/F) ln((u1 + v)/(u2 + v)).**

### E.4 The concentration cell from reversible work (no P, no solution tension)

Take electrodes reversible to the anion (calomel), solution I of concentration c_I, solution II of c_II, with a liquid junction. Pass one faraday reversibly.

1. At the electrodes 1/w mole of anion goes into solution on one side and leaves solution on the other side.
2. At the junction the current is carried in the fractions t+ (cations) and t− (anions).
3. The net result is the transfer of t+/(ν+z) mole of salt from the concentrated solution to the dilute solution.
4. One mole of salt carries ν = ν+ + ν− moles of ions, so ΔG = ν RT ln(c_II/c_I) per mole of salt.
5. The electrical work F E is −ΔG (chapter 27: reversible electrical work at constant T and p). So

**E = t+ · (ν/(ν+z)) · (RT/F) ln(c_I/c_II).**

For a 1:1 salt: E = 2t+(RT/F) ln(c_I/c_II) = (2u/(u + v))(RT/F) ln(c_I/c_II). For electrodes reversible to the cation (silver): E = t− (ν/(ν−w))(RT/F) ln(c_I/c_II), for 1:1 = 2v/(u + v). These are Nernst's eqs. (9)–(10), (11) and, for general valence, (18)–(19).

The electrode constant P (solution tension) does not enter this derivation. P is needed only to split E into two electrode terms and one junction term.

### E.5 What is exact and what is approximate

| Statement of 1889 | Status |
|---|---|
| E = (2v/(u+v)) (RT/F) ln of the ratio, two solutions of one 1:1 salt | limiting law: exact as c → 0 |
| Factor 2 for full dissociation into two ions | exact in the limit |
| Use of the conductivity ratio in place of the concentration ratio (p.144) | approximation of the model of the time: it counts "inaktive Molekeln" and takes the free ions as ideal |
| Exact thermodynamic form at finite c | E = (ν/(ν+z)) (RT/F) ∫ t+ dln a±, with t+ inside the integral and a± the mean activity; it needs no separate junction potential (later knowledge) |
| Separate junction potential (u−v)/(u+v) | exact only in the ideal limit; at finite c the split into single-ion terms is a convention (later knowledge) |
| Values at 0.01–0.1 normal | approximate. Interionic forces lower the activity coefficient (Debye and Hückel 1923; later knowledge, not in the record of this chapter). |
| 0.860 × 10⁻⁴ T volt | RT/F = 0.8617 × 10⁻⁴ T volt today (0.2% more) |

Nernst's own route to eq.(1) is already a reversible-work argument (1889 pp.136–137): move ε′ = u/(u+v) of cation and ε″ = v/(u+v) of anion and integrate V dp. It is correct under the same assumptions.
