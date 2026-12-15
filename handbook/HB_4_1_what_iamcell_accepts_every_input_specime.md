[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)



<a id="part-4"></a>
# 4. Processing a sample, in run order

<a id="sec-accepts"></a>
## 4.1 What IAMCell accepts: every input, specimen and route

Everything the one button can read, what it does with each input, and what each cannot give. The same tables are printed in the SOP's inputs document; both are built from one record.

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
| `--seq-beta` | a .beta file of per-CpG counts (hg19 CpG numbering), or CALL.bw,COV.bw, a GRCh38 bigWig pair of per-CpG levels and coverage: read as the sample's values at IAM-Atlas v2.1's sites; every reading but those that need molecules (IAM-A, the counter); with --seq-values N, sites with fewer than N reads have no value | turned on by the one button itself | - |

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
| `--metaa-atlas` | the cell Met-A reads on an array sample (an IAM-Atlas v2.1 cell name, e.g. monocytes), against that cell in IAM-Atlas v2.1 on the self-tared values; without it a sorted or isolated sample's Met-A reads the cell the Deconvolver found most of; recorded as set by the operator |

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
| `--count-only` | with --pat: record Stage Q2's count (held losses and their opportunities) even where Stage Q0 stops an IAM-A reading; for building reference tables and for samples outside the atlas (cell lines, other species) |
| `--count-genome` | with --count-only: the genome the .pat file was made on (recorded) |
| `--count-tiles` | with --count-only: also write the held losses tile by tile (2,000 consecutive CpGs per tile, in two independent halves of the molecules) |
| `--count-sites` | with --count-only: also count the held losses only at a named set of CpGs, by Stage Q2's own rules (stage_q2_selfref.count_pat_sites): a cell's Met-A identity sites (e.g. neutrophils), islands (the islands region, loss and stray-mark sides), or epitoc2 (the mitotic clock's 163 CpGs and 25 CpGs either side); a comma list counts each set from the same file |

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
