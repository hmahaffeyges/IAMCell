[Contents](README.md) · [Previous](DC_05_sex_and_the_x_chromosome_in_every_instrument.md) · [Next](DC_07_2_stage_0_intake.md)

## 1. The one command: `run_sample.py`

**What it is for.** One sample in, one report out. A researcher runs one command on an IDAT pair (an Illumina EPIC v1 or 450K array), a
calibrated beta table, or sequencing data (a wgbstools `.pat` file, an aligned bisulfite BAM, or, in development, per-CpG counts as a `.beta`
file or a call and coverage bigWig pair, `--seq-beta`; a per-site table such as Bismark coverage is first converted with `--build seq-table`). `run_sample.py` decides which stages
run, in what order, and stops the run the moment a stage refuses the sample. It computes no reading itself.

**Label: standard method** (orchestration). Nothing here is physics.

**The order it runs.**

1. Parse the command and refuse impossible combinations (no input; two sequencing inputs; a BAM without its reference FASTA; a site
   table without its pipeline; both kinds of reference list).
2. **Specimen check** (`stage_0_intake.specimen_refusal`). The chain accepts whole blood, buffy coat (read on the whole-blood path,
   labeled preliminary), isolated, sorted or purified neutrophils, isolated, sorted or purified cells of any the array atlas v2.1 type (read by
   Methylation entropy reading against the atlas, flagged where not commissioned), plasma, tissue, and constructed DNA mixtures of blood cells (test material).
   Any other specimen is refused before a byte is read.
3. **Stage 0, intake**, for an IDAT pair: 0.1 arrival, 0.2 manifest, 0.3 integrity hash. A quarantine at any of these stops the run
   (exit code 2) before calibration. An EPIC v2 header is refused here: the chain's references are EPIC v1, and Stage 1's calibrator
   does not read EPIC v2. EPIC v2 has a development route only (`--dev-epic-v2`, through SeSAMe).
4. **The QC hand-off** (`stage_0_1_qc_handoff.decode_qc_inputs`) reads the array's control probes, probe intensities, negative-control
   background, bead counts and sex probes straight from the IDAT files. If the array manifest cannot be loaded, the machine is at
   fault, not the array: exit code 3, and the array is not judged. If the decoder fails on the files, the array is quarantined as a
   corrupt IDAT.
5. **Stage 0, the QC gates**: 0.4 control probes, 0.5 detection p-values, 0.6 bead counts, 0.7 call rate, 0.8 sex, 0.7b platform
   coverage, then 0.9 the decision gate. A quarantine prints every reason in five parts (measured, limit, where the limit comes from,
   what it means, what to do) and stops the run.
6. **Stage 1, calibration** (`stage_1_idat_calibration.calibrate_idat_to_beta`): the IDAT pair becomes one beta value per site, with
   the probes at background removed. Stage 1's own quality numbers are recorded beside Stage 0's, never over them, and never gate. Its
   control medians (hybridization, negative and non-polymorphic controls, and two medians over all BS Conversion I and II probes) are
   recorded and not graded: the two bisulfite medians are of different control sets, not a conversion efficiency, which is Stage 0's.
7. **Stage 0.7b again**, now with the calibrated values: `run_sample.py` counts the share of Methylation entropy reading's 6,000 neutrophil identity sites
   the array measured and hands it to 0.7b. On EPIC it records `NA_EPIC` and passes. On a 450K array below 80 % the gate's failure stays
   in the record, but the array advances flagged (`ADVANCE_FLAGGED_450K`): the commissioned Methylation entropy reading and Clustering reading, whose EPIC references a 450K
   chip only half covers, refuse it themselves, and the atlas readers read it, each with its own coverage. Methylation entropy reading itself withholds its reading when fewer than 90 % of its sites were measured (Stage M).
8. **The conductor** (`conductor_v3.run_neutrophil`): the platform check, Stage A (the cell mix), Stage M (Methylation entropy reading), Stage MC (the
   Clustering reading) and Stage T (the same-run tare).
9. **Chain v4 additions** when the array was read: Stage D21 (`stage_v4.stage_d21`, the IAM-Deconvolver's cell shares against
   the array atlas v2.1) and the three skies (the Clustering reading's departures on the sphere, the healthy neutrophil of the array atlas v2.1 at the same
   sites, and the overlay).
