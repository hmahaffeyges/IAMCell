# IAMCell Reference Scale

**IAMCell Reference Scale: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature**

*Record:* DOI reserved; the record is published when the release is complete.

**The equations of state of the methylome.** DNA methylation is not a static record. It is a continuously paid operation, governed by the laws of thermodynamics and by a candidate law of physics, IAM's Law: every mark the cell keeps is restored against loss at the cell's own temperature, paid for in ATP, and the price of keeping it is set in bits and k_BT. From the free energy of one ATP and that temperature, the law gives the equations of state of this paid record: the level a maintained site must hold, the energy that holds it, where loose domains begin, how strongly unmethylated sites are kept clear, and the floor and ceiling between which a cell's record can run. These equations are the basis of a physical metrology of the methylome. Every equation is given with its full derivation, for anyone to review.

A small software package that anyone can use on its own: the scale's fixed points and the law's equations, with the checks that recompute them. In metrology terms it is a **gauge**: a lower bound, a reference point and an upper bound computed from defining constants (k_B, N_A), the cell's temperature (310.15 K) and the free energy of one ATP hydrolysis (a measured input, stated with its in-cell band). Nothing in it is fitted to biology.

**What it computes.** Every irreversible write of a methyl record costs at least k_BT ln 2 per bit (Landauer); IAM's Law names where it is paid, on chromatin at the cell's temperature. From one ATP, M = ΔG_ATP/(N_A k_B T) = 20.94 thermal kicks, the package derives:
- the **lower bound** 1/(1 + e^M), the least error one ATP can buy;
- the **reference steady-state maintenance error** ε = 0.04454 per methylated CpG: maintenance read as a continuously paid restore cycle (two ATP equivalents per methyl transfer, one SAM), about 21.45 restores for each loss. This is the thermodynamics of computation applied to a living record: a kept bit is paid for, irreversibly, at the cell's own temperature, and the steady-state maintenance error is the price of keeping it, in bits and k_BT;
- the **energy that holds** a methylated CpG, 3.066 k_BT, and the share of each ATP it keeps, φ = 0.1464 (measured 0.147); a paid pump keeps at most a third of what it pays;
- the **writer's selection** at unmethylated CpGs, 1/(1 + D), with ln D from M;
- the **domain law**: how the steady-state maintenance error grows with chromatin looseness, with the PMD boundary at l* = 1/e;
- the **upper bound**: every identity CpG at equal odds, the full surface;
- the **operating range** around the reference point, from the sample's metering error and the measured person-to-person width (k = 2, GUM), with the person's derived share of that width, 1/6, for comparisons within one person.

**Contents.** The law module (inputs, derived constants and law functions, generated from one record and fingerprinted), the equations script that evaluates every equation and checks it against the derivation, the derivation itself, and the per-unit system for expressing any reading on the scale. The few quantities that are measured by their role (each laboratory's calibration term, the person-to-person width) are stated as such, with why the law cannot give them.

**What is new.** Methylation studies compare samples with controls, so the answer moves with the choice of controls and there is no zero and no scale. This package supplies the scale: one sample, one reading, its distance from the reference point and from the bounds, with its uncertainty.

![The hardware test](../5_Explanatory_Supplement/figures/iam_ill_hardwaretest.png)

<sub>**The hardware test:** the error rate IAM's Law sets at each supply voltage, floor to ceiling.</sub>

![Datasheet: the human methylome](../5_Explanatory_Supplement/figures/iam_ill_datasheet.png)

<sub>**Datasheet: the human methylome,** every value computed from the equations of state in this folder.</sub>

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at equal odds); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **The uncertainty of a result** | p-values and false discovery rates for group differences | an expanded uncertainty (k = 2) on each reading, as in measurement science, traceable to the SI's defining constants through k_B and N_A | a result that can be stated, reproduced and audited like any physical measurement | every reading carries its interval; the measured range of ATP free energy (53.5–61.7 kJ/mol) is carried into the law's numbers (maintenance error 0.0393–0.0449) |


</details>


<details><summary><b>Placing a laboratory on the scale, in detail</b></summary>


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
> - **A reference scale for DNA methylation derived from physics**: three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at equal odds).
> - **Restore balance and its two fixed points (one third and two thirds)**: every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at equal odds, one restore per loss.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **One calibration term per laboratory, measured once by role**: the field removes batch effects against control samples (e.g. ComBat); the difference: a single named calibration term against a physics reference is new in form.


</details>

## Its instruments

2 instruments, in the Handbook's sections. Each section opens with a click; each instrument links to its row in the Handbook.


**Inputs (measured, with their bands).** Boltzmann constant; Avogadro constant; Cell temperature (37 C); In-cell free energy of ATP hydrolysis; The atlas laboratory's calibration term; Pooled response of the unmethylated side; Person-to-person width on the unmethylated side; Person-to-person width, maintenance side.

**Derived constants.** One ATP in thermal kicks; Lower fixed point (the least error one ATP can buy); Work per maintenance restore; Restores per loss (maintenance odds); Reference maintenance error per methylated CpG; Retention energy of a methylated CpG; Maintenance efficiency; The person's share of the person-to-person variance (1/6); Maintenance efficiency, compact form; Restore balance (held plus lost); Domain-term amount at a typical cell; Lower fixed point in balance units; Balance of a sudden write; Pump ceiling; Upper fixed point (the full surface); Hold gained per extra kick of push; Hold gained per extra ATP; ATP equivalents lost per e-fold of domain looseness; Reference domain looseness (1/e); Reference de novo selectivity (before the cell's own amount).

**Law functions.** Maintenance error rate on the law (control-free); ATP equivalents per restore from the push; Push lost per e-fold of looseness at a sample's L; Reference maintenance error at one CpG; Reference retention energy at one CpG; Retention energy from an observed error; Response of the unmethylated side; De novo selectivity at the reference looseness; De novo selectivity at one CpG; The law's de novo selectivity for a sample; Shift of selectivity with PMD fraction; Domain intercept from a sample's line; Unmethylated-side amount; Methylated-side amount; Maintenance odds from a push; Efficiency from observed odds; Restore balance of the unmethylated side; Reference de novo stray level at one CpG; Steady-state maintenance error as a laboratory reads it; Normal operating range; Half-width of a reading against the same person; Half-width of the mean of a sample's cells around 1.

<details>
<summary><b>Statistics and uncertainty</b> (2 instruments) &#9654;</summary>

- [Per-unit readings (per-unit system)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t23) — in use
- [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-h10) — in use

</details>

<a id="testing-on-the-law"></a>

## Testing a reading against the law: synthetic samples and the arithmetic on paper

<details><summary><b>Show: Testing a reading against the law: synthetic samples and the arithmetic on paper</b></summary>


Every reading on IAM's Law is a ratio: what the sample shows over what the law expects for the same cell type, at the same CpGs. A reading can sit away from 1 for two different reasons: the cell is away from the law, or the reading counts something the law does not describe. The second must be ruled out before the first is claimed, and it can be ruled out without any real sample.

**Test 1: the re-draw (does the code do its own arithmetic?).** Take the sample's own molecules and redraw every call that the reading selects at exactly the value the reading's expectation uses, then read the result. It must read 1 within its counting interval. A pass shows the counting and the expectation agree; it cannot show that the reading selects the right sites, because the re-draw inherits the reading's own assumption about which sites follow which part of the law.

**Test 2: the law copy (does the reading select the right sites?).** Take the sample's own molecules (the same positions, lengths and copy counts) and redraw every call at the law's own level for that CpG in that cell type, from the atlas's law layer: a held CpG at the law's steady-state maintenance error, an unmethylated CpG at the writer's stray level 1/(1 + D), a loose CpG at one half. Each molecule first draws its cell of origin from the sample's shares. The copy obeys the law at every CpG by construction and keeps the real mix of held, unmethylated and loose sites. Any reading of it that is not 1 within its counting interval is reading something other than the law. The generator is the chain's own [`tools/plant_law_copy.py`](../IAMCell_Instrument/chain/tools/plant_law_copy.py), written independently of the readings it tests.

