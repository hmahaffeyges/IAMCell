[Contents](README.md) · [Previous](DC_16_8_the_array_atlas_v2_1_s_commissioning_rules.md) · [Next](DC_18_10_stage_q0_intake_for_sequencing_files.md)

## 9. Maintenance reading, each sample against its own reference: `stage_q2_selfref.py`

**What it is for.** Reading, from single DNA molecules, how well a cell holds its methylation compared with what its own state predicts.
No other person enters the reading.

**Label: from IAM's physics.** At a maintained methylated site, writing (on SAM) and erasing (on oxygen and 2-oxoglutarate) are both running. Each
interval a mark is lost with probability f and restored with probability g, so the share of maintained methylated sites that are wrong at any moment
settles at the **steady-state maintenance error**

  ε = f / (f + g),  and the holding energy is E_hold = kT ln[(1 − ε)/ε].

The balance is set by the ratio, not by how often the cell divides; division only sets how fast the balance is reached. Measured this way
on 56 healthy cell types, E_hold is {{canon:E_hold_meth:.2f}} kT per interior opportunity (`holding_energy_q2.json`).

**What is counted (one counter, two readers of the same molecules).**

- **The steady-state maintenance error ε.** On molecules with at least 6 CpG calls and at least 80 % methylated (a held run), the isolated unmethylated
  interior calls (a T between two Cs) over the interior calls. The first and last call of a molecule are never counted, because a hole
  there cannot be told from the end of the run.
- **The loose share L.** The genome is cut into tiles of 2,000 consecutive CpGs. A tile is loose when its molecules' mean methylation is
  below 0.70. L is the share of tiles (each with at least 200 calls) that are loose: how much of its genome this cell has let go.
- **No molecule is used twice.** Molecules alternate: even ones are counted for L, odd ones for ε. The reference (from L) and the
  quantity it judges (ε) never share a molecule. In a `.pat` file the alternation is by line, and a line carries every identical
  molecule with its count, so all copies of one pattern go to the same side.

**Maintenance reading's baseline (calibrated).** Across healthy cell types, ε rises in a straight line with L:

  ε_predicted = firm + slope × L,  with firm = 0.04026 and slope = 0.03462 (`selfref_line_v1.json`).

This line was measured once on 153 healthy samples of 56 cell types (a public whole-genome bisulfite atlas of purified human cells,
GSE186458), counted by this same counter. A Theil–Sen fit was used, the median of pairwise slopes, which is robust to outlying cell types.
The median distance of a cell type from the line is 0.0025. The line is stored on the raw axis this counter writes; there is no scale
factor anywhere. What the intercept means physically is derived from M alone: the paid hold loses {{canon:eps0_candidate:.4f}} per site.
A per-site loss and the counter's lone-loss reading are different quantities, so the comparison is made like for like: molecules planted at
that loss are read by this same counter (the forward table, register A6), which gives 0.0359 at the healthy clustering 1.33 and 0.0364 to
0.0333 over clustering 0.94 to 2.27, with no eraser input (in mature blood active demethylation (TET) share drops out, register A5, a lead). The stored firm,
measured in the atlas laboratory, is {{canon:lab_reading_atlas:.2f}} times that level; the blind-test laboratory's healthy samples read {{canon:lab_reading_second_lo:.2f}} to {{canon:lab_reading_second_hi:.2f}} times it: the laboratories'
reading, not the cells. The
spread of healthy cell types about this one line, about 81 % of its healthy spread, is each type's own level, set by each cell's own loose domain through the law's neighborhood terms (register A8, answered); the
measured eraser share of stem and progenitor types is one contributor to it. The slope 0.034625 is measured; the part of it that is mixing
inside a sample, about 40 %, follows from the pump (register A7, partly derived). The reading still uses the measured constants.

**The reading.** Maintenance reading = ε measured / ε predicted at the sample's own L. 1 is on Maintenance reading's baseline; above 1 is more holes than its own
state predicts. **Band v1: 0.7787 to 1.0551**, the 2.5th to 97.5th percentile of 156 pooled healthy readings.