10. **Maintenance reading** when sequencing data is given: Stage Q0 intake on a `.pat` file, then Stage Q2 (`stage_v4.count_sequencing` and
    `stage_v4.stage_q2`), the steady-state maintenance error and the loose share counted in one pass and read against the sample's own reference.
    The retired position reading (Stage Q) runs only with `--site-table` or `--iama-position`, labeled development.
11. **Stage 12b**, the difference between two draws of the same person, when `--prior-betas` is given; refused unless both draws carry
    the same identifier hash, array type and pipeline.
12. **Development readings**, only when a `--dev-*` flag asks for them, written under `bundle["development"]` and never part of the
    reading.
13. **The report** (`report_v4.build`): one HTML page with a researcher view and a plain view, and two PDFs. Then the identifier is
    replaced by its hash everywhere in the bundle and the ledger, the bundle is written as JSON, and one row is appended to the
    evidence ledger.

**Exit codes.** 0 a report was written (it may still withhold a reading, and says why); 2 the sample was quarantined at intake and
nothing was scored; 3 the machine is missing a file it needs (the array manifest) and the array was not judged.

**What it reads.** The command line; the IDAT pair or beta table or sequencing file; `--ref-table` (the same-run healthy references:
column A for Methylation entropy reading, column C for the Clustering reading); `Runtime Matrices/Met_A_Floors/metA_floors_v1_3.json` for the 0.7b coverage count.
Everything else is read by the stages.

**How to break it.** Give two sequencing inputs, a BAM without `--ref-fasta`, a specimen outside the list, an EPIC v2 array, a
truncated IDAT: each must stop with a named reason, never a traceback. Release checks V1 to V10 run the one command end to end.

### run_sample.py::_site_counts
The islands meter on atlas v3's never-marked islands, the epiTOC2 clock CpGs from stage_entropy_law.clock_cpgs (both as CpG numbers), and, as signed off, the islands meter on the array-keyed islands region (`islands_signed`: stage_metaa_atlas.territory_sets keyed to CpG numbers through atlas/v2.1/sites_sequencing_key.parquet). The signed-off laboratory correction reads only `islands_signed`; every law reading keeps the rule that island marks are never taken as non-conversion.

### run_sample.py::_bio_root
Finds the `Biological_Physics` folder by walking up from this file until it finds the instrument's own folder, rather than by
counting levels. Written after a move changed every script's depth by one and a counted path silently stopped finding
the record folder. Decides nothing about a sample.

### run_sample.py::_assign_run_id
Gives the run its identifier, `RUN-YYYYMMDD-NN`: the UTC date and the next number for that day, counted from the ledger the run is
about to append to. A run makes no claim and passes no bar; it is one execution on one specimen, and the identifier lets a reading be
found again.

### run_sample.py::_covariates
Collects the phenotype and covariates for the run: a JSON object from `--covariates`, then each `--covariate KEY=VALUE` on top. They
are kept in the bundle and the custody record and are never printed in the report's prose. No stage reads them.

### run_sample.py::_sha12
The first 12 hexadecimal characters of a file's SHA-256, used to fingerprint each frozen input in `_versions`. Returns nothing if the
file cannot be read.

### run_sample.py::_versions
Records everything that can change a reading: the UTC time, the Python and methylprep versions, the chain's git commit and whether
the working copy had uncommitted changes, and a short hash and size of each frozen matrix and stage file. Two runs months apart can
be pooled only if these match.

### run_sample.py::_why
Prints and keeps one stop's explanation in five parts (what was measured, the limit, where the limit comes from and whether it is
provisional, what it means, what to do), for every stop outside Stage 0's own gates: a refused specimen, the early intake stops, EPIC v2,
a missing manifest (exit code 3), a corrupt IDAT, Stage 1's platform refusal and the quarantine after calibration. The report shows the same
rows under "Why the chain stopped or flagged this sample". Release check V11 fails if any exit with code 2 or 3 has no explanation in its
own block.

### run_sample.py::_hash_id
Replaces a typed identifier with the first 32 characters of its SHA-256. An identifier that already looks like a hash (16 or more
hexadecimal characters) is kept. The engine never stores a cleartext identifier.