**The arithmetic on paper (why selection matters so much).** A held-error reading compares losses at held CpGs with the law's steady-state maintenance error ε, a few percent. Suppose a share f of the calls it counts are at CpGs the cell does not hold, which lose at a rate r instead of ε. The reading then sits near

$$A \approx 1 + f\,(r/\varepsilon - 1).$$

With ε near 0.03 and a non-held CpG near one half, r/ε is about 16, so f = 1.3 % of misplaced calls lifts the reading by about 20 %. A held-error reading is therefore only as good as its list of maintained methylated sites, and the law copy is how that list is tested.

**The order of tests for any new reading on the law.** (1) the re-draw reads 1; (2) the law copy reads 1; (3) the known-answer samples read inside their operating range; only then (4) a real sample's distance from 1 is reported as the cell's.


</details>

## Methods from other fields and from this work

<details><summary><b>Show: Methods from other fields and from this work</b></summary>


Methods that do not come from cosmology: the methods of this work first, then every other instrument of this release with the field its method comes from, as credited in its Handbook row.

| Method of this work | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **A reference scale for DNA methylation derived from physics** | this work (IAM's Law) | three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at equal odds). A reading is a position between fixed marks, traceable to the SI's defining constants and stated with its uncertainty | every reading in the field is placed against reference or control samples; no physically derived scale with fixed points was found | derivation (long form) |
| **One calibration term per laboratory, measured once by role** | metrology (calibration of an instrument to a reference standard) | each laboratory's readings are placed on the law's scale by one fixed, measured term, the same for every cell type it measures (the atlas laboratory's is 1: measured 0.992, 95 % 0.975 to 1.013), instead of a batch correction against control samples | the field removes batch effects against control samples (e.g. ComBat); a single named calibration term against a physics reference is new in form | JCGM 200:2012 (VIM), calibration |
| **Restore balance and its two fixed points (one third and two thirds)** | this work (the double helix: a CpG pair holds no, one or two methyl tags) | every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at equal odds, one restore per loss. The same balance sets how strongly chromatin looseness lowers the hold, and the person's share 1/6 = 1/2 x 1/3 follows from it | new: derived here | derivation (long form 1e) |

2 instruments:

| Instrument | Where its method comes from | What it does here |
|---|---|---|
| [Per-unit readings (per-unit system)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t23) | The per-unit system of power-system analysis: quantities expressed as fractions of a defined base; standard textbook treatment, e.g. Grainger J.J. & Stevenson W.D. | Expresses every sequencing score as the reading divided by the law's derived reference, so 1 is the reference point and each score states directly how far left or right of it the cell sits. |
| [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-h10) | JCGM 100:2008 (GUM), Type B evaluation | The free energy of one ATP is a measured input with a published range. |

---


</details>

## The equations of state of the methylome

**Read it whole:** [the law module, printed in full](IAMCell_Law_Module.md): every input, the nine equations of state, every derived constant and every law function the instruments call, each computed from the instrument's own law module. **The derivation behind it, step by step:** [the full long-form derivation of IAM's Law](IAM_LAW_DERIVATION_LONG_FORM.md), from the cosmic horizon to the cell. **Run it:** `python3 IAMCell_equations.py` in this folder, or the *run-the-equations* button (below).

Each part opens with a click.

**IAMCell: Physics of Informational Fidelity: Metrology of the Methylome — a study sheet**

*Every value of the law below is computed from the instrument's law module; none is typed. Measured values quoted beside them are given with their sources. The full derivations, with every step and argument, are in the long form ([IAM_LAW_DERIVATION_LONG_FORM.md](IAM_LAW_DERIVATION_LONG_FORM.md), in this folder); `IAMCell_equations.py` and `iam_law_checks.py`, beside it, reproduce every number.*

---

<details>
<summary><b>0. What these equations are</b> &#9654;</summary>

DNA methylation is not a static record. It is a **continuously paid operation**: every mark the cell keeps is lost now and then to thermal and chemical disturbance and is put back by the maintenance machinery, and each restore is paid for in ATP at the cell's own temperature. The laws of thermodynamics set the price of keeping an irreversible record (Landauer, IBM J. Res. Dev. 5, 183 (1961), doi:10.1147/rd.53.0183: at least k_BT ln 2 per bit erased); IAM's Law, a candidate law of physics, says where that price is paid (on chromatin, the cell's nearest writing surface, at 310 K) and with what energy (one ATP, counted against the thermal energy at that temperature as M).

The **equations of state** say what a record kept this way must look like, given what one payment is worth: the level a maintained site holds, the energy holding it, how that hold changes with the neighborhood, how strongly unmethylated sites are kept clear, and the two ends (floor and ceiling) between which a cell's record can run. Because they are computed from physical constants and not from control samples, they fix a **scale**: a reference point, a floor and a ceiling, on which one sample can be measured, cell by cell, with its uncertainty. That is the physical metrology of the methylome.

One word on the term: in textbook physics, "equation of state" usually describes equilibrium (a gas at rest). These are the equations of state of a **driven steady state**, a record the cell keeps paying for. Stop paying and the record decays away from the floor, toward the ceiling.

---

[This part in the printed law module](IAMCell_Law_Module.md#part-1)

</details>

<details>
<summary><b>What knowing the equations of state lets you do</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-2)

</details>

<details>
<summary><b>The informational power grid, in volts</b> &#9654;</summary>

The record runs as a driven, continuously supplied grid, at millivolts rather than kilovolts. Each energy below is per mole, divided by Faraday's constant (the conversion used for batteries and cell membranes):

| | Energy | As a voltage |
|---|---|---|
| Thermal noise floor, k_BT/e at 310.15 K | 1 k_BT | 26.7 mV |
| One ATP, ΔG_ATP / F | 54 kJ/mol | 0.56 V |
| One restore (one SAM, two ATP equivalents) | 108 kJ/mol | 1.12 V |
| The hold on each mark, E_hold | 7.91 kJ/mol | 82 mV |

Each mark is held about 82 mV above a 27 mV noise floor, paid from a 0.56 V supply, and 85.4 % of every ATP leaves as heat. The operating logic is a grid operator's: continuous supply, losses restored as they occur, ratings and operating ranges, and a reference point fixed by physics rather than by the neighbors.

[This part in the printed law module](IAMCell_Law_Module.md#part-3)

</details>

<details>
<summary><b>1. What goes in from outside (and nothing else does)</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-4)

</details>

<details>
<summary><b>1b. The identifications these equations rest on</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-5)

</details>

<details>
<summary><b>2. The nine equations of state</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-6)

</details>

<details>
<summary><b>3. The nine values at a glance</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-7)

</details>

<details>
<summary><b>4. Every derived constant in the law module</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-8)

</details>

<details>
<summary><b>5. The law functions the instruments call</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-9)

</details>

<details>
<summary><b>6. Where the equations meet measurement</b> &#9654;</summary>

| Prediction | Predicted | Measured | Status |
|---|---|---|---|
| Share of each ATP held, φ | 0.1464 | 0.1473 ± 0.0057 | inside 2 SE |
| Domain amount at the typical cell, 2φ | 0.2928 | 0.291 (0.257–0.310), blind | inside |
| A cell's amount over Q_cell (1 − L) | 1 | 0.970 (0.923–1.000), blind | inside the bar 0.95–1.05 |
| The maintenance error rate at the reference point, planted copies | 1 | 1.0003 ± 0.0041 (10 seeds) | the instrument reads the law it was built on |