**Built from, tested on.** The line, the shape reference and 153 of the band's 156 readings come from the same 153 healthy samples
(GSE186458); the band's other 3 readings are from a second laboratory (GSE49627). So the band describes the healthy spread inside the
set the line was measured on. What commissioned Maintenance reading was the sealed grand test on held-out samples from a third study: healthy CD8 T
cells, of which 8 were read (5 declined by the shape check) and 7 read Normal (bar: at least 75 % inside, at least 8 read).

**The sample-shape check (a gate).** A sample is read only if the 10th percentile of its tile means is at most 0.0543 below the lowest
healthy sample of its own cell type. The margin is the 90th percentile, over the 53 cell types with at least 2 healthy samples, of the
spread of that percentile within a type. It is computed from the reference, never typed. A cell type with no healthy reference is not read.

**The stamp.** Every output this stage writes carries a chain stamp: the stage, a SHA-256 of the chain's code, a SHA-256 of the result,
its inputs, the Master Testing Manifest rows it belongs to, and the time. The line, band and shape reference are refused if they were
edited after the chain wrote them, because the result's hash no longer matches its stamp.

**How to break it.** Plant isolated holes into held runs of a constructed BAM: ε and Maintenance reading must rise (release check V7 does this through
the one command). Hand it a cell type with no healthy reference: it must not read. Edit one number in `band_v1.json`: the chain must refuse it.

**The physics, step by step.** From IAM's Law to the number Maintenance reading prints, each step marked derived, calculated, measured, calibrated or
open, with the register row that decides it. Every number can be recomputed with a calculator or the one-line commands of the Inputs section.

1. **The law at the DNA (derived from two measured inputs).** Holding a mark costs energy paid at the surface that holds it, at that surface's
   own temperature. For the cell the surface is the DNA at T = {{canon:T_cell:.2f}} K (measured, A11) and one ATP is one ATP,
   ΔG_ATP = {{canon:dG_ATP:.0f}} J/mol (measured, A10). M = ΔG_ATP / RT = 54000 / (8.314462618 × 310.15) = {{canon:M_cell:.2f}} thermal kicks per ATP.
2. **The floor (derived, A1).** A mark held behind a wall of M kicks with one ATP per copy is lost with probability 1/(1 + e^M) = {{canon:eps_floor_cell:.3g}},
   disorder {{canon:H_min_cell:.1e}} bits: the gauge's left end, millions of times below any reading. Established neighbor: the one-step copy
   limit 1/(1 + e^x) of Sartori and Pigolotti (E3).
3. **The price of one restore (derived, A2).** One S-adenosylmethionine costs two ATP equivalents (ATP → AMP + 2 Pi, adenylate kinase at equilibrium), so
   each restore is pushed by w = W/kT = 2M = {{canon:W_restore:.2f}}. A constant push is the best profile two ATP equivalents can buy (derived, A3).
4. **The paid hold (derived, A4).** A driven first passage over the push gives the ratio of restores to losses
   odds(w) = (w/2) / (1 − (1 − e^−w)/w) = {{canon:odds_restore:.2f}}. Lost with probability f and restored with g each interval, the steady-state maintenance error
   settles at ε = f/(f + g) = 1/(1 + odds): ε0 = {{canon:eps0_candidate:.4f}} per site from M alone. The balance is a ratio, so it does not depend on
   how often the cell divides. The blind test (an unseen laboratory, 54 libraries) met, B cells on watch.
5. **The holding energy and the held share (derived, A4 and P4).** E_hold = kT ln[(1 − ε0)/ε0] = ln(odds) = {{canon:E_hold_candidate:.3f}} kT and
   φ(M) = E_hold / M = {{canon:phi_candidate:.4f}} (about ln(M)/M); measured on 56 healthy types {{canon:E_hold_meth:.3f}} kT and {{canon:phi:.4f}}.
6. **England's bound, the established neighbor (calculated, E7).** By England (2013, eq. 6) holding a mark at error ε costs at least kT ln(1/ε) of
   heat per interval, even when the mark never changes: {{canon:England_hold_heat_kT:.2f}} kT at ε0, which is E_hold + ln(1/(1 − ε0)) on the same ε0
  (an identity, not a second estimate), and exactly M, one ATP, at the floor. Still to check: that a held mark's loss is England's reverse step.