### run_sample.py::_id_collides
True when the typed sample id is the name of an the array atlas v2.1 cell type or of a provisional column. Then the id is hashed in its own field only and the bundle's text is not searched for it, so a cell's name is never erased (found when the id 'megakaryocytes' erased the cell's name in provisional reference test 1).

### run_sample.py::_redact
Walks the whole bundle (every string, dictionary key and list) and replaces each whole-token occurrence of the typed identifier with
its hash, so neither the bundle nor the ledger carries the typed name. The printed report keeps the typed name for the operator.

### run_sample.py::_redact.f
The recursive step of `_redact`: a string gets the replacement, a dictionary and a list are walked, anything else is returned as is.

**`--count-only` (development option).** With `--pat`, Stage Q2's count (the steady-state maintenance error and its opportunities) is recorded in the
bundle as `iam_a_count_only`, flagged not commissioned, even where Stage Q0 refuses an Maintenance reading reading (a cell line, a mouse sample: no healthy
reference). Maintenance reading itself stays refused. The firm-rate recount reads the steady-state maintenance error this way, so its count is the one command's. The steady-state maintenance error
does not depend on the genome; the loose share uses hg19 tiles and is marked meaningless on another genome (`--count-genome`). **With `--bam`:** Stage Q2 counts the aligned file directly (`stage_q2_selfref.count_bam` over the autosomes the reference
FASTA carries, so mm10 works through `--assembly mm10`) and records, besides the steady-state maintenance error and the stray marks, the meter's own false marks:
`conv_fail`, the share of non-CpG cytosines read as methylated (incomplete bisulfite conversion; the known-zero channel each library carries),
and `sub_err`, the A/T substitution rate, and `tc_err`, the rate of the one substitution that can fake
a mark: a T read as C on top-strand reads, an A read as G on bottom-strand reads, at non-CpG positions where bisulfite plays no part, base quality
20 or more. `sub_err` counts every A/T mismatch in any direction, and in a mouse strain also its genetic differences from the reference, so it
is only an upper bound on the meter's sequencing false marks; `tc_err` is the measured one. Physics: none of IAM's Law; this is the meter. With `--lambda-bam` and `--lambda-fasta` it adds `lambda_meter`: the share of cytosines on the unmethylated lambda spike-in read as C, the meter alone, since genomic non-CpG sites also carry real CpH methylation in neurons and stem or progenitor cells (reads shorter than 50 aligned bases excluded; synthetic test a synthetic known-answer script (development record), GitHub). No Maintenance reading reading is made. A stray mark (a lone methylated call on a molecule held unmarked) minus the
false marks of the same library is the unmarked side's write error. The strand of each read comes from Bismark's XM/XG, or XB, or bwa-meth's YD:Z:f/r (`stage_q2_selfref._calls_of`; YD added:
before that every bwa-meth read was skipped on the BAM route, found while designing the meter test). Synthetic test, through the one command on a
synthetic bwa-meth BAM with planted conversion failure: a synthetic known-answer script (development record) (GitHub); for `tc_err`, planted T->C with a low-quality share to be excluded: a synthetic known-answer script (development record) (GitHub). With `--count-sites islands` the same count is also made at the islands region (stage_metaa_atlas.territory_sets: the sites every healthy cell type in the array atlas v2.1 keeps below 0.2), both sides, so the stray-mark rate there can be set against the writer's one-step error plus the laboratory's meter; any other value names a cell's Methylation entropy reading identity sites. The option takes a comma list (for example `islands,epitoc2`): each set is counted from the same file, the first set still fills `count_sites`, and every set is kept under `count_sites_all`, so the mitotic clock and its islands meter come from one reading (synthetic: a synthetic known-answer script (development record), GitHub: the islands count of a two-set run must equal the islands-only run exactly). With `--count-sites epitoc2` the count is made at the 163 CpGs of the epiTOC2 mitotic clock (Teschendorff 2020, Genome Medicine; Runtime Matrices/Clock_Sites/epitoc2_sites.csv) and 25 CpGs either side in genome order, so the writer's stray-mark rate there can be set against the clock's per-round gain (about 5e-5): their ratio is the share of stray marks kept each round of writing and erasing.

