[Contents](../IAMCell_Instrument_Handbook.md#contents)



<a id="part-7"></a>
# 7. Running IAMCell

<a id="sec-running"></a>
## 7.1 Running IAMCell

How to run the instrument: getting the atlas, what to feed it, what happens during a run, how to read what comes out, and how to check the instrument yourself.

### Getting started

<a id="run-fetch_atlas_v3"></a>
#### Getting the sequencing atlas v3 in one command

Getting the sequencing atlas. A sequenced sample is read on the whole the sequencing atlas v3 (Zenodo 10.5281/zenodo.25001829; 14 archives, about 26 GB unpacked). Fetch it with one command, `python3 IAMCell_Instrument/atlas/tools/fetch_atlas_v3.py ATLAS_FOLDER`, then set IAMCELL_ATLAS=ATLAS_FOLDER. The tool checks every archive against the record's SHA256SUMS.txt, unpacks it in the layout the chain reads and deletes the archive to save disk. If a run stops, starting it again skips the archives already unpacked. It finishes by running the chain's atlas door and says 'the sequencing atlas v3 checked' only when every data file is present. The one button will not read a sequenced sample on a partial copy: it stops with ATLAS_INCOMPLETE and names the archives to fetch. Array samples need only the array atlas v2.1, which is in the repository.

<a id="run-atlas_v3"></a>
#### The sequencing atlas v3: download, unpack, point the chain at it

The IAMCell atlas v3 is the reference every reading on the law uses for identity: where each of 74 cell types keeps each CpG. IAM's Law gives the scale. Before a run, download the atlas (Zenodo record, or the copy on your own disk), unpack it into one folder, and set IAMCELL_ATLAS to that folder, for example export IAMCELL_ATLAS=/Volumes/IAM_SSD/Atlas_IAMCell_v3. Unpack the tier-0 archive and manifest.csv into the folder (tar -xf Atlas_IAMCell_v3_tier0.tar -C FOLDER), and each tier-1 layer archive into FOLDER/tier1 (tar -xf Atlas_IAMCell_v3_tier1_law_level.tar -C FOLDER/tier1); a layer unpacked at the folder's top level is found too. You may unpack only the tier-1 layers your readings need (the one button reads cls, law_level, m, n and sites); the run names any layer it could not find. Every file is checked against the atlas's manifest before it is read, and the report's reference block shows the atlas, the files checked and anything refused. If a file is refused, download that file again; never edit atlas files.

<a id="run-alignment"></a>
#### Reproducible alignment from raw reads

When the chain starts from raw sequencing reads, the alignment is reproducible to the byte: the same reads give the same molecule file on any computer, with any number of processor cores. The aligner is run with a fixed batch size, so its estimate of each read pair's spacing no longer depends on how many cores the machine has.

You do not set anything. If you repeat a reading from the same raw reads, expect identical molecule files; if yours differ, check first that the raw reads are the same (the chain records a checksum of both read files before alignment) and that the same aligner version (bwa-meth 0.2.0) was used.

<a id="run-inputs_references"></a>
#### What the chain can read, and every file it reads

Every input the one button takes is printed by `python3 MethylPhys_Interface/run_sample.py --help`, generated from the same table on the project record as this Handbook: sample data (IDAT pairs, beta tables, molecule files, aligned reads, coverage files, GEO samples), information about the sample, an earlier sample of the same person, outputs, run controls, measurements by role, and the builders.

Every reference file the chain reads is listed with its sha256 in `reference_manifest.json`; the one button checks them before it reads a sample and refuses the sample when a file differs. The sequencing atlas v3 is checked against its published checksums the same way. Part 3 of this Handbook describes each reference and how it was built.

A commit is refused if an option is missing from that table, if its help text differs, or if a reference file was added or changed without its row.

<a id="run-coverage_input"></a>
#### Coverage files: Bismark .cov, CpG tables and bedGraphs

A per-CpG methylation file (Bismark coverage, a CpG table, or a bedGraph of levels) is read with `--coverage FILE`, adding `--genome hg38` when its positions are on GRCh38. The chain writes it onto its own CpG numbering and runs every reading made from per-CpG counts. Readings that need whole molecules are not available from such a file and the report says so; for those, give the molecules (`--pat`) or the aligned reads (`--bam`).

### During a run

<a id="run-sex_meters"></a>
#### Sample sex first; the conversion and miscall meters

The first block of every bundle is the sample's sex, read from its own molecules, with the sex given in the sample record and whether they agree. A disagreement is flagged for the operator to check the sample record; the run continues. The non-conversion (CpH, and lambda when the spike-in is present) and T>C miscall meters are printed with the intake checks; each is verified on a planted alignment file by the check W_METERS.

<a id="run-a12_shape_range"></a>
#### Sample shape and the law's tested range

Sample shape and the law's tested range. Every sequenced sample prints two flags beside the maintenance error rate (observed / law); neither stops the reading. The shape flag compares the lowest tenth of the sample's 2,000-CpG tiles with the lowest seen among the reference libraries of its cell type (measured). The range flag says whether the sample's loose share and domain looseness lie inside the range on which the derived law was tested (0.05 to 0.30); outside it, the maintenance error rate is still read on the law and the note is printed.

<a id="run-pass_cache"></a>
#### Long reads: keeping the molecule passes through a restart

A whole-genome read can run for an hour or more. To keep a reclaimed or stopped machine from losing that work, set IAM_PASS_CACHE to a folder before the one button runs, and copy that folder to storage while it runs. Each molecule pass is stored there as soon as it finishes; when the same file is read again by the same code, the stored passes are used and only the rest is computed. The bundle's pipeline_prefetch record says which passes came from the cache. A different file or a changed chain never reuses a stored pass.

<a id="run-stop_bundle"></a>
#### When a run stops: the stop bundle and its reasons

Every run leaves a bundle, including a run that stops. A stopped run's bundle has status STOPPED and lists every reason it stopped, each with the value measured, the limit, where the limit comes from, what it means and what to do. Exit code 2 means the sample's own data failed a check; exit code 3 means the machine (memory, disk, a missing tool), not the sample. Read the reasons before rerunning; a stopped sample is recorded, never discarded silently.

<a id="run-bundle_sections"></a>
#### The bundle: one named section per reading

Every reading of the one button is a named section of the bundle: A reading that cannot run on the input is recorded in its own section with status NOT_RUN and the reason. The readings table (sop/INPUTS_AND_REFERENCES.md and the instrument database) names each reading's bundle key.

<a id="run-public_names"></a>
#### Bundle section names

Bundle section names. A sequenced sample's bundle carries the molecule counter's readings under maintenance and the file and sex checks under sequencing_intake; an array's entropy ratio and departure clustering are under entropy_ratio_array and departure_clustering_array. The IAMRCell readings file names each reading's place in the bundle (its chain key) by these names.

### Checking the instrument

<a id="run-public_wording"></a>
#### Wording on every page: values only, no status labels

Every page, table and bundle the one button writes passes one wording filter last (public_wording.py, in the chain itself, so it needs nothing outside the repository). No reading is labeled by status: IAMCell is released before peer review, and each reading stands with its value, its uncertainty, its operating range (k = 2) and its measured limits, for readers to judge by their own rules. Where two readings of one quantity are printed side by side, each is named by what it reads: the maintenance error rate (self-reference) beside the maintenance error rate on the law, methylation entropy against the atlas beside the entropy ratio on the law, and the Clustering reading beside the Globe's clustering. The reference is always the law's, so the reports call the atlas's cells purified reference cells. The filter changes wording only: every value, number, file path and uncertainty is printed as the chain computed it. The bundle records how many barred words were left after the filter (public_wording.leftover).

### Reading the results

<a id="run-results_report"></a>
#### The sample's results report

Every run of the one button writes, beside its bundle, the sample's results report (<run>_results.html, one self-contained file). It is built from the bundle only, by IAMCell_Instrument/chain/interface/report_hb.py, and computes nothing: every number is the chain's own.

What it holds, in order:
1. The sample's details and route (sequencing or array), the chain commit and the reference checksums.
2. Contents: every result IAMCell reports (the 396 of report_catalog.json, the Handbook's 'Everything IAMCell reports'), listed under its kind and route family, each clickable.
3. Every result at a glance: one row per result with its value, standard error, operating range and what this sample shows, each linked to its entry.
4. The Globe and the Information Sphere, as pictures and in the webpage's viewers, from the run's own map and layers files.
5. One entry per result, in the Handbook's order and with its Handbook link and equation: read on this sample (value, standard error, 95 % interval, tables, composition bars), not assessed on this run (with the run's own reason), or a result of the other route.

Readings on the law's scale (1 = the law's point) carry the gauge (the floor, 1 and the full surface, from the law module) and two operating ranges at k = 2: against the law, 2 sqrt(u^2 + W^2); against the same person's earlier sample, 2 sqrt(u^2 + (5/6) W^2 (1 + 1/K)) with K = 1, where the person's sixth cancels. How the 1 and the ranges are set is in the section 'How the reference point 1 is set'. A reading outside its range is an exceedance: re-checked and monitored, never a diagnosis.

