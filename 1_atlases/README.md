# IAMCell Atlases

**IAMCell Atlases: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays**

*Record:* Atlas_IAMCell v3: [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829) · IAM-Atlas v2.1: [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999) (posterior draws [10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688)) · molecule files: [10.5281/zenodo.24518180](https://doi.org/10.5281/zenodo.24518180)

An atlas, in the field's sense, is a reference methylome: the methylation level of each cell type at each CpG, measured on purified cells. Ours carries two rulers at every CpG. The first is the familiar one: **identity**, where each cell type keeps each CpG methylated or unmethylated (its layout), measured on purified cells. The second is new: **the reference scale**, the level each kept CpG should read under IAM's Law, computed from the free energy of one ATP and the cell's temperature, not from the mean of control samples. A single sample can therefore be read against its own reference level, CpG by CpG, with no control cohort.

**Atlas_IAMCell v3 (sequencing; 10.5281/zenodo.25001829).** One CpG per pixel across all 28,217,448 CpGs of the genome, 74 cell types (58 in the base atlas and 16 added for identification, megakaryocytes among them as an ordinary column), built from the open WGBS atlas of Loyfer et al. (Nature 2023, GSE186458), libraries at purity 0.85 or higher, except 16 of the 170 used (lowest 0.723) kept to give a cell type a third donor or added for identification, each flagged in the library table; coefficients read across libraries use only libraries at 0.85 or higher. Beside the counts and levels it carries:
- each CpG's state on the law (methylated at 1 − ε, unmethylated at 1/(1 + D), or loose at ½), chosen by likelihood where the field cuts at 0.2/0.8, and the law's reference level at every CpG;
- partially methylated and highly methylated domains (PMDs and HMDs) with the boundary at the law's looseness l* = 1/e rather than a fitted segmentation;
- unmethylated regions and DNA methylation valleys, CpG-island region, array probe coverage, 167 bp fragment windows, and masks (sex chromosomes, allele-linked CpGs) so that an allelic ½ is never read as equal odds;
- per-CpG noise maps that separate the person from the counting, the covariance of person differences along the genome, and each CpG's informativeness for each cell type at 10× and 30× depth;
- cell-type-specific markers graded by how uniquely they name a cell against its nearest relatives, the per-cell reference for reading each cell inside a mixture, a plasma background template, a catch-all column for cell types absent from the atlas, a dictionary with one entry per cell type, and the law fingerprint of every library.

**IAM-Atlas v2.1 (methylation arrays; 10.5281/zenodo.23441999; posterior draws 10.5281/zenodo.23422688).** 79 purified human cell types at 813,951 Illumina array CpG sites, from one Bayesian hierarchical fit of 702 samples drawn from 21 public sources, with arrays and whole-genome bisulfite sequencing placed on one array scale. For every cell type at every site it gives the posterior mean level, its 95 % interval and the person-to-person spread of that cell, each with its convergence diagnostics (R-hat and effective sample size); each source study carries its own offset, so laboratory and batch differences are modeled rather than averaged in. Nothing is imputed: a cell type not measured at a site is marked as not measured. The fit ran as 700 separately sampled blocks by Markov chain Monte Carlo; every block, 100 posterior draws of each cell's mean and donor spread, the priors and the sampler warnings are published as their own record. Every site keeps one place on a HEALPix sphere, so any two cells, or a person's sample, can be compared site for site. Its uses were commissioned by tests whose rules were sealed before their data were read.

For comparison, the array references the field uses give a single average level per cell type: six blood cell types (FlowSorted.Blood.EPIC), twelve (FlowSorted.BloodExtended.EPIC), 25 tissues and cell types (Moss et al. 2018), or 40 cell types across 13 tissues imputed from single-cell RNA data (EpiSCORE, Zhu et al. 2022). We found no other array atlas that gives, from one joint fit across sources, an interval and a person-to-person spread for every cell type at every site, or that publishes its posterior draws. That is what lets an array sample be read against a reference that states its own uncertainty, and it is the base on which the law's levels are carried onto arrays through each platform's own response.

**What is new.** Other atlases measure levels and call markers by cut-offs, and their reference is a cohort mean. These carry a reference level from physics at every CpG, separate the person from the counting at every CpG, and grade each marker by uniqueness, so any single sample is read against the law rather than against controls.

**The atlas is calibrated, not adjusted.** The instrument carries a calibration of each atlas column against IAM's Law (`IAMCell_Instrument/chain/Runtime Matrices/Atlas_Law_Calibration`). It flags columns whose own libraries read off the law, for example from impure libraries or 5-hydroxymethylcytosine, and attaches that flag to every result that names the cell. It never changes a reading, and it cannot move the reference point, which is derived from the drive of one ATP, not fitted to any group of samples. The atlas files on Zenodo are not altered by it. The folder's README gives the rule, the 173 library readings it is built from, and a short recipe that rebuilds it.

![IAM's Universe](../5_Explanatory_Supplement/figures/iam_ill_universe.png)

<sub>**IAM's Universe:** from the cell to one CpG, and what IAMCell reads at each scale.</sub>

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at equal odds); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), equal odds ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
| **Partially methylated domains** | regions found by segmentation (hidden Markov models or tuned thresholds), a yes-or-no call | a continuous looseness for every domain, with the turning point at the constant 1/e from the law | the boundary is the same in every sample and every laboratory; a domain's state is a number, not a call | domain amount 0.2928 predicted, 0.291 measured blind |