### run_sample.py::_metaa_atlas
`--metaa-atlas CELL` (development, not commissioned): maps the values by Stage T step 1 (the self-tare the commissioned Methylation entropy reading reads), refuses
unless both designs were mapped, reads Methylation entropy reading against CELL in the array atlas v2.1 (`stage_metaa_atlas.read`) and, with `--metaa-atlas-ref-A` (at least
3 healthy samples of the same cell run the same way, never this one), tares it (`stage_metaa_atlas.tare`). Written under bundle
`development.metaa_atlas`; the reading, gauge and tare are untouched.

On a sequenced sample Methylation entropy reading is not read: the sample's cell is scored by Maintenance reading against the law on the sequencing atlas v3 (section each_cell), and the record says so (status NOT_RUN with that reason). Methylation entropy reading reads arrays against the array atlas v2.1. The older sequencing reference (metaa_seq_reference_v1) is read only when --seq-ref names it, an option kept for the record until the release removes it.

The sequencing branch is one record: status NOT_RUN, naming Maintenance reading against the law on the sequencing atlas v3 (each_cell) as the reading that scores a sequenced cell.

### run_sample.py::_law_sphere_mask
Chooses the cells the Information Sphere's expected point is built from. Input: the share stage's shares and the bundle so far. On sequencing it reads the sequencing atlas v3 call (`cell_shares_v3`): its called cells; for each called cell below `MASK_FLOOR_HALVES` (0.08) the half-samples check (`confirmation.halves`) must show it in both halves; the Deconvolver's tools' lineage groups (`deconv_tools.lineages`) merge tied cells into the largest member at the summed share; the kept shares are rescaled to the incoming total. Returns the shares and a record (`law_sphere.mask`: rule, incoming, v3_called, kept, used, found_not_scored). Without a v3 call, or when nothing is kept, the shares pass through unchanged (applied: false). Known answers: sorted and diluted CD4 copies from 0.5x to 10x and sorted granulocytes read exactly as with the cells fixed; a 0.05 colon cell in a 5x mixture is below detection and reported as found, not scored.
### run_sample.py::_law_sphere
Decision D3: the Deconvolver's tools receive the islands meter's counts when the laboratory correction ran. Decision D8: after identification by address, apply_set_aside zeroes the set-aside CpGs in the per-CpG counter and the pixel counts are rebuilt from it, so the Information Sphere, the Locator, the Globe, methylation entropy and the unmethylated side read without them; the record is written to bundle key set_aside and handed to the atlas-layer readings.

One set of shares: the law's expected point and every share-dependent reading take their shares from the Deconvolver's share stage (`cell_shares`) and from nowhere else. The fallback that took shares from the Deconvolver's development tools when the share stage gave none has been removed, because it let two different sets of shares feed one run. Per-cell scores on the law are read only for cells the Deconvolver detects, meaning cells whose 95 % interval lies above 0. When no cell is detected, no cell is scored; before this change the empty list fell through to "score every cell". Cells that are not detected stay in the background of the mixture and are listed under `not_detected`.

The Information Sphere's input card is gone (`--law-set`, `--law-card` retired with the older reading path); `conversion_used.source` says 'none' when the sample's islands meter gave no conversion.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

Order: the Deconvolver's shares (Stage D21), the Deconvolver's tools, the atlas-layer tools, then each cell on IAM's Law (stage_percell_law.read), its fingerprint and within-person readings, then the mixture's maintenance reading, which uses each cell's score. The tools that let each cell be seen come before it is scored.

