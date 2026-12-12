# IAMCell Reference Scale

**IAMCell Reference Scale: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature**

*Record:* DOI reserved; the record is published when the release is complete.

**The equations of state of the methylome.** DNA methylation is not a static record. It is a continuously paid operation, governed by the laws of thermodynamics and by a candidate law of physics, IAM's Law: every mark the cell keeps is restored against loss at the cell's own temperature, paid for in ATP, and the price of keeping it is set in bits and k_BT. From the free energy of one ATP and that temperature, the law gives the equations of state of this paid record: the level a maintained site must hold, the energy that holds it, where loose domains begin, how strongly unmethylated sites are kept clear, and the floor and ceiling between which a cell's record can run. These equations are the basis of a physical metrology of the methylome. Every equation is given with its full derivation, for anyone to review.

A small software package that anyone can use on its own: the scale's fixed points and the law's equations, with the checks that recompute them. In metrology terms it is a **gauge**: a lower bound, a reference point and an upper bound computed from defining constants (k_B, N_A), the cell's temperature (310.15 K) and the free energy of one ATP hydrolysis (a measured input, stated with its in-cell band). Nothing in it is fitted to biology.

**What it computes.** Every irreversible write of a methyl record costs at least k_BT ln 2 per bit (Landauer); IAM's Law names where it is paid, on chromatin at the cell's temperature. From one ATP coin, M = ΔG_ATP/(N_A k_B T) = 20.94 thermal kicks, the package derives:
- the **lower bound** 1/(1 + e^M), the least error one coin can buy;
- the **reference steady-state maintenance error** ε = 0.04454 per methylated CpG: maintenance read as a continuously paid restore cycle (two coins per methyl transfer, one SAM), about 21.45 restores for each loss. This is the thermodynamics of computation applied to a living record: a kept bit is paid for, irreversibly, at the cell's own temperature, and the steady-state maintenance error is the price of keeping it, in bits and k_BT;
- the **energy that holds** a methylated CpG, 3.066 k_BT, and the share of each coin it keeps, φ = 0.1464 (measured 0.147); a paid pump keeps at most a third of what it pays;
- the **writer's selection** at unmethylated CpGs, 1/(1 + D), with ln D from M;
- the **domain law**: how the steady-state maintenance error grows with chromatin looseness, with the PMD boundary at l* = 1/e;
- the **upper bound**: every identity CpG at a coin flip, the full surface;
- the **operating range** around the reference point, from the sample's metering error and the measured person-to-person width (k = 2, GUM), with the person's derived share of that width, 1/6, for comparisons within one person.

**Contents.** The law module (inputs, derived constants and law functions, generated from one record and fingerprinted), the equations script that evaluates every equation and checks it against the derivation, the derivation itself, and the per-unit system for expressing any reading on the scale. The few quantities that are measured by their role (each laboratory's calibration term, the person-to-person width) are stated as such, with why the law cannot give them.

**What is new.** Methylation studies compare samples with controls, so the answer moves with the choice of controls and there is no zero and no scale. This package supplies the scale: one sample, one reading, its distance from the reference point and from the bounds, with its uncertainty.

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **The uncertainty of a result** | p-values and false discovery rates for group differences | an expanded uncertainty (k = 2) on each reading, as in measurement science, traceable to the SI's defining constants through k_B and N_A | a result that can be stated, reproduced and audited like any physical measurement | every reading carries its interval; the measured range of ATP free energy (53.5–61.7 kJ/mol) is carried into the law's numbers (maintenance error 0.0393–0.0449) |

### Placing a laboratory on the scale, in detail

| | Batch correction (current practice) | IAMCell |
|---|---|---|
| Parameters per laboratory | two per CpG per batch (hundreds of thousands on an array) | one number |
| Estimated from | each study's own samples, every time | the laboratory's own libraries, once |
| Corrects toward | the average of the samples present | the law's fixed scale |
| Can absorb biology | yes, when the design is unbalanced; false differences have been shown (Price and Robinson 2018; Zindler et al. 2020) | hardly: one number shared by every cell type and site cannot fit a cell-specific change |
| Adding a sample or study | refit (incremental forms exist for this, iComBat 2025) | nothing changes |
| The reference laboratory | corrected like any other batch | 1: nothing to correct |

One number per laboratory is too stiff to hide anything: a laboratory whose readings needed different corrections for different cell types or sites could not be brought onto the scale by one term, and that disagreement is itself the warning. Per-site, per-batch parameters can always fit, which is why they can create or erase differences.

> ### New to the field
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **A reference scale for DNA methylation derived from physics**: three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at a coin flip).
> - **Restore balance and its two fixed points (one third and two thirds)**: every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at a coin flip, one restore per loss.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **One calibration term per laboratory, measured once by role**: the field removes batch effects against control samples (e.g. ComBat); the difference: a single named calibration term against a physics reference is new in form.

## Contents

**Inputs (measured, with their bands).** Boltzmann constant; Avogadro constant; Cell temperature (37 C); In-cell free energy of ATP hydrolysis; The atlas laboratory's calibration term; Pooled response of the unmethylated side; Person-to-person width on the unmethylated side; Person-to-person width, maintenance side.

**Derived constants.** The coin in thermal kicks; Lower fixed point (the least error one ATP can buy); Work per maintenance restore; Restores per loss (maintenance odds); Reference maintenance error per methylated CpG; Retention energy of a methylated CpG; Maintenance efficiency; The person's share of the person-to-person variance (1/6); Maintenance efficiency, compact form; Restore balance (held plus lost); Domain-term amount at a typical cell; Lower fixed point in balance units; Balance of a sudden write; Pump ceiling; Upper fixed point (the full surface); Hold gained per extra kick of push; Hold gained per extra coin; Coins lost per e-fold of domain looseness; Reference domain looseness (1/e); Reference de novo selectivity (before the cell's own amount).

**Law functions.** Maintenance error rate on the law (control-free); Coins per restore from the push; Push lost per e-fold of looseness at a sample's L; Reference maintenance error at one CpG; Reference retention energy at one CpG; Retention energy from an observed error; Response of the unmethylated side; De novo selectivity at the reference looseness; De novo selectivity at one CpG; The law's de novo selectivity for a sample; Shift of selectivity with PMD fraction; Domain intercept from a sample's line; Unmethylated-side amount; Methylated-side amount; Maintenance odds from a push; Efficiency from observed odds; Restore balance of the unmethylated side; Reference de novo stray level at one CpG; Steady-state maintenance error as a laboratory reads it; Normal operating range; Half-width of a reading against the same person; Half-width of the mean of a sample's cells around 1.