The report refuses to finish if any catalog result has no place. The planted check W_REPORT_PLACES builds a small bundle and passes only if every result is placed, a reading planted at 1 reads inside its range, one at 1.30 reads as an exceedance right of 1, the same-person band is wider than the band against the law for two samples, and per-cell fields resolve under every cell's name.

**Layout.** The report opens with its main pages, in the order a reviewer reads a methylation report, from report_layout.json (shipped with the chain; report_front.py draws them):
0. A summary page: the sample and the run (sex read from the DNA), the cells found, each cell type's scores, whole-sample readings outside their range, the strongest regions.
1. Identification: composition with 95 % intervals and the plasma background read three ways; the evidence table (one row per called cell, one column per tool, grouped by evidence family: the same markers with a different method; different CpGs; different physics; then reliability and the verdict); the model's checks.
2. Scores on IAM's Law: the scale printed once; each cell type side by side; the whole sample by enzyme and process (maintenance, de novo writing, active erasure, the restore balance and hemi-methylation, entropy), each reading with its SE, the law's value, its operating range and the field's term.
3. Where along the genome: genome-wide structure; the regions table (locus, gene, feature, site class, direction, effect, z, q, the tools that flag it) under a chromosome track; region families (the mitotic clock, copy timing).
4. The Information Sphere as a table.
5. Quality and calibration, every quantity measured more than once side by side (the calibration line before and after the call; phi at the markers, on all units, and in the fit).
6. Fragments (aligned reads only).
Everything else, every result in full, and the Globe and Sphere pictures follow as the appendix. The report needs only the run's own files and the two lists shipped with the chain; it reads nothing else.

