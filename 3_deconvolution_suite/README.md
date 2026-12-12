# IAMCell Deconvolution Suite

**IAMCell Deconvolution Suite: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit**

*Record:* DOI reserved; the record is published when the release is complete.

Reference-based cell-type deconvolution, in the field's terms; component separation, in the physicist's: a mixed sample such as plasma cell-free DNA is split into the share of DNA from each cell type. One model runs on both platforms; only the reference builder differs (Atlas_IAMCell v3 for sequencing, IAM-Atlas v2.x for arrays).

**What makes it physically referenced.** Each cell type's reference levels at its methylated and unmethylated marker CpGs come from IAM's Law; only the layout (which CpGs each cell keeps) is measured. The fit therefore uses what each class of CpG should read under the law, not the average of a control set, and every share carries an uncertainty. **How shares are solved.** The fit is weighted non-negative least squares on every cell type (no share below zero, shares summing to 1); the cell types clearly present (Benjamini-Hochberg, q = 0.05, and at least twice their uncertainty) are then refitted alone, so absent types do not each take a small sliver from the present ones. Each share's 95 % interval comes from bootstrapping the whole procedure, the calling of present cells included. On 114 planted samples: every pure cell type recovered (lowest share 0.993), absent types' intervals contain zero in 100 % of cases, planted shares fall inside their intervals in 94.7 %.

**The toolkit.**
- **Composition**: the shares, by bounded least squares at the marker CpGs, each with its interval (block jackknife and the joint model; the larger is reported), and a dedicated interval for small shares near zero.
- **Detection**: which cell types are present, with false-discovery control across all 74 types; lineage-level shares where sibling types cannot be separated; sibling-pair markers.
- **Matched filter** for one cell type, nulling its siblings and the sample offset; **stacking** of marker evidence weighted by each marker's informativeness; **goodness of fit** with correlated residuals.
- **Unknown cell types**: a catch-all column on the law's states, and a reference-free component solved jointly across many samples.
- **Read-level origin**: each fragment's probability of coming from each cell type, and each cell type's pool of molecules for scoring.
- **Each cell on the law**: the maintenance error rate and the de novo writing rate of every detected cell, read inside the mixture against its own reference levels; each cell against the person's own other cells; the shift shared by all cells of a sample; the law fingerprint as a consistency check of the cell's identity.
- **Fragments**: the short-to-long size profile, the nucleosome footprint at open chromatin, the sharpness of nucleosome positioning, split by PMD and HMD, and their agreement with the methylation reading.
- **Platform calibration** between sequencing and arrays.

**What is new.** Existing deconvolvers (meth_atlas, UXM, CelFiE, CelFEER, cfNOMe, MetDecode, EpiDISH, methylCC, MethylResolver) separate a mixture against measured references and stop at the shares. This one uses a physically derived reference, and after identifying the cells it reads each one's maintenance and de novo writing on the law, which is what plasma-based detection of a single organ needs.

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at a coin flip); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |

*Current practice as described in:* Moss et al. 2018 (meth_atlas); Loyfer et al. 2023 (UXM).

> ### New to the field
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **Balanced-ratio null channel (symmetrical components)**: splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares.
> - **constrained internal linear combination (cILC)** *(from cosmic-microwave-background analysis)*: a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **stacking** *(from cosmic-microwave-background analysis)*: aggregate profiles exist; the difference: weighted stacking for detection is the CMB form.
> - **residual null tests and jackknife** *(from cosmic-microwave-background analysis)*: jackknife errors are standard statistics; the difference: null tests of a fit's residual are the CMB form.
> - **cross-check of independent experiments** *(from cosmic-microwave-background analysis)*: the field compares methods on the same samples; the difference: a per-cell discordance reading is the CMB form.
> - **end-to-end simulations** *(from cosmic-microwave-background analysis)*: the field uses in silico mixtures; the difference: full end-to-end simulation of the instrument is the CMB form.
> - **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** *(from cosmic-microwave-background analysis)*: Bayesian deconvolvers exist (e.g. decemedip, 2025); the difference: the bounded near-zero interval read from the full posterior is the CosmoMC form.
> - **Fisher-matrix identifiability (Fisher forecasting)** *(from cosmic-microwave-background analysis)*: the field notes collinear references; the difference: the Fisher-forecast form is cosmology's.

