[Contents](README.md) · [Previous](DC_43_the_information_sphere_and_the_held_bare_ent.md) · [Next](DC_45_instrument_walk_throughs_how_the_code_carrie.md)

## Sequencing intake and Stage Q2

### stage_law_sphere.py::reading_v3
One sample on IAM's Information Sphere against the atlas v3 expected point: per pixel, the angle to the law's point and its alarm over the counting floor; the angle to the atlas's measured point; the maintenance error rate; kicks, phi and ATP equivalents per restore from the observed hold; the halves (strand to strand). Whole-sample and per-region summaries pool counts (pile-ups left out). This is the only Information Sphere reading.
 The maintenance error rate (hold_vs_law): the isolated losses the held-error counter finds on the pixel's qualifying molecules over the counter's EXACT expectation on those same molecules under the law in the sample's own cells (expect_v3's X["exact"]), divided by the laboratory's term through the law module: hold_vs_law = A_CONTROL_FREE(observed rate, exact expected rate), ATLAS_TERM_LAW the atlas laboratory's (measured by role; a sample from another laboratory carries its own). A pixel is read at >= MIN_OPP chances. The raw ratio is kept as hold_vs_law_raw. On a planted copy drawn on the law the per-CpG form it replaces read 1.254 +- 0.011 and the exact form 1.011 +- 0.009; the per-CpG form is gone from the output. The angle compares per-CpG levels and carries no laboratory term. phi = ln(odds)/M (PHI_OF_ODDS).