Every value in the report states its uncertainty: the chain's SE or 95 % interval; or, where none applies, that it is derived from physics (exact), a count, or itself the uncertainty of another reading; a measured reading printed without an SE says so. A result with no value says whether it was not written by the run or written without a value, with the reason the chain gives. The report is audited line by line on finished samples: each result's value against the record, its uncertainty, the two k = 2 bands and the gauge for readings on the scale around 1, its table or chart, its place in the report plan and on the page, and the identification table's row for every called cell.

<a id="run-one_share_source"></a>
#### One set of shares; per-cell scores only for detected cells

Check `shares_source` on the Information Sphere record. It names the Deconvolver's share stage. If it reports NOT_RUN for lack of shares, look at the `cell_shares` block for the reason. In `each_cell`, a cell appears with a maintenance error rate and a de novo rate only when it is detected. A cell with a small share and an interval that reaches 0 is never given a gauge reading, because its molecules are too few to place it on the law.

<a id="run-uxm_state_shares"></a>
#### U/X/M molecule fractions: classified and law-state shares

The U/X/M molecule fractions are given twice. The classified shares say how many molecules were assigned to each of the law's three states by their most likely state. The state shares (uxm.state_shares) correct those for the law's own misclassification at each molecule length, so they estimate how many molecules truly sit unmethylated, held, or at equal odds. Report the state shares as the reading; the classified shares are kept for comparison with fragment-level tools that classify by thresholds.

<a id="run-within_person"></a>
#### Within the person: each cell against the person's own cells, the shared offset, and change between two samples

