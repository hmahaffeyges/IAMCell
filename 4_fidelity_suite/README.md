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

**Calibration.** The law's maintenance error is per site: a maintained CpG reads 1 − ε (95.55 %). The counter of isolated losses also needs both neighbors held, and that factor, (1 − ε)², is in its expectation as counting geometry. With it, the atlas laboratory needs no correction: its term is 1 (measured residual 0.998, 95 % 0.983 to 1.008). Every other laboratory carries one measured term relative to it, the same for every cell type and site, measured once on its own libraries. Batch correction as the field does it (ComBat and its methylation forms) instead fits two parameters per CpG per batch from each study's own samples and pulls batches toward their average; one number per laboratory against a fixed scale cannot absorb a cell-specific change, so a laboratory that needed one would fail its calibration visibly.

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading; whole-chain known-answer test in progress |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once; the reference laboratory needs none (term 1) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars; real plasma runs in progress |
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

*Current practice as described in:* Bell et al. 2011; Landau et al. 2014; Feng et al. 2014 (DSS); Gorski et al. 2005; Johnson et al. 2007 (ComBat); Wang et al. 2025 (ComBat-met); Laird et al. 2004; Fu et al. 2010; Xie et al. 2011.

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

## Contents

**Intake, meters and calibration** (27)

- Sample intake checks (file, genome build, conversion, coverage, duplicates) — in use (development branch)
- Genetic sex from the molecules — in use
- Per-chromosome CpG coverage — in use
- Read depth (calls per CpG, per unit) — in use
- Conversion correction to the reference's scale (to_ref) — in use (development branch)
- Bisulfite non-conversion rate (CpH, lambda spike-in) — in use (development branch)
- Sequencing T>C error rate — in use (development branch)
- Islands meter (library false-call floor) — in use (development branch)
- Pile-up mask — in use
- M-bias / read-end damage — in use
- PCR duplicate / copy structure — development
- Variant guard (common-variant CpG mask) — in use
- Split-half reproducibility (noise-corrected) — in use
- Reproducible alignment (aligner batch size fixed) — needs other input
- Laboratory term (instrument calibration to the law) — in use
- Genome build and sex chromosomes — in use
- Sample-shape check (tile-level 10th percentile vs reference) — retired by test
- Counting band — in use
- Reference integrity and provenance — in use
- Counter transfer (the counting map's bend) — in use (development branch)
- Depth dilution correction (regression dilution of fitted slopes; attenuation correction after Spearman, errors-in-variables theory per Fuller 1987) — in use (development branch)
- CpG-density standardization — in use (development branch)
- Library purity rule for coefficients — in use (development branch)
- Plasma all-bare-site background (fully written fragments, unowned by any atlas cell) — in use (development branch)
- Array dye bias, background and probe-type normalization — in use
- Array probe and sample quality — in use
- Copy overdispersion (read-half phi) — in use (development branch)

**Readings on IAM's Law** (33)

- Maintenance error rate at methylated CpGs (observed over the law) — in use
- Stray writing rate at unmethylated CpGs (1/(1+D)) — in use (development branch)
- Normalized methylation entropy at cell-identity CpGs — in use (development branch)
- Maintenance error rate (raw), interior lone losses on held reads — in use
- Writer selectivity (odds against writing a unmethylated site) — in use (development branch)
- Methylation entropy ratio by genomic compartment — in use (development branch)
- De novo methylation deviation score (sigma) — in use (development branch)
- Distance to maximum entropy (headroom) — in use (development branch)
- Retention energy per methylated CpG — in use
- Response of the unmethylated side to domain looseness (kappa) — in use
- Sensitivity: entropy shift per 1 % methylation loss — in use (development branch)
- Thermodynamic efficiency of the methylation hold (phi) — in use
- Active demethylation share (TET share of losses, e) — in use
- Island and PMD regions (entropy, level change) — in use (development branch)
- ATP cost per restore (coins paid per mark restored) — in use
- Stray-traffic power (t) — in use
- Push lost per e-fold of domain looseness (drive slope) — in use
- Stray hypermethylation at never-marked CpG islands (array and off-array) — in use (development branch)
- Hold alarm (steady-state maintenance error vs reference, in sigma) — in use
- Restore balance of the unmethylated record — in use (development branch)
- Steady-state maintenance error by molecule length and by CpG distance — in use
- Loss over-dispersion across molecules — in use
- Co-methylation loss between neighboring CpGs — in use
- Run lengths of consecutive losses (processive vs distributive) — in use
- Error in firm vs loose (intermediate) tiles — in use
- PMD fraction (loose share L) — in use
- U/X/M read fractions — in use (development branch)
- Mitotic clock (epiTOC2) gain and loss — in use (development branch)
- Late- vs early-replication hypomethylation — in use
- Whole-sample maintenance error in a mixture — in use (development branch)
- CpG-density standardization of maintenance error — retired by test
- Retention energy per CpG (map, kT) — in use (development branch)
- Protection of unmethylated CpGs by neighboring methylated region (contact length) — in preparation

**The Law Sphere** (16)

- Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945) — in use
- Regions changed on the information sphere — in use (development branch)
- Angle to the law's predicted state, and its alarm over the counting floor — in use (development branch)
- State fidelity to the law (cos^2) — in use (development branch)
- Overlap with the law's predicted state (power factor; Bhattacharyya coefficient) — in use (development branch)
- Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922) — in use (development branch)
- Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome) — in use (development branch)
- Law Sphere readings per tissue family (Jobs) — in use
- Distance between methylation states (Fisher-Rao, Bhattacharyya) — in use
- Three-part split of three readings (symmetrical components) — in preparation
- Methylation entropy (Shannon entropy) — in use (development branch)
- Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M) — in use (development branch)
- Suddenness by region (where restores come in bursts rather than steadily) — in use (development branch)
- Copy-timing lag layer (the extra loss while the new strand waits for its marks) — in use (development branch)
- Coin size by cell type (ATP free energy per type) — in use (development branch)
- Methyl-donor pressure (SAM/SAH) by tissue — in use (development branch)

