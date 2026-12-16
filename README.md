**IAMPerformance Inter-Domain Research Institute**

# IAMCell: Physics of Informational Fidelity & Metrology in the Methylome

IAMCell measures DNA methylation as what it physically is: not a static mark, but a dynamic record whose fidelity is held against constant loss and paid for in real time, in ATP at the cell's own temperature, the way a powered circuit holds its state. Its error and its cost are set by thermodynamics, not described by statistics after the fact.

We offer the field a physically derived reference scale for DNA methylation: an energy scale in units of k_BT whose fixed points (a lower bound, a reference point and an upper bound) are computed from the free energy of ATP hydrolysis and the cell's temperature, not set from control samples. Its values are traceable to the SI's defining constants and stated with their uncertainty, and each laboratory enters only through a measured calibration term. The scale follows from a candidate physical law, the foundation of the Informational Actualization Model; we call its application a physical metrology of the methylome. Most research focuses on location; ours focuses on performance. Where the field asks what and where, we ask how and why. Instead of only looking for answers in what has already been recorded, we are asking questions no one has asked before.

## Why this matters

**A record that has to be paid for.** Most of the field knows DNA methylation as marks that are written and then copied. Physics sees something more: a record that is lost continuously and restored continuously, paid for as it goes, the way computer memory is refreshed or a quantum bit is error-corrected. Landauer showed in 1961 that settling one bit costs at least *k*<sub>B</sub>*T* ln 2, and this was verified directly in 2012 (Bérut et al., *Nature* 483, 187). Jacobson showed in 1995 that the same thermodynamics, applied at horizons, yields Einstein's field equations as an equation of state (*Phys. Rev. Lett.* 75, 1260). IAM's Law, a candidate law of physics offered here for test, names the surface where the price is paid: for the cell, the chromatin at 310 K, with the coin of one ATP. *Established:* Landauer, Jacobson. *Candidate law:* IAM's Law. *Derived from it:* everything below.

**From comparing to measuring.** Because the record's running cost is fixed by physics, so are the marks on its gauge: the floor, the reference point and the ceiling come from ATP and temperature, not from a control group. One sample, read cell type by cell type, gets a distance from the reference point and from the ceiling, with its uncertainty. The field's four hard limits remain: the chemistry destroys the sample, bulk samples average cells together, single cells give sparse data, and the cell's own machinery is noisy. What changes is the comparison: a frozen snapshot is read against a derived steady state, not against other people. The noisy spread the field has learned to describe statistically is predicted from the start (maintenance error rate 0.0445 per site, 21.45 restores per loss, 3.07 *k*<sub>B</sub>*T* per held mark). The predicted efficiency, 14.6 % of each ATP, met the 14.7 % measured in cells.

**Both records on the chromatin surface.** The surface IAM's Law names, the chromatin, keeps two records at once: its methylation, and the packing of its DNA on nucleosomes. A paired-end sequencing read carries both: its methylation calls, and its two ends, where the DNA was cut between nucleosomes. From the same press of the button, IAMCell also reads the fragment channel: the fragment size profile (DELFI's short and long classes), the nucleosome footprint at open chromatin (Snyder's and Griffin's windows) and how sharply nucleosomes are positioned. Each is read with established geometry and organized by the law, in firm and loose regions split at the law's point l* = 1/e, and each cell's fragment pattern is checked against its methylation on the same molecules. That the positioning should blur as a region loosens is a lead these readings are built to test. The fragment channel needs an aligned paired-end BAM file; on a methylation-only file it says so and gives no number.

**What a researcher can do with it.** Run the one button on your own sequencing or array data. Check the result against the known-answer samples that ship with the chain, then against the derivation, which is open line by line. Every number in the output is tagged by how it is known: derived, measured, or established.


## Two uses of IAMCell

IAMCell has two uses. **Measuring a sample:** each cell is placed on the law's scale, its distance from 1 is read against the normal operating range, and the genes blocked on the unmethylated side are named, for early detection of departure. **Asking questions of the methylome itself:** because the law fixes the scale from physics, a question about how the record is kept becomes a measurement with an uncertainty rather than a comparison between groups, and anyone can ask it of their own data. Each page below is one question IAMCell has answered: the question, how it was answered, the result with its standing (derived, measured, or open), what it teaches, and where it may matter. See [what IAMCell has taught us](5_Explanatory_Supplement/what_we_learned/README.md), and [how each kind of sample is read](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md): every path a sample can take, each instrument in the order it runs, linked to its Handbook row.

## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading; whole-chain known-answer test in progress |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once (the reference laboratory's: 0.927) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars; real plasma runs in progress |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), coin flip ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
| **Partially methylated domains** | regions found by segmentation (hidden Markov models or tuned thresholds), a yes-or-no call | a continuous looseness for every domain, with the turning point at the constant 1/e from the law | the boundary is the same in every sample and every laboratory; a domain's state is a number, not a call | domain amount 0.2928 predicted, 0.291 measured blind |
| **Disorder in the methylation record** | methylation entropy and related scores, read against control samples; no expected value for a maintained cell | the expected disorder of a maintained cell is fixed by the law (steady-state maintenance error 0.04454), so the same counts become a distance on the scale | disorder read as departure from a known value, not as rank among samples | planted known-answer check met on molecules drawn on the law |
| **Telling person-to-person difference from counting noise** | replicate concordance across samples | split-half noise maps at every CpG (a cosmic-microwave-background method), separating the counting from the person | an uncertainty for each CpG that says how much is the person and how much is the measurement | built in the atlas (noise maps 1 and 2) |
| **Change within one person** | a sample compared with population ranges | the person's own share of variance (one sixth, from the double helix) cancels against the person's own cells and earlier samples | a person-specific width for change over time and for one organ against the person's other cells, narrower than between two different people (the person's sixth cancels) | width 0.096 to 0.088 on the planted check; false calls 4.3 %, planted organ caught 97.7 % |
| **Where in the genome the methylation departs** | differentially methylated regions called between groups of samples | one sample read against the law at each place, by region family and along single molecules, each place named | places found in one sample without a comparison group, including regions arrays cannot see | planted windows: 10 of 10 called, none false |
| **Whether one sample's maintenance is off** | a z-score against a matched control distribution | a z against the law's derived steady-state maintenance error, with the uncertainty from the sample's own molecules | an alarm for one sample with no control group | planted check: maintenance exact expectation reads 1.0002 ± 0.0046 on the law |
| **What keeping the methylation costs** | maintenance fidelity as a probability per site; DNMT1 processivity measured in vitro | the share of each ATP kept as hold, and the ATP coins paid per restored mark, each against the law's reference (0.1464; two coins per restore) | a sample's maintenance stated in energy and bits, at the cell's own temperature | share of each ATP kept as hold: 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Whether losses cluster along a molecule** | correlation between neighboring CpGs and read-level disorder, against other samples | losses on maintained molecules counted in pairs and runs against the exact count independent losses give each molecule | clustered loss (one failed pass) told apart from scattered loss, in one sample | planted clustering at 1.5 times: 10 of 10 windows called, none false |
| **Distance between methylation states** | differences in beta or M values against controls | the Fisher-Rao angle from the sample's state to the state the law predicts for its own cell mix, with a counting floor | a distance with a zero and a scale; on arrays, through the platform's measured transfer | a sample drawn on the law reads 1.004 ± 0.012 (arrays, planted) |
| **Seeing the whole methylome at once** | linear genome browsers and circular plots | an equal-area map of the genome (HEALPix, from cosmic-microwave-background analysis), every region weighing the same | one sample's departures from the law compared pixel for pixel with the law or with the same person's earlier sample | built; the Globe's planted checks met |
| **Reading tissues** | tissues or cell types compared with each other | every Law Sphere reading repeated for each tissue family against the same law | a family that departs is seen departing from the law, not from the other families |  |
| **Methylation arrays** | normalization, then beta or M-value differences against controls | the law's levels carried onto each array platform through its measured response (probe design, dye bias), so an array reading can be placed on the same scale as sequencing | array and sequencing samples on one scale | array transfer, distance and globe built and checked on planted arrays; the test on purified-cell arrays is planned with its bars written |
| **The uncertainty of a result** | p-values and false discovery rates for group differences | an expanded uncertainty (k = 2) on each reading, as in measurement science, traceable to the SI's defining constants through k_B and N_A | a result that can be stated, reproduced and audited like any physical measurement | every reading carries its interval; the measured range of ATP free energy (53.5–61.7 kJ/mol) is carried into the law's numbers (maintenance error 0.0393–0.0449) |

*Current practice as described in:* Bell et al. 2011; Landau et al. 2014; Burger et al. 2013 (MethylSeekR); Feng et al. 2014 (DSS); Gorski et al. 2005; Johnson et al. 2007 (ComBat); Wang et al. 2025 (ComBat-met); Laird et al. 2004; Fu et al. 2010; Moss et al. 2018 (meth_atlas); Loyfer et al. 2023 (UXM); Xie et al. 2011.


</details>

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

## Terms used here

<details><summary><b>Show: Terms used here</b></summary>


IAMCell uses the field's words wherever the field has one. Where the idea is new, it keeps its own word, defined here with the field's nearest term.

| Term | Meaning | Field's nearest term |
|---|---|---|
| **the coin (M)** | the free energy of one ATP counted in units of k_BT at the cell's temperature: M = ΔG_ATP / (N_A k_B T) = 20.94. Every fixed point of the scale follows from it. | ATP free energy of hydrolysis, ΔG_ATP / RT |
| **steady-state maintenance error (ε)** | the chance that a maintained methylated CpG reads unmethylated at steady state: the balance of losses against restores, ε = 1/(1 + g/f) = 0.04454, from M alone. | related to, but not the same as, the per-division maintenance (copy) error measured from hairpin bisulfite data |
| **restore** | one maintenance event that puts back a lost methyl mark; it costs one SAM, two ATP-equivalents. | maintenance methylation (DNMT1-UHRF1) |
| **restore balance (g/f)** | restores per loss at a site: 21.45 for a maintained site. | none (new) |
| **domain looseness (l)** | a measured number for each domain: the share of its CpGs that are not maintained. A site's hold turns over at l* = 1/e, a constant of the law, not a fitted cutoff. | PMD (partially methylated domain), which the field calls by segmentation as a yes/no; the domains past 1/e are the field's PMDs |
| **loose share (L)** | the share of a sample's or cell type's CpGs that sit in loose domains (past 1/e). | PMD fraction (from segmentation) |
| **floor** | the least error a single ATP can buy, 1/(1 + e^M) ≈ 8 × 10⁻¹⁰; below it a cell cannot keep its identity. | none (new) |
| **reference point** | the value 1 on the scale: the level a maintained record must read, computed from M, not taken from control samples. | none; the field compares with control samples |
| **ceiling (full surface)** | every identity site at a coin flip: the most writing a cell's record can carry. Right of the reference point means more writing. | none (new) |
| **equations of state** | the relations that fix what a continuously paid record must read: a driven steady state, not equilibrium. | none (new) |
| **power-system terms** | operating range, rating, load, power factor and angle are used beside the field's terms because the record behaves like a driven grid, paid continuously, with losses and restores. | none (analogy) |
| **instrument** | a measurement procedure that returns a value traceable to a physical reference, with its uncertainty (the metrology sense); IAMCell's readings and scores are each made by one. | tool, pipeline step |
| **the Deconvolver** | IAMCell's reference-based deconvolution: which cell types' DNA is in the sample and in what shares, with 95 % intervals, from the atlas's 74 purified cell types (sequencing) or 79 (arrays). | reference-based cell-type deconvolution |
| **maintenance reading** | a cell's steady-state maintenance error read against IAM's Law, as a ratio: 1 at the reference point, left of 1 less writing, right of 1 more. | maintenance error rate, against control samples |
| **de novo reading** | a cell's writing at sites it keeps unmethylated, read against IAM's Law the same way. | de novo methylation rate |
| **methylation entropy reading** | the disorder of a cell's methylation at its identity sites, read against IAM's Law. | methylation entropy |
| **clustering reading** | whether departures from the law gather in particular regions of the genome rather than spread evenly. | differentially methylated regions |
| **operating range** | the band around 1 within which a reading on the law falls for a person without disease: twice the combined uncertainty of the sample's own measurement and the person-to-person spread. | reference interval |
| **laboratory term** | one number per laboratory that places its libraries on the law's scale, measured once on that laboratory's own non-cancer samples. | batch correction |
| **the Information Sphere** | a map of the genome's units that differ between cell types, laid out so that units behaving alike sit close together; each sample is drawn on it. | none (new) |
| **the Globe** | every CpG of the genome on one equal-area map of the sphere (HEALPix), so samples and cell types can be compared site for site. | genome browser track |
| **the Locator** | names where along the genome a departure sits: the region, the nearby genes and the CpG-island context. | region annotation |
| **self-tare** | an array's own fixed sites, which every cell type holds alike, used to put its levels on the reference arrays' scale. | normalization |
| **the one button** | the single command that reads a sample from intake to report. | pipeline run |



</details>

### IAMCell by the numbers

Counted from the chain's code at each release ([details in the Handbook](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#numbers)).

- **The code:** 116 modules; 1,493 functions plus 167 inner helpers; 23,469 lines of code and 4,353 lines of in-code documentation; 126 planted checks, each a sample with a known answer the chain must recover.
- **What goes in:** 90 options of the one button, 5 routes into it, and 215 reference files, each linked to the instruments that read it.
- **What comes out:** 404 reportable results, 312 on the sequencing route and 152 on the array route (some on both). By kind: 76 identification, 191 readings on IAM's Law, 51 locations, 13 fragment readings and 73 meter and calibration results; 23 of them come from options. Beside them, 263 settings and run details.
- **What is described:** 201 instruments and tools; 49 pieces of IAM's Law.

## The equations of state of the methylome

DNA methylation is not a static record: it is a continuously paid operation, governed by the laws of thermodynamics and by a candidate law of physics, IAM's Law. From two exact SI constants, the cell's temperature and the free energy of one ATP, the law gives the equations of state of this paid record. In brief:

- **The coin:** M = ΔG_ATP / (N_A k_B T) = 20.9405 thermal kicks per ATP at 310.15 K.
- **The floor:** 1/(1 + e^M) = 8.047e-10, the best fidelity one coin can buy.
- **The hold:** 21.45 restores per loss for a two-coin restore, so a maintained CpG holds 95.55 % (maintenance error rate 0.04454): the reference point.
- **The price of fidelity:** 3.066 k_BT = 7.91 kJ/mol holds each mark, 14.6 % of each coin (measured 14.7 %); the other 85.4 % is dissipated as heat.
- **The neighborhood:** a site's hold turns over at domain looseness (the share of a domain's CpGs not maintained; see Terms used here) 1/e = 0.3679.
- **The unmethylated side:** ln D = 4.066 at the turning point; a stray mark at about 1 call in 59.
- **The ceiling:** every identity site at a coin flip (1/2), the full surface.
- **The person:** one sixth (0.1667) of person-to-person variance, from the double helix's three states.
- **The restore balance:** 0.3489, between 1/3 (nothing lost) and 2/3 (a coin flip).



<details><summary><b>What knowing the equations of state lets you do</b></summary>


*The methylome is a continuously paid record: a live, driven system, like a power grid, in which every mark is restored against loss at a price set by the cell's energy. Knowing its equations of state lets you:*

1. **Read one sample without a control group.** The reference point, floor and ceiling come from the free energy of ATP and the cell's temperature, so your answer does not move with the controls you happened to choose. *(the hold, the floor, the ceiling)*
2. **Compare laboratories, platforms and years on one scale.** A laboratory enters as one measured term, the same for every cell type, so sequencing and arrays, your laboratory and another, meet on one physical scale. *(the coin; the laboratory term)*
3. **Score every cell in a blood draw, not just the mixture.** Each cell type found in plasma is read on the law at its own neighborhood, including cell types for which no reference cohort exists anywhere. *(the neighborhood, the unmethylated side)*
4. **See direction, not just abnormality.** A reading is more writing (toward the ceiling) or less writing (toward the floor), with its distance from the reference point and its distance to the ceiling. *(the gauge)*
5. **Ask why the methylome sits where it does, not only where.** Why a maintained site holds 95.5 %, why islands stay clear (a stray mark about 1 call in 59), why partially methylated domains begin at 1/e: segmentation thresholds become constants. *(the hold, the unmethylated side, the neighborhood)*
6. **Put an energy on fidelity.** 3.07 k_BT holds each mark, 14.6 % of every ATP: methylation connects to metabolism (ATP state, methyl-donor supply) as a cost you can compute. *(the price of fidelity)*
7. **Follow one person over time with a narrower band than between people.** One sixth of person-to-person variance is the person's own, from the double helix; it cancels when a person is compared with themself, so a change is judged against a narrower range than a comparison between two different people (for two samples, five thirds of W² instead of two W²; still wider than one sample against the law alone, since both samples carry their own five sixths). *(the person)*
8. **Run it the way an operator runs a grid.** Operating ranges, a power factor and an angle to the law, a restore balance between 1/3 and 2/3, a load against the ceiling: a cell's record monitored against its ratings, not against its neighbors. *(the restore balance)*
9. **Put an uncertainty on every number.** Each reading carries its counting band and the person-to-person width (GUM practice), so a real change can be told from noise.
10. **Rebuild it yourself.** Every equation ships with its full derivation and a script that recomputes it; every instrument with known-answer tests you can run.


Every equation, its derivation, the measured inputs and why they are measured, all derived constants and law functions, and where the equations meet measurement, and how they meet Einstein's field equations through the same first law at a surface: [the Reference Scale release](2_reference_scale/README.md).