7. **The counter (calibrated, A14).** Two readers of the same molecules, alternating so that no molecule is used twice (even lines or molecules
   to L, odd to ε). The steady-state maintenance error ε: on held runs (at least 6 CpG calls, at least 80 % methylated) the isolated unmethylated interior calls (a T
   between two Cs) over the interior calls; the first and last call are never counted. The loose share L: of the tiles of 2,000 consecutive
   CpGs with at least 200 calls, the share whose mean call is below 0.70. A per-site loss e and the counter's lone-loss share are different
   quantities: with no qualifying rule a molecule shows e(1 − e)² (0.0407 at e = ε0; `stage_q2_selfref.held_err_length`), and the qualifying
   rule (a short molecule carrying a second loss fails to qualify) and clustering lower the raw steady-state maintenance error further.
8. **The forward table: ε0 through the counter (derived, A4 and A6).** Molecules planted at ε0 per site, with no eraser input, and read by
   this counter (a synthetic known-answer script (development record); 3 samples of 120,000 planted held molecules per point, nine GitHub
   runs 43991012677 to 43991157818) give the raw steady-state maintenance error at each clustering (coupling → steady-state maintenance error): 0.94 → 0.0364, 1.24 → 0.0360,
   1.42 → 0.0357, 1.52 → 0.0352, 1.75 → 0.0348, 1.89 → 0.0346, 2.13 → 0.0341, 2.15 → 0.0337, 2.27 → 0.0333.
   At the healthy clustering 1.33 the level from M alone is 0.0359 (length-corrected 0.0400). No eraser share enters: in mature blood it drops
   out (A5, a lead: all eight type-laboratory readings of the blind test sit 0.96 to 1.17 of this level with none). In stem and progenitor types the
   measured eraser share (13.6 % in stem cells, about 5 % in hematopoietic progenitors) is part of that type's distance from the line, a
   contributor to each type's own level (A8), not a separate item.
9. **The line (measured; intercept derived, slope partly derived).** ε_predicted = firm + slope × L, one line for every cell type, read against
   each sample's own loose share; no atlas enters the prediction. The chain's line v1 (`selfref_line_v1.json`) is measured: firm 0.04026 and
   slope 0.034625 on 153 healthy samples of 56 types. Its firm is {{canon:lab_reading_atlas:.2f}} times the level from M alone in the atlas laboratory; the blind-test
   laboratory's healthy samples read {{canon:lab_reading_second_lo:.2f}} to {{canon:lab_reading_second_hi:.2f}} times it: the laboratories' reading, not the cells. About 40 % of the slope is mixing inside a sample and follows from the pump
   when the restore push scales with the held share of the neighborhood (A7, partly derived, replicated in a second laboratory, median ratio
   1.03); the rest is cell type and completes with A8.
10. **The reading (measured against the line).** Maintenance reading = ε measured / ε predicted at the sample's own L (`stage_q2_selfref.reading`). The chain
    reads A on the measured line v1 (the default); A on the derived line of step 8 is read beside it where the sample's clustering is in range.
11. **The band (measured, A9).** Band v1, 0.7787 to 1.0551: the 2.5th to 97.5th percentiles of 156 pooled healthy readings on line v1, commissioned
    on healthy CD8 T cells. Band v2 is to be rebuilt on the derived line from the joint run's healthy atlas libraries, and the default line
    switches to the derived line together with it. `stage_v4.counting_error` gives each reading's binomial counting range,
    √(ε(1 − ε)/n) for n chances, as a share of the band's width.
12. **The shape check (measured gate).** A sample is read only if its tiles' 10th percentile is no more than the margin 0.0543 below the lowest
    healthy sample of its type (`shape_reference_v1.json`), because a genome let go beyond any healthy sample of its type is not a state the
    line can be read from.
