# IAMCell Fidelity Suite

**IAMCell Fidelity Suite: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA**

*Record:* DOI reserved; the record is published when the release is complete.

A suite, in the field's word (as in wgbstools); a reference measurement procedure, in metrology's. One sample goes in (WGBS or targeted sequencing molecule files, or array intensity files); out comes, for the whole sample and for every cell type found in it, a reading on the reference scale with its uncertainty: how far it sits from the reference point 1, from the lower bound and from the upper bound. It requires the other three releases and lists them as dependencies.

**What it contains.**
- **Intake and meters**: file, genome build and sex checks, conversion and sequencing-error rates, read-end damage, duplicates and copy overdispersion, depth, variant and pile-up masks, the counting band, and each laboratory's single calibration term; array control probes, background and dye bias.
- **Readings on the law, methylated side**: the maintenance error rate against the law, the energy holding each methylated CpG, the share of each ATP coin kept, the coins paid per restore, loss by molecule length and between neighboring CpGs, run lengths of consecutive losses (processive against distributive), and error in loose against highly methylated domains.
- **Readings on the law, unmethylated side**: the stray (de novo) writing rate against the writer's selection 1/(1 + D), the response to domain looseness, the active demethylation share, and stray methylation at never-marked CpG islands.
- **Entropy**: methylation entropy at identity CpGs against the law's entropy, by compartment, and the headroom to the upper bound.
- **The Law Sphere**: each sample's distance from the law's predicted state on the sphere of methylation states (Fisher-Rao angle, overlap and fidelity), and its distance from the atlas.
- **The Globe**: the genome on an equal-area map, each pixel against the law: changed places and blocks with false-discovery control, their clustering, scale spectrum, shapes and large-scale tilt, region families, and two samples of one person compared pixel by pixel.
- **The Locator**: which places, genes and windows depart, with coupling and run lengths against independent sites at each CpG's own steady-state maintenance error.
- **Statistics and reporting**: GUM uncertainty, jackknife errors, null tests, end-to-end simulation, within-person change between two samples, and the report, with the operator's procedures (SOP) and every function documented (Decoder).

**What is new.** Each reading is a measurement against a physically derived reference point rather than a comparison with controls, so one sample suffices, cell by cell, and the answer does not move with the choice of controls.

**The Locator.** Where most methods say only that a sample differs, the Locator says where. It reads one sample against IAM's Law four ways (single places, region families, windows along single molecules) and names every called place: nearest gene, promoter or body, island context and array visibility, with a guard against common genetic variants. It reads the whole genome, so it finds departing blocks far from genes and in regions no array probes, each with its false-discovery bound and detection limit.

**Calibration.** The law's maintenance error is per site: a maintained CpG reads 1 − ε (95.55 %). The counter of isolated losses also needs both neighbors held, and that factor, (1 − ε)², is in its expectation as counting geometry. With it, the atlas laboratory's term is 0.919 (95 % 0.909 to 0.936 by cell type, 174 libraries), one number for the laboratory. Every other laboratory carries one measured term relative to it, the same for every cell type and site, measured once on its own libraries. Batch correction as the field does it (ComBat and its methylation forms) instead fits two parameters per CpG per batch from each study's own samples and pulls batches toward their average; one number per laboratory against a fixed scale cannot absorb a cell-specific change, so a laboratory that needed one would fail its calibration visibly.

**The fragment channel, from the same press.** With an aligned paired-end BAM of the library (`--fragment-bam` beside `--pat`, or `--bam` alone), the one button also reads where and how the DNA was cut: the fragment size profile (short 100-150 bp against long 151-220 bp; Cristiano et al. 2019), the nucleosome footprint at open chromatin (Snyder et al. 2016; Doebley et al. 2022) and the sharpness of nucleosome positioning. Each is read with established nucleosome geometry (147 bp core, 167 bp fragment) and organized by IAM's Law: in firm and loose regions, split at l* = 1/e by each region's looseness on the atlas. Each cell's fragment pattern is checked against its methylation on the same molecules, a second channel from the same DNA. The readings also test whether nucleosome positioning follows the domain's looseness; every fragment reading is checked on planted data with a known answer. With a methylation-only file the channel says it needs the BAM and gives no number.

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading; whole-chain known-answer test in progress |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once (the reference laboratory's: 0.927) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars; real plasma runs in progress |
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

*Current practice as described in:* Bell et al. 2011; Landau et al. 2014; Feng et al. 2014 (DSS); Gorski et al. 2005; Johnson et al. 2007 (ComBat); Wang et al. 2025 (ComBat-met); Laird et al. 2004; Fu et al. 2010; Xie et al. 2011.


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
> - **One sample measured on that scale, with no control samples**: one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term.
> - **Each cell found in plasma scored on the law at its own looseness**: after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls.
> - **The person's sixth: within-person readings with a derived person share of 1/6**: one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell.
> - **The angle to the law (Fisher-Rao angle), its power factor and its fidelity**: places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way.
> - **Reading the genome the arrays cannot see**: the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million.
> - **HEALPix equal-area pixelization** *(from cosmic-microwave-background analysis)*: places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person.
> - **pseudo-C_ℓ power spectrum of a masked map (MASTER)** *(from cosmic-microwave-background analysis)*: measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome.
> - **Minkowski functionals** *(from cosmic-microwave-background analysis)*: describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative).
> - **monopole and dipole removal** *(from cosmic-microwave-background analysis)*: measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **The Locator: where the writing departs, read four ways and named**: the field calls differentially methylated regions between groups of samples, against controls; the difference: reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new.


