# IAMCell Fidelity Suite

**IAMCell Fidelity Suite: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA**

*Record:* DOI reserved; the record is published when the release is complete.

A suite, in the field's word (as in wgbstools); a reference measurement procedure, in metrology's. One sample goes in (WGBS or targeted sequencing molecule files, or array intensity files); out comes, for the whole sample and for every cell type found in it, a reading on the reference scale with its uncertainty: how far it sits from the reference point 1, from the lower bound and from the upper bound. It requires the other three releases and lists them as dependencies.

**What it contains.**
- **Intake and meters**: file, genome build and sex checks, conversion and sequencing-error rates, read-end damage, duplicates and copy overdispersion, depth, variant and pile-up masks, the counting band, and each laboratory's single calibration term; array control probes, background and dye bias.
- **Readings on the law, methylated side**: the maintenance error rate against the law, the energy holding each methylated CpG, the share of each ATP coin kept, the coins paid per restore, loss by molecule length and between neighboring CpGs, run lengths of consecutive losses (processive against distributive), and error in loose against highly methylated domains.
- **Readings on the law, unmethylated side**: the stray (de novo) writing rate against the writer's selection 1/(1 + D), the response to domain looseness, the active demethylation share, and stray methylation at never-marked CpG islands.
- **Entropy**: methylation entropy at identity CpGs against the law's entropy, by compartment, and the headroom to the upper bound.
- **The Information Sphere**: each sample's distance from the law's predicted state on the sphere of methylation states (Fisher-Rao angle, overlap and fidelity), and its distance from the atlas.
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
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once (the reference laboratory's: 1 (95 % 0.975–1.013), read through the counter's exact expectation) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars |
| **Disorder in the methylation record** | methylation entropy and related scores, read against control samples; no expected value for a maintained cell | the expected disorder of a maintained cell is fixed by the law (steady-state maintenance error 0.04454), so the same counts become a distance on the scale | disorder read as departure from a known value, not as rank among samples | planted known-answer check met on molecules drawn on the law |
| **Telling person-to-person difference from counting noise** | replicate concordance across samples | split-half noise maps at every CpG (a cosmic-microwave-background method), separating the counting from the person | an uncertainty for each CpG that says how much is the person and how much is the measurement | built in the atlas (noise maps 1 and 2) |
| **Change within one person** | a sample compared with population ranges | the person's own share of variance (one sixth, from the double helix) cancels against the person's own cells and earlier samples | a person-specific width for change over time and for one organ against the person's other cells, narrower than between two different people (the person's sixth cancels) | width 0.096 to 0.088 on the planted check; false calls 4.3 %, planted organ caught 97.7 % |
| **Where in the genome the methylation departs** | differentially methylated regions called between groups of samples | one sample read against the law at each place, by region family and along single molecules, each place named | places found in one sample without a comparison group, including regions arrays cannot see | planted windows: 10 of 10 called, none false |
| **Whether one sample's maintenance is off** | a z-score against a matched control distribution | a z against the law's derived steady-state maintenance error, with the uncertainty from the sample's own molecules | an alarm for one sample with no control group | planted check: maintenance exact expectation reads 1.0002 ± 0.0046 on the law |
| **What keeping the methylation costs** | maintenance fidelity as a probability per site; DNMT1 processivity measured in vitro | the share of each ATP kept as hold, and the ATP coins paid per restored mark, each against the law's reference (0.1464; two coins per restore) | a sample's maintenance stated in energy and bits, at the cell's own temperature | share of each ATP kept as hold: 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Whether losses cluster along a molecule** | correlation between neighboring CpGs and read-level disorder, against other samples | losses on maintained molecules counted in pairs and runs against the exact count independent losses give each molecule | clustered loss (one failed pass) told apart from scattered loss, in one sample | planted clustering at 1.5 times: 10 of 10 windows called, none false |
| **Distance between methylation states** | differences in beta or M values against controls | the Fisher-Rao angle from the sample's state to the state the law predicts for its own cell mix, with a counting floor | a distance with a zero and a scale; on arrays, through the platform's measured transfer | a sample drawn on the law reads 1.004 ± 0.012 (arrays, planted) |
| **Seeing the whole methylome at once** | linear genome browsers and circular plots | an equal-area map of the genome (HEALPix, from cosmic-microwave-background analysis), every region weighing the same | one sample's departures from the law compared pixel for pixel with the law or with the same person's earlier sample | built; the Globe's planted checks met |
| **Reading tissues** | tissues or cell types compared with each other | every Information Sphere reading repeated for each tissue family against the same law | a family that departs is seen departing from the law, not from the other families |  |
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