Adds the held-versus-lost balance, read like for like on the counter's exact read: per pixel and per tissue job and whole,
held_lost_balance = BALANCE_OF_EPS(isolated-loss rate over the laboratory term) and held_lost_balance_law = BALANCE_OF_EPS(the law's expected rate
through the counter at the same molecules), with held_lost_balance_se from the exact read's counting error. Without the sample's qualifying
molecules the record says it was not read. The per-CpG pairing (the counter's rate against the opportunity-weighted law level) is not used: on a
planted sample on the law it read 0.35103 against 0.34731 (not consistent), while the exact pairing read 0.35103 against 0.35077 (u 0.00022,
consistent). The earlier summary's undefined name is removed.

Read the held-versus-lost balance beside its law value in the same record; both come from the counter's exact read. A missing balance means the
sample's molecules were not available to the exact read.

The headline hold: hold_vs_law is read on held-only molecules (X['exact_held']) whenever any carries an expectation, and hold_vs_law_basis says which basis was used. The all-molecule reading is kept as hold_vs_law_all_molecules: it also depends on the expectation's model of non-held calls inside held molecules (calls treated as independent at population levels), which over-expects isolated losses on real, coherent molecules (atlas libraries 0.925 there against 0.992 held-only).

Metering uncertainty of the whole-sample readings (Handbook K25). After summ(live) gives the whole-sample readings, block_se adds each one's SE. The hold readings are counts: held_err_se = sqrt(h (1 - h) / n x phi_c), h the steady-state maintenance error over n chances at the units read (pile-ups left out), phi_c = max(1, halves^2) the run's copy overdispersion from its two random read halves; kicks_held_se = held_err_se / (h (1 - h)) (E_OF_EPS's derivative), phi_se = kicks_held_se / M (PHI_OF_ODDS), coins_per_restore_se by a centered difference of COINS_OF_PUSH(push_for_odds((1 - h)/h)); hold_se_basis states the chances and phi_c. The genome-wide sums (angle_law_rms, alarm_law, fidelity_law, power_factor, halves, angle_atlas_rms, angle_law_atlas_rms) take the spread over BLOCK_BOOT = 200 resamples of genome blocks of BLOCK_UNITS = 500 contiguous units (the units lie in genome order): per block the subtotals each reading needs are kept (squared angles and units read, squared counting floors, read-half disagreement and its floor, squared angles to the atlas and between law and atlas), the blocks are drawn with replacement by a multinomial weight, and each reading is recomputed from the weighted subtotals as summ computes it from the units. floor_rms is the counting expectation at the sample's depth and carries no SE. With fewer than 20 blocks block_se records NOT_ASSESSABLE. Every SE is the sample's own term u; the operating range adds W (OPERATING_HALFWIDTH), and against the same person the person's sixth cancels (WITHIN_PERSON_HALFWIDTH). Planted check W_SPHERE_BLOCK_SE.

### stage_law_sphere.py::origin_weights
Read by origin. Each qualifying molecule's weight of coming from a called cell: the called cells' mixture likelihood of its calls (each cell at its per-call levels, in its share) against the full surface, every call at equal odds, the law's upper fixed point. The unnamed share is fitted by EM over the molecules. On a planted set (5 % unnamed, half loose, half held where the called cells are bare) it fitted 0.051; called-cell molecules kept weight 0.995, loose unnamed molecules 0.11, held-where-bare unnamed molecules 0. The weights enter the whole-sample count; the unnamed share and molecules are reported (origin), never dropped from the record.

### stage_law_sphere.py::reading_v3.block_se
Inner function of reading_v3 (Handbook K25): the SEs of the whole-sample readings, by counting for the hold readings and by genome-block resampling for the genome-wide sums; see reading_v3.

### stage_law_constants.py::BALANCE_OF_EPS
BALANCE_OF_EPS(EPS) = (1 + EPS/(1 - EPS))/3, the held-versus-lost balance of a steady-state maintenance error (lost/held = EPS/(1 - EPS)). DERIVED (identity):
BALANCE_OF_EPS(EPS_LAW) = Q_CELL exactly. 1/3 when nothing is lost; 2/3 at equal odds. Decision F07.

### stage_law_constants.py::GAUGE_LOW_HELD
Generated from IAM-Web eq:GAUGE_LOW_HELD: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::GAUGE_HIGH_HELD
Generated from IAM-Web eq:GAUGE_HIGH_HELD: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::GAUGE_LOW_RATE
Generated from IAM-Web eq:GAUGE_LOW_RATE: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::GAUGE_HIGH_RATE
Generated from IAM-Web eq:GAUGE_HIGH_RATE: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::GAUGE_LOW_ODDS
Generated from IAM-Web eq:GAUGE_LOW_ODDS: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::GAUGE_HIGH_ODDS
Generated from IAM-Web eq:GAUGE_HIGH_ODDS: the gauge's fixed point read through the reading's own formula, so the report's floor and ceiling marks come from the law module and are never typed.

### stage_law_constants.py::PER_CALL_LOSS
Generated from IAM-Web eq:PER_CALL_LOSS: PER_CALL_LOSS(EPS) = EPS, the per-call loss at a maintained CpG is the law's per-site steady-state maintenance error.

### stage_neighbor_protection.py::unit_classes
unit_classes(held, unm, loose). Per unit of the Information Sphere: held when held CpGs are the majority of its classified CpGs, unmethylated when unmethylated CpGs are, else loose (empty when it has none).

### stage_neighbor_protection.py::distance_to_held
distance_to_held(cls). The number of units from each unit to the nearest held unit on either side, in unit order (0 for a held unit; a large number where there is none).

### stage_neighbor_protection.py::window_looseness
window_looseness(held, unm, loose, reach). The unmethylated side's counted domain looseness per unit: loose CpGs over classified CpGs within plus or minus reach units, the unit itself left out (the same window as stage_bare_side.read).

### stage_neighbor_protection.py::_fit
_fit(S, O). The fall-off curve s(d) = s_inf (1 + b exp(-d / lambda)) fitted to per-distance strays S over opportunities O (d = 1 to 30), by weighted least squares with counting weights, lambda profiled on a log grid from 0.5 to 30 units. Returns s_inf, b, lambda and the weighted residual sum.

### stage_neighbor_protection.py::_sums
_sums(d, strays, opp, units). Per-distance sums of strays and opportunities over the given units (distances 1 to 30).

### stage_neighbor_protection.py::law_expected
law_expected(x, opp, L, kappa, meter). The law's expected strays per unit: opportunities times (STRAY_DOMAIN(x, L, kappa) + meter), x the unit's counted looseness and the meter the sample's own non-conversion background per call.

### stage_neighbor_protection.py::falloff
falloff(d, strays, opp, units). The research reading of row D09: the fitted fall-off of the stray rate with distance from held region.

### stage_neighbor_protection.py::read
read(held, unm, loose, strays, opp, L, kappa, meter, blocks, boot, seed, reach). Row D09 on one sample, like for like: the observed fall-off and the law's expected fall-off at the same unmethylated units, fitted the same way, and their difference in b and in ln lambda, with standard uncertainties by bootstrap over blocks of units. The state says whether the fall-off is the law's domain term (both differences within k = 2) or departs from it. Research: not called by the one button; the row's decision between its options needs atlas libraries.

### stage_cross_calibration.py::_stats
_stats(d, m). The bias (mean difference), the standard deviation of the differences and the slope of the difference on the mean (a proportional bias).

### stage_cross_calibration.py::bland_altman
bland_altman(a, b, groups, boot, seed, log). Row T10, the cross-calibration of two routes to the same reading. Per library the difference ln b - ln a (both readings on the law's scale, 1 on the law) and the mean; the bias with its standard uncertainty by bootstrap over whole groups (cell types) scaled by sqrt(G/(G - 1)) for G groups (the bootstrap of G groups gives (G - 1)/G of their sampling variance); the 95 % limits of agreement bias plus or minus 1.96 sd with their uncertainty; the proportional slope; and the verdict by the agreed rule, the bias against 0 at k = 2. A commissioning record, never a reading of a sample.

### stage_cross_calibration.py::main
The command line of row T10: reads a table of paired readings (two columns and an optional group column) and writes the agreement record as JSON. It is a series tool: the one button reads one sample and never calls it.

### build_atlas_calibration.py::build
Builds the atlas calibration file `Runtime Matrices/Atlas_Law_Calibration/atlas_law_calibration_v3.json` from the atlas laboratory's per-library maintenance readings, one row per library (each atlas library read by the one button as its own cell type on the sequencing atlas v3; a library read twice counts once). Each column's residual is its median reading divided by the law module's ATLAS_TERM_LAW. Its standard uncertainty on the ln scale is SD_PERSON_LN_HELD x sqrt(v_n), where v_n is the variance of the median of n unit normal draws (1, 1/2 and 0.449 for one, two and three libraries). A column is on the law when |ln residual| is at most 2u (k = 2). Built from all 174 libraries of 73 cell types, with the earlier term 0.9193 (95 % 0.9091 to 0.9364), and is rebuilt with the held-call term 1; 20 columns read off the law. The three megakaryocyte libraries come from another laboratory's sequencing and are not in it.

### build_atlas_calibration.py::var_median
Builds the atlas calibration file `Runtime Matrices/Atlas_Law_Calibration/atlas_law_calibration_v3.json` from the atlas laboratory's per-library maintenance readings, one row per library (each atlas library read by the one button as its own cell type on the sequencing atlas v3; a library read twice counts once). Each column's residual is its median reading divided by the law module's ATLAS_TERM_LAW. Its standard uncertainty on the ln scale is SD_PERSON_LN_HELD x sqrt(v_n), where v_n is the variance of the median of n unit normal draws (1, 1/2 and 0.449 for one, two and three libraries). A column is on the law when |ln residual| is at most 2u (k = 2). Built from all 174 libraries of 73 cell types, with the earlier term 0.9193 (95 % 0.9091 to 0.9364), and is rebuilt with the held-call term 1; 20 columns read off the law. The three megakaryocyte libraries come from another laboratory's sequencing and are not in it.

### chain_trace.py::_sink
Opens this process's own event file (events_<pid>.jsonl) on first use, so forked worker processes keep their own record.

### chain_trace.py::_emit
Records one event unless the tracer is already at work in this thread (a re-entry guard: the tracer never records, or waits on, its own steps).

### chain_trace.py::_rel
Gives a chain file's path relative to the chain folder.

### chain_trace.py::_chain_frame
Walks up the call stack to the nearest chain function (outside the tracer): the function a file touch or program is credited to.

### chain_trace.py::_key
Names a function as file::qualified name.

### chain_trace.py::_prof
The profile hook: records each chain function the first time it is called, with the chain function that called it. Watches only; changes nothing.

### chain_trace.py::_file
Records one file touch (opened, read by numpy, pandas, pyarrow or pysam, or looked for), with the chain function responsible, whether the file exists, and its size; each (file, kind, function) once. Runs under the re-entry guard, since it calls the existence check it wraps.

### chain_trace.py::_wrap
Wraps a file-reading function so that each call records its path before running unchanged.

### chain_trace.py::_wrap_exists
Wraps the existence checks so that a reference path the chain looks for is recorded, found or missing (a fork decided by a missing file shows).

### chain_trace.py::_wrap_programs
Wraps subprocess so that every outside program the run starts is recorded with its command.

### chain_trace.py::_Tee
Copies everything the run prints to the screen and records each line (the stage narrative).

### chain_trace.py::_install
Installs the watchers: open, gzip, bz2, lzma, numpy, pandas, pyarrow, pysam, the existence checks, subprocess, and the profile hook for every thread.

### chain_trace.py::_bundle_path
Finds the bundle the run writes (--bundle, or the report name with _bundle.json).

### chain_trace.py::_merge
Stops watching, merges every process's events in time order, summarizes each bundle section (status and reason), and writes trace.json.

### chain_trace.py::main
chain_trace.py (the chain map's tracer). Runs the one button unchanged in this process under the watchers, with the options given after --, and writes the trace whatever the exit.

### chain_trace.py::_wrap.w
The wrapper: records the path argument, then calls the original reader unchanged.

### chain_trace.py::_wrap_exists.w
The wrapper: calls the original existence check, then records a reference-looking path with its result.

### chain_trace.py::_wrap_programs.w
The wrapper: records the program's command and the chain function that started it, then starts it unchanged.

### chain_trace.py::_Tee.__init__
Keeps the real screen stream and an empty line buffer.

### chain_trace.py::_Tee.write
Writes to the screen, and records each complete printed line.

### chain_trace.py::_Tee.flush
Flushes the screen stream.

### chain_trace.py::_write
Writes one event to this process's event file, with the time since the start and the process id.

### chain_trace.py::_norm
Maps a code object's file name to the chain file it belongs to (real path, cached per name); None for anything outside the chain and for the tracer itself, so the profile hook costs one dictionary lookup per call.

### chain_trace.py::_dump_counts
Writes this process's call counts per chain function (counts_<pid>.json); a forked worker writes its counts when it exits, and _merge adds them to each function's record.

### wire_checks.py::W_EXACT_TERM
The counter at the laboratory's term: W_EXACT's synthetic atlas with the held calls planted at q = T eps (T = ATLAS_TERM_LAW), as the known-answer harness plants them. Reads the raw ratio (counted over the expectation from the atlas law levels), the reported ratio (raw / T) and the truth (counted over the expectation from the planted levels, which must be 1), and the raw ratio predicted from counting alone. It locates any offset between the counter, its expectation and the laboratory's term.

### wire_checks.py::W_PERCELL_SEP
Planted check of component separation: four cells on 300,000 all-held CpGs with correlated domain looseness, the laboratory's term on held calls, an unnamed cell's loss, shares perturbed by their errors; on the law and with planted readings (1, 1.4, 0.8, 1.2). Passes when each mean is within 2 SE of its planted value, each interval covers in at least 85 % of seeds, and the unnamed loss is recovered.

### wire_checks.py::W_PERCELL_SEP_NOISE
Planted check that noise map 1 does its job in the separated reading: each cell's level departs person to person at each CpG by a planted sigma2; read with the person term the fit's dispersion is near 1 and every score covers its planted value; read without it the dispersion exceeds 1.1.

### wire_checks.py::W_PERCELL_MAPS
Planted check of the maps in the unique-runs reading: masked CpGs leave every molecule; the person term restores 95 % coverage when people differ site by site (counting alone covers about 86 %); the covariance factor equals sum_factor.

### wire_checks.py::W_NEEDED_READABILITY
Planted check of the sequencing needed decision (present against stand-in): a present cell at readability 0.68 is kept (the earlier share test removed it), a stand-in reading 0.05 of its share is not.

### wire_checks.py::W_SEP_PHI
Planted check of the separated score's noise test: losses drawn with copy overdispersion 1.5; with every writer named each cell reads its planted 1 and is OK; a writer at 0.25 left out of the shares is flagged.

### wire_checks.py::W_STANDIN_NULL
Planted check of the stand-in null: a residue of fully unmethylated molecules (0.004) that no called cell owns; the fit at twelve uncalled cells reads the null (0.0042); a stand-in called at 0.03 is refitted out against it and would pass against zero; present cells at readability 1 and 0.68 are kept.

### wire_checks.py::W_SPHERE_BLOCK_SE
Planted check of the whole-sample SEs (K25): a Sphere of 3,000 units (held at 0.955 with steady-state maintenance error 0.045, unmethylated at 0.02, loose at 0.3-0.7), read 40 times with fresh counting noise (about 15 calls in each read half, about 40 held chances a held unit); the SE from one sample against the scatter over the 40 replicates, within a factor 1.6: steady-state maintenance error 1.10, energy held 1.11, share of one ATP 1.12, halves 1.06, angle 0.78, alarm 0.80.

### stage_percell_sep.py::fit
Fits the whole sample's losses at every CpG all called cells hold as the sum of each cell's part (component separation) plus an unexplained loss, weighted by counting and the person term (noise map 1). The fit's scatter (Pearson dispersion) is judged against the sample's own copy overdispersion phi_ref, measured from its two read halves at the same CpGs: beyond phi_ref x (1 + 2 sqrt(2/dof)) a writer the shares do not name is present and the values are kept but not reported as the cells' scores. Judged against counting alone (the earlier limit), every cell of every known-answer sample was flagged although every writer was named (scatter 1.37 against read-half noise 1.53); against the measured noise only the sample with a missed 25 % megakaryocyte share is flagged (3.12 against 1.49). Planted check W_SEP_PHI.

### wire_checks_sphere_globe.py
Planted checks of the Information Sphere and Globe wiring, with known answers on small synthetic inputs (under a minute, under 1 GB). Registered in wire_checks.py as W_SPHERE and W_GLOBE, and runs alone: `python3 wire_checks_sphere_globe.py`.

- **W_SPHERE:** stage_law_sphere on a synthetic two-chromosome atlas (chr1, chrX). Each pixel's chromosome comes from expect_v3; the whole and per-job angles to the atlas's level, and the angle between the law and the atlas, equal a brute-force rms; the restore balance is given only through the law module's function (BALANCE_OF_EPS), otherwise marked NOT_RUN.
- **W_GLOBE:** stage_globe_v3 on 30,000 synthetic pixels (chr1, chrX, chrY). A sample drawn on the law reads within every null (calls, epimutation load, clustering, dispersion, tilt, spectrum at the law's white level, entropy). Planted departures are found (less fidelity on a run of chr1 and on chrX, more fidelity on held pixels), the clustering, dispersion and tilt rise, the entropy equals brute force, and the right calls equal the Locator's on the same input. Two draws of one person on the law do not differ; planted pixels do. A planted region beyond its operating limit is changed and one at the law is not. A planted monopole and dipole are measured, kept in the tilt record and removed from the map the clustering, spectrum and morphology read. Minkowski functionals: at most 2 of 10 flags outside the shuffle null at k = 2 on the law, more than 2 on the planted sample.
### Which code reads each atlas map
IAM-Web table map_consumers names, for each atlas map a reading depends on, the code that must read it and why; the chain's checks hold each link (status REQUIRED).

| Map | Read by | For |
|---|---|---|
| AT05 noise map 1 person variance (tier1 sigma2) | stage_percell_law.py | the person term in the unique-runs per-cell score's error |
| AT05 noise map 1 person variance (tier1 sigma2) | stage_percell_sep.py | each site's person term in the separated per-cell score |
| AT05 noise map 1 person variance (tier1 sigma2) | stage_seq_atlas.py | the Deconvolver weights each marker by its reference spread, built from tier1 sigma2 plus counting (jobs/deconv_ref_v3.py) |
| AT06 noise map 2 counting part (tier1 d2, c2) | stage_percell_sep.py | counting variance per site (binomial, confirmed by noise map 2) |
| AT08 person covariance along the genome | stage_percell_law.py | every score's error over correlated neighboring sites |
| AT08 person covariance along the genome | stage_percell_sep.py | every score's error over correlated neighboring sites |
| AT16 masks (sex chromosomes, chrM, allelic) | interface/run_sample.py | the per-CpG counts zeroed at masked sites before every per-CpG reading |
| AT16 masks (sex chromosomes, chrM, allelic) | stage_percell_law.py | allelic one-halves kept out of the unique-runs score |
| AT17 plasma background | interface/run_sample.py | the separated reading fits the background as its flat unexplained loss at all-held CpGs; set beside the fragment channel background (all-unmethylated side) |
### stage_percell_sep.py::read
Gathers every CpG all called cells hold (atlas v3 classes), the law's expected loss there for each cell, the counts and noise map 1's person variance, measures the sample's copy overdispersion from its read halves at those CpGs (stage_deconv_tools.measure_phi), and calls fit; the unknown and background shares enter as fixed offsets.

### stage_percell_sep.py::_infl
The covariance along the genome in the separated reading: 1 + (F - 1) p, with F the share-weighted sum_factor at the mean run of consecutive CpGs used and p the person term's mean share of each site's variance; multiplies the fit's covariance.

### stage_witnesses.py::witnesses
Stage 6 of identification: each called cell's independent witnesses, read from what the chain has already measured on the sample: its birthmarks stacked with brilliance weights (z >= 2), the ILC matched filter and the tools' stack, its own unique runs (held and bare, share at least 2 SE above 0), its own valleys, its molecules read by origin, each molecule's assignment over the present cells, the sibling markers that separate it from a cell of its own lineage, the second method's agreement, and the law fingerprint naming its type. Each witness is recorded as for or against; a cell two witnesses speak against is not confirmed: each_cell.cells[cell].confirmed = False and its separated score's status NOT_CONFIRMED. Planted check W_ID_WITNESSES.

Evidence families: three more witnesses join (the marker halves, family 2; the restore balance on the cell's own molecules and the Information Sphere's with-and-without angle, family 3), and the confirmation rule is the families' rule (stage_id_families.verdict) rather than a count of witnesses against. A cell not confirmed has its scores withheld with the reason.

Each cell's needed-share test is a witness (share_at_own_bare_runs) and is decisive: a cell that fails is not confirmed whatever the family vote, and is listed in refit_without; the record keeps needed, refit_without and needed_rule.

The own-unique-runs witness on the unmethylated side supports a cell only when its molecule share exceeds the sample's stand-in null by 2 combined SE (its own and the null's spread), not merely zero.

### stage_witnesses.py::witnesses_array
Stage 6 on an array: each called cell's witnesses an array can give, by family (the second method, family 1; the marker halves and the birthmark stack, family 2; the Sphere's with-and-without angle, family 3) and the family rule. Molecule witnesses and the law fingerprint need reads and do not exist on arrays; the record says so. An unconfirmed cell's per-cell array readings are marked withheld with the reason.

### stage_witnesses.py::add_footprint
The nucleosome footprint as an evidence-family-3 witness, run after the fragment channel. Each called cell's coverage dip at its own unique unmethylated runs (fragment_channel.F2). The full dip of a pure cell is calibrated in the sample on its brightest confirmed cell (dip over share), as Planck sets its gain on its brightest calibrator. A cell supports when its dip is at least 2 SE and not more than 2 SE below share x full dip; it speaks against when the dip falls more than 2 SE below that prediction. The family verdict is recomputed, a newly unconfirmed cell's scores are withheld with the reason, and both side-by-side tables are rebuilt. Needs a BAM (fragment ends).

### stage_witnesses.py::needed
The needed-share test (ID-CONFIRM-STRICT). For one called cell: its molecule share pi at its own unmethylated runs (runs every other atlas cell holds methylated; the unmethylated-side reading of each_cell) against its called share. z = (pi - share) / sqrt(se_share^2 + se_pi^2), with se_share from the 95 % interval (width / 3.92) and se_pi = sqrt(phi pi (1 - pi) / molecules), phi = 2 (the copy overdispersion from read halves). Needed when z >= -2 (one-sided, k = 2). None when the unmethylated side was not read or fewer than 30 molecules. Only the cell, or a tissue the atlas does not hold, leaves unmethylated molecules at those runs, so a lookalike standing in for an unnamed tissue, or a relative, carries far less than its share there.

Takes null = each_cell.standin_null and records the stand-in used (pi, spread, cells), or states that the null was not read and zero was used.

### stage_witnesses.py::_pi_se
Counting SE of a molecule share over the molecules read, inflated by the copy overdispersion phi. Replaces the rate's SE that the unique-runs witnesses had used for the molecule share.

### stage_witnesses.py::present_or_standin
The needed decision: two states for a called cell at its own runs or probes. Present: its own molecules (or level movement)
are there in proportion to its share, m ~ N(r s, sqrt(se_s^2 + se_m^2)) with r its readability there (r = 1 when every one of its molecules
reads as its own). Stand-in: almost none are, m ~ N(0, se_m). The cell is needed when the present state is the more likely of the two at
r = 1, the same weight to each: a relative or a lookalike standing in for an unnamed tissue reads near 0 and fails; a present cell whose
readability at its own runs is below 1 (few runs, levels that vary along them) is not mistaken for a stand-in. readability = m / s is kept
as its own reading. The earlier form (m not more than 2 SE below s) tested whether the share is exact, a different question, and removed a
present megakaryocyte at 25 % (readability 0.68) on the known answers. Sequencing only: molecules of an absent cell are not
there to count, while a present cell's own molecules can read below 1. Arrays keep the share test (array_needed): the probe estimate is
linear, so a present cell reads its full share, and a stand-in leaves a residue rather than zero.

The stand-in state is centered on the sample's own null (null_m, null_sd from each_cell.standin_null), not on zero: on the full-mix known answer two absent cells read 0.0052 and 0.0033 at their own runs with 21,000-45,000 molecules, far enough from zero to pass, and inside the residue an uncalled cell reads. Planted check W_STANDIN_NULL.

### stage_compare.py::table
Every identification tool's finding for each candidate cell, side by side, as Planck compared its separation methods: the Deconvolver's called share and interval, the all-cell fit, the second method (unconstrained inverse-variance), the banana (bounded posterior), the birthmarks stacked with brilliance weights, the matched filter (constrained ILC), the tools' own fit, molecules read by origin, the law channel, the cell's own evidence z, reliability by injection and the witnesses. A row for every cell any tool names. Each share-type reading is compared with the Deconvolver's share (agree when within 2 combined standard errors). Tools that read the same markers through the same model agree with one another by construction; the birthmark stack reads other CpGs and is the independent column. Nothing here changes a result.

Readings grouped by evidence family: family 1 the same markers through a different method, family 2 different CpGs (birthmarks, the two marker halves), family 3 different physics (molecules by origin); agreement is counted within each family, the Sphere and balance witnesses and the family verdict are shown for each cell.

### stage_compare.py::_d_se
The standard error implied by a 95 % interval (its width over 3.92).

### stage_compare.py::table.add
Adds one tool's share and standard error to the row, and records whether it agrees with the Deconvolver's share within 2 combined standard errors.

### stage_compare.py::where_table
Every place a reading flags, side by side: one row per gene-library place with each reading that flagged it: the Locator's loss and gain places, the Globe's strongest called pixels, the region families' called groups (copy timing, clock sites, island regions, islands-meter runs, domain runs), unmethylated runs above the law's stray level, and the identification confidence map's markers. Places flagged by more readings come first. Readings over whole sets (never-marked islands, the Globe's totals, loose and highly methylated domains per cell, the fragment channel's runs and blocks) are listed beside it with their totals.

Fragment places: footprint blocks (labeled with the cell whose runs they hold) and size bins join the table through the gene library.

On arrays the confidence map's flagged markers are probe names; each is numbered by its CpG through the array atlas's sequencing key before it is placed, and a probe with no CpG in the key is listed as unplaced with that reason (it had stopped the table with a ValueError).

### stage_compare.py::where_table.put
Adds one reading's flag to a place's row (a second flag from the same reading is added to its list).

### stage_id_families.py::_theta
The Fisher-Rao (Bhattacharyya) angle between two methylation levels, as the Information Sphere reads it.

### stage_id_families.py::sphere_witness
The Information Sphere's with-and-without test for each cell (evidence family 3). On every pixel with at least 10 calls that holds none of the call's markers, the sample's angle theta to the law's expected point, in chi-square form 4 n theta^2. For each cell, remove it, renormalize the others' shares, and read the rise of that sum. The genome is cut into 40 contiguous blocks and z is the total over its delete-one jackknife error, so the person's own departures and the overdispersion enter the error. A cell the sample carries raises the angle everywhere when removed: it supports when z >= 2. Genome-wide, outside the call's data, on a different metric.

### stage_id_families.py::balance_witness
The restore balance on the cell's own molecules (family 3): at the cell's unique held runs, the molecules read as its own keep the held-versus-lost balance BALANCE_OF_EPS of their loss rate. It supports presence when that loss is within the operating range of the law's for the cell (on the log scale, with the person-to-person width) and the molecules' share is at least 2 SE above 0. The balance is a one-to-one function of the loss rate, so it reads the same molecules as the held score; it witnesses presence because an absent cell's runs carry no maintained record. Single-strand bisulfite reads give no dyads directly; dyads need hairpin or duplex data.

### stage_id_families.py::verdict
The confirmation rule across evidence families: family 1 (same markers, different method) must hold, meaning the cell is called and the bounded posterior detects it; family 2 (different CpGs) or family 3 (different physics) must back it with at least one witness for; and the independent witnesses against (families 2 and 3) must not outnumber those for. Returns each family's witnesses for and against and the reason when a cell is not confirmed.

Family 3 gains the nucleosome footprint.

### stage_array_identify.py::_key
The atlas's probe-to-CpG key (atlas/v2.1/sites_sequencing_key.parquet): each array probe's CpG number in the hg19 numbering, one per probe.

### stage_array_identify.py::unknown_levels
The unknown cell's levels at the array markers: at each marker the majority state of the atlas's cells (methylated when more than half the cells are above one half), at the median level of the cells on that side, as the sequencing unknown column takes the law's majority state.

### stage_array_identify.py::identify
Identification in Planck's order on an array sample. Stage 1: probes on chrX, chrY or unplaced set aside before the call. Stage 2, the array's own calibration line (own_probe_line): the array's level scale is read on its fixed probes, those every atlas cell holds (all >= 0.85) or keeps unmethylated (all <= 0.10). Their level is the same whatever cells the sample holds, so an offset or gain there is the platform's; the call reads a + g x beta, clipped to 0-1. Left in, a platform offset is absorbed by cells whose levels sit mid-range (on the first real arrays read without it, the bone-marrow progenitor columns took 3-17 % of almost every sample). Recorded as cell_shares.array_identification.calibration_line (a, g and both probe counts); NOT_APPLIED with the reason when either set has fewer than 50 probes. This is a two-number line on the array atlas v2.1's measured levels; it does not place the law's levels on an array. Stage 3: each probe weighted by the reference's spread and the laboratory term (no reads on an array). Then the call (deconvolve_called) with the unknown-cell column, the called-cell refit, confirmation by each cell's own stacked contrast, the bounded posterior, lineages, the second method, reliability by injection, the confidence map and the two marker halves, probes numbered by their CpG through the atlas's key. Planted check W_ARRAY_LINE (offset 0.06, gain 0.85: g read 1.168 against 1.176; exactly the planted cells called). On 34 real arrays (450K and EPIC v1) a ranged -0.017 to 0.008 and g 0.985 to 1.044.

### stage_array_identify.py::array_stack
The birthmark stack on an array (evidence family 2): each cell's stable identifiers (atlas v3 identifiers_stable) at the probes that carry them, each probe taken as 100 effective calls (a counting SD of 0.05 at one half), read by stage_atlas_layers.identifier_stack in the sample's own shares.

### stage_array_identify.py::array_sphere
The Information Sphere's with-and-without test on an array (family 3): every probe outside the call's markers with a level and every cell's atlas level; the angle to the share-weighted expected level in chi-square form (100 effective calls per probe); each cell removed and the others renormalized; the error from a jackknife over 40 genome blocks in the atlas's genome order.

### stage_array_identify.py::own_probe_line
The array's level scale read on its own fixed probes: probes every atlas cell holds (all at least 0.85) and probes every atlas cell keeps unmethylated (all at most 0.10). The straight line a + g * level puts the array's medians there on the expected levels' medians, so the platform's offset and gain are not read as a cell. Falls back to a = 0, g = 1 when either set has fewer than 50 probes.

### stage_array_identify.py::array_needed
The needed-share test on an array (ID-CONFIRM-STRICT). For each called cell c, the probes where c is unmethylated (atlas level at most 0.2) and every other atlas cell holds (at least 0.7). With the other called cells' share-weighted level h_p and the array's level y_p on its own fixed-probe line, each probe gives c's share s_p = (h_p - y_p)/(h_p - mu_cp). The cell is needed when the mean share is not more than 2 combined SE below its called share (probe-mean SE from a jackknife over 20 blocks, share SE from its 95 % interval). Cells that fail are listed in refit_without; the one button refits the call without them before every reading that uses the shares.

Close relatives. With 74 cell types, several close relatives share most of their unmethylated probes, so a cell often has fewer than 20 probes of its own and the test could not read it (on the first array runs no called cell had any). Where that happens the test reads the cell at the probes where its atlas level differs from the other called cells' share-weighted level by at least NEEDED_CONTRAST (0.3), either way: there the level moves with that cell's share alone among the called cells. A relative standing in for the real cell reads near 0 there and is not needed; a relative truly present reads its share. Planted check W_ARRAY_NEEDED_RELATIVE: an absent relative read -0.018 and was dropped, a present one read 0.190 against 0.2 and was kept.

### report_hb.py::_anch
The anchor of a result's entry in the report and the Handbook (res- plus the bundle key).

### report_hb.py::_merge
The bundle with any older 'development' section folded in at the top level (old bundles only).

### report_hb.py::route_of
The route of a bundle: sequencing when the run read molecules (Information Sphere, each cell, maintenance), otherwise an array.

### report_hb.py::_num
A finite float, or None.

### report_hb.py::_fmt
A number written for the report (four significant figures; thousands separated; scientific below 0.001).

### report_hb.py::headline
The one reading a node carries: its value, its standard error and its 95 % interval, from the bundle's own field names.

### report_hb.py::_law
The law module (stage_law_constants), or None.

### report_hb.py::gauge_svg
An older full-range gauge drawing (kept for callers); gauge_block is the report's gauge.

### report_hb.py::shares_svg
Composition as bars with their 95 % intervals; a cell called but not confirmed is drawn gray (its score is withheld).

### report_hb.py::table
A compact table of a bundle node (a list of rows, a table of named parts, or a flat record).

### report_hb.py::law_scale
Whether a result is a reading on the law's scale (1 = the law's point), and its side: held (maintenance; W = SD_PERSON_LN_HELD), bare (de novo writing; W = SD_PERSON_LND_BARE) or another ratio on the law (counting uncertainty only).

### report_hb.py::bands
The two operating ranges at k = 2 (GUM), around 1 in ln: against the law 2 sqrt(u^2 + W^2) (OPERATING_HALFWIDTH), and against the same person's earlier sample 2 sqrt(u^2 + (5/6) W^2 (1 + 1/K)) with K = 1 (WITHIN_PERSON_HALFWIDTH: the person's sixth cancels); u = SE / reading.

### report_hb.py::marks
The gauge's fixed points on a maintenance reading's own scale: GAUGE_LOW_HELD and GAUGE_HIGH_HELD at the atlas laboratory's term and the law's steady-state maintenance error.

### report_hb.py::gauge_block
The gauge for one reading: the full strip (floor, 1, full surface, log scale) with the reading and its 2 SE; a zoom around 1 with both operating ranges; and the sentence that places it (inside the operating range, or an exceedance right or left of 1: re-checked and monitored, never a diagnosis).

### report_hb.py::sibling_se
The standard error stored beside a bare value (key_se, or the parent's se).

### report_hb.py::_status
A node's status and reason when it is not OK (not assessed, not available, not run).

### report_hb.py::resolve
The bundle's node for a catalog result. Under a per-cell table the result is collected over every cell's name; the Information Sphere's per-unit layers are read from the run's layers file and summarized (units read, median, 5-95 %).

### report_hb.py::render
The per-sample report (REPORT-SAMPLE-MODE): every result of report_catalog.json (the IAM-Web results table, the Handbook's 'Everything IAMCell reports') placed in one of three ways: read on this sample (value, uncertainty, gauge and operating range where it is on the law's scale, tables, composition bars), not assessed on this run (with the run's own reason), or a result of the other route. Opens with a contents list naming every result under its kind and route, then 'Every result at a glance'; the Globe and the Information Sphere as pictures and in the webpage's viewers from the run's own map and layers files. Refuses to finish if any catalog result has no place. Nothing is computed: every number is the chain's own, from the bundle.

Each value states its uncertainty type from the catalog: an SE or interval when the chain gives one; otherwise 'derived from physics: exact', 'a count', 'the uncertainty of <reading>, shown beside it', or 'uncertainty not computed by the chain' (a measured reading the chain gives without an SE). Readings on the scale around 1 are matched by anchored names, so an uncertainty (hold_vs_law_se) is never drawn on the gauge; hold_vs_law_all_molecules is on the scale. Intake's success word MANIFEST_COMPLETE counts as a success.

### report_hb.py::percell_gauges
Each called cell on IAM's Law: its methylated-side and unmethylated-side readings, each with its gauge and both operating ranges; a cell not confirmed is listed as withheld.

### report_hb.py::_empty_reason
Why a result has no value on this run: absent from the record ('not written by this run'), or written without a value, with the enclosing section's status and reason when it carries them (the report had called both 'not written').

### report_globes.py::_xyz_nest
Unit vectors of every HEALPix NESTED pixel at NSIDE (the chain's own nest_pix2ang; no healpy).

### report_globes.py::_rot
Rotation that turns a longitude and latitude toward the viewer.

### report_globes.py::_view
The view rotation for a hemisphere centered on a longitude and latitude.

### report_globes.py::bin_to_grid
The picture only: values averaged onto fixed half-degree cells, chunked (kept for callers; the pictures now use the nearest-point lookup).

### report_globes.py::_disc
One filled orthographic hemisphere, each image point taking the value at its direction, lightly limb-shaded, as the published microwave-sky globes are drawn.

### report_globes.py::_lookup
The value at each direction: the nearest map pixel, or for the Sphere the mean of the 12 nearest read units (the picture's smoothing; the readings stay per unit), within a set angle.

### report_globes.py::_figure
Near and far hemispheres side by side with the color scale (the Planck maps' scale) and a footnote.

### report_globes.py::globe_png
The Globe picture from the run's map file: each pixel's departure from the law's point in standard errors (fixed range +/- 3), gray where no reading (chrX, chrY, chrM and unplaced CpGs are set aside before every reading). The Globe is not changed.

### report_globes.py::sphere_png
The Information Sphere picture from the run's layers file on the Sphere's positions (the units whose behavior differs between cell types; the rest are on the Globe). Ratios centered at 1; angles on a one-sided scale from 0 (on the law). The Sphere is not changed.

### report_globes.py::globe_spec
The Globe in the webpage's viewer (globe_viewer.py), its layers as the viewer's fixed-size textures from the run's own map file.

### report_globes.py::viewer_frame
One webpage viewer inside the report as a self-contained frame (the report stays one file that works offline).

### report_globes.py::sphere_spec
The Information Sphere in the same viewer, from the run's layers file, through the one button's own spec builder (stage_law_sphere.spec).

### report_front.py::layout
Reads report_layout.json, the report's page order and groups, shipped with the chain beside this module.

### report_front.py::_f
Formats a number for the report: integers with thousands separators, small or large values in scientific notation, others to four significant figures; a dash when absent.

### report_front.py::reading
The first reading among a plan row's results: dict(v, se, ci, unit, status, reason).

### report_front.py::units_of
A plan row's results, then its bundle keys (the register's current keys, ';'-separated).

### report_front.py::range_of
(text, verdict) for a reading on the law's scale: its operating range against the law (k = 2) and where the reading sits.

### report_front.py::_tbl
Writes an HTML table from a header and rows.

### report_front.py::_link
Links a reading's name to its full entry in the appendix.

### report_front.py::_lawval
The law's fixed values printed beside the readings that have one (E_hold, phi, eps, Q_cell, M, g/f, l*): numeric constants of the law module only.

### report_front.py::law_table
One row per reading: the field's name, IAM's name, value, SE, the operating range against the law, where it sits, the field's term.

### report_front.py::_cells
The called cells, each one's share row and its evidence-family verdict, from the bundle.

### report_front.py::composition
Section 1.1: each called cell's share, 95 % interval, resampled median and confirmation; the unknown-cell column; the share bars; the plasma background read three ways (the call's column, the calibration line's unmethylated admixture, the fragment channel's excess at all-unmethylated CpGs).

### report_front.py::evidence
Section 1.2: the evidence table, one row per called cell and one column per tool, grouped by evidence family (same markers with a different method; different CpGs; different physics), then reliability by injection and the verdict with its reason; each cell colored for, against or not assessable.

### report_front.py::per_cell
Section 2.1: each cell type side by side: maintenance at its own held runs (A), maintenance by component separation (A_sep, every CpG all called cells hold; for blood cells, whose identity sits on the unmethylated side, the only maintenance reading), de novo writing (B) and entropy, each with SE and its operating range against the law (k = 2, the person width by side) and where it sits; a reading whose SE is as large as itself is stated as not resolved.

### report_front.py::scale
Section 2.0: the law's fixed marks and the two operating ranges, printed once above the scores, from the law module.

### report_front.py::track
A chromosome track: every flagged place at its genome position (units of the run's own map, in genome order), z up for gains, down for losses.

### report_front.py::calibration
Section 5.3: the calibration line before the call (applied) beside the platform meter after the call (never applied) and the laboratory term; they should agree.

### report_front.py::noise
Section 5.4: copy overdispersion phi side by side: at the call's markers with its null test, on all the sample's units, and the call's residual dispersion.

### report_front.py::group_rows
The main-page rows of one group of the layout.

### report_front.py::front
The summary page and the main report, as HTML, with its own contents entries.

### report_front.py::regions
Section 3.2: the regions table from the Locator's gain and loss places, ranked by z (q saturates near the floating-point floor at plasma depth): locus (hg19), nearest gene and its relation, feature (CpG island or domain block), site class (unmethylated sites gaining marks, or maintained methylated sites losing them), direction, CpGs, array probes (0 = array-blind), observed over expected, z, q, beyond the operating limit, and every tool that also flags the place (where_compare). Returns the HTML and the places for the summary page.

### wire_checks_decisions.py::W_SET_ASIDE_BLACKLIST
Planted check of the blacklist bit: on the synthetic atlas, a planted list of two regions marks exactly the 1,100 CpGs inside them, names the bit beside the dictionary's set-aside bits, and with the file absent changes nothing.

### wire_checks_decisions.py::W_SET_ASIDE
The atlas dictionary's set-aside bits on the synthetic atlas, with the chain's blacklist bit switched off (it has its own check).

### wire_checks_decisions.py::_W_SET_ASIDE
The body of W_SET_ASIDE: the set-aside CpGs are zeroed in every count array, their calls recorded per bit, the record shared with the atlas-layer readings, and nothing changes without the atlas.

### wire_checks.py::W_BOUNDARY_FIT
W_BOUNDARY_FIT(): planted check of at_bound: 7 held calls with no loss read NOT_ASSESSABLE with an upper limit above 1; 4,000 molecules at the law's rate are not at the bound and read 1 within 2 standard errors.
### stage_percell_law.py::compsep_loose
Development, parked (printed nowhere): it reads each pure cell's loose share at 1 but cannot separate cells inside a mixture with short-read data. Each found cell's loose-side score C: the component separation solved a second time with three sides per cell, the cell's loosely held CpGs (atlas v3 class 3) entering as C x the layout's level there (measured by role). C = 1: the cell's loose regions as its layout holds them; below 1 written less, above 1 written more. The two-side reading of A and B is untouched. Planted check W_COMPSEP_LOOSE.

### stage_percell_law.py::_acc_arrays3
The three-side statistics of compsep_loose: as _acc_arrays, with a third column per cell at its loose CpGs (g = L there) and h = 1 only at held CpGs; weights at the nominal shares with A = B = C = 1.

### stage_percell_law.py::compsep3_solve
Generalized least squares for each cell's C (with the three-side A and B kept beside as a check, not printed); covariance scaled by the reduced chi-square when above 1; COMPSEP_SE_MAX applies to C.

### stage_percell_law.py::stats3
Empty three-side statistics for the given cells (3K x 3K normal matrix).

### wire_checks.py::W_COMPSEP_LOOSE
Planted check of the parked loose-share reading (development). three cells, 300,000 CpGs, 40 seeds per arm, C planted at 1 and at (1.0, 0.8, 1.2) with A and B off the law; passes when every planted C lies within 2 SE of its mean reading, the stated SE matches the seed scatter within a factor of 1.5, and the two-side A and B do not change.

### stage_percell_law.py::attribute_posterior
Development, kept as a tool (printed nowhere); the per-cell copy-noise reading it was built for is parked. Each molecule of three or more CpGs gets a posterior weight on each found cell from its calls and each cell's level at those CpGs (the law's level where the cell's class is held or bare, the measured layout level where loose); the shares are iterated from the molecule likelihoods. Never hard assignment. Returns the weights, the shares and each cell's weight carried by molecules whose likeliest source is another cell.

### wire_checks.py::W_ATTRIB_POSTERIOR
Planted check of the molecule attribution (development). three cells, weak and strong markers, molecules of 3 and 5 CpGs, shares down to 5 %, 200,000 molecules; passes when every recovered share is within 2 SE (molecule bootstrap) of the truth.

### interface/run_sample.py::_one_cell_type
Whether the sample is one cell type, decided by the sample's own evidence only: the Deconvolver's found cells pooled by lineage (stage_0_intake.mixture_check), one cell type unless a second lineage group holds more than 0.12. The specimen's words never decide it. It gates the sorted-cell Methylation entropy reading choice, the Methylation entropy reading tare and its declared cell (the cell found most of), the whole-sample reference note, the array per-cell gate and the whole-sample maintenance count's mixture stop. The specimen type (plasma, tissue, blood) is still taken as stated for the panel, because a molecule file cannot show it.

### public_wording.py::scrub
scrub(text). The last step on every page the chain writes: removes status labels (no reading is called commissioned, in development or signed off; the chain is pre-peer-review and readers judge each reading by their own field's rules) and words the reports never use ('healthy': the reference is the law's, and the atlas's cells are purified reference cells). Paired readings are told apart by what they read: the maintenance error rate (self-reference) beside the maintenance error rate on the law; methylation entropy against the atlas beside the entropy ratio on the law; the Clustering reading beside the Globe's clustering. Values, numbers and file paths are never changed; only wording. The rules are an ordered list in the file, specific phrases before general ones.

### public_wording.py::scrub_obj
scrub_obj(obj, keys=True). The same filter over every string of a bundle. With keys=False (the renderers' copy) every key is kept, since the renderers read the chain's own keys; the bundle written to disk renames the keys named for a status: development to law_readings, commissioning to known_answer_tests, healthy to reference_level.

### public_wording.py::scrub_file
scrub_file(path). Filters one written page or table in place and returns how many barred words are left (the bundle records the total as public_wording.leftover).

### public_wording.py::hits
hits(text). Lists any barred word still present, with its context; used by scrub_file and by the checks.

[Contents](README.md) · [Previous](DC_43_the_information_sphere_and_the_held_bare_ent.md) · [Next](DC_45_instrument_walk_throughs_how_the_code_carrie.md)