*Current practice as described in:* Burger et al. 2013 (MethylSeekR).

> ### New to the field
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **noise covariance** *(from cosmic-microwave-background analysis)*: describes how person-to-person differences are correlated between neighboring genomic windows, so that a reading does not count one correlated block as many independent sites.
> - **a reference published as a full posterior (CosmoMC / NUTS practice)** *(from cosmic-microwave-background analysis)*: the array atlas is released as a full posterior: the mean, interval and donor spread of every cell type at every site, and 100 posterior draws, so any downstream reading carries the reference's own uncertainty.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **Birth marks: each cell type's identifiers graded by how uniquely they name it**: the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); the difference: grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new.
> - **half-mission difference maps and split-half null tests** *(from cosmic-microwave-background analysis)*: the field has split-sample reproducibility; the difference: the per-CpG noise maps are the CMB form.
> - **foreground masks and templates** *(from cosmic-microwave-background analysis)*: masking sex chromosomes and SNP-affected probes is standard practice; the difference: the template treatment of the plasma background is the CMB form.
> - **signal-to-noise at a given depth (the observer's sensitivity at a given integration time)** *(from cosmic-microwave-background analysis)*: the field selects markers by effect size (Loyfer et al. 2023, credited); the difference: dividing by noise separated into person and counting at a stated depth is the observer's form.


</details>

## Its instruments

40 instruments, in the Handbook's sections. Each section opens with a click; each instrument links to its row in the Handbook.


<details>
<summary><b>Intake, meters and calibration</b> (1 instruments) &#9654;</summary>

- [Atlas column calibration flag](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17) — in use

</details>

<details>
<summary><b>Atlas layers</b> (38 instruments) &#9654;</summary>

- [Per-CpG methylation level, atlas layout (74 cell types)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) — in use
- [Methylation state per CpG (methylated / unmethylated / intermediate)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02) — in use
- [Reference methylation level per CpG](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03) — in use
- [Laboratory-term calibration of the held-CpG methylation level](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) — in use
- [Biological variability per CpG (donor-to-donor)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) — in use
- [Read-half noise per CpG (counting)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) — in use
- [Borrowed noise for thin cells](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) — in use
- [Covariance of person differences along the genome](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) — in use
- [Marker informativeness per CpG (brilliance)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) — in use
- [Cell-type-specific markers (identifiers)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) — in use
- [PMDs and HMDs (loose and highly methylated domains)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) — in use
- [Unmethylated regions and DNA methylation valleys (unmethylated runs)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) — in use
- [Genomic region (CpG island context)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) — in use
- [Array probe coverage](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14) — in use
- [Fragment-length windows](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15) — in use
- [Masks](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) — in use
- [Problematic regions set aside (ENCODE Blacklist v2)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) — in use
- [Plasma background](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) — in use
- [Per-cell reference](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) — in use
- [Laboratory-split map](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) — in use
- [Simulation set (synthetic plasma)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) — in use
- [Packaging and deposit](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at23) — in use
- [Constitutively methylated background](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) — in use
- [Atlas dictionary (one entry per cell type)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25) — in use
- [Law fingerprint per library](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) — in use
- [Signal stacking with brilliance weights](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) — in use
- [Fragment channel: size, footprint, fuzziness](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) — in use
- [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-t01) — in use
- [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01) — in use
- [IAM-Atlas v2.1: the 95 % range of every reference value](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02) — in use
- [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03) — in use
- [IAM-Atlas v2.1: convergence certificate and observation count at every value](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04) — in use
- [IAM-Atlas v2.1: the site table and its genome keys](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05) — in use
- [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06) — in use
- [IAM-Atlas v2.1: sex-chromosome sites](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07) — in use
- [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08) — in use
- [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09) — in use
- [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10) — in use

</details>

<details>
<summary><b>Methylation arrays</b> (1 instruments) &#9654;</summary>

- [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05) — in use

</details>

## The two atlases, and what each is for

IAMCell carries two atlases. They answer different questions and are used on different inputs.


<details><summary><b>Atlas_IAMCell v3: the sequencing ruler</b></summary>


- **What it is.** Every one of 28,217,448 CpGs of the human genome (hg19 numbering), for 74 cell types (58 in the base atlas and 16 added for identification), from the deep whole-genome bisulfite sequencing of purified cells by Loyfer et al. 2023 (Nature 613:355; GSE186458). Public, with every file's checksum: [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829).
- **What it holds.** For every CpG and cell type: the counts read ($m$ and $n$); the state on the law (kept methylated, kept unmethylated, or loose), chosen by likelihood where the field cuts at 0.2 and 0.8; the domain looseness $x$, the share of loose CpGs among classed CpGs within ±125 kb, with partially methylated domains bounded at the law's $l^* = 1/e$ rather than by a fitted segmentation; the law's level at that site and cell (the law layer); the noise maps that separate the person from the counting; masks for sex chromosomes and allele-linked CpGs, so an allelic ½ is never read as equal odds; and the markers that separate each cell from its nearest relatives. The full inventory of layers is in the [atlases README](README.md).
- **What is measured and what is derived.** The layout (class, looseness, which cells hold which sites) and the noise maps are measured, once, on purified cells. The level at every held and unmethylated site, the law layer, is derived from $M$ and that layout. A sequenced sample's gauge readings are read against the law layer, never against the donors' measured levels.
- **How a researcher gets it.** One command downloads it from Zenodo, checks every file and resumes if interrupted (about 26 GB unpacked); the one button refuses a partial copy.


</details>


<details><summary><b>IAM-Atlas v2.1: the array reference</b></summary>


- **What it is.** 79 purified human cell types at 813,951 Illumina array CpG sites (450K, EPIC v1 and EPIC v2), from one Bayesian hierarchical fit of 702 samples drawn from 21 public sources. For every cell type at every site: the posterior mean level, its 95 % interval and the person-to-person spread, each with its convergence diagnostics (R-hat and effective sample size). Each source study carries its own offset, so laboratory and batch differences are modeled rather than averaged in, and nothing is imputed. The fit ran as 700 blocks by Markov chain Monte Carlo, and 100 posterior draws of every block are published as their own record ([10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688)). Public: [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999).
- **What it is for.** Identification on arrays (which cells are in a blood array, with posterior intervals on each share), and the measured reference against which each found cell's methylation entropy reading is read on arrays.
- **Why arrays keep their own atlas.** An array's signal is a fluorescence ratio whose response to a given methylation level depends on the platform; reading arrays on the sequencing atlas would need a transfer that adds its own uncertainty. The array atlas is fitted on arrays, so the comparison is like for like, with its uncertainty carried into every reading.


</details>

### What neither atlas does

Neither atlas is ever used as a control group for a sample. Neither is refitted when a sample is added. Neither decides the route a sample takes: the sample's own evidence does (the cells the Deconvolver finds, its mixture check and the form of the input), and the specimen label is only recorded and compared with what was found.

## Where the 1 comes from: the law sets the level, the atlas gives the layout

Every reading on IAMCell's gauge is a ratio: what the sample shows, divided by what IAM's Law says that same cell must show. A reading of 1 is the law's point. Left of 1 is more fidelity on the cell's surface, down to the floor; right of 1 is less fidelity, toward rising entropy, up to the ceiling where every identity site is at equal odds. This section explains exactly where the denominator, the 1, comes from, because it is the single most important difference between IAMCell and the way the field reads methylation today.


<details><summary><b>On sequencing, the 1 always comes from IAM's Law</b></summary>


For every sequenced sample (whole-genome bisulfite or enzymatic conversion, plasma cell-free DNA, buffy coat, tissue, purified cells, single molecules), every reading that places a sample on the gauge takes its reference value from the law, computed from one ATP at body temperature ($M$ = 20.94) and the cell's own layout. None of them takes its reference value from the average of any group of people.

| Reading | What it divides by |
|---|---|
| Maintenance reading (the whole sample, and each cell the Deconvolver finds) | the law's maintenance error at each CpG's domain looseness and the cell's own loose share, $\varepsilon(x, L)$, times the laboratory's term |
| De novo reading (the unmethylated side) | the law's stray-writing level $D(L)$ at the sample's own layout |
| Methylation entropy reading (the whole sample, and each cell the Deconvolver finds) | the atlas's law layer: the law's level at every CpG for every cell type, mixed in the sample's own cell shares |
| The Information Sphere, the Globe, the Locator | the law's expected state at every unit of the genome |
| Per-cell maintenance and de novo readings by component separation | the law's levels at each found cell's own layout, fitted jointly with the shares |


</details>


<details><summary><b>What the atlas is used for on sequencing</b></summary>


The atlas (Atlas_IAMCell v3, built from the purified-cell sequencing of Loyfer et al. 2023: 74 cell types at every one of the genome's 28,217,448 CpGs) still enters every sequenced reading, but never as the 1. It enters in five places:

1. **Identity: the layout.** Which CpGs each cell type keeps methylated, which it keeps unmethylated, which it leaves loose, and how loose each domain is ($x$, the share of loose CpGs among classed CpGs within ±125 kb). The law needs this layout to compute its level: the same law gives a different expected error at a CpG in a tight domain than in a loose one, so the law cannot be applied until the layout is known. This is the atlas's main job.
2. **Identification.** The Deconvolver names the cells in a sample, and their shares, by comparing the sample's molecules with each cell type's layout. Identification is by address (which sites), never by performance (how well they are kept), so a cancer cell that writes more is still recognized as the cell it came from.
3. **The band around 1.** The atlas's noise maps and the person-to-person widths say how far a sample normally sits from 1 by chance and by who the person is. They set the width of the band, never the center.
4. **Loose sites.** At CpGs a cell type leaves loose (neither kept methylated nor kept clear), the law's level is ½, equal odds: such a site is restored without a sustained push (long form 1d). In the purified-cell atlas the CpGs classed as loose average 0.553 instead (74 cell types; k = 2 interval 0.549 to 0.557), the same at every domain looseness, so the expected value there is the atlas's measured level. This is the one place a measured level enters an expected value, and it is confined to loose sites; the readings on the gauge are read at held and unmethylated sites.
5. **Two comparison readings.** The methylation-pattern distance from the depth-matched reference, and the angle to the reference atlas, are comparisons by design: they say how far a sample's pattern is from the atlas's purified cells. They are reported beside the gauge, never on it.


</details>

### Arrays are the exception

On Illumina arrays (450K, EPIC v1, EPIC v2) a probe reports a fluorescence ratio for one CpG, not molecules. The law's levels are stated per molecule and per call, and an array's response to a given level depends on its chemistry, probe design and dye. So on arrays:

- the methylation entropy reading of each found cell is read against the measured level of that cell type in IAM-Atlas v2.1 (a Bayesian fit of 702 purified-cell arrays, with each probe's posterior mean and 95 % interval), not against the law;
- the law reaches arrays through the array-transfer readings, which carry the law's levels through each platform's own response;
- every array's own calibration line (offset and gain, fitted on its fixed probes) is removed before any cell is named;
- what an array cannot see (the CpGs it has no probe for, and so most of each cell's domains) is stated in the report.

The array path is therefore a measured comparison anchored to the purified-cell reference with its full uncertainty, while the sequencing path is a measurement against the law. The report says which one it is.

### Two numbers measured once, by role

- **Each laboratory's term.** One number per laboratory that carries its chemistry, library preparation and counting; it scales the law's expectation and never touches the cell. The atlas laboratory's term on held calls is 1 (measured 0.992, 95 % 0.975 to 1.013, from one library of each of 73 cell types). See [Laboratories: one number, not a batch correction](../README.md#labterm_vs_batch).
- **The person-to-person widths.** 0.040 in ln on the maintenance side and 0.080 on the unmethylated side, measured across the atlas's donors. The part a person carries in every one of their cells is one sixth of it, derived from the two strands of a CpG (a pair has three states, no tag, one, two, and a quantity spread evenly over three states has variance 1/6).

## Published data (Zenodo)

<details><summary><b>Show: Published data (Zenodo)</b></summary>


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


</details>

## What is in Atlas_IAMCell v3, and what reads it

<details><summary><b>Show: What is in Atlas_IAMCell v3, and what reads it</b></summary>


Atlas_IAMCell v3 (28,217,448 CpGs, 74 cell types) is published on Zenodo ([10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829)). Tier 0 is small and always downloaded; tier 1 holds one file per layer and chromosome (Parquet, one column per cell). Sizes are as published.

| Piece | Tier | Files | Size (MB) | What it is | Read by |
|---|---|---|---|---|---|
| `README` | top | 2 | 0.0 | the archive's description | not read at run time |
| `chrdone` | top | 25 | 0.1 | per-chromosome build records | not read at run time |
| `dict_runs` | tier 0 | 1 | 16.5 | the dictionary's runs | stage_atlas_layers |
| `dictionary` | tier 0 | 1 | 0.0 | per cell: relatives, birth marks at three uniqueness levels, the law's readings | the Deconvolver's tools, the unwritten side, the Globe |
| `dictionary_v1` | tier 0 | 2 | 0.2 | the dictionary as a table | not read at run time |
| `env_summary` | tier 0 | 1 | 0.0 | summary of the build environment | not read at run time |
| `identifiers_stable` | tier 0 | 1 | 59.7 | birth marks stable across persons | stage_atlas_layers |
| `labsplit` | tier 0 | 5 | 40.0 | the laboratory split of the libraries | the laboratory term (stage_atlas_layers) |
| `lawprint_libraries` | tier 0 | 1 | 0.1 | each library's reading on the law (the law fingerprint) | the law fingerprint (stage_lawprint) |
| `libraries` | tier 0 | 1 | 0.0 | the libraries used, with purity and donor halves | stage_atlas_layers, stage_lawprint |
| `loose_domains` | tier 0 | 1 | 1.1 | the loose domains | stage_atlas_layers |
| `percell_ref_v3` | tier 0 | 1 | 59.9 | each cell's unique runs with the other cells' law levels there (the per-cell score's reference) | the per-cell score (stage_percell_law), the Deconvolver's call |
| `runs` | tier 0 | 1 | 77.7 | held and unmethylated runs with their context | stage_atlas_layers |
| `units_part` | tier 0 | 3 | 415.4 | the Information Sphere's unit count tables | the Information Sphere |
| `brill10` | tier 1 | 25 | 4,000.5 | brilliance at 10 calls: how strongly the CpG names its cell (the stacking weight) | the Deconvolver's tools (stage_deconv_tools), stage_atlas_layers |
| `c1` | tier 1 | 25 | 2,488.6 | noise map 1, its counting part | stage_iamcell_atlas |
| `c2` | tier 1 | 25 | 3,193.0 | noise map 2, its exact counting part | stage_iamcell_atlas, stage_law_sphere |
| `cls` | tier 1 | 25 | 441.8 | the law's state of each CpG per cell: 0 unclassed, 1 held, 2 bare, 3 loose | stage_atlas_layers (identification, the per-cell score's classes) |
| `d1` | tier 1 | 25 | 2,803.4 | noise map 1 (donor halves) | stage_iamcell_atlas (noise), the Sphere viewer |
| `d2` | tier 1 | 25 | 3,303.6 | noise map 2 (read halves) | stage_iamcell_atlas (noise), the Sphere viewer |
| `identifiers` | tier 1 | 25 | 113.9 | each cell's birth marks: brilliance at 10x and 30x, stability across persons, per-call likelihood ratios, nearest gene | stage_atlas_layers, the report |
| `law_level` | tier 1 | 25 | 1,727.1 | the law's level per cell (held 1 - eps(x, L); bare 1/(1 + D(x, L)); loose measured) | stage_atlas_layers, stage_iamcell_atlas, stage_entropy_law |
| `m` | tier 1 | 25 | 1,858.9 | methylated calls per cell (the layout, measured) | stage_iamcell_atlas |
| `n` | tier 1 | 25 | 1,920.5 | calls per cell (the layout, measured) | stage_iamcell_atlas, the atlas ruler |
| `sigma2` | tier 1 | 25 | 3,265.1 | person-to-person variance per CpG and cell | stage_iamcell_atlas, the per-cell score (stage_percell_law, stage_percell_sep) |
| `sites` | tier 1 | 25 | 210.2 | each CpG's genomic region class, array visibility, mask bits, fragment window and catch-all states | the atlas ruler and the place tables |
| `x250` | tier 1 | 25 | 330.8 | domain looseness x 250 (loose where x > 1/e) | stage_atlas_layers, the Deconvolver's tools, the fragment channel |


</details>

## Methods brought from cosmic-microwave-background analysis

<details><summary><b>Show: Methods brought from cosmic-microwave-background analysis</b></summary>


14 instruments in this release take their method from CMB analysis. Each is named as cosmologists name it; where DNA methylation already has a counterpart it is credited in the instrument's Handbook row.

| Instrument | The CMB method | What it does here | In DNA methylation |
|---|---|---|---|
| [Masks](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) | the Galactic and point-source masks | Sets aside CpGs that would mislead a reading: sex chromosomes, mitochondrial DNA, and sites near one half because of the two alleles (imprinting or allele-specific methylation), which the law would otherwise read as equal odds. | Excluding sex chromosomes, blacklisted regions and imprinted or allele-specific sites is common practice (ENCODE blacklists; imprinting catalogs), credited. |
| [Problematic regions set aside (ENCODE Blacklist v2)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) | The Galactic and point-source masks: regions of the sky where the foreground, not the cosmic microwave background, sets the signal, removed before any power spectrum is computed. | Short reads pile up, or cannot be placed uniquely, in a few hundred regions of the genome: around centromeres and telomeres, in satellite repeats and in recently duplicated blocks. | Nothing new in the list itself; new here is that the regions leave the law readings before the reference point 1 is computed, so the whole-sample readings are not pulled by them. |
| [Simulation set (synthetic plasma)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) | the FFP10 end-to-end simulations | Builds synthetic plasma samples with known shares and scores from the atlas and its noise maps, and reads them through the whole chain to check that every share and score is recovered within its uncertainty. | In silico mixtures with known proportions are the field's standard validation of deconvolution (CelFiE, cfSort and others use simulated or spiked-in mixtures), and end-to-end injection and recovery is standard in cosmology pipelines, ... |
| [Signal stacking with brilliance weights](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) | stacking a map on known positions to bring a faint signal above the noise | Adds the evidence for one cell type over all its markers, weighting each by its informativeness, so that a cell present at a small share in a cfDNA mixture becomes visible. | Signal stacking is established in astronomy and cosmic microwave background analysis (galaxy and CMB stacking), credited, and aggregating signal over many methylation markers to detect a small fraction is common in cell-free DNA work (for ... |
| [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-t01) | Markov chain Monte Carlo posterior sampling of parameters (CosmoMC); the No-U-Turn sampler itself is from statistics (Hoffman and Gelman 2014) | Fits the array atlas as a Bayesian hierarchical model (Markov chain Monte Carlo, No-U-Turn sampler), giving each cell type at each array CpG a posterior level with its interval and each source study its own offset, so array deconvolution ... | Markov chain Monte Carlo (Metropolis et al. 1953), the No-U-Turn sampler (Hoffman and Gelman 2014) and NumPyro (Phan et al. 2019) are established, as is MCMC parameter estimation in cosmology (CosmoMC, Lewis and Bridle 2002), all credited. |
| [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01) | one sky map made from many detectors' scans, each scan's offset fitted beside the sky (destriping) | The reference the array route reads against. | Purified-cell array references exist (published array atlases of blood and tissue cell types). |
| [IAM-Atlas v2.1: the 95 % range of every reference value](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02) | posterior parameter estimation with full uncertainty | Every reference value carries its 95 % range from the sampler's posterior draws, so a deconvolution or marker search built on the atlas can carry the reference's own uncertainty. | Error bars on every reference value of a cell-type atlas, from the full posterior. |
| [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03) | cosmic variance | The fit separates how well each cell's average is known (AV02) from how much a new person's cell varies around it. | Separating sample variance from the error on the mean, site by site, in a cell-type atlas. |
| [IAM-Atlas v2.1: convergence certificate and observation count at every value](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04) | the Gelman-Rubin convergence statistic of every cosmological chain; masks, never filling | Every value carries its convergence statistic and the number of observations behind it. | A convergence certificate stored at every value of a reference atlas. |
| [IAM-Atlas v2.1: the site table and its genome keys](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05) | the pointing solution (which sky position each detector sample saw) | The keys that let the array route meet the sequencing route: array identification numbers probes by their CpG through the sequencing key (marker halves, block bootstrap), and the birthmark stack reaches the probes that carry the sequencing ... |  |
| [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06) | HEALPix pixelization of the sky | Every site of the atlas at one fixed place on an equal-area HEALPix sphere, so every cell and every sample share one map site for site. |  |
| [IAM-Atlas v2.1: sex-chromosome sites](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07) | the Galactic mask | Probes on the sex chromosomes are set aside before the array call, because X inactivation and the Y chromosome make their levels depend on sex rather than cell type. |  |
| [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08) | cross-calibration of two instruments on the same sky (Planck against WMAP) | A measured straight-line relation between the array atlas and the published sequencing atlas of the same cells, used by the entropy reading on whole-genome sequencing against the array atlas. |  |
| [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10) | noise maps released beside the sky maps | Maps of the width of each value's 95 % range, pixel by pixel, for every cell, drawn on the array sky (AV06). | Per-site uncertainty maps of a cell-type atlas. |


</details>

## Methods from other fields and from this work

<details><summary><b>Show: Methods from other fields and from this work</b></summary>


Methods that do not come from cosmology: the methods of this work first, then every other instrument of this release with the field its method comes from, as credited in its Handbook row.

| Method of this work | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Birth marks: each cell type's identifiers graded by how uniquely they name it** | this work, built on the field's cell-type-specific markers | for each of the 74 cell types, the CpGs that name it, each with its state on the law, its stability across persons, the likelihood ratio a single call carries, its brilliance at 10x and 30x and the nearest gene, graded against the cell's two nearest relatives so that a mark shared with a sibling type is not counted as proof. In a sample, the birth-mark test asks how many of a cell's marks were covered and how strongly they point to it | the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new | Loyfer et al. 2023 Nature 613:355 |

26 instruments:

| Instrument | Where its method comes from | What it does here |
|---|---|---|
| [Atlas column calibration flag](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17) | References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. | Tags each atlas column that sits off the law's reference level for a stated reason (purity, donor condition, 5hmC content) and carries that tag into every deconvolution result or per-cell score that names that atlas cell type. |
| [Per-CpG methylation level, atlas layout (74 cell types)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) | Atlas libraries: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6 (39 cell types, 205 libraries); levels per CpG. | This is the atlas itself: the per-CpG methylation level of each of 74 reference cell types after library-purity cleaning. |
| [Methylation state per CpG (methylated / unmethylated / intermediate)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02) | IAM (this work). | Sorts every CpG in every reference cell into the law's three states (methylated and held, unmethylated, or loose) by comparing the read counts with the law's fixed levels, so that no cutoff is fitted per class. |
| [Reference methylation level per CpG](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03) | IAM (this work). | Gives the methylation level each CpG should read at its reference point, computed from the cost of a hold and the domain looseness around the CpG rather than from a control cohort's mean, so that a single plasma or tissue read can be ... |
| [Laboratory-term calibration of the held-CpG methylation level](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) | IAM (this work). | Divides each laboratory's departure from full methylation at held CpGs by that laboratory's own named term, so that readings are placed against the law's reference rather than against an averaged set of control samples, and the offset ... |
| [Biological variability per CpG (donor-to-donor)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) | Split-half noise-map differencing method credited to the Planck CMB mission; field analog is inter-individual (donor-to-donor) variability tables used in methylation studies. | Measures how much the methylation level at each CpG genuinely differs from donor to donor once read-sampling noise is subtracted, which sets the width of the operating range around the law's reference level so that a real exceedance is not ... |
| [Read-half noise per CpG (counting)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) | Planck Collaboration (2020) Planck 2018 results III, A&A 641:A3 (half-mission, ring and detset null tests and difference maps). | Splits each library's reads into two random halves and compares the half-to-half difference at each CpG with the exact counting variance, so that finite-depth sampling scatter is not read as real heterogeneity, stray writing or ... |
| [Borrowed noise for thin cells](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) | References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514. | Assigns an operating-range width to cell types too thinly sampled to split into halves, by borrowing the median split-half variance of better-sampled cell types matched on class, methylation-level decile and PMD versus non-PMD region, so ... |
| [Covariance of person differences along the genome](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) | CMB noise covariance (credited). | Measures how far along the genome people's departures from the reference level stay correlated (from 1 to 100 CpGs apart), so that errors on summed or binned CpGs (domains, PMDs, deconvolution scores) use the real covariance instead of ... |
| [Marker informativeness per CpG (brilliance)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) | Marker selection by effect size as in Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6; denominator from the atlas noise maps (IAM). | Scores every CpG for every cell type by the gap between that cell and all others divided by person-to-person plus counting noise, so that the most informative CpGs carry the identification of each cell in a mixture. |
| [Cell-type-specific markers (identifiers)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) | Unmethylated markers as in Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. | Finds the CpGs where exactly one cell type is methylated, or exactly one is unmethylated; these are the addresses the deconvolution and the per-cell scores read. |
| [PMDs and HMDs (loose and highly methylated domains)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) | PMD calling: Lister et al., Nature 462, 315-322 (2009), PMID 19829295; Zhou et al., Nature Genetics 50, 591-602 (2018), PMID 29610480. | Gives each CpG its domain looseness (the share of loose CpGs around it) and marks domains looser than the law's reference looseness 1/e as PMDs; the law's domain term reads this value at every CpG. |
| [Unmethylated regions and DNA methylation valleys (unmethylated runs)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) | UMR/LMR callers (Burger 2013), DMVs (Xie 2013); credited | Maps each cell type's runs of unmethylated CpGs and the runs unique to one cell type; the unique runs are where a cell's own de novo strays and its share in a mixture are read. |
| [Genomic region (CpG island context)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) | CpG island definition: Gardiner-Garden and Frommer, Journal of Molecular Biology 196, 261-282 (1987), PMID 3656447; UCSC Genome Browser CpG island track. | Places each CpG in its island, shore, shelf or open-sea region and marks the CpGs unmethylated in every classed cell, which form the reference set for the plasma background template. |
| [Array probe coverage](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14) | Illumina HM450K and EPIC manifests; probe annotation: Zhou, Laird and Shen, Nucleic Acids Research 45, e22 (2017), PMID 27924034. | Records which CpGs the HM450K and EPIC arrays actually probe, so that a law reading absent on an array is known to be outside the manifest rather than missing from the reference level. |
| [Fragment-length windows](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15) | nucleosome core 147 bp (physics). | Groups CpGs that one cfDNA fragment of nucleosome length can carry together, so that fragment-level readings (per-read patterns, cell of origin) know what a single molecule can show. |
| [Plasma background](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) | none as a template. | Models the fully methylated fragments plasma carries at CpGs every reference cell keeps unmethylated, so that this background is removed before any cell's unmethylated-side score is read in plasma. |
| [Per-cell reference](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) | IAM (this work). | Supplies, at the CpGs where only one cell type is unmethylated or methylated, the law's levels for every other cell, so that this cell's own maintenance error and de novo rate can be read inside a mixture. |
| [Laboratory-split map](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) | IAM (this work). | Maps where a second laboratory's reading of the same cell type departs from the atlas beyond counting and person noise; a uniform shift is that laboratory's term, and a regional pattern would call for a per-region calibration. |
| [Packaging and deposit](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at23) | Zenodo v3 deposit; sha256 checksums listed; the atlas build code (published with the atlas); book chapter ch:atlasv3; Decoder "21b. | Fixes how the atlas's per-CpG layers are chunked into Parquet files and deposited with per-file sha256 hashes, so that every downstream product can be rebuilt and verified rather than read from partial, unverifiable slices. |
| [Constitutively methylated background](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) | constitutively methylated regions (field term) | Identifies the CpGs every cell type keeps methylated; each call there is unmethylated with probability set by the laboratory term times the law's steady-state maintenance error, so they read the maintenance error of whatever DNA is present ... |
| [Atlas dictionary (one entry per cell type)](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25) | cell-type-specific markers (Loyfer 2023), LMRs, valleys, PMDs (credited). | Holds one entry per cell type: its PMD fraction, its methylated, unmethylated and loose shares, and its two nearest relatives; the per-cell scores take each cell's L and kappa from here. |
| [Law fingerprint per library](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) | IAM (this work). | Reads each reference library on the law with the same chain that reads a sample, so that every atlas cell type has its own readings on the law's scale; tested, these readings are set by the cell type and name the cell well above chance. |
| [Fragment channel: size, footprint, fuzziness](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) | DELFI (Cristiano et al. 2019); Griffin (Doebley et al. 2022). | Reads cfDNA fragmentomics beside methylation (the short-to-long ratio, the nucleosome footprint at open chromatin and the sharpness of nucleosome positioning), split by PMD and HMD. |
| [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](../5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09) | IAM-Atlas v2.1 (this work); 2.5th to 97.5th percentile band over the reference sequencing libraries. | The range the region readings of the atlas's reference sequencing inputs span, used as the measured band for those readings. |
| [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05) | IAM-Atlas v2.1 (this work), built from 21 public array sources listed in the atlas's inputs and references. | Holds the array-platform reference methylome: the per-CpG methylation level for each of 79 cell and tissue types pooled from 21 source studies, with its person-to-person and laboratory-to-laboratory spread, used to identify and deconvolve ... |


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
| atlas_law_calibration_v3_libraries.csv | 12,784 | `3e1b744945c9df0c` | CSV: gsm, atlas_column, reading, reading_se, isolated_losses_counted, isolated_losses_expected, held_only_molecules | build_atlas_calibration.py, stage_atlas_layers.py |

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
| intake_thresholds_v1.json | 1,479 | `58f7e6073e8f2a5c` | JSON, keys: call_rate, detection, bead, bisulfite_conversion. version v1 | run_sample.py, stage_0_intake.py |
| intake_thresholds_v2.json | 3,761 | `c0941e5a58d2f95f` | JSON, keys: call_rate, detection, bead, bisulfite_conversion, hybridization, extension. version v2 | run_sample.py, stage_0_intake.py |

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
| donor_sd_part1.parquet | 22,048,282 | `ce7876da7306d780` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| donor_sd_part2.parquet | 20,961,988 | `55e33d801ac47f1a` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| donor_sd_part3.parquet | 23,656,950 | `502ea631629f3b4f` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| meth_part1.parquet | 15,665,863 | `2ac0f089e573d0d2` | table: 813,951 rows x 19 columns (adipocytes, aorta endothelium, b cells, bladder epithelium, breast basal epithelium, breast luminal epithelium, cardiomyocyte, cd4 t cells ...) | stage_metaa_atlas.py |
| meth_part2.parquet | 15,385,492 | `85a4316dd1ed7e6f` | table: 813,951 rows x 19 columns (gastric body epithelium, gastric fundus epithelium, granulocytes, heart fibroblasts, hepatocyte, kidney glomerular endothelium, kidney glomerular epithelium, kidney tubular endothelium ...) | no chain code |
| meth_part3.parquet | 16,141,656 | `a2081ffea021f8d6` | table: 813,951 rows x 19 columns (oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha, pancreatic beta, pancreatic delta, pancreatic duct, prostate epithelium ...) | no chain code |
| mu_part1.parquet | 20,614,746 | `67654319806c3385` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_part2.parquet | 20,431,974 | `bed1be1d8564dd1c` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_part3.parquet | 20,172,011 | `bd69f722e3f2590c` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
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
| README.md | 961 | `0597ab4f7420cd2c` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| README.md | 1,536 | `32bc90c20be9a013` | - | stage_iamcell_atlas.py, wire_checks.py |
| metaa_inner_reference_t3.json | 447 | `99437d38429270ac` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_t3.parquet | 5,538,290 | `d07f46168f37facc` | table: 326,553 rows x 8 columns (cell, probe, cpg, meth_inner, reads_inner, meth_end, reads_end, donors) | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_v1.json | 539 | `e1a733ff09b464bc` | JSON, keys: trimmed_rows, rows_left_out, rows, cells, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_inner_reference_v1.parquet | 5,609,489 | `88d3cd49cc7e8492` | table: 326,417 rows x 8 columns (cell, probe, cpg, meth_inner, reads_inner, meth_end, reads_end, donors) | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_seq_reference_v1.json | 2,207 | `30666e57c383fc92` | JSON, keys: cells, rows, per_cell, skipped_not_in_v21, output, command, label | stage_metaa_atlas.py, stage_seq_atlas.py |
| metaa_seq_reference_v1.parquet | 8,345,056 | `85b1ed6ce0f3b7aa` | table: 326,633 rows x 13 columns (cpg, cell, probe, donors, reads, meth, level, spread ...) | stage_metaa_atlas.py, stage_seq_atlas.py |
| README.md | 256 | `04b1491668406e1f` | - | stage_iamcell_atlas.py, wire_checks.py |
| README.md | 230 | `448cf1dd1b5c07dc` | - | stage_iamcell_atlas.py, wire_checks.py |
| donor_sd_part1.parquet | 22,048,282 | `ce7876da7306d780` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| donor_sd_part2.parquet | 20,961,988 | `55e33d801ac47f1a` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| donor_sd_part3.parquet | 23,656,950 | `502ea631629f3b4f` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| mu_hi_part1.parquet | 20,386,638 | `c54fce68b53063d1` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_hi_part2.parquet | 20,223,719 | `e2d825ebd0189fe2` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_hi_part3.parquet | 21,568,639 | `176bdc352b16c0cb` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| mu_lo_part1.parquet | 23,266,379 | `61309123dc0212fd` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_lo_part2.parquet | 23,294,372 | `78cd97b06dbd5c9c` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_lo_part3.parquet | 24,016,869 | `005643fe2674e7a9` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
| mu_part1.parquet | 24,173,849 | `8a3c9b9484823989` | table: 813,951 rows x 27 columns (CMP (bone marrow), GMP (bone marrow), HSC (bone marrow), L-MPP (bone marrow), MEP (bone marrow), MPP (bone marrow), adipocytes, aorta endothelium ...) | no chain code |
| mu_part2.parquet | 23,908,702 | `652af132a8467519` | table: 813,951 rows x 26 columns (effector memory cd8 t cells, embryonic stem cells, endometrium epithelium, eosinophils, erythrocyte progenitors, fallopien tubes epithelium, gastric antrum epithelium, gastric body epithelium ...) | no chain code |
| mu_part3.parquet | 24,591,696 | `23d5698c3dd2988a` | table: 813,951 rows x 26 columns (naive cd8 t cells, neutrophils, nk cells, oligodendrocyte precursors, oligodendrocytes, pancreas endothelium, pancreatic acinar, pancreatic alpha ...) | no chain code |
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
| README.md | 1,321 | `49560236014e9a91` | - | stage_iamcell_atlas.py, wire_checks.py |
| build_variant_mask.py | 3,697 | `4c246e116feef5b1` | - | no chain code |
| variant_cpg_mask_v1.npz | 3,126,818 | `d433cada07d68b99` | arrays: cpg_index (2139228,) | stage_q2_selfref.py |

</details>

<details><summary>Where: the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py) (30 files)</summary>

| File | Bytes | sha256 (first 16) | What is inside | Named in |
|---|---|---|---|---|
| README.md | 7,304 | `3c5a9106a4a74ef1` | - | stage_iamcell_atlas.py, wire_checks.py |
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
| README.md | 27,232 | `dc73ab0c3007ecfc` | - | build_chain_sequence.py, stage_iamcell_atlas.py, wire_checks.py |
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

Data: Loyfer N. et al. (2023) Nature 613:355 (GSE186458); the array atlas's 21 source studies are listed in its record. Methods borrowed from cosmic-microwave-background analysis, named as their field names them: **half-mission difference maps** (Planck Collaboration 2020, A&A 641:A3): each cell type's donors are split into two halves; the half-difference contains no biology and measures noise, and the sum against the difference gives donor-to-donor variability per CpG; **noise covariance** of person differences along the genome; **foreground masks** (sex chromosomes, allelic sites); a **foreground template** (plasma background); a **residual / unknown component** column; **signal stacking** with informativeness weights; **jackknife by detector** (the laboratory-split map); **end-to-end simulations** (synthetic plasma). Bayesian hierarchical fitting of the array atlas: Hoffman & Gelman (2014) NUTS; Lewis & Bridle (2002) CosmoMC practice. Array references compared: Salas L.A. et al. (2018) Genome Biol. 19:64 (FlowSorted.Blood.EPIC); Salas L.A. et al. (2022) Nat. Commun. 13:761 (FlowSorted.BloodExtended.EPIC); Moss J. et al. (2018) Nat. Commun. 9:5068; Zhu T. et al. (2022) Nat. Methods 19:296 (EpiSCORE pan-tissue atlas).