When the Deconvolver finds two or more cells in a sample and each has a per-cell score, the button also reads every cell against the person's own other cells and checks whether all cells moved together (bundle key each_cell.within_person). Read an organ as departing only when its line says "departs above (or below) the person's own cells". If the shared-offset line says the whole sample moved, look first at the laboratory and handling records of that sample before reading any organ. For two samples of the same person, run `python3 stage_within_person.py EARLIER_bundle.json LATER_bundle.json` on the two bundles the button wrote; both samples must come from the same laboratory and the same chain version. Every width comes from the law module (the person share 1/6 and the measured person-to-person width); nothing is set by hand.

### Checking the instrument

<a id="run-run_checks"></a>
#### Running every planted check in parallel

Every planted check can be run in parallel. `tools/run_checks.py --names W1,W2,...` runs the named checks, each in its own process with a time limit, and writes one line per check (PASS, FAIL, TIMEOUT, ERROR, or NEEDS_ATLAS for a check that needs the full the sequencing atlas v3 on its machine). The check fan-out gives each batch of a few checks its own GitHub machine, all at once, on the branch's own code, and gathers every machine's lines into one table. Checks marked NEEDS_ATLAS are run on a machine that holds the atlas. The lines are the same as one machine running every check in turn.

<a id="run-accuracy_proof"></a>
#### How every route was proven before release, and the limits it found

Before the chain was released, every route was run from the one button on a cloud machine, at the released code, and each report was graded by a separate referee program against what is independently known about the sample. No route was accepted on the evidence that its pages printed; each was accepted only when its numbers agreed with the known answer.

**What the referee checks.** For every sample it checks that:

- the run finished without a stop;
- the sequencing known answers give the same shares and readings, cell by cell, as the reference bundles kept for them (timing and memory aside);
- a purified or sorted sample reads its own cell as the main cell;
- whole blood reads blood cells, and plasma cell-free DNA reads the blood and organ cells expected in plasma;
- the sex read from the sample's own X and Y signal matches the depositor's record;
- the depth rule reports the sample's depth and withholds only what its floors say;
- a cell whose 95 % interval includes zero is marked as not distinguished from absent.

Every page of every report is then photographed and read, so that what a researcher sees is checked as well as what the bundle holds.

**Progenitor cells are not identifiable on arrays.** The atlas holds six bone-marrow progenitor columns (HSC, MPP, L-MPP, CMP, GMP, MEP). On methylation arrays they were tested on 36 known answers and 18 blood samples with progenitor DNA planted at known shares. With the six columns in the call, 16 of the 36 known answers read a progenitor share above 2 % (up to 24 %) where none was present, and the planted progenitor DNA at 5 % and 10 % read as zero. Gating the columns on their own markers, or on both sides, did not recover them and lost true cells. Without the six columns, no known answer read a false progenitor share and the error in the family shares fell from 0.069 to 0.055. The array's probes do not separate these cells from their mature descendants, so arrays are read without the six columns and the report says so beside the cell shares. Sequencing keeps them, because the molecules separate them.

**Blood is read on the six-cell blood reference.** When every cell found at 1 % or more belongs to the blood families (marrow progenitors included), the headline shares and the per-cell readings come from the six-cell blood reference, which was commissioned on blood with known counts. The call over every atlas cell is shown beside it. The two calls can differ on blood; the six-cell reference is the one tested against blood with known cell counts, so it carries the headline.

**Sex on EPIC v2 arrays.** When the intake record gives no sex, the sex is read by the same rule as on the earlier arrays: the median log2 signal of the chrY probes minus that of the chrX probes, female below −2. On EPIC v2 the rule reads only the probes the calibration's quality mask keeps, because the masked probes cross-hybridize to other chromosomes. On 8 female and 6 male EPIC v2 arrays of known sex the kept probes read −4.47 to −4.14 for the females and −0.11 to +0.02 for the males; read over all probes, every female fell past the cutoff. The calibration's own sex model has no EPIC v2 form in the release used, so it is not used. On EPIC v2 the dye correction is the linear one: the non-linear correction does not run in that release, and the report names the correction used.