The Information Sphere's mask (which cells build the expected point): on sequencing, the cells the sequencing atlas v3 call names, with a cell below a 0.08 share kept only when it shows in both half-samples, cells the sample's own lineage groups tie together merged into the group's largest member at the group's summed share, and the kept shares rescaled to the incoming total (`_law_sphere_mask`). Every other cell the call found is reported under `law_sphere.mask.found_not_scored`, never dropped silently. Where there is no v3 call (arrays) the shares are used as they come. The signed-off sequencing call is unchanged and stays the reported call.
### run_sample.py::_build
`--build`: the chain builds a reference instead of reading a sample. `info-sphere` (development): the information sphere's layout from a
matrix of levels (sites x cell types), with its report (variance kept, sky covered and masked, distance agreement, edge ratio, and each named
site group's concentration against random groups) to `--bundle` and the layout to `--build-out`.

### run_sample.py::_dev_run
Runs the development readings named by `--dev-*` flags (direction, trace cell, foreign cell, brightness interval, NILC-e, atlas e,
B-cell reading, sky with the block-shuffle null, EPIC v2 through SeSAMe). Each writes its own record under `bundle["development"]`,
labeled DEVELOPMENT, and an error in one is caught and recorded. None of them changes the reading, the gauge or the tare.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### run_sample.py::main
The marked block `WIRE_ARRAY_ATLAS` runs just before `full_chain` is attached to the bundle, on every sample, and calls both `ensure_keys`.

- Reason given for the array keys:
  - on a sample read by sequencing (`--pat`, `--bam`, `--site-table` or sequencing values): "an array reading: this sample was read by sequencing";
  - on an array refused before its cell shares: "the chain refused this array before its cell shares (<refusal code>)";
  - otherwise: "needs the array's values and the Deconvolver's cell shares".
- Reason given for the atlas-layer keys:
  - without a.pat file: "a sequencing reading: needs the sample's molecules as a.pat file";
  - with a.pat file whose Information Sphere stage did not run: "the Information Sphere stage, which reads the atlas layers, did not run on this sample (it runs in the full chain)".

Every key written here is added to `full_chain.not_run` with its reason. A failure inside the block is recorded as `array_atlas_keys` (status ERROR) and stops nothing. The six readings themselves are called where they already were: `stage_array_law.array_globe`, `array_distance` and `array_law_projection` on the array route (after the Deconvolver's shares); `stage_atlas_layers.read` inside the Information Sphere stage on every.pat sample, which writes `purity_rule`, `loose_firm_domains` and `bare_runs`.

Two marked blocks. The arguments block adds the measured inputs of the Information Sphere's input layers: --hairpin-pairs (V01), --nascent, --cycle-hours, --cycle-hours-se (V03), --donor-ratio, --donor-ratio-se (V05). The bundle block, after the fragment family and before the run record is assembled, writes bundle sphere_inputs on every sample: the dyad triple (V01, from double-stranded pairs, else NOT_AVAILABLE), the copy-timing lag (V03, from a nascent-strand table pooled by hour, else NOT_AVAILABLE), the ATP free energy of each cell the Deconvolver detects (V04, 95 % interval above 0; NOT_RUN when none), and the methyl-donor pressure (V05, from a measured SAM/SAH ratio, else NOT_AVAILABLE). The loose share is the maintenance count's (else the unmethylated side's). No score is moved by these layers.

Before any reading of a sequenced sample (a.pat,.bam, GEO molecule file, site table or development beta file), the one button requires the whole the sequencing atlas v3. If IAMCELL_ATLAS is not set, or the door reports a partial copy, the run stops with exit code 8 and status ATLAS_INCOMPLETE. It names the missing archives and prints the fetch command, so no sequenced sample is read on part of the atlas. Array samples are read on the array atlas v2.1, which ships in the repository, and are not stopped by this check. Development option --allow-partial-atlas lets planted checks on part of the genome run anyway, and the bundle records that it was used.

Sequencing defaults: the one button no longer sets an older Deconvolver reference file or a provisional megakaryocyte column for sequenced samples. the sequencing atlas v3 identifies every sequenced sample and holds megakaryocytes.

Former development and testing tools: the one button carries switches named --dev-... that were built to develop or test instruments. They are kept and available, and the one button does not use them unless one is typed on the command line; the SOP section 'Former development and testing tools' lists each with what it was for. The switches the one button sets itself are listed there too.

EPIC v2. An IDAT pair whose header says EPIC v2 is calibrated by SeSAMe (quality mask, type I channel inference, dye bias, pOOBAH, noob; the steps used are recorded under epic_v2). Replicate v2 probes of one CpG are averaged onto the EPIC v1 name, and the values go down the beta-table path into every reading, on the CpGs both arrays carry. The EPIC v1 QC decode (methylprep) does not apply to EPIC v2. A machine without R and Bioconductor sesame stops with ENVIRONMENT_MISSING_SESAME (exit 3); a pair SeSAMe cannot calibrate is quarantined (exit 2).

Coverage files. --coverage FILE reads a per-CpG methylation file: Bismark coverage (.cov), a CpG table (chrom, position, methylated, all reads) or a bedGraph of levels, on hg19 or hg38 (--genome; hg38 positions are moved to hg19). The format is read from the file's first line unless --coverage-format names it. The file is written onto the hg19 CpG numbering by stage_seq_atlas.table_to_lbeta (both strands of a CpG added; the dictionary --cpg-bed is the aligner index release's CpG.bed.gz) and read as per-CpG sequencing values: every reading made from per-CpG counts runs (the Deconvolver, regions, the globes, the residual sky). The readings that need whole molecules (the maintenance error by the counter, coupling, run lengths, reading by origin) are not computed, because the file keeps no molecule linkage, and the bundle says so. A bedGraph of levels carries no read counts and is read as LEVEL_N reads per CpG, flagged.

Array platforms. EPIC v1, EPIC v2 and 450K arrays are all read. The earlier chain refused every array but EPIC v1, because its whole-sample entropy reading was tared to an EPIC v1 neutrophil reference; that reading is retired here, and every array reading reads the array atlas v2.1 by site name, so each array is read on the sites it carries and the bundle records them under platform_coverage. An EPIC v2 pair passes the same detection gate as EPIC v1: pOOBAH (p <= 0.05 against the array's own out-of-band background) over the probes SeSAMe's quality mask keeps, pass above DETECTION_PASS_FRACTION, borderline from DETECTION_BORDERLINE_FRACTION (intake_thresholds_v2.json); below the borderline the array is quarantined (exit 2). Its control probes (bisulfite conversion, hybridization, extension) are read by methylprep's control decode, whose control addresses EPIC v1 and v2 share (on the GSE286313 pairs EPIC v2 read bisulfite conversion 0.846 against 0.850 for the same DNA on EPIC v1), and graded by the same Stage 0 rules and limits; Stage 0's decision gate then stops a failing array (exit 2).

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

No development options. Every option of the one button has a plain name: the former --dev-X options are --X (68 renamed, under review before the release: each becomes a plain documented option, an internal setting, or is deleted). Before parsing, main() stops a run given an old --dev- name and names its new option, so no recorded command silently changes meaning.

No older sequencing reference by default: the one button no longer sets --seq-ref auto, --seq-level donors or --terr-counted.

Options deleted: --metaa-specific, --metaa-allsites, --plant-region, --v21-cells, --allow-partial-atlas, --v21-conv, --globe-v21, --metaa-curve, --deconv-ref, --seq-variant-mask, --seq-spread and --one-scale, with the code each guarded. No job, workflow or check used them; the readings they switched were earlier diagnostics. An incomplete atlas folder now always stops the run.

Eight more options deleted: --tiles, --regions, --provisional, --genome-globe, --info-sphere, --library-floor, --old-readings and --curve-cal, with the code they guarded (the older the array atlas v2.1 per-cell readings in a mix, the Clustering reading sky, the older globe and information sphere, the whole-genome region globe, the provisional second deconvolution and the calibrator curve). The chain's readings on the sequencing atlas v3 and the law replace them.

One run mode: --commissioned-only and --full-chain are deleted; every reading that applies to the input runs, and one that cannot is recorded with its reason. The array line is always measured over the full width, censored at the bounds, with the prediction on raw values (stage_metaa_atlas LINE_WIDE, LINE_CENSORED, PRED_RAW set at the start of main); --line-wide, --line-censored and --pred-raw are deleted, and --ruler, which was set and never read, is deleted.

Options of Methylation entropy reading on sequencing deleted, with the code they guarded: the older sequencing reference (--seq-ref, --seq-level, --seq-ref-half, --seq-half-cols, --seq-counted-mix, --seq-donors, --terr-counted, --terr-counts, --terr-sites, --whole-sites, --metaa-sites), the library floors (--floor-class, --floor-equal, --input-floors), the copy process (--seq-copies), the self-calibration forms (--seq-self-cal and its seven variants, --seq-end-cal), the rebuilt-atlas folder (--seq-atlas-dir), the array atlas v2.1 presence read (--v21-presence), the diagnosis-only shares and hold-out (--shares, --deconv-drop), the depth weighting (--seq-noise-weight), the no-op --selftare-ii and the retired position reading (--iama-position). The Information Sphere runs on every molecule input without an option. A sequenced sample's cells are scored by Maintenance reading against the law on the sequencing atlas v3.

Options removed with their code: the same-run control tares (--slide-ref-A, --slide-ref-table, --iama-ref-table, --metaa-atlas-ref-A), since IAM's gauge is fixed by the law and needs no control samples; the retired per-site table route (--site-table, --seq-pipeline) with the retired position reading (Stage Q) that only it reached; the earlier atlas v2 (--atlas-v2); --engine; --no-floor-class; and --no-lab-correction (the laboratory correction always applies). The lambda spike-in inputs (--lambda-bam, --lambda-fasta) stay: they feed the conversion meter.

Plasma background read two ways: after the fragment channel, each_cell.separated.background_cross_check sets the separated reading's unexplained loss at all-held CpGs (a fully unmethylated background's share) beside the fragment channel's background at all-bare CpGs.

Identification in Planck's order: on a sequenced sample, after the levels are read at the markers, prepare_v3 masks the markers, reads the calibration line on the axis CpGs and the noise from the read halves (identification_prep); the line is applied to the levels unless the conversion correction from non-CpG calls was applied (that correction already took the offset); the markers' effective calls enter Stage D21's weights.

The candidates' independent witnesses, after each cell's score is read and before the mixture's maintenance: for every called cell, its birthmarks stacked with brilliance weights (atlas_layers.identifier_stack, z >= 2), its own unique runs (its molecules' share at least 2 standard errors above 0, held and bare), and LAWPRINT naming its type (law_fingerprint.consistent_with_type). A cell two witnesses speak against is not confirmed: each_cell.cells[cell].confirmed = False and its separated score's status NOT_CONFIRMED. The record is candidate_witnesses. The laboratory-split maps calibrate the laboratory term for the sample as a whole.

More witnesses: each called cell is also read by the ILC matched filter with brilliance weights (deconv_tools filter_share at least 2 SE), the tools' stack (stack_z >= 2), its molecules read by origin (read_share at least 2 SE) and, when the fragment channel ran, its read-level assignment; candidate_witnesses carries each and the cell's reliability by injection. The separated score takes the calibration line's unmethylated admixture as its background part.

The second method's agreement is one more witness for each called cell (second_method_gls).

When the calibration line is applied, the markers' effective calls are put on the calibrated scale as well (counts_on_line: n b^2).

Sibling markers and molecule assignment as witnesses. For two called cells of one lineage, the fragment channel classes each molecule between them at the markers that separate them most (fragment_channel.siblings); the witness supports a cell when its own side's fraction of the classed molecules is at least 2 standard errors above 0. The read-level assignment (each molecule's posterior over the present cells) supports a cell when its assigned share is at least 2 binomial standard errors above 0 over the molecules assigned. (The assignment witness read a field the record does not carry until this date, so it never fired.)