**The Globe and the Locator** (26)

- Spatial clustering of departures (entropy side, whole genome, own cell) — in use (development branch)
- Epimutation load (stochastic epigenetic mutations, SEM load) — in use (development branch)
- Overdispersion of maintenance error between regions — in use (development branch)
- Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002) — in use (development branch)
- Differentially methylated blocks (genome globe; on X/Y separately) — in use (development branch)
- Differentially methylated places (DMRs), FDR-controlled with loss/gain direction — in use
- Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea) — in use
- Array-blind regions — in use
- Per-CpG detection limit at sequencing depth — in use
- Overlap with published gene lists; recurrence across samples — needs other input
- Region families (copy timing, clock, islands, domains runs) — in use
- Windows of changed co-methylation and run lengths (2 kb and 10 kb) — in use (development branch)
- Changed places vs reference chance-call allowance — in use
- Morphology of methylation-departure regions (Minkowski functionals) — in use (development branch)
- Large-scale tilt of the departure map (monopole, dipole) — in use (development branch)
- Equal-area genome map (HEALPix pixelization) — in use (development branch)
- Null tests (shuffled and sign-flipped) — in use (development branch)
- Scale of departures along the genome (angular power spectrum, MASTER) — in use (development branch)
- Shape of departing regions (Minkowski functionals) — in use (development branch)
- Mean and large-scale tilt of the departure map (monopole, dipole) — in use (development branch)
- False discovery rate (Benjamini-Hochberg) — in use
- Mitotic clock CpGs (epiTOC2) — in use
- Replication timing (Repli-seq) — in use
- Block-shuffle null — in use (development branch)
- Index of dispersion — in use (development branch)
- Within-person comparison of two samples (difference imaging) — in use (development branch)

**Methylation arrays** (11)

