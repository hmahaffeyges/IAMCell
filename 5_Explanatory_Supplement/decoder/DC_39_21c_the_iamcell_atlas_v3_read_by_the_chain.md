[Contents](README.md) · [Previous](DC_38_21b_the_iamcell_atlas_v3_how_to_rebuild_ever.md) · [Next](DC_40_the_planted_checks_registered_in.md)

## 21c. The IAMCell atlas v3, read by the chain: `stage_iamcell_atlas.py`
The atlas v3 (the sequencing atlas v3, 28,217,448 CpGs, 74 cell types, 13 layers; published as a Zenodo record and copied to a researcher's own disk) is too large for the repository, so the chain reads it from one folder named by the environment variable IAMCELL_ATLAS: the unpacked atlas with its README.md, manifest.csv, tier0/ and tier1/. Nothing is fetched behind the operator's back. Every file is checked against the manifest before a reading uses it (size always; sha256 the first time a run opens it), and the reference door prints the result in the bundle's reference block. When the folder is absent the stages that need v3 say so; no reading falls back silently to an older atlas. How each layer was built is section 21b.

### stage_iamcell_atlas.py::root
Returns the atlas folder: the path given, else IAMCELL_ATLAS; nothing when neither holds a manifest.csv (the atlas is then 'not available', and the bundle says so).

### stage_iamcell_atlas.py::manifest
Reads manifest.csv (written by the package step, Decoder 21b): for every file its bytes, sha256, rows and first and last CpG index.

### stage_iamcell_atlas.py::_sha
The sha256 of one file, read in 4 MB pieces.

### stage_iamcell_atlas.py::checked
The full path of one atlas file after its check: present, listed in the manifest, the right size, and (once per run) the right sha256. A file that fails raises an error naming the file and the reason, and nothing is read from it. Planted check (wiring edit): a one-bit change in a law-level file is refused.

### stage_iamcell_atlas.py::door
The reference door's check for the sequencing atlas v3: every file in the atlas's manifest must be present with its recorded size (each file's sha256 is checked when a stage reads it). Files under `chrdone/` (`BUILD_MARKERS`) are the atlas build's per-chromosome progress markers. They are listed in the manifest, but no published archive carries them and no stage reads them, so their absence does not make a copy partial. Returns ok (no file of the wrong size), the number of files, the number missing, any files of the wrong size, and the state: checked, partial copy (data files missing) or refused (a file of the wrong size).

When data files are missing, the door names the archives that carry them (archive_of) and gives the fetch command (FETCH_COMMAND): The command printed whenever the atlas is missing or incomplete: `python3 IAMCell_Instrument/atlas/tools/fetch_atlas_v3.py ATLAS_FOLDER`, then set IAMCELL_ATLAS to that folder.

### stage_iamcell_atlas.py::cells
The atlas's 74 cell names, which are the column names of every tier-1 layer, from tier0/dictionary.json.

### stage_iamcell_atlas.py::layer
One layer on one chromosome as a table (cpg, pos and the cells asked for). With a CpG index range, only the row groups holding it are read (row groups of 250,000 CpGs), so a stage that needs a region never loads a whole chromosome.

### stage_iamcell_atlas.py::tier0
The checked path of one tier-0 file (the dictionary, the per-cell reference percell_ref_v3.npz, runs, loose domains, the Information Sphere's unit tables, the laboratory-split map).

### stage_iamcell_atlas.py::_where
Where an atlas file is on disk: FOLDER/<relative path>, or for a tier-1 layer FOLDER/<layer>/<file>, because the published layer archives unpack without the tier1 folder. The file found is checked against the manifest the same way in either place (wire_checks W1 reads both).

### stage_iamcell_atlas.py::archive_of
Names the published archive that carries a given manifest file of the sequencing atlas v3: files under tier0/ come in Atlas_IAMCell_v3_tier0.tar, and files under tier1/<layer>/ come in Atlas_IAMCell_v3_tier1_<layer>.tar. The door uses it to tell the user exactly which archives a partial copy is missing.

### stage_iamcell_atlas.py::_cpgnum
A CpG number from the atlas manifest as an integer string: '12.0' and '12' both give '12', an empty field gives None. The published manifest writes some CpG ranges in float format; reading them with int() stopped the identification calibration line on the full atlas (a known-answer run recorded the line as NOT_AVAILABLE with that error).

### run_sample.py::main._cnt_v3
The per-CpG count for the Deconvolver's v3 levels when the side-by-side pass was not started: the Information Sphere's counter (count_pat_cpg) on the identity map, summed into the sphere's pixels, returned with the per-CpG arrays under _cpg so the Information Sphere takes the same counts (stage_prefetch.share).

### run_sample.py::_maintenance_block
Added. Called once in `main()`, after every stage that writes the maintenance block and the Information Sphere have run and before the report is built. It replaces `o['iam_a']` with `stage_law_expect.maintenance_block(o['iam_a'], control-free record)`. The bundle key `iam_a` keeps its name because the IAMRCell gatherer's paths (`iam_a.count.*`, `iam_a.sites.*`, `iam_a.loose_share`) point to it. The key is never printed.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### run_sample.py::_summary_line
Added. Builds the run's one summary line. For sequencing it gives the main cell, the maintenance error rate with its standard error and state, and the Locator's places. For arrays it names the array stage's numbers by what they read (entropy ratio at the neutrophil identity sites, clustering ratio, same-run tare) without that stage's state word, then the maintenance error rate when a sequencing block exists. No retired instrument name or "healthy" appears in either branch.

### run_sample.py::_public_names
Writes every bundle section under the name of what it reads. The renames come from PUBLIC_NAMES, following IAM-Web's reading families: iam_a_intake becomes sequencing_intake, iam_a (the molecule counter's block of conversion, T>C, steady-state maintenance error, clock, timing and loose share) becomes maintenance, and on arrays met_a becomes entropy_ratio_array and met_a_cscore becomes departure_clustering_array. Sections keep their order. The step runs once, after the report is built from the run's record and before the readings are gathered, so the IAMRCell readings file's chain keys use the public names. Inside the run the older working names stay. Returns the renames made; a second pass changes nothing.

### run_sample.py::_conv_of
The bisulfite non-conversion rate measured where no cell writes, when the input carries it: non-CpG cytosines (count.conv_fail), else the lambda spike-in, else the plastid. None on a .pat file.

### run_sample.py::_stop_bundle
A run that stops writes a bundle. When the one button exits with code 2 (the sample's own data failed a check: intake, coverage, platform, calibration) or 3 (the machine), and no bundle was written yet, it writes one at the bundle path with status STOPPED, the exit code, who stopped it (the sample or the machine), every reason as Stage 0 prints them (check, value measured, limit, where the limit comes from, what it means, what to do), the intake record, the command and the chain commit. --no-bundle writes none. Planted check W_STOP_BUNDLE: a damaged IDAT pair stops with code 2 and leaves that bundle.

### run_sample.py::_bg_line
Stage 7: the unmethylated admixture the calibration line measured (1 - b, when at least 2 standard errors above 0) and the bare axis's law level, given to the separated score as its known background part; nothing when the line was not applied.

### run_sample.py::main, the array per-cell readings
On an array sample, every cell the Deconvolver finds is scored against its own the array atlas v2.1 reference: the self-tare maps the array's values (Stage T step 1), stage_metaa_atlas.read_in_mix reads each found cell's methylation entropy at its identity sites in the sample's own shares, cell_prediction gives each cell the array's own healthy prediction, and cscore_in_mix with cscore_limits gives each cell's clustering reading and its limit. The rows feed cells_found, the sample's result cell by cell. Runs by default on every array whose specimen the atlas covers; sequenced samples are read by methylation_entropy.each_cell instead.

In the code: inside main(), under the array-only test (the sequencing route is refused there, guarded by wire_checks_decisions.py), the call `stage_metaa_atlas.read_in_mix` writing bundle key met_a_each_cell.
### stage_atlas_layers.py::mask_bits
The mask bits as {bit: name} (the atlas dictionary's, plus bit 64 'ENCODE Blacklist v2 (problematic regions)' when the chain's list is present) and the bits set aside from every per-CpG law reading: chrX, chrY, chrM, allelic candidates and the blacklist regions.

### stage_atlas_layers.py::mask_index
Per CpG index the mask bits of the atlas v3 sites (the dictionary's bits: chrX, chrY, chrM, allelic candidate, all-bare, array-visible), every chromosome the manifest lists; plus the chain's own bit 64 for every CpG whose hg19 position lies inside an ENCODE Blacklist v2 region, read from the sites layer's positions.

### stage_atlas_layers.py::set_aside_calls
Reads the sample's per-CpG calls (both read halves) and the mask index. Output: `atlas_layers.set_aside.by_bit[<name>] = {bit, cpgs, calls}` and `calls_total`. No law pieces.

### stage_atlas_layers.py::constitutive_background
constitutive_background(Ccpg, r, mk=None, aside=0, shares=None). Decision D7 (AT24). The maintenance error rate at the CpGs every classed atlas cell holds (all-held), against the law's steady-state maintenance error at EACH of those CpGs: EPS_DOMAIN at the CpG's own looseness x and each present cell's own loose share L, mixed in the sample's cell shares and weighted by the sample's own held opportunities. The law's flat steady-state maintenance error is no longer used (cell types differ by layout only). Reading = A_CONTROL_FREE(steady-state maintenance error, that law steady-state maintenance error), on the atlas laboratory's term; operating range from OPERATING_HALFWIDTH with SD_PERSON_LN_HELD (k = 2). Without the sample's shares on dictionary cells with their own L: NOT_ASSESSABLE with the reason. Law pieces: EPS_DOMAIN, EPS_LAB, A_CONTROL_FREE, OPERATING_HALFWIDTH, SD_PERSON_LN_HELD. Output adds law_held_error, law_held_error_as_read, cells (the shares used), looseness_missing.

### stage_atlas_layers.py::identifier_stack
Reads `tier0/identifiers_stable.parquet` columns `cpg, cell, cls, law_level, others_mean, brill10`. These are the identifiers that are stable across persons and have brilliance at 30 calls of at least 1. It also reads the sample's per-CpG methylated calls and calls.
Per cell X it computes the matched filter f = Σ w·sgn(l−o)·(k − n·o) / Σ w·n·|l−o|. Here w = brill10, l = the law's level for X, o = the other cells' mean (measured layout), and k of n are the sample's methylated calls. The counting error comes from Σ w²·n·p(1−p), with p = o + f(l−o).
Output keys under `atlas_layers.identifier_stack.cells[X]`: `stacked_share`, `stacked_share_se`, `stacked_share_over_se`, `S_X` (Σ w·k, the row's weighted written calls), `S_X_without_cell` (Σ w·n·o), `identifiers`, `identifiers_covered`, `calls`; also `identifiers_left_out`. No law constant enters: the law appears only through the layer law_level.
Credit: signal stacking (galaxy and CMB stacking), the matched filter, and marker effect size (Loyfer et al. 2023).

Background. At each identifier of cell X, the expected level without X is what this sample's other cells give there: their law levels weighted by the Deconvolver's shares, renormalized without X (the same reference the Deconvolver's stack_z uses). The atlas's others_mean, an unweighted mean over every other cell type, is used only where that cannot be formed, and the record counts identifiers on each (identifiers_on_the_sample_background, identifiers_on_others_mean). On a mixture whose background is not that mean, the old reference read an absent cell at -0.33; the planted check W_STACK_MIX reads it at 0.

### stage_atlas_layers.py::sum_factor
Pure function. Takes {lag: correlation} and n, and returns 1 + 2 Σ_{k<n} (1 − k/n) ρ(k). This is the person variance of a sum over n consecutive CpGs divided by n times the per-CpG person variance. Between measured lags, ρ takes the value at the nearer measured lag below. Beyond the last lag (100 CpGs) it keeps the value at 100.

### stage_atlas_layers.py::person_covariance
Reads `tier0/dictionary.json`, `cells[*].person_covariance_by_lag`, with lags 1, 2, 5, 10, 25, 50 and 100 CpGs. These were built by `atlas_complete.py` P3 from noise map 1 (d1), with the counting part c1 removed on the diagonal. Measured by role.
Output under `atlas_layers.person_covariance.cells[X]`: `correlation_by_lag`, and `sum_factor_at_pixel` at the chain's block size (`pixel_cpgs`). Cells without donor halves have `measured` = False.
Credit: CMB noise covariance. Note: the tier-1 layers c1 and c2 are NOT this covariance. c1 is the counting part of the donor-half difference d1, [pA(1−pA)/(nA−1) + pB(1−pB)/(nB−1)]/4. c2 is the exact hypergeometric counting variance of the read-half difference d2, Var(pA−pB)/4.

### stage_atlas_layers.py::noise_source
Changed: the libraries whose donor halves decide a cell's person-variance source are those purity_rule keeps. Output gains `purity_rule`. A cell whose second half is impure now reads "borrowed".

### stage_atlas_layers.py::lab_split
Reads `tier0/labsplit/labsplit_summary.json`: per cell type `units_ok, mean_z2, mean_z2_held, mean_z2_bare, share_abs_z_gt3, median_d_held, median_d_bare, KA5_held_ln_ratio`, plus `block_mean_z2`, which is not carried. It also reads `tier0/labsplit/labsplit_<cell>.npz` array `z` (per Information Sphere unit, 592,067 units) and the Locator's called places (`o["where"][loss|gain].places[*].unit`).
Output under `atlas_layers.lab_split`: `cell_types` (the summary), `places.rows[*] = {side, unit, z: {cell type: z at the unit}}`. When the map's unit count differs from the sample's pixel count, the output is `places.status` = NOT_ALIGNED. Measured by role: it calibrates the laboratory term.

### stage_atlas_layers.py::read
Changed: adds `purity_rule`, `loose_firm_domains` and `bare_runs` to bundle key `atlas_layers`.

### stage_atlas_layers.py::_dictionary
Reads the atlas v3 dictionary (one entry per cell) through the manifest-checked tier 0.

### stage_atlas_layers.py::rho_at
rho_at(rho, lags). New, decision D9. The person-difference correlation of one cell at CpG lags, from its measured correlation by lag, by sum_factor's rule: between measured lags the nearer measured lag below; below the first measured lag 0. Measured by role.

### stage_atlas_layers.py::correlated_chi2_var
correlated_chi2_var(cpg, S, f, v, rho). New, decision D9. sum_ij R_ij^2 for a chi-square summed over markers whose person differences correlate along the genome: for every pair closer than the largest measured lag, c_ij = sum_g f_g^2 S_ig S_jg rho_g(lag) and R_ij = c_ij / sqrt(v_i v_j). Pairs farther apart than the largest measured lag are taken as uncorrelated (the correlation is measured only out to that lag). Returns (sum_ij R_ij^2, pairs); N when nothing correlates.

### stage_atlas_layers.py::apply_set_aside
apply_set_aside(Ccpg, r=None). New, decision D8. The sex chromosomes, chrM and allelic candidates leave every per-CpG law reading (Information Sphere, Locator, Globe, entropy, unmethylated side), as the atlas-layer readings already did: a 1/2 from an allele is not equal odds. The sample's calls on each mask bit are recorded first (set_aside_calls); then every count array of the per-CpG counter is set to 0 at the set-aside CpGs, in place, after identification by address has read them. Without atlas v3 nothing is changed and the record says why. Output: status, applied, set_aside_from_readings, calls_total, by_bit, cpgs_left_out, and _mask (the per-CpG mask bits, for the atlas-layer readings; not written to the bundle).

Also hands on the set-aside CpGs as a boolean array (_aside) for readings that read molecules directly (the unique-runs per-cell reading).

### stage_atlas_layers.py::_x_at
_x_at(cpgs, cells, r). New, decision D7. The domain looseness x (x250 / 250) of the named cells at the given CpG numbers, from the atlas v3 x250 layer, every chromosome the manifest lists. A CpG without a value takes x = 1 (the law reference's convention) and is counted.

### stage_atlas_layers.py::purity_rule
purity_rule(r, table=None) -> (kept libraries, record). Reads `tier0/libraries.csv` through the atlas manifest (or a given DataFrame). Keeps the libraries with use = 1 and purity >= PURITY_MIN; names every library left out (below the bar or with no purity). When the table has no purity column the rule cannot be checked: status NOT_CHECKED, applied False, the libraries are kept and the record says so (the atlas v3 build itself removed libraries below 0.85, its README). Output under `atlas_layers.purity_rule`: `rule`, `bar`, `status`, `applied`, `libraries_listed`, `libraries_kept`, `libraries_left_out`, `left_out` (library, cell, purity). Used by noise_source and stage_lawprint.type_points.

### stage_atlas_layers.py::_stretches
Pure function. The maximal runs of consecutive True in a genome-ordered flag whose span pos[last] - pos[first] is at least min_bp; returns (first, last) index pairs.

### stage_atlas_layers.py::bare_runs_of
Pure function. Unmethylated runs along one genome-ordered class vector (0 unclassed, 1 held, 2 bare, 3 loose): the bare CpGs between two held or loose CpGs form one run when there are at least RUN_MIN_CPGS (3) of them; unclassed CpGs inside a run are bridged, never at its ends; a held or loose CpG always ends a run (long form 1f.41).

### stage_atlas_layers.py::domains_and_runs
domains_and_runs(Ccpg, r, mk=None, aside=0, shares=None) -> (loose_firm_domains, bare_runs). AT11 and AT12 on the sample. Reads tier1 `x250`, `cls`, `law_level` for the present cells (the Deconvolver's shares on atlas v3 cells with their own L in the dictionary), every chromosome the manifest lists; set-aside CpGs are left out.
Loose and highly methylated domains: the sample's domain looseness x = Σ f_c x_c (x_c = x250 / 250); loose domains are stretches with x > L_STAR = 1/e spanning at least DOMAIN_MIN_BP (100 kb), highly methylated domains x < L_STAR likewise (long form 1f.40: the field's PMDs and HMDs, the boundary the law's own constant). In each kind, at the CpGs every present cell holds: the sample's steady-state maintenance errors over held opportunities (the chain's molecule rule, as the constitutive background) against the law's steady-state maintenance error Σ f_c EPS_DOMAIN(x_c, L_c) weighted by opportunities; reading = A_CONTROL_FREE (atlas laboratory's term), counting error, OPERATING_HALFWIDTH with SD_PERSON_LN_HELD, exceedance. The law expects looser domains to hold less, so both kinds read 1 on the law. Output under `atlas_layers.loose_firm_domains.loose` and `.firm`: `domains`, `cpgs_in_domains`, `held_cpgs_read`, `held_errors`, `held_opportunities`, `maintenance_error_rate`, `law_held_error`, `reading`, `reading_se`, `operating_halfwidth_ln`, `exceedance`.
Unmethylated runs: runs of >= 3 CpGs bare in every present cell (bare_runs_of on the mixture's classes); the sample's methylated calls over calls there against the atlas's law level at those CpGs (STRAY_DOMAIN at each cell's layout) mixed in the shares; reading = observed / law, 1 the law's stray writing, right of 1 less fidelity. The islands meter is not removed here (as the entropy stage reads strays). Output under `atlas_layers.bare_runs`: `runs`, `cpgs`, `methylated_calls`, `calls`, `stray_rate`, `law_stray_rate`, `reading`, `reading_se`. Runs unique to one cell are read per cell by stage_percell_law (bundle key each_cell).
Law pieces: L_STAR, EPS_DOMAIN, A_CONTROL_FREE, OPERATING_HALFWIDTH, SD_PERSON_LN_HELD (all from stage_law_constants).

The unmethylated runs' stray reading removes only the conversion meter (conv); the islands' excess is reported beside it as island_excess and never subtracted.

### stage_atlas_layers.py::_mol_chunks
Yields the counter's qualifying molecules in blocks of MOL_CHUNK (first molecule, last + 1, calls per molecule, each call's CpG number), so a deep library is never expanded call by call at once. Memory only; no physics.

### stage_atlas_layers.py::_call_rows
For one chromosome's CpG numbers (ascending), the molecules keyed to it (first call inside its range, the Information Sphere's rule), their calls per molecule, and each call's row among those CpGs (-1 where the CpG is not a row).

### stage_atlas_layers.py::_whole_in
True for each molecule whose every call lies on a CpG in the given set: the exact expectation is read only on molecules wholly inside the CpGs a reading covers.

### stage_atlas_layers.py::_calls_of
The call indexes, within a block of molecules, of the selected molecules.

### stage_atlas_layers.py::_exact_read
The maintenance reading on a set of molecules: their isolated losses over the counter's exact expectation (stage_law_sphere.exact_sums and exact_ratio, the functions W_EXACT checks), divided by the atlas laboratory's term (A_CONTROL_FREE), with its counting standard error, the operating half-width (OPERATING_HALFWIDTH with the measured person-to-person width) and an exceedance only beyond it: above = less fidelity, below = more fidelity.

### stage_atlas_layers.py::_exact_cells
The present cells matched to the atlas v3 dictionary (share above 0), their shares renormalised; and those at or above the exact mixture's minimum share (stage_law_sphere.EXACT_MIN_SHARE, renormalised), the same rule the Information Sphere uses, so every exact reading mixes the same cells.

### stage_atlas_layers.py::published_tables
Reads the published atlas tables (the release's tier0 tables named in PUBLISHED_TABLES) and returns their row counts, or the rows when asked, so the chain reads the atlas exactly as released rather than a local copy.

### stage_atlas_layers.py::column_calibration_build
The atlas v3 column calibration. Per column: the median of its libraries' maintenance readings on the law (exact expectation,
the law module's laboratory term divided out), its standard uncertainty from the number of libraries and the measured person width
SD_PERSON_LN_HELD, and the flag off the law when |ln median| > 2 u (k = 2). Planted check W_OWED_K17: false flags 0.0447 against 0.0455,
detection 0.984 against the analytic 0.983; the fixed 0.90-1.10 band flagged 0.104 of on-law columns. Values come from the job owed_k17_columns.py.

Once per atlas release: run jobs/owed_k17_columns.py on the per-library exact reads, copy atlas_law_calibration_v3.json into
Runtime Matrices/Atlas_Law_Calibration/, add it to the reference manifest, re-run the release check and one sample through the one button.

### stage_atlas_layers.py::column_calibration
The calibration the one button attaches to every record naming an atlas cell: the atlas v3 file when built, else the earlier atlas's v1 file
labeled as such.

### stage_atlas_layers.py::_u_median
The median of the per-unit values over units with at least one call; the robust center used by the atlas column calibration flag.

### stage_atlas_layers.py::ensure_keys
`ensure_keys(o, why)`. Keys that `read()` wrote are kept exactly as written. When `atlas_layers` is absent (an array sample, or a sample without its molecules as a .pat file), it is written as `dict(status="NOT_RUN", reason=why)` and each of the three keys is written NOT_RUN with the same reason. When `atlas_layers` is present but did not reach a key (the atlas is not available, or a stage error), that key is written NOT_RUN with the stage's own status and reason. Returns `{"atlas_layers.<key>": reason}` for the keys it wrote. It computes nothing and changes no reading.

### stage_atlas_layers.py::_levels_at
Reads the law level of each named cell at given CpG numbers from the atlas's law_level layer. It opens only the chromosome files whose manifest CpG range meets the CpGs asked for, and returns one row per CpG and one column per cell. The identifier stack uses it to form each identifier's background from the cells present in the sample.

### stage_atlas_layers.py::valley_witness
A witness for each called cell (stage 6): the sample's level over the cell's own unique bare valleys (the atlas's runs table: unmethylated runs of at least 5 kb that only this cell keeps unmethylated), where every other cell holds. Present at share f, the cell lowers that level from the held axis's read (the calibration line's held axis in this sample, which carries any background) toward the stray level by about f(held - stray). drop = held read - level, z = drop / its binomial standard error; the witness supports the cell when z >= 2, and the share the drop implies is reported beside it.

### stage_atlas_layers.py::run_places
Each unmethylated run as a place: stray marks observed against the law's stray level mixed in the shares (plus the conversion meter), a counting z, Benjamini-Hochberg at 5 % on the gain side; the 300 strongest runs with chromosome and hg19 span go into the record for the where table. The z is counting only (the person-to-person width and overdispersion are not in it), and the record says so.

### stage_atlas_layers.py::blacklist
Reads the ENCODE Blacklist v2 for hg19 (Runtime Matrices/Mappability_Blacklist/hg19-blacklist.v2.bed.gz; Amemiya, Kundaje and Boyle 2019) as merged, sorted intervals per chromosome (BED, 0-based half-open); None when the file is absent.

### stage_fragments.py::windows
Reads one chromosome's sorted CpG positions (bp). For each CpG it returns the first and one-past-last index of the CpGs within ±83 bp (FRAGMENT_BP 167 // 2), i.e. the CpGs one 167 bp cell-free fragment centered on it can carry together. Geometry only (chromatosome, Lo et al. 2010; Snyder et al. 2016); no law piece. Output: two index arrays.

### stage_fragments.py::window_summary
window_summary(pos_by_chrom, markers_by_chrom=None, published=None, column=None). Decision D20. CpGs per fragment window (the CpGs within +-83 bp, one 167 bp cell-free fragment) and the markers sharing a marker's window. When the atlas v3 sites layer carries its published fragment-window column, the reading is that column and the recomputation from the positions is kept as its check (recomputation_check: CpGs compared, agree_share, both means); otherwise the recomputation is the reading. The record names its source. Established geometry; no law piece.

### stage_fragments.py::fragments_from_bam
Reads an aligned BAM in one pass (no index needed). Keeps each properly paired fragment once (the leftmost mate, TLEN > 0, TLEN ≤ 1000), mapping quality ≥ 30 (DELFI's filter), autosomes only; skips unmapped, secondary, supplementary, duplicate and QC-failed reads. Law pieces: none. Output: {chrom: (start, length)} and the tally {reads, paired, used} (`fragment_channel.fragment_tally`).

### stage_fragments.py::size_profile
Reads the fragments and, when the atlas is there, a looseness lookup at each fragment midpoint. Law piece: `L_STAR` (l* = 1/e) as the split between firm (x ≤ l*) and loose (x > l*) domains. Output keys (`fragment_channel.F1`): `short`, `long`, `ratio`, `ratio_se`, `bins_5mb` (every 5 Mb bin: chrom, start, short, long, ratio), `length_histogram` (counts per bp, 0-1000), `domains` {firm, loose: short, long, ratio, ratio_se; loose_minus_firm, loose_minus_firm_se; unplaced_fragments}. Credit: Cristiano et al. 2019 (DELFI).

Places: bins departing from the genome's other bins (size_places, under F1.places).

### stage_fragments.py::footprint
Reads fragment midpoints and each atlas cell's unique unmethylated run centers (percell_ref_v3, run_kind 2). Per cell: midpoints within ±73 bp (half a core) against the flanks 1000-3000 bp on both sides, per bp; footprint = 1 − center density / flank density, with the Poisson counting error of both counts. Shares by least squares on unique runs (identity design): non-negative footprint over the sum. Law pieces: none (address). Output keys (`fragment_channel.F2`): `cells` {cell: runs, centre_fragments, flank_fragments, footprint, footprint_se, share, share_se}, `centre_bp`, `flank_bp`, `shares_rule`. Credit: Snyder et al. 2016; Doebley et al. 2022 (Griffin).

Places: the per-run center and flank counts are kept and pooled per cell in 1 Mb blocks (footprint_places, under F2.places).

### stage_fragments.py::sharpness
Reads sub-nucleosomal fragments (100-146 bp). Each fragment's end is placed relative to the other end, modulo 10.4 bp; the spread of that phase is the positioning sharpness (smaller = sharper). It is reported overall and in firm and loose domains, split at `L_STAR`. The candidate tie to the law (fuzziness rising with looseness) appears only as `loose_minus_firm_bp`; no law function is called. Output keys (`fragment_channel.F3`): `overall` {fragments, phase_sd_bp, phase_sd_se_bp, phase_concentration}, `domains` {firm, loose, loose_minus_firm_bp, loose_minus_firm_se_bp}. Credit: Schep et al. 2015 (NucleoATAC); Snyder et al. 2016.

### stage_fragments.py::discordance
Reads the footprint shares and the Deconvolver's `cell_shares` rows. For the cells both instruments read, both sets of shares are renormalised over those cells. Δ = footprint share − Deconvolver share. Its standard error combines the footprint's counting error with the Deconvolver's interval (half-width / k, k = 2). Law pieces: none (a cross-check between two meters). Output keys (`fragment_channel.F4`): `cells` {footprint_share, deconvolver_share, delta, delta_se}, `renormalised_over`.

### stage_fragments.py::tables_from_arrays
Works on one chromosome: its atlas classes for every cell, and the domain looseness x250 of the cells present. All-held CpGs are those every cell holds. All-bare CpGs come from the atlas's own list (`percell_ref_v3.allbare`), or else are those every cell keeps bare. For each present cell it gives two levels:
- the per-call unwritten probability at all-held CpGs, q = T ε (per site) and ε = `EPS_DOMAIN`(x, L), through `EPS_LAB` and `stage_law_sphere.loss_of_eps` (framework section 4);
- the stray level at all-bare CpGs, `STRAY_DOMAIN`(x, L, κ).

L and κ are each cell's own values from the atlas dictionary, measured by role; a cell without its own κ takes `KAPPA_POOLED`, flagged by `stage_percell_law.cell_params`. Output: held and bare CpG numbers with their PH and PB arrays (float32).

### stage_fragments.py::merge_tables
Combines the chromosome parts into one lookup by genome-wide CpG number. TYPE marks 1 for all-held and 2 for all-bare; ROW gives each CpG's row in PH or PB (int32).

### stage_fragments.py::atlas_tables
As before (all-held and all-bare tables for the present cells, autosomes, positions), plus decision D20: per chromosome, the published fragment-window column of the sites layer is read when present and returned as published_windows with published_window_column.

### stage_fragments.py::_no_run_prob
A three-state recursion (0, 1 or 2 trailing unwritten calls), vectorized over molecules and cells. It gives the probability of no run of three or more unwritten calls. A zero entry is a break or padding.

### stage_fragments.py::_law_states
The three law states' per-call written probability at the reference point x = l* and the sample's loose share L:
- held: 1 − q, with q = T·`EPS_DOMAIN`(`L_STAR`, L) (per site);
- bare: `STRAY_DOMAIN`(`L_STAR`, L, `KAPPA_POOLED`);
- equal odds: `CEILING_EPS`, the full surface.

### stage_fragments.py::uxm_on_law
Reads the tally of molecules by (calls, written calls). Each molecule with at least `QUAL_MIN_CALLS` calls goes to its most likely law state by binomial likelihood, with no cut-offs. Output keys (`fragment_channel.uxm`):
- `U`, the bare state;
- `M`, the held state;
- `X`, equal odds;
- with `U_se`, `M_se`, `X_se`, `molecules`, `law_levels` and `loose_share`.

### stage_fragments.py::pat_pass
One pass over the `.pat` lines: chromosome, first CpG index, pattern and copies. It collects the following:
- the (calls, written) tally for `uxm`;
- the marker calls of every molecule that touches a Deconvolver v3 marker, for `assignment` and `siblings`;
- the calls at all-bare CpGs (written calls, the law's expected written calls Σ_g f_g s_g,i, and fully written molecules with three or more calls, observed and expected Π s), for `background`;
- the stretches of consecutive called all-held CpGs, for `loss_runs`. The observed count is molecules with "TTT" in a stretch. The expectation is Σ_g f_g P_g(run), from `_no_run_prob` in batches of 20,000.

f_g are the Deconvolver's shares of the present cells. Output keys:

`fragment_channel.loss_runs`:
- `molecules`, `observed`, `law_expected`, `observed_per_million`, `law_expected_per_million`;
- `ratio`, `ratio_se`;
- `state`: within counting (k = 2, Poisson on the law's expectation), exceedance above, or exceedance below.

`fragment_channel.background`:
- `written_calls_per_million`, `law_stray_per_million`, `excess_per_million`, `excess_se_per_million`;
- `fully_written_molecules_per_million`, `law_fully_written_per_million`;
- `whole_fragment_written_share`;
- `term`: the sample's own background, carried as its own term.

### stage_fragments.py::_lineage_groups
Reads the `LINEAGE` and `FAMILY` tables of `stage_0_intake.py` as literals. Importing that module would also load the intake gate's thresholds. It returns the same grouping as `stage_0_intake.lineage_group`.

### stage_fragments.py::_identify
Covers B12 and B14.

B12: each molecule's posterior over the present cells, P(g | calls) ∝ f_g Π μ_g^y (1 − μ_g)^(1 − y). The μ_g are the v3 Deconvolver reference levels, clipped at its sd floor 0.01. Output keys (`fragment_channel.assignment`): `cells` {assigned_molecules, assigned_share, prior_share}, `max_posterior` {p50, p90, p99, p99.9}, `molecules`, `mean_marker_calls`. Each cell's errors, weighted by these posteriors, are scored on the law by `stage_percell_law` (its EM responsibilities).

B14: for every pair of present cells in one lineage group:
- the 50 markers where |μ_g − μ_h| is largest (the reference's per-class count);
- each molecule classed by the sign of its log-likelihood ratio, weighted by its B12 posterior of belonging to the pair.

Output keys (`fragment_channel.siblings.pairs`): {markers, molecules_weighted, classed_first, classed_second, first_fraction, first_fraction_se, deconvolver_first_fraction}.

### stage_fragments.py::channel
As before, without the CpG-density standardization (decision D15: control-built weights, retired), and with the fragment windows read from the published column when present (D20).

What it is not: the channel is the fragment family's dispatcher; it calls no place and computes no detection limit. The per-CpG detection limit at sequencing depth is the Locator's (`stage_where.detection_limit`, per side), the region families' (`stage_where_groups.read`, per set) and the window reader's (`stage_where_shape.read_window`, per window size); each fragment-family reading carries its own counting range at k = 2 instead.

### stage_fragments.py::_classes
The DELFI short (100-150 bp) and long (151-220 bp) classes; short/long ratio with its counting standard error r·√(1/s + 1/l).

### stage_fragments.py::_ratio
The DELFI short (100-150 bp) and long (151-220 bp) classes; short/long ratio with its counting standard error r·√(1/s + 1/l).

### stage_fragments.py::_circ_sd
The circular standard deviation, in bp, of fragment length modulo the 10.4 bp helical repeat: (10.4/2π)·√(−2 ln R), R the mean resultant length; a 20-block jackknife gives its standard error. Needs at least 40 fragments.

### stage_fragments.py::_sharp
The circular standard deviation, in bp, of fragment length modulo the 10.4 bp helical repeat: (10.4/2π)·√(−2 ln R), R the mean resultant length; a 20-block jackknife gives its standard error. Needs at least 40 fragments.

### stage_fragments.py::_shares
- `_shares`: the Deconvolver's `cell_shares` rows with a share above 0.
- `atlas_fragment_maps`: per chromosome, the atlas CpG positions (hg19), the domain looseness x250/250 weighted by the Deconvolver's shares, and every atlas cell's unique unmethylated run centers in bp. When there are no shares, every atlas cell is weighted equally, so no cell is assumed absent.
- `_x_lookup`: the weighted looseness at the atlas CpG nearest each fragment midpoint.

### stage_fragments.py::_x_lookup
- `_shares`: the Deconvolver's `cell_shares` rows with a share above 0.
- `atlas_fragment_maps`: per chromosome, the atlas CpG positions (hg19), the domain looseness x250/250 weighted by the Deconvolver's shares, and every atlas cell's unique unmethylated run centers in bp. When there are no shares, every atlas cell is weighted equally, so no cell is assumed absent.
- `_x_lookup`: the weighted looseness at the atlas CpG nearest each fragment midpoint.

### stage_fragments.py::atlas_fragment_maps
- `_shares`: the Deconvolver's `cell_shares` rows with a share above 0.
- `atlas_fragment_maps`: per chromosome, the atlas CpG positions (hg19), the domain looseness x250/250 weighted by the Deconvolver's shares, and every atlas cell's unique unmethylated run centers in bp. When there are no shares, every atlas cell is weighted equally, so no cell is assumed absent.
- `_x_lookup`: the weighted looseness at the atlas CpG nearest each fragment midpoint.

### stage_fragments.py::_na
A tool's 'not available on this input' record: the tool's field name, the status and the plain reason (for example, fragment length needs a BAM file).

### stage_fragments.py::_r
Rounds a number for the bundle (non-finite values become None).

### stage_fragments.py::pat_pass.flush
Processes the buffered molecules of the molecule-file pass together: the probability each molecule carries no unmethylated run under each cell's law levels, weighted by count, added to the running sums.

### stage_fragments.py::_x_lookup.f
The domain looseness at given CpG positions on one chromosome, taken from the nearest atlas position within the window; NaN where none is close enough.

### stage_fragments.py::published_window_column
published_window_column(names). New, decision D20. The sites layer's fragment-window column, found by name (the first column whose name holds 'frag' or 'window'); None when there is none.

### stage_fragments.py::class_given_state
For a molecule of n calls, the exact probability that the most-likely-state rule assigns it to each class (unmethylated, held, equal odds) given its true law state, summed over every count of written calls k = 0..n with the binomial at the law's three levels. It is the law's own confusion matrix for the classifier: a 10-call molecule at equal odds reads 8 or more marks, or 2 or fewer, about 11 % of the time.

### stage_fragments.py::state_shares
The shares of molecules in each law state, recovered from the classified U/X/M shares by unmixing them through the confusion matrix of class_given_state, weighted by the sample's own molecule lengths; solved on the simplex (non-negative least squares, normalized to 1); standard errors by the delta method from the multinomial counting of the classified shares. The classified shares say how molecules were labeled; the state shares say how many molecules sit in each state of the law. Output key uxm.state_shares (U, M, X with their SE and the confusion matrix).

### stage_fragments.py::deconv_ref_constants
Added. The two values the per-molecule readings take from the Deconvolver's v3 reference, read from its record
`Runtime Matrices/IAMCell_v3/deconv_reference_v3.json` (never typed): `per_class`, the markers per sibling pair (`SIBLING_MARKERS`), and
`sd_floor`, the floor that keeps a marker level off exactly 0 or 1 (`MU_FLOOR`). Without the record both are None; the reference is then
absent too and the readings that use them return NOT_AVAILABLE. Planted check W_FRAG_REF.

### stage_fragments.py::_bh
Benjamini-Hochberg adjusted values (q) for a list of p values.

### stage_fragments.py::footprint_places
Blocks of a cell's unique unmethylated runs where the fragment coverage dips: each cell's runs pooled in 1 Mb blocks (FOOTPRINT_BLOCK_BP), because one run's 121 bp center holds a few fragments at plasma depth; under no dip a fragment midpoint near a run falls in the center window with probability cw / (cw + fw); one-sided binomial p of the pooled center count, Benjamini-Hochberg at 5 %. Each place carries the cell whose runs it holds; a dip at an uncalled cell's runs is a lead to an unnamed tissue. Power rises with depth: at about 3x a 0.56 dip is called in about one block in ten, at about 30x in every block (W_FRAG_PLACES).

### stage_fragments.py::size_places
5 Mb bins whose short-fragment share departs from the genome's other bins: z = (bin share - median share) / sd, sd the larger of the bin's binomial error and the bins' robust spread (1.4826 x MAD), so the person's own spread across the genome is in the null (an empirical null, read from the data as Planck reads noise); two-sided, Benjamini-Hochberg at 5 %; direction shorter (more open) or longer (more protected). Comparing each bin with the genome-wide share by its binomial error alone flags every bin at 10^5 fragments per bin.

### stage_lawprint.py::_held_numbers
Reads a held score A (the reading divided by the law's steady-state maintenance error at the cell's layout) and the loose share L. Carries the score to l* = 1/e: the law's steady-state maintenance error there is EPS_DOMAIN(L_STAR, L), and the cell's is A times it. From that one steady-state maintenance error it gives three views of the same held number: E_hold read = E_OF_EPS (Boltzmann's two-state odds, in kT), phi read = PHI_OF_ODDS (share of each ATP held), and l* read = LSTAR_OF_E0 with the held line's value at x = 1 taken as E_hold read minus N_HELD(L). At A = 1 the three return the law module's E_HOLD, PHI and L_STAR exactly (checked in W_LAWPRINT). Output keys: eps_at_lstar, E_hold_read_kT, phi_read, l_star_read.

### stage_lawprint.py::type_points
Changed: a type's point is a coefficient read across its libraries, so rule K18 applies: libraries with use = 1 at purity >= 0.85 (stage_atlas_layers.purity_rule); those below or without a purity are left out and named. Output `source.purity_rule`; the `source.rule` text names the bar.

### stage_lawprint.py::cell_numbers
Reads one found cell's row from stage_percell_law (params L and kappa from the atlas v3 dictionary; held A_cell, A_se; bare q_cell, meter, q_law, se). Held: ln A with standard error A_se/A, then _held_numbers. Bare: ln D read at l* = LND_DOMAIN(L_STAR, L, kappa), which is the law's ln D at l* for the cell's layout, plus E_OF_EPS(q_cell - meter) - E_OF_EPS(q_law), the two-state odds of the read stray level against the law's at the same runs. Its standard error is se / (q'(1 - q')). Output keys: L, kappa, kappa_source, A, lnA, se_lnA, E_hold_read_kT, phi_read, l_star_read, lnD_at_lstar, lnD_law_at_lstar, se_lnD.

### stage_lawprint.py::attach
Reads a stage_percell_law result (each_cell). Writes each_cell.law_fingerprint_reference with: status, label, the cosmology term beside it with its credit, the source table with its sha256 and site set, the two widths, and the law's point (E_HOLD, PHI, L_STAR, LND_LEVEL from the module). For every scored cell it writes cells[cell].law_fingerprint with:
- cell_reading: the four law numbers and their errors.
- type_point: the cell's atlas type.
- held and bare: the compare axes.
- consistent_with_type: true when every axis that was read is inside.
- axes_read.
- status: OK when both axes are read; PARTIAL when one is; NOT_ASSESSABLE when neither was read at the unique runs; NOT_AVAILABLE when no library of the type was read on the law (for example megakaryocytes).
- named_by_law: the five nearest types by joint distance with an inside flag, every type that holds the cell inside on both axes, the assigned type's rank, and the number of types compared.

### stage_lawprint.py::compare
For one cell and one type point, two axes. The sign is positive to the right of the type's point (less fidelity). Held: h = ln A_cell - ln A_type. Bare: b = lnD_type - lnD_cell. Each axis has a half-width OPERATING_HALFWIDTH(se, W) (k = 2), where se combines the cell's metering error with the type point's counting error, and W is the law module's person-to-person width (SD_PERSON_LN_HELD, SD_PERSON_LND_BARE). Both widths are measured by role and are the same for every type. distance = departure / half-width. Output per axis: departure_ln, halfwidth_ln, distance, se_ln, state (inside the type's operating range / exceedance right of the type's point (less fidelity) / exceedance left of the type's point (more fidelity)).

### stage_lawprint.py::_f
A number or None: converts a value to float and returns None when it is not finite or not a number.

### stage_lawprint.py::_axis
One axis of the law fingerprint: a cell's departure from its type point in units of the operating half-width (law module OPERATING_HALFWIDTH of the cell's and the type point's metering errors combined, and the person-to-person width), with the exceedance flag.

### stage_lawprint.py::_r
Rounds a number for the bundle (None stays None).

### stage_entropy_law.py::h2
Reads a level p. Returns the binary entropy in bits, -p log2 p - (1 - p) log2(1 - p) (Shannon 1948), 0 at p = 0 and 1. Information theory, not a law piece.

### stage_entropy_law.py::expected_h
Reads each CpG's calls n and one or more levels p. Returns, per CpG, the expected entropy of the read level k/n when k of n calls are methylated at level p (exact binomial sum over k) and its variance. This puts the law's reference entropy at the sample's own depth, so a shallow library is never mistaken for an ordered one.

### stage_entropy_law.py::never_marked_islands
Reads the atlas v3 class layer (tier1 cls, every cell column) and the pixel map's island bounds. Returns the island CpGs classed unmethylated (class 2) in every atlas v3 cell type, and the island pixels whose every CpG is. Law pieces: none (address only). Output keys: cpg, units, never_marked_cpgs, never_marked_islands, rule, source. Cached per process.

### stage_entropy_law.py::meter_units
Reads the same set. Returns the island pixels for the unmethylated side's meter; raises when the atlas v3 is absent (never falls back to an older atlas).

### stage_entropy_law.py::read
Reads the sample's per-CpG counts, the pixel map, the Deconvolver's shares and the atlas v3 layers law_level, cls (and sites for the 'array' column). Per CpG: the law's expected level e in the sample's shares (held CpGs at the per-call level 1 - q with q = EPS_LAB(1 - law level), exactly as the Information Sphere's expected point); the read entropy h2(k/n); the law's expected entropy at the CpG's calls; the same at the full surface (CEILING_EPS) and at the lower fixed point (FLOOR, identity CpGs); after a 1 % loss at held CpGs. Law pieces: EPS_LAB, CEILING_EPS, FLOOR (pass-through) and the atlas law level (EPS_DOMAIN / STRAY_DOMAIN per cell layout). Output keys (bundle methylation_entropy): identity {ratio, ratio_se, counting_se_at_reference, headroom, headroom_se, ratio_at_full_surface, ratio_at_floor, sensitivity_per_1pct_loss, level, level_law, level_change, level_change_se, bits_read, bits_law, bits_full_surface, cpgs, pixels, calls}; by_compartment (held identity, unmethylated identity, CpG islands, partially methylated domains (loose), rest; same keys, floor only at identity sets); each_cell (CpGs where the cell's class differs from every other found cell's); gauge; law; rules; replaced; retired_from_bundle. Bundle never_marked_islands: all and off_array {level, level_law, ratio, ratio_se, cpgs, pixels, calls}, meter_beside. Standard errors: ratio-estimator residuals summed per pixel; at the reference point they equal the counting error (planted check), away from it they include site-to-site variation and are conservative.

### stage_entropy_law.py::mixture_maintenance
Reads the Information Sphere's whole-sample record on the atlas v3 (development.law_sphere.whole: pooled steady-state maintenance error, the law's steady-state maintenance error in the sample's shares, hold_vs_law and its se) and each cell's own maintenance score (each_cell). Law pieces: A_CONTROL_FREE (already applied upstream), OPERATING_HALFWIDTH, SD_PERSON_LN_HELD, FLOOR, CEILING_EPS, ATLAS_TERM_LAW. Output key maintenance_in_mixture {maintenance_error_rate, maintenance_error_rate_se, state, operating_range, floor, ceiling, each_cell, scope}. Replaces iam_a_mix (the older held-error table).

The law's steady-state maintenance error it reports beside the reading is taken from the counter's exact expectation (held_losses_expected over held_chances), because the per-CpG steady-state maintenance error the Information Sphere used to return is no longer the expectation the reading divides by. When the Information Sphere gives no maintenance reading, the reason it gives is passed through unchanged (for example, that the exact expectation needs the sample's qualifying molecules). Why: a summary that silently fell back to a per-CpG number would compare a reading with an expectation it was not built against.

### stage_entropy_law.py::restore_balance
Reads the bare-side score. Law pieces: Q_BARE at the sample's own n_b and at the law's n_b, PUMP_CEILING. Output key bare_side.score.restore_balance {restore_balance, restore_balance_law, pump_ceiling, n_b_sample, n_b_law}.

### stage_entropy_law.py::retention_map
Reads the pixel counts (err, opp, calls) and the law's expected point X (eps per pixel). Per pixel with at least MIN_OPP chances: E = E_OF_EPS(steady-state maintenance error), its counting band (k = 2), and the law's E_OF_EPS(EPS_LAB(law eps)). Output key development.law_sphere.retention_energy {E_whole, E_whole_band, E_law_whole, E_hold, E_pixels_p10_p50_p90, law_inside_band_share, below_law_share, above_law_share, map_file}; the map NAME_retention_energy.csv.gz (unit, E, E_lo, E_hi, E_law, chances).

### stage_entropy_law.py::retire_old
Removes met_a_whole, regions, met_a_each_cell (and its allsites, specific, selftare variants), met_a_tare and iam_a_mix from a sequencing bundle; returns the names (recorded in methylation_entropy.retired_from_bundle).

On a sequenced sample, five more sections leave the bundle, because they have no instrument row and the shares on the sequencing atlas v3 replace them (74 cell types, megakaryocytes included): cell_shares_v21, cell_shares_v21_unconverted, v21_levels, megakaryocyte_stand_in, cell_shares_provisional. REPLACED_BY names the reading that replaces each.

### stage_entropy_law.py::_island_of
The CpG-island id of each CpG index (minus one outside every island), from the pixel map's island bounds.

### stage_entropy_law.py::_chroms
The chromosomes the atlas v3 carries, read from its manifest's class layer files.

### stage_entropy_law.py::_Set.__init__
Starts the running sums of one site set for the entropy reading (observed and law entropy, variance, the ceiling and floor terms, counts).

### stage_entropy_law.py::_Set.add
Adds the CpGs of one block that belong to the set to its running sums.

### stage_entropy_law.py::_Set.result
The set's entropy reading: observed entropy over the law's expected entropy, with its standard error from the per-unit sums, and the headroom to the upper fixed point; 'not read' when no CpG had two or more calls.

### stage_entropy_law.py::clock_cpgs
clock_cpgs(path=None). New, decision D15. The epiTOC2 mitotic-clock CpGs (Teschendorff 2020) keyed by CpG number, the hg19 CpG index the .pat files and the sequencing atlas v3 share, from Runtime Matrices/Clock_Sites/epitoc2_sites_v3.csv. No older atlas is read at run time. 87 of the clock's 163 probes carry a CpG number (the same 87 CpGs the earlier keying gave). Returns (CpG numbers, what) or ([], the reason).

### stage_entropy_law.py::build_clock_key
build_clock_key(probe_csv, key_parquet, out=None). New, decision D15, written once and off the button. Keys the clock's probe list by CpG number from a probe-to-CpG table (probe, chrom_hg19, pos_hg19, loyfer_cpg_index) and writes probe, delta, beta0, chrom, pos_hg19, cpg.

### stage_globe_v3.py::genome_rank
Reads the CpG-to-pixel map of the Information Sphere. Gives each pixel its rank along the genome (by its first CpG). Address only; no law piece. Output: the order every Globe reading and the Globe map use.

### stage_globe_v3.py::departures
Reads the sample's pixel counts and the law's expected point per pixel (`expect_v3`). Uses the Locator's own sides (`stage_where.pixel_sides`: held pixels above equal odds `CEILING_EPS`, unmethylated pixels below it), its ln reading and its null. Law pieces: `OPERATING_HALFWIDTH` (counting standard error with the person-to-person widths `SD_PERSON_LN_HELD`, `SD_PERSON_LND_BARE`, k = 2). Per pixel: the departure z in counting standard errors with the sample's own copy overdispersion (positive = less fidelity than the law's point, right of 1; negative = more fidelity, left), the ln reading, its operating half-width, and the right and left tail probabilities.

### stage_globe_v3.py::read
The Globe, one call. Reads the pixel counts, the law's expected point, the pixel map, the Information Sphere record (regions), the sample's overdispersion and, optionally, an earlier sample of the same person. Writes bundle key `globe`: `stage`, `status`, `drawn`, `atlas`, `reference`, `layout`, `pixels_read`, `orientation`, `blocks`, `blocks_changed`, `blocks_changed_on_XY`, `blocks_changed_by` (right / left, called by Benjamini-Hochberg 5 % per direction and side, beyond the operating limit, by autosomes / chrX / chrY), `cell_blocks_changed` (NOT_RUN: the per-cell stage reads each cell), `epimutation_load`, `clustering`, `overdispersion_between_pixels`, `entropy`, `spectrum`, `tilt`, `morphology`, `territories`, `pair` (with an earlier sample), `map_file` (the Globe map, `<out>_globe_v3.npz`).
The map is painted before the clustering; the measured monopole and dipole are fitted on it (`tilt_fit`) and removed from each pixel's z and the map (`remove_tilt`) before the clustering, the spectrum and the morphology read them; the tilt itself is read on the measured map and keeps the measured values, with `globe.tilt.removed_before`. The map file also carries `sky_nested_tilt_removed`. The random draws of every null are taken in the same order as before.

Places: the 300 strongest called pixels in each direction go into the record (globe.places: unit, direction, side, z) for the where table; every called pixel stays in the map file.

**Changed blocks (as signed off).** Each read pixel's score z (the sample's count against the law's expected point, counting with the sample's overdispersion) is standardized by the sample's own spread, z' = (z - median z) / (1.4826 MAD z), and a pixel is called changed when |z'| is beyond the normal family-wise line at 5 % over the pixels read (about 5.2 to 5.3 at 120,000 to 460,000 pixels); right and left are counted apart. Bundle keys `globe.blocks_changed`, `globe.blocks_changed_by`, `globe.block_rule` (median, MAD, line). The count against the law's counting null with one shared person width is kept beside as development (`globe.blocks_changed_law_null_development`): it is not a departure count, because each healthy pixel sits at its own level around the law's point and at depth almost every pixel passes that null. Healthy false-call rate of the signed-off rule: median 97 of about 81,000 blocks (0.12 %), range 5 to 1,391.

### stage_globe_v3.py::overdispersion
Reads steady-state maintenance errors and their opportunities per pixel and the law's steady-state maintenance error there. Law piece: `EPS_LAB` (the laboratory's term enters on held molecules). Index of dispersion against the law's point and around the sample's own level, its standard error from the binomial fourth moment, and rho, the between-pixel squared coefficient of variation (0 when losses are independent), also beyond the sample's copy overdispersion. Keys `globe.overdispersion_between_pixels.*`.

### stage_globe_v3.py::spectrum
Pseudo angular power spectrum of the Globe map (`sky_statistics.masked_spectrum`), band powers over the law's white level (unit variance per sky pixel: 4 pi / Npix x f_sky), over 20 pixel shuffles and over 20 block shuffles of the genome order. Keys `globe.spectrum.bandpowers`, `ratio_to_law_white`, `ratio_to_shuffled`, `ratio_to_block_shuffled`, `bands_above_block_null`. The MASTER coupling-matrix inversion is not applied (ratios to the nulls cancel the mask).

The sky-map library (healpy, with astropy) writes its settings under the user's home folder on first use; on a locked-down machine that write is refused and the spectrum failed. stage_globe_v3 and sky_statistics now point those settings at a temporary folder before the library loads, so the Globe runs the same on a laptop, a cluster or a cloud machine. No reading changes.
Read on the map with its measured monopole and dipole removed (`remove_tilt`); the block-shuffled null shuffles the same cleaned z.

### stage_globe_v3.py::tilt
Monopole and dipole of the Globe map by projection on the l = 0 and l = 1 harmonics over the measured sky pixels; 50 sign flips (monopole) and 20 shuffles (dipole) as nulls; law value 0. Keys `globe.tilt.monopole`, `monopole_null_sd`, `monopole_beyond_null`, `dipole_amplitude`, `dipole_null_max`, `dipole_beyond_null`, `dipole_direction_deg`.
Read on the measured map, so these are the MEASURED values; `read` then removes the fitted monopole and dipole before the clustering, the spectrum and the morphology, and writes `globe.tilt.removed_before` (`readings`, the removed `monopole` and `dipole` coefficients, and how).

### stage_globe_v3.py::pair
Two samples of one person (`--prior-pat`), pixel by pixel on the same side of the law's expected point: the departing share of this sample against the earlier one, two-sided counting test at the pooled share (no person width: one person), Benjamini-Hochberg 5 %. Keys `globe.pair.sides.<loss|gain>.called`, `more_writing_in_this_sample`, `less_writing_in_this_sample`.

### stage_globe_v3.py::retire_old
Nothing old: where the v3 Globe ran on a sequencing sample, the readings it replaces leave the bundle: the information sphere on the array atlas v2.1, the departure sky, the clustering on the older sequencing atlas, the old Globe's page fragments, `development.genome_globe` (regions with the self-reference line) and `development.sky` (the residual sky on the older atlas).

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### stage_globe_v3.py::null_p_left
The lower tail of the Locator's null (counting with the sample's overdispersion, mixed over the person-to-person width): how likely so few departing calls are at the law's point. Exact beta-binomial where it matters.

### stage_globe_v3.py::_bb_cdf
The lower tail of the Locator's null (counting with the sample's overdispersion, mixed over the person-to-person width): how likely so few departing calls are at the law's point. Exact beta-binomial where it matters.

### stage_globe_v3.py::paint
Paints the pixel values in genome order onto an equal-area HEALPix map (NESTED; NSIDE 128): the pixel of rank k sits at sky pixel k x Npix / pixels; each sky pixel carries sum z / sqrt(count), unit variance at the law's point. `_ring` reorders to RING for the spectrum and shape tools.

### stage_globe_v3.py::_ring
Paints the pixel values in genome order onto an equal-area HEALPix map (NESTED; NSIDE 128): the pixel of rank k sits at sky pixel k x Npix / pixels; each sky pixel carries sum z / sqrt(count), unit variance at the law's point. `_ring` reorders to RING for the spectrum and shape tools.

### stage_globe_v3.py::clustering
Reads z of the read pixels in genome order. C = var(sqrt(10) x mean z over runs of 10 pixels) / var(z), over its random-arrangement value from 20 shuffles (the typed 1.0103 is gone); C_wide the same over runs of 100 against 20 within-chromosome shuffles of runs of 10 (neighbor correlation kept); neighbor correlations at lags 1-9. Law value 1. Keys `globe.clustering.C`, `limit`, `C_wide`, `limit_wide`, `neighbor_corr`.
Reads each pixel's z with the map's measured monopole and dipole removed (`remove_tilt`), so a genome-wide tilt no longer reads as clustering.

### stage_globe_v3.py::_c_ratio
Reads z of the read pixels in genome order. C = var(sqrt(10) x mean z over runs of 10 pixels) / var(z), over its random-arrangement value from 20 shuffles (the typed 1.0103 is gone); C_wide the same over runs of 100 against 20 within-chromosome shuffles of runs of 10 (neighbor correlation kept); neighbor correlations at lags 1-9. Law value 1. Keys `globe.clustering.C`, `limit`, `C_wide`, `limit_wide`, `neighbor_corr`.

### stage_globe_v3.py::block_shuffle
Reads z of the read pixels in genome order. C = var(sqrt(10) x mean z over runs of 10 pixels) / var(z), over its random-arrangement value from 20 shuffles (the typed 1.0103 is gone); C_wide the same over runs of 100 against 20 within-chromosome shuffles of runs of 10 (neighbor correlation kept); neighbor correlations at lags 1-9. Law value 1. Keys `globe.clustering.C`, `limit`, `C_wide`, `limit_wide`, `neighbor_corr`.

### stage_globe_v3.py::minkowski
Minkowski functionals of the Globe map at thresholds -2, -1, 0, 1, 2 on the law's scale (0 is the law's point; no re-centering): V0 share above (beside its Gaussian value), V1 boundary share, V2 patches above minus below; V1 and V2 against 20 shuffles (outside beyond k = 2 of the null spread). Key `globe.morphology.rows`.

### stage_globe_v3.py::morphology
Minkowski functionals of the Globe map at thresholds -2, -1, 0, 1, 2 on the law's scale (0 is the law's point; no re-centering): V0 share above (beside its Gaussian value), V1 boundary share, V2 patches above minus below; V1 and V2 against 20 shuffles (outside beyond k = 2 of the null spread). Key `globe.morphology.rows`.
Read on the map with its measured monopole and dipole removed (`remove_tilt`). Planted check (W_GLOBE): on the law at most 2 of the 10 V1/V2 flags outside the shuffle null; on a planted sample more than 2, at least one at a threshold of 1 or more.

### stage_globe_v3.py::entropy
Pixel binary entropy (bits), call-weighted, beside the law's expected plug-in entropy H(e) - phi / (2 n ln 2) at each pixel's calls. Law piece: `CEILING_EPS` (the full surface's entropy, 1 bit). Keys `globe.entropy.entropy_bits`, `law_expected_bits`, `ratio_to_law`, `full_surface_bits`.

### stage_globe_v3.py::_H
Pixel binary entropy (bits), call-weighted, beside the law's expected plug-in entropy H(e) - phi / (2 n ln 2) at each pixel's calls. Law piece: `CEILING_EPS` (the full surface's entropy, 1 bit). Keys `globe.entropy.entropy_bits`, `law_expected_bits`, `ratio_to_law`, `full_surface_bits`.

### stage_globe_v3.py::regions
This function takes a record containing a "jobs" mapping (each job holding a hold-versus-law ratio, its standard error, a unit count, and an alarm flag) plus an optional lookup table of region names, and it returns a dictionary summarizing, for every valid job, its log-scale deviation from the expected ratio and whether that deviation exceeds a computed tolerance band. For each job it converts the ratio to a natural-log reading, derives a halfwidth from the relative standard error combined with a fixed person-to-person variability term, and flags the region as "changed" when the absolute log reading exceeds that halfwidth, also recording the direction of the shift. The overall result reports how many regions were read, how many were found changed, and the per-region details, along with a status flag and a description of the underlying rule. It serves as a per-unit anomaly check that identifies which organizational or geographic "regions" show a statistically significant shift in a measured rate relative to a reference standard.

### stage_globe_v3.py::_territory_names
Reads the Information Sphere's per-region record (`development.law_sphere.jobs`). Law pieces: `OPERATING_HALFWIDTH`, `SD_PERSON_LN_HELD`. A region is changed when its maintenance error rate on the law's scale, in ln, lies beyond its operating limit; direction right (less fidelity) or left. Names come from the atlas v3 dictionary when it carries them, otherwise the region code. Keys `globe.territories.territories_read`, `territories_changed`, `territories`.

### stage_globe_v3.py::tilt.proj
Least-squares projection of one map onto the tilt basis (a constant and the dipole directions); returns the constant and the tilt coefficients.

### stage_globe_v3.py::minkowski.comps
The number of connected regions among the selected pixels on one ring of neighbors (for the Minkowski connectivity count).

### stage_globe_v3.py::tilt_fit
Added. The measured monopole and dipole of the Globe map: least-squares coefficients on 1, x, y, z over the measured sky pixels (the same projection `tilt` reports); none below 100 sky pixels.

### stage_globe_v3.py::remove_tilt
Added. Each pixel's z less its share of the fitted monopole and dipole: a sky pixel holding k read pixels carries sum z / sqrt(k), so each of its pixels gives up (c0 + c . n)/sqrt(k), n the sky pixel's direction; painting the result gives the measured map less the fit, exactly (refit below 1e-9 in W_GLOBE). As CMB practice removes the measured monopole and dipole before the power spectrum and the Minkowski functionals are read.

### stage_within_person.py::_ln_reading
One cell's per-cell score in ln with its error in ln (held: A_cell and A_se; unmethylated: B_cell and B_se), or None when the cell has no score on that side.

### stage_within_person.py::within_sample
Within one sample, on each side: every cell against the mean of the person's other cells (ln), with WITHIN_PERSON_HALFWIDTH(se, W, K) from the law module, and the mean of all cells against 1 with SHARED_OFFSET_HALFWIDTH. Why: the derived person share 1/6 (PERSON_SHARE) is an offset the person carries across all their cell types; against the person's own cells it cancels, so an organ is read only against what is its own; when all cells move together beyond the sixth, the cause is the sample (laboratory, handling) or the whole person, not one organ. Each cell's record also prints the half-width without the sixth, so the gain is visible. Tested by W_PERSON.

### stage_within_person.py::change
Two bundles of one person (earlier, later): the whole-sample maintenance error rate and each cell found in both, later minus earlier in ln, against WITHIN_PERSON_HALFWIDTH with K = 1 (the person's sixth cancels between two samples of the same person). Run from the command line with the two bundles the button wrote. This is the within-person change reading (database row I01).

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### stage_within_person.py::change.whole
The whole-sample maintenance error rate of one bundle (development.law_sphere.whole: hold_vs_law and its error) in ln, or None when the bundle has none.

### stage_array_law.py::array_expected
array_expected(beta, shares) -> (DataFrame beta, e, w by site id; cells). The expected state on an array: the array atlas v2.1 mixed in the sample's own cell shares (stage_metaa_atlas._col 'mu', the cover rule MIX_COVER, the laboratory placement _lab), and the reference width w = sqrt(Σ f_c² w_c²) / Σ f_c with w_c = stage_metaa_atlas.width (person-to-person spread and the atlas's own uncertainty). Only sites the sample reads and the atlas covers are kept. Measured on purified cells; the reference by role on arrays until the law's levels on arrays are adopted.

### stage_array_law.py::sky_rank
Each site's rank in the array atlas's frozen genome order (Runtime Matrices/Atlas_V21/sky_order_v21.npz, `order` = rows of atlas/v2.1/sites.parquet in genome order) and the file's nside (256).

### stage_array_law.py::site_chromosomes
Each array site's chromosome from atlas/v2.1/sites_sequencing_key.parquet (loyfer_cpg_index) and the hg19 CpG counts per chromosome (stage_q2_selfref.HG19_CPGS); sites without a key read 'unplaced'.

### stage_array_law.py::oriented_z
The departure in reference widths, oriented as the gauge reads it: maintained methylated sites (e above equal odds, LC.CEILING_EPS) z = (e - beta)/w; unmethylated sites z = (beta - e)/w. Positive = less fidelity than the expected state (toward the full surface); negative = more fidelity.

### stage_array_law.py::globe_core
globe_core(beta, e, w, rank, n_sky_sites, chrom=None, nside=None, stats=True, seed=None). The array address map (R09; long form 1f.160). Sites placed at NESTED pixel rank x Npix / n_sky_sites (the atlas globe's rule); each sky pixel Σz/√count. Blocks of 10 neighboring sites in genome order, z_block = Σz/√10, called by Benjamini-Hochberg 5 % in each direction (stage_where.bh). Clustering, spectrum, tilt and morphology are the sequencing Globe's own functions (stage_globe_v3.clustering, spectrum, tilt, morphology). Output (bundle key `array_globe`): `expected_state`, `orientation`, `layout`, `sites_read`, `sites_placed`, `held_sites`, `unmethylated_sites`, `blocks`, `blocks_changed`, `blocks_changed_by.right/left` (`called`, `p_cut`), `site_z` (mean, sd), `sky_pixels_read`, `clustering`, `spectrum`, `tilt`, `morphology`. An address display and a count of departing blocks, not a score.

### stage_array_law.py::_paint
The placement: site of rank k at NESTED pixel k x Npix // n_sky_sites; each pixel Σz/√count.

### stage_array_law.py::array_globe
array_globe(beta, shares, map_out=None). R09 on an array sample: array_expected, sky_rank, site_chromosomes, globe_core; writes `<out>_array_globe.npz` (site, rank, z, sky_nested) when the run names an output. Called by run_sample.py on the array route (bundle key `array_globe`).

array_globe(beta, shares, map_out=None, platform=None, layout=None, result_path=None). R09 on an array sample, now against expected_state (record field expected_state); otherwise unchanged.

### stage_array_law.py::distance_core
distance_core(beta, e, w, rank=None). R10 (long form 1f.161). At each site the Fisher-Rao angle θ = arccos(√(βe) + √((1-β)(1-e))) (stage_law_sphere._theta, the chain's one angle), and the reference angle θ_w² = w² / (4e(1-e)) (the Fisher metric of a level, first order). Whole, methylated side and unmethylated side: rms θ, rms θ_w, ratio = √(mean θ² / mean θ_w²) with its standard error, mean site ratio; 1 = the sample sits at the expected state within the reference width. Site groups: blocks of 10 in genome order, S = Σ θ²/θ_w² against chi-square(10), Benjamini-Hochberg 5 %. Output (bundle key `array_distance`): `whole`, `held_side`, `unmethylated_side`, `site_groups`.

The reference angle is exact (exact_reference_angle2), so a sample on the law reads 1 on every side.

### stage_array_law.py::array_distance
array_distance(beta, shares). R10 on an array sample; called by run_sample.py on the array route (bundle key `array_distance`).

array_distance(beta, shares, platform=None, layout=None, result_path=None). R10 on an array sample, now against expected_state (record field expected_state); otherwise unchanged.

### stage_array_law.py::transfer_term
The measured linear term of the atlas build: sequencing level = a + b x array level (Runtime Matrices/Atlas_V21/sequencing_term_v1.json; 17 shared cells, 767,672 pairs).

### stage_array_law.py::transfer_curve
The adopted bounded transfer, array level -> sequencing level, monotone piecewise linear, 42 knots (a synthetic known-answer script (development record), adopted).

### stage_array_law.py::law_to_array
law_to_array(levels, term=None, curve=None). R11/R12, BUILT, NOT YET A READING. A sequencing-scale level on the array scale both ways: linear (level - a)/b, and the bounded transfer inverted segment by segment (exact on its rising segments). A level above the curve's top (0.959), below its bottom (0.0089) or equal to a flat stretch is flagged "not resolvable on arrays". Output: `status`, `linear`, `curve`, `flags`, `curve_range`, `flat_stretch`, `sources`. Not called by the one button.

### stage_array_law.py::law_levels_on_array
law_levels_on_array(x, L, kappa, held, term=None, curve=None). R11/R12, BUILT, NOT YET A READING. The law's level at each site: held 1 - q with q = EPS_LAB(EPS_DOMAIN(x, L)) (stage_law_sphere.loss_of_eps; the level the sequencing atlas reads), unmethylated STRAY_DOMAIN(x, L, kappa); then law_to_array. Law pieces: EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN. Not called by the one button.

### stage_array_law.py::_blocks
Cuts the array's sites, in genome order (the sky rank), into blocks of BLOCK consecutive sites with finite values; returns the values per block as a 2-D array and the site index of each block. The array globe and the block-shuffle null read departures block by block, so neighboring sites that move together are not counted as independent.

### stage_array_law.py::distance_core.side
Inside distance_core: one side of the array distance (all sites, maintained methylated sites or unmethylated sites). For the chosen sites it gives the RMS angle between the sample and the expected state, the RMS angle the reference itself carries (its own spread), their ratio with its standard error, and the mean per-site ratio; 1 is the expected point. Fewer than 2 sites: the side reports only its count.

### stage_array_law.py::_H
Binary entropy in bits.

### stage_array_law.py::_block_draws
A statistic over resamples of whole genome blocks (sites within one block share their errors).

### stage_array_law.py::_bounded
Loads the adopted bounded transfer's builder (a synthetic known-answer script (development record) L20 bin edges, a knot per bin with at least 500 pairs at (median x, mean y), pool-adjacent-violators weighted by pairs), so the test refits the transfer with the same rule that built it.

### stage_array_law.py::_identity
The sites R06 and R07 read: wholly on the law when the law is switched on; otherwise every site the expected state covers.

### stage_array_law.py::array_clustering
array_clustering(beta, shares, platform, ...). R07 (as G01) on an array sample: the clustering of entropy_z in genome order against expected_state. Bundle key array_clustering.

### stage_array_law.py::array_derived
array_derived(beta, shares, platform, ...). R12 on an array sample: derived_core per probe design at the sites wholly on the law where every present cell has one class (a summary line for a mixture; per cell for a purified sample). NOT_RUN while the law is off. Bundle key array_derived. Law pieces: EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN, E_OF_EPS (and NB_BARE, N_HELD through the layout).

### stage_array_law.py::array_entropy
array_entropy(beta, shares, platform, ...). R06 on an array sample against expected_state; the record says whether the law or the array atlas v2.1 was the expected state. Bundle key array_entropy.

### stage_array_law.py::array_law_projection
array_law_projection(beta, shares, platform, ...). R11: the Fisher-Rao angle to the law's predicted state on arrays (distance_core) at the sites whose expected state is wholly the law's. NOT_RUN, with the reason, while no ARRAY-LAW verdict on the platform is CONSISTENT. Bundle key array_law_projection.

### stage_array_law.py::array_law_switch
array_law_switch(platform, path=None). Reads the ARRAY-LAW record the agreed bar wrote (doors/data/ARRAY_LAW_01/array_law_result_v1.json, or the folder named by IAMCELL_ARRAY_LAW). Each (probe design, side) on the sample's platform is on only when its verdict is CONSISTENT and carries the agreed bar's stamp (AB-...). Absent record: everything off, and the reason says the readings keep the array atlas v2.1.

### stage_array_law.py::assessable
assessable(v21_cells, v3_cells). the array atlas v2.1 cell types with a same-named the sequencing atlas v3 type are assessed (56 of 79); each other type is reported NOT ASSESSABLE (no v3 counterpart); no near-name is substituted.

### stage_array_law.py::cell_statistics
cell_statistics(mu, post_sd, level_seq, cls, blocks, transfer, form, boot, seed). One cell type's ARRAY-LAW reading on the compared sites: per side (held, unmethylated) the median of (array level - the law's level carried onto the array scale), its 95 % range over 1-Mb genome blocks, the transfer's U95 (95th percentile of the statistic's move over the transfer's refits), the number of sites not resolvable on arrays (curve form), the medians of both levels, and, as information, the share of sites within ± 2 x the atlas's posterior spread ((mu_hi - mu_lo) / 3.92). No verdict.

### stage_array_law.py::clustering_core
clustering_core(z, rank, chrom, seed). stage_globe_v3.clustering (C over free shuffles and C_wide over block shuffles, each with its limit) on z in genome order.

### stage_array_law.py::deming
deming(x, y) -> (a, b). The atlas build's own transfer estimator (atlas/v2/scripts/12_source_terms.py): Deming regression with errors in both, variance ratio 1; y = a + b x.

### stage_array_law.py::derived_core
derived_core(beta, level_seq, cls, transfer, form). R12 on aligned sites in genome order: the array levels carried to the sequencing scale; maintained methylated sites pooled: the steady-state maintenance error read against the law's (ratio; the held energy E_OF_EPS of each); unmethylated sites pooled: the stray level against the law's (ratio; ln D read as ln((1 - s)/s) against the law's). Uncertainty over blocks of ten sites (linearized ratio of means). Law value 1 for both ratios.

### stage_array_law.py::entropy_core
entropy_core(beta, e, rank). R06 (as E01) on arrays: mean H(beta) / mean H(e) over the sites read, with its uncertainty over blocks of ten sites in genome order. Law value 1 at the expected state; right of 1 is less fidelity, toward the full surface (every identity site at equal odds, H = 1 bit, CEILING_EPS).

### stage_array_law.py::entropy_z
entropy_z(beta, e, w). Each site's entropy departure in its own width, s² = H'(e)² w² + H''(e)² w⁴ / 2 (the reference width carried through H to second order). Positive = less fidelity.

### stage_array_law.py::expected_state
expected_state(beta, shares, platform, layout=None, result_path=None) -> (DataFrame beta, e, w, on_law; cells; record). The one place the array readings' expected state is decided: the array atlas v2.1 in the sample's cell shares (array_expected), each cell's value replaced by the law's level on the array scale wherever the switch is on for that site's probe design and that cell's class there; mixed in the shares and placed on the sample's laboratory as before; the reference width w is unchanged (measured by role). on_law is the share of the sample's cells on the law at each site. The record names the expected state used, the sites on the law and the sites wholly on the law.

### stage_array_law.py::fit_transfer
fit_transfer(pairs, boot=2000, seed=20261211, curve=True). Each platform's response (sequencing level y against array level x) from pairs grouped by cell: the line (deming) and the bounded curve, each refitted boot times on cells drawn with replacement (the atlas build's resampling unit). The refits are the transfer's stated uncertainty. Output: a, b, line_draws, kx, ky, curve_draws, units, pairs, rule.

### stage_array_law.py::form_of
form_of(transfer, want). The bounded curve when the record carries its knots, otherwise the line.

### stage_array_law.py::law_level_sequencing
law_level_sequencing(x, L, kappa, cls, route). The law's level per site on the sequencing scale (the atlas laboratory), from the law module and the cell's layout only. Built route, per site: held (class 1) 1 - q with q = EPS_LAB(EPS_DOMAIN(x, L)) (stage_law_sphere.loss_of_eps); unmethylated (class 2) STRAY_DOMAIN(x, L, kappa). Record route, per cell: held 1 - EPS_LAB(EPS_LAW); unmethylated 1 / (1 + D), ln D = LND_LAW(NB_BARE(kappa, L), L, L_ref) at the cell's own layout (L = L_ref, LND_SHIFT = 0). Other classes read NaN. Law pieces: EPS_DOMAIN, EPS_LAB, EPS_LAW, STRAY_DOMAIN, LND_LAW, NB_BARE, LND_SHIFT.

### stage_array_law.py::law_on_array
law_on_array(idx, cell, platform, layout, record). One cell's law level at the given array sites: on the array scale and on the sequencing scale, with the cell's class and the probe design, from the cell's layout (x250 and class from the sequencing atlas v3, carried in array_layout_v3.parquet; L and kappa from its dictionary, copied in the record) through the ARRAY-LAW transfer of each probe design.

### stage_array_law.py::platform_of
platform_of(array_type) -> '450K' | 'EPIC' | None. The array platform word from the intake's array type (header first, then declared); it selects which ARRAY-LAW verdicts apply to the sample.

### stage_array_law.py::pooled_statistics
pooled_statistics(per_cell, side). The platform's pooled reading: the median over cell types of each cell's median, resampled by cell type (the agreed bar's unit, 2000), with its transfer U95. No verdict.

### stage_array_law.py::to_array
to_array(level, transfer, form). A sequencing-scale level on the array scale: 'line' (level - a) / b; 'curve' the bounded curve inverted on its rising part (law_to_array's rule; a level above the curve's top, below its bottom or on a flat stretch is not resolvable on arrays).

### stage_array_law.py::to_sequencing
to_sequencing(beta, transfer, form). An array level on the sequencing scale (the transfer forward): a + b beta, or the bounded curve.

### stage_array_law.py::x_of
x_of(x250). Domain looseness from the sequencing atlas v3 x250 layer by the chain's rule: x250 / 250, a missing value read as 1, clipped to [1e-3, 1].

### stage_array_law.py::_layout
The cell's layout at the array sites: for each matched cell type, which probed CpGs it holds, keeps unmethylated, or leaves loose, read from the sequencing atlas v3's per-CpG class layer at the probe's CpG; sites with no v3 class are left out and counted.

### stage_array_law.py::derived_core.ratio
Inner helper of derived_core: the ratio of two summed quantities with its delta-method standard error, returning NaN when the denominator is zero.

### stage_array_law.py::readable_cpgs
readable_cpgs(beta, key=None). The CpG numbers this array sample can report: its own probes with a value, keyed through the array atlas's
sequencing key. Exact for any platform (decision AT14; planted check: 443,650 of 443,650 for a 450K-like sample, 805,677 of 805,677 for an
EPIC-like sample, where the atlas's one array bit claims 813,951 for both). Called on the array route (bundle key array_visibility: counts).

On arrays, array_visibility gives how many CpG numbers this array can report; a reading at CpGs outside it cannot be made from this array.

### stage_array_law.py::exact_reference_angle2
The reference angle squared at each array site, exact: the mean of the Fisher-Rao (Bhattacharyya) angle squared between the level and its expected state, over the reference spread of the level (a Beta with mean the expected level e and standard deviation the reference width w; 64 quantile points). The first-order form w^2/(4e(1-e)) holds only for small angles and overstates the angle near 0 and 1, so a sample exactly on the law read 0.97 instead of 1; with the exact form it reads 1 (planted check 1.004 +- 0.012). Used by distance_core for the array distance, globe and projection.

### stage_array_law.py::ensure_keys
`ensure_keys(o, why)`. For each key in ROW_KEYS: a record the array route wrote is kept exactly as written (same object, no field changed); a key absent from the bundle is written as `dict(stage=<name>, status="NOT_RUN", reason=why)`. A key is absent on a sequenced sample, and on an array the chain refused before its cell shares. Returns `{key: reason}` for the keys it wrote, which the one button lists under `full_chain.not_run`. It computes nothing and changes no reading. The angle to the law's predicted state still comes from `array_law_projection`, and that function stays NOT_RUN on arrays until the ARRAY-LAW test's record (`doors/data/ARRAY_LAW_01/array_law_result_v1.json`) exists and switches a probe design and side onto the law.

### stage_array_law.py::_logit
The log-odds of a level, clipped at 1e-4 from each end.

### stage_array_law.py::fit_forward
The platform response fitted forward, as a cosmologist models an instrument: each array level predicted from the law's level at the same site and cell, so the array's noise sits on the measured side, where a least-squares fit carries no regression dilution. Form 'iso' (the route): a monotone curve by pool-adjacent-violators over every distinct law level, no bins, joined linearly. Form 'logit': logit(array) = a + b logit(law level), reported beside. On the W_ARRAY_LAWTEST plants the monotone form meets bar (f) on line and curve plants (held +0.00004 and +0.00001, unmethylated -0.00003, each within 2 SEM) and reads an odd-chromosome held shift of -0.030 as -0.02998; binning the law's level in 50 bins left a bias of about 0.001, removed by fitting every level; the logit form misfits a straight platform response. The curve is fitted on the reference cells, so a departure shared by those cells is absorbed into the platform response (shift_everywhere_kept 0.0): the route calibrates the platform on the reference cells and reads every other sample through it.

### stage_array_law.py::_pava
Weighted isotonic (non-decreasing) fit by pool-adjacent-violators (Ayer et al. 1955) on values already ordered by x; numpy only, so the chain needs no further package.

### stage_blocks.py::_na
Returns a NOT_AVAILABLE record for the blocks or the anomalous-molecule reading, with the reason in words (no atlas tables, no shares, or a BAM-only run whose counter keeps tallies, not molecule patterns).

### stage_blocks.py::_r
Rounds a value for the bundle (None stays None).

### stage_blocks.py::outage_table
outage_table(p). The capacity-outage probability table, built one unit at a time: for k calls with per-call probabilities p (one column per present cell), the exact probability of 0, 1, ..., k calls "out" (written calls at all-bare CpGs, losses at all-held CpGs). It is the Poisson-binomial distribution; the name is the power-system reliability form, where each generating unit has its own forced-outage rate and the table of capacity out is built by adding units one at a time.

### stage_blocks.py::mixed_tail
mixed_tail(p, f). The upper tail of the count, T[j] = sum over cells of f_c P_c(J >= j), from the outage table of each present cell mixed by the Deconvolver's shares f. A molecule comes from one cell, so the mixture is taken over the whole molecule's count, not call by call.

### stage_blocks.py::judge
judge(p, f, j_obs, tail). One molecule: its observed tail probability T[j_obs]; its cut j*, the smallest count whose mixed tail is at or below the tail level (the row's 1e-3); the block flag (j_obs >= j*); and the law's probability of a block at that cut, overall and per cell. Summed over molecules these probabilities give the law's exact expected number of blocks: the zero comes from IAM's Law, not from a control sample.

### stage_blocks.py::_Side.__init__
The accumulator for one side (all-bare or all-held CpGs): molecules judged, blocks observed, the law's expected blocks and their counting variance (the sum over molecules of pi (1 - pi), weighted by copies), events on block molecules, and the per-cell expectation; all start at zero.

### stage_blocks.py::_Side.add
Adds one molecule: its copies, block flag, block probability under the law (overall and per cell), calls and events.

### stage_blocks.py::_Side.summary
The side's reading: molecules, blocks, the law's expected blocks, the excess with its standard error, per million molecules, the state (within counting at k = 2, exceedance above or below), and the share of the side's events carried on block molecules (sporadic writing spreads its events; coordinated writing gathers them).

### stage_blocks.py::second_pass
second_pass(lines, shares, T, dref, background, tail, min_calls). The instrument database rows "sporadic de novo errors versus coordinated blocks" and "anomalous read detection, then tissue of origin". A second pass over the .pat molecule lines, made after the fragment channel's first pass has read the sample's own all-bare background (its excess per call, carried as its own term). At all-bare CpGs each call is written with the law's stray level 1/(1 + D) (STRAY_DOMAIN at the CpG's looseness in each present cell's own loose share and kappa, from the fragment channel's site tables) plus that background; at all-held CpGs each call is lost with the law's per-call loss q, q = T eps(x, L) (EPS_DOMAIN, EPS_LAB). A molecule with at least 3 calls on a side is a block when its count lies beyond the 1e-3 tail of the law's Poisson-binomial count mixed by the shares. Output `blocks`: written blocks at all-bare CpGs and unwritten blocks at all-held CpGs, each against the law's exact expectation. Output `anomalous`: stage 1 flags the molecules that are blocks on either side (false-flag rate = the law's expectation, printed); stage 2 names the flagged molecules that carry marker calls by their posterior over the present cells from the Deconvolver's v3 levels (prior the shares), each cell's flagged count beside its law-expected flags. The per-cell expectation assumes sharp marker posteriors; the median posterior is printed so the assumption can be read. Called by stage_fragments.channel on the .pat route (bundle keys fragment_channel.blocks and fragment_channel.anomalous). Development; not commissioned.

### stage_joint_unknown.py::_solve
_solve(y, A, S, n). The signed-off Deconvolver's weighted non-negative least squares (weights 1/sqrt(sum f^2 S^2 + p(1 - p)/n), refined from equal shares, as stage_deconv_v21._solve) with one added row, sum f = 1, weighted as heavily as all markers together. The row is needed because the column is built from the law's levels: without it a column at equal odds with twice the share reads like a held column at its share, and the states are not identified. Shares are normalized by the caller.

### stage_joint_unknown.py::_rss
The weighted residual of one plasma at given shares, and each marker's variance at the fit (the same variance model as the weights).

### stage_joint_unknown.py::_fit_all
Every plasma's shares on the atlas columns plus the unknown column at the current states (each plasma at its own law levels), and each plasma's marker weights at its fit.

### stage_joint_unknown.py::_states
Each marker's state: the one of IAM's Law's three states (held, bare, equal odds) with the least weighted residual summed over all plasmas, the shares held fixed.

### stage_joint_unknown.py::solve
solve(Y, Nn, A, S, U, st0, max_iter). Alternates shares and states from the majority start (held where most atlas cells sit above equal odds, else bare) until no state changes, or 40 rounds (reported as NOT_CONVERGED; a few markers can alternate when the column's share is small).

### stage_joint_unknown.py::read
read(Y, Nn, A, S, U, cells, boot, groups, seed). The instrument database row "joint unknown component". Across many plasmas, the 74 atlas types fixed, one extra column solved jointly, each of its markers constrained to one of the law's three states (levels from stage_deconv_tools.unknown_states: EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN, CEILING_EPS). Outputs: the states (counts), each plasma's unknown share with its 95 % marker-bootstrap interval (the Deconvolver's interval rule; the column's states held fixed), the profile's stability (a marker is resolved when every delete-a-group refit gives it the same state), and cross-validated detection: on held-out plasmas, the drop in weighted residual from adding the column learned on the others, scaled by the plasma's own residual per degree of freedom, has mean 1/2 and variance 5/4 when no cell is missing (one non-negative coefficient); detected above 1/2 + 2 standard errors. A series tool, run over stored plasmas by the job script; it cannot run inside the one-sample button. Credit: CelFiE, MeDeCom and RefFreeCellMix learn unknown components jointly; the constraint to the law's three states is this stage's own. Development; its planted check did not meet two of its bars (see the results note).

Cross-validated detection: the residual with the learned column is weighed with the same weights as the residual without it, so the drop is the plain chi-square drop whose null mean is 1/2. Recomputing the weights with the added column had lowered the second residual by itself and read an unknown in plasmas that had none.

### stage_joint_unknown.py::public
The reading without its arrays, for a bundle or a JSON record.

### build_lab_split.py::_pool
_pool(k, n). One laboratory's libraries of one cell type: the pooled ln rate per Information Sphere unit, and the person variance per library: the mean over units of the between-library variance of each library's rate relative to the unit's pooled rate, less its binomial counting (an exact moment identity on the rate scale), carried to ln r as ln(1 + CV^2) and divided by the number of libraries. One library: the law module's measured-by-role width (SD_PERSON_LN_HELD or SD_PERSON_LND_BARE), flagged.

### build_lab_split.py::_wmedian
Weighted median (the start of the uniform term).

### build_lab_split.py::side_map
side_map(kA, nA, kB, nB, side). One side of one cell type: d = ln r_B - ln r_A per unit; the uniform term (the laboratory's term on that side) as the inverse-variance mean of d over the units within 2 of it, iterated from the median, so a regional block does not pull it; its standard error by bootstrap over units; z = (d - term)/sqrt(counting + person), the counting variance from the unit's rate pooled over both laboratories so that no unit's own count sets its own weight.

### build_lab_split.py::side_map.var_at
Each unit's variance of d at a given uniform term: binomial counting in both laboratories at the pooled rate, plus both laboratories' person variances.

### build_lab_split.py::side_map.term
The uniform term: iterated inverse-variance mean over the units within 2 of the current term; returns the term and the share of units inside.

### build_lab_split.py::build
build(cells, held, bare, out_dir, lab_b). The instrument database row "laboratory-split map". Writes the atlas tier0 files the chain's reader takes (stage_atlas_layers.lab_split): labsplit/labsplit_summary.json (per cell: units, mean z^2 overall and per side, share of |z| > 3, median differences, the held-side ln ratio and the bare-side ln ratio with their standard errors) and labsplit_<cell>.npz (z per unit). One laboratory term suffices when mean z^2 is 1 within 2 sqrt(2/n); large z gathered in particular units calls for a per-region calibration there. Measured by role (a calibration); the atlas manifest is regenerated at release.

### stage_simulation_set.py::_q_of_eps
The per-call loss q with q = eps (stage_law_sphere.loss_of_eps).

### stage_simulation_set.py::law_levels
law_levels(cls, x, params, lvl). Each cell's law levels at every CpG: held per-call loss q from EPS_LAB(EPS_DOMAIN(x, L)), bare stray level STRAY_DOMAIN(x, L, kappa), loose the atlas's own level (or equal odds).

### stage_simulation_set.py::person
person(rng, C, held, bare, per_cpg_sd, rho, N). The person's offsets per cell: ln held loss ~ N(0, SD_PERSON_LN_HELD), ln D ~ N(0, SD_PERSON_LND_BARE) (the law module's measured-by-role widths); optionally a per-CpG held offset from the atlas noise layer with lag-1 correlation rho along the genome.

### stage_simulation_set.py::generate
generate(cls, x, params, shares, n_mol, seed, held_factor, person_noise, ...). The instrument database row "simulation set". Molecules drawn whole, each from one cell picked by the shares, every call at that cell's planted level, written as .pat lines; and the answer key: shares, molecules per cell, planted held departures, person draws, and the effective factors a reading should recover (held: the planted factor times the person's offset; bare: the mean ratio of the planted stray level to the law's over the cell's bare CpGs). The whole-chain known-answer run calls it.

### stage_simulation_set.py::from_atlas
from_atlas(cells, chrom, cpg_range, r). The generator's inputs from the sequencing atlas v3 for one chromosome: classes, looseness, the loose level when the atlas carries it, and each cell's L and kappa from the per-cell stage (a cell without its own kappa takes KAPPA_POOLED, flagged in params).

### stage_simulation_set.py::write
write(lines, key, path). The synthetic sample as a gzipped .pat sorted by first CpG, and its key beside it (path.key.json).

### stage_sphere_inputs.py::_r
Rounds a value for the bundle.

### stage_sphere_inputs.py::dyad_triple
dyad_triple(nM, nH, nU, x, L, eps_law). The instrument database row "dyad triple per CpG pair". From double-stranded (hairpin-linked) reads at held CpGs: the shares of pairs with both, one or no strand marked, with counting errors; the independence expectation from the sample's own strand loss, H = 2p(1 - p), and the ratio of observed half pairs to it (below 1: the strands lose together); the law's expectation at the law's per-call loss q (q = T eps(x, L)): (1 - q)^2, 2q(1 - q), q^2; the long form's 2 eps (1 - eps) at the per-site eps printed beside it; and the three-state measure 1/(sum sqrt f)^2, observed and on the law. Ordinary paired-end bisulfite reads carry one strand of a molecule: there the reading is not available. Built, not wired: no hairpin data by cell type is stored.

### stage_sphere_inputs.py::push_of_odds
push_of_odds(odds). The push X (thermal kicks) whose slow-write odds ODDS_OF_PUSH(X) equal the given restore-to-loss odds (monotone; none at or below 1, equal odds).

### stage_sphere_inputs.py::restore_balance
Each region's restore balance against the law's: from the region's held losses k over calls n, the per-call loss q = k/n gives the per-site steady-state maintenance error eps = PER_CALL_LOSS(q)/T (T the laboratory term), the restore odds (1 - eps)/eps, the push that buys them, and the law's values at the region's domain looseness. A region outside counting (k = 2) is flagged.

### stage_sphere_inputs.py::coin_by_type
coin_by_type(cells, table). The instrument database row "ATP free energy by cell type". For a cell type with a measured in-cell ATP free energy, M = DG/(N_A k_B T) and every law value at that ATP free energy from the law module's law(DG_ATP=...); every other type takes the law's M, flagged. No values are carried in the code: measured values enter through IAM-Web as law-module inputs (DG_ATP_BY_TYPE). An input layer printed beside the readings; no score is moved by it.

### stage_sphere_inputs.py::donor_pressure
donor_pressure(ratio, ratio_se). The instrument database row "methyl-donor pressure". The measured SAM/SAH ratio as a free energy, ln(SAM/SAH) kT, in ATP equivalents (divided by M) and as a share of the work per restore W = 2M (one SAM, two ATP equivalents). Measured (an input), never derived; no table carried (DONOR_RATIO_BY_TISSUE when IAM-Web carries it).

### stage_sphere_inputs.py::_lag_curve
_lag_curve(t, P, tau). The nascent strand's marked share t hours after its copy, P (1 - exp(-t / tau)), with P the law's mature per-call level at the CpGs read.

### stage_sphere_inputs.py::_lag_fit
_lag_fit(t, m, n, P). The restore time tau by maximum likelihood from binomial counts (m marked of n calls at each time t) with the plateau P held at the law's value; tau is searched on a log scale from 1/100 of the first positive time to 100 times the last, and a value at the edge of that range is refused (the time points do not bound it). Its standard error is from the expected information of the binomial counts.

### stage_sphere_inputs.py::lag_loss
lag_loss(P, tau, cycle_hours). The time-averaged unrestored share of all strands in a dividing population: half the strands are new after each copy (semi-conservative copying), each new strand is restored along the measured curve, and cells sit uniformly in time since their last copy over one cycle, so u = (1/2) P (tau / T_c) (1 - exp(-T_c / tau)). With no cycle time (a cell that does not divide) it is 0.

### stage_sphere_inputs.py::copy_lag
copy_lag(times, meth, calls, x, L, eps_law, weights, cycle_hours, cycle_hours_se). Instrument database row V03, the copy-timing lag layer. From a pulse-labeled nascent-strand time course at held CpGs (marked calls of calls at known hours after the copy, pooled over the CpGs), it reads the restore time tau with the mature level fixed on IAM's Law: each CpG's per-call level 1 - q, q = loss_of_eps(EPS_LAB(EPS_DOMAIN(x, L))) (the law's steady-state maintenance error per site; law functions PER_CALL_LOSS, EPS_LAB, EPS_DOMAIN), averaged over the CpGs with the given weights. Nothing about the lag is assumed or typed: only tau is read from the counts. Beside it: the late plateau (time points at or beyond 5 tau) as the ratio of observed to the law's expected losses, with its counting standard error and state (within counting at k = 2, exceedance above or below; above means more loss than the law's mature level); and, with a measured cell-cycle time, the unrestored share lag_loss and its share of held loss, u / (u + 1 - P), with uncertainty by the delta method on tau (and on the cycle time when its uncertainty is given). Returns NOT_AVAILABLE with no time course, NOT_RUN without the looseness and loose share, NOT_ASSESSABLE when the times do not bound tau. An input layer: it moves no score.

### stage_sphere_inputs.py::_lag_fit.nll
Inner helper of _lag_fit: the negative log-likelihood of the sample's time course for a trial restore time, counts binomial at the lag curve's level with the mature level fixed on the law (per-site steady-state maintenance error).

### stage_report_safeguards.py::_text
The rendered report as plain text (scripts, styles and the drawn gauge left out; paragraph breaks kept).

### stage_report_safeguards.py::_sentences
Splits plain text into sentences and lines for the claim scan.

### stage_report_safeguards.py::claim_scan
claim_scan(text, dataset_labels). Every sentence of the rendered report against the allowed wording: disease or population claims (the earlier report's list), the retired word for the reference point outside a dataset's own label, the retired names, the balance named by its lepton name, internal identifiers, and any mention of automated assistance. Each hit with its kind and sentence.

### stage_report_safeguards.py::_walk
Walks the bundle's nested records with their paths.

### stage_report_safeguards.py::development
development(o, text). Requires nothing: the chain labels no reading by status, and public_wording removes any status word from every page and bundle it writes. Kept so the safeguard record keeps its shape.

### stage_report_safeguards.py::scope
scope(o, text). The scope lines the report must carry (specimen, platform, research use only, not a diagnostic test, the laboratory term's provenance); missing lines are listed.

### stage_report_safeguards.py::red_flags
red_flags(o). From the bundle only: every exceedance (monitor and re-check; never a diagnosis), every reading not available or not assessable with its reason, every cell read on the pooled kappa, and the development build note.

### stage_report_safeguards.py::red_flags.add
Adds one red flag once (the same flag from two paths is listed once).

### stage_report_safeguards.py::read
read(o, text, dataset_labels). The instrument database row "report safeguards". All four checks, PASS only when the claim scan, the development labels and the scope pass. Called by run_sample.py after the report is written (bundle key report_safeguards).

[Contents](README.md) · [Previous](DC_38_21b_the_iamcell_atlas_v3_how_to_rebuild_ever.md) · [Next](DC_40_the_planted_checks_registered_in.md)