## Contents

**Intake, meters and calibration** (1)

- Calibrated uncertainty of each share — in use (development branch)

**Deconvolution toolkit** (28)

- Cell-type composition (deconvolution, cell-type proportions) — in use
- Cell-type detection call with false-discovery control (Benjamini-Hochberg q) — in use (development branch)
- Small-share credible interval — in use (development branch)
- Lineage-level fraction (cell types the reference cannot separate) — in use (development branch)
- Cell-type-specific matched filter (signal of one cell, nulling its close relatives) — in use (development branch)
- Deconvolution goodness of fit (residual, unexplained signal) — in use (development branch)
- Platform calibration line (offset and gain of methylation levels) — in use (development branch)
- Sample identity / purity check (declared cell type vs measured) — in use
- Joint unknown component (reference-free extra column in cfDNA deconvolution) — built
- Read-level cell-of-origin assignment (each cfDNA fragment's cell) — in use (development branch)
- Methylation-level deconvolution with physics-based reference channels — in use (development branch)
- Sibling-pair markers — in use (development branch)
- Anomalous read detection, then tissue of origin (score first, identify after) — in use (development branch)
- Per-cell maintenance methylation fidelity in a mixture (maintenance error rate) — in use (development branch)
- Per-cell de novo methylation rate in a mixture (bare score per cell) — in use (development branch)
- Sporadic de novo errors versus coordinated methylation blocks on one read — in use (development branch)
- Stacked per-cell signal across marker CpGs (brilliance-weighted z) — in use (development branch)
- Cell-type consistency check (law fingerprint check) — in use (development branch)
- Unknown cell type (reference-free deconvolution catch-all column) — in use (development branch)
- cfDNA fragment size profile (fragmentomics, DELFI short/long ratio) — in use (development branch)
- Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style) — in use (development branch)
- Nucleosome positioning sharpness by domain (fuzziness) — in use (development branch)
- Fragmentomics versus methylation discordance per cell — in use (development branch)
- Mixture check (second lineage above its limit) — in use (development branch)
- Dominant cell type and its share — in use
- Unmethylated runs where every cell type is methylated (loss side of score first) — in use (development branch)
- Each cell against the person's own other cells (organ-specific departure) — in use (development branch)
- Shared offset of all cells of one sample (sample-level check) — in use (development branch)

**Methylation arrays** (4)

- Cell-type composition from arrays — in use
- Array composition (needlet internal linear combination) — in preparation
- Trace blood-cell candidates (small shares with their significance), arrays — development
- Foreign DNA template fit, arrays — in use (development branch)

## Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **constrained internal linear combination (cILC)** | combines maps at several frequencies so that one chosen component is kept whole and named others are removed exactly | a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Remazeilles, Delabrouille & Cardoso 2011 MNRAS 410:2481 |
| **needlet internal linear combination (NILC)** | performs component separation separately at each scale and position, so each region of the sky gets its own best weights | array composition with weights chosen separately in each region of the array map | named as a needlet ILC, but the code (development flag only, not commissioned) is a constrained ILC in site space with diagonal covariance and no needlet decomposition (code read 2026-12-11); claimed only once built and tested | Delabrouille et al. 2009 A&A 493:835 |
| **stacking** | averages many faint sources at their known positions so that a signal too weak to see in any one becomes measurable | averages a cell type's faint signal over all its marker CpGs, each weighted by how strongly it names the cell, so a cell present at a small share becomes measurable. Aggregate profile plots exist in the field; weighted stacking as a detection statistic is the CMB form | aggregate profiles exist; weighted stacking for detection is the CMB form | e.g. Planck Collaboration 2016 A&A 594:A8 |
| **residual null tests and jackknife** | check that what a fit leaves behind is consistent with noise, and that results hold when the data are split by detector or season | check that what the cell-type fit leaves unexplained is consistent with noise, and that the atlas's results hold when it is split by laboratory | jackknife errors are standard statistics; null tests of a fit's residual are the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **blind component separation** | finds components present in many maps without a template for them | finds a cell-type component shared across many plasma samples that is not in the atlas | the field has reference-free deconvolution (RefFreeCellMix, MeDeCom, EDec); credited | Houseman et al. 2016 BMC Bioinformatics 17:259; Lutsik et al. 2017 Genome Biol. 18:55 |
| **cross-check of independent experiments** | compares two experiments that measured the same sky with different instruments | compares the cell shares read from methylation with those read from fragment sizes and nucleosome footprints of the same DNA | the field compares methods on the same samples; a per-cell discordance reading is the CMB form | e.g. WMAP and Planck comparisons |
| **end-to-end simulations** | simulate the whole experiment, sky and instrument, and run the full pipeline on the simulation to see what it recovers | build synthetic plasma from atlas molecules with known shares planted, and run the whole chain on it to see what it recovers | the field uses in silico mixtures; full end-to-end simulation of the instrument is the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** | samples the full posterior of parameters that are bounded or near a boundary, where the likelihood is curved (banana-shaped) and a plus-or-minus error bar is wrong | gives each small cell share (near zero, where a share cannot go negative) its credible interval from the full posterior, so a share of 0.3 % is reported with an honest lower limit instead of a symmetric bar that crosses zero | Bayesian deconvolvers exist (e.g. decemedip, 2025); the bounded near-zero interval read from the full posterior is the CosmoMC form | Lewis & Bridle 2002 Phys. Rev. D 66:103511 |
| **Fisher-matrix identifiability (Fisher forecasting)** | predicts which parameter combinations an experiment can and cannot separate, from the Fisher information matrix, before the data are read | finds which cell types the atlas cannot tell apart at a given depth (their directions in the Fisher matrix are weak) and reports them together as a lineage share instead of forcing a split | the field notes collinear references; the Fisher-forecast form is cosmology's | Tegmark, Taylor & Heavens 1997 ApJ 480:22 |

## Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Balanced-ratio null channel (symmetrical components)** | electrical power engineering; gravitational-wave interferometry | splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares | no use in DNA methylation found | Fortescue 1918 Trans. AIEE 37:1027; the LISA T (null) channel, Tinto, Estabrook & Armstrong 2002 Phys. Rev. D 65:082003 |

## Methods and data credited

Reference-based deconvolution: Moss J. et al. (2018) Nat. Commun. 9:5068 (meth_atlas); Loyfer N. et al. (2023) Nature 613:355 (UXM, fragment-level); Caggiano C. et al. (2021) Nat. Commun. 12:2717 (CelFiE, unknown components). Bounded least squares: Lawson & Hanson (1974). False discovery rate: Benjamini & Hochberg (1995). Methods from cosmic-microwave-background analysis: **constrained internal linear combination** (Remazeilles, Delabrouille & Cardoso 2011, MNRAS 410:2481), the matched filter that keeps one component and nulls named others; **needlet internal linear combination** (Delabrouille et al. 2009, A&A 493:835) for array composition; **stacking**; **blind component separation** for the reference-free column; **Markov chain Monte Carlo** for bounded small shares (Lewis & Bridle 2002); **null tests**. Fragmentomics, named as published: DELFI (Cristiano S. et al. 2019, Nature 570:385), windowed protection score (Snyder M.W. et al. 2016, Cell 164:57), Griffin (Doebley A.-L. et al. 2022, Nat. Commun. 13:7475), NucleoATAC (Schep A.N. et al. 2015, Genome Res. 25:1757).