1. **The sample is read in.** Sequencing (molecule files, aligned reads or raw reads) or methylation arrays (450K, EPIC v1, EPIC v2, or level files). What each input gives, and the path each kind of sample takes, are in [How each kind of sample is read](../5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md).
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
6. **Each cell is confirmed across independent evidence.** A cell counts as present when the call holds and evidence of another kind backs it: other CpGs (the two marker halves, its birthmarks), or other physics (the [Information Sphere](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#sec-sphere), the restore balance on its own molecules, its nucleosome footprint). Only confirmed cells' scores are reported. Any other cell is listed with its score withheld and the reason.
7. **Changes are located along the genome** ([Globe and Locator](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#sec-globe)). Every place a reading flags is named with its genes and set beside the other readings in one table.
8. **The report** gives each reading with its uncertainty, its operating range and its place on the scale.


</details>

### What is derived and what is measured
- **Derived from physics:** the expected value at every CpG, the floor, the reference point and the ceiling.
- **Measured once, by role:** each laboratory's term; the person-to-person width.
- **Measured in every sample:** its own error meters and its scatter.


<details><summary><b>Why one sample needs no control group</b></summary>

A reader who knows the field will ask where the controls went. Four things replace them, and none is a group of people to compare against:
- **IAM's Law gives the expected value.** At a CpG a cell keeps methylated, the law's maintenance error at that site's domain looseness and the cell's own loose share; at a CpG it keeps unmethylated, the law's stray-writing level. Both are computed from one ATP and body temperature, and they are the same for everyone.
- **The atlas gives the layout.** Measured once on purified cells (Loyfer et al. 2023, 74 cell types at all 28.2 million CpGs), it says which CpGs each cell type keeps methylated, unmethylated or loose, and how loose each domain is. The reference level at every kept site then comes from the law, not from the atlas donors' average; only loose sites carry a measured level. A sequenced sample is never scored against the people in the atlas. On arrays the methylation entropy reading is still read against the array atlas's measured level for each cell type (IAM-Atlas v2.1, posterior mean with its 95 % interval); the law's levels reach arrays through each platform's own response.
- **The sample calibrates itself.** Its own always-methylated and always-unmethylated sites give its offset and gain before any cell is named, and its two halves of reads give its own noise.
- **Two things are measured once, by their role.** Each laboratory's term is one number for that laboratory's chemistry, library preparation and counting; the atlas laboratory's is 1 (95 % 0.975 to 1.013). The person-to-person width (0.040 in ln on the maintenance side, 0.080 on the unmethylated side) sets how far a person normally sits from 1. It is a spread around the law's point, never the point itself; the part one person carries across all their cells is one sixth of it, derived from the two strands of a CpG.

So one sample from one person, read once, gets a distance from 1 and from the ceiling with its uncertainty.

</details>

### How to read a row
Each row is one thing the chain calculates: the question it answers, its equation, what it does, which pieces of IAM's Law it uses, how it works, how it was tested, its counterpart in cosmology and in power-system terms, and where it sits in the chain. **Basis** says where the row's reference comes from:
- **DERIVED:** the reference is IAM's Law, with nothing fitted to biology.
- **MEASURED:** read from data because the law cannot give it; the reason is stated on the row.
- **MEASURED BY ROLE:** stays measured because of its job (a laboratory's calibration, a person-to-person difference).
- **STATISTICS:** a counting or resampling method.
- **RULE:** a data rule.
- **ESTABLISHED:** a published method or annotation.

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
| Restore balance | how its restores stand against its losses: 1/3 a perfect hold, 2/3 a coin flip | [F07](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f07), [D08](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08) |
| Entropy at identity CpGs, and headroom | how disordered its identity sites are, against the law and against the full surface | [E01](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01), [E03](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03) |
| Mitotic clock sites; copy timing | errors made heritable where the clock ticks; loss in late against early replicating DNA | [C16](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16), [C17](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) |
| Coupling, loss runs, overdispersion | whether losses fall singly or together, evenly or on a few molecules, and the run's copy noise | [C10](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10), [C11](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11), [C12](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12), [K24](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24) |
| Angle to the law, power factor | how far its whole record stands from the law's predicted state, in one geometry | [F03](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f03), [F05](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f05) |

The equations of state in plain words, calibration and thermodynamics, and the translator between IAMCell's words and the field's are on the [main README](../README.md) and in Part 1 of the [Instrument Handbook](../5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md).


</details>

## Its instruments

112 instruments, in the Handbook's sections. Each section opens with a click; each instrument links to its row in the Handbook.


<details>
<summary><b>Intake, meters and calibration</b> (22 instruments) &#9654;</summary>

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

</details>

<details>
<summary><b>Readings on IAM's Law</b> (31 instruments) &#9654;</summary>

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

</details>

<details>
<summary><b>The Information Sphere</b> (15 instruments) &#9654;</summary>

- [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f01) — in use
- [Regions changed on the information sphere](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f02) — in use
- [Angle to the law's predicted state, and its alarm over the counting floor](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f03) — in use
- [State fidelity to the law (cos^2)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f04) — in use
- [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f05) — in use
- [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f06) — in use
- [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f07) — in use
- [Information Sphere readings per tissue family (Jobs)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f08) — in use
- [Distance between methylation states (Fisher-Rao, Bhattacharyya)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t12) — in use
- [Methylation entropy (Shannon entropy)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t16) — in use
- [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v01) — in use
- [Suddenness by region (where restores come in bursts rather than steadily)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v02) — in use
- [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v03) — in use
- [Coin size by cell type (ATP free energy per type)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v04) — in use
- [Methyl-donor pressure (SAM/SAH) by tissue](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v05) — in use

</details>

<details>
<summary><b>The Globe and the Locator</b> (25 instruments) &#9654;</summary>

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

</details>

<details>
<summary><b>Methylation arrays</b> (10 instruments) &#9654;</summary>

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

</details>

<details>
<summary><b>Statistics and uncertainty</b> (9 instruments) &#9654;</summary>

- [Within-person change between two samples](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i01) — in use
- [Group shift (two groups of one series)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i02) — in use
- [Blind analysis and pre-registration](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t08) — in use
- [End-to-end simulation (inject and recover)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t09) — in use
- [Cross-calibration of two methods (Bland-Altman)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t10) — in use
- [Measurement uncertainty (GUM)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t17) — in use
- [Jackknife errors](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t18) — in use
- [Report safeguards: claim scan, scope, red flags](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s02) — in use
- [The sample's results report: every result in its place, with its gauge and operating range](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s03) — in use

</details>

## Methods brought from cosmic-microwave-background analysis

<details><summary><b>Show: Methods brought from cosmic-microwave-background analysis</b></summary>


14 instruments in this release take their method from CMB analysis. Each is named as cosmologists name it; where DNA methylation already has a counterpart it is credited in the instrument's Handbook row.

| Instrument | The CMB method | What it does here | In DNA methylation |
|---|---|---|---|
| [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25) | Planck's noise and error estimation: the noise of each map read from the data's own splits (half-ring and half-mission difference maps), and the errors of statistics summed over the sky estimated from the data and from simulations that ... | Gives every whole-sample reading its own uncertainty from this run, so each reading's operating range can be drawn, an exceedance told from counting, and no reading printed bare. | The field reports a methylation statistic with a confidence interval from its control group or a bootstrap over samples. |
| [Morphology of methylation-departure regions (Minkowski functionals)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15) | Minkowski functionals of the temperature map (Planck's tests of isotropy and statistics) | Describes the shape of departure regions (area, boundary length, number of patches), separating domain-level departures such as PMD-like excursions from scattered CpG-level departures with the same area. | Minkowski functionals are standard for excursion sets of cosmological maps (Mecke, Buchert and Wagner 1994; Schmalzing and Gorski 1998) and in imaging texture analysis. |
| [Large-scale tilt of the departure map (monopole, dipole)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16) | monopole and dipole fitted and removed, and the large-scale anomaly tests (Planck's tests of isotropy and statistics) | Removes the genome-wide mean departure (monopole) and the largest-scale tilt (dipole) of the departure map before finer structure is read, with chrX carrying the sex difference. | Monopole and dipole measurement and removal are standard in CMB analysis (Bennett et al. 2003). |
| [Equal-area genome map (HEALPix pixelization)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02) | HEALPix, the equal-area pixelization of the sphere (Gorski et al. 2005) | Lays the genome on an equal-area sphere so clustered change shows as patches and scattered noise as speckle; the Globe and Information Sphere pages are drawn on it. | HEALPix (Gorski et al. 2005; healpy, Zonca et al. 2019) is standard in astronomy. |
| [Null tests (shuffled and sign-flipped)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04) | null tests: half-difference and sign-flipped maps that must contain noise only | Runs each statistic where the answer must be nothing (shuffled sites, sign-flipped read halves), so a reading is believed only when it beats its own null. | Null tests by shuffling and sign flipping are standard in CMB analysis (Planck Collaboration 2020) and permutation tests are standard statistics. |
| [Scale of departures along the genome (angular power spectrum, MASTER)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05) | the angular power spectrum with the MASTER pseudo-spectrum estimator (Hivon et al. 2002) | Gives the spectrum of the departure map with the mask's coupling corrected, separating broad domain-level change from focal change. | Pseudo-C_l estimation with MASTER (Hivon et al. 2002) is standard in cosmology. |
| [Shape of departing regions (Minkowski functionals)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06) | Minkowski functionals of the temperature map (Planck's tests of isotropy and statistics) | Measures area, boundary length and number of patches of departing regions against those of noise, to say whether departures form patches. | Minkowski functionals (Mecke, Buchert and Wagner 1994; Schmalzing and Gorski 1998 for CMB maps) are standard in cosmology and used in image texture analysis. |
| [Mean and large-scale tilt of the departure map (monopole, dipole)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11) | monopole and dipole fitted and removed, and the large-scale anomaly tests (Planck's tests of isotropy and statistics) | Gives the mean and largest-scale pattern of the departure map, removed before finer structure is read; sex shows as an X patch. | No planted check yet covers a monopole and dipole of a methylome map. |
| [Within-person comparison of two samples (difference imaging)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35) | half-difference maps (CMB); difference imaging itself is from time-domain astronomy | Subtracts a matched earlier sample of the same person at shared CpGs, so the person's own constant pattern cancels and only what changed between the two samples remains. | Image subtraction (Alard and Lupton 1998) is standard in astronomy; longitudinal methylation and serial cell-free DNA comparisons exist in the field, mostly as differences of summary scores or at known markers. |
| [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r13) | Planck's gain calibration of each detector on a signal of known amplitude (the orbital dipole) | Puts every array on one level scale from its own known sites before any reading, so a run's offset and stretch per probe design are not read as biology. | Array normalization in the field uses each study's samples (quantile, BMIQ, functional normalization) or the array's control probes (noob). |
| [Blind analysis and pre-registration](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t08) | blind analysis: the result hidden until the pipeline is frozen (cosmology and particle physics) | Ensures every test's pass line is written before the result is seen, including validation on never-seen samples, so verdicts on the chain's readings cannot be tuned to the data. | Blind analysis (Klein and Roodman 2005) and pre-registration are established practice in physics and in clinical trials. |
| [End-to-end simulation (inject and recover)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t09) | end-to-end simulations: a known sky injected, the whole pipeline run, the input recovered (Planck's full focal plane simulations) | Plants a known change in real or synthetic data and reads it back through the whole chain, checking that the instruments recover a known answer end to end. | Injection-and-recovery tests are established in astronomy (for example Kepler transit recovery, Christiansen et al. 2013) and in silico mixtures are used for deconvolution. |
| [Jackknife errors](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t18) | jackknife errors from leaving out patches of the data | Gives each reading its uncertainty from the data themselves by leave-one-block-out resampling, without assuming a distribution. | Nothing new is claimed for the jackknife. |
| [The sample's results report: every result in its place, with its gauge and operating range](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s03) | The Planck Legacy Archive's product pages and the Explanatory Supplement's per-product description: each delivered map and number listed with its units, its uncertainty and the pipeline step that produced it. | A measurement is only useful when it reaches the reader with its uncertainty and its limits. | A report whose every reading on the law carries a scale set by physics (floor, 1, full surface) and an operating range from the sample's own counts and one measured width, rather than a comparison with control samples. |


</details>

## Methods from other fields and from this work

<details><summary><b>Show: Methods from other fields and from this work</b></summary>


Methods that do not come from cosmology: the methods of this work first, then every other instrument of this release with the field its method comes from, as credited in its Handbook row.

| Method of this work | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **One sample measured on that scale, with no control samples** | this work | one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term | single-sample readings in the field (for example epigenetic clocks, entropy, epimutation load) are trained on or defined by a population; a reading against a physics scale needs none | this work |
| **Each cell found in plasma scored on the law at its own looseness** | this work | after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls | cfDNA methods report which cells are present (shares); scoring each found cell's writing on a fixed scale is new | this work |
| **The person's sixth: within-person readings with a derived person share of 1/6** | this work (the double helix: a CpG pair holds no, one or two tags) | one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell | within-person designs exist; a derived (not fitted) person share is new | this work |
| **The angle to the law (Fisher-Rao angle), its power factor and its fidelity** | information geometry; electrical power engineering | places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way. In a power grid the bus angle between two points says how far one is pulled from the other; here it says how far the sample is pulled from the law, in one number with a stated scale | no use in DNA methylation found; information geometry has been applied to single-cell gene expression | Rao 1945 Bull. Calcutta Math. Soc. 37:81; Bhattacharyya 1943 Bull. Calcutta Math. Soc. 35:99 |
| **Reading the genome the arrays cannot see** | this work | the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million. The chain flags where an array is blind, so the absence of an array call is not read as absence of change, and it reads stray writing at CpG islands that every cell type keeps unmethylated, including 3,101 islands with no array probe at all; the Globe and the Locator read departures across the whole genome, inside partially methylated domains and repeats where arrays have few probes | array studies read only probed sites; whole-genome reading on the law is new | this work |
| **The Locator: where the writing departs, read four ways and named** | this work; DMR calling and FDR control from the field | the Locator answers where: it turns a sample's departures from the law into named places in the genome, in four ways, each read against IAM's Law with false discoveries controlled (Benjamini-Hochberg 5 %) and its own detection limit printed. (1) BY PLACE: every pixel of the genome map, the loss side at CpGs the cell holds and the gain side at CpGs it keeps unmethylated, against the law's level for the cells found at the sample's shares; counting noise with the sample's own overdispersion and the person-to-person width; each place carries a loss or gain direction. (2) BY REGION FAMILY: groups of pixels read together, so a change too weak at one CpG shows across a region: replication-timing domains (late and early, for each cell family), the epiTOC2 mitotic-clock sites, CpG islands one by one and in runs of 100; a person's shift moves a whole group together, so it is modeled as one shift. (3) BY WINDOW, ALONG SINGLE MOLECULES: in 2 kb and 10 kb windows, whether losses cluster on the same molecule (coupling, and runs of 2, 3 and 4 or more) against independent sites each at its own steady-state maintenance error; clustered loss is a different signature from scattered loss. (4) NAMING: every called place is named from the gene library carried with the chain: nearest gene and distance, promoter or gene body, island, shore, shelf or open sea, and whether any array probe covers it; places no array can see are counted. A variant guard marks places where a common genetic variant creates or destroys the CpG, so genetics is not read as methylation. Because it reads the whole genome, it finds departing blocks far from genes, inside partially methylated domains and repeats, and names the gene nearest to each (an address, not a claim that the block regulates that gene). | the field calls differentially methylated regions between groups of samples, against controls; reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new | Benjamini & Hochberg 1995 JRSS B 57:289; Teschendorff 2020 Genome Med 12:56 (epiTOC2) |

38 instruments:

| Instrument | Where its method comes from | What it does here |
|---|---|---|
| [Sample intake checks (file, genome build, conversion, coverage, duplicates)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01) | ENCODE WGBS standard; wgbstools; bwa-meth; Bismark | Gates every bisulfite sequencing file before methylation calling: it confirms the file is readable end to end, on the hg19 build the atlas expects, adequately bisulfite-converted and covered, and carries a known specimen label, so no cell ... |
| [Sequencing T>C error rate](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06) | PHY-091 amendment 2 | Measures the sequencer's own T>C miscall rate at reference-T positions, the instrument noise floor that would otherwise mimic a methylated CpG call. |
| [Islands meter (library false-call floor)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07) | BCREval; lambda spike-in non-conversion control (credited) | Reads the library's own false-methylation floor at CpG islands that no atlas cell type methylates, so incomplete conversion, mapping error and DNA damage can be corrected before a sample is compared with the law's reference level. |
| [Split-half reproducibility (noise-corrected)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10) | Split-half / half-mission null test method, from CMB map validation (cosmology) | Splits a file's reads into two independent halves and compares their per-CpG methylation estimates against the counting floor set by depth, telling whether apparent CpG-to-CpG variation exceeds read-depth noise. |
| [Array dye bias, background and probe-type normalization](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22) | noob (normal-exponential out-of-band) background and dye-bias correction plus probe-type normalization, implemented via pinned methylprep 1.7.1 and pinned manifests | Corrects raw array IDAT intensities for dye bias, optical background and the Type I/Type II probe-chemistry offset (noob plus probe-type normalization) before any beta value is computed, so array methylation levels sit on a common scale ... |
| [Copy overdispersion (read-half phi)](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24) | Plain-words: read-half overdispersion statistic for methylation call counts. | Measures the sample's own overdispersion of methylation calls from two independent halves of its reads, so every Deconvolver fit, jackknife error and sampler uses the scatter actually present in that run rather than an assumed inflation ... |
| [Stray writing rate at unmethylated CpGs (1/(1+D))](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01) | de novo efficiency E_d (Riggs/Laird) | Measures the stray de novo writing rate at CpGs the cell keeps unmethylated and sets it against the writer's one-step selection curve 1/(1+D) that IAM's Law gives at the sample's domain looseness, so the unmethylated side is read on the ... |
| [Normalized methylation entropy at cell-identity CpGs](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01) | methylation entropy (Xie et al. 2011); NME (informME) | Measures methylation entropy at a cell's identity CpGs over the entropy expected at the reference level for the sample's own deconvolved cell mixture, showing whether identity sites are being written toward a coin flip. |
| [Maintenance error rate (raw), interior lone losses on held reads](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02) | PDR (Landau 2014) nearest — read-level discordant-call counting style borrowed from the proportion-discordant-reads approach | The raw count behind the maintenance error reading: the observed rate of isolated unmethylated CpGs between two methylated neighbors on held molecules, which the law-based reading then divides by the law's reference error. |
| [Writer selectivity (odds against writing a unmethylated site)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02) | DNMT1 hemi- vs unmethylated preference (field reference: 80-fold on average, 29 to >300 by flanking sequence; Adam et al., Nucleic Acids Res. 51, 6622 (2023)) | Reads the de novo writer's selectivity D, the odds against placing a mark on a bare CpG, from the sample's own intercept at the law's reference held share, for comparison with the value IAM's Law fixes from the coin and the cell's ... |
| [Retention energy per methylated CpG](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04) | Landauer's bound (energy per bit), Landauer 1961 | Expresses the sample's maintenance error as the energy, in kT, holding each methylated CpG, for direct comparison with the maintained hold IAM's Law derives from one ATP coin. |
| [Island and PMD regions (entropy, level change)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05) | eq:jensen (p6_03) | Locates CpG islands and PMDs by genomic address and reports how much methylation entropy and level shift across them relative to flanking sequence, the atlas step that precedes scoring any site on the law. |
| [ATP cost per restore (coins paid per mark restored)](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06) | Landauer (1961) for the price of an irreversible record, k_BT ln 2 per bit; the in-cell free energy of ATP (measured input) | Runs the slow-write rule backwards to give how many ATP coins of push per restore the sample's maintenance error implies, against the law's reference of two coins per restore. |
| [Loss over-dispersion across molecules](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10) | Index-of-dispersion / Fano-factor style variance-to-mean(binomial) comparison (Fano, U., 1947, 'Ionization Yield of Radiations. | Tests whether methylation losses are spread across molecules more unevenly than independent binomial loss would give, which separates uniform per-site error from heterogeneous molecules or mixed cell populations. |
| [Co-methylation loss between neighboring CpGs](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11) | Field reference given in the input: methylation linkage / MHL (methylation haplotype load); no specific publication is cited in the input itself. | Measures whether neighboring CpGs on one molecule lose their methylation together more often than independence predicts, separating spreading loss along a stretch of DNA from scattered single-site loss. |
| [Mitotic clock (epiTOC2) gain and loss](../5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16) | epiTOC2 (Teschendorff 2020) | Splits the departure at the 163 published mitotic-clock CpGs into held (maintenance) error and gain (de novo) error, reading the tissue's cumulative division history. |
| [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f01) | Fisher-Rao / Rao distance, information geometry: C. | Asks whether the spread of methylated-versus-unmethylated read counts across units departs from the depth-matched expectation by more than sequencing noise allows, using an information-geometric angle. |
| [Angle to the law's predicted state, and its alarm over the counting floor](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f03) | Fisher-Rao angle (information-geometry distance between probability distributions): C. | Measures the angle between each unit's methylated/unmethylated split and the split IAM's Law predicts there, and an alarm dividing it by the angle counting alone gives: about 1 is on the law within counting noise, above 1 is a real ... |
| [State fidelity to the law (cos^2)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f04) | Quantum state fidelity (Jozsa, 1994); equivalent to the Bhattacharyya coefficient / Hellinger affinity (Bhattacharyya, 1943) | Gives state fidelity to the law, the squared overlap between a CpG's held-versus-stray split and the split IAM's Law predicts at that domain's looseness, so movement toward more writing shows before bulk entropy summaries move. |
| [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f05) | Bhattacharyya coefficient (A. | Gives the overlap (0 to 1) between the sample's methylation state and the state IAM's Law predicts, read like a power factor: the share of the sample's state in phase with the law. |
| [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f06) | Fisher–Rao angle / information metric on the probability simplex: C. | Keeps two context angles beside the score: the sample's angle to the atlas's measured levels and the angle between the law's predicted levels and the atlas, a check that the law tracks the data. |
| [Distance between methylation states (Fisher-Rao, Bhattacharyya)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t12) | Rao C.R. | The established information-geometry distance and fidelity measures (Fisher-Rao angle, Bhattacharyya coefficient) that the Information Sphere uses to say how far a sample's methylation state is from the law's predicted state. |
| [Methylation entropy (Shannon entropy)](../5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t16) | Shannon C.E. | The established Shannon entropy of per-CpG methylation state, normalized, on which all the methylation entropy readings rest. |
| [Spatial clustering of departures (entropy side, whole genome, own cell)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01) | spatial autocorrelation test (statistics), applied here to genome-wide CpG methylation-entropy departures | Asks whether a cell's methylation-entropy departures from the reference level cluster along the genome in runs, as domain-wide change would, or land independently CpG by CpG. |
| [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04) | pseudo-C_l / MASTER algorithm: Hivon, E., Gorski, K.M., Netterfield, C.B., Crill, B.P., Prunet, S., Hansen, F. 2002, ApJ, 567, 2, 'MASTER of the Cosmic Microwave Background Anisotropy Power Spectrum: A Fast Method for Statistical Analysis of Large and Complex Cosmic Microwave Background Data Sets' | Gives the scale spectrum of the departure map from the derived reference level, telling at which genomic scales (fine CpG patches or broad domains such as PMDs) departures have real spatial structure. |
| [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07) | Benjamini, Y. & Hochberg, Y. | Locates the places whose methylation counts depart from what the sample's depth and cell mixture give, with false discovery rate control and a loss or gain direction, the address-finding step before any place is scored on the law. |
| [Array-blind regions](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09) | Illumina Infinium HumanMethylation450 (450K) and Infinium MethylationEPIC array platforms, per the manifest annotations named in the input | Flags CpGs with no 450K or EPIC probe, many in PMDs and repeats, so that absence of an array call there is not read as absence of change. |
| [False discovery rate (Benjamini-Hochberg)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20) | Benjamini Y. & Hochberg Y. | Controls the share of false calls among the differentially methylated places reported (Benjamini-Hochberg). |
| [Mitotic clock CpGs (epiTOC2)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21) | Teschendorff A.E. | The published mitotic-clock CpGs (epiTOC2, 163 promoter CpGs that every cell keeps unmethylated), read for the de novo strays that survive each division: the gain at the clock sites and the steady-state maintenance error there, and the ... |
| [Replication timing (Repli-seq)](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22) | Hansen R.S. et al. (2010) PNAS 107:139-144, doi 10.1073/pnas.0912402107 (ENCODE, University of Washington) | Uses replication-timing domains to split methylation loss into early- and late-replicating DNA. |
| [Block-shuffle null](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32) | Kunsch H.R. | Resamples blocks of neighboring sites so the null keeps the genome's local correlation, testing whether clustering is real once that correlation is kept. |
| [Index of dispersion](../5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34) | Fisher R.A. | Gives variance over the variance counting alone allows, equal to 1 for independent counts, to test whether counts are more variable than counting permits. |
| [Array intake QC (control probes, detection p, bead counts, call rate, sex)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01) | Illumina/minfi QC | Gates every array input (an IDAT pair from HM450K, EPIC v1 or EPIC v2, or a beta table already calibrated at Stage 1) on file integrity, platform match to the header, control probes, detection p, bead counts, reference-CpG coverage and ... |
| [noob background and dye-bias calibration; SNP-probe array noise read](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02) | noob (methylprep) | Converts raw IDAT fluorescence into per-CpG beta values by removing background (noob) and dye bias and rescaling the probe designs, and reads the array's own noise floor from its SNP genotyping probes, so every later array reading starts ... |
| [Fisher-Rao distance from the expected reference state (arrays)](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10) | Fisher-Rao distance in information geometry: C. | Measures, on array platforms, how far each CpG site group has moved from the law-derived reference methylation level as a Fisher-Rao distance, so movement near full methylation and near zero is weighted correctly rather than read as a flat ... |
| [Group shift (two groups of one series)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i02) | Welch, B. | Tests whether two groups read on the same series differ in their average relative reading (each reading divided by the reference group's median), using Welch's unequal-variance t-test; a group summary alongside the per-person measurements, ... |
| [Cross-calibration of two methods (Bland-Altman)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t10) | Two methods read on the same objects and their differences studied: Bland J.M. & Altman D.G. | Points two routes to one reading at the same samples (Bland-Altman) and treats a uniform offset between them as a calibration error of the method, not as anything about the cells. |
| [Measurement uncertainty (GUM)](../5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t17) | Joint Committee for Guides in Metrology (2008) JCGM 100:2008, Evaluation of measurement data: Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections), BIPM | Applies the Guide to the expression of uncertainty in measurement to every verdict, with expanded uncertainty at coverage factor k = 2, so each result is judged against its bar within its stated uncertainty. |


</details>

## How each kind of sample is read

Every path a sample can take (plasma cell-free DNA, whole blood and tissue, purified cells, single molecules, arrays), with each instrument in the order it runs and linked to its Handbook row: [How each kind of sample is read](../5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md).

## Methods and data credited

Methods from cosmic-microwave-background analysis, named as their field names them: **HEALPix** equal-area pixelization (Górski K.M. et al. 2005, ApJ 622:759; healpy: Zonca A. et al. 2019, JOSS 4:1298; 'Some of the results in this paper have been derived using the HEALPix package'); **pseudo-C_ℓ / MASTER** power spectrum of a masked map (Hivon E. et al. 2002, ApJ 567:2); **Minkowski functionals** for the shapes of departing regions (Mecke, Buchert & Wagner 1994; Schmalzing & Górski 1998); **monopole and dipole** of the departure map; **half-mission (split-half) null tests** and difference maps (Planck Collaboration 2020, A&A 641:A3); block-shuffle nulls (Künsch 1989). Field methods credited as published: epiTOC2 mitotic clock sites, Repli-seq replication timing, stochastic epigenetic mutation load, DMR calling with Benjamini-Hochberg control, Bland-Altman agreement (1986), JCGM 100:2008 (GUM).