[This part in the printed law module](IAMCell_Law_Module.md#part-10)

</details>

<details>
<summary><b>7. What is measured, and why it cannot be derived</b> &#9654;</summary>

- **ΔG_ATP and T** are properties of the living cell, measured in tissue; the law takes them as the free energy of one ATP and the bath's temperature.
- **The laboratory term** belongs to a laboratory's protocol, not to the cell; every laboratory measures its own, once.
- **The person-to-person widths** are how much people differ; the law gives the reference point, not how far apart individuals sit around it.
- **The cell's layout** (which CpGs each cell type keeps, and how loose each domain is) is measured on purified cells in the atlas: the law gives what each kept site should read, the atlas gives where the sites are.

[This part in the printed law module](IAMCell_Law_Module.md#part-11)

</details>

<details>
<summary><b>8. How these equations of state meet Einstein's</b> &#9654;</summary>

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

[This part in the printed law module](IAMCell_Law_Module.md#part-12)

</details>

---

## Run the equations yourself

<details><summary><b>Show: Run the equations yourself</b></summary>


Every equation in the law module, every derived number and every check against measurement is computed by one standalone script in this folder, `IAMCell_equations.py` (Python 3 and numpy only). It starts from two exact SI constants, the cell's temperature and the free energy of one ATP, and prints each equation's value with its tag (derived, derived given a named identification, measured, measured by role, calibration), the derivation step it comes from in the long form (`IAM_LAW_DERIVATION_LONG_FORM.md`, also in this folder) and a PASS or FAIL for every check. It exits 1 if any check fails.

```
pip install numpy
python3 IAMCell_equations.py                          # every equation, every derived number, every check
python3 IAMCell_equations.py --longform IAM_LAW_DERIVATION_LONG_FORM.md   # also confirm every number the long form prints
python3 IAMCell_equations.py --chain PATH/TO/chain     # also compare with the chain's law module (stage_law_constants.py)
python3 IAMCell_equations.py --dg 57100               # the whole law at another ATP free energy (J/mol)
python3 IAMCell_equations.py --list                   # name every piece of the law: constants, functions, measured inputs
python3 IAMCell_equations.py --piece PHI              # one piece: its equation, what it is, its inputs and its value
python3 IAMCell_equations.py --piece EPS_DOMAIN --args 0.5,0.16   # a law function at your own arguments
python3 checks/law_uses.py PATH/TO/chain IAMCell_equations.py OUT   # every place the instrument applies the law, checked against this script
```

**Or press one button, with nothing installed:** on this repository's Actions page choose *run-the-equations* and press *Run workflow*. A GitHub machine runs every equation, confirms every number the long form prints, finds every place the instrument applies the law and checks each against the script, and keeps the results as the run's download.

The script, the long form and the equations above are generated from one source; a copy that differs from it cannot be committed.


</details>

## Reference files

<details><summary><b>Reference files</b></summary>

**Outside the repository**

| Release | Kind | Source | How it is fetched | How it is checked | Read by |
|---|---|---|---|---|---|
| Atlas_IAMCell_v3 (14 archives: tier0 and tier1 layers) | sequencing reference atlas | Zenodo 10.5281/zenodo.25001829 | tools/fetch_atlas_v3.py (resumable; each archive against SHA256SUMS.txt), then IAMCELL_ATLAS=<folder> | every archive's sha256 against the release's SHA256SUMS.txt; the reference door checks every manifest file's size and each file's sha256 when read (stage_iamcell_atlas.door) | stage_iamcell_atlas, stage_seq_atlas (Deconvolver reference v3), stage_law_sphere, stage_atlas_layers, stage_percell_law, stage_where |
| Illumina manifests: HumanMethylation450k_15017482_v3.csv.gz, MethylationEPIC_v-1-0_B4.CoreColumns.csv.gz, HumanMethylationEPIC_manifest_v2.csv.gz | array manifests | Illumina, through methylprep's manifest cache | methylprep downloads on first use (IAM_MANIFEST / --manifest-dir to point at a copy) | each pinned by sha256 in stage_1_idat_calibration._check_pins (450K b40e210b..., EPIC v1 855064a2..., EPIC v2 697a46f2...); any other manifest is refused | Stage 0 intake (array type), Stage 1 calibration (EPIC v1, 450K) |
| R + Bioconductor sesame and sesameData (EPICv2 annotation) | array calibrator (software and data) | Bioconductor (conda-forge / bioconda) | installed with R; sesameDataCache() once; the one button finds Rscript on the PATH, or METHYLPHYS_SESAME_RSCRIPT / --sesame-rscript | the steps SeSAMe used are recorded in the bundle (epic_v2.calibrator) | EPIC v2 IDAT pairs (dev_stages.epicv2_calibrate) |
| UCSC hg19 annotation (cpgIslandExt, refGene, rmsk and others for the Locator's place tables) | genome annotation | hgdownload.soe.ucsc.edu goldenPath/hg19/database | tools/build_where_tables.py (builds where_units_v2, where_regions_v2, where_ref_v2 into Runtime Matrices/Where) | the built tables are in the repository with their sha256 | stage_where (the Locator) |
| UCSC hg38ToHg19 chain | coordinate lift | UCSC, through pyliftover | pyliftover downloads on first use | positions that do not map, or map to several places, are dropped and counted | stage_seq_atlas.lift_to_hg19 (--coverage --genome hg38) |
| hg19-bwameth-index-v1 (GitHub release of the repository) | aligner index and CpG dictionary | github.com/hmahaffeyges/IAM-Validation/releases/tag/hg19-bwameth-index-v1 (built once by build_index.yml) | streamed in parts listed in its SHA256SUMS by the alignment jobs (erase_gh.sh) and the coverage workflow (cov_read.yml) | the whole stream's sha256 against SHA256SUMS ('stream' line); CpG.bed.gz must hold 28,217,448 CpGs | alignment (bwa-meth on hg19 + lambda + pUC19), wgbstools' CpG.bed.gz for stage_seq_atlas.table_to_lbeta (--coverage, --cpg-bed / IAM_CPG_BED) |
| hg19_cpg_positions.npz | CpG positions | built from the hg19 CpG dictionary (CpG.bed.gz in the public aligner index release hg19-bwameth-index-v1); to be published with the chain's release (too large for the repository) | IAM_Q2_POSITIONS=<file> or --q2-positions | its own length against the CpG dictionary | stage_q2_selfref (density tallies), stage_v4 |
| methylprep 1.7.1 | array calibrator (software) | PyPI | requirements.txt | version pinned in stage_1_idat_calibration._check_pins | Stage 1 (EPIC v1 and 450K IDAT pairs) |
| mm10-bwameth-index-v1 (GitHub release) | aligner index (mouse) | github.com/hmahaffeyges/IAM-Validation/releases/tag/mm10-bwameth-index-v1 | as hg19 (INDEX_TAG_MM10) | stream sha256 against SHA256SUMS | alignment of mouse libraries (test material only) |

**In the repository** (each folder opens to its files)

<details><summary>Atlas_Law_Calibration: each library's law calibration (laboratory terms) (4 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 3,831 | `14ce519981f09674` | - | stage_atlas_layers.py, stage_iamcell_atlas.py, wire_checks.py |
| atlas_law_calibration_v1.json | 18,471 | `19e4ba91351a5333` | JSON, keys: laboratory_terms, columns, version | build_atlas_calibration.py, stage_atlas_layers.py |
| atlas_law_calibration_v3.json | 12,627 | `f939e67c38f4a1b8` | JSON, keys: version, laboratory_terms, columns | build_atlas_calibration.py, stage_atlas_layers.py |
| atlas_law_calibration_v3_libraries.csv | 12,784 | `3e1b744945c9df0c` | text table, 174 lines; header: gsm,atlas_column,reading,reading_se,isolated_losses_counted,isolated_losses_expected,held_only_molecules | build_atlas_calibration.py, stage_atlas_layers.py |

</details>

<details><summary>Atlas_V21: the array atlas v2.1 (4 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| sequencing_term_v1.json | 486 | `8413e6a5d5e16997` | JSON, keys: source, rule, a, b, basis, status, used_for | stage_array_law.py, stage_metaa_atlas.py |
| sex_chromosome_sites_v21.json | 497,321 | `7cbb4a517fe4ce66` | JSON, keys: about, atlas_sites, x_sites, y_sites, sites_without_chromosome, manifests_sha256, array_probes, X_array, Y_array, source, X, Y | report_globe_v4.py |
| sky_order_v21.npz | 2,538,475 | `c61c2f7efd8e6b2c` | arrays: order (813950,), unplaced (), nside (), sites_sha256 (), epic_manifest_sha256 (), hm450_manifest_sha256 () | report_globe_v4.py, stage_array_law.py, stage_metaa_atlas.py, stage_q2_globe.py |
| territories_seq_band_v1.json | 343 | `b75d17db575132c2` | JSON, keys: islands, domains, rule | no chain code |

</details>

<details><summary>Bare_Side: per-type measured D and spread (healthy_bare_side_v1) (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 443 | `ae2753f6ba0a5855` | - | stage_iamcell_atlas.py, wire_checks.py |
| healthy_bare_side_v1.json | 10,067 | `a399da6b692e60d6` | JSON, keys: within_type_sd_lnD, between_type_sd_lnD, central_D0, types, slope_lnD_per_L | stage_law_constants.py |

</details>

<details><summary>CScore_Limits: limits for spatial clustering of departures (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| cell_factors_v1.json | 690 | `e2b1754b825c5952` | JSON, keys: cells | stage_metaa_atlas.py |
| platform_term_450k.json | 597 | `218aa88e68238dae` | JSON, keys: platform, bloods, neighbor_corr_median, factor, rule, source, status, record | stage_metaa_atlas.py |

</details>

<details><summary>Celltype_Marker: marker panels (older tools) (6 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 806 | `4cc87c92de81f70c` | - | stage_iamcell_atlas.py, wire_checks.py |
| detection_panel_v3.json | 552,100 | `30b3f774a286859e` | JSON, keys: markers, blood_ref, foreign_ref, blood_columns, noise_floor, not_detectable. version v3 | toolkit_foreign_detection.py |
| iamatlas_celltype_markers_v0_2.json | 200,311 | `e63d518f7cb08656` | JSON, keys: artifact_id, source_atlas, source_sha256, selection_method, selection_criterion, algorithm_provenance, n_top_per_celltype, n_celltypes, celltype_to_class, H_min_by_class, build_date, build_session ... | no chain code |
| iamatlas_celltype_markers_v0_3_TRIAL.json | 353,405 | `76b8f82a2b3da578` | JSON, keys: markers_by_celltype, report. version v0_3_TRIAL | no chain code |
| percell_exclusivity_v0.json | 20,373 | `bdbd8c3431f7dba6` | JSON, keys: entries | no chain code |
| twin_family_thresholds_v1.json | 1,258 | `ac7163ee1aaddfa7` | JSON, keys: twin_r, cross_source_r, cross_source_low_coverage, cross_source_high_coverage, min_separating_loci, sep_delta, min_celltype_coverage, n_celltype_markers_per_celltype. version v1 | stage_atlas_u3.py, stage_comp_methods.py |

</details>

<details><summary>Clock_Sites: age-clock sites (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| epitoc2_sites.csv | 3,982 | `2839b1f6c1637063` | text table, 166 lines; header: # The 163 epiTOC2 mitotic-clock CpGs (Illumina probe IDs) with each site's per-round de novo methylation probability delta and fetal level beta0. | run_sample.py, stage_entropy_law.py, wire_checks_owed.py |
| epitoc2_sites_v3.csv | 6,210 | `7e7eddd052e3ba3d` | text table, 166 lines; header: # The 163 epiTOC2 mitotic-clock CpGs (Teschendorff 2020, Genome Medicine 12:56) keyed by CpG number: the hg19 CpG index shared by the | run_sample.py, stage_entropy_law.py, wire_checks_owed.py |

</details>

<details><summary>Coupling: coupling reference (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| coupling_reference_v1.json | 2,888 | `d80da242578ad1af` | JSON, keys: rule, reference, band, n_read, n_listed, source | stage_coupling.py |

</details>

<details><summary>Deconv_Tools: Deconvolver reference: class maps, levels, lineage groups, plasma ranges (10 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 332 | `8990e3c2edd64b96` | - | stage_iamcell_atlas.py, wire_checks.py |
| deconv_tools_ref_v1.json | 24,963 | `b38457db1993cf3d` | JSON, keys: version, built, types, lineage_group, G, has_classes, n_units, n_axis, rho, phi, healthy_plasma, source ... | no chain code |
| deconv_tools_ref_v1_N.npz | 18,255,103 | `f25b6276170b00bc` | arrays: N (143455, 58) | no chain code |
| deconv_tools_ref_v1_Nc.npz | 10,317,351 | `f0d57148123681c7` | arrays: Nc (143455, 58) | no chain code |
| deconv_tools_ref_v1_P.npz | 13,261,367 | `3431fe299e631b17` | arrays: P (143455, 58) | no chain code |
| deconv_tools_ref_v1_Q_held.npz | 12,099,647 | `a10f238afc4c3078` | arrays: Q_held (143455, 58) | no chain code |
| deconv_tools_ref_v1_Q_loose.npz | 12,434,856 | `d418bf2de89fb25d` | arrays: Q_loose (143455, 58) | no chain code |
| deconv_tools_ref_v1_Q_unm.npz | 11,454,368 | `f7f8ba3c0d0cfca7` | arrays: Q_unm (143455, 58) | no chain code |
| deconv_tools_ref_v1_SIG.npz | 5,235,118 | `ab32af58c933d3cb` | arrays: SIG (143455, 58) | no chain code |
| deconv_tools_ref_v1_units.npz | 212,128 | `5fd9b3d2410b0424` | arrays: units (143455,), axis (143455,) | no chain code |

</details>

<details><summary>Development: development references (3 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| dev_foreign_placenta_EPIC_v1.json | 287,112 | `667a984418e3d35d` | JSON, keys: version, label, name, template_arrays, sites, template, blood_profiles, rule, n_extra_sites | stage_toolkit.py, wire_checks_rows.py |
| dev_metA_450K_neutrophils_v0.json | 84,847 | `fef7a8e25f1ce960` | JSON, keys: version, label, date, platform, rule, refs, sites, floor, precision_heldout, note | no chain code |
| dev_selftare_450K_v0.json | 2,250,363 | `333d655115b9ad24` | JSON, keys: version, label, date, rule, ref_anchors, sets | stage_t_selftare.py, stage_toolkit.py |

</details>

<details><summary>Directional Panel: directional panel (unread) (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| bidirectional_decomposition.py | 22,485 | `76e5dd633948e1d5` | - | no chain code |
| directional_panels_v1_0.json | 5,108 | `db71413c3d20c454` | JSON, keys: version, date, schema_note, scoring_formula_reference, panels | no chain code |

</details>

<details><summary>Gauge: the gauge marks (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| cell_gauge_marks_v1.json | 5,096 | `da3b887ed48ae9ad` | JSON, keys: book, floor, normal, breach, full_surface, left_region, right_region, direction_entry, normal_by_instrument, reading, misreading, forbidden ... | report_v3.py, report_v4.py |

</details>

<details><summary>IAMCell_v3 (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| deconv_reference_v3.json | 13,116 | `d9aa62f167ba8fb1` | JSON, keys: cells, markers, per_class, per_cell_kept, sd_floor, min_calls, thin_cell_cpg_pairs_from_law_level, rule, atlas_files_sha256, output_sha256 | run_sample.py, stage_deconv_tools.py, stage_fragments.py, stage_seq_atlas.py, stage_v4.py, wire_checks.py, wire_checks_ident.py, wire_checks_lawref.py |
| deconv_reference_v3.parquet | 2,659,064 | `4400367f787ba4e5` | table: 6,646 rows x 149 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | run_sample.py, stage_deconv_tools.py, stage_fragments.py, stage_seq_atlas.py, stage_v4.py, wire_checks.py, wire_checks_decisions.py, wire_checks_ident.py, wire_checks_lawref.py |

</details>

<details><summary>IAMRCell: IAMCell section readings list (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| readings_v1.json | 51,835 | `0debeb5b6409f2ca` | JSON, keys: version, families, readings, sha256_12 | stage_iamrcell.py, wire_checks.py |

</details>

<details><summary>IAM_A_Positions: each type's position on the derived line (3 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| hg19_cpg_chrom_ranges.json | 1,389 | `fb08d2fbfd159304` | JSON, keys: version, date, source, use, ranges | run_sample.py, stage_q0_intake.py, stage_q2_selfref.py, stage_where_shape.py |
| iama_positions_v1.json | 1,039 | `0bfaefa272739108` | JSON, keys: version, date, status, eps0, rule, cells, pipeline_note, evidence | run_sample.py, stage_q_iam_a.py |
| iama_positions_v2.json | 1,807 | `1bf9bf49b38c0ef5` | JSON, keys: version, date, status, eps0, rule, cells, pipeline_note, supersedes, evidence | run_sample.py, stage_q_iam_a.py |

</details>

<details><summary>IAM_A_SelfRef: self-reference line and its references (8 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 1,135 | `db567d3d192fad0a` | - | stage_iamcell_atlas.py, wire_checks.py |
| band_v1.json | 19,120 | `d4c32f760d98ad14` | JSON, keys: lo, hi, median, n, labs, rule, line_version, version, hansen_pooled, hansen_refused, chain_stamp | stage_q2_selfref.py |
| band_v2.json | 15,518 | `1bbb799403581d0e` | JSON, keys: lo, hi, median, n, labs, rule, line, version, status, check_v1, chain_stamp | stage_q2_selfref.py |
| build_shape_ref_v2.py | 3,317 | `1009c16d2f1ecaf4` | - | stage_q2_selfref.py |
| derived_line_v1.json | 1,540 | `8800b4e2a6599339` | JSON, keys: version, kind, axis, firm_by_coupling, slope, slope_kind, eps0, eraser_ratio, derivation, forward_model, forward_runs, note ... | stage_metaa_atlas.py, stage_q2_selfref.py |
| selfref_line_v1.json | 19,569 | `540157559b9e27bb` | JSON, keys: axis, firm, slope, cells, samples, residual_abs_median, within_0_003, cut, tile_cpgs, version, built_from, chain_stamp | stage_q2_selfref.py |
| shape_reference_v1.json | 23,769 | `41470faf73551699` | JSON, keys: kind, margin, margin_basis, cells, samples, version, built_from, chain_stamp | stage_q2_selfref.py |
| shape_reference_v2.json | 24,247 | `a68fa92eda25cda8` | JSON, keys: kind, margin, margin_basis, cells, samples, version, built_from, chain_stamp | stage_q2_selfref.py |

</details>

<details><summary>Info_Sphere: the Information Sphere's pixel map (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| layout_v5.npz | 2,708,275 | `4ac216bdaed1e691` | arrays: ids (191458,), X (191458, 3), cell (191458,), sgn (191458,), size (191458,), margin (191458,), cells (79,), cell_family (79,) ... | stage_info_sphere.py |

</details>

<details><summary>Intake: intake rules (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| intake_thresholds_v1.json | 1,479 | `58f7e6073e8f2a5c` | JSON, keys: call_rate, detection, bead, bisulfite_conversion. version v1 | run_sample.py, stage_0_intake.py |
| intake_thresholds_v2.json | 3,761 | `c0941e5a58d2f95f` | JSON, keys: call_rate, detection, bead, bisulfite_conversion, hybridization, extension. version v2 | run_sample.py, stage_0_intake.py |

</details>

<details><summary>Lab_Correction: conversion correction (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| conversion_ref_v1.json | 18,014 | `47f42efae9065084` | JSON, keys: q_ref, libraries, skipped, q_p05, q_p95, q_mean, q_sd, basis, by_library | stage_conv_corr.py, stage_v4.py, wire_checks_owed.py |

</details>

<details><summary>Mappability_Blacklist (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 967 | `daccdcbaac518a39` | - | stage_atlas_layers.py, stage_iamcell_atlas.py, wire_checks.py |
| hg19-blacklist.v2.bed.gz | 7,731 | `1a4ba636f791936a` | - | stage_atlas_layers.py |

</details>

<details><summary>Met_A_Floors: entropy floors and identity sites (sequencing and arrays) (9 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 1,024 | `e1817481656f411b` | - | stage_iamcell_atlas.py, wire_checks.py |
| blood_composition_EPIC_v1.json | 573,241 | `6ad3dfb0e01a70ee` | JSON, keys: version, date, groups, markers, mu_markers, profiles_at_neutrophil_sites, neutrophil_sites, group_of_cell, rule | conductor_v3.py, reference_globes.py, release_check_v3.py, report_globe_v4.py, run_sample.py, stage_a_composition_v2.py, stage_atlas_u3.py, stage_comp_methods.py, stage_toolkit.py |
| metA_floors_v1_2_ALLCELLS_development.json | 1,769,692 | `6e4b66b7541d880b` | JSON, keys: version, rule, platforms | conductor_v3.py, release_check_v3.py, report_v3.py, report_v4.py, run_sample.py, stage_m_met_a.py, stage_toolkit.py |
| metA_floors_v1_3.json | 85,068 | `2f64f8846f8a4b0d` | JSON, keys: version, date, platforms, change | conductor_v3.py, release_check_v3.py, report_v3.py, report_v4.py, run_sample.py, stage_m_met_a.py, stage_toolkit.py |
| metA_floors_v1_3_loo.csv | 439 | `73f090a7004bc7c7` | text table, 7 lines; header: platform,cell,ref,A_loo,A_loo_frozen_sites | conductor_v3.py, release_check_v3.py, report_v3.py, report_v4.py, run_sample.py, stage_m_met_a.py, stage_toolkit.py |
| neutrophil_reference_v1_1.json | 944,048 | `a03531f07369d90b` | JSON, keys: version, date, platform, sites_ordered, profiles_mean_beta, neutrophil_H_mean, neutrophil_H_sd_shrunk, clustering_block, healthy_clustering_LOO, healthy_clustering_median, n_neutrophils, sources ... | conductor_v3.py, release_check_v3.py, report_globe_v4.py, report_v3.py, run_sample.py |
| neutrophil_reference_v1_2.json | 944,490 | `820c9b1ecf824561` | JSON, keys: version, date, platform, sites_ordered, profiles_mean_beta, neutrophil_H_mean, neutrophil_H_sd_shrunk, clustering_block, healthy_clustering_LOO, healthy_clustering_median, n_neutrophils, sources ... | conductor_v3.py, release_check_v3.py, report_globe_v4.py, report_v3.py, run_sample.py |
| noise_gate_EPIC_v1.json | 857 | `825f64f7b6c7077a` | JSON, keys: version, date, N_max, rule, provenance, noise_sites_file, noise_sites_sha256, status | conductor_v3.py, report_v3.py, run_sample.py |
| noise_sites_EPIC_v1.json | 679,555 | `3531561783261c57` | JSON, keys: version, n, sites, rule | conductor_v3.py, release_check_v3.py, report_v3.py, run_sample.py |

</details>

<details><summary>Met_A_Widths: per-type entropy widths (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| donor_widths_v1.json | 4,717 | `c8e0231f6ef3f907` | JSON, keys: source, cells | stage_metaa_atlas.py |

</details>

<details><summary>Patient_CMB: per-patient sky maps (development) (4 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 588 | `af3d71992f4b46d2` | - | stage_iamcell_atlas.py, wire_checks.py |
| build_healpix_mapping.py | 2,847 | `d48345b2fd2b2011` | - | no chain code |
| iamatlas_cpg_to_healpix_nside128.npz | 3,525,243 | `df9d0e56e6e74ac1` | arrays: cpg_id (483092,), pixel (483092,), nside (), n_missing (), chr_key (483092,) | stage_4_6_patient_cmb.py, stage_toolkit.py |
| presence_floors_v1.json | 408 | `8028199c8ffbd981` | JSON, keys: floors | stage_4_6_patient_cmb.py |

</details>

<details><summary>Provisional_References: provisional references for unlisted types (4 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| megakaryocytes_v1.json | 573 | `cbbe0cb87d3e50c4` | JSON, keys: cell, flag, samples, n_samples, sites, median_reads, annotation, annotation_sha256, transfer, column_sha256 | run_sample.py, stage_provisional.py |
| megakaryocytes_v1.parquet | 6,378,691 | `05c2a97ae641dac5` | table: 708,961 rows x 4 columns (mu, sd, n, __index_level_0__) | run_sample.py, stage_provisional.py |
| megakaryocytes_v2.json | 588 | `3b2b2037ead3d8a1` | JSON, keys: cell, version, flag, samples, n_samples, sites, median_reads, annotation, annotation_sha256, transfer, column_sha256 | run_sample.py, stage_provisional.py |
| megakaryocytes_v2.parquet | 2,006,923 | `171219d2b8d8baa9` | table: 197,580 rows x 4 columns (mu, sd, n, __index_level_0__) | run_sample.py, stage_provisional.py |

</details>

<details><summary>Replication_Timing: Repli-seq timing (ENCODE) (4 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| hg19_cpg_timing_thirds_blood_v1.npz | 9,464 | `84a6abdbf58292dd` | arrays: starts (2821,), labels (2821,), cuts (2,), n_cpg (1,), tracks (6,) | run_sample.py, stage_q2_selfref.py |
| hg19_cpg_timing_thirds_endothelial_v1.npz | 13,353 | `13372eebfa63d773` | arrays: starts (4252,), labels (4252,), cuts (2,), n_cpg (1,), tracks (1,) | run_sample.py, stage_q2_selfref.py |
| hg19_cpg_timing_thirds_epithelial_v1.npz | 10,255 | `2454f24260d0717d` | arrays: starts (3111,), labels (3111,), cuts (2,), n_cpg (1,), tracks (4,) | run_sample.py, stage_q2_selfref.py |
| hg19_cpg_timing_thirds_v1.npz | 9,714 | `f4a4835c8ff23dc7` | arrays: starts (2855,), labels (2855,), cuts (2,), n_cpg (1,), tracks (15,) | run_sample.py, stage_q2_selfref.py |

</details>

<details><summary>Report: report settings (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| report_text.json | 50,303 | `b682efe4b3d17cf0` | JSON, keys: intro, sections, sequencing | report_v4.py |

</details>

<details><summary>Runtime Matrices: trace detection panel (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| trace_detection_panel_v1.json | 2,685,457 | `c660883f2e077102` | JSON, keys: thresholds, addresses, class_means, class_sds | cmb_tools.py, stage_2c_trace_detection.py |

</details>

<details><summary>Seq_Atlas: the sequencing atlas v1.x: held, floor and input references, Methylation entropy reading reference, deconvolution reference, half and donor counts, Information Sphere and noise columns (66 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 233 | `485a824863ea355b` | - | stage_iamcell_atlas.py, wire_checks.py |
| array_sites.json | 570 | `047a9bf0c289d3e1` | JSON, keys: cells, sites, sites_with_a_cpg, sites_with_every_cell, stems, layout, left_out, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| donor_sd_part1.parquet | 22,048,282 | `ce7876da7306d780` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| donor_sd_part2.parquet | 20,961,988 | `55e33d801ac47f1a` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| donor_sd_part3.parquet | 23,656,950 | `502ea631629f3b4f` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| meth_part1.parquet | 15,665,863 | `2ac0f089e573d0d2` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | stage_metaa_atlas.py |
| meth_part2.parquet | 15,385,492 | `85a4316dd1ed7e6f` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| meth_part3.parquet | 16,141,656 | `a2081ffea021f8d6` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_part1.parquet | 20,614,746 | `67654319806c3385` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| mu_part2.parquet | 20,431,974 | `bed1be1d8564dd1c` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| mu_part3.parquet | 20,172,011 | `bd69f722e3f2590c` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| reads_part1.parquet | 15,586,627 | `a296c77b45fa0004` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| reads_part2.parquet | 15,447,559 | `97993d7748e3e182` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| reads_part3.parquet | 15,885,471 | `d4747eda6181d25a` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| deconv_reference_mk_dev.json | 587 | `a6d90c0067d4d59f` | JSON, keys: cells, sites_with_all_cells, markers, per_cell, sd_floor, left_out, output, flag, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| deconv_reference_mk_dev.parquet | 1,480,171 | `99dc316337834ded` | table: 5,799 rows x 117 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | run_sample.py, stage_metaa_atlas.py, stage_seq_atlas.py |
| deconv_reference_v1.json | 504 | `19fa391c2f1fab82` | JSON, keys: cells, sites_with_all_cells, markers, per_cell, sd_floor, left_out, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| deconv_reference_v1.parquet | 1,469,647 | `167fd67da0641383` | table: 5,699 rows x 115 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | stage_metaa_atlas.py, stage_seq_atlas.py |
| floor_sites_v1.json | 477 | `f2495f1653475f43` | JSON, keys: rule, cells, sites, by_side, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| floor_sites_v1.parquet | 744,339 | `ec4ab241a03463df` | table: 46,947 rows x 3 columns (probe, cpg, side) | stage_metaa_atlas.py, stage_seq_atlas.py |
| held_reference_v1.json | 8,110 | `0ada27780229572d` | JSON, keys: cells, tiles, output, samples_file, command, label | stage_seq_atlas.py |
| held_reference_v1.parquet | 25,370,374 | `e16235966f95a8a3` | table: 14,133 rows x 629 columns (chrom, tile, adipocytes/iso, adipocytes/opp, adipocytes/iso_dA, adipocytes/opp_dA, adipocytes/iso_dB, adipocytes/opp_dB ...) | stage_seq_atlas.py |
| input_floors_v1.json | 328 | `11234269d2895f6d` | JSON, keys: inputs, output, command, label | stage_seq_atlas.py |
| input_floors_v1.parquet | 7,853 | `6a78fee8eddd61ac` | table: 156 rows x 5 columns (gsm, cell, half, floor, calls) | stage_seq_atlas.py |
| README.md | 974 | `7b56708bacddd4ba` | - | stage_iamcell_atlas.py, wire_checks.py |
| positions.npz | 3,004,213 | `03f7cd47c8169ceb` | arrays: unit (237850,), X (237850, 3) | report_globes.py, run_sample.py, stage_law_sphere.py, stage_seq_atlas.py, stage_where_shape.py |
| seq_sphere_ref_part1.parquet | 9,625,010 | `36e92831b3e7c65b` | table: 59,463 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part2.parquet | 9,593,853 | `3f7951f9b1e41249` | table: 59,463 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part3.parquet | 9,652,321 | `80db37c151093eea` | table: 59,462 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part4.parquet | 9,670,339 | `a95aefd21a15d600` | table: 59,462 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| type_positions_v1.json | 5,552 | `0c2c149538293fdb` | JSON, keys: about, basis, types, version | report_globes.py |
| units.npz | 144,396 | `e202f6d8875bad50` | arrays: isl_first (27718,), isl_last (27718,), block (1,), n_cpg (1,), n_islands (1,) | build_where_tables.py, report_globes.py, run_sample.py, stage_law_sphere.py, stage_metaa_atlas.py, stage_seq_atlas.py, stage_where_shape.py |
| unused_islands_v1.json | 54,806 | `43ea322c9a9f2123` | JSON, keys: about, version, basis, units, off_array, atlas_stray_by_type, atlas_calls_by_type | run_sample.py |
| README.md | 285 | `2078bdfe420684b1` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_donor_counts_v1.parquet | 12,776,758 | `bf326f8664ac127f` | table: 905,266 rows x 7 columns (cell, probe, cpg, gsm, half, m, n) | stage_seq_atlas.py |
| README.md | 280 | `1e84b00195222ac4` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_half_counts_v1.parquet | 5,543,063 | `14b1d5097404cd2e` | table: 326,633 rows x 7 columns (cell, probe, cpg, mA, nA, mB, nB) | stage_seq_atlas.py |
| README.md | 1,565 | `4735de54c7f55575` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_inner_reference_t3.json | 447 | `99437d38429270ac` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_t3.parquet | 5,538,290 | `d07f46168f37facc` | table: 326,553 rows x 8 columns (cell, probe, cpg, meth_inner, reads_inner, meth_end, reads_end, donors) | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_v1.json | 539 | `e1a733ff09b464bc` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_v1.parquet | 5,609,489 | `88d3cd49cc7e8492` | table: 326,417 rows x 8 columns (cell, probe, cpg, meth_inner, reads_inner, meth_end, reads_end, donors) | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_seq_reference_v1.json | 2,207 | `30666e57c383fc92` | JSON, keys: cells, rows, per_cell, skipped_not_in_v21, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_seq_reference_v1.parquet | 8,345,056 | `85b1ed6ce0f3b7aa` | table: 326,633 rows x 13 columns (cpg, cell, probe, donors, reads, meth, level, spread ...) | stage_metaa_atlas.py, stage_seq_atlas.py |
| README.md | 256 | `04b1491668406e1f` | - | stage_iamcell_atlas.py, wire_checks.py |
| README.md | 230 | `448cf1dd1b5c07dc` | - | stage_iamcell_atlas.py, wire_checks.py |
| donor_sd_part1.parquet | 22,048,282 | `ce7876da7306d780` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| donor_sd_part2.parquet | 20,961,988 | `55e33d801ac47f1a` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| donor_sd_part3.parquet | 23,656,950 | `502ea631629f3b4f` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_hi_part1.parquet | 20,386,638 | `c54fce68b53063d1` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| mu_hi_part2.parquet | 20,223,719 | `e2d825ebd0189fe2` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| mu_hi_part3.parquet | 21,568,639 | `176bdc352b16c0cb` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_lo_part1.parquet | 23,266,379 | `61309123dc0212fd` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| mu_lo_part2.parquet | 23,294,372 | `78cd97b06dbd5c9c` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| mu_lo_part3.parquet | 24,016,869 | `005643fe2674e7a9` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_part1.parquet | 24,173,849 | `8a3c9b9484823989` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| mu_part2.parquet | 23,908,702 | `652af132a8467519` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| mu_part3.parquet | 24,591,696 | `23d5698c3dd2988a` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_se_part1.parquet | 21,540,182 | `87922bf41a5d0ecc` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | no chain code |
| mu_se_part2.parquet | 21,231,503 | `6dde6304ec334ccf` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| mu_se_part3.parquet | 21,678,678 | `76cb01921f4ed314` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| sites.parquet | 2,836,049 | `fb5673f981cb508e` | table: 813,951 rows x 1 columns (cpg) | build_atlas_ruler.py, build_where_tables.py, reference_globes.py, release_check_v4.py, report_figs_v4.py, report_globe_v4.py, run_sample.py, stage_array_law.py, stage_deconv_v21.py, stage_law_sphere.py, stage_metaa_atlas.py, stage_provisional.py, stage_q2_globe.py, stage_seq_atlas.py, stage_where_shape.py, wire_checks.py |
| sphere_cols.json | 301 | `e88203f71fbcd8ac` | JSON, keys: cells, one_donor_counting_only, level, range | stage_seq_atlas.py |
| sphere_cols_build.json | 536 | `02cedd7d395f37fa` | JSON, keys: cells, one_donor_counting_only, level, range, command, label | no chain code |
| README.md | 249 | `3766e36c1d6676c0` | - | stage_iamcell_atlas.py, wire_checks.py |
| terr_half_counts_v1.parquet | 19,400,699 | `5fe496614606d976` | table: 3,818,202 rows x 6 columns (cell, probe, mA, nA, mB, nB) | stage_metaa_atlas.py, stage_seq_atlas.py |

</details>

<details><summary>Stage_T: self-tare references (2 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| atlas_ruler_v1.json | 16,284,339 | `d633b40358fba1c7` | JSON, keys: version, label, rule, n, ref_anchors, sets, design, inputs | build_atlas_ruler.py, stage_metaa_atlas.py, stage_t_selftare.py |
| selftare_typeII_EPIC_v1.json | 9,982,764 | `652906dff10a0c33` | JSON, keys: version, label, date, rule, n, n_typeII_new, ref_arrays, ref_anchors, sets, ref_value, design, source_arrays ... | release_check_v3.py, stage_t_selftare.py, stage_toolkit.py |

</details>

<details><summary>Variant_Mask: variant mask (3 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 1,397 | `78706c0cef01159f` | - | stage_iamcell_atlas.py, wire_checks.py |
| build_variant_mask.py | 3,697 | `4c246e116feef5b1` | - | no chain code |
| variant_cpg_mask_v1.npz | 3,126,818 | `d433cada07d68b99` | arrays: cpg_index (2139228,) | stage_q2_selfref.py |

</details>

<details><summary>Where: the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py) (30 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 7,384 | `b27b05078acdef22` | - | stage_iamcell_atlas.py, wire_checks.py |
| build_where_genes_v2.py | 7,009 | `4998cff4ef238910` | - | build_where_tables.py, stage_where_groups.py |
| build_where_groups.py | 17,370 | `71ac016a7257bfab` | - | build_where_tables.py, stage_where_groups.py |
| build_where_null.py | 7,011 | `37d2e80bc36150b0` | - | build_where_tables.py, stage_where_groups.py |
| build_where_ref.py | 5,833 | `c704e30567452ce9` | - | build_where_tables.py, stage_where_groups.py |
| build_where_shape.py | 2,920 | `135250e3df0e27ba` | - | build_where_tables.py, stage_where_groups.py |
| where_groups_null_v5.json | 47,528 | `0c0027949d93f6bc` | JSON, keys: kind, libraries, bins_edges, sets, note | run_sample.py, stage_where_groups.py |
| where_null_v1.json | 313,934 | `1059ff2fbed78b37` | JSON, keys: kind, libraries, types, units, bins, rule | no chain code |
| where_null_v2.json | 310,442 | `aa3cd14cd4f8ebfd` | JSON, keys: kind, libraries, types, units, bins, rule | no chain code |
| where_rates_v1_part1.npz | 19,501,720 | `c0bd371ea48e580e` | arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | no chain code |
| where_rates_v1_part2.npz | 18,953,016 | `c17c72f081037781` | arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | no chain code |
| where_rates_v1_part3.npz | 20,047,099 | `1157d17af0b1afb1` | arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | no chain code |
| where_rates_v2_part1.npz | 19,717,386 | `3680c4af18451a74` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part2.npz | 18,531,635 | `ffb207f41aba5f37` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part3.npz | 21,058,759 | `19dd679a88c3a02d` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part4.npz | 20,125,575 | `b280b903c3111451` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part5.npz | 17,125,995 | `0c9eb45e1c75f35d` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part6.npz | 20,345,766 | `06cec52d4aae6426` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part7.npz | 19,803,290 | `208a88e42350f8db` | arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | no chain code |
| where_rates_v2_part8.npz | 3,358,039 | `6bccfa7d3520bc56` | arrays: unit (592067,), types (1,), loss (1, 592067), gain (1, 592067) | no chain code |
| where_ref_v1.json | 536 | `e87a1d36f951197b` | JSON, keys: kind, build, cpgs, units, regions, key_check, sources, array_blind_islands | no chain code |
| where_ref_v2.json | 1,634 | `1bb3d98d08248c14` | JSON, keys: kind, build, definitions, sources, stats | no chain code |
| where_regions_v1.parquet | 1,432,680 | `554c678242416d66` | table: 28,218 rows x 9 columns (region, chr, start, end, cpgs, array_probes, island, gene ...) | build_where_tables.py, run_sample.py, stage_where_judge.py |
| where_regions_v2.parquet | 3,300,209 | `545e42d7f909efe9` | table: 28,218 rows x 20 columns (region, chr, start, end, cpgs, array_probes, island, gene ...) | build_where_tables.py, run_sample.py, stage_where_judge.py |
| where_rules_v1.json | 4,583 | `59571d9faeb97f53` | JSON, keys: version, source, rule, pooled, types | stage_where_judge.py |
| where_sets_v3.npz | 3,382,823 | `25472a12c15d47cb` | arrays: blood/copy_timing_early/units (190943,), blood/copy_timing_early/off (687,), blood/copy_timing_early/side (), blood/copy_timing_late/units (187928,), blood/copy_timing_late/off (728,), blood/copy_timing_late/side (), blood/clock_sites/units (157,), blood/clock_sites/off (88,) ... | stage_where_groups.py |
| where_shape_ref_v1.part1 | 65,339 | `a92fedfe23f7fdbc` | - | stage_where_shape.py |
| where_shape_ref_v1.part2 | 38,375 | `e28253f73aa315f6` | - | stage_where_shape.py |
| where_units_v1.parquet | 13,723,187 | `c16ab272d8e674c8` | table: 592,067 rows x 10 columns (unit, chr, start, end, cpgs, array_probes, island, gene ...) | build_where_tables.py, stage_where.py |
| where_units_v2.parquet | 23,392,807 | `ab61d3ccdc8a9278` | table: 592,067 rows x 21 columns (unit, chr, start, end, cpgs, array_probes, island, gene ...) | build_where_tables.py, stage_where.py |

</details>

<details><summary>v2.1 (25 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 27,376 | `fa91dcd3c5c1fb75` | - | build_chain_sequence.py, stage_iamcell_atlas.py, wire_checks.py |
| compact_manifest.json | 2,025 | `fafb600b4545dabb` | JSON, keys: mu_hi_part1.parquet, mu_hi_part2.parquet, mu_hi_part3.parquet, mu_lo_part1.parquet, mu_lo_part2.parquet, mu_lo_part3.parquet, mu_part1.parquet, mu_part2.parquet, mu_part3.parquet, sites.parquet, donor_sd_part1.parquet, donor_sd_part2.parquet ... | reference_door.py, release_check_v4.py, run_sample.py |
| donor_sd_part1.parquet | 26,679,023 | `bc5d8fb18fc32f18` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | stage_deconv_v21.py, stage_provisional.py |
| donor_sd_part2.parquet | 28,102,699 | `5e6cf82a0e34a1e2` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | stage_deconv_v21.py, stage_provisional.py |
| donor_sd_part3.parquet | 27,903,250 | `a3d0f0b12ec7f7a9` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | stage_deconv_v21.py, stage_provisional.py |
| mu_hi_part1.parquet | 35,043,544 | `ab21e3fcec4179a6` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_hi_part2.parquet | 36,845,244 | `393d5922cd8e1baf` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_hi_part3.parquet | 36,849,617 | `68307135a8e2acb1` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| mu_lo_part1.parquet | 35,306,569 | `725185f82078e65c` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_lo_part2.parquet | 37,175,551 | `89f622c61666b38d` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_lo_part3.parquet | 37,203,284 | `93fb04b70320ae61` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| mu_part1.parquet | 35,358,049 | `df4a73657da71e4c` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_part2.parquet | 37,200,090 | `f1542d1e40647245` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_part3.parquet | 37,242,684 | `91d89da680bd23bd` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| sites.parquet | 2,836,049 | `fb5673f981cb508e` | table: 813,951 rows x 1 columns (cpg) | build_atlas_ruler.py, build_chain_sequence.py, build_where_tables.py, conductor_v3.py, info_sphere_viewer.py, reference_globes.py, release_check_v4.py, report_figs_v4.py, report_globe_v4.py, report_v3.py, report_v4.py, run_sample.py, stage_0_intake.py, stage_array_identify.py, stage_array_law.py, stage_atlas_commission.py, stage_atlas_u1.py, stage_atlas_u2.py, stage_atlas_u3.py, stage_deconv_v21.py, stage_groupa.py, stage_info_sphere.py, stage_m_met_a.py, stage_metaa_atlas.py, stage_provisional.py, stage_q2_globe.py, stage_seq_atlas.py, stage_seq_values.py, stage_t_selftare.py, stage_toolkit.py, stage_v4.py, wire_checks.py, wire_checks_array_atlas.py, wire_checks_owed.py, wire_checks_rows2.py |
| sites_key_hg38.json | 566 | `2059631da81b3eba` | JSON, keys: rule, source_url, source_sha256, sites, written | stage_seq_values.py |
| sites_key_hg38.parquet | 9,838,388 | `69520d2f1e860fd1` | table: 786,902 rows x 3 columns (probe, chrom_hg38, beg0_hg38) | stage_seq_values.py |
| sites_sequencing_key.parquet | 10,031,051 | `9b2a6635227b87fe` | table: 813,951 rows x 4 columns (probe, chrom_hg19, pos_hg19, loyfer_cpg_index) | build_where_tables.py, run_sample.py, stage_array_identify.py, stage_array_law.py, stage_metaa_atlas.py, stage_provisional.py, stage_q2_globe.py, stage_seq_atlas.py, stage_seq_values.py, wire_checks_owed.py, wire_checks_rows2.py |
| atlas_v21_plate.jpg | 2,498,564 | `61637dee0fd679b1` | - | no chain code |
| atlas_v21_uncertainty_plate.jpg | 1,457,449 | `46b0cbd44bc86c8b` | - | no chain code |
| cell_page_check_2026-10-18.csv | 5,332 | `3194d807c51f017f` | text table, 80 lines; header: cell,samples,studies,platforms,hw_median_atlas,hw_p90_atlas,hw_median_page,hw_p90_page,hw_median_map | no chain code |
| check_cell_pages.py | 2,364 | `b4c430e3468ddbdf` | - | no chain code |
| sky_maps_v21_synthetic.json | 160 | `26fc23649b583421` | JSON, keys: decode, one_value_per_chromosome_block, masked_where_unmeasured, pixels_filled, pixels_total, met | reference_globes.py, report_globe_v4.py, stage_seq_atlas.py |
| sky_v21_manifest.json | 588 | `424679b2047ae949` | JSON, keys: cells, sites, placed, without_position, nside, order, pixels, files, median_pixels_filled | no chain code |
| uncertainty_v21.json | 750 | `5528e34bb162991a` | JSON, keys: k, cells, scale, source, rule, median_spread, xy_median_spread | reference_globes.py |

</details>

</details>


## Methods and data credited

Landauer R. (1961) IBM J. Res. Dev. 5:183; the free energy of ATP hydrolysis in cells (measured band 53.5-61.7 kJ/mol; sources in the record); JCGM 100:2008 (GUM) for the uncertainty and the k = 2 ranges; the SI defining constants (2019).

