# The law module: the equations of state of the methylome
**IAMCell: Physics of Informational Fidelity: Metrology of the Methylome — a study sheet**

*Every value of the law below is computed from the instrument's law module; none is typed. Measured values quoted beside them are given with their sources. The full derivations, with every step and argument, are in the long form ([IAM_LAW_DERIVATION_LONG_FORM.md](IAM_LAW_DERIVATION_LONG_FORM.md), in this folder); `IAMCell_equations.py` and `iam_law_checks.py`, beside it, reproduce every number.*

---

<a id="part-1"></a>

## 0. What these equations are

DNA methylation is not a static record. It is a **continuously paid operation**: every mark the cell keeps is lost now and then to thermal and chemical disturbance and is put back by the maintenance machinery, and each restore is paid for in ATP at the cell's own temperature. The laws of thermodynamics set the price of keeping an irreversible record (Landauer, IBM J. Res. Dev. 5, 183 (1961), doi:10.1147/rd.53.0183: at least k_BT ln 2 per bit erased); IAM's Law, a candidate law of physics, says where that price is paid (on chromatin, the cell's nearest writing surface, at 310 K) and with what energy (one ATP, counted against the thermal energy at that temperature as M).

The **equations of state** say what a record kept this way must look like, given what one payment is worth: the level a maintained site holds, the energy holding it, how that hold changes with the neighborhood, how strongly unmethylated sites are kept clear, and the two ends (floor and ceiling) between which a cell's record can run. Because they are computed from physical constants and not from control samples, they fix a **scale**: a reference point, a floor and a ceiling, on which one sample can be measured, cell by cell, with its uncertainty. That is the physical metrology of the methylome.

One word on the term: in textbook physics, "equation of state" usually describes equilibrium (a gas at rest). These are the equations of state of a **driven steady state**, a record the cell keeps paying for. Stop paying and the record decays away from the floor, toward the ceiling.

---

<a id="part-2"></a>

## What knowing the equations of state lets you do

*The methylome is a continuously paid record: a live, driven system, like a power grid, in which every mark is restored against loss at a price set by the cell's energy. Knowing its equations of state lets you:*

1. **Read one sample without a control group.** The reference point, floor and ceiling come from the free energy of ATP and the cell's temperature, so your answer does not move with the controls you happened to choose. The laboratory term and the operating widths are measured once on reference material, as a meter's calibration certificate, not chosen per study. *(the hold, the floor, the ceiling)*
2. **Compare laboratories, platforms and years on one scale.** A laboratory enters as one measured term, the same for every cell type, so sequencing and arrays, your laboratory and another, meet on one physical scale. *(one ATP; the laboratory term)*
3. **Score each cell type in a sample, not just the mixture.** Each cell type the instrument finds is read on the law at its own neighborhood, including cell types for which no reference cohort exists anywhere. In cell-free DNA, the cells present are identified and the whole sample is scored at ordinary depth; scoring each cell separately needs deeper sequencing than most plasma libraries carry. *(the neighborhood, the unmethylated side)*
4. **See direction, not just abnormality.** A reading is less fidelity (toward the ceiling) or more fidelity (toward the floor), with its distance from the reference point and its distance to the ceiling. *(the gauge)*
5. **Ask why the methylome sits where it does, not only where.** Why a maintained site holds 95.5 %, why islands stay clear (a stray mark about 1 call in 59), why partially methylated domains begin at 1/e: segmentation thresholds become constants. *(the hold, the unmethylated side, the neighborhood)*
6. **Put an energy on fidelity.** 3.07 k_BT holds each mark, 14.6 % of every ATP: methylation connects to metabolism (ATP state, methyl-donor supply) as a cost you can compute. *(the price of fidelity)*
7. **Follow one person over time with a narrower band than between people.** One sixth of person-to-person variance is the person's own, from the double helix; it cancels when a person is compared with themself, so a change is judged against a narrower range than a comparison between two different people (for two samples, five thirds of W² instead of two W²; still wider than one sample against the law alone, since both samples carry their own five sixths). *(the person)*
8. **Run it the way an operator runs a grid.** Operating ranges, a power factor and an angle to the law, a restore balance between 1/3 and 2/3, a load against the ceiling: a cell's record monitored against its ratings, not against its neighbors. *(the restore balance)*
9. **Put an uncertainty on every number.** Each reading carries its counting band and the person-to-person width (GUM practice), so a real change can be told from noise.
10. **Rebuild it yourself.** Every equation ships with its full derivation and a script that recomputes it; every instrument with known-answer tests you can run.

<a id="part-3"></a>

## The informational power grid, in volts

The record runs as a driven, continuously supplied grid, at millivolts rather than kilovolts. Each energy below is per mole, divided by Faraday's constant (the conversion used for batteries and cell membranes):

| | Energy | As a voltage |
|---|---|---|
| Thermal noise floor, k_BT/e at 310.15 K | 1 k_BT | 26.7 mV |
| One ATP, ΔG_ATP / F | 54 kJ/mol | 0.56 V |
| One restore (one SAM, two ATP equivalents) | 108 kJ/mol | 1.12 V |
| The hold on each mark, E_hold | 7.91 kJ/mol | 82 mV |

Each mark is held about 82 mV above a 27 mV noise floor, paid from a 0.56 V supply, and 85.4 % of every ATP leaves as heat. The operating logic is a grid operator's: continuous supply, losses restored as they occur, ratings and operating ranges, and a reference point fixed by physics rather than by the neighbors.

<a id="part-4"></a>

## 1. What goes in from outside (and nothing else does)

| Input | Value | Kind | Source |
|---|---|---|---|
| Boltzmann constant k_B | 1.380649e-23 J/K | ESTABLISHED (exact SI) | 2019 SI redefinition |
| Avogadro constant N_A | 6.02214076e+23 /mol | ESTABLISHED (exact SI) | 2019 SI redefinition |
| Cell temperature T | 310.15 K (37 °C) | MEASURED (nominal reference value) | mammalian core body temperature; a tissue or cohort with its own measured temperature moves M |
| Free energy of one ATP in the cell, ΔG_ATP | 54 kJ/mol | MEASURED (nominal reference value) | Lehninger (2017); the tissue band 53.5–61.7 kJ/mol from Iotti et al., Biochim. Biophys. Acta 1708, 164 (2005), doi:10.1016/j.bbabio.2005.01.008, and Wilson, Front. Physiol. 12, 658997 (2021), doi:10.3389/fphys.2021.658997; the chain prints every law value at both ends of the band |

k_BT at 310.15 K = 4.2821e-21 J = 2.5787 kJ/mol.

**Measured once by role** (not physics constants; each is a calibration or a width, stated as measured because the law cannot give it):

| Quantity | Value | What it is |
|---|---|---|
| Laboratory term (atlas laboratory) | 1 (95 % 0.9746–1.0132) | the one scalar by which a laboratory's protocol shifts the maintenance error it reports; every laboratory has its own, measured once |
| Person-to-person width, methylated side | 0.04 (in ln) | how much one person's reading differs from another's for the same cell type |
| Person-to-person width, unmethylated side | 0.08028 (in ln D) | the same, for the unmethylated side |
| Pooled κ | 0.806 | used only for a cell type with no reading of its own, and then flagged |

Everything in Sections 2–4 is **derived** from the four inputs in the first table together with the identifications I1 to I7 listed with them; each section names the identification it uses at its tag, and the long form derives each step in full (1e.2 to 1e.16).

---

<a id="part-5"></a>

## 1b. The identifications these equations rest on

Every equation below is algebra once the identifications it names are granted. They are listed here so that a reader can see exactly where established physics ends and IAM's reading begins. Each is tested against measurement, not assumed to be true; the tests are in section 6.

| | Identification | What is established | What IAM identifies |
|---|---|---|---|
| I1 | **One ATP.** One restore of a methyl mark is paid by one ATP at the cell's temperature. | The free energy of ATP hydrolysis in the cell (ΔG_ATP, measured) and k_BT; SAM, the methyl donor, is made from ATP. | That M = ΔG_ATP/(N_A k_BT) is the energy budget of one restore, and that the push across the mark is w = 2M kicks (long form, link 1d). |
| I2 | **The hold is a driven first passage.** A maintained mark is held against thermal kicks by a constant paid push. | First-passage times under a constant drift (drift–diffusion); the sudden limit gives odds 1. | That the restore is a passage driven by w = 2M to completion and the loss the undriven passage over the same coordinate, with each rate the inverse of its mean passage time, so the restore-to-loss odds are the slow-write rule's u_0/u_w at w = 2M. |
| I3 | **The restore balance has Koide's form.** Q = (1 + lost/held)/3. | The form (1 + x)/3 with bounds 1/3 and 2/3 is Koide's relation for the charged-lepton masses (Y. Koide, Lett. Nuovo Cimento 34, 201 (1982); Phys. Lett. B 120, 161 (1983)), read geometrically by R. Foot (1994). | That the same form is the held-plus-lost balance of one restore, and that its value at the cell, Q_cell, is the strength of the domain term. |
| I4 | **The held energy has Boltzmann's two-state form.** E = k_BT ln((1 − ε)/ε). | Boltzmann's two-state odds in equilibrium. | That the driven steady state's restore-to-loss odds play the role of the two-state odds, so that ln(odds) is the energy held per mark. |
| I5 | **Each strand of a CpG pair is restored on its own.** Each strand of a CpG dyad is restored by its own transfer and holds φ of its ATP, so the pair's held odds are one strand's. | The CpG dyad and maintenance at hemimethylated sites (DNMT1 with UHRF1). | That restores are counted per strand: at sites every cell holds, the two strands act independently (measured on single cells read on both strands). The domain amount is Q_cell (1 − L); at the typical cell it equals 2φ numerically, not as an identity. |
| I6 | **Two removals on the unmethylated side.** A stray mark is removed by the paid restore and by active demethylation (TET), and stray writing follows the local losses. | TET-mediated active demethylation. | That the removal answers the domain at κ times the methylated side. |
| I7 | **The nearest surface pays.** Every irreversible record is written on its nearest encoding surface at that surface's temperature, at least k_BT ln 2 per bit. | Landauer's bound (1961); the horizon thermodynamics of section 8. | That the chromatin is the cell's encoding surface, as the horizon is the universe's (section 8). |
<a id="part-6"></a>

## 2. The nine equations of state


### The nine at a glance

| | Equation of state | Value | What it gives you | Used by |
|---|---|---|---|---|
| 1 | **M, the Mach of the methylome** | M = 20.9405 | Count any push in the cell in one currency. | 19 instruments |
| 2 | **The floor** | 8.047e-10 | Know the left end of every gauge before you read anything. | 15 instruments |
| 3 | **The hold** | ε = 0.04454 (95.55 %) | Know what a maintained CpG must read, in any cell, from physics: 95.55 % methylated. | 58 instruments |
| 4 | **The price of fidelity** | 3.066 k_BT; φ = 0.1464 | Put an energy and an efficiency on keeping the record: 3.066 k_BT (7.91 kJ/mol) per mark, 14.6 % of each ATP. | 24 instruments |
| 5 | **The neighborhood** | l* = 1/e = 0.3679 | Give every CpG its own expected level from its own neighborhood, and draw the boundary of loose (partially methylated) domains at a constant, 1/e, instead of a segmentation threshold someone chose. | 49 instruments |
| 6 | **The unmethylated side** | ln D = 4.066 (1 in 59) | Know why CpG islands stay clear and how often a stray mark should appear on them: the expected level of every unmethylated CpG, from the same M, so a gain of methylation is read against physics and not against a control group. | 52 instruments |
| 7 | **The ceiling** | ε = 1/2 | Know the right end of every gauge: how far a cell can go toward less fidelity. | 23 instruments |
| 8 | **The person** | 1/6 of the person width | Follow one person over time, or compare one organ with the same person's other cells, with a narrower band than between two different people: the person's own share cancels (for two samples, five thirds of W² instead of two W²; with six or more of the person's own cells, narrower than one sample against the law). | 4 instruments |
| 9 | **The restore balance (the dyad); its form is Koide's** | Q = 0.3489 | Read a cell's record the way an operator reads a grid: one number between ⅓ (every loss restored) and ⅔ (equal odds) that says where the restore loop stands, the same balance at every scale of the law. | 14 instruments |

*Terms used here are defined in the glossary on the main README.*

### 1. M, the Mach of the methylome
$$M = \frac{\Delta G_{ATP}}{N_A\,k_B\,T} = 20.9405$$
**What it is.** A dimensionless ratio: the free energy of one ATP inside the cell divided by the thermal energy at body temperature. It says how far one unit of the cell's ordering work stands above the thermal noise that erases the record, as a Mach number says how fast a flow moves against the speed of sound in its own medium. It is not a rate (it has no time in it), not a count of ATP, not the record itself, and not the hold odds g/f of equation 3 (g/f ≈ M + ½). It is the same for every human cell type; it changes with the organism's temperature (a dog at 38.5 °C has M = 20.84).
**What it does.** It is the single number that sets every value below: each equation of state is computed from M and the cell's own layout.
**Tag.** DERIVED (arithmetic from two measured inputs and two exact constants); its reading as the drive of one restore's ATP is identification I1.

**What it lets you do.** Count any push in the cell in one currency. Every energy in IAMCell (a hold, a selection step, a laboratory's shift) is divided by M to say how many ATP equivalents it is worth, so energies from different processes and different cell types can be compared directly.

**How it works, step by step.** Take the free energy of one ATP in the cell, ΔG_ATP = 54 kJ/mol, and the cell's temperature, 310.15 K. One thermal kick at that temperature is worth N_A k_B T = 2578.7 J/mol. Divide: 54000 / 2578.7 = 20.9405. One ATP is about 21 thermal kicks. Nothing biological has been fitted: two exact SI constants and two measured physical inputs.

**Where it sits in IAMCell** (19 instruments, found from the code through the law pieces M, COINS_OF_PUSH, ODDS_OF_PUSH, DG_ATP_BAND, DE_DC): *Fidelity Suite:* Read depth, Split-half reproducibility, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Push lost per e-fold of domain looseness, PMD fraction, Stray writing rate at unmethylated CpGs, Active demethylation share, Stray-traffic power, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Information Sphere readings per tissue family, Region families, Metering uncertainty of every whole-sample reading; *Reference Scale:* Gauge uncertainty from the ATP band.

### 2. The floor — the best fidelity one ATP can buy
$$\varepsilon_{floor} = \frac{1}{1 + e^{M}} = 8.0471e-10$$
**What it is.** The smallest error a two-state record can have against thermal kicks when its held and lost states differ in free energy by one ATP (Boltzmann odds e^(−M)); a barrier between the states would set only how fast they exchange.
**What it does.** It is the left end of the scale. No reading falls below it: one ATP cannot buy a smaller error. On the restore balance (equation 9) the floor sits at (1 + ε_floor/(1 − ε_floor))/3 = (1 + e^{−M})/3 = 0.3333333336, a hair above ⅓ (exact; the shorter (1 + ε_floor)/3 differs only at the 19th decimal).
**Tag.** DERIVED given I1 and I4 (the two-state odds of a free-energy gap of M).

**What it lets you do.** Know the left end of every gauge before you read anything. A reading cannot fall below the floor: one ATP cannot buy a smaller error. Left of 1 is a tighter record than the law's, toward the floor; right of 1 is less fidelity, toward equal odds.

**How it works, step by step.** One ATP can make a mark e^M = 1.243e+09 times more likely to stay than to go. The best error one ATP can buy is therefore 1/(1 + e^M) = 8.047e-10. On the maintenance gauge the floor sits at 8.047e-10 / 0.04454 = 1.81e-08 of the reference point: in practice, zero.

**Where it sits in IAMCell** (15 instruments, found from the code through the law pieces FLOOR): *Fidelity Suite:* Read depth, Split-half reproducibility, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Distance to maximum entropy, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Information Sphere readings per tissue family, Region families, Report safeguards: claim scan, scope, red flags; *Reference Scale:* Gauge uncertainty from the ATP band.

### 3. The hold — restores per loss, and the steady-state maintenance error
The work of one restore is one methyl transfer, one SAM, which costs two ATP equivalents:
$$W = 2M = 41.8811$$
The restore drives a lost mark to completion with work W; a loss is the same thermal passage with no work done. With each rate the inverse of its mean first-passage time (identification I2), the restores per loss are the undriven passage time over the driven one (the slow-write rule; the first-passage problem, its coordinate, boundaries and drift are solved step by step in the long form, 1e.5):
$$\frac{g}{f} = \frac{W/2}{1 - (1 - e^{-W})/W} = 21.4528$$
So a maintained methylated CpG carries the steady-state maintenance error
$$\varepsilon_{law} = \frac{1}{1 + g/f} = 0.0445379\quad\Rightarrow\quad \text{level} = 1-\varepsilon_{law} = 95.55\,\%$$
**What it is.** The reference point of the scale: the level a maintained site must hold, predicted from physics, not read from control samples (95.55 % at the nominal ATP; 95.5 to 96.1 % across the ATP band 53.5–61.7 kJ/mol).
**What it does.** It is the "1" of every maintenance reading. A sample's maintenance error rate is read as its measured error over this one (through its laboratory term): 1 = as the law predicts; above 1 = less fidelity toward the ceiling; below 1 = more fidelity toward the floor.
**Tag.** DERIVED given I1 and I2; the first-passage algebra itself is exact.

**What it lets you do.** Know what a maintained CpG must read, in any cell, from physics: 95.55 % methylated. This is the reference point (the 1 on every maintenance gauge), and the operating range around it, so one sample is read against the law and not against other people.

**How it works, step by step.** A restore uses one SAM, paid with two ATP equivalents, so the push is W = 2M = 41.88 kT. A push of size x restores a lost mark (x/2) / (1 − (1 − e^(−x))/x) times for every time it fails (the slow-write rule): at x = 41.88 that is 20.941 / 0.97612 = 21.45. The steady-state maintenance error is the share of failures, 1/(1 + 21.45) = 0.04454, so the level is 95.55 %. A sample's maintenance reading is its observed error over this, after its laboratory's one measured term (1 for the atlas laboratory). Its operating range is 2√(SE² + W_p²) in ln, with W_p = 0.04 the measured person-to-person width: before counting error, 0.923 to 1.083.

**Where it sits in IAMCell** (58 instruments, found from the code through the law pieces G_OVER_F, EPS_LAW, W, EPS_LAB, A_CONTROL_FREE, ATLAS_TERM_LAW, N_HELD, OPERATING_HALFWIDTH, SD_PERSON_LN_HELD, KAPPA_POOLED): *Fidelity Suite:* Read depth, Split-half reproducibility, Laboratory term, Reference integrity and provenance, Maintenance error rate at methylated CpGs, Maintenance error rate, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Hold alarm, Run lengths of consecutive losses, PMD fraction, Stray writing rate at unmethylated CpGs, Writer selectivity, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Restore balance of the unmethylated record, Distance to maximum entropy, Island and PMD regions, Regions changed on the information sphere, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Information Sphere readings per tissue family, Differentially methylated blocks, Differentially methylated places, Per-CpG detection limit at sequencing depth, Region families, Windows of changed co-methylation and run lengths, Within-person change between two samples, Counter transfer, Metering uncertainty of every whole-sample reading, Normalized methylation entropy at identity CpGs, Array-transfer projection of the law, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags; *Atlas:* Methylation state per CpG, Constitutively methylated background; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated, Each cell against the person's own other cells, Shared offset of all cells of one sample; *Reference Scale:* Gauge uncertainty from the ATP band.

### 4. The price of fidelity — the energy that holds a mark, and the share of each ATP
$$\frac{E_{hold}}{k_BT} = \ln(g/f) = 3.06585,\qquad E_{hold} = 3.06585\,k_BT \;=\; 7.91\ \text{kJ/mol}$$
$$\varphi = \frac{E_{hold}}{M} = 0.1464$$
**What it is.** The energy that keeps each methylated mark in place, and the share of each ATP that ends up as that hold. The rest of one ATP, 85.4 %, is the spent part of each restore (held and spent as link 1 defines them), dissipated as heat: that is the running cost of keeping the record.
**What it does.** E_hold is the hold at the reference point; φ is the cell's maintenance efficiency. A paid pump can keep at most a third of what it pays (PUMP_CEILING = 1/3; proved in the long form, 1e.7), and the cell keeps 0.146, well inside that bound.
**Measured.** φ = 0.1473 ± 0.0057 measured against 0.1464 predicted: 0.16 standard errors apart.
**Tag.** DERIVED given I4.

**What it lets you do.** Put an energy and an efficiency on keeping the record: 3.066 k_BT (7.91 kJ/mol) per mark, 14.6 % of each ATP. Methylation becomes a cost that can be set against the cell's energy budget (ATP state, methyl-donor supply), and a measured efficiency (the Information Sphere's φ) can be compared with the law's.

**How it works, step by step.** The energy that holds a mark is the log of its odds: ln 21.45 = 3.066 k_BT. As a share of one ATP: 3.066 / 20.941 = 0.1464. The rest, 85.4 %, is dissipated as heat: the running cost of a record that is continuously paid. A paid pump can keep at most a third of what it pays, and 0.146 sits inside that bound. Measured: 0.1473 ± 0.0057.

**Where it sits in IAMCell** (24 instruments, found from the code through the law pieces E_HOLD, PHI, PHI_OF_ODDS, E_OF_EPS, PUMP_CEILING): *Fidelity Suite:* Read depth, Split-half reproducibility, Laboratory term, Maintenance error rate, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, PMD fraction, Retention energy per CpG, Stray writing rate at unmethylated CpGs, Writer selectivity, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Information Sphere readings per tissue family, Region families, Metering uncertainty of every whole-sample reading; *Atlas:* Reference methylation level per CpG; *Reference Scale:* Gauge uncertainty from the ATP band.

### 5. The neighborhood — where the hold turns over
A site's hold depends on how loose its surrounding domain is (x, the domain's looseness) and on how loose the cell is overall (L, its loose share):
$$E(x, L) = E_{hold} - Q_{cell}\,(1-L)\,\ln\frac{x}{l^*},\qquad \varepsilon(x, L) = \frac{1}{1+e^{E(x,L)}},\qquad l^* = \frac{1}{e} = 0.36788$$
**What it is.** l* = 1/e is the stationary point of the looseness term x ln x (its slope vanishes there): the looseness at which a site holds exactly E_hold. Looser domains hold less; a looser cell feels it less.
**What it does.** It gives every site its own expected level from its own neighborhood. The field draws partially methylated domains by segmentation with chosen cut-offs; here the boundary is a constant of the law.
**Measured.** The domain amount, 2φ = 0.2928, met blind on unread libraries (0.291, range 0.257–0.310); the cell's own amount over Q_cell (1 − L) read 0.970 (0.923–1.000) blind, inside its bar 0.95–1.05.
**Tag.** DERIVED given I3 (the strength Q_cell) and I5 (the amount 2φ, met blind); l* = 1/e is the stationary point of the looseness term.

**What it lets you do.** Give every CpG its own expected level from its own neighborhood, and draw the boundary of loose (partially methylated) domains at a constant, 1/e, instead of a segmentation threshold someone chose.

**How it works, step by step.** A site's hold is E(x, L) = E_hold − Q_cell (1 − L) ln(x / l*), with x its domain's looseness and L the cell's loose share. At x = l* = 1/e = 0.3679, the log is zero and the site holds exactly E_hold. Worked example, a looser domain x = 0.6 in a cell with L = 0: ln(0.6 / 0.3679) = 0.489; E = 3.066 − 0.3489 × 0.489 = 2.895 k_BT; steady-state maintenance error 1/(1 + e^2.895) = 0.0524, level 94.8 %. The same site in a cell with L = 0.5 feels half the pull: E = 2.981, error 0.0483.

**Where it sits in IAMCell** (49 instruments, found from the code through the law pieces L_STAR, E_DOMAIN, EPS_DOMAIN, LSTAR_OF_E0, DRIVE_COEF, DRIVE_SLOPE, DEDW_2M): *Fidelity Suite:* Read depth, Reference integrity and provenance, Maintenance error rate at methylated CpGs, Maintenance error rate, Thermodynamic efficiency of the methylation hold, Push lost per e-fold of domain looseness, Run lengths of consecutive losses, PMD fraction, Retention energy per CpG, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Distance to maximum entropy, Island and PMD regions, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Overdispersion of maintenance error between regions, Differentially methylated blocks, Per-CpG detection limit at sequencing depth, Region families, Windows of changed co-methylation and run lengths, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags, Distance between methylation states; *Atlas:* Reference methylation level per CpG, Laboratory-term calibration of the held-CpG methylation level, PMDs and HMDs, Per-cell reference, Atlas dictionary, Law fingerprint per library; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Methylation-level deconvolution with physics-based reference channels, Anomalous read detection, then tissue of origin, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Stacked per-cell signal across marker CpGs, Unknown cell type, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated, Per-cell maintenance and de novo readings by component separation; *Reference Scale:* Gauge uncertainty from the ATP band.

How the steady-state maintenance error moves with looseness (a cell with L = 0):

| domain looseness x | held energy E (k_BT) | steady-state maintenance error ε | level |
|---|---|---|---|
| 0.1000 | 3.520 | 0.0287 | 97.1 % |
| 0.2000 | 3.278 | 0.0363 | 96.4 % |
| 0.3679 (= l*) | 3.066 | 0.0445 | 95.5 % |
| 0.5000 | 2.959 | 0.0493 | 95.1 % |
| 0.8000 | 2.795 | 0.0576 | 94.2 % |
| 1.0000 | 2.717 | 0.0620 | 93.8 % |

### 6. The unmethylated side — keeping sites clear
At CpGs the cell keeps unmethylated, the writer makes one selection step whose strength comes from the same M. At the turning point l* it is
$$\ln D_0 = E_{hold} + 1 = 4.06585\qquad(D_0 = 58.31)$$
(the + 1 is the gradient of the looseness term, d(x ln x)/dx = 1, contributed by a fully loose domain and read at the intercept l*; derived in the long form, 1e.10). D_0 is the selection strength before the cell's own unmethylated amount n_b = κ Q_cell (1 − L). At a site's own neighborhood:
$$\ln D(x, L) = \ln D_0 + \kappa\,Q_{cell}\,(1-L)\,\big(1 - \ln(x/l^*)\big),\qquad \text{stray mark rate} = \frac{1}{1 + D}$$
At the turning point x = l* the log vanishes and ln D(l*, L) = ln D_0 + n_b. For the typical cell (Q_cell (1 − L) = 2φ, κ = 0.806 pooled): n_b = 0.2360, ln D(l*) = 4.3019, D = 73.8.
**What it is.** How strongly an unmethylated site is kept clear: the odds against a stray mark appearing. At l* in the typical cell, a stray mark appears at about 1 call in 75 (rate 0.0134); with no unmethylated amount of its own (n_b = 0) it would be 1 in 59.
**What it does.** It is the reference point of every de novo (writing) reading: islands stay clear because of it, and a sample's stray marks are read against it.
**Tag.** DERIVED given I6; κ, the cell's coupling, is measured per cell type (measured by role).

**What it lets you do.** Know why CpG islands stay clear and how often a stray mark should appear on them: the expected level of every unmethylated CpG, from the same M, so a gain of methylation is read against physics and not against a control group.

**How it works, step by step.** At sites the cell keeps clear, the de novo writer makes one selection step against marking. Its strength at the reference looseness is ln D = E_hold + 1 = 4.066, so D = 58.3, and the stray level is 1/(1 + D) = 0.0169: about 1 call in 59. Away from l* the selection strengthens or weakens with the neighborhood (pooled κ = 0.806): at x = 0.6, L = 0 the stray level is 0.0146; at x = 0.2 it is 0.0108. A sample's de novo reading is its observed stray level over this.

**Where it sits in IAMCell** (52 instruments, found from the code through the law pieces LND_LEVEL, LND_LAW, LND_SHIFT, LND_DOMAIN, LND_AT_LSTAR, STRAY_DOMAIN, NB_BARE, Q_BARE, SD_PERSON_LND_BARE): *Fidelity Suite:* Laboratory term, Reference integrity and provenance, Thermodynamic efficiency of the methylation hold, Run lengths of consecutive losses, PMD fraction, Stray writing rate at unmethylated CpGs, Writer selectivity, De novo methylation rate on IAM's Law, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Stray hypermethylation at never-marked CpG islands, Restore balance of the unmethylated record, Distance to maximum entropy, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Differentially methylated places, Per-CpG detection limit at sequencing depth, Windows of changed co-methylation and run lengths, Within-person change between two samples, Plasma all-bare-site background, Array-transfer projection of the law, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags, Distance between methylation states; *Atlas:* Methylation state per CpG, Reference methylation level per CpG, Laboratory-term calibration of the held-CpG methylation level, PMDs and HMDs, Per-cell reference, Atlas dictionary, Law fingerprint per library; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Methylation-level deconvolution with physics-based reference channels, Anomalous read detection, then tissue of origin, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, Unknown cell type, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Each cell against the person's own other cells, Shared offset of all cells of one sample, Per-cell maintenance and de novo readings by component separation.

### 7. The ceiling — the full surface
$$\varepsilon_{ceiling} = \tfrac12$$
**What it is.** Every identity site at equal odds: the cell's record written as fully as it can be. On the restore balance it is ⅔.
**What it does.** It is the right end of the scale. Right of the reference point means **more** writing, filling toward the full surface (the direction of rising entropy on the cell's surface); cancer sits there and has not lost its identity, and beyond the ceiling is system collapse (both IAM identifications, to be tested on tumor data; long form 1e.24).
**Tag.** DERIVED: the sudden limit of the slow-write rule (odds 1).

**What it lets you do.** Know the right end of every gauge: how far a cell can go toward less fidelity. A reading's distance to the ceiling says how much of its identity surface is still held; cancer sits right of 1 and keeps its identity.

**How it works, step by step.** At the ceiling every identity site sits at equal odds, error 1/2: the full surface written. On the maintenance gauge it sits at 0.5 / 0.04454 = 11.2 times the reference error (before the laboratory term). The gauge therefore runs floor (1.8e-08) – reference point (1) – ceiling (11.2), every mark computed, none set from samples.

**Where it sits in IAMCell** (23 instruments, found from the code through the law pieces CEILING_EPS, BALANCE_AT_COIN_FLIP): *Fidelity Suite:* Reference integrity and provenance, Run lengths of consecutive losses, PMD fraction, Response of the unmethylated side to domain looseness, Normalized methylation entropy at cell-identity CpGs, Distance to maximum entropy, Differentially methylated blocks, Differentially methylated places, Per-CpG detection limit at sequencing depth, Windows of changed co-methylation and run lengths, Report safeguards: claim scan, scope, red flags; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated.
**The same ½ at loose CpGs.** A CpG the cell keeps neither methylated nor clear is restored without a sustained push: the sudden end of the slow-write rule, one restore per loss. Its level is therefore the ceiling's ½, reached locally rather than across the whole surface, and the atlas's loose class uses this level (long form 1d). Whether real loose CpGs sit at ½ on average is a question of data, separate from the derivation.

### 8. The person — one sixth, from the double helix
A CpG is a pair of sites, one on each strand, so the record at one CpG has three states: no tag (0), one tag (½), two tags (1). Their variance is
$$\tfrac13\big(0 + \tfrac14 + 1\big) - \big(\tfrac12\big)^2 = \tfrac16,\qquad\text{and}\qquad \tfrac12\times\tfrac13 = \tfrac16$$
(half a settled record, link 3 of the long form, times the third a paid pump keeps at most, 1e.7; the dyad reading is derived in 1e.16).
**What it is.** The share of person-to-person variance that a person carries across all their cell types: their own genome, carried on the dyad. It carries no energy.
**What it does.** When a person is compared with themself (one organ against their own other cells, or two samples a year apart), the sixth cancels and the comparison narrows:
$$\text{half-width within a person} = 2\sqrt{SE^2 + \tfrac56 W_p^2 (1 + 1/K)}$$
Here W_p = 0.040 is the measured person-to-person width (long form 1e.15), SE the sample's metering uncertainty and K the number of the person's other cells it is compared with. A single reading against 1 keeps the full person width.
**Tag.** IAM IDENTIFICATION for the equal weight on the three dyad states; with the binomial weights (¼, ½, ¼) of two independent strands the variance is ⅛, so the ⅙ rests on that premise and on the person-to-person measurement in section 6.

**What it lets you do.** Follow one person over time, or compare one organ with the same person's other cells, with a narrower band than between two different people: the person's own share cancels (for two samples, five thirds of W² instead of two W²; with six or more of the person's own cells, narrower than one sample against the law).

**How it works, step by step.** A CpG pair on the double helix carries no mark, one or two: 0, ½, 1. Spread evenly over those three states the variance is 1/6 = ½ × ⅓ (half a settled record times the pump's third). That sixth of the person-to-person variance travels with the person across all their cells. Within one person it cancels: with metering error 0.011 and K = 4 other cells, the half-width falls from 0.092 to 0.085. A single reading against 1 still carries the full width, because across people the whole width applies.

**Where it sits in IAMCell** (4 instruments, found from the code through the law pieces PERSON_SHARE, WITHIN_PERSON_HALFWIDTH, SHARED_OFFSET_HALFWIDTH): *Deconvolution Suite:* Each cell against the person's own other cells, Shared offset of all cells of one sample; *Fidelity Suite:* Within-person change between two samples, Metering uncertainty of every whole-sample reading.

### 9. The restore balance (the dyad); its form is Koide's
$$Q_{cell} = \frac{1 + \text{lost}/\text{held}}{3} = \frac{1 + 1/(g/f)}{3} = 0.348871$$
**What it is.** Each restore read as a balance between what is held and what is lost. It sits at ⅓ when nothing is lost (the floor's end) and at ⅔ at equal odds (the ceiling's end); the maintained cell sits at 0.3489.
**What it does.** It is the bridge between the hold and the neighborhood: it sets how strongly domain looseness weakens the hold (equation 5), how strongly it shifts the unmethylated side (equation 6), and how many ATP equivalents per restore a looser domain loses (the drive coefficient, 0.7152).
**Tag.** DERIVED given I3; the form is Koide's (Koide 1982, 1983; Foot 1994).

**What it lets you do.** Read a cell's record the way an operator reads a grid: one number between ⅓ (every loss restored) and ⅔ (equal odds) that says where the restore loop stands, the same balance at every scale of the law.

**How it works, step by step.** Q = (1 + lost/held)/3 per restore. At the reference point lost/held = 1/21.45, so Q = (1 + 0.0466)/3 = 0.3489. At the floor it is ⅓ to nine decimals; at equal odds it is ⅔. Q_cell also sets how strongly a site feels its neighborhood (equation 5). The Information Sphere places the sample's own Q against 0.3489.

**Where it sits in IAMCell** (14 instruments, found from the code through the law pieces Q_CELL, BALANCE_AT_FLOOR, N_TYPICAL): *Fidelity Suite:* Read depth, Maintenance error rate, Push lost per e-fold of domain looseness, PMD fraction, Retention energy per CpG, Active demethylation share, Stray-traffic power, Restore balance of the unmethylated record, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Region families, Counter transfer; *Atlas:* Reference methylation level per CpG; *Reference Scale:* Gauge uncertainty from the ATP band.

---
<a id="part-7"></a>

## 3. The nine values at a glance

| # | Quantity | Formula | Value | Belongs to |
|---|---|---|---|---|
| 1 | M | ΔG_ATP / (N_A k_B T) | 20.9405 | the margin over the noise |
| 2 | Floor | 1/(1 + e^M) | 8.0471e-10 | the floor |
| 3 | g/f | (W/2)/(1 − (1 − e^(−W))/W), W = 2M | 21.4528 | the hold |
| 4 | ε_law | 1/(1 + g/f) | 0.044538 | the hold |
| 5 | E_hold | ln(g/f) | 3.06585 k_BT | the price |
| 6 | φ | E_hold / M | 0.1464 | the price |
| 7 | Q_cell | (1 + 1/(g/f))/3 | 0.348871 | the balance |
| 8 | l* | 1/e | 0.367879 | the neighborhood |
| 9 | Ceiling | ½ | 0.5 | the ceiling |
| + | ln D(l*) | E_hold + 1 | 4.06585 | the unmethylated side |
| + | Person share | ½ × ⅓ | 0.166667 | the person |

---

<a id="part-8"></a>

## 4. Every derived constant in the law module

| Name | Formula | Value | What it determines |
|---|---|---|---|
| M | `DG_ATP / (N_A * K_B * T_CELL)` | 20.9405 | one ATP's drive in thermal kicks at the cell's temperature |
| FLOOR | `1 / (1 + exp(M))` | 8.04713e-10 | the least error one ATP can buy against thermal kicks: a record held by the landscape alone |
| W | `2 * M` | 41.8811 | the work per restore: one methyl transfer, one SAM, two ATP equivalents (adenylate kinase at equilibrium) |
| G_OVER_F | `(W / 2) / (1 - (1 - exp(-W)) / W)` | 21.4528 | restore-to-loss odds of a driven passage: undriven over driven first-passage time (the slow-write rule) |
| EPS_LAW | `1 / (1 + G_OVER_F)` | 0.0445379 | the law's steady-state maintenance error per site before active demethylation (TET) |
| E_HOLD | `log(G_OVER_F)` | 3.06585 | energy held per mark, the maintained hold (the reference point) |
| PHI | `E_HOLD / M` | 0.146408 | the share of each ATP delivered as hold |
| PHI_COMPACT | `log(M) / M` | 0.145254 | the strong-push compact form of PHI, within 1 %; printed beside PHI, never instead |
| Q_CELL | `(1 + 1 / G_OVER_F) / 3` | 0.348871 | the restore balance for one restore, (1 + lost/held)/3 |
| N_TYPICAL | `2 * PHI` | 0.292815 | the domain law's amount at the typical cell, 0.2928 kT per e-fold of looseness. The amount's rule is Q_CELL (1 - L) (derived, met blind); 2 PHI is its value at the typical loose share L = 0.16, a numerical agreement, not an identity. The 2 is not the CpG pair: each strand is restored by its own transfer |
| BALANCE_AT_FLOOR | `(1 + exp(-M)) / 3` | 0.333333 | the floor in balance units (Q - 1/3 = e^(-E/kT)/3) |
| BALANCE_AT_COIN_FLIP | `2 / 3` | 0.666667 | a sudden write: one restore per loss, equal odds |
| PUMP_CEILING | `1 / 3` | 0.333333 | a paid pump keeps at most 1/3 of what it pays |
| PERSON_SHARE | `PUMP_CEILING / 2` | 0.166667 | the share of the person-to-person variance that a person carries across all their cell types (the dyad: half a settled record times the pump's third) |
| CEILING_EPS | `1 / 2` | 0.5 | the full surface: every identity site at equal odds |
| DEDW_2M | `1 / W - ((1 - exp(-W) - W * exp(-W)) / W ** 2) / (1 - (1 - exp(-W)) / W)` | 0.0232931 | how much held energy one more kick of drive buys at the maintained hold (slope of the slow-write rule) |
| DE_DC | `M * DEDW_2M` | 0.487769 | held energy per ATP of drive at the maintained hold (0.488 kT per ATP) |
| DRIVE_COEF | `Q_CELL / DE_DC` | 0.715238 | link 2, ATP equivalents per restore lost per e-fold of domain looseness, per unit of (1 - L); a sample's slope is -DRIVE_COEF (1 - L). The slope of the slow-write rule is taken at the cell's drive w = 2M, so this is the local slope there; a reading far from 2M needs the slope at its own drive |
| L_STAR | `exp(-1)` | 0.367879 | the domain law's intercept, the stationary point of the looseness term n kT l ln l (E_hold = E_law - n ln(e l_dom)) |
| LND_LEVEL | `log(G_OVER_F) + 1` | 4.06585 | the bare level at l* = 1/e less the sample's own bare amount, ln D(l*) - n_b; E_law from M plus the looseness term's gradient d(l ln l)/dl = 1 at a fully loose domain |

<a id="part-9"></a>

## 5. The law functions the instruments call

Each instrument reads one piece of the law at the sample's own quantities (its own looseness, its own loose share, its own cells). These are the pieces.

| Function | Formula | What it gives |
|---|---|---|
| A_CONTROL_FREE(RATE, EPS) | `RATE / (ATLAS_TERM_LAW * EPS)` | The sample's maintenance error divided by the law's own error at its layout, after the laboratory's term. 1 = the reference point; no control samples |
| BALANCE_OF_EPS(EPS) | `(1 + EPS / (1 - EPS)) / 3` | The held-versus-lost balance of a steady-state maintenance error EPS (lost/held = EPS/(1 - EPS)); equals Q_CELL at EPS_LAW |
| COINS_OF_PUSH(X) | `X / M` | Converts a push in kicks into ATP equivalents per restore (push / M) |
| DRIVE_SLOPE(L) | `-DRIVE_COEF * (1 - L)` | -DRIVE_COEF (1 - L): how a sample's maintenance push falls with domain looseness |
| EPS_DOMAIN(X, LS) | `1 / (1 + exp(E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)))` | The law's error at a methylated CpG whose domain has looseness x, in a cell of PMD fraction L. Looser domains hold less; cells with larger PMD fractions feel it less. This makes every cell type's reference methylome from M and its layout |
| EPS_LAB(EPS) | `ATLAS_TERM_LAW * EPS` | T x eps: the law's steady-state maintenance error multiplied by the laboratory's term, the rate a sample from that laboratory shows at the reference point. The term is measured once, on held molecules, so it enters only there; the expected methylation level at a held CpG uses it |
| E_DOMAIN(X, LS) | `E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)` | E_hold - Q_cell (1 - L) ln(x / l*): the hold at a site of domain looseness x in a cell of PMD fraction L |
| E_OF_EPS(EPS) | `log((1 - EPS) / EPS)` | Ln((1 - eps)/eps): reads an observed maintenance error as energy held, in kT |
| GAUGE_HIGH_HELD(T, EPS) | `CEILING_EPS / (T * EPS)` | A maintenance reading's ceiling mark: equal odds read through the reading's own formula (equal odds taken as read, with the laboratory term only in the denominator; with the atlas laboratory's term of 1 the two scales coincide, and another laboratory states its term beside the mark) |
| GAUGE_HIGH_ODDS(D) | `D * CEILING_EPS / (1 - CEILING_EPS)` | An odds reading's ceiling mark (reading = D_law / D) |
| GAUGE_HIGH_RATE(Q) | `CEILING_EPS / Q` | A rate reading's ceiling mark (reading = rate / the law's rate Q) |
| GAUGE_LOW_HELD(T, EPS) | `FLOOR / (T * EPS)` | A maintenance reading's floor mark: the law's floor read through the reading's own formula (rate over laboratory term x the law's steady-state maintenance error; the floor taken as read, as for the ceiling mark) |
| GAUGE_LOW_ODDS(D) | `D * FLOOR / (1 - FLOOR)` | An odds reading's floor mark (reading = D_law / D, D = (1 - q)/q) |
| GAUGE_LOW_RATE(Q) | `FLOOR / Q` | A rate reading's floor mark (reading = rate / the law's rate Q) |
| KAPPA_OF(E, T) | `(1 - E) + T` | (1 - e) + t, from the TET share of losses e and the strays' traffic t |
| LND_AT_LSTAR(A, NB) | `A - NB * log(L_STAR)` | Ln D at l* = 1/e for a sample with unmethylated-side amount n_b |
| LND_DOMAIN(X, L, KAPPA) | `LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))` | Ln D at a site of domain looseness x: the writer's selection against strays there |
| LND_LAW(NB, L, LREF) | `LND_LEVEL + NB + log((1 - LREF) / (1 - L))` | The reference ln D for this sample from its own unmethylated-side amount and its PMD fraction against its cell type's layout. The de novo score is the distance from it |
| LND_SHIFT(L, LREF) | `log((1 - LREF) / (1 - L))` | Ln((1 - L_ref)/(1 - L)): more PMD region concentrates the same budget on fewer firm sites; coefficient 1, derived |
| LSTAR_OF_E0(E0, LS) | `exp((E0 - E_HOLD) / (Q_CELL * (1 - LS)))` | Reads the reference looseness back from a sample's own intercept (a check that l* = 1/e) |
| NB_BARE(KAPPA, L) | `KAPPA * Q_CELL * (1 - L)` | Kappa Q_cell (1 - L): how strongly a cell's unmethylated side answers domain looseness |
| N_HELD(L) | `Q_CELL * (1 - L)` | Q_cell (1 - L): the strength of the domain term on the methylated side at PMD fraction L |
| ODDS_OF_PUSH(X) | `(X / 2) / (1 - (1 - exp(-X)) / X)` | Restore-to-loss odds of a constant paid push x (first passage); at x = 2M it gives the reference odds |
| OPERATING_HALFWIDTH(SE, W) | `2 * exp(0.5 * log(SE ** 2 + W ** 2))` | 2 x sqrt(SE^2 + W^2): the half-width, in ln, of the operating range around the reference point, from the sample's own metering uncertainty SE and the person-to-person width W at k = 2 (GUM). A reading beyond it is an exceedance to re-check, never a diagnosis |
| PER_CALL_LOSS(EPS) | `EPS` | The per-call loss at a maintained CpG is the law's steady-state maintenance error itself, per site. The counter sees an isolated loss only with both neighbors held, so its expected rate is EPS (1 - EPS_left)(1 - EPS_right); the factor (1 - EPS)^2 is counting geometry, not a laboratory property |
| PHI_OF_ODDS(ODDS) | `log(ODDS) / M` | Ln(odds) / M: the share of each ATP a sample delivers as hold |
| Q_BARE(NB) | `(1 + exp(-LND_LEVEL - NB)) / 3` | (1 + 1/D)/3 for the unmethylated record |
| SHARED_OFFSET_HALFWIDTH(SE, W, K) | `2 * exp(0.5 * log(SE ** 2 + PERSON_SHARE * W ** 2 + (1 - PERSON_SHARE) * W ** 2 / K))` | 2 sqrt(SE^2 + (1/6) W^2 + (5/6) W^2 / K), k = 2 |
| STRAY_DOMAIN(X, L, KAPPA) | `1 / (1 + exp(LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))))` | 1/(1 + D) at an unmethylated CpG of domain looseness x in a cell of PMD fraction L: the expected rate of de novo marks where the cell keeps CpGs unmethylated. More strays than this is less fidelity (right of 1) |
| WITHIN_PERSON_HALFWIDTH(SE, W, K) | `2 * exp(0.5 * log(SE ** 2 + (1 - PERSON_SHARE) * W ** 2 * (1 + 1 / K)))` | 2 sqrt(SE^2 + (5/6) W^2 (1 + 1/K)), k = 2 |

<a id="part-10"></a>

## 6. Where the equations meet measurement

| Prediction | Predicted | Measured | Status |
|---|---|---|---|
| Share of each ATP held, φ | 0.1464 | 0.1473 ± 0.0057 | inside 2 SE |
| Domain amount at the typical cell, 2φ | 0.2928 | 0.291 (0.257–0.310), blind | inside |
| A cell's amount over Q_cell (1 − L) | 1 | 0.970 (0.923–1.000), blind | inside the bar 0.95–1.05 |
| The maintenance error rate at the reference point, planted copies | 1 | 1.0003 ± 0.0041 (10 seeds) | the instrument reads the law it was built on |

<a id="part-11"></a>

## 7. What is measured, and why it cannot be derived

- **ΔG_ATP and T** are properties of the living cell, measured in tissue; the law takes them as the free energy of one ATP and the bath's temperature.
- **The laboratory term** belongs to a laboratory's protocol, not to the cell; every laboratory measures its own, once.
- **The person-to-person widths** are how much people differ; the law gives the reference point, not how far apart individuals sit around it.
- **The cell's layout** (which CpGs each cell type keeps, and how loose each domain is) is measured on purified cells in the atlas: the law gives what each kept site should read, the atlas gives where the sites are.
<a id="part-12"></a>

## 8. How these equations of state meet Einstein's

Jacobson showed in 1995 that Einstein's field equations follow from one thermodynamic statement, the reversible Clausius relation δQ = T dS, applied at every local Rindler horizon at its Unruh temperature, with the horizon's entropy proportional to its area: η = 1/(4ℓ_P²) nats per unit area, the Bekenstein-Hawking value. In his words, the Einstein equation is "an equation of state" (*Phys. Rev. Lett.* 75, 1260). **ESTABLISHED.** Cai and Kim applied the same first law to the apparent horizon of an expanding universe and obtained the Friedmann equations (*JHEP* 0502:050, 2005). **ESTABLISHED.** Eling, Guedens and Jacobson extended it to the non-equilibrium balance dS = δQ/T + d_iS, where d_iS is entropy produced inside (*Phys. Rev. Lett.* 96, 121301, 2006). **ESTABLISHED.**

IAM's Law makes the same first-law statement for every surface that holds a record, and the methylome's equations of state are that statement at the chromatin.

### The same first law at three surfaces

| | Spacetime (Jacobson) | The cosmic horizon (IAM) | The chromatin (IAM) |
|---|---|---|---|
| Surface | every local horizon | the apparent horizon | the DNA's surface, where the tags sit |
| Temperature | Unruh, set by acceleration | Gibbons-Hawking, T_GH = ħH/2πk_B = 2.6459×10⁻³⁰ K today | the cell's own, 310.15 K |
| Entropy per unit of surface | 1/(4ℓ_P²) nats per area | the same; one bit is 4 ln2 ℓ_P² = 7.2428×10⁻⁷⁰ m² | one bit per CpG site (marked or not) |
| The first law | δQ = T dS, at equilibrium | −dE = T_GH d(S_geo + S_info) | each restore pays at least k_BT ln 2 at 310.15 K, from one ATP of M = 20.9405 thermal units per ATP (nominal; 20.75 to 23.93 across the ATP band) |
| What it yields | Einstein's equations | Friedmann's equations: the background unchanged, the record's entry added in matter's sector (long form, Section 10) | the hold 3.066 k_BT, the maintenance error 0.04454, 21.45 restores per loss |
| The produced share | d_iS (Eling, Guedens and Jacobson) | d_iS = −dS_info, the records written | 85.4 % of each ATP leaves as heat; 14.6 % holds the mark |
| Full | — | the Hubble sphere is a saturated Bekenstein region (GM/Rc² = 1/2: at that radius Bekenstein's bound 2πER/ħc equals the area entropy A/4ℓ_P²) | the ceiling: every identity site at equal odds |

### Where they overlap exactly

1. **One bit at a horizon is one Planck tile.** Put heat k_BT ln 2 into any horizon at its own temperature, and its area grows by exactly 4 ln2 ℓ_P², whatever its surface gravity. Landauer's floor, which is a bound on a warm surface, becomes an equality at a horizon, where heat enters reversibly under the horizon first law. This is Jacobson's η read in bits. **DERIVED** (from Bekenstein 1973 and Hawking 1975, ESTABLISHED).
2. **The cosmic coupling comes from Einstein's equations.** Einstein's equations give the Tolman-Komar mass (Tolman 1930; Komar 1959), and Smarr's relation (Smarr 1973; Euler's theorem for a horizon's mass; its use at the cosmological apparent horizon is argued in the long form, Section 8) books half of the enclosed rest energy at the horizon's temperature. Priced at T_GH, that half is the record's entry per e-fold if and only if β_m = Ω_m/2 = 0.15765, which gives matter's expansion rate 67.16 √(1 + β_m) = 72.26 against light's 67.16 (67.16 ± 0.47 km/s/Mpc is IAM's own MCMC fit to the Planck CMB data, a measured input; Ω_m = 0.3153 is from the Planck 2018 table). **DERIVED** top-down from general relativity; one identification remains: that rest mass is the writing capacity.
3. **The record keeps two of three.** When a record is written, a three-part state is kept as two (scale and balance), and the phase, which is time, is dropped. A volume's worth of state is held as a surface. This is the same 3D-to-2D form the area law expresses for horizons. **DERIVED** (the identity of Step 4 of the long form: the record keeps scale and action and drops the phase); **IAM IDENTIFICATION** (that each surface writes this way).

### What IAM's Law adds

- **It keeps the area law exact.** IAM keeps S = A/4ℓ_P² as it stands and adds only a count of the records written, in the slot Eling, Guedens and Jacobson identified for entropy produced inside. The background Friedmann equation is unchanged; the record enters matter's sector. **IAM IDENTIFICATION** (the record term; the sector rule is a symmetry argument).
- **It names the surface and its temperature for every record.** Jacobson's surfaces are horizons. IAM's Law applies the same first law wherever a record is held: at a horizon, where Landauer's price is an equality, and on warm matter, where it is a floor paid in full, held and spent.
- **It separates who writes.** Matter carries proper time and writes. Light, on the light cone, writes nothing in flight. **Established physics + IAM IDENTIFICATION.**
- **It keeps two entries.** A tag restored on chromatin is written first at 310 K; its entry on the cosmic horizon is booked at T_GH, a temperature about 1.17×10³² times colder. **IAM IDENTIFICATION.**

### What the cell's equations rest on

The cell's equations of state use only the first law at the cell's own surface, with the free energy of ATP and the cell's temperature, together with the identifications named at each section's tag (I1 to I7: one ATP; the hold as a driven first passage; the Koide form of the balance; Boltzmann's two-state form of the held energy; one restore per strand; two removals on the unmethylated side; the nearest surface pays) and the cell's measured layout. The record constraint behind the cosmic history E(a) = e^(1−1/a) is an **IAM IDENTIFICATION** (a premise), stated as such in the long-form derivation; the cell's equations do not use it.


*Generated from the instrument's law module (fingerprint c36e05ab2970bc75); every number is computed, none typed.*