**Depth on aligned reads.** The depth rule reads the sample's depth from the molecules counted at intake, so a low-depth sample (for example plasma cell-free DNA near one read per site) is told its depth and has withheld only the readings its floors cannot support.

**Close relatives in the atlas.** Some cell types are close relatives in the atlas, such as the two kidney endothelia, or CD4 T cells and their subsets. On a purified sample the fit can place a few percent of the main cell on its relative, and resampling the markers moves share between the two, so the resampled 95 % range can sit off the fitted share. The family's total is firm. Across the proof, 10 of 95 shares of 1 % or more fell outside their own range, all on purified samples (for example kidney tubular endothelium 0.917 with a range of 0.733 to 0.791, and its relative 0.070 with 0.133 to 0.183; the two halves of the markers read 0.919 and 0.064 to 0.074). The report marks each such cell as not resolved from its close relatives, beside its range.

**Count tables need the CpG dictionary.** A Bismark coverage file, a CpG table or a bedGraph gives positions, not the molecules' CpG numbering, so the chain needs the hg19 CpG dictionary (CpG.bed.gz, given with `--cpg-bed` or `IAM_CPG_BED`) to place each count. Without it the run stops with that reason. With it, the three count-table formats of one purified kidney sample each read the sample's own cell as the main cell, at 0.828 with 0.172 on its close relative, where the molecule file reads 0.917 and 0.070: a count table carries no single molecules, so the call between close relatives is less sharp. This is a measured limit of the count-table route; the cell family is the same on every route.

**An aligned BAM alone.** Which cells are present and every reading on IAM's Law need the molecule file. An aligned BAM given without it is refused with a message that names the molecule file, unless only the maintenance count is asked for; given with it, the BAM supplies the fragment readings.

**Cells not distinguished from absent.** A share whose 95 % interval reaches zero is printed with the words "Not distinguished from absent" in the cell table and in the glance line, so a small share is never read as a found cell.

**The whole-sample Information Sphere reading on mixtures is a measured limit.** Cell-free DNA mixtures were planted from sorted cells of known identity, at depths from half a read per site to full depth, and the whole-sample reading of the held fraction against IAM's Law was read three ways: with the chain's mask of the found cells, with no mask, and with the planted cells fixed at their known shares. The mask finds the planted cells correctly. In six mixtures (two cell compositions, each at half a read per site, one read per site and full depth), its whole-sample reading agreed with the reading from the planted cells within two standard errors in one, the two-cell mixture at full depth (0.942 ± 0.003 against 0.949 ± 0.003). In the other five it read high by 0.045 to 0.19, most at low depth, and the three-cell mixture was still 0.045 high at full depth (0.977 ± 0.004 against 0.932 ± 0.004). With no mask the reading sat low in every mixture. The whole-sample reading of a mixture is therefore reported with this offset stated beside it, and closing the gap is an open problem. The per-cell readings of the cells found in a mixture are a separate measurement and are not affected.

**Every measured reading carries its uncertainty.** Each reading the chain measures is printed with its standard error. A rate takes the binomial error on its own chances, widened by the run's copy overdispersion (the agreement of the sample's two read halves, squared); a fitted line takes the fit's covariance with each bin weighted by its counts; a quantity built from others carries their errors to first order; a percentile takes a bootstrap over tiles; a clustering ratio takes its spread over the shuffles that define it. These errors were checked against the scatter of the same readings across independent subsamples of one library at three depths: each lies within the range expected from that many subsamples, and where they differ they err wide (the coupling of neighboring losses and the run excesses most), never narrow.

**Results of the other route.** When a sample is read by more than one route, the other route's results are listed by kind under their own heading, so the two are never mixed in one table.

<a id="run-chain_trace"></a>
#### The chain map: tracing the one button route by route

The chain map is made by running the one button under tools/chain_trace.py on one sample of each route (specimen and input format): python3 tools/chain_trace.py --trace-dir DIR -- <the run_sample.py options>. The tracer only watches. It records every chain function in the order first called, with its caller; every file opened or looked for, with the function responsible; every outside program; every printed line; and every bundle section with its status and reason. trace.json is the input of the map and the flowchart.



[Back to contents](../IAMCell_Instrument_Handbook.md#contents)