The sequencing call is kept as a function of its reference (_d21_call). When a called cell is not needed (stage_witnesses.needed), the call is refitted once without it (the unknown-cell column takes its share) and every reading that uses the shares (the Deconvolver's tools, the Sphere, each cell's score, the witnesses) is read again; cell_shares.refit records the cells dropped, the rule and the first call.

The refit record (cell_shares.refit) is written on every run: when every called cell is needed it records an empty list and the rule, so the report states that no cell was refitted out.

### run_sample.py::main._panel
Turns `--cell-panel` into the IAM-Deconvolver's panel: nothing for `blood` (its six commissioned cells), every the array atlas v2.1 cell type for
`atlas`, or the named cells, refusing any name the atlas does not hold.

### run_sample.py::main._stopped
True when an intake record's status begins with QUARANTINE. Intake checks it after every step, so a quarantine ends intake at its
cause. Without it a later step overwrote the status, and the verdict named a downstream symptom (seen: an array-type
mismatch was reported as a detection failure).

### run_sample.py::main._ctx
Builds the comparison record Stage 12b needs from a draw: the identifier hash, the array type and the calibration pipeline.

[Contents](README.md) · [Previous](DC_05_sex_and_the_x_chromosome_in_every_instrument.md) · [Next](DC_07_2_stage_0_intake.md)
