[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)



<a id="part-a"></a>
# A. Annexes

<a id="sec-inputs-detail"></a>
## A.1 Every input, option and route in detail

The full reference behind the summary in Part 4: every option of the one button, what it takes, what the instrument does with it and what it cannot give; how each specimen word is routed; and the routes by which data reach the instrument.

### Sample data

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

### About the sample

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

### An earlier sample of the same person

| Option | What it is |
|---|---|
| `--prior-betas` | the values of an earlier array of the same person (as written by --save-betas), given with --prior-bundle, for the difference map |
| `--prior-bundle` | the bundle of that earlier sample; the difference is refused unless both carry the same identifier hash, array type and pipeline |
| `--prior-pat` | a molecule file of an earlier sample of the same person or specimen, for the genome globe's comparison |
| `--prior-geo-pat` | the same as --prior-pat, fetched from GEO |
| `--prior-name` | what the earlier file is, as the globe names it |

### Outputs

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

### Run controls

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

### Measurements by role (readings that need a measurement no sequencing file carries)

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

### Builders (tools; no sample is read)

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

### Specimen routes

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

### Routes into the one button

| Route | Takes | Where | What it does | Machine | Note |
|---|---|---|---|---|---|
| split_align | FASTQ in SRA (by run accession) | .github/workflows/split_align.yml with Biological_Physics/MethylPhys/doors/data/DEV_ERASE_01/erase_gh.sh | reads fetched in blocks from SRA (fastq-dump), aligned by bwa-meth to hg19 + lambda + pUC19 on up to 20 GitHub machines (the index streamed from the release hg19-bwameth-index-v1 and checked against its SHA256SUMS), duplicates marked, molecules written as .pat per chunk and merged (merge_pats.py), then read once by the one button | GitHub, up to 20 machines; a 30-60 GB run in a few hours | takes SRA run accessions; the one button then reads the merged molecule file |
| cov_read | published per-CpG tables (Bismark .cov, CpG tables) | .github/workflows/cov_read.yml with a committed job script | the hg19 CpG dictionary taken once from the index release (checksum verified), each table written onto the chain's CpG numbering and read by the one button, one sample per job | GitHub | now also the one button's own --coverage option |
| geo_pat | GEO molecule files | .github/workflows/geo_pat.yml; the one button's --geo-pat | the .pat file fetched from GEO by accession and read as --pat | GitHub (the researcher's own fork) or the researcher's own machine | - |
| my_samples | IDAT pairs in a repository folder | .github/workflows/my_samples.yml | each IDAT pair in the folder read by the one button | GitHub | to update: it still offers same-run control references (the retired tare) and names older specimen words |
| own_machine | any input, whole genome | the researcher's own machine or their own cloud account | Atlas_IAMCell v3 downloaded from Zenodo and checked by atlas/tools/fetch_atlas_v3.py (one command), then the one button | about 25 GB of disk for the sequencing atlas, 16-32 GB of memory | arrays need only IAM-Atlas v2.1, which is in the repository |