> ### New to the field: all four releases
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **A reference scale for DNA methylation derived from physics**: three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at a coin flip).
> - **One sample measured on that scale, with no control samples**: one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term.
> - **Each cell found in plasma scored on the law at its own looseness**: after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls.
> - **The person's sixth: within-person readings with a derived person share of 1/6**: one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell.
> - **The angle to the law (Fisher-Rao angle), its power factor and its fidelity**: places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way.
> - **Balanced-ratio null channel (symmetrical components)**: splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares.
> - **Restore balance and its two fixed points (one third and two thirds)**: every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at a coin flip, one restore per loss.
> - **Reading the genome the arrays cannot see**: the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million.
> - **HEALPix equal-area pixelization** *(from cosmic-microwave-background analysis)*: places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person.
> - **pseudo-C_ℓ power spectrum of a masked map (MASTER)** *(from cosmic-microwave-background analysis)*: measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome.
> - **Minkowski functionals** *(from cosmic-microwave-background analysis)*: describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative).
> - **monopole and dipole removal** *(from cosmic-microwave-background analysis)*: measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones.
> - **noise covariance** *(from cosmic-microwave-background analysis)*: describes how person-to-person differences are correlated between neighboring genomic windows, so that a reading does not count one correlated block as many independent sites.
> - **constrained internal linear combination (cILC)** *(from cosmic-microwave-background analysis)*: a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly.
> - **a reference published as a full posterior (CosmoMC / NUTS practice)** *(from cosmic-microwave-background analysis)*: the array atlas is released as a full posterior: the mean, interval and donor spread of every cell type at every site, and 100 posterior draws, so any downstream reading carries the reference's own uncertainty.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **One calibration term per laboratory, measured once by role**: the field removes batch effects against control samples (e.g. ComBat); the difference: a single named calibration term against a physics reference is new in form.
> - **Birth marks: each cell type's identifiers graded by how uniquely they name it**: the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); the difference: grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new.
> - **The Locator: where the writing departs, read four ways and named**: the field calls differentially methylated regions between groups of samples, against controls; the difference: reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new.
> - **half-mission difference maps and split-half null tests** *(from cosmic-microwave-background analysis)*: the field has split-sample reproducibility; the difference: the per-CpG noise maps are the CMB form.
> - **foreground masks and templates** *(from cosmic-microwave-background analysis)*: masking sex chromosomes and SNP-affected probes is standard practice; the difference: the template treatment of the plasma background is the CMB form.
> - **stacking** *(from cosmic-microwave-background analysis)*: aggregate profiles exist; the difference: weighted stacking for detection is the CMB form.
> - **residual null tests and jackknife** *(from cosmic-microwave-background analysis)*: jackknife errors are standard statistics; the difference: null tests of a fit's residual are the CMB form.
> - **cross-check of independent experiments** *(from cosmic-microwave-background analysis)*: the field compares methods on the same samples; the difference: a per-cell discordance reading is the CMB form.
> - **end-to-end simulations** *(from cosmic-microwave-background analysis)*: the field uses in silico mixtures; the difference: full end-to-end simulation of the instrument is the CMB form.
> - **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** *(from cosmic-microwave-background analysis)*: Bayesian deconvolvers exist (e.g. decemedip, 2025); the difference: the bounded near-zero interval read from the full posterior is the CosmoMC form.
> - **Fisher-matrix identifiability (Fisher forecasting)** *(from cosmic-microwave-background analysis)*: the field notes collinear references; the difference: the Fisher-forecast form is cosmology's.
> - **signal-to-noise at a given depth (the observer's sensitivity at a given integration time)** *(from cosmic-microwave-background analysis)*: the field selects markers by effect size (Loyfer et al. 2023, credited); the difference: dividing by noise separated into person and counting at a stated depth is the observer's form.


</details>

## The four releases

| Folder | Release | Record |
|---|---|---|
| [`1_atlases/`](1_atlases/README.md) | **IAMCell Atlases**: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays | published |
| [`2_reference_scale/`](2_reference_scale/README.md) | **IAMCell Reference Scale**: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature | in preparation |
| [`3_deconvolution_suite/`](3_deconvolution_suite/README.md) | **IAMCell Deconvolution Suite**: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit | in preparation |
| [`4_fidelity_suite/`](4_fidelity_suite/README.md) | **IAMCell Fidelity Suite**: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA | in preparation |
| [`5_Explanatory_Supplement/`](5_Explanatory_Supplement/README.md) | **IAMCell Documents**: the Instrument Handbook, the inputs and reference files, and what IAMCell has taught us | |

## IAMCell in numbers

Counted from the instrument's code and outputs at commit d6eb597 each time the documents are built.

| | Count |
|---|---:|
| Instruments and tools | 201 |
| Pieces of IAM's Law | 49 |
| Reportable results | 404 |
| &nbsp;&nbsp;&nbsp;On the sequencing route | 312 |
| &nbsp;&nbsp;&nbsp;On the array route | 152 |
| &nbsp;&nbsp;&nbsp;Identification | 76 |
| &nbsp;&nbsp;&nbsp;Readings on IAM's Law | 191 |
| &nbsp;&nbsp;&nbsp;Locations | 51 |
| &nbsp;&nbsp;&nbsp;Meter and calibration results | 73 |
| &nbsp;&nbsp;&nbsp;Fragment readings | 13 |
| &nbsp;&nbsp;&nbsp;From options | 23 |
| Planted checks | 126 |
| Options of the one button | 90 |
| Routes into it | 5 |
| Reference files | 215 |
| Settings and run details | 263 |
| Modules | 116 |
| Public functions | 1,049 |
| Lines of code | 23,469 |

## Published data (Zenodo)

| Record | DOI | What it holds |
|---|---|---|
| Atlas_IAMCell v3 | [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829) | the human methylation atlas at one CpG per pixel on IAM's Law: 28,217,448 CpGs, 74 cell types, every layer the instrument reads (inventory in 1_atlases) |
| Sequencing Atlas molecule files | [10.5281/zenodo.24518180](https://doi.org/10.5281/zenodo.24518180) | the molecule files (.pat) of the 205 atlas libraries the sequencing atlas was built from |
| IAM-Atlas v2.1 (array atlas) | [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999) | the fitted array atlas for 450K and EPIC arrays (also in 1_atlases) |
| IAM-Atlas v2.1 posterior draws | [10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688) | the array atlas fit's full outputs, 100 draws per block |
| IAM's Law and Order (the book) | [10.5281/zenodo.23151068](https://doi.org/10.5281/zenodo.23151068) | the book: the law from the cosmic horizon to the cell |
| IAM Sequencing Atlas and noise maps (earlier version) | [10.5281/zenodo.24051846](https://doi.org/10.5281/zenodo.24051846) | superseded by Atlas_IAMCell v3 |
| IAM Sequencing Atlas Globe textures v1.1 | [10.5281/zenodo.24029332](https://doi.org/10.5281/zenodo.24029332) | the Globe's sky textures, 58 cell types |
| IAM-Atlas v2 (array atlas, earlier version) | [10.5281/zenodo.23325865](https://doi.org/10.5281/zenodo.23325865) | superseded by v2.1 |
| Repository archive | [10.5281/zenodo.24008693](https://doi.org/10.5281/zenodo.24008693) | an archived copy of the development repository |

## Stages of identification and measurement, beside Planck and the CMB

<details><summary><b>Show: Stages of identification and measurement, beside Planck and the CMB</b></summary>


Planck could measure temperature differences of a few millionths of a kelvin across the cosmic microwave background because it calibrated on a signal whose size is known from physics (the dipole from the spacecraft's known velocity), built its noise model from its own data splits, found sources by their own signatures, separated the sky into physical components, validated every source independently, and only then measured. IAMCell follows the same order, for the same reason: each stage needs the one before it.

What makes this possible here is that the methylome also has a signal known from physics. IAM's Law fixes what every maintained CpG must read, from the free energy of one ATP at the cell's temperature: 95.55 % held at the reference point, the unmethylated side's stray level, the floor and the ceiling. No control samples set these values.

This is not stochastic information theory. There, a methylation pattern is a static code described by probabilities fitted to samples, and "normal" is whatever the controls show. Here the record is a continuously paid, driven steady state: every mark is lost and restored at a thermodynamic price, so each level is the operating point of a dynamic process, computed from physics. Statistics enters only where it belongs, to measure the noise and the uncertainty around points the physics has already fixed. The table says, row by row, which part of each stage rests on the derived law, which on measurement, and which on statistics.

**The order, and why.**

1. **Stage 0, Build the instrument once.** Every sample is read against the same reference, built once.
2. **Stage 1, Mask.** Calibrating on CpGs whose one-half comes from an allele or a sex chromosome would bias the line.
3. **Stage 2, Calibrate on physics.** The calibration needs clean CpGs (stage 1); every later stage needs calibrated levels.
4. **Stage 3, Noise model.** The noise is measured on calibrated levels; detection and separation need it as their weights.
5. **Stage 4, Detect.** Candidates are found by their own signatures before any fit, so the fit cannot invent them.
6. **Stage 5, Separate the components.** The separation needs the weights (stage 3) and the candidates (stage 4).
7. **Stage 6, Validate.** A cell is kept only when evidence independent of its fitted share supports it.
8. **Stage 7, Measure.** Only confirmed cells are measured, through the same masks, calibration and noise.

| Stage | Item | Planck / CMB counterpart | Purpose | Rests on | In the Handbook |
|---|---|---|---|---|---|
| 0 | Reference level at every CpG, for every cell type | the Planck Sky Model: a physical model of each component | Why here: every reading needs a reference level fixed before any sample is seen. Why invented: Planck built a physical sky model so components could be separated by physics, not fitted from the data being tested. | IAM's derived law: each level from one ATP's free energy at 310 K and the cell's own layout; the layout is measured | [AT03](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03), [AT01](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) |
| 0 | Noise maps: donor halves and read halves, and the person-to-person variance | half-mission and half-ring noise maps | Why here: errors must reflect real person-to-person and read noise. Why invented: data splits give the noise directly from the data, without trusting a model of the instrument. | measured on the atlas's libraries; their difference is the person term | [AT05](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05), [AT06](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [AT07](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) |
| 0 | Covariance along the genome | the noise covariance matrix | Why here: neighboring CpGs depart together, so independent-site errors are too small. Why invented: correlated noise inflates false detections unless its covariance is in the error budget. | measured | [AT08](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 0 | Brilliance and birthmarks (each cell's identifying CpGs and their weight) | the source templates and beam | Why here: each cell needs identifying CpGs whose weight is known. Why invented: a source's expected shape (template, beam) is what a matched filter looks for. | measured | [AT09](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09), [AT10](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) |
| 0 | Masks (sex chromosomes, chrM, allelic sites) | the Galactic and point-source masks | Why here: sites where a one-half level does not mean the law's coin flip would bias calibration. Why invented: the Galactic plane is too bright to calibrate on and is masked first. | genome annotation | [AT16](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) |
| 0 | Domains, unmethylated regions (UMRs), DNA methylation valleys and unique runs | regions of the sky map | Why here: domains and runs are where cells differ in how they keep their record. Why invented: the sky is read in regions with different physics. | the domain boundary is IAM's derived law (1/e); the runs are measured layout | [AT11](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11), [AT12](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 0 | The Globe's pixels (one address per region, the same for every sample) | HEALPix pixelization | Why here: every sample is mapped onto the same addresses, so places can be compared. Why invented: HEALPix gives equal-area pixels so every part of the sky is treated alike. | geometry | [T02](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02) |
| 0 | Simulation set and known-answer runs: planted samples drawn from the atlas and the law, read end to end to measure the pipeline's bias and coverage | the FFP10 end-to-end simulations (they validate the pipeline and calibrate its errors; they are not run on each map) | Why here: the pipeline's bias and coverage are measured on samples with known answers. Why invented: FFP10 validated Planck's pipeline end to end before the real data were trusted. | IAM's derived law plus measured layout | [AT21](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) |
| 1 | Masks applied to the identifying CpGs, before calibration | the Galactic plane masked before calibration on the dipole | Why here: masks must act before the calibration that would be biased by them. Why invented: Planck masked the Galactic plane before calibrating on the dipole. | genome annotation | [AT16](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Platform calibration line (the null channel): level read = a + b x the law's level, on CpGs every cell holds alike | gain from the orbital dipole, whose size is known from physics | Why here: the laboratory's offset and gain, and the plasma background, are read on a signal the law fixes, before any cell is named. Why invented: the orbital dipole, known from the spacecraft's velocity, gives a calibration independent of the sky. | IAM's derived law gives the expected levels on those CpGs; a and b are measured in the sample itself | [B07](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT24](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Calibration certificate: offset, gain, unmethylated admixture and the held-call loss ratio, each with its error | the calibration uncertainty budget | Why here: every later error carries the calibration's uncertainty. Why invented: a calibration is only usable with its uncertainty budget. | measured | [B07](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT04](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) |
| 3 | The sample's own noise from its two read halves, with a null test | half-ring difference maps and null tests | Why here: the sample's own noise weights every marker, and the null test checks the noise model. Why invented: half-ring differences measure noise directly and expose anything that is not noise. | statistics (counting) | [AT06](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 3 | Person-to-person spread in each CpG's weight | the noise model's sky-signal term | Why here: markers that vary between people must weigh less. Why invented: the sky signal itself is a noise term for a component it is not. | measured | [AT05](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) |
| 3 | Covariance along the genome in every interval (block bootstrap) | noise covariance in the error budget | Why here: intervals must carry the correlation along the genome. Why invented: correlated noise must be in every error bar. | statistics | [AT08](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 4 | Each cell detected by its own stacked evidence, independent of its share | matched filtering (Mexican-hat wavelet) for compact sources | Why here: a cell must be seen by its own evidence, not only by its share. Why invented: matched filtering finds compact sources by their expected shape. | statistics, on levels the law fixes | [B19](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27), [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 4 | Look-elsewhere control over all 74 cell types | false-detection control in the source catalogs | Why here: testing 74 cell types invites false detections by chance. Why invented: false-detection control keeps a catalog's reliability known. | statistics | [B02](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02), [T20](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20) |
| 4 | Reliability by injection: the fitted mixture redrawn at the sample's own read depth | Monte Carlo quality assessment by injecting sources | Why here: how often a cell at this share and depth would be found. Why invented: injecting sources into the real maps measures completeness and reliability. | statistics, on the law's model of this sample | [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | The Deconvolver on the law's levels, with an unknown-cell column | Commander: components with physical spectra | Why here: shares are separated on the law's levels with an unknown-cell column for unmodeled writing. Why invented: Commander separates components with physical models. | IAM's derived law levels; the fit is statistics | [B13](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13), [B01](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01), [B10](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10), [B21](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) |
| 5 | A second method beside it (unconstrained inverse-variance solution) | NILC beside Commander | Why here: a second method with different assumptions shows the answer does not hinge on one method. Why invented: NILC needs no model of the other components. | statistics | [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | Confidence map: CpGs the named cells cannot explain | Commander's chi-square confidence mask | Why here: markers the named cells cannot explain are where an unnamed writer shows. Why invented: the chi-square mask removes pixels where the model breaks down. | statistics | [B33](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33), [B06](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) |
| 5 | The Globe's departure map in the fitted shares | the residual map | Why here: regions departing from the law in the fitted shares. Why invented: the residual map shows what the model leaves. | IAM's derived law (the expected point per region) | [G05](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05), [G01](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01) |
| 6 | Faint shares read with the bounded posterior: detected, or an upper limit | CosmoMC's bounded intervals (the banana) | Why here: faint shares near zero need a detection or an honest upper limit. Why invented: bounded posteriors respect a physical wall. | statistics | [B03](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) |
| 6 | Cells the data cannot separate, reported together | degenerate components and Fisher directions | Why here: lineage relatives may be inseparable on the markers. Why invented: Fisher analysis reports what the data can separate. | statistics | [B04](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) |
| 6 | Witness: birthmarks stacked with brilliance weights | stacking | Why here: an independent witness from CpGs the call did not use. Why invented: stacking detects sources too faint to see singly. | statistics with measured weights | [B19](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) |
| 6 | Witness: the cell's matched filter (constrained ILC) | constrained ILC | Why here: a same-marker check with a different method. Why invented: constrained ILC recovers one component and nulls others. | statistics | [B05](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) |
| 6 | Witness: the cell's own unique runs and valleys | the source's own pixels | Why here: a present cell must show at its own unique runs and valleys. Why invented: a source must appear in its own pixels. | IAM's derived law levels | [B28](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28), [AT12](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 6 | Witness: molecules read by origin | none | Why here: molecules carry which marks sit together, which levels lose. Why invented: no counterpart; this is information a map does not carry. | IAM's derived law levels per molecule | [B12](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) |
| 6 | Witness: the law's numbers name the cell type (law fingerprint) | none | Why here: the cell's rates on the law name its type by how it runs, not where. Why invented: no counterpart. | IAM's derived law | [AT26](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26), [B20](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) |
| 6 | Witness: each molecule assigned over the present cells, and fragments on aligned read inputs | a second frequency band | Why here: fragments are a separate physical channel. Why invented: a second frequency band sees a source through different physics. | measured fragment physics | [B12](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12), [AT28](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) |
| 6 | Witness: sibling markers that separate it from a cell of its own lineage | none | Why here: lineage relatives are separated at the markers that tell them apart. Why invented: no counterpart. | statistics, on the atlas's measured levels | [B14](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) |
| 6 | Witness: the call on two disjoint halves of the identifying CpGs (evidence family 2) | half-mission and half-ring maps; jackknife null tests | Why here: a cell's presence must be carried by both halves of its markers, not by chance in a few. Why invented: data split in time give independent noise, so a real signal shows in both halves. | statistics, on the law's levels | [B35](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) |
| 6 | Witness: the Information Sphere's angle with and without the cell, outside the call's markers (family 3) | the change in chi-square when a component is removed from the sky model | Why here: a genome-wide test on a different metric, from data the call never read. Why invented: a component is kept only when the data demand it, not because an extra parameter improves the fit. | IAM's derived law (expected state) with statistics (jackknife) | [B36](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) |
| 6 | Witness: the restore balance on the cell's own molecules (family 3) | a source confirmed by its physical signature (the thermal SZ spectral shape) | Why here: reads how the record is kept, not where its marks sit. Why invented: a signature only the source's physics produces tells it from noise. | IAM's derived law | [B37](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) |
| 6 | The evidence-family rule: family 1 must hold, and family 2 or 3 must back the cell | catalog validation and reliability classes | Why here: same-marker tools agree even on false cells; only independent evidence confirms. Why invented: a catalog is useful only when each entry's reliability is known. | statistics (decision rule) | [B38](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) |
| 6 | Every tool's finding for each candidate cell, side by side, grouped by family | the comparison of Commander, NILC, SEVEM and SMICA | Why here: shows the researcher which tools agree and whether the agreement is independent. Why invented: agreement across methods with different assumptions is the test of robustness. | statistics (comparison) | [B39](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) |
| 6 | Arrays: the same order and family rule with the witnesses an array can give (masks, call, marker halves, birthmarks at probes, the Sphere on probes) | the same pipeline run on a different instrument (LFI beside HFI) | Why here: array results must rest on confirmed cells like sequencing results. Why invented: running one validated pipeline on each instrument makes their results comparable and states each instrument's limits. | statistics, on the atlas's measured levels | [B41](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) |
| 6 | Witness: the nucleosome footprint at the cell's own unmethylated runs (family 3; BAM inputs) | calibration on the brightest source and confirmation at an independent band | Why here: confirms or refutes each called cell from nuclease protection, with no methylation involved. Why invented: a detection confirmed in a band with different physics cannot share the first band's noise or systematics. | statistics, on measured runs | [B42](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) |
| 7 | Each confirmed cell scored on IAM's Law, through the same masks, calibration and noise | photometry through one common mask and noise model | Why here: each confirmed cell is scored through the same masks, calibration and noise. Why invented: photometry through one common mask and noise model keeps fluxes comparable. | IAM's derived law sets the reference point, floor and ceiling; statistics sets only the error bars | [B16](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16), [B17](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17), [F03](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f03) |
| 7 | The whole sample as a summary line | the full-sky power spectrum | Why here: one line for the whole sample, never the answer. Why invented: the power spectrum summarizes the whole sky. | IAM's derived law | [F07](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f07) |
| 7 | Every flagged place side by side, named with its genes | multi-frequency cross-identification of sources by position | Why here: most readings are also locators; places flagged by several readings, named with their genes, are leads to where an unnamed writer is. Why invented: independent detections at one position, matched to a known catalog, identify what is there. | IAM's derived law (each flag) with statistics | [B40](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) |
| 7 | Fragment places: footprint blocks and size bins in the table of flagged places | independent observables mapped and cross-matched by position | Why here: the fragment channel gets the same gene-named places as the other readings. Why invented: places flagged by independent physics are the strongest leads. | statistics, on measured runs | [B43](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) |

"IAM's derived law" means the value comes from physics (one ATP's free energy at the cell's temperature), not from samples. "Measured" means read once on the atlas's purified cells. "Statistics" means noise, uncertainty and decision rules around those values.



</details>

## What the chain reads, and its instruments

Each section opens with a click. Every table is generated from the same records as the SOP and the [IAMCell Instrument Handbook](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md).

<details><summary><b>What the chain can read</b></summary>

#### Sample data

| Option | Takes | What the chain does with it | What it cannot give |
|---|---|---|---|
| `--grn` | the array's green-channel raw file (IDAT, .gz allowed), given with --red: Illumina EPIC v1, EPIC v2 or 450K, read from the file's header | EPIC v1 and 450K: Stage 0 custody, detection and control-probe checks, Stage 1 calibration (methylprep 1.7.1, pinned manifests); EPIC v2: the same detection limits (SeSAMe's pOOBAH) and the same control-probe checks, calibration by SeSAMe, replicate probes averaged onto EPIC v1 names; then every array reading on the IAM-Atlas v2.1 sites the array carries | 450K covers fewer of the atlas's sites; the coverage gate states how many. Arrays carry no molecules: the molecule readings (counter, coupling, run lengths, origin) do not apply |
| `--red` | the array's red-channel raw file (IDAT, .gz allowed), given with --grn | as --grn | as --grn |
| `--betas` | a table of methylation values per array site (CSV: site id, value) read as an array sample; the Deconvolver and every array reading run on it | every array reading on the values as given | no custody or control-probe checks (no raw files); the calibration that produced the values is the provider's |
| `--pat` | a molecule file of a bisulfite or enzymatic sequencing library (wgbstools .pat or .pat.gz, hg19 CpG numbering): every molecule with its CpG pattern | every sequencing reading: intake and sex from chrX/chrY, the Deconvolver on Atlas_IAMCell v3, each cell scored on IAM's Law, the whole-sample count read by origin, the Law Sphere, the Locator, regions, the window reader | no fragment ends or lengths (give --fragment-bam beside it for the fragment family) |
| `--geo-pat` | a GEO sample accession (GSM...) whose molecule file is fetched and read as --pat | as --pat | only samples GEO publishes as .pat files |
| `--geo-dir` | where --geo-pat files are written (default: a temporary folder) | - | - |
| `--bam` | an aligned bisulfite or enzymatic sequencing BAM (bwa-meth or Bismark), given with --ref-fasta; the chain counts the molecules itself | as --pat, plus the fragment family from the same file when it is paired-end, and the conversion rate from non-CpG cytosines | - |
| `--ref-fasta` | the indexed reference FASTA the --bam was aligned to | - | - |
| `--assembly` | the genome build of --bam (hg19; mm10 is read for counts only) | - | - |
| `--fragment-bam` | an aligned paired-end BAM of the same library as --pat, read only for fragment ends and lengths (size profile, nucleosome footprint, positioning sharpness, and their check against the Deconvolver's shares); with --bam that same file is read | the fragment family | - |
| `--coverage` | a per-CpG methylation file: Bismark coverage (.cov), a CpG table (chrom, position, methylated, all reads) or a bedGraph of levels | every reading made from per-CpG counts: the Deconvolver, regions, the globes, the residual sky | the molecule readings (counter, coupling, run lengths, origin): the file keeps no molecule linkage; the report says so |
| `--coverage-format` | the --coverage file's format: auto (read from its first line), bismark-cov, cpg-table or level-bedgraph | - | - |
| `--genome` | the genome build of --coverage positions: hg19, or hg38 (moved to hg19 with the UCSC chain) | - | - |
| `--cpg-bed` | the hg19 CpG dictionary (CpG.bed.gz of the aligner index release hg19-bwameth-index-v1); needed with --coverage (or IAM_CPG_BED) | - | - |
| `--alignment-qc` | a JSON from the alignment step with its conversion rate and duplicate fraction, read by intake | - | - |
| `--seq-beta` | a .beta file of per-CpG counts (hg19 CpG numbering), or CALL.bw,COV.bw, a GRCh38 bigWig pair of per-CpG levels and coverage: read as the sample's values at IAM-Atlas v2.1's sites; every reading but those that need molecules (Maintenance reading, the counter); with --seq-values N, sites with fewer than N reads have no value | turned on by the one button itself | - |

#### About the sample

| Option | What it is |
|---|---|
| `--specimen` | what the sample is (whole blood, buffy coat, plasma, serum, tissue, sorted cells, ...); picks the route only, never the cell: the Deconvolver decides what is in it |
| `--sex` | declared sex (F or M), optional; when given it is compared with the sample's own sex chromosomes, otherwise the sample's sex is recorded |
| `--age` | declared age in years, optional; recorded, read by no stage |
| `--id` | the sample's name in the report and bundle |
| `--patient-id` | an already-hashed identifier of the person; a cleartext one is hashed here |
| `--covariate` | a phenotype or covariate recorded with this run, repeatable (for example --covariate cohort=X); recorded, read by no stage |
| `--covariates` | a JSON object of covariates, merged with any --covariate |
| `--array-type` | the declared array type (EPIC_v1, EPIC_v2, HM450); omit to take it from the IDAT header |
| `--seq-chemistry` | the chemistry of the sequencing input (bisulfite or enzymatic conversion) |
| `--seq-cell` | the cell type of a sorted or isolated sequenced sample, when known; otherwise the Deconvolver's main cell is used, never the specimen's words |
| `--cell-panel` | the cells the Deconvolver splits the sample into: 'atlas' (every cell type of the reference atlas: Atlas_IAMCell v3 for sequencing, IAM-Atlas v2.1 for arrays) or 'blood' (the six blood cells) |
| `--metaa-atlas` | the cell Methylation entropy reading reads on an array sample (an IAM-Atlas v2.1 cell name, e.g. monocytes), against that cell in IAM-Atlas v2.1 on the self-tared values; without it a sorted or isolated sample's Methylation entropy reading reads the cell the Deconvolver found most of; recorded as set by the operator |

#### An earlier sample of the same person

| Option | What it is |
|---|---|
| `--prior-betas` | the values of an earlier array of the same person (as written by --save-betas), given with --prior-bundle, for the difference map |
| `--prior-bundle` | the bundle of that earlier sample; the difference is refused unless both carry the same identifier hash, array type and pipeline |
| `--prior-pat` | a molecule file of an earlier sample of the same person or specimen, for the genome globe's comparison |
| `--prior-geo-pat` | the same as --prior-pat, fetched from GEO |
| `--prior-name` | what the earlier file is, as the globe names it |

#### Outputs

| Option | What it is |
|---|---|
| `--out` | the report (HTML) to write; the researcher and plain PDFs are written beside it |
| `--bundle` | where to write the bundle (JSON): every stage's output |
| `--no-bundle` | do not write the bundle beside the report (it is written by default) |
| `--ledger` | append one row per run to this JSONL ledger (default: evidence_ledger.jsonl beside the report) |
| `--intake-log` | append intake and integrity records here |
| `--manifest-dir` | write the immutable per-sample manifest here |
| `--save-betas` | also write the sample's calibrated array values (after the detection mask) as cpg_id,beta (.parquet or .csv) |
| `--globe-blocks-out` | save the Globe's score per block of 10 neighboring sites (kept for pooling across samples) |
| `--q2-counts-out` | save the maintenance counter's raw tallies, stamped with the counter's fingerprint (kept for re-reading without the molecules) |
| `--law-counts-out` | save the sample's per-unit molecule counts and its shares (what --build law-sphere-sweep and law-sphere-fit read) |
| `--law-sphere-out` | save the Law Sphere's per-unit layers |
| `--explorer-spec` | also write the report globe's layers as a Globe Explorer spec (JSON) |
| `--banner` | a statement printed at the top of the report and both PDFs (for example that a change was planted into the sample for a test) |

#### Run controls

| Option | What it is |
|---|---|
| `--workers` | processes used to count --bam |
| `--q2-positions` | the hg19 CpG positions file (hg19_cpg_positions.npz; or IAM_Q2_POSITIONS): the counter also tallies the maintenance error by CpG density |
| `--sesame-rscript` | the Rscript of an environment with Bioconductor sesame, for EPIC v2 arrays (default: Rscript on the PATH, or METHYLPHYS_SESAME_RSCRIPT) |
| `--no-territories` | skip the region readings |
| `--no-locator` | skip the Locator (where the sample changed, place by place) |
| `--no-info-sphere` | skip the information sphere |
| `--no-prefetch` | run each molecule pass on its own, one after another, instead of side by side (results are identical; uses less memory) |
| `--no-intake` | skip Stage 0 (recorded in the report as skipped) |
| `--seq-values` | with --pat: also make a value at each IAM-Atlas v2.1 site from the molecules (methylated calls over calls, sites with at least MIN_CALLS calls; stage_seq_values.py), so the readings that take values read the same run the molecule readings read; the one button sets 1 for a molecule file |
| `--thin` | for tests: read a seeded thinned copy of --pat, each molecule kept with this probability (stage_seq_values.thin_pat), so a deep sample stands in for a shallow one; every reading reads the thinned copy; recorded and shown in the banner |
| `--plant` | for known-answer tests: plant a constructed loss of CELL's pattern (an IAM-Atlas v2.1 cell) in an array's values after Stage 1, before every reading (stage_metaa_atlas.plant); in a mixed specimen the loss is scaled by CELL's share as the Deconvolver reads it on the unplanted values; every report and bundle says PLANTED (bundle key 'planted') |
| `--allow-partial-genome` | skip the genome-coverage intake check, for a sample that covers part of the genome on purpose (a single-chromosome test sample); recorded in the bundle |
| `--plant-ends` | for known-answer tests: on a .pat input, at each molecule's outermost call a C read as T with probability END_CT and a T read as C with END_TC, and at every call a C read as T with ALL_CT (stage_seq_values.plant_ends); the banner says PLANTED |
| `--seq-trim-ends` | on a .pat input: leave out the N outermost CpG calls at each end of every molecule before any reading (library chemistry at read ends; stage_seq_values.trim_pat); recorded |

#### Measurements by role (readings that need a measurement no sequencing file carries)

| Option | What it is |
|---|---|
| `--hairpin-pairs` | double-stranded (hairpin-linked) pairs at held CpGs: columns nM, nH, nU (both, one, no strand marked) and optional x (looseness); without it the dyad triple is not available |
| `--nascent` | a pulse-labeled nascent-strand time course at held CpGs: columns hours, meth, calls, x; without it the copy-timing lag is not available |
| `--cycle-hours` | the measured cell-cycle time in hours; without it the lag's share of held loss is not read |
| `--cycle-hours-se` | the standard uncertainty of --cycle-hours |
| `--donor-ratio` | the measured SAM/SAH ratio of the sample's tissue; without it the methyl-donor pressure is not available |
| `--donor-ratio-se` | the standard uncertainty of --donor-ratio |
| `--lambda-bam` | the same reads aligned to the lambda spike-in genome alone, for the conversion meter on lambda |
| `--lambda-fasta` | the lambda genome FASTA (NC_001416.1) for --lambda-bam |

#### Builders (tools; no sample is read)

| Option | What it is |
|---|---|
| `--build` | build a reference or a reference picture instead of reading a sample (see the --build-* options) |
| `--build-about` | with --build info-globe: the explanation beside the picture |
| `--build-input` | with --build: the input file (a level matrix for info-sphere; a per-CpG table for seq-table) |
| `--build-groups` | with --build info-sphere: JSON {name: [site ids]} of site groups |
| `--build-random` | with --build info-sphere: random groups per named group (default 500) |
| `--build-out` | with --build: where the built file is written |
| `--build-samples` | with --build: the samples list or the table's FORMAT:GENOME:CPG_BED |
| `--build-cell` | with --build: the cell's name |
| `--build-block` | with --build seq-atlas: the block of hg19 CpGs, 0-based, end excluded |
| `--build-name` | the atlas's name on a picture built from --build-input |
| `--build-construction` | with --build info-sphere: the construction used |
| `--build-mix` | with --build constructed-draw: atlas tissues added and their shares (test material only) |
| `--build-depth` | with --build constructed-draw: reads per site in each half |
| `--build-with-mk` | with --build seq-deconv-ref: keep the megakaryocyte column |
| `--law-counts` | with --build law-sphere-sweep or law-sphere-fit: the run's saved counts (its shares), with --pat |
| `--law-vary` | with --build law-sphere-sweep or law-sphere-fit: the run-time input varied and its range, KEY=LO:HI:N |
| `--law-vary-cell` | with --law-vary share=LO:HI:N: the cell whose share is varied |
| `--genome-region` | with the genome globe: CpGs per region (default 1000) |
| `--count-only` | with --pat: record Stage Q2's count (held losses and their opportunities) even where Stage Q0 stops an Maintenance reading reading; for building reference tables and for samples outside the atlas (cell lines, other species) |
| `--count-genome` | with --count-only: the genome the .pat file was made on (recorded) |
| `--count-tiles` | with --count-only: also write the held losses tile by tile (2,000 consecutive CpGs per tile, in two independent halves of the molecules) |
| `--count-sites` | with --count-only: also count the held losses only at a named set of CpGs, by Stage Q2's own rules (stage_q2_selfref.count_pat_sites): a cell's Methylation entropy reading identity sites (e.g. neutrophils), islands (the islands region, loss and stray-mark sides), or epitoc2 (the mitotic clock's 163 CpGs and 25 CpGs either side); a comma list counts each set from the same file |

</details>

<details><summary><b>Specimen routes</b></summary>

No specimen is refused for its type. Each word below was sent through the intake's own functions when this text was built.

| Specimen word | Route |
|---|---|
| whole blood | whole blood |
| buffy coat | buffy coat |
| PBMC | cellular mixture |
| plasma | cell-free DNA |
| serum | cell-free DNA |
| cfDNA | cell-free DNA |
| cell-free DNA | cell-free DNA |
| liquid biopsy | cell-free DNA |
| urine cfDNA | cell-free DNA |
| CSF cell-free DNA | cell-free DNA |
| urine | cellular mixture |
| saliva | cellular mixture |
| buccal swab | cellular mixture |
| stool | cellular mixture |
| CSF | cellular mixture |
| bone marrow | cellular mixture |
| tissue | cellular mixture |
| tumor | cellular mixture |
| biopsy | cellular mixture |
| FFPE tissue | cellular mixture |
| cell line | cellular mixture |
| cultured cells | cellular mixture |
| sorted CD8 T cells | named cell |
| isolated neutrophils | isolated neutrophils |
| sperm | cellular mixture |
| unknown | cellular mixture |
| (none given) | cellular mixture |

</details>

<details><summary><b>How a sample gets to the one button</b></summary>

| Route | Takes | Where | What it does | Machine | Note |
|---|---|---|---|---|---|
| split_align | FASTQ in SRA (by run accession) | .github/workflows/split_align.yml with Biological_Physics/MethylPhys/doors/data/DEV_ERASE_01/erase_gh.sh | reads fetched in blocks from SRA (fastq-dump), aligned by bwa-meth to hg19 + lambda + pUC19 on up to 20 GitHub machines (the index streamed from the release hg19-bwameth-index-v1 and checked against its SHA256SUMS), duplicates marked, molecules written as .pat per chunk and merged (merge_pats.py), then read once by the one button | GitHub, up to 20 machines; a 30-60 GB run in a few hours | takes SRA run accessions; the one button then reads the merged molecule file |
| cov_read | published per-CpG tables (Bismark .cov, CpG tables) | .github/workflows/cov_read.yml with a committed job script | the hg19 CpG dictionary taken once from the index release (checksum verified), each table written onto the chain's CpG numbering and read by the one button, one sample per job | GitHub | now also the one button's own --coverage option |
| geo_pat | GEO molecule files | .github/workflows/geo_pat.yml; the one button's --geo-pat | the .pat file fetched from GEO by accession and read as --pat | GitHub (the researcher's own fork) or the researcher's own machine | - |
| my_samples | IDAT pairs in a repository folder | .github/workflows/my_samples.yml | each IDAT pair in the folder read by the one button | GitHub | to update: it still offers same-run control references (the retired tare) and names older specimen words |
| own_machine | any input, whole genome | the researcher's own machine or their own cloud account | Atlas_IAMCell v3 downloaded from Zenodo and checked by atlas/tools/fetch_atlas_v3.py (one command), then the one button | about 25 GB of disk for the sequencing atlas, 16-32 GB of memory | arrays need only IAM-Atlas v2.1, which is in the repository |

</details>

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

<details><summary>Atlas_Law_Calibration: each library's law calibration (laboratory terms) (3 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 401 | `b88a220b3a7f3def` | - | stage_atlas_layers.py, stage_iamcell_atlas.py, wire_checks.py |
| atlas_law_calibration_v1.json | 18,471 | `19e4ba91351a5333` | JSON, keys: laboratory_terms, columns, version | build_atlas_calibration.py, stage_atlas_layers.py |
| atlas_law_calibration_v3.json | 12,610 | `080060f0b9067621` | JSON, keys: version, laboratory_terms, columns | build_atlas_calibration.py, stage_atlas_layers.py |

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
| README.md | 423 | `9a405001b466564b` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| README.md | 843 | `8dbbd47e614ae525` | - | stage_iamcell_atlas.py, wire_checks.py |
| detection_panel_v3.json | 552,100 | `30b3f774a286859e` | JSON, keys: markers, blood_ref, foreign_ref, blood_columns, noise_floor, not_detectable. version v3; built 2026-09-27 | toolkit_foreign_detection.py |
| iamatlas_celltype_markers_v0_2.json | 200,311 | `e63d518f7cb08656` | JSON, keys: artifact_id, source_atlas, source_sha256, selection_method, selection_criterion, algorithm_provenance, n_top_per_celltype, n_celltypes, celltype_to_class, H_min_by_class, build_date, build_session ... | no chain code |
| iamatlas_celltype_markers_v0_3_TRIAL.json | 353,405 | `76b8f82a2b3da578` | JSON, keys: markers_by_celltype, report. version v0_3_TRIAL; built 2026-09-22 | no chain code |
| percell_exclusivity_v0.json | 20,373 | `bdbd8c3431f7dba6` | JSON, keys: entries | no chain code |
| twin_family_thresholds_v1.json | 1,258 | `ac7163ee1aaddfa7` | JSON, keys: twin_r, cross_source_r, cross_source_low_coverage, cross_source_high_coverage, min_separating_loci, sep_delta, min_celltype_coverage, n_celltype_markers_per_celltype. version v1; built 2026-09-27 | stage_atlas_u3.py, stage_comp_methods.py |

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
| cell_gauge_marks_v1.json | 5,221 | `f7071161476c8efe` | JSON, keys: book, floor, normal, breach, full_surface, left_region, right_region, direction_entry, normal_by_instrument, reading, misreading, forbidden ... | report_v3.py, report_v4.py |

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
| readings_v1.json | 51,805 | `13914c9213bf33d6` | JSON, keys: version, families, readings, sha256_12 | stage_iamrcell.py, wire_checks.py |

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
| README.md | 1,081 | `b08d2ac4014e05a9` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| intake_thresholds_v1.json | 1,479 | `58f7e6073e8f2a5c` | JSON, keys: call_rate, detection, bead, bisulfite_conversion. version v1; built 2026-09-27 | run_sample.py, stage_0_intake.py |
| intake_thresholds_v2.json | 3,761 | `c0941e5a58d2f95f` | JSON, keys: call_rate, detection, bead, bisulfite_conversion, hybridization, extension. version v2; built 2026-10-21 | run_sample.py, stage_0_intake.py |

</details>

<details><summary>Lab_Correction: conversion correction (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| conversion_ref_v1.json | 18,014 | `47f42efae9065084` | JSON, keys: q_ref, libraries, skipped, q_p05, q_p95, q_mean, q_sd, basis, by_library | stage_conv_corr.py, wire_checks_owed.py |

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
| README.md | 1,032 | `4a5c007c4f3d1b49` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| README.md | 625 | `01de8c678d7ce9e9` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| report_text.json | 50,100 | `5b23a921f67adf48` | JSON, keys: intro, sections, sequencing | report_v4.py |

</details>

<details><summary>Runtime Matrices: trace detection panel (1 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| trace_detection_panel_v1.json | 2,685,457 | `c660883f2e077102` | JSON, keys: thresholds, addresses, class_means, class_sds | cmb_tools.py, stage_2c_trace_detection.py |

</details>

<details><summary>Seq_Atlas: the sequencing atlas v1.x: held, floor and input references, Methylation entropy reading reference, deconvolution reference, half and donor counts, Law Sphere and noise columns (66 files)</summary>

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
| deconv_reference_mk_dev.parquet | 1,480,171 | `99dc316337834ded` | table: 5,799 rows x 117 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | stage_metaa_atlas.py, stage_seq_atlas.py |
| deconv_reference_v1.json | 504 | `19fa391c2f1fab82` | JSON, keys: cells, sites_with_all_cells, markers, per_cell, sd_floor, left_out, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| deconv_reference_v1.parquet | 1,469,647 | `167fd67da0641383` | table: 5,699 rows x 115 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | stage_metaa_atlas.py, stage_seq_atlas.py |
| floor_sites_v1.json | 477 | `f2495f1653475f43` | JSON, keys: rule, cells, sites, by_side, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| floor_sites_v1.parquet | 744,339 | `ec4ab241a03463df` | table: 46,947 rows x 3 columns (probe, cpg, side) | stage_metaa_atlas.py, stage_seq_atlas.py |
| held_reference_v1.json | 8,110 | `0ada27780229572d` | JSON, keys: cells, tiles, output, samples_file, command, label | stage_seq_atlas.py |
| held_reference_v1.parquet | 25,370,374 | `e16235966f95a8a3` | table: 14,133 rows x 629 columns (chrom, tile, adipocytes/iso, adipocytes/opp, adipocytes/iso_dA, adipocytes/opp_dA, adipocytes/iso_dB, adipocytes/opp_dB ...) | stage_seq_atlas.py |
| input_floors_v1.json | 328 | `11234269d2895f6d` | JSON, keys: inputs, output, command, label | stage_seq_atlas.py |
| input_floors_v1.parquet | 7,853 | `6a78fee8eddd61ac` | table: 156 rows x 5 columns (gsm, cell, half, floor, calls) | stage_seq_atlas.py |
| README.md | 1,026 | `58fe108b0ac46e38` | - | stage_iamcell_atlas.py, wire_checks.py |
| positions.npz | 3,004,213 | `03f7cd47c8169ceb` | arrays: unit (237850,), X (237850, 3) | report_globes.py, run_sample.py, stage_law_sphere.py, stage_seq_atlas.py, stage_where_shape.py |
| seq_sphere_ref_part1.parquet | 9,625,010 | `36e92831b3e7c65b` | table: 59,463 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part2.parquet | 9,593,853 | `3f7951f9b1e41249` | table: 59,463 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part3.parquet | 9,652,321 | `80db37c151093eea` | table: 59,462 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| seq_sphere_ref_part4.parquet | 9,670,339 | `a95aefd21a15d600` | table: 59,462 rows x 121 columns (unit, kind, top_type, region, direction, adipocytes/level, adipocytes/held, aorta endothelium/level ...) | stage_law_sphere.py |
| type_positions_v1.json | 5,552 | `0c2c149538293fdb` | JSON, keys: about, basis, types, version | report_globes.py |
| units.npz | 144,396 | `e202f6d8875bad50` | arrays: isl_first (27718,), isl_last (27718,), block (1,), n_cpg (1,), n_islands (1,) | build_where_tables.py, report_globes.py, run_sample.py, stage_law_sphere.py, stage_metaa_atlas.py, stage_seq_atlas.py, stage_where_shape.py |
| unused_islands_v1.json | 54,806 | `43ea322c9a9f2123` | JSON, keys: about, version, basis, units, off_array, atlas_stray_by_type, atlas_calls_by_type | run_sample.py |
| README.md | 255 | `b70311b0aeed6f66` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_donor_counts_v1.parquet | 12,776,758 | `bf326f8664ac127f` | table: 905,266 rows x 7 columns (cell, probe, cpg, gsm, half, m, n) | stage_seq_atlas.py |
| README.md | 250 | `3e9971e01a417bb8` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_half_counts_v1.parquet | 5,543,063 | `14b1d5097404cd2e` | table: 326,633 rows x 7 columns (cell, probe, cpg, mA, nA, mB, nB) | stage_seq_atlas.py |
| README.md | 1,548 | `157c632282e6ca83` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_inner_reference_t3.json | 447 | `99437d38429270ac` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_t3.parquet | 5,538,290 | `d07f46168f37facc` | table: 326,553 rows x 8 columns (cell, probe, cpg, meth_inner, reads_inner, meth_end, reads_end, donors) | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_v1.json | 670 | `de96764c6e347231` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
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
| README.md | 1,332 | `4871c91bc95b7360` | - | stage_iamcell_atlas.py, wire_checks.py |
| build_variant_mask.py | 3,697 | `4c246e116feef5b1` | - | no chain code |
| variant_cpg_mask_v1.npz | 3,126,818 | `d433cada07d68b99` | arrays: cpg_index (2139228,) | stage_q2_selfref.py |

</details>

<details><summary>Where: the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py) (30 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 7,416 | `17ee8fa6081da41b` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| README.md | 27,271 | `e8a20ddf405a4639` | - | build_chain_sequence.py, stage_iamcell_atlas.py, wire_checks.py |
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

<details><summary><b>Instruments</b></summary>

<details><summary>Intake, meters and calibration (27)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Sample intake checks (file, genome build, conversion, coverage, duplicates) | Gates every bisulfite sequencing file before methylation calling: it confirms the file is readable end to end, on the hg19 build the atlas expects, adequately bisulfite-converted and covered, and carries a known specimen label, so no cell in plasma is deconvolved or scored on IAM's Law from a broken | NONE | in use |
| Genetic sex from the molecules | Reads the sample's genetic sex from the share of methylation calls on chrX and chrY against the autosomes, so a sample swap or mislabel is caught before any CpG is deconvolved or scored. | NONE | in use |
| Per-chromosome CpG coverage | Reports, chromosome by chromosome, what share of annotated CpGs received at least one bisulfite call, so coverage gaps are seen before per-CpG methylation calls on that chromosome are trusted for deconvolution and scoring. | NONE | in use |
| Read depth (calls per CpG, per unit) | Counts the sequencing calls behind each CpG and behind each Law Sphere unit, so thin coverage is flagged before a unit is handed to IAM's Law for scoring. | NONE | in use |
| Conversion correction to the reference's scale (to_ref) | Rescales a sample's unmethylated-site readings linearly onto the atlas's own non-conversion scale, so differences in bisulfite conversion between a laboratory and the atlas libraries do not bias deconvolution or level comparisons. | CALIBRATION | in use |
| Bisulfite non-conversion rate (CpH, lambda spike-in) | Measures the bisulfite non-conversion rate from CpH calls or a lambda spike-in, so false methylation calls from incomplete conversion are flagged or corrected before any CpG, PMD or entropy reading is trusted. | CALIBRATION | in use |
| Sequencing T>C error rate | Measures the sequencer's own T>C miscall rate at reference-T positions, the instrument noise floor that would otherwise mimic a methylated CpG call. | CALIBRATION | in use |
| Islands meter (library false-call floor) | Reads the library's own false-methylation floor at CpG islands that no atlas cell type methylates, so incomplete conversion, mapping error and DNA damage can be corrected before a sample is compared with the law's reference level. | CALIBRATION | in use |
| Pile-up mask | Withholds from the metering set any unit whose calls run more than ten times the sample's own median depth, since such pile-ups come from repeats or collapsed regions and do not stand for a single CpG locus. | STATISTICS | in use |
| M-bias / read-end damage | Compares lone unmethylated calls at molecule ends with those further in, catching end-repair and over-conversion artifacts that mimic demethylation, so a damaged library is still read but never trusted as a reference library. | STATISTICS | in use |
| Variant guard (common-variant CpG mask) | Checks every locator place against a catalog of common variants that destroy or create a CpG and marks hits as probable variants (or drops them), so genetics is not read as a methylation change in deconvolution or scoring. | NONE | in use |
| Split-half reproducibility (noise-corrected) | Splits a file's reads into two independent halves and compares their per-CpG methylation estimates against the counting floor set by depth, telling whether apparent CpG-to-CpG variation exceeds read-depth noise. | STATISTICS | in use |
| Laboratory term (instrument calibration to the law) | Places each sequencing laboratory's methylation readings on IAM's Law scale with one fixed calibration term per laboratory, the same for every cell type it measures, so cfDNA deconvolution output and each cell's score are read against the same law whichever laboratory produced the data. | CALIBRATION | in use |
| Genome build and sex chromosomes | Rejects any file not on hg19 and calls sex from X/Y ratios so that chrX and chrY CpGs are scored on their own tracks, never pooled with the autosomes or each other, ahead of every methylation reading. | NONE | in use |
| Counting band | Gives each reading the counting band that comes from a finite number of covered CpG opportunities, so a thin-coverage cfDNA read is never reported with the confidence of a deeply covered one and every score and deconvolution step carries that band forward. | STATISTICS | in use |
| Reference integrity and provenance | Checks every reference genome, CpG manifest and annotation file by SHA-256 against the run manifest and refuses the run if any is missing or changed, so no methylation call is made against the wrong coordinates. | CALIBRATION | in use |
| Counter transfer (the counting map's bend) | Measures how the chain's own counting rules (the 80% held threshold and the 60-unit looseness window) bend the law's slope and intercept on the way to a reading, so that bend is backed out before a counted domain-looseness reading is scored against the law and is not blamed on the cell. | CALIBRATION | in use |
| Depth dilution correction (regression dilution of fitted slopes; attenuation correction after Spearman, errors-in-variables theory per Fuller 1987) | Corrects slopes fitted against neighborhood looseness for regression dilution, dividing by a reliability ratio computed from each window's counting variance, so bare-side and held-side readouts reflect the underlying relation rather than how deeply the sample was sequenced. | STATISTICS | in use |
| CpG-density standardization | Re-weights the steady-state maintenance error measured in each CpG-density class onto one fixed standard mixture, so the shift that comes only from short cfDNA fragments landing in denser CpG stretches is removed before a plasma reading is set against the reference level. | CALIBRATION | in use |
| Atlas column calibration flag | Tags each atlas column that sits off the law's reference level for a stated reason (purity, donor condition, 5hmC content) and carries that tag into every deconvolution result or per-cell score that names that atlas cell type. | CALIBRATION | in use |
| Library purity rule for coefficients | Admits only libraries at purity 0.85 or above into the calibration of coefficients read across a cell type's libraries, and extrapolates the remainder to purity 1, so the reference tables carry the single-cell-type coefficient rather than one diluted by other cells. | STATISTICS | in use |
| Calibrated uncertainty of each share | Makes each cell type's share, its error and its 90% interval in a Deconvolver read come from the same called-cell refit, by block resampling over CpG blocks and posterior draws, so the interval stated for a plasma cell share is calibrated to that share. | STATISTICS | in use |
| Plasma all-bare-site background (fully written fragments, unowned by any atlas cell) | Measures the background of fully written (fully methylated) plasma cfDNA fragments at CpGs that every atlas cell keeps unmethylated, and its donor-to-donor spread, so it can be carried as its own term and removed before bare-side scoring of cells in plasma. | CALIBRATION | in use |
| Array dye bias, background and probe-type normalization | Corrects raw array IDAT intensities for dye bias, optical background and the Type I/Type II probe-chemistry offset (noob plus probe-type normalization) before any beta value is computed, so array methylation levels sit on a common scale for later scoring. | CALIBRATION | in use |
| Array probe and sample quality | Holds an array sample at intake unless its file integrity, bisulfite-conversion, hybridization and extension control probes, detection p-values, bead counts and at least 80% coverage of the reference CpGs all clear their thresholds, so array beta values are trusted only when the CpG signal can be to | STATISTICS | in use |
| Copy overdispersion (read-half phi) | Measures the sample's own overdispersion of methylation calls from two independent halves of its reads, so every Deconvolver fit, jackknife error and sampler uses the scatter actually present in that run rather than an assumed inflation factor. | STATISTICS | in use |
| Metering uncertainty of every whole-sample reading (counting, and genome-block resampling) | Gives every whole-sample reading its own uncertainty from this run, so each reading's operating range can be drawn, an exceedance told from counting, and no reading printed bare. Added after the line-by-line report audit found 53 measured readings with no uncertainty. | STATISTICS | in use |

</details>

<details><summary>Atlas layers (38)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Per-CpG methylation level, atlas layout (74 cell types) | This is the atlas itself: the per-CpG methylation level of each of 74 reference cell types after library-purity cleaning. It supplies the addresses on which every cell in a cfDNA sample is identified by deconvolution and then read on IAM's Law. | CALIBRATION | in use |
| Methylation state per CpG (methylated / unmethylated / intermediate) | Sorts every CpG in every reference cell into the law's three states (methylated and held, unmethylated, or loose) by comparing the read counts with the law's fixed levels, so that no cutoff is fitted per class. Every per-cell score, deconvolution and summary downstream is built on this call. | DERIVED | in use |
| Reference methylation level per CpG | Gives the methylation level each CpG should read at its reference point, computed from the cost of a hold and the domain looseness around the CpG rather than from a control cohort's mean, so that a single plasma or tissue read can be placed against its own reference level. | DERIVED | in use |
| Laboratory-term calibration of the held-CpG methylation level | Divides each laboratory's departure from full methylation at held CpGs by that laboratory's own named term, so that readings are placed against the law's reference rather than against an averaged set of control samples, and the offset stays visible as one number per laboratory. | CALIBRATION | in use |
| Biological variability per CpG (donor-to-donor) | Measures how much the methylation level at each CpG genuinely differs from donor to donor once read-sampling noise is subtracted, which sets the width of the operating range around the law's reference level so that a real exceedance is not mistaken for person-to-person spread. | CALIBRATION | in use |
| Read-half noise per CpG (counting) | Splits each library's reads into two random halves and compares the half-to-half difference at each CpG with the exact counting variance, so that finite-depth sampling scatter is not read as real heterogeneity, stray writing or epipolymorphism. | STATISTICS | in use |
| Borrowed noise for thin cells | Assigns an operating-range width to cell types too thinly sampled to split into halves, by borrowing the median split-half variance of better-sampled cell types matched on class, methylation-level decile and PMD versus non-PMD region, so that rare lineages in a cfDNA mixture can still be scored. | CALIBRATION | in use |
| Covariance of person differences along the genome | Measures how far along the genome people's departures from the reference level stay correlated (from 1 to 100 CpGs apart), so that errors on summed or binned CpGs (domains, PMDs, deconvolution scores) use the real covariance instead of assuming independent sites. | CALIBRATION | in use |
| Marker informativeness per CpG (brilliance) | Scores every CpG for every cell type by the gap between that cell and all others divided by person-to-person plus counting noise, so that the most informative CpGs carry the identification of each cell in a mixture. | MEASURED LAYOUT | in use |
| Cell-type-specific markers (identifiers) | Finds the CpGs where exactly one cell type is methylated, or exactly one is unmethylated; these are the addresses the deconvolution and the per-cell scores read. | MEASURED LAYOUT | in use |
| PMDs and HMDs (loose and highly methylated domains) | Gives each CpG its domain looseness (the share of loose CpGs around it) and marks domains looser than the law's reference looseness 1/e as PMDs; the law's domain term reads this value at every CpG. | DERIVED | in use |
| Unmethylated regions and DNA methylation valleys (unmethylated runs) | Maps each cell type's runs of unmethylated CpGs and the runs unique to one cell type; the unique runs are where a cell's own de novo strays and its share in a mixture are read. | DERIVED | in use |
| Genomic region (CpG island context) | Places each CpG in its island, shore, shelf or open-sea region and marks the CpGs unmethylated in every classed cell, which form the reference set for the plasma background template. | CALIBRATION | in use |
| Array probe coverage | Records which CpGs the HM450K and EPIC arrays actually probe, so that a law reading absent on an array is known to be outside the manifest rather than missing from the reference level. | NONE | in use |
| Fragment-length windows | Groups CpGs that one cfDNA fragment of nucleosome length can carry together, so that fragment-level readings (per-read patterns, cell of origin) know what a single molecule can show. | NONE | in use |
| Masks | Sets aside CpGs that would mislead a reading: sex chromosomes, mitochondrial DNA, and sites near one half because of the two alleles (imprinting or allele-specific methylation), which the law would otherwise read as a coin flip. | STATISTICS | in use |
| Problematic regions set aside (ENCODE Blacklist v2) | Short reads pile up, or cannot be placed uniquely, in a few hundred regions of the genome: around centromeres and telomeres, in satellite repeats and in recently duplicated blocks. There a sample shows departures that belong to the reads, whatever the assay. On the first real plasma read, 17 of the  | STATISTICS | in use |
| Plasma background | Models the fully methylated fragments plasma carries at CpGs every reference cell keeps unmethylated, so that this background is removed before any cell's unmethylated-side score is read in plasma. | DERIVED | in use |
| Per-cell reference | Supplies, at the CpGs where only one cell type is unmethylated or methylated, the law's levels for every other cell, so that this cell's own maintenance error and de novo rate can be read inside a mixture. | DERIVED | in use |
| Laboratory-split map | Maps where a second laboratory's reading of the same cell type departs from the atlas beyond counting and person noise; a uniform shift is that laboratory's term, and a regional pattern would call for a per-region calibration. | CALIBRATION | in use |
| Simulation set (synthetic plasma) | Builds synthetic plasma samples with known shares and scores from the atlas and its noise maps, and reads them through the whole chain to check that every share and score is recovered within its uncertainty. | STATISTICS | in use |
| Packaging and deposit | Fixes how the atlas's per-CpG layers are chunked into Parquet files and deposited with per-file sha256 hashes, so that every downstream product can be rebuilt and verified rather than read from partial, unverifiable slices. | NONE | in use |
| Constitutively methylated background | Identifies the CpGs every cell type keeps methylated; each call there is unmethylated with probability set by the laboratory term times the law's steady-state maintenance error, so they read the maintenance error of whatever DNA is present without needing to know its cell. | DERIVED | in use |
| Atlas dictionary (one entry per cell type) | Holds one entry per cell type: its PMD fraction, its methylated, unmethylated and loose shares, and its two nearest relatives; the per-cell scores take each cell's L and kappa from here. | NONE | in use |
| Law fingerprint per library | Reads each reference library on the law with the same chain that reads a sample, so that every atlas cell type has its own readings on the law's scale; tested, these readings are set by the cell type and name the cell well above chance. | DERIVED | in use |
| Signal stacking with brilliance weights | Adds the evidence for one cell type over all its markers, weighting each by its informativeness, so that a cell present at a small share in a cfDNA mixture becomes visible. | DERIVED | in use |
| Fragment channel: size, footprint, fuzziness | Reads cfDNA fragmentomics beside methylation (the short-to-long ratio, the nucleosome footprint at open chromatin and the sharpness of nucleosome positioning), split by PMD and HMD. | NONE | in use |
| Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler) | Fits the array atlas as a Bayesian hierarchical model (Markov chain Monte Carlo, No-U-Turn sampler), giving each cell type at each array CpG a posterior level with its interval and each source study its own offset, so array deconvolution and scoring carry the reference's uncertainty. | STATISTICS | in use |
| IAM-Atlas v2.1: per-site level of 79 cell types (the array reference) | - | CALIBRATION | in use |
| IAM-Atlas v2.1: the 95 % range of every reference value | - | CALIBRATION | in use |
| IAM-Atlas v2.1: donor spread per site (the next person, not only the average) | - | CALIBRATION | in use |
| IAM-Atlas v2.1: convergence certificate and observation count at every value | - | CALIBRATION | in use |
| IAM-Atlas v2.1: the site table and its genome keys | - | CALIBRATION | in use |
| IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere) | - | CALIBRATION | in use |
| IAM-Atlas v2.1: sex-chromosome sites | - | CALIBRATION | in use |
| IAM-Atlas v2.1: the measured line from array levels to sequencing levels | - | CALIBRATION | in use |
| IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing | - | CALIBRATION | in use |
| IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure) | - | CALIBRATION | in use |

</details>

<details><summary>Deconvolution toolkit (46)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3) | Splits a mixed sample, such as plasma cfDNA, into the share of DNA from each cell type with an error on every share, so that a change in mixture is never read as a change in a cell's operating point. It runs before any cell type is scored on the law: identify by address first, then score by performa | DERIVED | in use |
| The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1) | Deconvolves a bulk array sample into the shares of each blood or atlas cell type at the atlas marker CpGs (non-negative least squares against reference profiles), answering which cells are present before each one is scored on IAM's Law. | CALIBRATION | in use |
| Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2) | Brings the array route to the same identification order and evidence-family confirmation as sequencing, so per-cell readings on arrays rest on confirmed cells. | IAM-Atlas v2.1 (measured on purified cells) | in use |
| Array composition (constrained internal linear combination) | Separates an array sample into its component cell types by weighting probes to isolate each type (needlet internal linear combination), answering which cells are present before each is scored. | STATISTICS | in use |
| The array's own calibration line (offset and gain before the call) | Puts every array on the reference's own level scale before any cell is named, so the platform's offset and gain are removed as the instrument's and never taken up by a cell. | CALIBRATION | in use |
| Cell-type detection call with false-discovery control (Benjamini-Hochberg q) | Decides which of the atlas's 74 searched cell types can be called present in a deconvolved sample, using a two-error bar per type and Benjamini-Hochberg false-discovery control so that types are not reported present by chance across a many-type search. | DERIVED | in use |
| Small-share credible interval | Gives a 5-95 % credible interval, bounded at zero, for a cell type whose share sits near the edge of the simplex, so that rare contributors to cfDNA are called or excluded on an honest one-sided range rather than a mean plus or minus a standard deviation. | DERIVED | in use |
| Lineage-level fraction (cell types the reference cannot separate) | Pools cell types whose reference signatures are too correlated to separate into one lineage and reports the lineage's combined share of cfDNA, so that downstream scoring rests on a share the data can actually resolve. | DERIVED | in use |
| Cell-type-specific matched filter (signal of one cell, nulling its close relatives) | Extracts one cell type's methylation signal from a cfDNA mixture with a filter built to have unit response to the target cell and null response to its named siblings and to the instrument's offset, using the full covariance of the mixture. | DERIVED | in use |
| Deconvolution goodness of fit (residual, unexplained signal) | Checks, unit by unit, whether the fitted cell-type mixture explains the observed methylated and unmethylated counts, splitting the residual into the part inside the atlas span and the part outside it, so that a sample carrying a cell type, PMD pattern or epipolymorphism the atlas lacks is caught bef | DERIVED | in use |
| Platform calibration line (offset and gain of methylation levels) | Converts a sequencing run's reported methylation level into the true methylated fraction through an offset and a gain, pinned on a channel blind to CpG and cell identity, so that maintenance, de novo or TET activity cannot confound the calibration and every downstream reading starts on true units. | CALIBRATION | in use |
| Sample identity / purity check (declared cell type vs measured) | Compares the cell type declared on the sample sheet with the dominant type and family the Deconvolver finds, catching a mislabeled, swapped or contaminated sample before its readings are compared with any reference level. | NONE | in use |
| Joint unknown component (reference-free extra column in cfDNA deconvolution) | Adds one reference-free column to cfDNA deconvolution, solved jointly across many plasmas, so that DNA from a cell type the atlas lacks is captured as its own share and profile instead of biasing the shares of known types. | STATISTICS | in use |
| Read-level cell-of-origin assignment (each cfDNA fragment's cell) | Assigns each cfDNA fragment a probability of having come from each candidate cell type, combining the type's prior share with how well the fragment's own CpG calls match the type's reference pattern, so that each cell type's pool of molecules can later be scored on its own. | DERIVED | in use |
| Methylation-level deconvolution with physics-based reference channels | Deconvolves a mixed or cfDNA sample using two physics channels beside the methylation levels: the law's maintenance error at each cell's methylated CpGs and the law's stray level at its unmethylated CpGs, so the fit uses what each molecule class should look like under the law and not only average le | DERIVED | in use |
| Sibling-pair markers | Finds the CpG markers that best separate two closely related sibling cell types and reads each sequenced fragment at those markers, so that a molecule can be assigned to the right sibling before any per-cell scoring. | MEASURED LAYOUT | in use |
| Anomalous read detection, then tissue of origin (score first, identify after) | Reads cfDNA score-first: it flags fragments whose run of methylation states departs from what the law predicts at held and unmethylated CpGs, then hands only flagged fragments to tissue-of-origin assignment, so that a rare clone's fragments are not washed out by forcing deconvolution first. | DERIVED | in use |
| Per-cell maintenance methylation fidelity in a mixture (maintenance error rate) | Scores each cell type identified in a mixture by dividing its own maintenance error by the law's reference error at its PMD fraction and domain looseness, giving a reading on the law's scale (1 the reference point, right of 1 more writing) for every cell in plasma without reference samples. | DERIVED | in use |
| Per-cell maintenance and de novo readings by component separation | Scores every cell the Deconvolver confirms, faint cells included, with two readings on IAM's Law each: its maintenance reading and its de novo reading, never pooled into one number for the sample. | DERIVED | in use |
| Per-cell de novo methylation rate in a mixture (bare score per cell) | Scores each cell type called in a plasma mixture on its de novo methylation at its own distinguishing CpG sites against the rate the law predicts for that cell's domain looseness, the unmethylated-side half of scoring each cell on its performance. | DERIVED | in use |
| Sporadic de novo errors versus coordinated methylation blocks on one read | Tests whether the methylated CpGs on one molecule look like independent stray writing (the writer's one-step selection error) or like a coordinated block written together, and searches for such blocks in both directions before assigning each to its cell. | DERIVED | in use |
| Stacked per-cell signal across marker CpGs (brilliance-weighted z) | Stacks weak evidence across all of a candidate cell type's marker CpGs, each weighted by its precision, into one combined detection score for whether that cell's signature is present in a plasma mixture. | DERIVED | in use |
| Cell-type consistency check (law fingerprint check) | Checks whether a found cell's own law fingerprint (its hold and stray readings) sits near the expected operating point of the cell type it was assigned, in units of that type's spread, catching misassignment or an atypical contributor in a mixture. | CALIBRATION | in use |
| Unknown cell type (reference-free deconvolution catch-all column) | Adds a reference column for a cell type the atlas does not contain, with levels taken from the law (methylated, unmethylated or one half) on a layout solved in the sample, so that DNA from a missing cell type is absorbed there instead of spread over the wrong cells. | DERIVED | in use |
| cfDNA fragment size profile (fragmentomics, DELFI short/long ratio) | Measures the short-to-long cfDNA fragment ratio in domains the law sorts as loose or firm, as a fragmentomic companion to methylation for domain looseness in plasma deconvolution. | DERIVED | in use |
| Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style) | Reads the cfDNA coverage dip at each cell type's unmethylated runs (open chromatin) as a nucleosome footprint and fits plasma coverage as a mixture of these footprints, giving cell-of-origin shares independent of methylation calls. | NONE | in use |
| Nucleosome positioning sharpness by domain (fuzziness) | Reads how tightly nucleosomes stay in phase within a domain of given looseness from the spread of fragment end positions, as an independent chromatin observable against which domain looseness can be checked. | DERIVED | in use |
| Fragmentomics versus methylation discordance per cell | Compares the cell-type shares read from nucleosome footprints with those from methylation deconvolution on the same plasma sample, flagging a sample whose shares should not be trusted for per-cell scoring until the two instruments agree. | CALIBRATION | in use |
| Mixture check (second lineage above its limit) | Flags a sample as mixed rather than single-lineage when a second lineage's share exceeds the mixture threshold, protecting per-cell scoring of sorted samples from a misidentified mixture. | DERIVED | in use |
| Dominant cell type and its share | Reports which cell type contributes the largest share of a sample's methylation mixture and the uncertainty on that share, so that downstream readings are attributed to the right layout. | NONE | in use |
| Unmethylated runs where every cell type is methylated (loss side of score first) | Counts runs of three or more unmethylated calls on fragments at CpGs that every atlas cell type holds methylated, per million fragments, and sets the law's expectation from the steady-state maintenance error beside them, the held-side companion of score-first reading. | DERIVED | in use |
| Each cell against the person's own other cells (organ-specific departure) | Does this cell depart from the person's own other cells in the same sample, by more than its own part of the person-to-person width? | DERIVED | in use |
| Shared offset of all cells of one sample (sample-level check) | Have all of this sample's cells moved together by more than the person's own sixth allows (a laboratory, handling or whole-person effect rather than one organ)? | DERIVED | in use |
| Identification preparation (masks, calibration line and read-half noise before the call) | Before any cell is named, which markers can be trusted, what is the sample's own gain and offset on the law's scale, and how noisy is each marker? | IAM's Law plus measured layout | in use |
| Candidate confirmation by its own evidence (reliability by injection, second method) | Is each cell the Deconvolver calls really present, or is it absorbing signal nothing else explains? | statistics on the law's reference | in use |
| Marker confidence map (where the named cells cannot explain the sample) | At which markers does the fit of the named cells fail, where an unnamed cell would show? | statistics | in use |
| Candidate witnesses (independent evidence for each called cell before its scores are reported) | Do the chain's other readings agree that each called cell is present? | statistics | in use |
| Marker halves: the call on two disjoint halves of the identifying CpGs | Evidence family 2 (different CpGs): shows that a called cell's presence is carried by both halves of its markers, not by chance in a few. | the call on the full set of markers | in use |
| The Information Sphere's with-and-without test for each candidate cell | Evidence family 3 (different physics and geometry): a genome-wide test of presence on a different metric, from data the call never read. | IAM's Law expected state with and without the cell | in use |
| The restore balance on a candidate cell's own molecules | Evidence family 3 (different physics): reads how the record is kept, not where its marks sit. | IAM's Law balance for the cell | in use |
| Evidence families: the confirmation rule for each candidate cell | Turns many readings into one honest decision, counting agreement across independent families rather than within one. | none (a decision rule) | in use |
| Is each called cell needed? Its share at its own unmethylated runs | - | - | in use |
| Identification side by side: every tool's finding for each candidate cell | Lets a researcher see, cell by cell, which tools agree and whether the agreement is independent. | the Deconvolver's share | in use |
| Every flagged place side by side, named with its genes | Turns the readings' location information into one researcher-facing list of places and genes. | IAM's Law expected point at each place | in use |
| The nucleosome footprint as a witness of a called cell's presence | Evidence family 3 (different physics): confirms or refutes a called cell from how its chromatin protects DNA, with no methylation involved. | the dip the cell's share predicts | in use |
| Fragment places: footprint blocks and size bins, named with their genes | Gives the fragment channel the same place-by-place, gene-named output as the other readings. | each block's flanks; the genome's other bins | in use |

</details>

<details><summary>Readings on IAM's Law (31)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Maintenance error rate at methylated CpGs (observed over the law) | The core held-side reading: it measures a sample's maintenance error at firmly methylated CpGs against the error IAM's Law sets for the sample's own PMD fraction and each CpG's domain looseness, so one sample, with no reference samples, gets a distance from the reference point of 1. | DERIVED | in use |
| Stray writing rate at unmethylated CpGs (1/(1+D)) | Measures the stray de novo writing rate at CpGs the cell keeps unmethylated and sets it against the writer's one-step selection curve 1/(1+D) that IAM's Law gives at the sample's domain looseness, so the unmethylated side is read on the law as well as the methylated side. | DERIVED | in use |
| Normalized methylation entropy at cell-identity CpGs | Measures methylation entropy at a cell's identity CpGs over the entropy expected at the reference level for the sample's own deconvolved cell mixture, showing whether identity sites are being written toward a coin flip. | DERIVED | in use |
| Maintenance error rate (raw), interior lone losses on held reads | The raw count behind the maintenance error reading: the observed rate of isolated unmethylated CpGs between two methylated neighbors on held molecules, which the law-based reading then divides by the law's reference error. | NONE | in use |
| Writer selectivity (odds against writing a unmethylated site) | Reads the de novo writer's selectivity D, the odds against placing a mark on a bare CpG, from the sample's own intercept at the law's reference held share, for comparison with the value IAM's Law fixes from the coin and the cell's unmethylated-side amount. | DERIVED | in use |
| Methylation entropy ratio by genomic compartment | Splits the methylation entropy ratio by compartment (identity CpGs, CpG islands, PMDs, the rest of the genome), so a reader can see where in the genome the writing toward a coin flip is concentrated. | DERIVED | in use |
| De novo methylation rate on IAM's Law (D_law / D, with its operating range) | Scores how many standard deviations a sample's de novo selectivity (ln D) sits from the law's reference ln D for its cell type's loose share; positive means more stray writing than the reference point, and an exceedance is a flag to re-check. | DERIVED | in use |
| Distance to maximum entropy (headroom) | Measures headroom: how much of the distance from the law-given reference entropy to the coin-flip ceiling (1 bit per CpG) is still left for a site, a domain, or a deconvolved cell component. | DERIVED | in use |
| Retention energy per methylated CpG | Expresses the sample's maintenance error as the energy, in kT, holding each methylated CpG, for direct comparison with the maintained hold IAM's Law derives from one ATP coin. | DERIVED | in use |
| Response of the unmethylated side to domain looseness (kappa) | Gives kappa, how strongly de novo selectivity at unmethylated CpGs responds to domain looseness, the term through which the law's stray level changes along the domain architecture. | DERIVED | in use |
| Sensitivity: entropy shift per 1 % methylation loss | A conversion factor that translates a movement of the entropy ratio into percentage points of methylation loss, linking the entropy axis to the methylation-level axis used elsewhere. | DERIVED | in use |
| Thermodynamic efficiency of the methylation hold (phi) | Expresses the sample's restore-to-loss odds as thermodynamic efficiency, the share of each ATP coin delivered as hold, against the law's derived reference and the one-third limit for a paid pump. | DERIVED | in use |
| Active demethylation share (TET share of losses, e) | Measures the share of maintenance losses removed by TET demethylation, which enters the law through kappa and separates the law's error before erasure from what the sample shows after it. | CALIBRATION | in use |
| Island and PMD regions (entropy, level change) | Locates CpG islands and PMDs by genomic address and reports how much methylation entropy and level shift across them relative to flanking sequence, the atlas step that precedes scoring any site on the law. | DERIVED | in use |
| ATP cost per restore (coins paid per mark restored) | Runs the slow-write rule backwards to give how many ATP coins of push per restore the sample's maintenance error implies, against the law's reference of two coins per restore. | DERIVED | in use |
| Stray-traffic power (t) | Measures stray traffic: how strongly de novo strays at unmethylated CpGs cluster near nearby maintenance losses at fixed domain looseness, a term that enters the law through kappa. | CALIBRATION | in use |
| Push lost per e-fold of domain looseness (drive slope) | States the law's link between domain architecture and maintenance: coins of push lost per e-fold of domain looseness, which is why CpGs in looser domains toward PMDs carry more maintenance error. | DERIVED | in use |
| Stray hypermethylation at never-marked CpG islands (array and off-array) | Reads stray de novo writing at CpG islands that every reference cell type keeps unmethylated, including islands no array probes, against the law's bare level; a reading right of 1 is more writing than the reference point at CpGs no reference cell writes. | DERIVED | in use |
| Hold alarm (steady-state maintenance error vs reference, in sigma) | The hold alarm: converts the sample's steady-state maintenance error into a sigma distance from the law's reference held-error level, with the spread estimated by leave-one-out resampling of the sample's own sites. | DERIVED | in use |
| Restore balance of the unmethylated record | Reads the restore balance (1 + lost/held)/3 on the unmethylated side from the sample's D, a consistency check that the unmethylated record sits just above one third as the law requires. | DERIVED | in use |
| Steady-state maintenance error by molecule length and by CpG distance | A check that the steady-state maintenance error reflects a genuine methylation error rather than an artifact of read position (M-bias), molecule length, or CpG spacing. A flat profile indicates the steady-state maintenance error feeding the law readings is clean. | DERIVED | in use |
| Loss over-dispersion across molecules | Tests whether methylation losses are spread across molecules more unevenly than independent binomial loss would give, which separates uniform per-site error from heterogeneous molecules or mixed cell populations. | DERIVED | in use |
| Co-methylation loss between neighboring CpGs | Measures whether neighboring CpGs on one molecule lose their methylation together more often than independence predicts, separating spreading loss along a stretch of DNA from scattered single-site loss. | DERIVED | in use |
| Run lengths of consecutive losses (processive vs distributive) | Separates losses that come in runs of adjacent CpGs (processive) from independent single losses (distributive) by comparing observed with expected run lengths. | DERIVED | in use |
| Error in firm vs loose (intermediate) tiles | Supplies the firm-versus-loose contrast for the domain law: steady-state maintenance error measured separately in firm and loose 2,000-CpG tiles, so the law's domain-looseness shape can be checked region by region. | DERIVED | in use |
| PMD fraction (loose share L) | Reads the share of the sample's genome held loosely (in PMDs), the layout term that enters every reference the law gives for maintenance error and stray writing. | DERIVED | in use |
| U/X/M read fractions | Classes each fragment at a locus as mostly unmethylated, mixed or mostly methylated, the molecule-level composition that feeds deconvolution of cfDNA and separates clean calls from mixed or partially converted fragments. | DERIVED | in use |
| Mitotic clock (epiTOC2) gain and loss | Splits the departure at the 163 published mitotic-clock CpGs into held (maintenance) error and gain (de novo) error, reading the tissue's cumulative division history. | MEASURED LAYOUT | in use |
| Late- vs early-replication hypomethylation | Compares maintenance error in late-replicating with early-replicating DNA, overall and by cell family, a summary line on where steady-state maintenance error concentrates; in a mixture the answer is each cell scored on the law. | DERIVED | in use |
| Whole-sample maintenance error in a mixture | Checks that the whole-sample maintenance error of a cfDNA or bulk mixture equals the recombination of each deconvolved cell type's law reading by its share, a consistency line on top of the per-cell answer. | DERIVED | in use |
| Retention energy per CpG (map, kT) | Will lay out the retention energy unit by unit along the genome, with its counting band beside the law's reference at each unit's domain looseness, as a map of where the hold is strong or weak. | DERIVED | in use |

</details>

<details><summary>The Law Sphere (15)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945) | Asks whether the spread of methylated-versus-unmethylated read counts across units departs from the depth-matched expectation by more than sequencing noise allows, using an information-geometric angle. | MEASURED (atlas) | in use |
| Regions changed on the information sphere | Counts how many methylation regions depart from the expected state by more than counting alone gives, saying how many places moved before each is scored on the law. | DERIVED | in use |
| Angle to the law's predicted state, and its alarm over the counting floor | Measures the angle between each unit's methylated/unmethylated split and the split IAM's Law predicts there, and an alarm dividing it by the angle counting alone gives: about 1 is on the law within counting noise, above 1 is a real departure to re-check. | DERIVED | in use |
| State fidelity to the law (cos^2) | Gives state fidelity to the law, the squared overlap between a CpG's held-versus-stray split and the split IAM's Law predicts at that domain's looseness, so movement toward more writing shows before bulk entropy summaries move. | DERIVED | in use |
| Overlap with the law's predicted state (power factor; Bhattacharyya coefficient) | Gives the overlap (0 to 1) between the sample's methylation state and the state IAM's Law predicts, read like a power factor: the share of the sample's state in phase with the law. | DERIVED | in use |
| Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922) | Keeps two context angles beside the score: the sample's angle to the atlas's measured levels and the angle between the law's predicted levels and the atlas, a check that the law tracks the data. | MEASURED LAYOUT | in use |
| Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome) | Reads the restore balance (1 + lost/held)/3 per CpG unit, per tissue family and for the whole methylome against the law's reference at the operating push, between the one-third floor and the two-thirds coin flip. | DERIVED | in use |
| Law Sphere readings per tissue family (Jobs) | Repeats every Law Sphere reading on each of 14 tissue families' own layouts, so maintenance and de novo behavior can be seen family by family under one law. | DERIVED | in use |
| Distance between methylation states (Fisher-Rao, Bhattacharyya) | The established information-geometry distance and fidelity measures (Fisher-Rao angle, Bhattacharyya coefficient) that the Information Sphere uses to say how far a sample's methylation state is from the law's predicted state. | DERIVED | in use |
| Methylation entropy (Shannon entropy) | The established Shannon entropy of per-CpG methylation state, normalized, on which all the methylation entropy readings rest. | DERIVED | in use |
| Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M) | - | - | in use |
| Suddenness by region (where restores come in bursts rather than steadily) | - | - | in use |
| Copy-timing lag layer (the extra loss while the new strand waits for its marks) | - | - | in use |
| Coin size by cell type (ATP free energy per type) | - | - | in use |
| Methyl-donor pressure (SAM/SAH) by tissue | - | - | in use |

</details>

<details><summary>The Globe and the Locator (25)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Spatial clustering of departures (entropy side, whole genome, own cell) | Asks whether a cell's methylation-entropy departures from the reference level cluster along the genome in runs, as domain-wide change would, or land independently CpG by CpG. | DERIVED | in use |
| Epimutation load (stochastic epigenetic mutations, SEM load) | Counts the share of CpGs or windows with a departure beyond three standard deviations, the stochastic epigenetic mutations, separating isolated extreme departures from a broad shift. | DERIVED | in use |
| Overdispersion of maintenance error between regions | Tests whether maintenance error across 1,000-CpG regions clusters more than binomial sampling around the law's own expected error for each region would allow, separating domain-level clustering from sampling noise. | DERIVED | in use |
| Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002) | Gives the scale spectrum of the departure map from the derived reference level, telling at which genomic scales (fine CpG patches or broad domains such as PMDs) departures have real spatial structure. | DERIVED | in use |
| Differentially methylated blocks (genome globe; on X/Y separately) | Counts the blocks on the genome globe, and the 1,000-CpG regions beneath them, whose steady-state maintenance error or level departs past the family-wise significance line, with X and Y counted separately. | DERIVED | in use |
| Differentially methylated places (DMRs), FDR-controlled with loss/gain direction | Locates the places whose methylation counts depart from what the sample's depth and cell mixture give, with false discovery rate control and a loss or gain direction, the address-finding step before any place is scored on the law. | DERIVED | in use |
| Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea) | Labels each CpG with its nearest gene, promoter or gene-body position and CpG-density context (island, shore, shelf, open sea), the address layer that sits beside the performance score. | NONE | in use |
| Array-blind regions | Flags CpGs with no 450K or EPIC probe, many in PMDs and repeats, so that absence of an array call there is not read as absence of change. | NONE | in use |
| Per-CpG detection limit at sequencing depth | Sets, for each CpG or window, the depth-dependent count needed before a loss or gain of methylation can be told apart from read-count noise, and how many chance calls to expect across the windows surveyed. | DERIVED | in use |
| Region families (copy timing, clock, islands, domains runs) | Sorts places into region families (replication-timing domains, clock CpGs, CpG islands, PMD runs) within each cell family's layout, so the law reading applies the right layout to each place. | DERIVED | in use |
| Windows of changed co-methylation and run lengths (2 kb and 10 kb) | Calls 2 kb and 10 kb windows whose co-methylation coupling or run lengths fall outside the bulk of windows, flagging local epivariation at a fine and a domain scale. | DERIVED | in use |
| Changed places vs reference chance-call allowance | Keeps only CpGs whose switched-call count clears the cell type's chance-call allowance, so a switch in methylation state is counted only when it stands above the assay's background. | CALIBRATION | in use |
| Morphology of methylation-departure regions (Minkowski functionals) | Describes the shape of departure regions (area, boundary length, number of patches), separating domain-level departures such as PMD-like excursions from scattered CpG-level departures with the same area. | DERIVED | in use |
| Large-scale tilt of the departure map (monopole, dipole) | Removes the genome-wide mean departure (monopole) and the largest-scale tilt (dipole) of the departure map before finer structure is read, with chrX carrying the sex difference. | DERIVED | in use |
| Equal-area genome map (HEALPix pixelization) | Lays the genome on an equal-area sphere so clustered change shows as patches and scattered noise as speckle; the Globe and Law Sphere pages are drawn on it. | STATISTICS | in use |
| Null tests (shuffled and sign-flipped) | Runs each statistic where the answer must be nothing (shuffled sites, sign-flipped read halves), so a reading is believed only when it beats its own null. | STATISTICS | in use |
| Scale of departures along the genome (angular power spectrum, MASTER) | Gives the spectrum of the departure map with the mask's coupling corrected, separating broad domain-level change from focal change. | DERIVED | in use |
| Shape of departing regions (Minkowski functionals) | Measures area, boundary length and number of patches of departing regions against those of noise, to say whether departures form patches. | DERIVED | in use |
| Mean and large-scale tilt of the departure map (monopole, dipole) | Gives the mean and largest-scale pattern of the departure map, removed before finer structure is read; sex shows as an X patch. | DERIVED | in use |
| False discovery rate (Benjamini-Hochberg) | Controls the share of false calls among the differentially methylated places reported (Benjamini-Hochberg). | STATISTICS | in use |
| Mitotic clock CpGs (epiTOC2) | The published mitotic-clock CpGs (epiTOC2, 163 promoter CpGs that every cell keeps unmethylated), read for the de novo strays that survive each division: the gain at the clock sites and the steady-state maintenance error there, and the clock as a region family in the Locator. The tissue's cumulative division history sh | DERIVED | in use |
| Replication timing (Repli-seq) | Uses replication-timing domains to split methylation loss into early- and late-replicating DNA. | NONE | in use |
| Block-shuffle null | Resamples blocks of neighboring sites so the null keeps the genome's local correlation, testing whether clustering is real once that correlation is kept. | STATISTICS | in use |
| Index of dispersion | Gives variance over the variance counting alone allows, equal to 1 for independent counts, to test whether counts are more variable than counting permits. | STATISTICS | in use |
| Within-person comparison of two samples (difference imaging) | Subtracts a matched earlier sample of the same person at shared CpGs, so the person's own constant pattern cancels and only what changed between the two samples remains. | STATISTICS | in use |

</details>

<details><summary>Methylation arrays (12)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Array intake QC (control probes, detection p, bead counts, call rate, sex) | Gates every array input (an IDAT pair from HM450K, EPIC v1 or EPIC v2, or a beta table already calibrated at Stage 1) on file integrity, platform match to the header, control probes, detection p, bead counts, reference-CpG coverage and specimen label, so quality problems never pass into calibration, | STATISTICS | in use |
| noob background and dye-bias calibration; SNP-probe array noise read | Converts raw IDAT fluorescence into per-CpG beta values by removing background (noob) and dye bias and rescaling the probe designs, and reads the array's own noise floor from its SNP genotyping probes, so every later array reading starts from corrected beta values. | CALIBRATION | in use |
| Array noise index and gate | Reads how far the array's SNP genotyping probes blur away from their three expected genotype clusters (0, 0.5, 1) and blocks deconvolution and scoring on any array whose noise exceeds the range seen on the laboratory's reference arrays. | CALIBRATION | in use |
| Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it | Holds the array-platform reference methylome: the per-CpG methylation level for each of 79 cell and tissue types pooled from 21 source studies, with its person-to-person and laboratory-to-laboratory spread, used to identify and deconvolve a sample's cells before any site is scored on IAM's Law. | CALIBRATION | in use |
| Normalized methylation entropy at identity CpGs (arrays) | Compares the normalized methylation entropy at an array's identity CpGs with the reference entropy level set by IAM's Law and carried through the array's own transfer, showing whether identity CpGs sit at, left of or right of the reference point without a same-run control. | DERIVED | in use |
| Spatial clustering of departures (arrays) | Tests whether departures from the reference level at array CpG probes clump along the genome into domains (as in partially methylated domains) rather than scattering probe by probe, telling coordinated domain-level writing apart from single-site noise. | TO BE READ ON THE LAW | in use |
| Array globe of per-CpG departure from atlas | Displays, for every array CpG, the departure of its methylation level from the atlas reference in reference widths, averaged in blocks of ten sites, so regions of departure are visible across the genome before per-cell scoring; a display, not a scored measurement. | TO BE READ ON THE LAW | in use |
| Fisher-Rao distance from the expected reference state (arrays) | Measures, on array platforms, how far each CpG site group has moved from the law-derived reference methylation level as a Fisher-Rao distance, so movement near full methylation and near zero is weighted correctly rather than read as a flat beta difference. | DERIVED | in use |
| Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law) | Carries the law's predicted held-site level (1 - eps) and unmethylated-site level (1/(1 + D)) through a specific array's own hybridization line and noise, and reports the angle by which the array's island and shore readings fall off that line, so a platform or batch issue is seen before any CpG is r | CALIBRATION | in use |
| Derived physics in the array readings (law levels through the array transfer, pooled sites) | Plans to pool the array probes in each CpG island through the islands meter and read the law's domain levels (hold fraction, stray fraction, held-coin count) directly, placing array readings on the same operating range and exceedance scale as sequencing without a control cohort. | DERIVED | in use |
| Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale | Puts every array on one level scale from its own known sites before any reading, so a run's offset and stretch per probe design are not read as biology. | CALIBRATION | in use |
| Foreign DNA template fit, arrays | - | - | in use |

</details>

<details><summary>Statistics and uncertainty (11)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Within-person change between two samples | Measures how far one person's reading has moved between an earlier and a later sample, both counted in the same bands, so the person serves as their own reference and change over time is seen that a single-sample operating-range check cannot show. | DERIVED | in use |
| Group shift (two groups of one series) | Tests whether two groups read on the same series differ in their average relative reading (each reading divided by the reference group's median), using Welch's unequal-variance t-test; a group summary alongside the per-person measurements, never in place of them. | STATISTICS | in use |
| Blind analysis and pre-registration | Ensures every test's pass line is written before the result is seen, including validation on never-seen samples, so verdicts on the chain's readings cannot be tuned to the data. | STATISTICS | in use |
| End-to-end simulation (inject and recover) | Plants a known change in real or synthetic data and reads it back through the whole chain, checking that the instruments recover a known answer end to end. | STATISTICS | in use |
| Cross-calibration of two methods (Bland-Altman) | Points two routes to one reading at the same samples (Bland-Altman) and treats a uniform offset between them as a calibration error of the method, not as anything about the cells. | STATISTICS | in use |
| Measurement uncertainty (GUM) | Applies the Guide to the expression of uncertainty in measurement to every verdict, with expanded uncertainty at coverage factor k = 2, so each result is judged against its bar within its stated uncertainty. | STATISTICS | in use |
| Jackknife errors | Gives each reading its uncertainty from the data themselves by leave-one-block-out resampling, without assuming a distribution. | STATISTICS | in use |
| Per-unit readings (per-unit system) | Expresses every sequencing score as the reading divided by the law's derived reference, so 1 is the reference point and each score states directly how far left or right of it the cell sits. | DERIVED | in use |
| Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy) | - | - | in use |
| Report safeguards: claim scan, scope, red flags | - | - | in use |
| The sample's results report: every result in its place, with its gauge and operating range | A measurement is only useful when it reaches the reader with its uncertainty and its limits. Without one report built from the full list of results, readings that the chain computes are lost on the way to the page (when this report was first built, 64 of 396 results had never reached a page). The re | - | in use |

</details>

</details>


## Everything IAMCell offers, one line each

Every piece of IAM's Law the chain uses, every instrument and tool, and every result a sample's report can carry, in the order they appear in the [Instrument Handbook](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md). Open a list and follow any line to its full entry: a law piece to its equation, value and the instruments that use it; an instrument to its equation, inputs, tests and credits; a result to what it determines and the instrument that produces it.

<details>
<summary><b>The pieces of IAM's Law (49)</b></summary>

1. [Boltzmann constant (`K_B`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-k-b) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece K_B`
2. [Avogadro constant (`N_A`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-n-a) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_A`
3. [Cell temperature (37 C) (`T_CELL`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-t-cell) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece T_CELL`
4. [In-cell free energy of ATP hydrolysis (`DG_ATP`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-dg-atp) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DG_ATP`
5. [The atlas laboratory's calibration term (`ATLAS_TERM_LAW`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-atlas-term-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece ATLAS_TERM_LAW`
6. [Pooled response of the unmethylated side (`KAPPA_POOLED`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-kappa-pooled) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece KAPPA_POOLED`
7. [Person-to-person width on the unmethylated side (`SD_PERSON_LND_BARE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-sd-person-lnd-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SD_PERSON_LND_BARE`
8. [Person-to-person width, maintenance side (`SD_PERSON_LN_HELD`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-sd-person-ln-held) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SD_PERSON_LN_HELD`
9. [The coin in thermal kicks (`M`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-m) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece M`
10. [Lower fixed point (the least error one ATP can buy) (`FLOOR`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-floor) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece FLOOR`
11. [Work per maintenance restore (`W`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-w) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece W`
12. [Restores per loss (maintenance odds) (`G_OVER_F`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-g-over-f) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece G_OVER_F`
13. [Reference maintenance error per methylated CpG (`EPS_LAW`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-eps-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_LAW`
14. [Retention energy of a methylated CpG (`E_HOLD`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-e-hold) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_HOLD`
15. [Maintenance efficiency (`PHI`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-phi) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PHI`
16. [The person's share of the person-to-person variance (1/6) (`PERSON_SHARE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-person-share) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PERSON_SHARE`
17. [Restore balance (held plus lost) (`Q_CELL`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-q-cell) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece Q_CELL`
18. [Domain-term amount at a typical cell (`N_TYPICAL`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-n-typical) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_TYPICAL`
19. [Lower fixed point in balance units (`BALANCE_AT_FLOOR`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-balance-at-floor) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece BALANCE_AT_FLOOR`
20. [Balance of a sudden write (`BALANCE_AT_COIN_FLIP`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-balance-at-coin-flip) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece BALANCE_AT_COIN_FLIP`
21. [Pump ceiling (`PUMP_CEILING`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-pump-ceiling) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PUMP_CEILING`
22. [Upper fixed point (the full surface) (`CEILING_EPS`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-ceiling-eps) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece CEILING_EPS`
23. [Hold gained per extra kick of push (`DEDW_2M`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-dedw-2m) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DEDW_2M`
24. [Hold gained per extra coin (`DE_DC`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-de-dc) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DE_DC`
25. [Coins lost per e-fold of domain looseness (`DRIVE_COEF`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-drive-coef) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DRIVE_COEF`
26. [Reference domain looseness (1/e) (`L_STAR`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-l-star) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece L_STAR`
27. [Reference de novo selectivity (before the cell's own amount) (`LND_LEVEL`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lnd-level) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_LEVEL`
28. [Maintenance error rate on the law (control-free) (`A_CONTROL_FREE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-a-control-free) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece A_CONTROL_FREE`
29. [Coins per restore from the push (`COINS_OF_PUSH`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-coins-of-push) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece COINS_OF_PUSH`
30. [Push lost per e-fold of looseness at a sample's L (`DRIVE_SLOPE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-drive-slope) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DRIVE_SLOPE`
31. [Reference maintenance error at one CpG (`EPS_DOMAIN`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-eps-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_DOMAIN`
32. [Reference retention energy at one CpG (`E_DOMAIN`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-e-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_DOMAIN`
33. [Retention energy from an observed error (`E_OF_EPS`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-e-of-eps) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_OF_EPS`
34. [Response of the unmethylated side (`KAPPA_OF`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-kappa-of) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece KAPPA_OF`
35. [De novo selectivity at the reference looseness (`LND_AT_LSTAR`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lnd-at-lstar) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_AT_LSTAR`
36. [De novo selectivity at one CpG (`LND_DOMAIN`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lnd-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_DOMAIN`
37. [The law's de novo selectivity for a sample (`LND_LAW`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lnd-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_LAW`
38. [Shift of selectivity with PMD fraction (`LND_SHIFT`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lnd-shift) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_SHIFT`
39. [Domain intercept from a sample's line (`LSTAR_OF_E0`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-lstar-of-e0) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LSTAR_OF_E0`
40. [Unmethylated-side amount (`NB_BARE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-nb-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece NB_BARE`
41. [Methylated-side amount (`N_HELD`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-n-held) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_HELD`
42. [Maintenance odds from a push (`ODDS_OF_PUSH`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-odds-of-push) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece ODDS_OF_PUSH`
43. [Efficiency from observed odds (`PHI_OF_ODDS`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-phi-of-odds) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PHI_OF_ODDS`
44. [Restore balance of the unmethylated side (`Q_BARE`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-q-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece Q_BARE`
45. [Reference de novo stray level at one CpG (`STRAY_DOMAIN`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-stray-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece STRAY_DOMAIN`
46. [Steady-state maintenance error as a laboratory reads it (`EPS_LAB`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-eps-lab) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_LAB`
47. [Normal operating range (`OPERATING_HALFWIDTH`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-operating-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece OPERATING_HALFWIDTH`
48. [Half-width of a reading against the same person (`WITHIN_PERSON_HALFWIDTH`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-within-person-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece WITHIN_PERSON_HALFWIDTH`
49. [Half-width of the mean of a sample's cells around 1 (`SHARED_OFFSET_HALFWIDTH`)](5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law-shared-offset-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SHARED_OFFSET_HALFWIDTH`

</details>

<details>
<summary><b>The instruments and tools (201)</b></summary>

1. [Per-CpG methylation level, atlas layout (74 cell types)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01)
2. [Methylation state per CpG (methylated / unmethylated / intermediate)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02)
3. [Reference methylation level per CpG](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03)
4. [Laboratory-term calibration of the held-CpG methylation level](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04)
5. [Biological variability per CpG (donor-to-donor)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)
6. [Read-half noise per CpG (counting)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06)
7. [Borrowed noise for thin cells](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07)
8. [Covariance of person differences along the genome](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08)
9. [Marker informativeness per CpG (brilliance)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09)
10. [Cell-type-specific markers (identifiers)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10)
11. [PMDs and HMDs (loose and highly methylated domains)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11)
12. [Unmethylated regions and DNA methylation valleys (unmethylated runs)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12)
13. [Genomic region (CpG island context)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13)
14. [Array probe coverage](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14)
15. [Fragment-length windows](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15)
16. [Masks](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16)
17. [Problematic regions set aside (ENCODE Blacklist v2)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29)
18. [Plasma background](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17)
19. [Per-cell reference](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19)
20. [Laboratory-split map](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20)
21. [Simulation set (synthetic plasma)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21)
22. [Packaging and deposit](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at23)
23. [Constitutively methylated background](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24)
24. [Atlas dictionary (one entry per cell type)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25)
25. [Law fingerprint per library](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26)
26. [Signal stacking with brilliance weights](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27)
27. [Fragment channel: size, footprint, fuzziness](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28)
28. [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-t01)
29. [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01)
30. [IAM-Atlas v2.1: the 95 % range of every reference value](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02)
31. [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03)
32. [IAM-Atlas v2.1: convergence certificate and observation count at every value](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04)
33. [IAM-Atlas v2.1: the site table and its genome keys](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05)
34. [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06)
35. [IAM-Atlas v2.1: sex-chromosome sites](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07)
36. [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08)
37. [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09)
38. [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10)
39. [Sample intake checks (file, genome build, conversion, coverage, duplicates)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01)
40. [Genetic sex from the molecules](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02)
41. [Per-chromosome CpG coverage](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03)
42. [Read depth (calls per CpG, per unit)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04)
43. [Conversion correction to the reference's scale (to_ref)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04)
44. [Bisulfite non-conversion rate (CpH, lambda spike-in)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05)
45. [Sequencing T>C error rate](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06)
46. [Islands meter (library false-call floor)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07)
47. [Pile-up mask](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07)
48. [M-bias / read-end damage](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08)
49. [Variant guard (common-variant CpG mask)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09)
50. [Split-half reproducibility (noise-corrected)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10)
51. [Laboratory term (instrument calibration to the law)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11)
52. [Genome build and sex chromosomes](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11)
53. [Counting band](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12)
54. [Reference integrity and provenance](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13)
55. [CpG-density standardization](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15)
56. [Atlas column calibration flag](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17)
57. [Calibrated uncertainty of each share](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20)
58. [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21)
59. [Array dye bias, background and probe-type normalization](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22)
60. [Array probe and sample quality](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23)
61. [Copy overdispersion (read-half phi)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24)
62. [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25)
63. [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01)
64. [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04)
65. [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)
66. [Array composition (constrained internal linear combination)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33)
67. [The array's own calibration line (offset and gain before the call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45)
68. [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02)
69. [Small-share credible interval](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03)
70. [Lineage-level fraction (cell types the reference cannot separate)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04)
71. [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05)
72. [Deconvolution goodness of fit (residual, unexplained signal)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06)
73. [Platform calibration line (offset and gain of methylation levels)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07)
74. [Sample identity / purity check (declared cell type vs measured)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09)
75. [Joint unknown component (reference-free extra column in cfDNA deconvolution)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10)
76. [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12)
77. [Methylation-level deconvolution with physics-based reference channels](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13)
78. [Sibling-pair markers](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14)
79. [Anomalous read detection, then tissue of origin (score first, identify after)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15)
80. [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16)
81. [Per-cell de novo methylation rate in a mixture (bare score per cell)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17)
82. [Sporadic de novo errors versus coordinated methylation blocks on one read](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18)
83. [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19)
84. [Cell-type consistency check (law fingerprint check)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20)
85. [Unknown cell type (reference-free deconvolution catch-all column)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21)
86. [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22)
87. [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23)
88. [Nucleosome positioning sharpness by domain (fuzziness)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24)
89. [Fragmentomics versus methylation discordance per cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25)
90. [Mixture check (second lineage above its limit)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26)
91. [Dominant cell type and its share](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27)
92. [Unmethylated runs where every cell type is methylated (loss side of score first)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28)
93. [Each cell against the person's own other cells (organ-specific departure)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29)
94. [Shared offset of all cells of one sample (sample-level check)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30)
95. [Identification preparation (masks, calibration line and read-half noise before the call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31)
96. [Candidate confirmation by its own evidence (reliability by injection, second method)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32)
97. [Marker confidence map (where the named cells cannot explain the sample)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33)
98. [Candidate witnesses (independent evidence for each called cell before its scores are reported)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34)
99. [Marker halves: the call on two disjoint halves of the identifying CpGs](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35)
100. [The Information Sphere's with-and-without test for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36)
101. [The restore balance on a candidate cell's own molecules](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37)
102. [Evidence families: the confirmation rule for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38)
103. [Is each called cell needed? Its share at its own unmethylated runs](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44)
104. [Identification side by side: every tool's finding for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39)
105. [Every flagged place side by side, named with its genes](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40)
106. [The nucleosome footprint as a witness of a called cell's presence](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42)
107. [Fragment places: footprint blocks and size bins, named with their genes](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43)
108. [Maintenance error rate at methylated CpGs (observed over the law)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01)
109. [Stray writing rate at unmethylated CpGs (1/(1+D))](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01)
110. [Normalized methylation entropy at cell-identity CpGs](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01)
111. [Maintenance error rate (raw), interior lone losses on held reads](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02)
112. [Writer selectivity (odds against writing a unmethylated site)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02)
113. [Methylation entropy ratio by genomic compartment](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02)
114. [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)
115. [Distance to maximum entropy (headroom)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03)
116. [Retention energy per methylated CpG](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04)
117. [Response of the unmethylated side to domain looseness (kappa)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04)
118. [Sensitivity: entropy shift per 1 % methylation loss](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04)
119. [Thermodynamic efficiency of the methylation hold (phi)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05)
120. [Active demethylation share (TET share of losses, e)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05)
121. [Island and PMD regions (entropy, level change)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05)
122. [ATP cost per restore (coins paid per mark restored)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)
123. [Stray-traffic power (t)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06)
124. [Push lost per e-fold of domain looseness (drive slope)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)
125. [Stray hypermethylation at never-marked CpG islands (array and off-array)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07)
126. [Hold alarm (steady-state maintenance error vs reference, in sigma)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08)
127. [Restore balance of the unmethylated record](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08)
128. [Steady-state maintenance error by molecule length and by CpG distance](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09)
129. [Loss over-dispersion across molecules](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10)
130. [Co-methylation loss between neighboring CpGs](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11)
131. [Run lengths of consecutive losses (processive vs distributive)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12)
132. [Error in firm vs loose (intermediate) tiles](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13)
133. [PMD fraction (loose share L)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14)
134. [U/X/M read fractions](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15)
135. [Mitotic clock (epiTOC2) gain and loss](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16)
136. [Late- vs early-replication hypomethylation](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17)
137. [Whole-sample maintenance error in a mixture](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18)
138. [Retention energy per CpG (map, kT)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20)
139. [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f01)
140. [Regions changed on the information sphere](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02)
141. [Angle to the law's predicted state, and its alarm over the counting floor](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f03)
142. [State fidelity to the law (cos^2)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f04)
143. [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f05)
144. [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f06)
145. [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f07)
146. [Law Sphere readings per tissue family (Jobs)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08)
147. [Distance between methylation states (Fisher-Rao, Bhattacharyya)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-t12)
148. [Methylation entropy (Shannon entropy)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-t16)
149. [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v01)
150. [Suddenness by region (where restores come in bursts rather than steadily)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v02)
151. [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v03)
152. [Coin size by cell type (ATP free energy per type)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v04)
153. [Methyl-donor pressure (SAM/SAH) by tissue](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v05)
154. [Spatial clustering of departures (entropy side, whole genome, own cell)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01)
155. [Epimutation load (stochastic epigenetic mutations, SEM load)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02)
156. [Overdispersion of maintenance error between regions](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03)
157. [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04)
158. [Differentially methylated blocks (genome globe; on X/Y separately)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05)
159. [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07)
160. [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08)
161. [Array-blind regions](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09)
162. [Per-CpG detection limit at sequencing depth](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10)
163. [Region families (copy timing, clock, islands, domains runs)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12)
164. [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13)
165. [Changed places vs reference chance-call allowance](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14)
166. [Morphology of methylation-departure regions (Minkowski functionals)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15)
167. [Large-scale tilt of the departure map (monopole, dipole)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16)
168. [Equal-area genome map (HEALPix pixelization)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02)
169. [Null tests (shuffled and sign-flipped)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04)
170. [Scale of departures along the genome (angular power spectrum, MASTER)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05)
171. [Shape of departing regions (Minkowski functionals)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06)
172. [Mean and large-scale tilt of the departure map (monopole, dipole)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11)
173. [False discovery rate (Benjamini-Hochberg)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20)
174. [Mitotic clock CpGs (epiTOC2)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21)
175. [Replication timing (Repli-seq)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22)
176. [Block-shuffle null](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32)
177. [Index of dispersion](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34)
178. [Within-person comparison of two samples (difference imaging)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35)
179. [Array intake QC (control probes, detection p, bead counts, call rate, sex)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01)
180. [noob background and dye-bias calibration; SNP-probe array noise read](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02)
181. [Array noise index and gate](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03)
182. [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05)
183. [Normalized methylation entropy at identity CpGs (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06)
184. [Spatial clustering of departures (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07)
185. [Array globe of per-CpG departure from atlas](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09)
186. [Fisher-Rao distance from the expected reference state (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10)
187. [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11)
188. [Derived physics in the array readings (law levels through the array transfer, pooled sites)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)
189. [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r13)
190. [Foreign DNA template fit, arrays](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03)
191. [Within-person change between two samples](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i01)
192. [Group shift (two groups of one series)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i02)
193. [Blind analysis and pre-registration](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t08)
194. [End-to-end simulation (inject and recover)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t09)
195. [Cross-calibration of two methods (Bland-Altman)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t10)
196. [Measurement uncertainty (GUM)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t17)
197. [Jackknife errors](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t18)
198. [Per-unit readings (per-unit system)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t23)
199. [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-h10)
200. [Report safeguards: claim scan, scope, red flags](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s02)
201. [The sample's results report: every result in its place, with its gauge and operating range](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s03)

</details>

<details>
<summary><b>The results (404)</b></summary>

1. [Birthmark stack on array probes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-identifier-stack)
2. [Is each called cell needed? (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-needed)
3. [Sphere with-and-without witness (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-sphere)
4. [Sphere witness per cell (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-sphere-cells)
5. [Confirmation across evidence families](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses)
6. [Each called cell's witnesses and verdict](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells)
7. [Nucleosome footprint witness (each called cell)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-footprint)
8. [Laboratory split witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split)
9. [Is each called cell needed? (sequencing)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-needed)
10. [Cells not confirmed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed)
11. [Reliability by injection](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection)
12. [Restore-balance witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance)
13. [Sibling-marker witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-siblings)
14. [Sphere with-and-without witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere)
15. [Valley witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys)
16. [Cell-type composition (the Deconvolver's shares)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares)
17. [Fit with every atlas cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-all-cell-fit)
18. [Array identification record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification)
19. [Plasma background share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-background)
20. [Each cell's share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells)
21. [Cells called present](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells-called)
22. [Confidence map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confidence-map)
23. [Confirmation of each called cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation)
24. [Banana interval of each small share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana)
25. [Marker halves](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-halves)
26. [Lineages in the confirmation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-lineages)
27. [Cells rejected by their own evidence](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-rejected)
28. [Reliability by injection](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-reliability-by-injection)
29. [Second method](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-second-method)
30. [Each called cell's own stacked evidence (z)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z)
31. [Signed-off array solver's shares](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-main-solver-beside)
32. [Reading name](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-reading)
33. [Refit without cells not needed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-refit)
34. [Unknown-cell share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-unknown-cell)
35. [Composition on arrays (the array Deconvolver)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6)
36. [Fit with every atlas cell (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-all-cell-fit)
37. [Array identification record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-array-identification)
38. [Six blood cells' shares (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells)
39. [Cells called present (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells-called)
40. [Confidence map (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confidence-map)
41. [Confirmation (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confirmation)
42. [Signed-off solver's shares (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-main-solver-beside)
43. [Unknown-cell share (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-unknown-cell)
44. [Cells withheld (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-withheld)
45. [Cells found, each read on its own reference](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cells-found)
46. [Cells found and their instruments](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cells-found-cells)
47. [The Deconvolver's tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools)
48. [Per-cell tool readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-cells)
49. [Goodness of fit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-goodness-of-fit)
50. [Calibration line inside the Deconvolver (offset a, gain b)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-instrument)
51. [Laboratory correction in the tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction)
52. [Shares on the law's channels](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-law-channel)
53. [Lineage shares](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-lineages)
54. [Copy overdispersion phi](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion)
55. [Cells present by the tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-present)
56. [Read origin summary](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin)
57. [Unknown cell (tools)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-unknown-cell)
58. [Direction of departure toward another cell type](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-direction)
59. [Stand-in null (in-sample)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-standin-null)
60. [Foreign DNA template fit (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign)
61. [Foreign DNA called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-called)
62. [Foreign DNA share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-f)
63. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-se)
64. [Identification side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-compare)
65. [Identification side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-compare-cells)
66. [Identification preparation (Planck's order, stages 1-3)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep)
67. [Label check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check)
68. [Label agrees with the cells found](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-agrees)
69. [Cell named in the label](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-claimed-cell)
70. [Cells found against the label](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-found)
71. [Mixture check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check)
72. [Lineage groups](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-groups)
73. [Mixture called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-mixed)
74. [Mixture refusal](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-refusal)
75. [Array composition by matched combination (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-nilc)
76. [Trace blood-cell candidates](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-trace)
77. [Clustering of departures on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering)
78. [Clustering ratio](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c)
79. [Clustering ratio, wide runs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c-wide)
80. [Clustering limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit)
81. [Clustering limit, wide runs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit-wide)
82. [Neighbor correlation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-neighbor-corr)
83. [Pixels read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-pixels)
84. [Run length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run)
85. [Wide run length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run-wide)
86. [Within the limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within)
87. [Within the wide limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within-wide)
88. [Derived physics in the array readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-derived)
89. [Distance from the expected state (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance)
90. [Angle to the expected state](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-angle)
91. [Angle, methylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-held-side)
92. [Reference angle](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-reference-angle)
93. [Site groups past their limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-site-groups)
94. [Angle, unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-unmethylated-side)
95. [Angle over its reference, whole sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-whole)
96. [Entropy on the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy)
97. [mean H expected bits](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-expected-bits)
98. [mean H sample bits](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-sample-bits)
99. [Entropy ratio on the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio)
100. [Entropy ratio's error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio-se)
101. [Angle to the law's predicted state (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-law-projection)
102. [Methylation entropy against the atlas (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-e)
103. [IAM's Law on the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side)
104. [De novo selectivity D](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-d)
105. [Loose share used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-l)
106. [Unmethylated-side bins](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-bins)
107. [Unmethylated-side line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-line)
108. [Depth dilution of the counted looseness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-dilution)
109. [The law's drive](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-law)
110. [Drive slope](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-slope)
111. [Eraser's share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-eraser-share)
112. [Held-side amount on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-amount-on-law)
113. [Held-side bins](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-bins)
114. [Response of the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-kappa)
115. [ln D](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd)
116. [lnD counting se](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-counting-se)
117. [lnD less nb](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb)
118. [lnD less nb law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb-law)
119. [Unmethylated-side amount n_b](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-b)
120. [Held-side amount n_h](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-h)
121. [De novo reading (unmethylated side)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-score)
122. [Stray power t](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-t)
123. [Each cell confirmed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells-confirmed)
124. [Each cell scored on IAM's Law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell)
125. [Per-cell scores](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells)
126. [Each cell's stray writing rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-bare)
127. [Each cell's maintenance error rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-held)
128. [Each cell's law fingerprint](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-law-fingerprint)
129. [Island excess per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-island-excess)
130. [Cells not detected for scoring](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-not-detected)
131. [Cells separated on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-separated)
132. [Each cell against the person's other cells](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-within-person)
133. [The readings gathered for the report](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell)
134. [Readings by family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-families)
135. [Readings gathered](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gathered)
136. [The gauge's marks for this run](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gauge)
137. [Readings not gathered](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-not-gathered)
138. [The Information Sphere (Law Sphere)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere)
139. [Sphere on the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-bare-side)
140. [Chromosomes read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes)
141. [Maintenance error rate on the law (control-free)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-control-free)
142. [Readings by tissue family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-jobs)
143. [The law's values used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law)
144. [E_hold](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold)
145. [M, the coin in kT](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-m)
146. [The law's steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-eps-law)
147. [The floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-floor)
148. [Per-unit layers](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers)
149. [Alarm over the counting floor (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-alarm-law)
150. [Angle to the atlas (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-atlas)
151. [Angle to the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law)
152. [Angle between law and atlas (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law-atlas)
153. [Coins per restore (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-coins-per-restore)
154. [State fidelity to the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-fidelity-law)
155. [Held-versus-lost balance (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance)
156. [The law's balance (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance-law)
157. [Hold against the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law)
158. [Hold against the law before the term (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law-raw)
159. [Kicks held (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-kicks-held)
160. [Efficiency phi (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-phi)
161. [Power factor (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-power-factor)
162. [Retention energy per pixel](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-retention-energy)
163. [Whole-sample Sphere readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole)
164. [Alarm over the counting floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law)
165. [Angle to the atlas (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms)
166. [Angle between law and atlas (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-atlas-rms)
167. [Angle to the law (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-rms)
168. [Coins per restore](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-coins-per-restore)
169. [State fidelity to the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-fidelity-law)
170. [Counting floor angle (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-floor-rms)
171. [Read halves agreement](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves)
172. [Steady-state maintenance error (Sphere)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-err)
173. [Held losses counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-counted)
174. [Held losses expected by the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-expected)
175. [Restore balance (held against lost)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance)
176. [The law's restore balance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-law)
177. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-se)
178. [Hold against the law, whole sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law)
179. [Hold against the law, all molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-all-molecules)
180. [Hold against the law before the term](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-raw)
181. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-se)
182. [Retention energy (kicks held), kT](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-kicks-held)
183. [Efficiency phi](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-phi)
184. [Power factor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-power-factor)
185. [Maintenance error rate (whole sample)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance)
186. [Molecule counts behind the maintenance reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count)
187. [Non-conversion rate (CpH)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail)
188. [Non-conversion on the lambda spike-in](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail-lambda)
189. [Coupling of neighboring losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling)
190. [Coupled share of losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-err-share)
191. [Coupled pair share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-pair-share)
192. [Molecule-end damage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-end-damage)
193. [Gains at unmethylated sites (measured)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-gain-err)
194. [Steady-state maintenance error by CpG distance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-distance)
195. [Steady-state maintenance error by molecule length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-length)
196. [Steady-state maintenance error per call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-e-call)
197. [Steady-state maintenance error per site (measured)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err)
198. [Steady-state maintenance error by tile call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-by-tile-call)
199. [Steady-state maintenance error, firm tiles](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-firm-tiles)
200. [Steady-state maintenance error, length bias removed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-length)
201. [Steady-state maintenance error, loose tiles](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-loose-tiles)
202. [Loose share L (counted)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loose-share)
203. [Loss overdispersion across molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-dispersion)
204. [Excess of runs of 2](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-2)
205. [Excess of runs of 3 or more](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-3)
206. [Loss-run ratio](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-ratio)
207. [Loss runs counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-runs)
208. [The run's false-call meter](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-meter)
209. [Sequencer T>C miscall rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tc-err)
210. [Held slope n_h (tiles)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-line-n)
211. [Tile held-error 10th percentile](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-p10)
212. [Steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-err)
213. [Steady-state maintenance errors counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted)
214. [The law's expected steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error)
215. [Maintenance error rate on IAM's Law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate)
216. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate-se)
217. [Measured steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error)
218. [Mixture check for maintenance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-mixture)
219. [Operating range half-width](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln)
220. [Operating range](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-range)
221. [Per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-per-cell)
222. [Error on the log scale](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-se-ln)
223. [Single-layout reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading)
224. [Sites behind the maintenance reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites)
225. [Mitotic clock sites (epiTOC2): gains and losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-epitoc2)
226. [Islands steady-state maintenance error and gain (islands meter)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-islands)
227. [Copy timing: early against late replicating](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing)
228. [Copy timing by tissue family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing-by-family)
229. [Whole-sample maintenance in a mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture)
230. [Whole-sample maintenance in a mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-beside)
231. [Each cell's part](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-each-cell)
232. [Steady-state maintenance error (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-held-error)
233. [The law's steady-state maintenance error (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-law-held-error)
234. [Maintenance error rate (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate)
235. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate-se)
236. [Operating range half-width (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-halfwidth-ln)
237. [Operating range (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-range)
238. [Methylation entropy against the atlas (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas)
239. [Methylation entropy against the atlas](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-a)
240. [H ref atlas](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-h-ref-atlas)
241. [Levels at identity sites](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-levels-at-identity)
242. [Methylation entropy self-tare](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-selftare)
243. [Sensitivity per 1 % loss](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-shift-per-1pct-loss)
244. [Methylation entropy values](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-values)
245. [Methylation entropy on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy)
246. [Entropy readings beside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside)
247. [Entropy by compartment](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-by-compartment)
248. [Entropy per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-each-cell)
249. [Entropy at identity CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity)
250. [Headroom to the full surface](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-headroom)
251. [Level change at identity CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-level-change)
252. [Entropy ratio on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio)
253. [Ratio at the floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-floor)
254. [Ratio at the full surface (the ceiling)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-full-surface)
255. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-se)
256. [Shift per 1 % loss](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-sensitivity-per-1pct-loss)
257. [Stray writing at never-marked islands](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands)
258. [Stray writing at never-marked islands](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-all)
259. [Islands meter beside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside)
260. [Never-marked islands off the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-off-array)
261. [Second per-cell score (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-percell-b)
262. [Inputs to the Information Sphere](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs)
263. [Coin size by cell type](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-coin-by-type)
264. [Copy-timing lag](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-copy-lag)
265. [Methyl-donor pressure](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-donor-pressure)
266. [Dyad triple](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-dyad-triple)
267. [Loose share L](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-loose-share)
268. [Array Globe: where on the genome the sample departs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe)
269. [Array blocks called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks)
270. [Array blocks changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed)
271. [Array blocks changed, by direction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed-by)
272. [Clustering on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-clustering)
273. [Maintained methylated sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-held-sites)
274. [Shape of departing regions on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-morphology)
275. [Per-site departure](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-site-z)
276. [Angular spectrum of the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-spectrum)
277. [Tilt of the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-tilt)
278. [Unmethylated sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-unmethylated-sites)
279. [Fragment-size places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1-places)
280. [Footprint places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2-places)
281. [The Globe: where on the genome the sample departs from the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe)
282. [Blocks read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks)
283. [Blocks changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed)
284. [Blocks changed, by direction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-by)
285. [Blocks changed on X and Y](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-on-xy)
286. [Blocks changed per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-cell-blocks-changed)
287. [Clustering of departures](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-clustering)
288. [Entropy of the Globe against the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-entropy)
289. [Epimutation load](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-epimutation-load)
290. [Shape of departing regions](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-morphology)
291. [Overdispersion between pixels](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-overdispersion-between-pixels)
292. [Places called, with genes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-places)
293. [Angular spectrum of the Globe](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-spectrum)
294. [Maintenance by region](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-regions)
295. [Each region's angle over its floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-regions-regions)
296. [Regions changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-regions-regions-changed)
297. [Tilt of the map (monopole and dipole)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-tilt)
298. [Sky in the mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sky)
299. [The Locator: places that depart, at full resolution](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where)
300. [Places gaining marks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-gain)
301. [Places losing marks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-loss)
302. [Pixels tested](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-pixels)
303. [Variant check of each place](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-variant-check)
304. [Every flagged place, side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare)
305. [Every flagged place, side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places)
306. [Places flagged by two or more readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places-flagged-by-two-or-more)
307. [Readings without places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-unplaced)
308. [Places judged per reader](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged)
309. [Places judged per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged-cell)
310. [Places judged changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged-changed)
311. [Departures by region family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-regions)
312. [Region families](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-regions-families)
313. [Shape of losses on single molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape)
314. [Expected under the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-expected)
315. [Molecules read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-molecules)
316. [Sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-sites)
317. [Whole-sample shape reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-whole)
318. [By window size](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-windows)
319. [The fragment channel](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel)
320. [Fragment size profile (short/long)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1)
321. [Nucleosome footprint](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2)
322. [Nucleosome positioning sharpness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f3)
323. [Fragments versus methylation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f4)
324. [Anomalous molecules, scored first](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-anomalous)
325. [Read-level cell of origin](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-assignment)
326. [All-bare-site background](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-background)
327. [Sporadic versus coordinated writing](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-blocks)
328. [Loss runs on molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-loss-runs)
329. [Sibling-pair molecule classes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-siblings)
330. [U/X/M molecule fractions on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-uxm)
331. [Fragment-length windows](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-windows)
332. [Array's own fixed-probe line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-needed-line)
333. [CpGs this array can report](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-n-cpgs)
334. [Probes placed on a CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-keyed)
335. [Probes with a value](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-with-value)
336. [Atlas cell named for the sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-cell)
337. [Atlas layers applied to this sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers)
338. [Unmethylated runs of the present cells](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs)
339. [Loose and highly methylated domains](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains)
340. [Library purity rule](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule)
341. [Brightness (level-scale interval)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-brightness)
342. [Array's own calibration line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification-calibration-line)
343. [EPIC v2 through SeSAMe](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-epic-v2)
344. [Hard failures at intake](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-hard-failures)
345. [Calibration line and certificate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-line)
346. [Masks before the call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-mask)
347. [Read-half noise and its null test](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-noise)
348. [Intake (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake)
349. [Array platform](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-array-type)
350. [Bead-count check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-bead-qc)
351. [Call rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate)
352. [Call-rate status](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate-status)
353. [Control-probe check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc)
354. [Control-probe measurements](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc-metrics)
355. [Detection-p check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-detection-qc)
356. [EPIC identity-site coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-epic-identity-site-coverage)
357. [450K coverage gate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-coverage-gate)
358. [450K reference coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-reference-coverage)
359. [File integrity](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-integrity-status)
360. [Probes with 3 or more beads](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-bead-count-ge-3)
361. [Probes detected](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-detected-p-le-01)
362. [Sex predicted from the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-predicted-sex)
363. [Sex check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-sex-check)
364. [Borderline checks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-borderline)
365. [Stopping checks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-hard-fail)
366. [Intake verdict](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-verdict)
367. [Stage 1 record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage1-qc)
368. [Laboratory false-call correction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction)
369. [Atlas laboratory's floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-atlas)
370. [This sample's floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample)
371. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample-se)
372. [Shift applied](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-shift)
373. [Depth (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-depth)
374. [Read halves (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-halves)
375. [The reference used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference)
376. [Sequencing atlas used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-atlas-v3)
377. [Calibration terms used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-calibrated-terms)
378. [Reference files checked](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-files-checked)
379. [Atlas columns on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-law-calibration)
380. [References refused](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-refused)
381. [Report safeguards](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards)
382. [Claim scan](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-claim-scan)
383. [Red flags](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-red-flags)
384. [Genetic sex from the molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex)
385. [Agreement with the record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-agreement)
386. [Sex read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-read)
387. [Self-tare II (alias)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-selftare-ii)
388. [Intake (sequencing)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake)
389. [File checks failed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake-file-checks-failed)
390. [Depth and coverage of the run](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values)
391. [Atlas CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-atlas-sites)
392. [Median calls per CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-median)
393. [10th percentile of calls per CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-p10)
394. [Genome coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-genome-coverage)
395. [CpGs with a call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-any-call)
396. [CpGs with a value](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-value)
397. [CpGs set aside before any reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside)
398. [Set-aside mask](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside--aside)
399. [Set aside, by reason](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-by-bit)
400. [Calls set aside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-calls-total)
401. [CpGs left out](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-cpgs-left-out)
402. [Reasons applied](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-set-aside-from-readings)
403. [Probes detected (Stage 1)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-stage1-detection)
404. [Probes carried forward](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-stage1-n-cpgs)

</details>