</details>

## Contents

**Intake, meters and calibration** (22)

- [Sample intake checks (file, genome build, conversion, coverage, duplicates)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01) — in use
- [Genetic sex from the molecules](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02) — in use
- [Per-chromosome CpG coverage](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03) — in use
- [Read depth (calls per CpG, per unit)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04) — in use
- [Conversion correction to the reference's scale (to_ref)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04) — in use
- [Bisulfite non-conversion rate (CpH, lambda spike-in)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05) — in use
- [Sequencing T>C error rate](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06) — in use
- [Islands meter (library false-call floor)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07) — in use
- [Pile-up mask](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07) — in use
- [M-bias / read-end damage](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08) — in use
- [Variant guard (common-variant CpG mask)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09) — in use
- [Split-half reproducibility (noise-corrected)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10) — in use
- [Laboratory term (instrument calibration to the law)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11) — in use
- [Genome build and sex chromosomes](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11) — in use
- [Counting band](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12) — in use
- [Reference integrity and provenance](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13) — in use
- [CpG-density standardization](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15) — in use
- [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21) — in use
- [Array dye bias, background and probe-type normalization](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22) — in use
- [Array probe and sample quality](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23) — in use
- [Copy overdispersion (read-half phi)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24) — in use
- [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25) — in use

**Readings on IAM's Law** (31)

- [Maintenance error rate at methylated CpGs (observed over the law)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01) — in use
- [Stray writing rate at unmethylated CpGs (1/(1+D))](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01) — in use
- [Normalized methylation entropy at cell-identity CpGs](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01) — in use
- [Maintenance error rate (raw), interior lone losses on held reads](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02) — in use
- [Writer selectivity (odds against writing a unmethylated site)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02) — in use
- [Methylation entropy ratio by genomic compartment](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02) — in use
- [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03) — in use
- [Distance to maximum entropy (headroom)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03) — in use
- [Retention energy per methylated CpG](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04) — in use
- [Response of the unmethylated side to domain looseness (kappa)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04) — in use
- [Sensitivity: entropy shift per 1 % methylation loss](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04) — in use
- [Thermodynamic efficiency of the methylation hold (phi)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05) — in use
- [Active demethylation share (TET share of losses, e)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05) — in use
- [Island and PMD regions (entropy, level change)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05) — in use
- [ATP cost per restore (coins paid per mark restored)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06) — in use
- [Stray-traffic power (t)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06) — in use
- [Push lost per e-fold of domain looseness (drive slope)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07) — in use
- [Stray hypermethylation at never-marked CpG islands (array and off-array)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07) — in use
- [Hold alarm (steady-state maintenance error vs reference, in sigma)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08) — in use
- [Restore balance of the unmethylated record](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08) — in use
- [Steady-state maintenance error by molecule length and by CpG distance](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09) — in use
- [Loss over-dispersion across molecules](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10) — in use
- [Co-methylation loss between neighboring CpGs](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11) — in use
- [Run lengths of consecutive losses (processive vs distributive)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12) — in use
- [Error in firm vs loose (intermediate) tiles](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13) — in use
- [PMD fraction (loose share L)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14) — in use
- [U/X/M read fractions](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15) — in use
- [Mitotic clock (epiTOC2) gain and loss](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16) — in use
- [Late- vs early-replication hypomethylation](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) — in use
- [Whole-sample maintenance error in a mixture](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18) — in use
- [Retention energy per CpG (map, kT)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20) — in use

**The Law Sphere** (15)

- [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f01) — in use
- [Regions changed on the information sphere](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02) — in use
- [Angle to the law's predicted state, and its alarm over the counting floor](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f03) — in use
- [State fidelity to the law (cos^2)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f04) — in use
- [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f05) — in use
- [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f06) — in use
- [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f07) — in use
- [Law Sphere readings per tissue family (Jobs)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08) — in use
- [Distance between methylation states (Fisher-Rao, Bhattacharyya)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-t12) — in use
- [Methylation entropy (Shannon entropy)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-t16) — in use
- [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v01) — in use
- [Suddenness by region (where restores come in bursts rather than steadily)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v02) — in use
- [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v03) — in use
- [Coin size by cell type (ATP free energy per type)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v04) — in use
- [Methyl-donor pressure (SAM/SAH) by tissue](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-v05) — in use

**The Globe and the Locator** (25)

- [Spatial clustering of departures (entropy side, whole genome, own cell)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01) — in use
- [Epimutation load (stochastic epigenetic mutations, SEM load)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02) — in use
- [Overdispersion of maintenance error between regions](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03) — in use
- [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04) — in use
- [Differentially methylated blocks (genome globe; on X/Y separately)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05) — in use
- [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07) — in use
- [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08) — in use
- [Array-blind regions](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09) — in use
- [Per-CpG detection limit at sequencing depth](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10) — in use
- [Region families (copy timing, clock, islands, domains runs)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12) — in use
- [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13) — in use
- [Changed places vs reference chance-call allowance](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14) — in use
- [Morphology of methylation-departure regions (Minkowski functionals)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15) — in use
- [Large-scale tilt of the departure map (monopole, dipole)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16) — in use
- [Equal-area genome map (HEALPix pixelization)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02) — in use
- [Null tests (shuffled and sign-flipped)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04) — in use
- [Scale of departures along the genome (angular power spectrum, MASTER)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05) — in use
- [Shape of departing regions (Minkowski functionals)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06) — in use
- [Mean and large-scale tilt of the departure map (monopole, dipole)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11) — in use
- [False discovery rate (Benjamini-Hochberg)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20) — in use
- [Mitotic clock CpGs (epiTOC2)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21) — in use
- [Replication timing (Repli-seq)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22) — in use
- [Block-shuffle null](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32) — in use
- [Index of dispersion](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34) — in use
- [Within-person comparison of two samples (difference imaging)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35) — in use

**Methylation arrays** (10)

- [Array intake QC (control probes, detection p, bead counts, call rate, sex)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01) — in use
- [noob background and dye-bias calibration; SNP-probe array noise read](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02) — in use
- [Array noise index and gate](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03) — in use
- [Normalized methylation entropy at identity CpGs (arrays)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06) — in use
- [Spatial clustering of departures (arrays)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07) — in use
- [Array globe of per-CpG departure from atlas](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09) — in use
- [Fisher-Rao distance from the expected reference state (arrays)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10) — in use
- [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11) — in use
- [Derived physics in the array readings (law levels through the array transfer, pooled sites)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12) — in use
- [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r13) — in use

**Statistics and uncertainty** (9)

- [Within-person change between two samples](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i01) — in use
- [Group shift (two groups of one series)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i02) — in use
- [Blind analysis and pre-registration](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t08) — in use
- [End-to-end simulation (inject and recover)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t09) — in use
- [Cross-calibration of two methods (Bland-Altman)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t10) — in use
- [Measurement uncertainty (GUM)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t17) — in use
- [Jackknife errors](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t18) — in use
- [Report safeguards: claim scan, scope, red flags](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s02) — in use
- [The sample's results report: every result in its place, with its gauge and operating range](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s03) — in use

## The equations of state in plain words

<details><summary><b>Show: The equations of state in plain words</b></summary>


A methylated CpG is not a stored bit sitting still. It is a record kept alive by payment: the cell pays in ATP, at its own temperature, to put back the marks it loses. Given what one payment is worth, the equations say what the kept record must look like. In order (each in full in [IAM's Law](../5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md#law)):
1. **The coin.** M = ΔG_ATP / (N_A k_B T) = 20.94: one ATP counted in thermal kicks at body temperature. This number and the temperature drive everything that follows.
2. **The floor.** 1/(1 + e^M) = 8.05e-10: the best fidelity one coin could buy, the physical limit. Below it a cell cannot hold its identity.
3. **The hold.** A methyl transfer costs one SAM, two coins. A push of that size restores a lost mark 21.45 times for every time it fails, so a maintained methylated CpG carries an error of 0.04454: a level of about 95.5 %, predicted from physics, not read off control samples.
4. **The price of fidelity.** The energy holding each mark is ln 21.45 = 3.07 k_BT, 14.6 % of each coin (measured 14.7 %). The rest is dissipated as heat: the cost of keeping the record. A paid pump keeps at most a third of what it pays.
5. **The neighborhood.** A site's hold weakens with how loose its surrounding domain is, and the turning point is exactly 1/e. The field draws partially methylated domains by segmentation; here their boundary is a constant of the law.
6. **The unmethylated side.** At CpGs the cell keeps clear, the writer makes one selection step whose strength also comes from M: ln D = E_hold + 1 = 4.07 at the turning point, rising as the sample's loose share falls. That is why islands stay clear, with a stray mark about 1 call in 59 or fewer.
7. **The ceiling.** Every identity site at a coin flip: the full surface written. Right of the reference point means more writing; tumors sit there and keep their identity.
8. **The person.** The double helix (no mark, one or two) gives one sixth of person-to-person variance, which a person carries across all their cells; it cancels when a person is compared with themself.
9. **The restore balance.** Held and lost marks at a site balance at 0.3489, between 1/3 (nothing lost) and 2/3 (a coin flip): one number that says how a cell's record is being kept, read the way an operator reads the balance of a grid.

In practice the reference point, the floor and the ceiling come from physics. One sample, measured cell by cell, gets a position on a fixed scale with its uncertainty: how much more or less writing than the law predicts, and how far from either end.


</details>

## Calibration and thermodynamics

Reference materials and inter-laboratory studies (NIST's methylation standards, the EpiQC consortium) calibrate the thermometer: every instrument gives the same number for the same DNA. IAM's Law is the thermodynamics: it says what that number should be in a living cell, from physical constants, before anyone measures. The two meet in one place only, the laboratory's term: one number per laboratory and protocol, the same for every cell type and every CpG, so it cannot absorb biology. That gives a direct test of the law: a laboratory must need the same term for every cell type. If it needed a different term per cell type, the law would be failing there, not being calibrated.

What this allows:
- **across laboratories:** each sample is read with its own laboratory's term, so both land on one scale;
- **within one person:** the person's own sixth cancels, so a change is judged against a narrower range than a comparison between two different people (two samples: five thirds of W² instead of two W²), though wider than one sample read against the law alone;
- **a single sample:** read against the law alone.

## What each quantity says about the cell

<details><summary><b>Show: What each quantity says about the cell</b></summary>


| Quantity | What it says about the cell | Rows |
|---|---|---|
| Loose share L | how much of its region runs near the coin flip (its partially methylated domains) | [C14](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14) |
| Maintenance error rate on the law | how well its maintained methylated sites keep their marks, against the law's expected losses (1 on the law, right of 1 more writing); its retention energy in k_BT | [C01](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01), [C04](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04), [B16](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16) |
| Held slope (drive slope) | how strongly domain looseness costs it hold | [C07](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07), [C13](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13) |
| D and the stray writing rate | how rarely it writes by mistake at sites it keeps unmethylated, and how that changes with looseness | [D01](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01), [D02](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02), [D03](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03), [B17](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17) |
| κ and the stray power t | how the unmethylated side answers its domain compared with the methylated side | [D04](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04), [D06](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06) |
| Writer/eraser share e = 1 + t − κ | how much of its upkeep is active erasing | [D05](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05) |
| Strays at never-marked islands | its writing noise on islands no cell type writes, after the run's meter is removed | [D07](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07) |
| Restore balance | how its restores stand against its losses: 1/3 a perfect hold, 2/3 a coin flip | [F07](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f07), [D08](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08) |
| Entropy at identity CpGs, and headroom | how disordered its identity sites are, against the law and against the full surface | [E01](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01), [E03](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03) |
| Mitotic clock sites; copy timing | errors made heritable where the clock ticks; loss in late against early replicating DNA | [C16](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16), [C17](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) |
| Coupling, loss runs, overdispersion | whether losses fall singly or together, evenly or on a few molecules, and the run's copy noise | [C10](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10), [C11](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11), [C12](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12), [K24](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24) |
| Angle to the law, power factor | how far its whole record stands from the law's predicted state, in one geometry | [F03](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f03), [F05](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f05) |


</details>

## A translator: IAMCell's words and the field's

| IAMCell | What the field calls it |
|---|---|
| `Held side, held sites` | methylated CpGs kept by maintenance methylation (DNMT1 after each division) |
| `Held error` | maintenance failure; at the read level, discordant reads (PDR) |
| `Unmethylated side, bare sites` | CpGs the cell keeps unmethylated: CpG islands, active promoters |
| `Strays` | aberrant or spurious de novo methylation; epimutations |
| `Writer / eraser` | DNMT1, DNMT3A and DNMT3B / TET enzymes (active demethylation) |
| `D` | how selective the writer is against marking an unmethylated site (about 60 to 80 to 1) |
| `Loose territory, L` | partially methylated domains (PMDs), the PMD fraction |
| `Strays on unused islands` | CpG island hypermethylation, a classic early sign in cancer |
| `Hemi-methylation at held sites` | P_H = 2ε(1 − ε) = 0.085 on the law, strands independent; published single-copy loci 4-7 %, repeats 9-14 % |
| `The laboratory's term` | a calibration certificate: one constant per laboratory and protocol |
| `The operating range` | a measurement uncertainty interval (GUM, k = 2): the counting part plus the person-to-person width |
| `Exceedance` | a reading outside the operating range: re-checked and monitored, never a diagnosis |

## What IAMCell is, and how one sample is read

### What it measures
IAMCell reads DNA methylation from a single sample and places each cell type in it on a fixed scale. The scale comes from IAM's Law: every irreversible write of a record pays at least k_BT ln 2 per bit on the surface that holds it, at that surface's own temperature. For a cell the surface is chromatin at body temperature and the payment is one ATP. From those two outside numbers the law gives the expected value of every CpG, so a sample is measured against physics, not against other samples.

The scale has three fixed marks:
- **the floor** on the left: the least writing a cell can run on and still keep its identity;
- **1, the reference point**: the law's expected state for that cell type;
- **the ceiling** on the right: the full surface, every identity site at a coin flip.

A reading right of 1 means more writing than the reference point, toward the full surface. Tumors read there, and they keep their identity. A reading outside the operating range around 1 is an exceedance: it is re-checked and monitored, never a diagnosis.

### Why a fixed scale matters
No one reads a methylation level directly. Bisulfite chemistry, the sequencer, alignment and the counting rules all shift the numbers a little, so two laboratories reading the same blood report different levels. Without an expected value the field can only compare: a sample against controls run beside it, normalized toward them. The answer then moves when the controls change, and there is no zero and no scale.

IAM's Law supplies the expected value. Every maintained CpG has a steady-state maintenance error of 0.04454 (a level of 95.55 %) at the reference looseness, and every CpG has its own value from its neighborhood. Calibration then becomes ordinary metrology. A thermometer is calibrated at a fixed point, not by averaging other people's foreheads; in the same way, one known thing is read on the instrument, compared with its known value, and one correction is recorded.


<details><summary><b>What happens to one sample, in order</b></summary>

1. **The sample is read in.** Sequencing (molecule files, aligned reads or raw reads) or methylation arrays (450K, EPIC v1, EPIC v2, or level files). Every input and specimen route is listed in sop/INPUTS_AND_REFERENCES.md.
2. **The run's own errors are measured first** ([sample quality](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#sec-meters)). Before any biology is read, the chain measures how this particular run distorts the numbers. It reads places where the right answer is already known: CpG islands that every cell type keeps unmethylated should read zero, so whatever they read is this run's own false-call rate. Conversion, sequencer miscalls, damage, duplicates and the run's own scatter are measured the same way. The readings are corrected for them, as a scale is zeroed before anything is weighed.
3. **The sample is put on the law's scale.** Each laboratory's counter reads held marks with one constant factor of its own (its term), measured once on that laboratory's purified cells. It enters the law's expectation on held calls; for the atlas laboratory it is 1. Each molecule then carries its own expected value: its length, its CpGs each at its own neighborhood, and the cells present at their shares. There is no group average anywhere, which is why one thin plasma sample can be read.
4. **The cells present are identified** ([identification](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#sec-deconvolver)). The steps follow Planck's order:
   1. set aside markers that cannot be trusted;
   2. calibrate this sample's background;
   3. weigh each marker by its information;
   4. call the cells present, with an unknown-cell column for any tissue the atlas does not hold;
   5. confirm each one;
   6. map what the named cells cannot explain.
5. **Each cell is scored on IAM's Law** ([readings on the law](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#sec-law_readings)). Each cell is scored at the places where only that cell is held, or only that cell is bare. The scores are its maintenance error rate (methylated side), its stray writing rate (unmethylated side) and its entropy, each against the law's reference for that cell.
6. **Each cell is confirmed across independent evidence.** A cell counts as present when the call holds and evidence of another kind backs it: other CpGs (the two marker halves, its birthmarks), or other physics (the [Information Sphere](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere_law_sphere.md#sec-sphere), the restore balance on its own molecules, its nucleosome footprint). Only confirmed cells' scores are reported. Any other cell is listed with its score withheld and the reason.
7. **Changes are located along the genome** ([Globe and Locator](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#sec-globe)). Every place a reading flags is named with its genes and set beside the other readings in one table.
8. **The report** gives each reading with its uncertainty, its operating range and its place on the scale.


</details>

### What is derived and what is measured
- **Derived from physics:** the expected value at every CpG, the floor, the reference point and the ceiling.
- **Measured once, by role:** each laboratory's term; the person-to-person width.
- **Measured in every sample:** its own error meters and its scatter.

### How to read a row
Each row is one thing the chain calculates: the question it answers, its equation, what it does, which pieces of IAM's Law it uses, how it works, how it was tested, its counterpart in cosmology and in power-system terms, and where it sits in the chain. **Basis** says where the row's reference comes from:
- **DERIVED:** the reference is IAM's Law, with nothing fitted to biology.
- **MEASURED:** read from data because the law cannot give it; the reason is stated on the row.
- **MEASURED BY ROLE:** stays measured because of its job (a laboratory's calibration, a person-to-person difference).
- **STATISTICS:** a counting or resampling method.
- **RULE:** a data rule.
- **ESTABLISHED:** a published method or annotation.

## Methods brought from cosmic-microwave-background analysis

<details><summary><b>Show: Methods brought from cosmic-microwave-background analysis</b></summary>


Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **HEALPix equal-area pixelization** | divides the sky into pixels of equal area so that every pixel weighs the same in a map and in its statistics | places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Górski et al. 2005 ApJ 622:759; Zonca et al. 2019 JOSS 4:1298 |
| **pseudo-C_ℓ power spectrum of a masked map (MASTER)** | measures how much of a map's structure sits at each angular scale, correcting for the parts of the sky that are masked | measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Hivon et al. 2002 ApJ 567:2 |
| **Minkowski functionals** | describe the shape of the regions above a threshold in a map (area, boundary length, number of connected pieces and holes) | describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative) | new to DNA methylation (no prior use found in a literature search, 2026-12-11); used in imaging texture analysis, not in methylation | Mecke, Buchert & Wagner 1994 A&A 288:697; Schmalzing & Górski 1998 MNRAS 297:355 |
| **monopole and dipole removal** | measure and remove a map's overall offset and its largest-scale tilt before the finer structure is read | measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Bennett et al. 2003 ApJS 148:1 |


</details>

## Methods from information geometry, engineering and this work

<details><summary><b>Show: Methods from information geometry, engineering and this work</b></summary>


Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **One sample measured on that scale, with no control samples** | this work | one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term | single-sample readings in the field (for example epigenetic clocks, entropy, epimutation load) are trained on or defined by a population; a reading against a physics scale needs none | this work |
| **Each cell found in plasma scored on the law at its own looseness** | this work | after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls | cfDNA methods report which cells are present (shares); scoring each found cell's writing on a fixed scale is new | this work |
| **The person's sixth: within-person readings with a derived person share of 1/6** | this work (the double helix: a CpG pair holds no, one or two tags) | one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell | within-person designs exist; a derived (not fitted) person share is new | this work |
| **The angle to the law (Fisher-Rao angle), its power factor and its fidelity** | information geometry; electrical power engineering | places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way. In a power grid the bus angle between two points says how far one is pulled from the other; here it says how far the sample is pulled from the law, in one number with a stated scale | no use in DNA methylation found (literature search 2026-12-11); information geometry has been applied to single-cell gene expression | Rao 1945 Bull. Calcutta Math. Soc. 37:81; Bhattacharyya 1943 Bull. Calcutta Math. Soc. 35:99 |
| **Reading the genome the arrays cannot see** | this work | the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million. The chain flags where an array is blind, so the absence of an array call is not read as absence of change, and it reads stray writing at CpG islands that every cell type keeps unmethylated, including 3,101 islands with no array probe at all; the Globe and the Locator read departures across the whole genome, inside partially methylated domains and repeats where arrays have few probes | array studies read only probed sites; whole-genome reading on the law is new | this work |
| **The Locator: where the writing departs, read four ways and named** | this work; DMR calling and FDR control from the field | the Locator answers where: it turns a sample's departures from the law into named places in the genome, in four ways, each read against IAM's Law with false discoveries controlled (Benjamini-Hochberg 5 %) and its own detection limit printed. (1) BY PLACE: every pixel of the genome map, the loss side at CpGs the cell holds and the gain side at CpGs it keeps unmethylated, against the law's level for the cells found at the sample's shares; counting noise with the sample's own overdispersion and the person-to-person width; each place carries a loss or gain direction. (2) BY REGION FAMILY: groups of pixels read together, so a change too weak at one CpG shows across a region: replication-timing domains (late and early, for each cell family), the epiTOC2 mitotic-clock sites, CpG islands one by one and in runs of 100; a person's shift moves a whole group together, so it is modeled as one shift. (3) BY WINDOW, ALONG SINGLE MOLECULES: in 2 kb and 10 kb windows, whether losses cluster on the same molecule (coupling, and runs of 2, 3 and 4 or more) against independent sites each at its own steady-state maintenance error; clustered loss is a different signature from scattered loss. (4) NAMING: every called place is named from the gene library carried with the chain: nearest gene and distance, promoter or gene body, island, shore, shelf or open sea, and whether any array probe covers it; places no array can see are counted. A variant guard marks places where a common genetic variant creates or destroys the CpG, so genetics is not read as methylation. Because it reads the whole genome, it finds departing blocks far from genes, inside partially methylated domains and repeats, and names the gene nearest to each (an address, not a claim that the block regulates that gene). | the field calls differentially methylated regions between groups of samples, against controls; reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new | Benjamini & Hochberg 1995 JRSS B 57:289; Teschendorff 2020 Genome Med 12:56 (epiTOC2) |


</details>

## Details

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

<details><summary><b>Instruments in this release</b></summary>

<details><summary>Intake, meters and calibration (25)</summary>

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
| Library purity rule for coefficients | Admits only libraries at purity 0.85 or above into the calibration of coefficients read across a cell type's libraries, and extrapolates the remainder to purity 1, so the reference tables carry the single-cell-type coefficient rather than one diluted by other cells. | STATISTICS | in use |
| Plasma all-bare-site background (fully written fragments, unowned by any atlas cell) | Measures the background of fully written (fully methylated) plasma cfDNA fragments at CpGs that every atlas cell keeps unmethylated, and its donor-to-donor spread, so it can be carried as its own term and removed before bare-side scoring of cells in plasma. | CALIBRATION | in use |
| Array dye bias, background and probe-type normalization | Corrects raw array IDAT intensities for dye bias, optical background and the Type I/Type II probe-chemistry offset (noob plus probe-type normalization) before any beta value is computed, so array methylation levels sit on a common scale for later scoring. | CALIBRATION | in use |
| Array probe and sample quality | Holds an array sample at intake unless its file integrity, bisulfite-conversion, hybridization and extension control probes, detection p-values, bead counts and at least 80% coverage of the reference CpGs all clear their thresholds, so array beta values are trusted only when the CpG signal can be to | STATISTICS | in use |
| Copy overdispersion (read-half phi) | Measures the sample's own overdispersion of methylation calls from two independent halves of its reads, so every Deconvolver fit, jackknife error and sampler uses the scatter actually present in that run rather than an assumed inflation factor. | STATISTICS | in use |
| Metering uncertainty of every whole-sample reading (counting, and genome-block resampling) | Gives every whole-sample reading its own uncertainty from this run, so each reading's operating range can be drawn, an exceedance told from counting, and no reading printed bare. Added after the line-by-line report audit found 53 measured readings with no uncertainty. | STATISTICS | in use |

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

<details><summary>Methylation arrays (10)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Array intake QC (control probes, detection p, bead counts, call rate, sex) | Gates every array input (an IDAT pair from HM450K, EPIC v1 or EPIC v2, or a beta table already calibrated at Stage 1) on file integrity, platform match to the header, control probes, detection p, bead counts, reference-CpG coverage and specimen label, so quality problems never pass into calibration, | STATISTICS | in use |
| noob background and dye-bias calibration; SNP-probe array noise read | Converts raw IDAT fluorescence into per-CpG beta values by removing background (noob) and dye bias and rescaling the probe designs, and reads the array's own noise floor from its SNP genotyping probes, so every later array reading starts from corrected beta values. | CALIBRATION | in use |
| Array noise index and gate | Reads how far the array's SNP genotyping probes blur away from their three expected genotype clusters (0, 0.5, 1) and blocks deconvolution and scoring on any array whose noise exceeds the range seen on the laboratory's reference arrays. | CALIBRATION | in use |
| Normalized methylation entropy at identity CpGs (arrays) | Compares the normalized methylation entropy at an array's identity CpGs with the reference entropy level set by IAM's Law and carried through the array's own transfer, showing whether identity CpGs sit at, left of or right of the reference point without a same-run control. | DERIVED | in use |
| Spatial clustering of departures (arrays) | Tests whether departures from the reference level at array CpG probes clump along the genome into domains (as in partially methylated domains) rather than scattering probe by probe, telling coordinated domain-level writing apart from single-site noise. | TO BE READ ON THE LAW | in use |
| Array globe of per-CpG departure from atlas | Displays, for every array CpG, the departure of its methylation level from the atlas reference in reference widths, averaged in blocks of ten sites, so regions of departure are visible across the genome before per-cell scoring; a display, not a scored measurement. | TO BE READ ON THE LAW | in use |
| Fisher-Rao distance from the expected reference state (arrays) | Measures, on array platforms, how far each CpG site group has moved from the law-derived reference methylation level as a Fisher-Rao distance, so movement near full methylation and near zero is weighted correctly rather than read as a flat beta difference. | DERIVED | in use |
| Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law) | Carries the law's predicted held-site level (1 - eps) and unmethylated-site level (1/(1 + D)) through a specific array's own hybridization line and noise, and reports the angle by which the array's island and shore readings fall off that line, so a platform or batch issue is seen before any CpG is r | CALIBRATION | in use |
| Derived physics in the array readings (law levels through the array transfer, pooled sites) | Plans to pool the array probes in each CpG island through the islands meter and read the law's domain levels (hold fraction, stray fraction, held-coin count) directly, placing array readings on the same operating range and exceedance scale as sequencing without a control cohort. | DERIVED | in use |
| Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale | Puts every array on one level scale from its own known sites before any reading, so a run's offset and stretch per probe design are not read as biology. | CALIBRATION | in use |

</details>

<details><summary>Statistics and uncertainty (9)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Within-person change between two samples | Measures how far one person's reading has moved between an earlier and a later sample, both counted in the same bands, so the person serves as their own reference and change over time is seen that a single-sample operating-range check cannot show. | DERIVED | in use |
| Group shift (two groups of one series) | Tests whether two groups read on the same series differ in their average relative reading (each reading divided by the reference group's median), using Welch's unequal-variance t-test; a group summary alongside the per-person measurements, never in place of them. | STATISTICS | in use |
| Blind analysis and pre-registration | Ensures every test's pass line is written before the result is seen, including validation on never-seen samples, so verdicts on the chain's readings cannot be tuned to the data. | STATISTICS | in use |
| End-to-end simulation (inject and recover) | Plants a known change in real or synthetic data and reads it back through the whole chain, checking that the instruments recover a known answer end to end. | STATISTICS | in use |
| Cross-calibration of two methods (Bland-Altman) | Points two routes to one reading at the same samples (Bland-Altman) and treats a uniform offset between them as a calibration error of the method, not as anything about the cells. | STATISTICS | in use |
| Measurement uncertainty (GUM) | Applies the Guide to the expression of uncertainty in measurement to every verdict, with expanded uncertainty at coverage factor k = 2, so each result is judged against its bar within its stated uncertainty. | STATISTICS | in use |
| Jackknife errors | Gives each reading its uncertainty from the data themselves by leave-one-block-out resampling, without assuming a distribution. | STATISTICS | in use |
| Report safeguards: claim scan, scope, red flags | - | - | in use |
| The sample's results report: every result in its place, with its gauge and operating range | A measurement is only useful when it reaches the reader with its uncertainty and its limits. Without one report built from the full list of results, readings that the chain computes are lost on the way to the page (when this report was first built, 64 of 396 results had never reached a page). The re | - | in use |

</details>

</details>


## Methods and data credited

Methods from cosmic-microwave-background analysis, named as their field names them: **HEALPix** equal-area pixelization (Górski K.M. et al. 2005, ApJ 622:759; healpy: Zonca A. et al. 2019, JOSS 4:1298; 'Some of the results in this paper have been derived using the HEALPix package'); **pseudo-C_ℓ / MASTER** power spectrum of a masked map (Hivon E. et al. 2002, ApJ 567:2); **Minkowski functionals** for the shapes of departing regions (Mecke, Buchert & Wagner 1994; Schmalzing & Górski 1998); **monopole and dipole** of the departure map; **half-mission (split-half) null tests** and difference maps (Planck Collaboration 2020, A&A 641:A3); block-shuffle nulls (Künsch 1989). Field methods credited as published: epiTOC2 mitotic clock sites, Repli-seq replication timing, stochastic epigenetic mutation load, DMR calling with Benjamini-Hochberg control, Bland-Altman agreement (1986), JCGM 100:2008 (GUM).

