# IAMCell Atlases

**IAMCell Atlases: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays**

*Record:* Atlas_IAMCell v3: [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829) · IAM-Atlas v2.1: [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999) (posterior draws [10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688)) · molecule files: [10.5281/zenodo.24518180](https://doi.org/10.5281/zenodo.24518180)

An atlas, in the field's sense, is a reference methylome: the methylation level of each cell type at each CpG, measured on purified cells. Ours carries two rulers at every CpG. The first is the familiar one: **identity**, where each cell type keeps each CpG methylated or unmethylated (its layout), measured on purified cells. The second is new: **the reference scale**, the level each kept CpG should read under IAM's Law, computed from the free energy of one ATP and the cell's temperature, not from the mean of control samples. A single sample can therefore be read against its own reference level, CpG by CpG, with no control cohort.

**Atlas_IAMCell v3 (sequencing; 10.5281/zenodo.25001829).** One CpG per pixel across all 28,217,448 CpGs of the genome, 74 cell types (58 in the base atlas and 16 added for identification, megakaryocytes among them as an ordinary column), built from the open WGBS atlas of Loyfer et al. (Nature 2023, GSE186458), libraries at purity 0.85 or higher, except 16 of the 170 used (lowest 0.723) kept to give a cell type a third donor or added for identification, each flagged in the library table; coefficients read across libraries use only libraries at 0.85 or higher. Beside the counts and levels it carries:
- each CpG's state on the law (methylated at 1 − ε, unmethylated at 1/(1 + D), or loose at ½), chosen by likelihood where the field cuts at 0.2/0.8, and the law's reference level at every CpG;
- partially methylated and highly methylated domains (PMDs and HMDs) with the boundary at the law's looseness l* = 1/e rather than a fitted segmentation;
- unmethylated regions and DNA methylation valleys, CpG-island region, array probe coverage, 167 bp fragment windows, and masks (sex chromosomes, allele-linked CpGs) so that an allelic ½ is never read as the coin flip;
- per-CpG noise maps that separate the person from the counting, the covariance of person differences along the genome, and each CpG's informativeness for each cell type at 10× and 30× depth;
- cell-type-specific markers graded by how uniquely they name a cell against its nearest relatives, the per-cell reference for reading each cell inside a mixture, a plasma background template, a catch-all column for cell types absent from the atlas, a dictionary with one entry per cell type, and the law fingerprint of every library.

**IAM-Atlas v2.1 (methylation arrays; 10.5281/zenodo.23441999; posterior draws 10.5281/zenodo.23422688).** 79 purified human cell types at 813,951 Illumina array CpG sites, from one Bayesian hierarchical fit of 702 samples drawn from 21 public sources, with arrays and whole-genome bisulfite sequencing placed on one array scale. For every cell type at every site it gives the posterior mean level, its 95 % interval and the person-to-person spread of that cell, each with its convergence diagnostics (R-hat and effective sample size); each source study carries its own offset, so laboratory and batch differences are modeled rather than averaged in. Nothing is imputed: a cell type not measured at a site is marked as not measured. The fit ran as 700 separately sampled blocks by Markov chain Monte Carlo; every block, 100 posterior draws of each cell's mean and donor spread, the priors and the sampler warnings are published as their own record. Every site keeps one place on a HEALPix sphere, so any two cells, or a person's sample, can be compared site for site. Its uses were commissioned by tests whose rules were sealed before their data were read.

For comparison, the array references the field uses give a single average level per cell type: six blood cell types (FlowSorted.Blood.EPIC), twelve (FlowSorted.BloodExtended.EPIC), 25 tissues and cell types (Moss et al. 2018), or 40 cell types across 13 tissues imputed from single-cell RNA data (EpiSCORE, Zhu et al. 2022). We found no other array atlas that gives, from one joint fit across sources, an interval and a person-to-person spread for every cell type at every site, or that publishes its posterior draws. That is what lets an array sample be read against a reference that states its own uncertainty, and it is the base on which the law's levels are carried onto arrays through each platform's own response (in progress; added as a new version of this record).

**What is new.** Other atlases measure levels and call markers by cut-offs, and their reference is a cohort mean. These carry a reference level from physics at every CpG, separate the person from the counting at every CpG, and grade each marker by uniqueness, so any single sample is read against the law rather than against controls.

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), coin flip ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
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

## Contents

**Intake, meters and calibration** (1)

- Atlas column calibration flag — in use (development branch)

**Atlas layers** (28)