[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="stages"></a>

## A.2 Stages of identification and measurement, beside Planck and the CMB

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
| 0 | Reference level at every CpG, for every cell type | the Planck Sky Model: a physical model of each component | Why here: every reading needs a reference level fixed before any sample is seen. Why invented: Planck built a physical sky model so components could be separated by physics, not fitted from the data being tested. | IAM's derived law: each level from one ATP's free energy at 310 K and the cell's own layout; the layout is measured | [AT03](HB_3_the_reference_the_atlas_and_everything_t.md#row-at03), [AT01](HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) |
| 0 | Noise maps: donor halves and read halves, and the person-to-person variance | half-mission and half-ring noise maps | Why here: errors must reflect real person-to-person and read noise. Why invented: data splits give the noise directly from the data, without trusting a model of the instrument. | measured on the atlas's libraries; their difference is the person term | [AT05](HB_3_the_reference_the_atlas_and_everything_t.md#row-at05), [AT06](HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [AT07](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) |
| 0 | Covariance along the genome | the noise covariance matrix | Why here: neighboring CpGs depart together, so independent-site errors are too small. Why invented: correlated noise inflates false detections unless its covariance is in the error budget. | measured | [AT08](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 0 | Brilliance and birthmarks (each cell's identifying CpGs and their weight) | the source templates and beam | Why here: each cell needs identifying CpGs whose weight is known. Why invented: a source's expected shape (template, beam) is what a matched filter looks for. | measured | [AT09](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09), [AT10](HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) |
| 0 | Masks (sex chromosomes, chrM, allelic sites) | the Galactic and point-source masks | Why here: sites where a one-half level does not mean the law's coin flip would bias calibration. Why invented: the Galactic plane is too bright to calibrate on and is masked first. | genome annotation | [AT16](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) |
| 0 | Domains, unmethylated regions (UMRs), DNA methylation valleys and unique runs | regions of the sky map | Why here: domains and runs are where cells differ in how they keep their record. Why invented: the sky is read in regions with different physics. | the domain boundary is IAM's derived law (1/e); the runs are measured layout | [AT11](HB_3_the_reference_the_atlas_and_everything_t.md#row-at11), [AT12](HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 0 | The Globe's pixels (one address per region, the same for every sample) | HEALPix pixelization | Why here: every sample is mapped onto the same addresses, so places can be compared. Why invented: HEALPix gives equal-area pixels so every part of the sky is treated alike. | geometry | [T02](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02) |
| 0 | Simulation set and known-answer runs: planted samples drawn from the atlas and the law, read end to end to measure the pipeline's bias and coverage | the FFP10 end-to-end simulations (they validate the pipeline and calibrate its errors; they are not run on each map) | Why here: the pipeline's bias and coverage are measured on samples with known answers. Why invented: FFP10 validated Planck's pipeline end to end before the real data were trusted. | IAM's derived law plus measured layout | [AT21](HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) |
| 1 | Masks applied to the identifying CpGs, before calibration | the Galactic plane masked before calibration on the dipole | Why here: masks must act before the calibration that would be biased by them. Why invented: Planck masked the Galactic plane before calibrating on the dipole. | genome annotation | [AT16](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16), [B31](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Platform calibration line (the null channel): level read = a + b x the law's level, on CpGs every cell holds alike | gain from the orbital dipole, whose size is known from physics | Why here: the laboratory's offset and gain, and the plasma background, are read on a signal the law fixes, before any cell is named. Why invented: the orbital dipole, known from the spacecraft's velocity, gives a calibration independent of the sky. | IAM's derived law gives the expected levels on those CpGs; a and b are measured in the sample itself | [B07](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT24](HB_3_the_reference_the_atlas_and_everything_t.md#row-at24), [B31](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Calibration certificate: offset, gain, unmethylated admixture and the held-call loss ratio, each with its error | the calibration uncertainty budget | Why here: every later error carries the calibration's uncertainty. Why invented: a calibration is only usable with its uncertainty budget. | measured | [B07](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT04](HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) |
| 3 | The sample's own noise from its two read halves, with a null test | half-ring difference maps and null tests | Why here: the sample's own noise weights every marker, and the null test checks the noise model. Why invented: half-ring differences measure noise directly and expose anything that is not noise. | statistics (counting) | [AT06](HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [B31](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 3 | Person-to-person spread in each CpG's weight | the noise model's sky-signal term | Why here: markers that vary between people must weigh less. Why invented: the sky signal itself is a noise term for a component it is not. | measured | [AT05](HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) |
| 3 | Covariance along the genome in every interval (block bootstrap) | noise covariance in the error budget | Why here: intervals must carry the correlation along the genome. Why invented: correlated noise must be in every error bar. | statistics | [AT08](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 4 | Each cell detected by its own stacked evidence, independent of its share | matched filtering (Mexican-hat wavelet) for compact sources | Why here: a cell must be seen by its own evidence, not only by its share. Why invented: matched filtering finds compact sources by their expected shape. | statistics, on levels the law fixes | [B19](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](HB_3_the_reference_the_atlas_and_everything_t.md#row-at27), [B32](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 4 | Look-elsewhere control over all 74 cell types | false-detection control in the source catalogs | Why here: testing 74 cell types invites false detections by chance. Why invented: false-detection control keeps a catalog's reliability known. | statistics | [B02](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02), [T20](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20) |
| 4 | Reliability by injection: the fitted mixture redrawn at the sample's own read depth | Monte Carlo quality assessment by injecting sources | Why here: how often a cell at this share and depth would be found. Why invented: injecting sources into the real maps measures completeness and reliability. | statistics, on the law's model of this sample | [B32](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | The Deconvolver on the law's levels, with an unknown-cell column | Commander: components with physical spectra | Why here: shares are separated on the law's levels with an unknown-cell column for unmodeled writing. Why invented: Commander separates components with physical models. | IAM's derived law levels; the fit is statistics | [B13](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13), [B01](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01), [B10](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10), [B21](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) |
| 5 | A second method beside it (unconstrained inverse-variance solution) | NILC beside Commander | Why here: a second method with different assumptions shows the answer does not hinge on one method. Why invented: NILC needs no model of the other components. | statistics | [B32](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | Confidence map: CpGs the named cells cannot explain | Commander's chi-square confidence mask | Why here: markers the named cells cannot explain are where an unnamed writer shows. Why invented: the chi-square mask removes pixels where the model breaks down. | statistics | [B33](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33), [B06](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) |
| 5 | The Globe's departure map in the fitted shares | the residual map | Why here: regions departing from the law in the fitted shares. Why invented: the residual map shows what the model leaves. | IAM's derived law (the expected point per region) | [G05](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05), [G01](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01) |
| 6 | Faint shares read with the bounded posterior: detected, or an upper limit | CosmoMC's bounded intervals (the banana) | Why here: faint shares near zero need a detection or an honest upper limit. Why invented: bounded posteriors respect a physical wall. | statistics | [B03](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) |
| 6 | Cells the data cannot separate, reported together | degenerate components and Fisher directions | Why here: lineage relatives may be inseparable on the markers. Why invented: Fisher analysis reports what the data can separate. | statistics | [B04](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) |
| 6 | Witness: birthmarks stacked with brilliance weights | stacking | Why here: an independent witness from CpGs the call did not use. Why invented: stacking detects sources too faint to see singly. | statistics with measured weights | [B19](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) |
| 6 | Witness: the cell's matched filter (constrained ILC) | constrained ILC | Why here: a same-marker check with a different method. Why invented: constrained ILC recovers one component and nulls others. | statistics | [B05](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) |
| 6 | Witness: the cell's own unique runs and valleys | the source's own pixels | Why here: a present cell must show at its own unique runs and valleys. Why invented: a source must appear in its own pixels. | IAM's derived law levels | [B28](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28), [AT12](HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 6 | Witness: molecules read by origin | none | Why here: molecules carry which marks sit together, which levels lose. Why invented: no counterpart; this is information a map does not carry. | IAM's derived law levels per molecule | [B12](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) |
| 6 | Witness: the law's numbers name the cell type (law fingerprint) | none | Why here: the cell's rates on the law name its type by how it runs, not where. Why invented: no counterpart. | IAM's derived law | [AT26](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26), [B20](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) |
| 6 | Witness: each molecule assigned over the present cells, and fragments on aligned read inputs | a second frequency band | Why here: fragments are a separate physical channel. Why invented: a second frequency band sees a source through different physics. | measured fragment physics | [B12](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12), [AT28](HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) |
| 6 | Witness: sibling markers that separate it from a cell of its own lineage | none | Why here: lineage relatives are separated at the markers that tell them apart. Why invented: no counterpart. | statistics, on the atlas's measured levels | [B14](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) |
| 6 | Witness: the call on two disjoint halves of the identifying CpGs (evidence family 2) | half-mission and half-ring maps; jackknife null tests | Why here: a cell's presence must be carried by both halves of its markers, not by chance in a few. Why invented: data split in time give independent noise, so a real signal shows in both halves. | statistics, on the law's levels | [B35](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) |
| 6 | Witness: the Information Sphere's angle with and without the cell, outside the call's markers (family 3) | the change in chi-square when a component is removed from the sky model | Why here: a genome-wide test on a different metric, from data the call never read. Why invented: a component is kept only when the data demand it, not because an extra parameter improves the fit. | IAM's derived law (expected state) with statistics (jackknife) | [B36](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) |
| 6 | Witness: the restore balance on the cell's own molecules (family 3) | a source confirmed by its physical signature (the thermal SZ spectral shape) | Why here: reads how the record is kept, not where its marks sit. Why invented: a signature only the source's physics produces tells it from noise. | IAM's derived law | [B37](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) |
| 6 | The evidence-family rule: family 1 must hold, and family 2 or 3 must back the cell | catalog validation and reliability classes | Why here: same-marker tools agree even on false cells; only independent evidence confirms. Why invented: a catalog is useful only when each entry's reliability is known. | statistics (decision rule) | [B38](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) |
| 6 | Every tool's finding for each candidate cell, side by side, grouped by family | the comparison of Commander, NILC, SEVEM and SMICA | Why here: shows the researcher which tools agree and whether the agreement is independent. Why invented: agreement across methods with different assumptions is the test of robustness. | statistics (comparison) | [B39](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) |
| 6 | Arrays: the same order and family rule with the witnesses an array can give (masks, call, marker halves, birthmarks at probes, the Sphere on probes) | the same pipeline run on a different instrument (LFI beside HFI) | Why here: array results must rest on confirmed cells like sequencing results. Why invented: running one validated pipeline on each instrument makes their results comparable and states each instrument's limits. | statistics, on the atlas's measured levels | [B41](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) |
| 6 | Witness: the nucleosome footprint at the cell's own unmethylated runs (family 3; BAM inputs) | calibration on the brightest source and confirmation at an independent band | Why here: confirms or refutes each called cell from nuclease protection, with no methylation involved. Why invented: a detection confirmed in a band with different physics cannot share the first band's noise or systematics. | statistics, on measured runs | [B42](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) |
| 7 | Each confirmed cell scored on IAM's Law, through the same masks, calibration and noise | photometry through one common mask and noise model | Why here: each confirmed cell is scored through the same masks, calibration and noise. Why invented: photometry through one common mask and noise model keeps fluxes comparable. | IAM's derived law sets the reference point, floor and ceiling; statistics sets only the error bars | [B16](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16), [B17](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17), [F03](HB_4_5_the_information_sphere_law_sphere.md#row-f03) |
| 7 | The whole sample as a summary line | the full-sky power spectrum | Why here: one line for the whole sample, never the answer. Why invented: the power spectrum summarizes the whole sky. | IAM's derived law | [F07](HB_4_5_the_information_sphere_law_sphere.md#row-f07) |
| 7 | Every flagged place side by side, named with its genes | multi-frequency cross-identification of sources by position | Why here: most readings are also locators; places flagged by several readings, named with their genes, are leads to where an unnamed writer is. Why invented: independent detections at one position, matched to a known catalog, identify what is there. | IAM's derived law (each flag) with statistics | [B40](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) |
| 7 | Fragment places: footprint blocks and size bins in the table of flagged places | independent observables mapped and cross-matched by position | Why here: the fragment channel gets the same gene-named places as the other readings. Why invented: places flagged by independent physics are the strongest leads. | statistics, on measured runs | [B43](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) |

"IAM's derived law" means the value comes from physics (one ATP's free energy at the cell's temperature), not from samples. "Measured" means read once on the atlas's purified cells. "Statistics" means noise, uncertainty and decision rules around those values.



[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="new"></a>
## A.3 New to the field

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



[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="releases"></a>
## A.4 The four releases

The work is released as four linked records, each with its own DOI, and the IAMCell repository has one folder for each. Every row of this database belongs to exactly one of them; the build refuses a row that does not.


<a id="rel-atlas"></a>
### Release 1. IAMCell Atlases

**IAMCell Atlases: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays**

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

**In this database (40 rows):** [K17](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17), [AT01](HB_3_the_reference_the_atlas_and_everything_t.md#row-at01), [AT02](HB_3_the_reference_the_atlas_and_everything_t.md#row-at02), [AT03](HB_3_the_reference_the_atlas_and_everything_t.md#row-at03), [AT04](HB_3_the_reference_the_atlas_and_everything_t.md#row-at04), [AT05](HB_3_the_reference_the_atlas_and_everything_t.md#row-at05), [AT06](HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [AT07](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07), [AT08](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08), [AT09](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09), [AT10](HB_3_the_reference_the_atlas_and_everything_t.md#row-at10), [AT11](HB_3_the_reference_the_atlas_and_everything_t.md#row-at11), [AT12](HB_3_the_reference_the_atlas_and_everything_t.md#row-at12), [AT13](HB_3_the_reference_the_atlas_and_everything_t.md#row-at13), [AT14](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14), [AT15](HB_3_the_reference_the_atlas_and_everything_t.md#row-at15), [AT16](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16), [AT29](HB_3_the_reference_the_atlas_and_everything_t.md#row-at29), [AT17](HB_3_the_reference_the_atlas_and_everything_t.md#row-at17), [AT19](HB_3_the_reference_the_atlas_and_everything_t.md#row-at19), [AT20](HB_3_the_reference_the_atlas_and_everything_t.md#row-at20), [AT21](HB_3_the_reference_the_atlas_and_everything_t.md#row-at21), [AT23](HB_3_the_reference_the_atlas_and_everything_t.md#row-at23), [AT24](HB_3_the_reference_the_atlas_and_everything_t.md#row-at24), [AT25](HB_3_the_reference_the_atlas_and_everything_t.md#row-at25), [AT26](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26), [AT27](HB_3_the_reference_the_atlas_and_everything_t.md#row-at27), [AT28](HB_3_the_reference_the_atlas_and_everything_t.md#row-at28), [T01](HB_3_the_reference_the_atlas_and_everything_t.md#row-t01), [AV01](HB_3_the_reference_the_atlas_and_everything_t.md#row-av01), [AV02](HB_3_the_reference_the_atlas_and_everything_t.md#row-av02), [AV03](HB_3_the_reference_the_atlas_and_everything_t.md#row-av03), [AV04](HB_3_the_reference_the_atlas_and_everything_t.md#row-av04), [AV05](HB_3_the_reference_the_atlas_and_everything_t.md#row-av05), [AV06](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06), [AV07](HB_3_the_reference_the_atlas_and_everything_t.md#row-av07), [AV08](HB_3_the_reference_the_atlas_and_everything_t.md#row-av08), [AV09](HB_3_the_reference_the_atlas_and_everything_t.md#row-av09), [AV10](HB_3_the_reference_the_atlas_and_everything_t.md#row-av10), [R05](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Methods and data credited.** Data: Loyfer N. et al. (2023) Nature 613:355 (GSE186458); the array atlas's 21 source studies are listed in its record. Methods borrowed from cosmic-microwave-background analysis, named as their field names them: **half-mission difference maps** (Planck Collaboration 2020, A&A 641:A3): each cell type's donors are split into two halves; the half-difference contains no biology and measures noise, and the sum against the difference gives donor-to-donor variability per CpG; **noise covariance** of person differences along the genome; **foreground masks** (sex chromosomes, allelic sites); a **foreground template** (plasma background); a **residual / unknown component** column; **signal stacking** with informativeness weights; **jackknife by detector** (the laboratory-split map); **end-to-end simulations** (synthetic plasma). Bayesian hierarchical fitting of the array atlas: Hoffman & Gelman (2014) NUTS; Lewis & Bridle (2002) CosmoMC practice. Array references compared: Salas L.A. et al. (2018) Genome Biol. 19:64 (FlowSorted.Blood.EPIC); Salas L.A. et al. (2022) Nat. Commun. 13:761 (FlowSorted.BloodExtended.EPIC); Moss J. et al. (2018) Nat. Commun. 9:5068; Zhu T. et al. (2022) Nat. Methods 19:296 (EpiSCORE pan-tissue atlas).

*Repository folder:* `1_atlases/`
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

#### Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **half-mission difference maps and split-half null tests** | split the data into two halves; their difference contains no sky, only noise, so the noise is measured from the data themselves | each cell type's donors (and each library's reads) are split into two halves: the half-difference contains no biology and measures counting noise per CpG, and the rest is donor-to-donor variability. The field has split-sample reproducibility checks; separating counting noise from person-to-person variability at every CpG in a reference atlas is the CMB form | the field has split-sample reproducibility; the per-CpG noise maps are the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **noise covariance** | describes how the noise of neighboring pixels is correlated, so that a fit does not treat correlated pixels as independent | describes how person-to-person differences are correlated between neighboring genomic windows, so that a reading does not count one correlated block as many independent sites | new to DNA methylation (no prior use found in a literature search) | Planck Collaboration 2020 A&A 641:A3 |
| **foreground masks and templates** | remove the parts of the sky dominated by our own galaxy and model the remaining foreground with a template | mask the sex chromosomes and allele-linked CpGs so that a half-methylated allele is never read as the law's coin flip, and model the plasma background with a template | masking sex chromosomes and SNP-affected probes is standard practice; the template treatment of the plasma background is the CMB form | Planck Collaboration 2020 A&A 641:A4 |
| **a reference published as a full posterior (CosmoMC / NUTS practice)** | cosmological parameters are released as posterior chains, not only best values, so anyone can propagate the uncertainty | the array atlas is released as a full posterior: the mean, interval and donor spread of every cell type at every site, and 100 posterior draws, so any downstream reading carries the reference's own uncertainty | Bayesian models are used in methylation; no reference atlas published as a posterior was found | Hoffman & Gelman 2014 JMLR 15:1593; Lewis & Bridle 2002 |
| **signal-to-noise at a given depth (the observer's sensitivity at a given integration time)** | states how strongly a source stands above the noise for a given exposure, with the instrument noise and the sky's own variance in the denominator, so observers know what a given integration time can detect | scores every CpG for every cell type by the gap between that cell and all others, divided by the person-to-person and counting noise from the atlas's noise maps, at 10x and 30x sequencing depth; the brightest CpGs carry the identification, and they are the weights in stacking | the field selects markers by effect size (Loyfer et al. 2023, credited); dividing by noise separated into person and counting at a stated depth is the observer's form | Loyfer et al. 2023 Nature 613:355 (effect-size markers); Planck Collaboration 2020 A&A 641:A3 (noise maps) |

#### Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Birth marks: each cell type's identifiers graded by how uniquely they name it** | this work, built on the field's cell-type-specific markers | for each of the 74 cell types, the CpGs that name it, each with its state on the law, its stability across persons, the likelihood ratio a single call carries, its brilliance at 10x and 30x and the nearest gene, graded against the cell's two nearest relatives so that a mark shared with a sibling type is not counted as proof. In a sample, the birth-mark test asks how many of a cell's marks were covered and how strongly they point to it | the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new | Loyfer et al. 2023 Nature 613:355 |


<a id="rel-scale"></a>
### Release 2. IAMCell Reference Scale

**IAMCell Reference Scale: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature**

**The equations of state of the methylome.** DNA methylation is not a static record. It is a continuously paid operation, governed by the laws of thermodynamics and by a candidate law of physics, IAM's Law: every mark the cell keeps is restored against loss at the cell's own temperature, paid for in ATP, and the price of keeping it is set in bits and k_BT. From the free energy of one ATP and that temperature, the law gives the equations of state of this paid record: the level a maintained site must hold, the energy that holds it, where loose domains begin, how strongly unmethylated sites are kept clear, and the floor and ceiling between which a cell's record can run. These equations are the basis of a physical metrology of the methylome. Every equation is given with its full derivation, for anyone to review.

A small software package that anyone can use on its own: the scale's fixed points and the law's equations, with the checks that recompute them. In metrology terms it is a **gauge**: a lower bound, a reference point and an upper bound computed from defining constants (k_B, N_A), the cell's temperature (310.15 K) and the free energy of one ATP hydrolysis (a measured input, stated with its in-cell band). Nothing in it is fitted to biology.

**What it computes.** Every irreversible write of a methyl record costs at least k_BT ln 2 per bit (Landauer); IAM's Law names where it is paid, on chromatin at the cell's temperature. From one ATP coin, M = ΔG_ATP/(N_A k_B T) = 20.94 thermal kicks, the package derives:
- the **lower bound** 1/(1 + e^M), the least error one coin can buy;
- the **reference steady-state maintenance error** ε = 0.04454 per methylated CpG: maintenance read as a continuously paid restore cycle (two coins per methyl transfer, one SAM), about 21.45 restores for each loss. This is the thermodynamics of computation applied to a living record: a kept bit is paid for, irreversibly, at the cell's own temperature, and the steady-state maintenance error is the price of keeping it, in bits and k_BT;
- the **energy that holds** a methylated CpG, 3.066 k_BT, and the share of each coin it keeps, φ = 0.1464 (measured 0.147); a paid pump keeps at most a third of what it pays;
- the **writer's selection** at unmethylated CpGs, 1/(1 + D), with ln D from M;
- the **domain law**: how the steady-state maintenance error grows with chromatin looseness, with the PMD boundary at l* = 1/e;
- the **upper bound**: every identity CpG at a coin flip, the full surface;
- the **operating range** around the reference point, from the sample's metering error and the measured person-to-person width (k = 2, GUM), with the person's derived share of that width, 1/6, for comparisons within one person.

**Contents.** The law module (inputs, derived constants and law functions, generated from one record and fingerprinted), the equations script that evaluates every equation and checks it against the derivation, the derivation itself, and the per-unit system for expressing any reading on the scale. The few quantities that are measured by their role (each laboratory's calibration term, the person-to-person width) are stated as such, with why the law cannot give them.

**What is new.** Methylation studies compare samples with controls, so the answer moves with the choice of controls and there is no zero and no scale. This package supplies the scale: one sample, one reading, its distance from the reference point and from the bounds, with its uncertainty.

**In this database (2 rows, plus the 49 pieces of IAM's Law in [section 1](../IAMCELL_INSTRUMENT_HANDBOOK.md#law)):** [T23](HB_5_validation.md#row-t23), [H10](HB_5_validation.md#row-h10).

**Methods and data credited.** Landauer R. (1961) IBM J. Res. Dev. 5:183; the free energy of ATP hydrolysis in cells (measured band 53.5-61.7 kJ/mol; sources in the record); JCGM 100:2008 (GUM) for the uncertainty and the k = 2 ranges; the SI defining constants (2019).

*Repository folder:* `2_reference_scale/`
> ### New to the field
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **A reference scale for DNA methylation derived from physics**: three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at a coin flip).
> - **Restore balance and its two fixed points (one third and two thirds)**: every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at a coin flip, one restore per loss.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **One calibration term per laboratory, measured once by role**: the field removes batch effects against control samples (e.g. ComBat); the difference: a single named calibration term against a physics reference is new in form.

#### Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **A reference scale for DNA methylation derived from physics** | this work (IAM's Law) | three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at a coin flip). A reading is a position between fixed marks, traceable to the SI's defining constants and stated with its uncertainty | every reading in the field is placed against reference or control samples; no physically derived scale with fixed points was found | derivation (long form) |
| **One calibration term per laboratory, measured once by role** | metrology (calibration of an instrument to a reference standard) | each laboratory's readings are placed on the law's scale by one fixed, measured term, the same for every cell type it measures (atlas laboratory 0.911), instead of a batch correction against control samples | the field removes batch effects against control samples (e.g. ComBat); a single named calibration term against a physics reference is new in form | JCGM 200:2012 (VIM), calibration |
| **Restore balance and its two fixed points (one third and two thirds)** | this work (the double helix: a CpG pair holds no, one or two methyl tags) | every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at a coin flip, one restore per loss. The same balance sets how strongly chromatin looseness lowers the hold, and the person's share 1/6 = 1/2 x 1/3 follows from it | new: derived here | derivation (long form 1e) |


<a id="rel-deconv"></a>
### Release 3. IAMCell Deconvolution Suite

**IAMCell Deconvolution Suite: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit**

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

**In this database (47 rows):** [K20](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20), [B01](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01), [R04](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04), [B41](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41), [T33](HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33), [B45](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45), [B02](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02), [B03](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03), [B04](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04), [B05](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05), [B06](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06), [B07](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [B09](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09), [B10](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10), [B12](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12), [B13](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13), [B14](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14), [B15](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15), [B16](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16), [B17](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17), [B18](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18), [B19](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [B20](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20), [B21](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21), [B22](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22), [B23](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23), [B24](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24), [B25](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25), [B26](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26), [B27](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27), [B28](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28), [B29](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29), [B30](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30), [B31](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31), [B32](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32), [B33](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33), [B34](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34), [B35](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35), [B36](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36), [B37](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37), [B38](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38), [B44](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44), [B39](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39), [B40](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40), [B42](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42), [B43](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43), [J03](HB_4_7_the_array_route_450k_and_epic.md#row-j03).

**Methods and data credited.** Reference-based deconvolution: Moss J. et al. (2018) Nat. Commun. 9:5068 (meth_atlas); Loyfer N. et al. (2023) Nature 613:355 (UXM, fragment-level); Caggiano C. et al. (2021) Nat. Commun. 12:2717 (CelFiE, unknown components). Bounded least squares: Lawson & Hanson (1974). False discovery rate: Benjamini & Hochberg (1995). Methods from cosmic-microwave-background analysis: **constrained internal linear combination** (Remazeilles, Delabrouille & Cardoso 2011, MNRAS 410:2481), the matched filter that keeps one component and nulls named others; **needlet internal linear combination** (Delabrouille et al. 2009, A&A 493:835) for array composition; **stacking**; **blind component separation** for the reference-free column; **Markov chain Monte Carlo** for bounded small shares (Lewis & Bridle 2002); **null tests**. Fragmentomics, named as published: DELFI (Cristiano S. et al. 2019, Nature 570:385), windowed protection score (Snyder M.W. et al. 2016, Cell 164:57), Griffin (Doebley A.-L. et al. 2022, Nat. Commun. 13:7475), NucleoATAC (Schep A.N. et al. 2015, Genome Res. 25:1757).

*Repository folder:* `3_deconvolution_suite/`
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

#### Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **constrained internal linear combination (cILC)** | combines maps at several frequencies so that one chosen component is kept whole and named others are removed exactly | a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly | new to DNA methylation (no prior use found in a literature search) | Remazeilles, Delabrouille & Cardoso 2011 MNRAS 410:2481 |
| **needlet internal linear combination (NILC)** | performs component separation separately at each scale and position, so each region of the sky gets its own best weights | array composition with weights chosen separately in each region of the array map | named for the needlet ILC; the chain's form is a constrained internal linear combination in site space with diagonal covariance (no needlet decomposition), run on every array sample and tested by the planted check W_NILC (each cell's fraction unbiased and inside its 2-sigma interval) | Delabrouille et al. 2009 A&A 493:835 |
| **stacking** | averages many faint sources at their known positions so that a signal too weak to see in any one becomes measurable | averages a cell type's faint signal over all its marker CpGs, each weighted by how strongly it names the cell, so a cell present at a small share becomes measurable. Aggregate profile plots exist in the field; weighted stacking as a detection statistic is the CMB form | aggregate profiles exist; weighted stacking for detection is the CMB form | e.g. Planck Collaboration 2016 A&A 594:A8 |
| **residual null tests and jackknife** | check that what a fit leaves behind is consistent with noise, and that results hold when the data are split by detector or season | check that what the cell-type fit leaves unexplained is consistent with noise, and that the atlas's results hold when it is split by laboratory | jackknife errors are standard statistics; null tests of a fit's residual are the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **blind component separation** | finds components present in many maps without a template for them | finds a cell-type component shared across many plasma samples that is not in the atlas | the field has reference-free deconvolution (RefFreeCellMix, MeDeCom, EDec); credited | Houseman et al. 2016 BMC Bioinformatics 17:259; Lutsik et al. 2017 Genome Biol. 18:55 |
| **cross-check of independent experiments** | compares two experiments that measured the same sky with different instruments | compares the cell shares read from methylation with those read from fragment sizes and nucleosome footprints of the same DNA | the field compares methods on the same samples; a per-cell discordance reading is the CMB form | e.g. WMAP and Planck comparisons |
| **end-to-end simulations** | simulate the whole experiment, sky and instrument, and run the full pipeline on the simulation to see what it recovers | build synthetic plasma from atlas molecules with known shares planted, and run the whole chain on it to see what it recovers | the field uses in silico mixtures; full end-to-end simulation of the instrument is the CMB form | Planck Collaboration 2020 A&A 641:A3 |
| **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** | samples the full posterior of parameters that are bounded or near a boundary, where the likelihood is curved (banana-shaped) and a plus-or-minus error bar is wrong | gives each small cell share (near zero, where a share cannot go negative) its credible interval from the full posterior, so a share of 0.3 % is reported with an honest lower limit instead of a symmetric bar that crosses zero | Bayesian deconvolvers exist (e.g. decemedip, 2025); the bounded near-zero interval read from the full posterior is the CosmoMC form | Lewis & Bridle 2002 Phys. Rev. D 66:103511 |
| **Fisher-matrix identifiability (Fisher forecasting)** | predicts which parameter combinations an experiment can and cannot separate, from the Fisher information matrix, before the data are read | finds which cell types the atlas cannot tell apart at a given depth (their directions in the Fisher matrix are weak) and reports them together as a lineage share instead of forcing a split | the field notes collinear references; the Fisher-forecast form is cosmology's | Tegmark, Taylor & Heavens 1997 ApJ 480:22 |

#### Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Balanced-ratio null channel (symmetrical components)** | electrical power engineering; gravitational-wave interferometry | splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares | no use in DNA methylation found | Fortescue 1918 Trans. AIEE 37:1027; the LISA T (null) channel, Tinto, Estabrook & Armstrong 2002 Phys. Rev. D 65:082003 |


<a id="rel-instrument"></a>
### Release 4. IAMCell Fidelity Suite

**IAMCell Fidelity Suite: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA**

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

**In this database (112 rows):** [A01](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01), [A02](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02), [A03](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03), [A04](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04), [K04](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04), [A05](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05), [A06](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06), [A07](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07), [K07](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07), [A08](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08), [K09](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09), [A10](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10), [A11](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11), [K11](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11), [K12](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12), [A13](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13), [K15](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15), [K21](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21), [K22](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22), [K23](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23), [K24](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24), [K25](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25), [C01](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01), [D01](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01), [E01](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01), [C02](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02), [D02](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02), [E02](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02), [D03](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03), [E03](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03), [C04](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04), [D04](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04), [E04](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04), [C05](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05), [D05](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05), [E05](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05), [C06](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06), [D06](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06), [C07](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07), [D07](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07), [C08](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08), [D08](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08), [C09](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09), [C10](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10), [C11](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11), [C12](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12), [C13](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13), [C14](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14), [C15](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15), [C16](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16), [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17), [C18](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18), [C20](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20), [F01](HB_4_5_the_information_sphere_law_sphere.md#row-f01), [F02](HB_4_5_the_information_sphere_law_sphere.md#row-f02), [F03](HB_4_5_the_information_sphere_law_sphere.md#row-f03), [F04](HB_4_5_the_information_sphere_law_sphere.md#row-f04), [F05](HB_4_5_the_information_sphere_law_sphere.md#row-f05), [F06](HB_4_5_the_information_sphere_law_sphere.md#row-f06), [F07](HB_4_5_the_information_sphere_law_sphere.md#row-f07), [F08](HB_4_5_the_information_sphere_law_sphere.md#row-f08), [T12](HB_4_5_the_information_sphere_law_sphere.md#row-t12), [T16](HB_4_5_the_information_sphere_law_sphere.md#row-t16), [V01](HB_4_5_the_information_sphere_law_sphere.md#row-v01), [V02](HB_4_5_the_information_sphere_law_sphere.md#row-v02), [V03](HB_4_5_the_information_sphere_law_sphere.md#row-v03), [V04](HB_4_5_the_information_sphere_law_sphere.md#row-v04), [V05](HB_4_5_the_information_sphere_law_sphere.md#row-v05), [G01](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01), [G02](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02), [G03](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03), [G04](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04), [G05](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05), [G07](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07), [G08](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08), [G09](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09), [G10](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10), [G12](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12), [G13](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13), [G14](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14), [G15](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15), [G16](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16), [T02](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02), [T04](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04), [T05](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05), [T06](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06), [T11](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11), [T20](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20), [T21](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21), [T22](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22), [T32](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32), [T34](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34), [T35](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35), [R01](HB_4_7_the_array_route_450k_and_epic.md#row-r01), [R02](HB_4_7_the_array_route_450k_and_epic.md#row-r02), [R03](HB_4_7_the_array_route_450k_and_epic.md#row-r03), [R06](HB_4_7_the_array_route_450k_and_epic.md#row-r06), [R07](HB_4_7_the_array_route_450k_and_epic.md#row-r07), [R09](HB_4_7_the_array_route_450k_and_epic.md#row-r09), [R10](HB_4_7_the_array_route_450k_and_epic.md#row-r10), [R11](HB_4_7_the_array_route_450k_and_epic.md#row-r11), [R12](HB_4_7_the_array_route_450k_and_epic.md#row-r12), [R13](HB_4_7_the_array_route_450k_and_epic.md#row-r13), [I01](HB_5_validation.md#row-i01), [I02](HB_5_validation.md#row-i02), [T08](HB_5_validation.md#row-t08), [T09](HB_5_validation.md#row-t09), [T10](HB_5_validation.md#row-t10), [T17](HB_5_validation.md#row-t17), [T18](HB_5_validation.md#row-t18), [S02](HB_5_validation.md#row-s02), [S03](HB_5_validation.md#row-s03).

**Methods and data credited.** Methods from cosmic-microwave-background analysis, named as their field names them: **HEALPix** equal-area pixelization (Górski K.M. et al. 2005, ApJ 622:759; healpy: Zonca A. et al. 2019, JOSS 4:1298; 'Some of the results in this paper have been derived using the HEALPix package'); **pseudo-C_ℓ / MASTER** power spectrum of a masked map (Hivon E. et al. 2002, ApJ 567:2); **Minkowski functionals** for the shapes of departing regions (Mecke, Buchert & Wagner 1994; Schmalzing & Górski 1998); **monopole and dipole** of the departure map; **half-mission (split-half) null tests** and difference maps (Planck Collaboration 2020, A&A 641:A3); block-shuffle nulls (Künsch 1989). Field methods credited as published: epiTOC2 mitotic clock sites, Repli-seq replication timing, stochastic epigenetic mutation load, DMR calling with Benjamini-Hochberg control, Bland-Altman agreement (1986), JCGM 100:2008 (GUM).

*Repository folder:* `4_fidelity_suite/`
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

#### Methods brought from cosmic-microwave-background analysis

Each method is named as cosmologists name it, with what it does in a sky map and what it does here, in the field's terms. Where the field already has a counterpart it is credited; where a literature search found no use in DNA methylation, that is stated.

| Method (CMB name) | In a CMB map it... | Here it... | In DNA methylation | Source |
|---|---|---|---|---|
| **HEALPix equal-area pixelization** | divides the sky into pixels of equal area so that every pixel weighs the same in a map and in its statistics | places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person | new to DNA methylation (no prior use found in a literature search) | Górski et al. 2005 ApJ 622:759; Zonca et al. 2019 JOSS 4:1298 |
| **pseudo-C_ℓ power spectrum of a masked map (MASTER)** | measures how much of a map's structure sits at each angular scale, correcting for the parts of the sky that are masked | measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome | new to DNA methylation (no prior use found in a literature search) | Hivon et al. 2002 ApJ 567:2 |
| **Minkowski functionals** | describe the shape of the regions above a threshold in a map (area, boundary length, number of connected pieces and holes) | describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative) | new to DNA methylation (no prior use found in a literature search); used in imaging texture analysis, not in methylation | Mecke, Buchert & Wagner 1994 A&A 288:697; Schmalzing & Górski 1998 MNRAS 297:355 |
| **monopole and dipole removal** | measure and remove a map's overall offset and its largest-scale tilt before the finer structure is read | measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones | new to DNA methylation (no prior use found in a literature search) | Bennett et al. 2003 ApJS 148:1 |

#### Methods from information geometry, engineering and this work

Methods that do not come from cosmology: where each comes from, what it does here, and whether DNA methylation has it.

| Method | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **One sample measured on that scale, with no control samples** | this work | one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term | single-sample readings in the field (for example epigenetic clocks, entropy, epimutation load) are trained on or defined by a population; a reading against a physics scale needs none | this work |
| **Each cell found in plasma scored on the law at its own looseness** | this work | after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls | cfDNA methods report which cells are present (shares); scoring each found cell's writing on a fixed scale is new | this work |
| **The person's sixth: within-person readings with a derived person share of 1/6** | this work (the double helix: a CpG pair holds no, one or two tags) | one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell | within-person designs exist; a derived (not fitted) person share is new | this work |
| **The angle to the law (Fisher-Rao angle), its power factor and its fidelity** | information geometry; electrical power engineering | places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way. In a power grid the bus angle between two points says how far one is pulled from the other; here it says how far the sample is pulled from the law, in one number with a stated scale | no use in DNA methylation found (); information geometry has been applied to single-cell gene expression | Rao 1945 Bull. Calcutta Math. Soc. 37:81; Bhattacharyya 1943 Bull. Calcutta Math. Soc. 35:99 |
| **Reading the genome the arrays cannot see** | this work | the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million. The chain flags where an array is blind, so the absence of an array call is not read as absence of change, and it reads stray writing at CpG islands that every cell type keeps unmethylated, including 3,101 islands with no array probe at all; the Globe and the Locator read departures across the whole genome, inside partially methylated domains and repeats where arrays have few probes | array studies read only probed sites; whole-genome reading on the law is new | this work |
| **The Locator: where the writing departs, read four ways and named** | this work; DMR calling and FDR control from the field | the Locator answers where: it turns a sample's departures from the law into named places in the genome, in four ways, each read against IAM's Law with false discoveries controlled (Benjamini-Hochberg 5 %) and its own detection limit printed. (1) BY PLACE: every pixel of the genome map, the loss side at CpGs the cell holds and the gain side at CpGs it keeps unmethylated, against the law's level for the cells found at the sample's shares; counting noise with the sample's own overdispersion and the person-to-person width; each place carries a loss or gain direction. (2) BY REGION FAMILY: groups of pixels read together, so a change too weak at one CpG shows across a region: replication-timing domains (late and early, for each cell family), the epiTOC2 mitotic-clock sites, CpG islands one by one and in runs of 100; a person's shift moves a whole group together, so it is modeled as one shift. (3) BY WINDOW, ALONG SINGLE MOLECULES: in 2 kb and 10 kb windows, whether losses cluster on the same molecule (coupling, and runs of 2, 3 and 4 or more) against independent sites each at its own steady-state maintenance error; clustered loss is a different signature from scattered loss. (4) NAMING: every called place is named from the gene library carried with the chain: nearest gene and distance, promoter or gene body, island, shore, shelf or open sea, and whether any array probe covers it; places no array can see are counted. A variant guard marks places where a common genetic variant creates or destroys the CpG, so genetics is not read as methylation. Because it reads the whole genome, it finds departing blocks far from genes, inside partially methylated domains and repeats, and names the gene nearest to each (an address, not a claim that the block regulates that gene). | the field calls differentially methylated regions between groups of samples, against controls; reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new | Benjamini & Hochberg 1995 JRSS B 57:289; Teschendorff 2020 Genome Med 12:56 (epiTOC2) |



[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="sec-prior"></a>
## A.5 Prior art: what the field has, and what this adds

<a id="prior-deconvolution"></a>
### Deconvolution

**The field has.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference.

**IAMCell adds.** The same identification step, on a 74-type atlas at one CpG per pixel with noise maps per CpG; then each identified cell is scored on IAM's Law at its own layout, with no control samples.

**Sources.** Moss et al., Nat Commun 9:5068 (2018); Loyfer et al., Nature 613:355 (2023) (UXM, the atlas data); Genome Biology (2024) systematic evaluation of cfDNA deconvolution methods (CelFiE, CelFEER, cfNOMe, MethAtlas, UXM)

<a id="prior-maintenance"></a>
### Maintenance

**The field has.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012).

**IAMCell adds.** The field measures a maintenance error of a few per cent per site; IAM's Law derives the reference maintenance error from M alone (0.04454 per maintained methylated site before active demethylation (TET)) and reads each sample against it at its own domain looseness and loose share.

**Sources.** Laird et al., PNAS (2004) doi 10.1073/pnas.2536758100; Processive methylation of hemimethylated CpG sites by mouse Dnmt1, J Biol Chem (2005); Fu et al., Ann Appl Stat 4(2) (2010); Arand et al., PLoS Genet (2012) doi 10.1371/journal.pgen.1002750

<a id="prior-de_novo"></a>
### De novo

**The field has.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010).

**IAMCell adds.** IAM's Law derives the reference stray level at every unmethylated CpG, 1/(1 + D), from M and the cell's layout; more strays than the law gives is more writing (right of 1).

**Sources.** Laird et al., PNAS (2004); Fu et al., Ann Appl Stat 4(2) (2010)

<a id="prior-entropy"></a>
### Entropy

**The field has.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself.

**IAMCell adds.** The entropy is read against the entropy the law expects at each site (a derived reference), so the level dependence is removed by construction; the upper fixed point (every identity site at a coin flip) is derived.

**Sources.** Xie et al., Nucleic Acids Res 39:4099 (2011); Landan et al., Nat Genet 44:1207 (2012); Landau et al., Cancer Cell (2014)

<a id="prior-pmd"></a>
### Pmd

**The field has.** Partially methylated domains first described in IMR90 fibroblasts (Lister et al. 2009); PMD hypomethylation at solo-WCGW CpGs accumulates with cell division and age and is used as a mitotic clock (Zhou et al. 2018).

**IAMCell adds.** Loose and highly methylated domains are split at the law's own constant x = 1/e; the PMD fraction L enters every reference level through the domain term, so a cell type's level follows from its layout.

**Sources.** Lister et al., Nature 462:315 (2009); Zhou et al., Nat Genet 50:591 (2018)

<a id="prior-fragmentomics"></a>
### Fragmentomics

**The field has.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools.

**IAMCell adds.** Fragment features read beside each cell's methylation identification and law scores, so fragmentation and methylation can be compared cell by cell (planned; intake must keep fragment ends).

**Sources.** Snyder et al., Cell 164:57 (2016); Cristiano et al., Nature 570:385 (2019); Doebley et al. (Griffin)



[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="primer"></a>
## A.6 The power-grid primer

The same quantities in a grid operator's terms. *same equation*: the mathematics is identical; *analogy*: a picture, not a result; *method*: the same engineering practice.

| Topic | On the grid | In the cell | Kind |
|---|---|---|---|
| The law | Every change of a point from 'could be either' to a settled status costs at least a minimum regulating energy, paid at the nearest substation at its own ambient temperature, and it cannot be recovered. | Each methyl mark held or restored pays at least k_BT ln 2 on the DNA's surface at 310 K, from the cell's own fuel. | analogy |
| A bit | One status point held in its scheduled position, like a breaker open or closed. | One CpG on one strand, methylated or not. | analogy |
| A thermal kick (k_BT) | The constant background disturbance: small random load swings hitting every point all the time. | k_BT at 310.15 K, the size of one thermal kick. | analogy |
| kT ln 2 | The minimum regulating energy that can pull one point back to schedule against that disturbance. No control scheme does it for less. | Landauer's floor per bit. | analogy |
| One ATP | One dispatched correction packet: the energy spent per corrective action. | The coin: the free energy of one ATP in the cell, 54 kJ/mol. | analogy |
| M = 20.94 | The packet's size in units of disturbance: the reserve-to-noise ratio, set by the fuel and the ambient temperature. | M = ΔG_ATP / (RT) = 20.94: one ATP is worth about 21 thermal kicks (30.2 bits). | analogy |
| Two packets per restore | A fixed closing energy per breaker operation. | One restore uses one SAM, made from one ATP with both phosphate bonds spent (triphosphate to pyrophosphate and phosphate): two coins per restore. | analogy |
| The floor (left end of the gauge) | The best regulation one packet could ever buy: the error left if a whole packet guarded each point. No protection scheme beats it. | 1/(1 + e^M) = 8.0 × 10⁻¹⁰ per site: the least writing a cell of that type can run on. Below it the cell can no longer keep its identity, and nothing reads there. | analogy |
| The reference point (1, the middle of the gauge) | The steady-state deviation held under normal automatic control, like area control error (ACE) at its scheduled value. | The law's steady-state maintenance error, 0.04454 per site before active demethylation (TET), from M alone: each mark held with 3.07 thermal kicks, 21.45 restores for every loss, about 4.5 % of checks finding the mark out of place. Every score is read against this point, so 1 means running exactly on the law. | analogy |
| φ = 0.146, the share held | The share of each packet's energy that ends up stored at the point rather than spent getting it there. | φ = E_hold / M = 0.1464 of each coin holds the mark (measured 0.147); the other 85.4 % pays for the restore work and leaves as heat. Not the power factor, and not the energy half of a sudden close. | analogy |
| Controlled vs uncontrolled close | Closing suddenly onto a large capacitor burns half the energy in the transient; a slow, ramped close burns almost none. | A sudden write keeps one restore per loss (the coin-flip balance); the cell's slow close at x = 2M keeps 21.45 restores per loss. | same equation |
| The full surface (right end of the gauge) | Every point at a coin flip: no set point anywhere, and the state estimator gets nothing from it. | Every identity site at a coin flip: the full surface. Readings right of 1 mean more writing, filling toward it. A tumor sits right of 1 as the cell's new writing surface; it has not lost its identity. | analogy |
| Operating range and operating limits | Engineers set a normal operating range around the design point; approaching a limit means watching, and a reading beyond it calls for checking. A system can run outside the range without failing. | The law fixes the design point (1). The operating range around it is 2√(σ² + SE²): the sample's own metering error (SE, from its counts) and the person-to-person variation (σ², measured once). A reading beyond a limit is an exceedance to re-check, not a diagnosis. | method |
| The methylated side and the unmethylated side | Two kinds of points: those scheduled closed (held in service) and those scheduled open (kept out of service). | Maintained methylated sites are kept methylated and lose marks now and then (the maintenance error). Unmethylated sites are kept clear and gain a stray mark now and then (the writer's selection step D). Both sides are read on every sample. | analogy |
| Stray marks on the unmethylated side | Mis-operations: the wrong breaker closed, against an expected rate. | The writer picks the right site over D wrong ones. A stray mark appears about 1 call in 59 at the law's level with no unmethylated amount of its own, and about 1 in 75 in the typical cell. | analogy |
| The laboratory's false marks (the meter) | Instrument transformer (CT/PT) error: the meter's own error, measured on a dead bus and removed. | The bisulfite non-conversion rate, measured where no cell writes (non-CpG cytosines or a spike-in), removed from the unmethylated-side scores. Marks at CpG islands are never subtracted: they may be an unnamed cell's writing, which the chain keeps as a reading. | analogy |
| Active demethylation (TET) | Planned switching out: equipment taken out of service on purpose. | Active demethylation (TET) takes marks out on purpose; its share of the losses is read on each sample. In mature blood it hardly operates. | analogy |
| Per-unit readings | Every quantity as a fraction of its base: a 230 kV bus and a 13.8 kV feeder both read 1.00 pu at nominal. | Every score as a fraction of the law's value for that cell type: 1.00 on every instrument means running on the law. | method |
| Centering before taring | Correct a meter's ratio error before trusting its readings; never widen the alarm band to hide a bad CT. | Correct an instrument's expectation first (the platform calibration line, the conversion meter); never widen an operating range to absorb an offset. | method |
| Dynamic ratings | Ratings that move with ambient temperature and wind. | Operating limits that move with the sample's own read depth: a thinly read sample gets a wider range. | method |
| Short-time ratings | Ratings for a defined duration. | Serial samples: a person read against their own earlier sample, a tighter range than the spread between people. | method |
| Meter beside the per-unit value | The operator sees 1.02 pu and 234.6 kV together. | Each score beside the raw measurement in the field's own units (methylation level, rate per CpG). | method |
| ELI the ICE man: C | Capacitor: current leads voltage. | The held record stores the potential; the restore flow arrives before the mark is held again. | analogy |
| ELI the ICE man: L | Inductor: voltage leads current. | The processive maintenance crew's momentum: the drive (M, the coins) is applied before the flow builds. | analogy |
| ELI the ICE man: R | Resistor: losses. | Heat burned on each restore (85.4 % of each coin) and marks lost (ε). | analogy |
| Power factor and angle | cos of the angle between voltage and current; 1 is exactly in phase. | The Information Sphere's power-factor reading: cos of the angle between the sample's state and the law's state; fidelity is its square. The bad-data alarm is that angle over the angle counting alone gives at the sample's depth. | analogy |
| Bus-fed vs single-feeder sites | A bus serving many transformers shares the pickup cost; a long single feed to one transformer is a hard pickup. | CpG-dense stretches (the crew engaged once, many restores) against isolated CpGs (fresh recruitment each time). | analogy |
| Cold load pickup | Restoring a section that has been out a long time: a big angle and a surge on closing. | A stretch that lost many marks at once, restored in a burst (the suddenness reading by region). | analogy |
| Voltage, frequency, phase angle | Voltage is the drive; frequency is the clock; angle is the drift before the close. | M; how often a mark is knocked off and put back; the drift from template when the restore closes. | analogy |
| Sync-check relay | Checks the angle across a breaker before closing. | UHRF1 reads the half-methylated site before DNMT1 writes. Which 'relay' checks in non-dividing cells is open. | analogy |
| Standing angle from load across impedance | Steady flow across an impedance sets a standing angle. | Load = traffic on the DNA (transcription, remodelling); impedance = access (closed chromatin). | analogy |
| Three phases: zero-sequence and balanced parts | Phasor components: the part all phases carry together, and the balanced rest. | Each cell type's departure from the average type as a vector over three readings from the same molecules (held loss, stray gain in ordinary DNA, stray gain at islands); each input pushes it in its own direction. | analogy |
| The restore balance Q = 2/3 | The zero-sequence part carrying as much as the balanced part: the vector at 45 degrees to (1, 1, 1). | The balance of a record written suddenly, with no time to restore: one restore per loss. The cell's maintained balance sits far from it. | same equation |
| Surge impedance loading (natural load) | A line at its surge impedance: charge energy equals current energy, flat voltage, nothing reflected. | The sudden write onto a blank surface: held equals spent, 50/50. The cell's maintained hold is far from it (21.45 to 1). | analogy |
| State estimator with bad-data detection | Solves the system's state from many meters and flags any meter whose residual is too large for its noise. | The Deconvolver solves the cell shares from every marker, each weighted by its noise; the confidence map flags markers the named cells cannot explain (where an unnamed cell shows). | analogy |
| Meter calibration on a known signal | A meter is calibrated against a reference whose value is known. | The platform calibration line: the sample read at CpGs every cell holds alike, whose levels the law fixes, gives the laboratory's offset and gain before any cell is named. | analogy |
| One-line diagram with alarms by substation | Where the problem is, drawn on the system map. | The Globe: every region of the genome at a fixed address, with the regions that depart from the law flagged. | analogy |
| Breaker operation counter | Counts how many times a breaker has operated. | Mitotic-clock CpGs gain a mark at each division and count how many times the cell has divided. | analogy |
| Real switching losses against the ideal | A breaker's real switching losses sit far above the theoretical minimum. | What the cell actually pays per erase-and-restore (14 to 63 coins) is 420 to 1,900 times Landauer's floor. | analogy |
| Hot standby | A unit kept running and synchronized, ready to pick up load, doing no net work. | Erase-and-restore cycles that change nothing on net keep marks ready, or proofread them. | analogy |
| System frequency | The frequency everything settles against (60 Hz). | The cosmic horizon's clock: H, the expansion rate; the cosmic ledger books once per e-fold. | analogy |
| Local frequency reference | A substation's own clock. | The cell's thermal clock: k_BT/h at 37 °C, about 6.5 × 10¹² Hz. | analogy |
| An island pulling out of step | A section losing synchronism until it trips off. | A collapsing star seen from outside: its clock rate falls toward zero (redshift). | analogy |

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