**Statistics and uncertainty** (2)

- Per-unit readings (per-unit system) — in use (development branch)
- Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy) — in use (development branch)

## Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **A reference scale for DNA methylation derived from physics** | this work (IAM's Law) | three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at a coin flip). A reading is a position between fixed marks, traceable to the SI's defining constants and stated with its uncertainty | every reading in the field is placed against reference or control samples; no physically derived scale with fixed points was found | derivation (long form) |
| **One calibration term per laboratory, measured once by role** | metrology (calibration of an instrument to a reference standard) | each laboratory's readings are placed on the law's scale by one fixed, measured term, the same for every cell type it measures (atlas laboratory 0.911), instead of a batch correction against control samples | the field removes batch effects against control samples (e.g. ComBat); a single named calibration term against a physics reference is new in form | JCGM 200:2012 (VIM), calibration |
| **Restore balance and its two fixed points (one third and two thirds)** | this work (the double helix: a CpG pair holds no, one or two methyl tags) | every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at a coin flip, one restore per loss. The same balance sets how strongly chromatin looseness lowers the hold, and the person's share 1/6 = 1/2 x 1/3 follows from it | new: derived here | derivation (long form 1e) |

---

## The equations of state of the methylome
**IAMCell: Physics of Informational Fidelity & Metrology in the Methylome — a study sheet**

*Every number below is computed from the chain's law module (generated from IAM-Web) on 2026-12-11; none is typed. The full derivations, with every step and argument, are in the long form ([IAM_LAW_DERIVATION_LONG_FORM.md](IAM_LAW_DERIVATION_LONG_FORM.md), shipped in this release).*

---

## 0. What these equations are