13. **Coupling and its null (calculated null; physics open, CP1).** `stage_q2_selfref._coupling`: adjacent pairs of unmethylated calls on held
    molecules over Σ k(k − 1)/L, the number random placement gives a molecule of L calls with k losses; 1 for independent losses, counted
    exactly. Healthy: naive T 1.29 to 1.33, central memory 1.43 to 1.44, effector 1.52 to 1.58. It matters for step 8: at the same error share,
    clustered losses lower the lone-error count, which is why the derived intercept is read at the sample's own coupling. coupling-A
   (`stage_coupling.read`) is the coupling over the healthy coupling of the type (`coupling_reference_v1.json`). No law term enters it; a candidate (development, not used) is a restore crew working along stretches, coupling = 1 + (mean skip length − 1) × (share of losses from skips).
14. **Run lengths (calculated; development, CP1).** `stage_q2_selfref._runs_expected` gives the exact expected number of runs of 1, 2, 3, 4 and 5
    or more consecutive losses when a molecule's own k losses fall at random among its L calls; `_loss_runs` gives the observed runs and
    loss_run_ratio = observed / expected: 1 for independent point losses, below 1 when losses come in stretches. Synthetic: independent 0.999,
    paired 0.538. It separates double loss (both strands lost before the crew arrives; an A8 candidate) from independent loss.
15. **The tile line (calculated; development, T2).** `stage_q2_selfref._tile_line`: the steady-state maintenance error pooled in tiles judged firm (mean call ≥ 0.70)
    and loose, each tile's mean call from the even half and its steady-state maintenance error from the odd half, and in four bands of tile mean call. If the line
    is local, firm tiles read the line at L = 0 (about 0.0403) and loose tiles at L = 1 (about 0.0749). Synthetic met exactly (firm 0.027455
    against 0.02745 planted).
16. **The meter (calibrated, measured per library; A17, T1, S2).** The meter's own false marks are measured and recorded, never subtracted from a
    reading. conv_fail: the share of non-CpG cytosines read as C (incomplete bisulfite conversion; on genomic sites it also counts real CpH
    methylation in neurons and stem or progenitor cells). tc_err: T read as C on the top strand, A as G on the bottom, at non-CpG positions,
    base quality at least 20. The meter = conv_fail + tc_err, a quarter to a third of the raw unmarked-side rate in healthy blood
   (A17). conv_fail_lambda: every cytosine of an unmethylated lambda spike-in read as C (`stage_q2_selfref.lambda_meter`), free of
    real CpH. end_damage: the lone-loss rate one and two calls from a molecule's nearer end minus four to six calls in (`meter_end_damage`);
    above 0.002 the library is a noisy meter, still read, never a healthy reference. The islands meter: sites every healthy type keeps
    unmarked read the meter one for one, islands error = {{canon:islands_meter_slope:.2f}} × meter + {{canon:islands_meter_intercept:.4f}}, so each
    library's islands are its in-sample meter.
17. **Where these fields are recorded now.** `stage_q2_selfref.count_pat` computes the coupling, the run lengths, the tile line, the end damage and
    the distance tally on every `.pat` count; `count_bam` adds conv_fail, sub_err and tc_err. The main reading's count (`stage_v4.stage_q2`)
    carries the coupling, the run lengths, the tile line and the meter's fields; on a molecule file the meter's fields are empty (they come
    from an aligned BAM), and the lambda meter is read only on the count-only route (`--count-only`).