- Array intake QC (control probes, detection p, bead counts, call rate, sex) — in use
- noob background and dye-bias calibration; SNP-probe array noise read — in use
- Array noise index and gate — in use
- Normalized methylation entropy at identity CpGs (arrays) — in use
- Spatial clustering of departures (arrays) — in use
- Array globe of per-CpG departure from atlas — in use (development branch)
- Fisher-Rao distance from the expected reference state (arrays) — in use (development branch)
- Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law) — in use (development branch)
- Derived physics in the array readings (law levels through the array transfer, pooled sites) — in use (development branch)
- Direction of departure (toward or away from the coin flip), arrays — development
- Brightness: interval on the sample's level scale by Monte Carlo from per-site noise, arrays — development

**Statistics and uncertainty** (9)

- Within-person change between two samples — in use (development branch)
- Group shift (two groups of one series) — in use (development branch)
- Blind analysis and pre-registration — in use (development branch)
- End-to-end simulation (inject and recover) — in use (development branch)
- Cross-calibration of two methods (Bland-Altman) — in use (development branch)
- Measurement uncertainty (GUM) — in use (development branch)
- Jackknife errors — in use (development branch)
- Forward model: the cell simulator (the law's cell with chosen inputs, read back through the chain) — in use
- Report safeguards: claim scan, scope, red flags — in use (development branch)

## How a sample is put on the law's scale (read this first)

### The problem every laboratory has
No one reads a methylation level directly. Between the cell and the number sit bisulfite chemistry (a few unmethylated cytosines survive and read as methylated; some DNA is damaged), the sequencer (a T can be miscalled as C), alignment, and the counting rules. Each laboratory's pipeline shifts its numbers a little, so two laboratories reading the same blood report different levels.

### How the field handles it, and why it needs controls
The field has no expected value for any CpG in a living cell. The only way to say what a "shifted" number is, is to compare it with other samples: controls run in the same batch, normalization toward them (quantile normalization, batch correction such as ComBat), or reference materials that make laboratories agree with each other. Spike-ins (unmethylated lambda DNA, CpH sites) can calibrate the chemistry, because their true answer is known: zero. But for the biology itself there is no known answer, so the biology can only be compared, never measured: the result is "this sample against those controls", and it moves when the controls change. Batch correction also removes any real difference the controls happen to share.

### What IAM's Law changes
The law gives the expected value of every maintained CpG before anything is measured: a steady-state maintenance error of 0.04454 (a level of 95.55 %) at the reference looseness, and at every CpG its own value from its neighborhood (equation 5). That is a fixed point outside every laboratory. Calibration then becomes ordinary metrology, the way a thermometer is calibrated at a fixed point rather than by averaging other people's foreheads: read a known thing on your instrument, compare with its known value, and record one correction.

### Step 1. The sample's own meters (every sample, from its own reads, no controls)
Each meter reads one instrument effect on a population whose true answer is known:
1. **Non-conversion**: methylated calls at CpH cytosines and, when present, on the unmethylated lambda spike-in (A05).
2. **The islands meter**: CpG islands that every one of the atlas's 74 cell types keeps unmethylated; any methylated call there is technical (conversion, mapping, damage). It gives the sample's false-call floor, and the levels are put on the atlas's floor before the Deconvolver reads them: o_ref = q_ref + (o − q_s)(1 − q_ref)/(1 − q_s) (A07, K04).
3. **The sequencer's T>C miscall rate** at reference A/T bases, which bisulfite does not touch (A06).
4. **Copy overdispersion φ** from the sample's two random read halves, the method of a cosmic-microwave-background half-mission noise map: the run's own extra scatter, used in every interval (K24).
5. **Pile-ups, read-end damage and duplicates** (K07, A08, A09).

### Step 2. The laboratory term (once per laboratory and protocol): the tare
What remains after the meters is a constant factor with which a laboratory's counter reads held molecules (conversion damage, 5-hydroxymethylcytosine read as a mark, calling rules). It is measured once, by role, on that laboratory's own libraries of purified cells: each library is read as its own cell type against the law's exact expected count of losses with the term set to 1, and the median of those ratios is the laboratory's term. For the atlas laboratory (Loyfer et al. 2023), 132 purified-cell libraries give T = 1 (95 % 0.9832 to 1.0084). Every maintenance reading from that laboratory is then observed / (T × the law's expectation). It is one number for every cell type and every CpG, and it enters only on the methylated side, where it was measured.

Why one number cannot hide the biology: a cell's real departure differs from cell type to cell type and from place to place; a single scalar, measured on purified reference cells and not on the sample, cannot follow it. The test is direct: a laboratory must need the SAME term for every cell type it measures, within counting error. If a laboratory needed a different term for each cell type, the law would be failing there, not being calibrated.

### Step 3. Each molecule carries its own expectation
The maintenance reading counts isolated losses (an unmarked call between two marked calls) on molecules that are mostly methylated (at least 6 calls, at least 80 % marked). For each of the sample's own molecules the chain computes exactly what the law expects that molecule to show: its own length, its own CpGs each at its own domain looseness, the cells present at their shares, and the qualifying rule, by walking every call (the counter's exact expectation). The reading is the observed losses over that expectation, divided by T. There is no group average anywhere: every molecule carries its own expected value, which is why one sample, even a thin plasma library, can be read, and why the reading does not move with the sample's cell mix.

### Across laboratories, across samples, within one person
- Two laboratories: each sample is divided by its own laboratory's term, so both land on the same law scale and are compared directly, with no shared controls.
- Two samples of one person: both on the same scale; the person's own sixth of person-to-person variance cancels (equation 8), so the band is narrower.
- One sample: read against the law alone; its operating range is the counting band plus the measured person-to-person width.

### What is derived, what is measured, what is still open
- Derived from physics: the expected value at every CpG, the floor, the reference point and the ceiling.
- Measured once, by role: each laboratory's term; the person-to-person width.
- Measured in every sample: the meters and φ.
- Open, stated plainly: (1) the chain today divides every sample by the atlas laboratory's term; a table of per-laboratory terms is attached to each run but not yet used by the readings, and its path has no planted check. (2) The procedure for a laboratory without purified-cell libraries (reference materials such as the NIST 0 / 5 / 25 / 50 / 100 % series, or the EpiQC cell lines) is to be set and tested in commissioning. (3) The test that one term fits every cell type of a laboratory is the first commissioning test (EpiQC: six laboratories, the same cell lines). (4) Planted checks are owed for the non-conversion and T>C meters.

## Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **HEALPix equal-area pixelization** | divides the sky into pixels of equal area so that every pixel weighs the same in a map and in its statistics | places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Górski et al. 2005 ApJ 622:759; Zonca et al. 2019 JOSS 4:1298 |
| **pseudo-C_ℓ power spectrum of a masked map (MASTER)** | measures how much of a map's structure sits at each angular scale, correcting for the parts of the sky that are masked | measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Hivon et al. 2002 ApJ 567:2 |
| **Minkowski functionals** | describe the shape of the regions above a threshold in a map (area, boundary length, number of connected pieces and holes) | describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative) | new to DNA methylation (no prior use found in a literature search, 2026-12-11); used in imaging texture analysis, not in methylation | Mecke, Buchert & Wagner 1994 A&A 288:697; Schmalzing & Górski 1998 MNRAS 297:355 |
| **monopole and dipole removal** | measure and remove a map's overall offset and its largest-scale tilt before the finer structure is read | measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Bennett et al. 2003 ApJS 148:1 |

## Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **One sample measured on that scale, with no control samples** | this work | one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term | single-sample readings in the field (for example epigenetic clocks, entropy, epimutation load) are trained on or defined by a population; a reading against a physics scale needs none | this work |
| **Each cell found in plasma scored on the law at its own looseness** | this work | after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls | cfDNA methods report which cells are present (shares); scoring each found cell's writing on a fixed scale is new | this work |
| **The person's sixth: within-person readings with a derived person share of 1/6** | this work (the double helix: a CpG pair holds no, one or two tags) | one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell | within-person designs exist; a derived (not fitted) person share is new | this work |
| **The angle to the law (Fisher-Rao angle), its power factor and its fidelity** | information geometry; electrical power engineering | places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way. In a power grid the bus angle between two points says how far one is pulled from the other; here it says how far the sample is pulled from the law, in one number with a stated scale | no use in DNA methylation found (literature search 2026-12-11); information geometry has been applied to single-cell gene expression | Rao 1945 Bull. Calcutta Math. Soc. 37:81; Bhattacharyya 1943 Bull. Calcutta Math. Soc. 35:99 |
| **Reading the genome the arrays cannot see** | this work | the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million. The chain flags where an array is blind, so the absence of an array call is not read as absence of change, and it reads stray writing at CpG islands that every cell type keeps unmethylated, including 3,101 islands with no array probe at all; the Globe and the Locator read departures across the whole genome, inside partially methylated domains and repeats where arrays have few probes | array studies read only probed sites; whole-genome reading on the law is new | this work |
| **The Locator: where the writing departs, read four ways and named** | this work; DMR calling and FDR control from the field | the Locator answers where: it turns a sample's departures from the law into named places in the genome, in four ways, each read against IAM's Law with false discoveries controlled (Benjamini-Hochberg 5 %) and its own detection limit printed. (1) BY PLACE: every pixel of the genome map, the loss side at CpGs the cell holds and the gain side at CpGs it keeps unmethylated, against the law's level for the cells found at the sample's shares; counting noise with the sample's own overdispersion and the person-to-person width; each place carries a loss or gain direction. (2) BY REGION FAMILY: groups of pixels read together, so a change too weak at one CpG shows across a region: replication-timing domains (late and early, for each cell family), the epiTOC2 mitotic-clock sites, CpG islands one by one and in runs of 100; a person's shift moves a whole group together, so it is modeled as one shift. (3) BY WINDOW, ALONG SINGLE MOLECULES: in 2 kb and 10 kb windows, whether losses cluster on the same molecule (coupling, and runs of 2, 3 and 4 or more) against independent sites each at its own steady-state maintenance error; clustered loss is a different signature from scattered loss. (4) NAMING: every called place is named from the gene library carried with the chain: nearest gene and distance, promoter or gene body, island, shore, shelf or open sea, and whether any array probe covers it; places no array can see are counted. A variant guard marks places where a common genetic variant creates or destroys the CpG, so genetics is not read as methylation. Because it reads the whole genome, it finds departing blocks far from genes, inside partially methylated domains and repeats, and names the gene nearest to each (an address, not a claim that the block regulates that gene). | the field calls differentially methylated regions between groups of samples, against controls; reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new | Benjamini & Hochberg 1995 JRSS B 57:289; Teschendorff 2020 Genome Med 12:56 (epiTOC2) |

## Methods and data credited

Methods from cosmic-microwave-background analysis, named as their field names them: **HEALPix** equal-area pixelization (Górski K.M. et al. 2005, ApJ 622:759; healpy: Zonca A. et al. 2019, JOSS 4:1298; 'Some of the results in this paper have been derived using the HEALPix package'); **pseudo-C_ℓ / MASTER** power spectrum of a masked map (Hivon E. et al. 2002, ApJ 567:2); **Minkowski functionals** for the shapes of departing regions (Mecke, Buchert & Wagner 1994; Schmalzing & Górski 1998); **monopole and dipole** of the departure map; **half-mission (split-half) null tests** and difference maps (Planck Collaboration 2020, A&A 641:A3); block-shuffle nulls (Künsch 1989). Field methods credited as published: epiTOC2 mitotic clock sites, Repli-seq replication timing, stochastic epigenetic mutation load, DMR calling with Benjamini-Hochberg control, Bland-Altman agreement (1986), JCGM 100:2008 (GUM).