DNA methylation is not a static record. It is a **continuously paid operation**: every mark the cell keeps is lost now and then to thermal and chemical disturbance and is put back by the maintenance machinery, and each restore is paid for in ATP at the cell's own temperature. The laws of thermodynamics set the price of keeping an irreversible record (Landauer: at least k_BT ln 2 per bit); IAM's Law, a candidate law of physics, says where that price is paid (on chromatin, the cell's nearest writing surface, at 310 K) and with what coin (one ATP).

The **equations of state** say what a record kept this way must look like, given what one payment is worth: the level a maintained site holds, the energy holding it, how that hold changes with the neighborhood, how strongly unmethylated sites are kept clear, and the two ends (floor and ceiling) between which a cell's record can run. Because they are computed from physical constants and not from control samples, they fix a **scale**: a reference point, a floor and a ceiling, on which one sample can be measured, cell by cell, with its uncertainty. That is the physical metrology of the methylome.

One word on the term: in textbook physics, "equation of state" usually describes equilibrium (a gas at rest). These are the equations of state of a **driven steady state**, a record the cell keeps paying for. Stop paying and the record decays toward the floor.

---

## What knowing the equations of state lets you do

*The methylome is a continuously paid record: a live, driven system, like a power grid, in which every mark is restored against loss at a price set by the cell's energy. Knowing its equations of state lets you:*

1. **Read one sample without a control group.** The reference point, floor and ceiling come from the free energy of ATP and the cell's temperature, so your answer does not move with the controls you happened to choose. *(the hold, the floor, the ceiling)*
2. **Compare laboratories, platforms and years on one scale.** A laboratory enters as one measured term, the same for every cell type, so sequencing and arrays, your laboratory and another, meet on one physical scale. *(the coin; the laboratory term)*
3. **Score every cell in a blood draw, not just the mixture.** Each cell type found in plasma is read on the law at its own neighborhood, including cell types for which no reference cohort exists anywhere. *(the neighborhood, the unmethylated side)*
4. **See direction, not just abnormality.** A reading is more writing (toward the ceiling) or less writing (toward the floor), with its distance from the reference point and its distance to the ceiling. *(the gauge)*
5. **Ask why the methylome sits where it does, not only where.** Why a maintained site holds 95.5 %, why islands stay clear (a stray mark about 1 call in 59), why partially methylated domains begin at 1/e: segmentation thresholds become constants. *(the hold, the unmethylated side, the neighborhood)*
6. **Put an energy on fidelity.** 3.07 k_BT holds each mark, 14.6 % of every ATP: methylation connects to metabolism (ATP state, methyl-donor supply) as a cost you can compute. *(the price of fidelity)*
7. **Follow one person over time with a narrower band.** One sixth of person-to-person variance is the person's own, from the double helix; it cancels when a person is compared with themself, so change is seen sooner. *(the person)*
8. **Run it the way an operator runs a grid.** Operating ranges, a power factor and an angle to the law, a restore balance between 1/3 and 2/3, a load against the ceiling: a cell's record monitored against its ratings, not against its neighbors. *(the restore balance)*
9. **Put an uncertainty on every number.** Each reading carries its counting band and the person-to-person width (GUM practice), so a real change can be told from noise.
10. **Rebuild it yourself.** Every equation ships with its full derivation and a script that recomputes it; every instrument with known-answer tests you can run.

## The informational power grid, in volts

The record runs as a driven, continuously supplied grid, at millivolts rather than kilovolts. Each energy below is per mole, divided by Faraday's constant (the conversion used for batteries and cell membranes):

| | Energy | As a voltage |
|---|---|---|
| Thermal noise floor, k_BT/e at 310.15 K | 1 k_BT | 26.7 mV |
| One ATP coin, ΔG_ATP / F | 54 kJ/mol | 0.56 V |
| One restore (one SAM, two coins) | 108 kJ/mol | 1.12 V |
| The hold on each mark, E_hold | 7.91 kJ/mol | 82 mV |

Each mark is held about 82 mV above a 27 mV noise floor, paid from a 0.56 V supply, and 85.4 % of every coin leaves as heat. The operating logic is a grid operator's: continuous supply, losses restored as they occur, ratings and operating ranges, and a reference point fixed by physics rather than by the neighbors.

## 1. What goes in from outside (and nothing else does)

| Input | Value | Kind | Source |
|---|---|---|---|
| Boltzmann constant k_B | 1.380649e-23 J/K | ESTABLISHED (exact SI) | 2019 SI redefinition |
| Avogadro constant N_A | 6.02214076e+23 /mol | ESTABLISHED (exact SI) | 2019 SI redefinition |
| Cell temperature T | 310.15 K (37 °C) | MEASURED | mammalian body temperature |
| Free energy of one ATP in the cell, ΔG_ATP | 54 kJ/mol | MEASURED | Lehninger (2017); tissue band 53.5–61.7 kJ/mol |

k_BT at 310.15 K = 4.2821e-21 J = 2.5787 kJ/mol.

**Measured once by role** (not physics constants; each is a calibration or a width, stated as measured because the law cannot give it):

| Quantity | Value | What it is |
|---|---|---|
| Laboratory term (atlas laboratory) | 1 (95 % 0.9832–1.0084) | the one scalar by which a laboratory's protocol shifts the maintenance error it reports; every laboratory has its own, measured once |
| Person-to-person width, methylated side | 0.04 (in ln) | how much one person's reading differs from another's for the same cell type |
| Person-to-person width, unmethylated side | 0.08028 (in ln D) | the same, for the unmethylated side |
| Pooled κ | 0.806 | used only for a cell type with no reading of its own, and then flagged |

Everything in Sections 2–4 is **derived** from the four inputs in the first table.

---

## 2. The nine equations of state


### The nine at a glance

| | Equation of state | Value | What it gives you | Used by |
|---|---|---|---|---|
| 1 | **The coin** | M = 20.9405 | Count any push in the cell in one currency. | 18 instruments |
| 2 | **The floor** | 8.047e-10 | Know the left end of every gauge before you read anything. | 15 instruments |
| 3 | **The hold** | ε = 0.04454 (95.55 %) | Know what a maintained CpG must read, in any cell, from physics: 95.55 % methylated. | 58 instruments |
| 4 | **The price of fidelity** | 3.066 k_BT; φ = 0.1464 | Put an energy and an efficiency on keeping the record: 3.066 k_BT (7.91 kJ/mol) per mark, 14.6 % of each coin. | 23 instruments |
| 5 | **The neighborhood** | l* = 1/e = 0.3679 | Give every CpG its own expected level from its own neighborhood, and draw the boundary of loose (partially methylated) domains at a constant, 1/e, instead of a segmentation threshold someone chose. | 49 instruments |
| 6 | **The unmethylated side** | ln D = 4.066 (1 in 59) | Know why CpG islands stay clear and how often a stray mark should appear on them: the expected level of every unmethylated CpG, from the same coin, so a gain of methylation is read against physics and not against a control group. | 52 instruments |
| 7 | **The ceiling** | ε = 1/2 | Know the right end of every gauge: how far a cell can go toward more writing. | 23 instruments |
| 8 | **The person** | 1/6 of the person width | Follow one person over time, or compare one organ with the same person's other cells, with a narrower band: the person's own share cancels, so a real change is seen sooner. | 3 instruments |
| 9 | **The restore balance** | Q = 0.3489 | Read a cell's record the way an operator reads a grid: one number between ⅓ (every loss restored) and ⅔ (a coin flip) that says where the restore loop stands, the same balance at every scale of the law. | 14 instruments |

*Terms used here are defined in the glossary on the main README.*

### 1. The coin — M
$$M = \frac{\Delta G_{ATP}}{N_A\,k_B\,T} = 20.9405$$
**What it is.** One ATP's free energy counted in thermal kicks (units of k_BT) at body temperature.
**What it does.** It is the single number that sets every value below. All of the cell's law is written in units of this coin.
**Tag.** DERIVED (from two measured inputs and two exact constants). Sensitivity: across the measured ΔG_ATP band the reference steady-state maintenance error moves from 0.045 to 0.039.

**What it lets you do.** Count any push in the cell in one currency. Every energy in IAMCell (a hold, a selection step, a laboratory's shift) is divided by M to say how many ATP coins it is worth, so energies from different processes and different cell types can be compared directly.

**How it works, step by step.** Take the free energy of one ATP in the cell, ΔG_ATP = 54 kJ/mol, and the cell's temperature, 310.15 K. One thermal kick at that temperature is worth N_A k_B T = 2578.7 J/mol. Divide: 54000 / 2578.7 = 20.9405. One ATP is about 21 thermal kicks. Nothing biological has been fitted: two exact SI constants and two measured physical inputs.

**Where it sits in IAMCell** (18 instruments, found from the code through the law pieces M, COINS_OF_PUSH, ODDS_OF_PUSH, DG_ATP_BAND, DE_DC): *Fidelity Suite:* Read depth, Split-half reproducibility, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Push lost per e-fold of domain looseness, PMD fraction, Stray writing rate at unmethylated CpGs, Active demethylation share, Stray-traffic power, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Law Sphere readings per tissue family, Region families; *Reference Scale:* Gauge uncertainty from the ATP band.

### 2. The floor — the best fidelity one coin can buy
$$\varepsilon_{floor} = \frac{1}{1 + e^{M}} = 8.0471e-10$$
**What it is.** The smallest error a record held by one coin's energy barrier can have against thermal kicks (Boltzmann odds e^(−M)).
**What it does.** It is the left end of the scale. Below it a cell can no longer hold its identity, so nothing reads there. On the restore balance (equation 9) the floor sits at (1 + ε_floor)/3 = 0.3333333336, a hair above ⅓.
**Tag.** DERIVED.

**What it lets you do.** Know the left end of every gauge before you read anything. A reading cannot fall below the floor; a cell whose record approached it could no longer keep its identity, so the floor marks where reading stops.

**How it works, step by step.** One coin can make a mark e^M = 1.243e+09 times more likely to stay than to go. The best error one coin can buy is therefore 1/(1 + e^M) = 8.047e-10. On the maintenance gauge the floor sits at 8.047e-10 / 0.04454 = 1.81e-08 of the reference point: in practice, zero.

**Where it sits in IAMCell** (15 instruments, found from the code through the law pieces FLOOR): *Fidelity Suite:* Read depth, Split-half reproducibility, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Distance to maximum entropy, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Law Sphere readings per tissue family, Region families, Report safeguards: claim scan, scope, red flags; *Reference Scale:* Gauge uncertainty from the ATP band.

### 3. The hold — restores per loss, and the steady-state maintenance error
The work of one restore is one methyl transfer, one SAM, which costs two ATP coins:
$$W = 2M = 41.8811$$
A push of size W restores a lost mark this many times for every time it fails (the slow-write rule: undriven over driven first-passage time):
$$\frac{g}{f} = \frac{W/2}{1 - (1 - e^{-W})/W} = 21.4528$$
So a maintained methylated CpG carries the steady-state maintenance error
$$\varepsilon_{law} = \frac{1}{1 + g/f} = 0.0445379\quad\Rightarrow\quad \text{level} = 1-\varepsilon_{law} = 95.55\,\%$$
**What it is.** The reference point of the scale: the level a maintained site must hold, predicted from physics, not read from control samples.
**What it does.** It is the "1" of every maintenance reading. A sample's maintenance error rate is read as its measured error over this one (through its laboratory term): 1 = as the law predicts; above 1 = more writing toward the ceiling; below 1 = less writing toward the floor.
**Tag.** DERIVED.

**What it lets you do.** Know what a maintained CpG must read, in any cell, from physics: 95.55 % methylated. This is the reference point (the 1 on every maintenance gauge), and the operating range around it, so one sample is read against the law and not against other people.

**How it works, step by step.** A restore uses one SAM, made from two ATP, so the push is W = 2M = 41.88 coins' worth of kicks. A push of size x restores a lost mark (x/2) / (1 − (1 − e^(−x))/x) times for every time it fails (the slow-write rule): at x = 41.88 that is 20.941 / 0.97612 = 21.45. The steady-state maintenance error is the share of failures, 1/(1 + 21.45) = 0.04454, so the level is 95.55 %. A sample's maintenance reading is its observed error over this, after its laboratory's one measured term (1 for the atlas laboratory). Its operating range is 2√(SE² + W_p²) in ln, with W_p = 0.04 the measured person-to-person width: before counting error, 0.923 to 1.083.

**Where it sits in IAMCell** (58 instruments, found from the code through the law pieces G_OVER_F, EPS_LAW, W, EPS_LAB, A_CONTROL_FREE, ATLAS_TERM_LAW, N_HELD, OPERATING_HALFWIDTH, SD_PERSON_LN_HELD, KAPPA_POOLED): *Fidelity Suite:* Read depth, Split-half reproducibility, Laboratory term, Reference integrity and provenance, Maintenance error rate at methylated CpGs, Maintenance error rate, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, Hold alarm, Run lengths of consecutive losses, PMD fraction, Stray writing rate at unmethylated CpGs, Writer selectivity, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Restore balance of the unmethylated record, Distance to maximum entropy, Island and PMD regions, Regions changed on the information sphere, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Law Sphere readings per tissue family, Differentially methylated blocks, Differentially methylated places, Per-CpG detection limit at sequencing depth, Region families, Windows of changed co-methylation and run lengths, Within-person change between two samples, Direction of departure, Counter transfer, Normalized methylation entropy at identity CpGs, Array-transfer projection of the law, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags; *Atlas:* Methylation state per CpG, Constitutively methylated background; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated, Each cell against the person's own other cells, Shared offset of all cells of one sample; *Reference Scale:* Gauge uncertainty from the ATP band.

### 4. The price of fidelity — the energy that holds a mark, and the share of each coin
$$E_{hold} = \ln(g/f) = 3.06585\,k_BT \;=\; 7.91\ \text{kJ/mol}$$
$$\varphi = \frac{E_{hold}}{M} = 0.1464\qquad(\text{compact form }\ln M / M = 0.1453)$$
**What it is.** The energy that keeps each methylated mark in place, and the share of each ATP coin that ends up as that hold. The rest of the coin, 85.4 %, is dissipated as heat: that is the running cost of keeping the record.
**What it does.** E_hold is the hold at the reference point; φ is the cell's maintenance efficiency. A paid pump can keep at most a third of what it pays (PUMP_CEILING = 1/3), and the cell keeps 0.146, well inside that bound.
**Measured.** φ = 0.1473 ± 0.0057 measured against 0.1464 predicted: inside two standard errors.
**Tag.** DERIVED.

**What it lets you do.** Put an energy and an efficiency on keeping the record: 3.066 k_BT (7.91 kJ/mol) per mark, 14.6 % of each coin. Methylation becomes a cost that can be set against the cell's energy budget (ATP state, methyl-donor supply), and a measured efficiency (the Law Sphere's φ) can be compared with the law's.

**How it works, step by step.** The energy that holds a mark is the log of its odds: ln 21.45 = 3.066 k_BT. As a share of the coin: 3.066 / 20.941 = 0.1464. The rest, 85.4 %, is dissipated as heat: the running cost of a record that is continuously paid. A paid pump can keep at most a third of what it pays, and 0.146 sits inside that bound. Measured: 0.1473 ± 0.0057.

**Where it sits in IAMCell** (23 instruments, found from the code through the law pieces E_HOLD, PHI, PHI_OF_ODDS, E_OF_EPS, PUMP_CEILING): *Fidelity Suite:* Read depth, Split-half reproducibility, Laboratory term, Maintenance error rate, Retention energy per methylated CpG, Thermodynamic efficiency of the methylation hold, ATP cost per restore, PMD fraction, Retention energy per CpG, Stray writing rate at unmethylated CpGs, Writer selectivity, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Law Sphere readings per tissue family, Region families; *Atlas:* Reference methylation level per CpG; *Reference Scale:* Gauge uncertainty from the ATP band.

### 5. The neighborhood — where the hold turns over
A site's hold depends on how loose its surrounding domain is (x, the domain's looseness) and on how loose the cell is overall (L, its loose share):
$$E(x, L) = E_{hold} - Q_{cell}\,(1-L)\,\ln\frac{x}{l^*},\qquad \varepsilon(x, L) = \frac{1}{1+e^{E(x,L)}},\qquad l^* = \frac{1}{e} = 0.36788$$
**What it is.** l* = 1/e is the stationary point of the looseness term x ln x (its slope vanishes there): the looseness at which a site holds exactly E_hold. Looser domains hold less; a looser cell feels it less.
**What it does.** It gives every site its own expected level from its own neighborhood. The field draws partially methylated domains by segmentation with chosen cut-offs; here the boundary is a constant of the law.
**Measured.** The domain amount, 2φ = 0.2928, met blind on unread libraries (0.291, range 0.257–0.310); the cell's own amount over Q_cell (1 − L) read 0.970 (0.923–1.000) blind, inside its bar 0.95–1.05.
**Tag.** DERIVED.