18. **What is open.** Each cell type's own level (A8, the deciding item; it also completes A7's slope); which step inside the atlas laboratory produces its
    offset (the offset itself is the laboratory's reading, not the cells; not molecule ends, not which tiles; sequencer false loss at most 1-2 %); band v2; the mitotic clock's tick from the writer's error (C3); the domains'
    level from the line (T2); each type's own ATP free energy (A16); IAM's Law inside the coupling (CP1); and inside the information sphere (SP1).


**Nearest-neighbor coupling, a second reading on the same count.** Every count also records whether a molecule's lost marks fall one at a
time or together: the pairs of neighboring CpGs unmethylated together on held molecules, over what each molecule's own length and error count
give at random (`_coupling`); 1 is independent. It is written beside the steady-state maintenance error because clustered errors lower the lone-error count Maintenance reading
uses. In development: recorded and flagged. Its gauge, coupling-A (the sample's coupling over the healthy coupling of its cell type,
`stage_coupling.read`, against `Runtime Matrices/Coupling/coupling_reference_v1.json`), is read and flagged; its null, 1, is counted exactly, and no law term enters it.

### stage_q2_selfref.py::qual_iso_expect
The expected number of isolated losses on a qualifying molecule of L calls at a per-call loss e (development, plan 40.11). Exact: a walk over every pattern of the molecule's calls, keeping the losses so far and the last two calls, then only the patterns the qualifying rule keeps (at least 6 calls, at least 80 % methylated). Nothing fitted.

### stage_q2_selfref.py::held_err_length
The steady-state maintenance error with the qualifying rule's length bias removed (development, recorded only, plan 40.11). Short molecules carrying a second loss fail to qualify, so the raw steady-state maintenance error falls with molecule length. From the qualifying molecules counted at each length, it finds the per-call loss at which their expected isolated losses equal those counted, and reports it as the steady-state maintenance error a molecule shows with no qualifying rule, e (1 - e)^2.

### stage_q2_selfref.py::_dispersion
Register A8, development, recorded only: how the held losses spread across held molecules, as observed variance of each molecule's
losses about L p over the binomial L p (1 - p). An even per-site rate keeps it near 1 (a little below, from the held rule's cut); a
damaged share of cells raises it. Read across cell types; never changes A.

### stage_q2_selfref.py::_coupling
Nearest-neighbor coupling on held molecules (development, recorded only, plan 49.5): the adjacent pairs of unmethylated calls, set against what random placement gives each molecule from its own length L and its own number k of unmethylated calls, k (k - 1) / L. 1 when errors fall independently, above 1 when they cluster along the molecule. Nothing fitted. Clustered errors lower the lone-error count Maintenance reading uses at the same error share, so the two are reported together.

### stage_q2_selfref.py::lambda_meter
The meter's own false marks read on the unmethylated lambda spike-in. Every cytosine of the lambda genome is unmethylated, so every C read as C there, CpG or not, is the meter: incomplete bisulfite conversion. Genomic non-CpG sites cannot give that alone, because neurons and stem or progenitor cells carry real CpH methylation. Same read rules and end skip as the genomic count; reads with fewer than 50 aligned bases are left out (partial alignments of genomic reads onto the small lambda genome). Returns None when the reference or alignment has no lambda contig. Where IAM's Law is: it is the meter, not the law; it lets the unmarked side's write error, the writer's one selection step 1/(1+D), be read with the meter removed in any cell type. Synthetic: a synthetic known-answer script (development record)

### stage_q2_selfref.py::meter_end_damage

The library-noise rule, applied to every library alike: the library's own molecule-end damage, the lone-loss rate one and two calls from the molecule's nearer end minus four to six calls in, on the same held molecules (count_pat's held_by_distance). Healthy chromatin has no reason to lose marks at the ends of the fragments a library happens to cut, a copier does. Above METER_END_MAX (0.002) the library is flagged a noisy meter: still read and scored, never a healthy reference. Recorded in every count as end_damage and meter. Development.

### stage_q2_selfref.py::count_pat_tile_errors
The steady-state maintenance error tile by tile (the graded maintenance test): held molecules and lone errors by Stage Q2's own rules, each molecule in the tile of its first CpG (blocks of 2,000 consecutive CpG indices, so no genome table is needed), split into two halves that share no molecule (even and odd lines), so one half can measure a tile's level and the other remove the measurement's own scatter from the slope.

It also records, for development only, the same steady-state maintenance error by distance from the molecule's nearer end (held_by_distance: 1 is the second call in, 6 means six or more), so the meter's end error inside the counted interior can be measured; the reading is unchanged. The tile file written by `run_sample.py --count-tiles` also carries each tile's calls and mean call (count_pat_tile_calls), columns `calls` and `mean_call`; readers that take only the four count columns are unchanged.

### stage_q2_selfref.py::count_pat_tile_calls
Each tile's calls and methylated calls over all its molecules, by the same tiling as count_pat_tile_errors (each molecule in the tile of its first CpG, blocks of 2,000 consecutive CpG indices). The tile's mean call is methylated over calls; its looseness is one minus that. Added so a tile's looseness comes from the chain, not from a script reading the molecule file.

### stage_q2_selfref.py::chain_sha
The SHA-256 over every `.py` file of the chain folder, names and contents, in sorted order.

### stage_q2_selfref.py::_canon
A result in canonical JSON (sorted keys, no spaces), so the same result always hashes the same.

### stage_q2_selfref.py::payload_sha
The SHA-256 of a result without its stamp.

### stage_q2_selfref.py::file_sha
The SHA-256 of a file, read in 16 MB pieces.

### stage_q2_selfref.py::_rows
The manifest rows a result belongs to, given directly or through the `IAM_MANIFEST` environment variable.

### stage_q2_selfref.py::stamp
Attaches the chain stamp to a result, hashing it exactly as it will be stored (JSON turns number keys into text).

### stage_q2_selfref.py::write_json
Writes a stamped result and reads it back to confirm the stored file verifies.

### stage_q2_selfref.py::write_csv
Writes a table and its stamp beside it, as `<file>.stamp.json`.

### stage_q2_selfref.py::hg19_tiles
The hg19 tiles of 2,000 consecutive CpGs on each autosome, in CpG-index coordinates; a partial last tile is dropped. With TILE_SOURCE "dictionary" (run_sample.py --tiles dictionary, development, plan 14.9) the tiles follow the genome dictionary's chromosome ranges instead of the table's counts, which are short from chr14 on.

Not called by the one button: the option that called it was deleted (no job, workflow or check used it). Listed for removal in the release's dead-code sweep.

### stage_q2_selfref.py::_finish
Turns tile counts and hole counts into the record: L, the number of tiles, ε and its opportunities, and the 10th, 50th and 90th
percentiles of the tile means for the shape check. When the gain-side counts are given, it adds gain_err and gain_opp.

### stage_q2_selfref.py::_mol
The loose share counted molecule by molecule (development, recorded only): of the molecules with at least six calls on the tile half of the file, the share below the 0.70 cut the tile loose share uses and the share held neither marked nor unmarked (between 20 and 80 % methylated). Unlike the tile loose share, both add linearly when cell types mix, so a mix of cells reads the same share as one of them (synthetic test cfDNA 2).

### stage_q2_selfref.py::count_pat_site_classes
Every call at a set of sites, grouped (for Methylation entropy reading: the cell's held and held-absent identity sites), split by the molecule's class from all its calls by Stage Q2's rules (held, held absent, loose, short): the site level and each class's share and level, so a site's level is shown as the loose share beside the steady-state maintenance error (development, step 3 version 3). A synthetic file with planted classes is recovered.

### stage_q2_selfref.py::timing_runs
Loads the frozen replication-timing thirds (Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_v1.npz): the CpG index where each run
starts, its label (0 no timing value, 1 early, 2 mid, 3 late) and the two cuts. Development.

### stage_q2_selfref.py::count_pat_timing_sets
count_pat_timing for several timing references in one pass over the molecule file (the 15-line mean and each family's own lines); the same rules.
Recorded under iam_a.sites.timing_by_family; never changes a reading. Development.

### stage_q2_selfref.py::count_pat_timing
Stage Q2's held and gain counts by the replication-timing third of each molecule's first CpG, by count_pat_sites' own rules (odd lines, molecule
classes from all their calls, the isolated error at interior calls). Every sequencing reading records it under iam_a.sites.timing; it never
changes a reading. Development (register A8L2, the location test).

### stage_q2_selfref.py::count_pat_sites
The steady-state maintenance error counted only at a chosen set of sites (development, Methylation entropy reading's derived baseline, step 3 version 2): Stage Q2's own rules unchanged, the same held and held-absent molecules classed from all their calls, only the calls counted restricted to the sites. A synthetic file with planted rates 0.06 and 0.05 at a site set returns them once the neighbors' rate is divided out.

### stage_q2_selfref.py::count_pat
The `.pat` reader: even lines are added to their tile; odd lines that qualify as held runs add their interior calls and isolated holes. It also counts the gain side, the mirror image: on molecules held unmarked (at least 6 calls, at most 20 % methylated, QUAL_MAX_METH), a lone methylated call between two unmethylated ones over the interior calls (gain_err, gain_opp). The loss side and every earlier output are unchanged.

### stage_q2_selfref.py::_cpg_index
The positions of every CpG in a chromosome's sequence.

### stage_q2_selfref.py::_calls_of
One aligned read's methylation calls at CpGs, from the Bismark XM tag or, for gemBS, from the read against the reference. Skips the first
and last 3 aligned bases. Also counts non-CpG conversion (a check on bisulfite conversion) and, on every 20th read, A/T mismatches (a check
on sequencing error).

### stage_q2_selfref.py::_merge
Merges the calls of the two reads of a pair into one molecule; a CpG on which they disagree is dropped.

### stage_q2_selfref.py::count_bam_region
Counts one 10 Mb region of an alignment file: primary, mapped, non-duplicate reads with mapping quality at least 10, pairs merged, then
the same alternation and the same two counts as the `.pat` reader. Also counts calls per qualifying molecule for the response curve.

### stage_q2_selfref.py::count_bam_region.done
Counts one finished molecule: even molecules to their tile, odd held runs to ε.

### stage_q2_selfref.py::combine_bam
Adds the regions' counts into one record, with the conversion-failure and substitution rates.

### stage_q2_selfref.py::count_bam
Splits the autosomes into 10 Mb regions and counts them in parallel.

### stage_q2_selfref.py::build_line
How the line was built: per cell type, the median L and the opportunity-weighted ε, then a Theil–Sen line across cell types. Not called at
run time; the line is read from its frozen file.

### stage_q2_selfref.py::line
Loads the frozen line and refuses it if it was edited after the chain wrote it.

### stage_q2_selfref.py::predict
ε predicted at a loose share: firm + slope × L.

### stage_q2_selfref.py::residual
A count against the line: measured ε, predicted ε, and their difference.

### stage_q2_selfref.py::build_shape_reference
How the shape reference was built: per cell type, the lowest healthy 10th percentile, and the margin. Not called at run time.

### stage_q2_selfref.py::shape_reference
Loads the frozen shape reference and refuses it if edited.

### stage_q2_selfref.py::shape_check
The sample-shape gate described above, with the measured percentile, the limit and the reason.

A cell type the commissioned shape reference v1 does not hold (today the granulocytes) is read against shape reference v2 (v1's 153 libraries plus the three atlas granulocyte libraries); every type v1 holds is read against v1 exactly as before. The record names the version used (shape_reference_version). Constant `SHAPE_FALLBACK = 2`.

**The X and Y on the two routes (Decoder finding F37, measured).** On the `.pat` route the steady-state maintenance error is counted on every
chromosome and the loose share on the autosomes; the aligned-read route counts both on the autosomes. On 17 healthy samples of the committed
line, counting the steady-state maintenance error on the autosomes only moved Maintenance reading by a mean of −0.32 % (range −0.71 % to +0.09 %), at most about 2.5 % of the
band's width (the development record). The commissioned line and band were built on the `.pat` route and are kept.

### stage_q2_selfref.py::reading
Maintenance reading = measured ε / predicted ε.

### stage_q2_selfref.py::build_band
How band v1 was built: the 2.5th to 97.5th percentile of pooled healthy readings. Not called at run time.

### stage_q2_selfref.py::band
Loads band v1 and refuses it if edited.

### stage_q2_selfref.py::grand_verdict
The sealed grand test's scorer: each healthy sample shape-checked, each read sample inside or outside the band; met when at least 75 % of at
least 8 read samples are inside.

### stage_q2_selfref.py::derived_line

Loads the derived line (Runtime Matrices/IAM_A_SelfRef/derived_line_v1.json): the intercept as a table over the
sample's clustering (coupling), from the steady-state maintenance error derived from M alone ({{canon:eps0_candidate:.4f}}, no eraser input) read through this
counter on planted molecules, and the measured slope. Refuses the file if it was edited after the chain wrote it (its stamp).

### stage_q2_selfref.py::derived_reading

A on the derived line: steady-state maintenance error / (intercept at the sample's own coupling, interpolated in the table, + measured
slope x loose share). Never extrapolated: outside the table's coupling range it returns no A_derived and says why. Recorded beside A.

When band_v2.json exists (refused if edited after the chain wrote it), the reading also carries state_derived (Normal, above Normal or
below Normal on band v2) and the band it used, marked 'in commissioning'.

### stage_metaa_atlas.py::sequencing_reference
For a sequenced sample, replaces the legacy state 'untared' in every atlas-referenced reading (Methylation entropy reading sequencing, the regions, the Methylation entropy reading-side Clustering reading) with what the reading is referenced to (the atlas ruler, the laboratory part from the sample's own reads) and puts SEQ_REFERENCE_RULE, one line per sequencing instrument, in the bundle as reference_rule; numbers are unchanged.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### stage_metaa_atlas.py::sequencing_reference.fix
Inside sequencing_reference: one reading's state. If the reading holds a value and its state is missing or the legacy 'untared', the state becomes SEQ_REFERENCE_STATE and the reading's name is recorded as changed; a reading not read is left as it is.

### stage_metaa_atlas.py::sequencing_reference.deep
Inside sequencing_reference: walks every nested reading and note of Methylation entropy reading sequencing, the regions and the Methylation entropy reading-side Clustering reading. A nested state 'untared' becomes SEQ_REFERENCE_STATE; a note that begins 'untared' loses that word, and a note naming same-run healthy samples as the comparison names the sequencing atlas in the sample's own mix instead. The rule text (SEQ_REFERENCE_RULE) keeps its record of the retired word.

### stage_metaa_atlas.py::_cnt
One cell's reference reads at the given sites, methylated and total, from the sequencing atlas columns in use (the held-out donor half when --seq-half-cols is given); NaN where the cell has none.

### stage_metaa_atlas.py::counted_mix
The sample's disorder and a healthy sample of this mix's expected disorder, both at a common depth at each site: the smallest of the sample's reads, 20, and every kept cell's reference reads. The sample's reads are drawn down without replacement; the expectation draws each read from a cell of the mix and from that cell's own reference reads without replacement, so no level is taken as exact. A is the ratio of their sums with equal site weights (weights taken from the same thin reads would bias it). Used by Methylation entropy reading for the whole sample, Methylation entropy reading for each cell in the mix and the regions when COUNTED_MIX is on (--seq-counted-mix, or --seq-half-cols); the plug-in reading is kept as A_plugin.

### stage_metaa_atlas.py::derived_held

Methylation entropy reading at a cell's held identity sites against the level derived from M alone: maintained methylated sites are those where the
cell's own atlas level is at least 0.80; the expectation at each is the disorder of 1 - eps0 at that site's read count (expected_H_counts),
eps0 read from derived_line_v1.json. Returns A_derived_held with its site count, or None with the reason (no derived line; under 200 sites).

### stage_q2_selfref.py::commissioned_files_ok

True when the line, band and shape reference the chain loads are byte-for-byte the files Maintenance reading was commissioned on (their payload
checksums are kept in IAMA_COMMISSIONING['files']); otherwise False with the files that differ. `stage_v4.stage_q2` gives the commissioned
label only when it is True, and says which file changed when it is not.

### run_sample.py: refusal MIXED_SAMPLE

When no cell was named and the Deconvolver finds a mixture (`mixture_check`), Maintenance reading is not read: it reads one cell type, and reading a mixture
as its largest cell would mix several types' levels into one A. The record lists the groups found. A named cell (`--seq-cell`) is read as
before. Maintenance reading in a mixture (`iam_a_mix`) is in development.

### run_sample.py: refusal NO_CHAIN_CELL

When the Deconvolver's cells hold no Maintenance reading shape reference (for example granulocytes or megakaryocytes, which the shape reference
does not carry), Maintenance reading is not read and the record says 'Maintenance reading not read' with the cells found; no cell is taken from the specimen's
words.

[Contents](README.md) · [Previous](DC_16_8_the_array_atlas_v2_1_s_commissioning_rules.md) · [Next](DC_18_10_stage_q0_intake_for_sequencing_files.md)