- Per-CpG methylation level, atlas layout (74 cell types) — in use (development branch)
- Methylation state per CpG (methylated / unmethylated / intermediate) — in use
- Reference methylation level per CpG — in use (development branch)
- Laboratory-term calibration of the held-CpG methylation level — in use (development branch)
- Biological variability per CpG (donor-to-donor) — in use (development branch)
- Read-half noise per CpG (counting) — in use (development branch)
- Borrowed noise for thin cells — in use (development branch)
- Covariance of person differences along the genome — in use (development branch)
- Marker informativeness per CpG (brilliance) — in use (development branch)
- Cell-type-specific markers (identifiers) — in use (development branch)
- PMDs and HMDs (loose and highly methylated domains) — in use (development branch)
- Unmethylated regions and DNA methylation valleys (unmethylated runs) — in use (development branch)
- Genomic region (CpG island context) — in use (development branch)
- Array probe coverage — in use (development branch)
- Fragment-length windows — in use (development branch)
- Masks — in use (development branch)
- Plasma background — in use (development branch)
- Unknown cell type column — development
- Per-cell reference — in use (development branch)
- Laboratory-split map — in use (development branch)
- Simulation set (synthetic plasma) — built
- Unit count tables — development
- Packaging and deposit — in use (development branch)
- Constitutively methylated background — in use (development branch)
- Atlas dictionary (one entry per cell type) — in use (development branch)
- Law fingerprint per library — in use (development branch)
- Signal stacking with brilliance weights — in use (development branch)
- Fragment channel: size, footprint, fuzziness — in use (development branch)

**Methylation arrays** (2)

- reference methylome for arrays (79 types) — in use
- Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler) — in use

## Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **half-mission difference maps and split-half null tests** | split the data into two halves; their difference contains no sky, only noise, so the noise is measured from the data themselves | each cell type's donors (and each library's reads) are split into two halves: the half-difference contains no biology and measures counting noise per CpG, and the rest is donor-to-donor variability. The field has split-sample reproducibility checks; separating counting noise from person-to-person variability at every CpG in a reference atlas is the CMB form | the field has split-sample reproducibility; the per-CpG noise maps are the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **noise covariance** | describes how the noise of neighboring pixels is correlated, so that a fit does not treat correlated pixels as independent | describes how person-to-person differences are correlated between neighboring genomic windows, so that a reading does not count one correlated block as many independent sites | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Planck Collaboration 2020 A&A 641:A3 |
| **foreground masks and templates** | remove the parts of the sky dominated by our own galaxy and model the remaining foreground with a template | mask the sex chromosomes and allele-linked CpGs so that a half-methylated allele is never read as the law's coin flip, and model the plasma background with a template | masking sex chromosomes and SNP-affected probes is standard practice; the template treatment of the plasma background is the CMB form | Planck Collaboration 2020 A&A 641:A4 |
| **a reference published as a full posterior (CosmoMC / NUTS practice)** | cosmological parameters are released as posterior chains, not only best values, so anyone can propagate the uncertainty | the array atlas is released as a full posterior: the mean, interval and donor spread of every cell type at every site, and 100 posterior draws, so any downstream reading carries the reference's own uncertainty | Bayesian models are used in methylation; no reference atlas published as a posterior was found | Hoffman & Gelman 2014 JMLR 15:1593; Lewis & Bridle 2002 |
| **signal-to-noise at a given depth (the observer's sensitivity at a given integration time)** | states how strongly a source stands above the noise for a given exposure, with the instrument noise and the sky's own variance in the denominator, so observers know what a given integration time can detect | scores every CpG for every cell type by the gap between that cell and all others, divided by the person-to-person and counting noise from the atlas's noise maps, at 10x and 30x sequencing depth; the brightest CpGs carry the identification, and they are the weights in stacking | the field selects markers by effect size (Loyfer et al. 2023, credited); dividing by noise separated into person and counting at a stated depth is the observer's form | Loyfer et al. 2023 Nature 613:355 (effect-size markers); Planck Collaboration 2020 A&A 641:A3 (noise maps) |

## Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Birth marks: each cell type's identifiers graded by how uniquely they name it** | this work, built on the field's cell-type-specific markers | for each of the 74 cell types, the CpGs that name it, each with its state on the law, its stability across persons, the likelihood ratio a single call carries, its brilliance at 10x and 30x and the nearest gene, graded against the cell's two nearest relatives so that a mark shared with a sibling type is not counted as proof. In a sample, the birth-mark test asks how many of a cell's marks were covered and how strongly they point to it | the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new | Loyfer et al. 2023 Nature 613:355 |

## Methods and data credited

Data: Loyfer N. et al. (2023) Nature 613:355 (GSE186458); the array atlas's 21 source studies are listed in its record. Methods borrowed from cosmic-microwave-background analysis, named as their field names them: **half-mission difference maps** (Planck Collaboration 2020, A&A 641:A3): each cell type's donors are split into two halves; the half-difference contains no biology and measures noise, and the sum against the difference gives donor-to-donor variability per CpG; **noise covariance** of person differences along the genome; **foreground masks** (sex chromosomes, allelic sites); a **foreground template** (plasma background); a **residual / unknown component** column; **signal stacking** with informativeness weights; **jackknife by detector** (the laboratory-split map); **end-to-end simulations** (synthetic plasma). Bayesian hierarchical fitting of the array atlas: Hoffman & Gelman (2014) NUTS; Lewis & Bridle (2002) CosmoMC practice. Array references compared: Salas L.A. et al. (2018) Genome Biol. 19:64 (FlowSorted.Blood.EPIC); Salas L.A. et al. (2022) Nat. Commun. 13:761 (FlowSorted.BloodExtended.EPIC); Moss J. et al. (2018) Nat. Commun. 9:5068; Zhu T. et al. (2022) Nat. Methods 19:296 (EpiSCORE pan-tissue atlas).