**What it lets you do.** Give every CpG its own expected level from its own neighborhood, and draw the boundary of loose (partially methylated) domains at a constant, 1/e, instead of a segmentation threshold someone chose.

**How it works, step by step.** A site's hold is E(x, L) = E_hold − Q_cell (1 − L) ln(x / l*), with x its domain's looseness and L the cell's loose share. At x = l* = 1/e = 0.3679, the log is zero and the site holds exactly E_hold. Worked example, a looser domain x = 0.6 in a cell with L = 0: ln(0.6 / 0.3679) = 0.489; E = 3.066 − 0.3489 × 0.489 = 2.895 k_BT; steady-state maintenance error 1/(1 + e^2.895) = 0.0524, level 94.8 %. The same site in a cell with L = 0.5 feels half the pull: E = {NB_E5:.3f}, error {NB_EPS5:.4f}.

**Where it sits in IAMCell** (49 instruments, found from the code through the law pieces L_STAR, E_DOMAIN, EPS_DOMAIN, LSTAR_OF_E0, DRIVE_COEF, DRIVE_SLOPE, DEDW_2M): *Fidelity Suite:* Read depth, Reference integrity and provenance, Maintenance error rate at methylated CpGs, Maintenance error rate, Thermodynamic efficiency of the methylation hold, Push lost per e-fold of domain looseness, Run lengths of consecutive losses, PMD fraction, Retention energy per CpG, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Distance to maximum entropy, Island and PMD regions, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Overdispersion of maintenance error between regions, Differentially methylated blocks, Per-CpG detection limit at sequencing depth, Region families, Windows of changed co-methylation and run lengths, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags, Distance between methylation states; *Atlas:* Reference methylation level per CpG, Laboratory-term calibration of the held-CpG methylation level, PMDs and HMDs, Unknown cell type column, Per-cell reference, Atlas dictionary, Law fingerprint per library; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Methylation-level deconvolution with physics-based reference channels, Anomalous read detection, then tissue of origin, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Stacked per-cell signal across marker CpGs, Unknown cell type, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated; *Reference Scale:* Gauge uncertainty from the ATP band.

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
At CpGs the cell keeps unmethylated, the writer makes one selection step whose strength comes from the same coin. At the turning point l* it is
$$\ln D(l^*) = E_{hold} + 1 = 4.06585\qquad(D = 58.31)$$
(the + 1 is the gradient of the looseness term, d(x ln x)/dx = 1, at a fully loose domain). At a site's own neighborhood:
$$\ln D(x, L) = \ln D(l^*) + \kappa\,Q_{cell}\,(1-L)\,\big(1 - \ln(x/l^*)\big),\qquad \text{stray mark rate} = \frac{1}{1 + D}$$
**What it is.** How strongly an unmethylated site is kept clear: the odds against a stray mark appearing. At l*, a stray mark appears at about 1 call in 59 reads.
**What it does.** It is the reference point of every de novo (writing) reading: islands stay clear because of it, and a sample's stray marks are read against it.
**Tag.** DERIVED (κ, the cell's coupling, is measured per cell type).

**What it lets you do.** Know why CpG islands stay clear and how often a stray mark should appear on them: the expected level of every unmethylated CpG, from the same coin, so a gain of methylation is read against physics and not against a control group.

**How it works, step by step.** At sites the cell keeps clear, the de novo writer makes one selection step against marking. Its strength at the reference looseness is ln D = E_hold + 1 = 4.066, so D = 58.3, and the stray level is 1/(1 + D) = 0.0169: about 1 call in 59. Away from l* the selection strengthens or weakens with the neighborhood (pooled κ = 0.806): at x = 0.6, L = 0 the stray level is {STRAY_06:.4f}; at x = 0.2 it is {STRAY_02:.4f}. A sample's de novo reading is its observed stray level over this.

**Where it sits in IAMCell** (52 instruments, found from the code through the law pieces LND_LEVEL, LND_LAW, LND_SHIFT, LND_DOMAIN, LND_AT_LSTAR, STRAY_DOMAIN, NB_BARE, Q_BARE, SD_PERSON_LND_BARE): *Fidelity Suite:* Laboratory term, Reference integrity and provenance, Thermodynamic efficiency of the methylation hold, Run lengths of consecutive losses, PMD fraction, Stray writing rate at unmethylated CpGs, Writer selectivity, De novo methylation deviation score, Response of the unmethylated side to domain looseness, Active demethylation share, Stray-traffic power, Stray hypermethylation at never-marked CpG islands, Restore balance of the unmethylated record, Distance to maximum entropy, Angle to the law's predicted state, and its alarm over the counting floor, State fidelity to the law, Overlap with the law's predicted state, Differentially methylated places, Per-CpG detection limit at sequencing depth, Windows of changed co-methylation and run lengths, Within-person change between two samples, Plasma all-bare-site background, Array-transfer projection of the law, Derived physics in the array readings, Report safeguards: claim scan, scope, red flags, Distance between methylation states; *Atlas:* Methylation state per CpG, Reference methylation level per CpG, Laboratory-term calibration of the held-CpG methylation level, PMDs and HMDs, Unknown cell type column, Per-cell reference, Atlas dictionary, Law fingerprint per library; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Methylation-level deconvolution with physics-based reference channels, Anomalous read detection, then tissue of origin, Per-cell maintenance methylation fidelity in a mixture, Per-cell de novo methylation rate in a mixture, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, Unknown cell type, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Each cell against the person's own other cells, Shared offset of all cells of one sample.

### 7. The ceiling — the full surface
$$\varepsilon_{ceiling} = \tfrac12$$
**What it is.** Every identity site at a coin flip: the cell's record written as fully as it can be. On the restore balance it is ⅔.
**What it does.** It is the right end of the scale. Right of the reference point means **more** writing, filling toward the full surface; cancer sits there and has not lost its identity. Beyond the ceiling is system collapse.
**Tag.** DERIVED.

**What it lets you do.** Know the right end of every gauge: how far a cell can go toward more writing. A reading's distance to the ceiling says how much of its identity surface is still held; cancer sits right of 1 and keeps its identity.

**How it works, step by step.** At the ceiling every identity site sits at a coin flip, error 1/2: the full surface written. On the maintenance gauge it sits at 0.5 / 0.04454 = 11.2 times the reference error (before the laboratory term). The gauge therefore runs floor (1.8e-08) – reference point (1) – ceiling (11.2), every mark computed, none set from samples.

**Where it sits in IAMCell** (23 instruments, found from the code through the law pieces CEILING_EPS, BALANCE_AT_COIN_FLIP): *Fidelity Suite:* Reference integrity and provenance, Run lengths of consecutive losses, PMD fraction, Response of the unmethylated side to domain looseness, Normalized methylation entropy at cell-identity CpGs, Distance to maximum entropy, Differentially methylated blocks, Differentially methylated places, Per-CpG detection limit at sequencing depth, Windows of changed co-methylation and run lengths, Report safeguards: claim scan, scope, red flags; *Deconvolution Suite:* Cell-type detection call with false-discovery control, Lineage-level fraction, Cell-type-specific matched filter, Deconvolution goodness of fit, Platform calibration line, Sporadic de novo errors versus coordinated methylation blocks on one read, Stacked per-cell signal across marker CpGs, cfDNA fragment size profile, Nucleosome footprint at open chromatin, Nucleosome positioning sharpness by domain, Fragmentomics versus methylation discordance per cell, Unmethylated runs where every cell type is methylated.

### 8. The person — one sixth, from the double helix
A CpG is a pair of sites, one on each strand, so the record at one CpG has three states: no tag (0), one tag (½), two tags (1). Their variance is
$$\tfrac13\big(0 + \tfrac14 + 1\big) - \big(\tfrac12\big)^2 = \tfrac16,\qquad\text{and}\qquad \tfrac12\times\tfrac13 = \tfrac16$$
(half a settled record times the third a paid pump keeps).
**What it is.** The share of person-to-person variance that a person carries across all their cell types: their own genome, carried on the dyad. It carries no energy.
**What it does.** When a person is compared with themself (one organ against their own other cells, or two samples a year apart), the sixth cancels and the comparison narrows:
$$\text{half-width within a person} = 2\sqrt{SE^2 + \tfrac56 W_p^2 (1 + 1/K)}$$
A single reading against 1 keeps the full person width.
**Tag.** DERIVED.

**What it lets you do.** Follow one person over time, or compare one organ with the same person's other cells, with a narrower band: the person's own share cancels, so a real change is seen sooner.

**How it works, step by step.** A CpG pair on the double helix carries no mark, one or two: 0, ½, 1. Spread evenly over those three states the variance is 1/6 = ½ × ⅓ (half a settled record times the pump's third). That sixth of the person-to-person variance travels with the person across all their cells. Within one person it cancels: with metering error 0.011 and K = 4 other cells, the half-width falls from 0.092 to 0.085. A single reading against 1 still carries the full width, because across people the whole width applies.

**Where it sits in IAMCell** (3 instruments, found from the code through the law pieces PERSON_SHARE, WITHIN_PERSON_HALFWIDTH, SHARED_OFFSET_HALFWIDTH): *Deconvolution Suite:* Each cell against the person's own other cells, Shared offset of all cells of one sample; *Fidelity Suite:* Within-person change between two samples.

### 9. The restore balance
$$Q_{cell} = \frac{1 + \text{lost}/\text{held}}{3} = \frac{1 + 1/(g/f)}{3} = 0.348871$$
**What it is.** Each restore read as a balance between what is held and what is lost. It sits at ⅓ when nothing is lost (the floor's end) and at ⅔ at a coin flip (the ceiling's end); the maintained cell sits at 0.3489.
**What it does.** It is the bridge between the hold and the neighborhood: it sets how strongly domain looseness weakens the hold (equation 5), how strongly it shifts the unmethylated side (equation 6), and how many coins per restore a looser domain loses (the drive coefficient, 0.7152).
**Tag.** DERIVED given the IAM identification.

**What it lets you do.** Read a cell's record the way an operator reads a grid: one number between ⅓ (every loss restored) and ⅔ (a coin flip) that says where the restore loop stands, the same balance at every scale of the law.

**How it works, step by step.** Q = (1 + lost/held)/3 per restore. At the reference point lost/held = 1/21.45, so Q = (1 + 0.0466)/3 = 0.3489. At the floor it is ⅓ to nine decimals; at the coin flip it is ⅔. Q_cell also sets how strongly a site feels its neighborhood (equation 5). The Law Sphere places the sample's own Q against 0.3489.

**Where it sits in IAMCell** (14 instruments, found from the code through the law pieces Q_CELL, BALANCE_AT_FLOOR, N_TYPICAL): *Fidelity Suite:* Read depth, Maintenance error rate, Push lost per e-fold of domain looseness, PMD fraction, Retention energy per CpG, Active demethylation share, Stray-traffic power, Restore balance of the unmethylated record, Angle to the reference atlas; angle between law and atlas, Held-versus-lost methylation balance, Region families, Counter transfer; *Atlas:* Reference methylation level per CpG; *Reference Scale:* Gauge uncertainty from the ATP band.

---

## 3. The nine values at a glance

| # | Quantity | Formula | Value | Belongs to |
|---|---|---|---|---|
| 1 | M | ΔG_ATP / (N_A k_B T) | 20.9405 | the coin |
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

## 4. Every derived constant in the law module

| Name | Formula | Value | What it determines |
|---|---|---|---|
| M | `DG_ATP / (N_A * K_B * T_CELL)` | 20.9405 | one ATP's drive in thermal kicks at the cell's temperature |
| FLOOR | `1 / (1 + exp(M))` | 8.04713e-10 | the least error one coin can buy against thermal kicks: a record held by the landscape alone |
| W | `2 * M` | 41.8811 | the work per restore: one methyl transfer, one SAM, two ATP coins (adenylate kinase at equilibrium) |
| G_OVER_F | `(W / 2) / (1 - (1 - exp(-W)) / W)` | 21.4528 | restore-to-loss odds of a driven passage: undriven over driven first-passage time (the slow-write rule) |
| EPS_LAW | `1 / (1 + G_OVER_F)` | 0.0445379 | the law's steady-state maintenance error per site before active demethylation (TET) |
| E_HOLD | `log(G_OVER_F)` | 3.06585 | energy held per mark, the maintained hold (the reference point) |
| PHI | `E_HOLD / M` | 0.146408 | the share of each coin delivered as hold |
| PHI_COMPACT | `log(M) / M` | 0.145254 | the strong-push compact form of PHI, within 1 %; printed beside PHI, never instead |
| Q_CELL | `(1 + 1 / G_OVER_F) / 3` | 0.348871 | the restore balance for one restore, (1 + lost/held)/3 |
| N_TYPICAL | `2 * PHI` | 0.292815 | the domain law's amount at the typical cell: one coin restores both strands of a CpG pair (F499, measured) times PHI |
| BALANCE_AT_FLOOR | `(1 + FLOOR) / 3` | 0.333333 | the floor in balance units (Q - 1/3 = e^(-E/kT)/3) |
| BALANCE_AT_COIN_FLIP | `2 / 3` | 0.666667 | a sudden write: one restore per loss, the coin flip |
| PUMP_CEILING | `1 / 3` | 0.333333 | a paid pump keeps at most 1/3 of what it pays |
| PERSON_SHARE | `PUMP_CEILING / 2` | 0.166667 | the share of the person-to-person variance that a person carries across all their cell types (the dyad: half a settled record times the pump's third; F699) |
| CEILING_EPS | `1 / 2` | 0.5 | the full surface: every identity site at a coin flip |
| DEDW_2M | `1 / W - ((1 - exp(-W) - W * exp(-W)) / W ** 2) / (1 - (1 - exp(-W)) / W)` | 0.0232931 | how much held energy one more kick of drive buys at the maintained hold (slope of the slow-write rule) |
| DE_DC | `M * DEDW_2M` | 0.487769 | held energy per coin of drive at the maintained hold (0.488 kT per coin) |
| DRIVE_COEF | `Q_CELL / DE_DC` | 0.715238 | link 2, coins per restore lost per e-fold of domain looseness, per unit of (1 - L); a sample's slope is -DRIVE_COEF (1 - L) |
| L_STAR | `exp(-1)` | 0.367879 | the domain law's intercept, the stationary point of the looseness term n kT l ln l (E_hold = E_law - n ln(e l_dom)) |
| LND_LEVEL | `log(G_OVER_F) + 1` | 4.06585 | the bare level at l* = 1/e less the sample's own bare amount, ln D(l*) - n_b; E_law from M plus the looseness term's gradient d(l ln l)/dl = 1 at a fully loose domain |

## 5. The law functions the instruments call

Each instrument reads one piece of the law at the sample's own quantities (its own looseness, its own loose share, its own cells). These are the pieces.

| Function | Formula | What it gives |
|---|---|---|
| A_CONTROL_FREE(RATE, EPS) | `RATE / (ATLAS_TERM_LAW * EPS)` |  |
| BALANCE_OF_EPS(EPS) | `(1 + EPS / (1 - EPS)) / 3` |  |
| COINS_OF_PUSH(X) | `X / M` |  |
| DRIVE_SLOPE(L) | `-DRIVE_COEF * (1 - L)` |  |
| EPS_DOMAIN(X, LS) | `1 / (1 + exp(E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)))` |  |
| EPS_LAB(EPS) | `ATLAS_TERM_LAW * EPS` |  |
| E_DOMAIN(X, LS) | `E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)` |  |
| E_OF_EPS(EPS) | `log((1 - EPS) / EPS)` |  |
| GAUGE_HIGH_HELD(T, EPS) | `CEILING_EPS / (T * EPS)` |  |
| GAUGE_HIGH_ODDS(D) | `D * CEILING_EPS / (1 - CEILING_EPS)` |  |
| GAUGE_HIGH_RATE(Q) | `CEILING_EPS / Q` |  |
| GAUGE_LOW_HELD(T, EPS) | `FLOOR / (T * EPS)` |  |
| GAUGE_LOW_ODDS(D) | `D * FLOOR / (1 - FLOOR)` |  |
| GAUGE_LOW_RATE(Q) | `FLOOR / Q` |  |
| KAPPA_OF(E, T) | `(1 - E) + T` |  |
| LND_AT_LSTAR(A, NB) | `A - NB * log(L_STAR)` |  |
| LND_DOMAIN(X, L, KAPPA) | `LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))` |  |
| LND_LAW(NB, L, LREF) | `LND_LEVEL + NB + log((1 - LREF) / (1 - L))` |  |
| LND_SHIFT(L, LREF) | `log((1 - LREF) / (1 - L))` |  |
| LSTAR_OF_E0(E0, LS) | `exp((E0 - E_HOLD) / (Q_CELL * (1 - LS)))` |  |
| NB_BARE(KAPPA, L) | `KAPPA * Q_CELL * (1 - L)` |  |
| N_HELD(L) | `Q_CELL * (1 - L)` |  |
| ODDS_OF_PUSH(X) | `(X / 2) / (1 - (1 - exp(-X)) / X)` |  |
| OPERATING_HALFWIDTH(SE, W) | `2 * exp(0.5 * log(SE ** 2 + W ** 2))` |  |
| PER_CALL_LOSS(EPS) | `EPS` |  |
| PHI_OF_ODDS(ODDS) | `log(ODDS) / M` |  |
| Q_BARE(NB) | `(1 + exp(-LND_LEVEL - NB)) / 3` |  |
| SHARED_OFFSET_HALFWIDTH(SE, W, K) | `2 * exp(0.5 * log(SE ** 2 + PERSON_SHARE * W ** 2 + (1 - PERSON_SHARE) * W ** 2 / K))` |  |
| STRAY_DOMAIN(X, L, KAPPA) | `1 / (1 + exp(LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))))` |  |
| WITHIN_PERSON_HALFWIDTH(SE, W, K) | `2 * exp(0.5 * log(SE ** 2 + (1 - PERSON_SHARE) * W ** 2 * (1 + 1 / K)))` |  |

## 6. Where the equations meet measurement

| Prediction | Predicted | Measured | Status |
|---|---|---|---|
| Share of each coin held, φ | 0.1464 | 0.1473 ± 0.0057 | inside 2 SE |
| Domain amount at the typical cell, 2φ | 0.2928 | 0.291 (0.257–0.310), blind | inside |
| A cell's amount over Q_cell (1 − L) | 1 | 0.970 (0.923–1.000), blind | inside the bar 0.95–1.05 |
| The maintenance error rate at the reference point, planted copies | 1 | 1.0003 ± 0.0041 (10 seeds) | the instrument reads the law it was built on |

Still to come: commissioning on data the work has never seen (the FDA-led EpiQC cell lines across six laboratories; NIST's 0–100 % methylated reference series), which tests the instrument and the laboratory term on materials the field itself built.

## 7. What is measured, and why it cannot be derived

- **ΔG_ATP and T** are properties of the living cell, measured in tissue; the law takes them as the coin's size and the bath's temperature.
- **The laboratory term** belongs to a laboratory's protocol, not to the cell; every laboratory measures its own, once.
- **The person-to-person widths** are how much people differ; the law gives the reference point, not how far apart individuals sit around it.
- **The cell's layout** (which CpGs each cell type keeps, and how loose each domain is) is measured on purified cells in the atlas: the law gives what each kept site should read, the atlas gives where the sites are.
## 8. How these equations of state meet Einstein's

Jacobson showed in 1995 that Einstein's field equations follow from one thermodynamic statement, the first law δQ = T dS, applied at every local horizon, with the horizon's entropy proportional to its area: η = 1/(4ℓ_P²) nats per unit area, the Bekenstein-Hawking value. In his words, the Einstein equation is "an equation of state" (*Phys. Rev. Lett.* 75, 1260). **ESTABLISHED.** Cai and Kim applied the same first law to the apparent horizon of an expanding universe and obtained the Friedmann equations (*JHEP* 0502:050, 2005). **ESTABLISHED.** Eling, Guedens and Jacobson extended it to the non-equilibrium balance dS = δQ/T + d_iS, where d_iS is entropy produced inside (*Phys. Rev. Lett.* 96, 121301, 2006). **ESTABLISHED.**

IAM's Law makes the same first-law statement for every surface that holds a record, and the methylome's equations of state are that statement at the chromatin.

### The same first law at three surfaces

| | Spacetime (Jacobson) | The cosmic horizon (IAM) | The chromatin (IAM) |
|---|---|---|---|
| Surface | every local horizon | the apparent horizon | the DNA's surface, where the tags sit |
| Temperature | Unruh, set by acceleration | Gibbons-Hawking, T_GH = ħH/2πk_B = 2.6459×10⁻³⁰ K today | the cell's own, 310.15 K |
| Entropy per unit of surface | 1/(4ℓ_P²) nats per area | the same; one bit is 4 ln2 ℓ_P² = 7.2428×10⁻⁷⁰ m² | one bit per CpG site (marked or not) |
| The first law | δQ = T dS, at equilibrium | −dE = T_GH d(S_geo + S_info) | each restore pays at least k_BT ln 2 at 310.15 K, from a coin of M = 20.9405 thermal units per ATP |
| What it yields | Einstein's equations | Friedmann's equations, unchanged, plus the record's entry | the hold 3.066 k_BT, the maintenance error 0.04454, 21.45 restores per loss |
| The produced share | d_iS (Eling, Guedens and Jacobson) | d_iS = −dS_info, the records written | 85.4 % of each coin leaves as heat; 14.6 % holds the mark |
| Full | — | the Hubble sphere is a saturated Bekenstein region (GM/Rc² = 1/2) | the ceiling: every identity site at a coin flip |

### Where they overlap exactly

1. **One bit at a horizon is one Planck tile.** Put heat k_BT ln 2 into any horizon at its own temperature, and its area grows by exactly 4 ln2 ℓ_P², whatever its surface gravity. Landauer's floor, which is a bound on a warm surface, becomes an equality at a horizon. This is Jacobson's η read in bits. **DERIVED** (from Bekenstein 1973 and Hawking 1975, ESTABLISHED).
2. **The cosmic coupling comes from Einstein's equations.** Einstein's equations give the Tolman-Komar mass, and Smarr's relation (Euler's theorem for a horizon's mass) books half of the enclosed rest energy at the horizon's temperature. Priced at T_GH, that half is the record's entry per e-fold if and only if β_m = Ω_m/2 = 0.15765, which gives matter's expansion rate 67.16 √(1 + β_m) = 72.26 against light's 67.16. **DERIVED** top-down from general relativity; one identification remains: that rest mass is the writing capacity.
3. **The record keeps two of three.** When a record is written, a three-part state is kept as two (scale and balance), and the phase, which is time, is dropped. A volume's worth of state is held as a surface. This is the same 3D-to-2D form the area law expresses for horizons. **DERIVED** (the identity); **IAM IDENTIFICATION** (that each surface writes this way).

### What IAM's Law adds

- **It keeps the area law exact.** A large literature modifies Friedmann's equations by changing the horizon's entropy law (Barrow, Tsallis and Kaniadakis entropies). IAM keeps S = A/4ℓ_P² as it stands and adds a count of the records written, in the slot Eling, Guedens and Jacobson identified for entropy produced inside. The background Friedmann equation is unchanged; the record enters matter's sector. **IAM IDENTIFICATION** (the record term; the sector rule is a symmetry argument).
- **It names the surface and its temperature for every record.** Jacobson's surfaces are horizons. IAM's Law applies the same first law wherever a record is held: at a horizon, where Landauer's price is an equality, and on warm matter, where it is a floor paid in full, held and spent.
- **It separates who writes.** Matter carries proper time and writes. Light, on the light cone, writes nothing in flight. **Established physics + IAM IDENTIFICATION.**
- **It keeps two entries.** A tag restored on chromatin is written first at 310 K; its entry on the cosmic horizon is booked at T_GH, a temperature about 1.17×10³² times colder. **IAM IDENTIFICATION.**

### What is open

The rate at which local writing reaches the cosmic ledger (no counted writer yet supplies it), the record constraint behind the history E(a) = e^(1−1/a) (a premise), and a covariant action. The cell's equations of state do not depend on any of these: they use only the first law at the cell's own surface, with ATP and temperature.


*Generated from the law module (fingerprint 381d25005962c04f) by eos_doc.py; the prose from IAM-Web table eos_text.*

---

## Methods and data credited

Landauer R. (1961) IBM J. Res. Dev. 5:183; the free energy of ATP hydrolysis in cells (measured band 53.5-61.7 kJ/mol; sources in the record); JCGM 100:2008 (GUM) for the uncertainty and the k = 2 ranges; the SI defining constants (2019).

