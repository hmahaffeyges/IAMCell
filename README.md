**IAMPerformance Inter-Domain Research Institute**

# IAMCell: Physics of Informational Fidelity & Metrology in the Methylome

IAMCell measures DNA methylation as what it physically is: not a static mark, but a dynamic record whose fidelity is held against constant loss and paid for in real time, in ATP at the cell's own temperature, the way a powered circuit holds its state. Its error and its cost are set by thermodynamics, not described by statistics after the fact.

We offer the field a physically derived reference scale for DNA methylation: an energy scale in units of k_BT whose fixed points (a lower bound, a reference point and an upper bound) are computed from the free energy of ATP hydrolysis and the cell's temperature, not set from control samples. Its values are traceable to the SI's defining constants and stated with their uncertainty, and each laboratory enters only through a measured calibration term. The scale follows from a candidate physical law, the foundation of the Informational Actualization Model; we call its application a physical metrology of the methylome. Most research focuses on location; ours focuses on performance. Where the field asks what and where, we ask how and why. Instead of only looking for answers in what has already been recorded, we are asking questions no one has asked before.

## Why this matters

**A record that has to be paid for.** Most of the field knows DNA methylation as marks that are written and then copied. Physics sees something more: a record that is lost continuously and restored continuously, paid for as it goes, the way computer memory is refreshed or a quantum bit is error-corrected. Landauer showed in 1961 that settling one bit costs at least *k*<sub>B</sub>*T* ln 2, and this was verified directly in 2012 (Bérut et al., *Nature* 483, 187). Jacobson showed in 1995 that the same thermodynamics, applied at horizons, yields Einstein's field equations as an equation of state (*Phys. Rev. Lett.* 75, 1260). IAM's Law, a candidate law of physics offered here for test, names the surface where the price is paid: for the cell, the chromatin at 310 K, with the coin of one ATP. *Established:* Landauer, Jacobson. *Candidate law:* IAM's Law. *Derived from it:* everything below.

**From comparing to measuring.** Because the record's running cost is fixed by physics, so are the marks on its gauge: the floor, the reference point and the ceiling come from ATP and temperature, not from a control group. One sample, read cell type by cell type, gets a distance from the reference point and from the ceiling, with its uncertainty. The field's four hard limits remain: the chemistry destroys the sample, bulk samples average cells together, single cells give sparse data, and the cell's own machinery is noisy. What changes is the comparison: a frozen snapshot is read against a derived steady state, not against other people. The noisy spread the field has learned to describe statistically is predicted from the start (maintenance error rate 0.0445 per site, 21.45 restores per loss, 3.07 *k*<sub>B</sub>*T* per held mark). The predicted efficiency, 14.6 % of each ATP, met the 14.7 % measured in cells.

**Both records on the chromatin surface.** The surface IAM's Law names, the chromatin, keeps two records at once: its methylation, and the packing of its DNA on nucleosomes. A paired-end sequencing read carries both: its methylation calls, and its two ends, where the DNA was cut between nucleosomes. From the same press of the button, IAMCell also reads the fragment channel: the fragment size profile (DELFI's short and long classes), the nucleosome footprint at open chromatin (Snyder's and Griffin's windows) and how sharply nucleosomes are positioned. Each is read with established geometry and organized by the law, in firm and loose regions split at the law's point l* = 1/e, and each cell's fragment pattern is checked against its methylation on the same molecules. That the positioning should blur as a region loosens is a lead these readings are built to test. The fragment channel needs an aligned paired-end BAM file; on a methylation-only file it says so and gives no number.

**What a researcher can do with it.** Run the one button on your own sequencing or array data. Check the result against the known-answer samples that ship with the chain, then against the derivation, which is open line by line. Every number in the output is tagged by how it is known: derived, measured, or established.

## IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading; whole-chain known-answer test in progress |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once; the reference laboratory needs none (term 1) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars; real plasma runs in progress |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), coin flip ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
| **Partially methylated domains** | regions found by segmentation (hidden Markov models or tuned thresholds), a yes-or-no call | a continuous looseness for every domain, with the turning point at the constant 1/e from the law | the boundary is the same in every sample and every laboratory; a domain's state is a number, not a call | domain amount 0.2928 predicted, 0.291 measured blind |
| **Disorder in the methylation record** | methylation entropy and related scores, read against control samples; no expected value for a maintained cell | the expected disorder of a maintained cell is fixed by the law (steady-state maintenance error 0.04454), so the same counts become a distance on the scale | disorder read as departure from a known value, not as rank among samples | planted known-answer check met on molecules drawn on the law |
| **Telling person-to-person difference from counting noise** | replicate concordance across samples | split-half noise maps at every CpG (a cosmic-microwave-background method), separating the counting from the person | an uncertainty for each CpG that says how much is the person and how much is the measurement | built in the atlas (noise maps 1 and 2) |
| **Change within one person** | a sample compared with population ranges | the person's own share of variance (one sixth, from the double helix) cancels against the person's own cells and earlier samples | a narrower, person-specific width for change over time and for one organ against the person's other cells | width 0.096 to 0.088 on the planted check; false calls 4.3 %, planted organ caught 97.7 % |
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


### What knowing the equations of state lets you do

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

## The four releases

| Folder | Release | Record |
|---|---|---|
| [`1_atlases/`](1_atlases/README.md) | **IAMCell Atlases**: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays | published |
| [`2_reference_scale/`](2_reference_scale/README.md) | **IAMCell Reference Scale**: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature | in preparation |
| [`3_deconvolution_suite/`](3_deconvolution_suite/README.md) | **IAMCell Deconvolution Suite**: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit | in preparation |
| [`4_fidelity_suite/`](4_fidelity_suite/README.md) | **IAMCell Fidelity Suite**: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA | in preparation |
