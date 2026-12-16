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

<details><summary><b>Show: IAMCell beside current practice</b></summary>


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


</details>

## Contents

**Intake, meters and calibration** (1)

- [Calibrated uncertainty of each share](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20) — in use

**Deconvolution toolkit** (45)

- [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01) — in use
- [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04) — in use
- [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) — in use
- [Array composition (constrained internal linear combination)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33) — in use
- [The array's own calibration line (offset and gain before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45) — in use
- [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02) — in use
- [Small-share credible interval](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) — in use
- [Lineage-level fraction (cell types the reference cannot separate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) — in use
- [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) — in use
- [Deconvolution goodness of fit (residual, unexplained signal)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) — in use
- [Platform calibration line (offset and gain of methylation levels)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07) — in use
- [Sample identity / purity check (declared cell type vs measured)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09) — in use
- [Joint unknown component (reference-free extra column in cfDNA deconvolution)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10) — in use
- [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) — in use
- [Methylation-level deconvolution with physics-based reference channels](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13) — in use
- [Sibling-pair markers](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) — in use
- [Anomalous read detection, then tissue of origin (score first, identify after)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15) — in use
- [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16) — in use
- [Per-cell de novo methylation rate in a mixture (bare score per cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17) — in use
- [Sporadic de novo errors versus coordinated methylation blocks on one read](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18) — in use
- [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19) — in use
- [Cell-type consistency check (law fingerprint check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) — in use
- [Unknown cell type (reference-free deconvolution catch-all column)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) — in use
- [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22) — in use
- [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23) — in use
- [Nucleosome positioning sharpness by domain (fuzziness)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24) — in use
- [Fragmentomics versus methylation discordance per cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25) — in use
- [Mixture check (second lineage above its limit)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26) — in use
- [Dominant cell type and its share](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27) — in use
- [Unmethylated runs where every cell type is methylated (loss side of score first)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28) — in use
- [Each cell against the person's own other cells (organ-specific departure)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29) — in use
- [Shared offset of all cells of one sample (sample-level check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30) — in use
- [Identification preparation (masks, calibration line and read-half noise before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) — in use
- [Candidate confirmation by its own evidence (reliability by injection, second method)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) — in use
- [Marker confidence map (where the named cells cannot explain the sample)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33) — in use
- [Candidate witnesses (independent evidence for each called cell before its scores are reported)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34) — in use
- [Marker halves: the call on two disjoint halves of the identifying CpGs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) — in use
- [The Information Sphere's with-and-without test for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) — in use
- [The restore balance on a candidate cell's own molecules](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) — in use
- [Evidence families: the confirmation rule for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) — in use
- [Is each called cell needed? Its share at its own unmethylated runs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44) — in use
- [Identification side by side: every tool's finding for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) — in use
- [Every flagged place side by side, named with its genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) — in use
- [The nucleosome footprint as a witness of a called cell's presence](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) — in use
- [Fragment places: footprint blocks and size bins, named with their genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) — in use

**Methylation arrays** (1)

- [Foreign DNA template fit, arrays](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03) — in use

## Methods brought from cosmic-microwave-background analysis

<details><summary><b>Show: Methods brought from cosmic-microwave-background analysis</b></summary>


Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **constrained internal linear combination (cILC)** | combines maps at several frequencies so that one chosen component is kept whole and named others are removed exactly | a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly | new to DNA methylation (no prior use found in a literature search, 2026-12-11) | Remazeilles, Delabrouille & Cardoso 2011 MNRAS 410:2481 |
| **needlet internal linear combination (NILC)** | performs component separation separately at each scale and position, so each region of the sky gets its own best weights | array composition with weights chosen separately in each region of the array map | named for the needlet ILC; the chain's form is a constrained internal linear combination in site space with diagonal covariance (no needlet decomposition), run on every array sample and tested by the planted check W_NILC (each cell's fraction unbiased and inside its 2-sigma interval) | Delabrouille et al. 2009 A&A 493:835 |
| **stacking** | averages many faint sources at their known positions so that a signal too weak to see in any one becomes measurable | averages a cell type's faint signal over all its marker CpGs, each weighted by how strongly it names the cell, so a cell present at a small share becomes measurable. Aggregate profile plots exist in the field; weighted stacking as a detection statistic is the CMB form | aggregate profiles exist; weighted stacking for detection is the CMB form | e.g. Planck Collaboration 2016 A&A 594:A8 |
| **residual null tests and jackknife** | check that what a fit leaves behind is consistent with noise, and that results hold when the data are split by detector or season | check that what the cell-type fit leaves unexplained is consistent with noise, and that the atlas's results hold when it is split by laboratory | jackknife errors are standard statistics; null tests of a fit's residual are the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **blind component separation** | finds components present in many maps without a template for them | finds a cell-type component shared across many plasma samples that is not in the atlas | the field has reference-free deconvolution (RefFreeCellMix, MeDeCom, EDec); credited | Houseman et al. 2016 BMC Bioinformatics 17:259; Lutsik et al. 2017 Genome Biol. 18:55 |
| **cross-check of independent experiments** | compares two experiments that measured the same sky with different instruments | compares the cell shares read from methylation with those read from fragment sizes and nucleosome footprints of the same DNA | the field compares methods on the same samples; a per-cell discordance reading is the CMB form | e.g. WMAP and Planck comparisons |
| **end-to-end simulations** | simulate the whole experiment, sky and instrument, and run the full pipeline on the simulation to see what it recovers | build synthetic plasma from atlas molecules with known shares planted, and run the whole chain on it to see what it recovers | the field uses in silico mixtures; full end-to-end simulation of the instrument is the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** | samples the full posterior of parameters that are bounded or near a boundary, where the likelihood is curved (banana-shaped) and a plus-or-minus error bar is wrong | gives each small cell share (near zero, where a share cannot go negative) its credible interval from the full posterior, so a share of 0.3 % is reported with an honest lower limit instead of a symmetric bar that crosses zero | Bayesian deconvolvers exist (e.g. decemedip, 2025); the bounded near-zero interval read from the full posterior is the CosmoMC form | Lewis & Bridle 2002 Phys. Rev. D 66:103511 |
| **Fisher-matrix identifiability (Fisher forecasting)** | predicts which parameter combinations an experiment can and cannot separate, from the Fisher information matrix, before the data are read | finds which cell types the atlas cannot tell apart at a given depth (their directions in the Fisher matrix are weak) and reports them together as a lineage share instead of forcing a split | the field notes collinear references; the Fisher-forecast form is cosmology's | Tegmark, Taylor & Heavens 1997 ApJ 480:22 |


</details>

## Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Balanced-ratio null channel (symmetrical components)** | electrical power engineering; gravitational-wave interferometry | splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares | no use in DNA methylation found | Fortescue 1918 Trans. AIEE 37:1027; the LISA T (null) channel, Tinto, Estabrook & Armstrong 2002 Phys. Rev. D 65:082003 |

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

<details><summary><b>Instruments in this release</b></summary>

<details><summary>Intake, meters and calibration (1)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Calibrated uncertainty of each share | Makes each cell type's share, its error and its 90% interval in a Deconvolver read come from the same called-cell refit, by block resampling over CpG blocks and posterior draws, so the interval stated for a plasma cell share is calibrated to that share. | STATISTICS | in use |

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

<details><summary>Methylation arrays (1)</summary>

| Instrument | What it measures | Read against | Status |
|---|---|---|---|
| Foreign DNA template fit, arrays | - | - | in use |

</details>

</details>


## Methods and data credited

Reference-based deconvolution: Moss J. et al. (2018) Nat. Commun. 9:5068 (meth_atlas); Loyfer N. et al. (2023) Nature 613:355 (UXM, fragment-level); Caggiano C. et al. (2021) Nat. Commun. 12:2717 (CelFiE, unknown components). Bounded least squares: Lawson & Hanson (1974). False discovery rate: Benjamini & Hochberg (1995). Methods from cosmic-microwave-background analysis: **constrained internal linear combination** (Remazeilles, Delabrouille & Cardoso 2011, MNRAS 410:2481), the matched filter that keeps one component and nulls named others; **needlet internal linear combination** (Delabrouille et al. 2009, A&A 493:835) for array composition; **stacking**; **blind component separation** for the reference-free column; **Markov chain Monte Carlo** for bounded small shares (Lewis & Bridle 2002); **null tests**. Fragmentomics, named as published: DELFI (Cristiano S. et al. 2019, Nature 570:385), windowed protection score (Snyder M.W. et al. 2016, Cell 164:57), Griffin (Doebley A.-L. et al. 2022, Nat. Commun. 13:7475), NucleoATAC (Schep A.N. et al. 2015, Genome Res. 25:1757).

