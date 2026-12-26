[Contents](README.md) · [Previous](DC_09_4_stage_1_calibration.md) · [Next](DC_11_6_chain_v4_the_cell_shares_maintenance_readi.md)

## 5. The conductor: `conductor_v3.py`, and Methylation entropy reading's reading: `stage_m_met_a.py`

**What it is for.** The conductor takes one array's calibrated values and makes the array reading: the platform check, Stage T step 1
(self-tare II), Stage A (the cell mix), Stage M (Methylation entropy reading), the noise index, Stage T step 2 (the same-run tare), and Stage MC (the Clustering reading).
It returns one record per stage, each with its reason when it gives no number.

**The order inside `run_neutrophil`.**

1. Refuse a specimen outside the list (as `run_sample.py` already did) and an array that is not EPIC v1.
2. **Stage T step 1, self-tare II**: map this array's values onto the reference arrays' scale by its own fixed sites (below).
3. Isolated neutrophils: **Stage M** against the healthy reference. Whole blood (and buffy coat, and constructed mixtures): **Stage A**,
   then **Stage M** against the expectation for this blood's own mix.
4. The **noise index** N, from the unmapped values.
5. **Stage T step 2**, the median tare against the same-run healthy references.
6. The **noise gate**: no gauge state when N cannot be formed, or when N is above the reference arrays' range and the reading is not tared.
7. The scope label: commissioned on isolated neutrophils; preliminary (labeled development) on whole blood and buffy coat.
8. **Stage MC**, the Clustering reading, and its own same-run tare; the commissioned label on whole blood.

### The physics: what Methylation entropy reading measures

**Label: from IAM's physics.** A cell holds a methylation pattern against thermal noise by paying for it. A site held fully methylated
or fully unmethylated carries no uncertainty; a site that has drifted toward 50 % carries up to one bit. The entropy of one site's
beta value is

  H(β) = −β log₂ β − (1 − β) log₂(1 − β),

and Methylation entropy reading is the mean entropy at the cell type's identity sites divided by the healthy reference:

  isolated neutrophils: Methylation entropy reading = mean_i H(β_i) / H_ref, with H_ref = {{canon:Met_A_floor_EPIC_neutrophil:.5f}} bits (6 healthy neutrophil arrays);
  whole blood: Methylation entropy reading = mean_i H(β_i) / mean_i H(e_i), with e_i = Σ_g f_g μ_g,i.

Here f_g is this blood's share of cell group g (Stage A), and μ_g,i is the healthy mean of group g at site i, from purified cells. In
whole blood the denominator is what a healthy blood with exactly this person's cell mix would read, so a change in the mix does not move
Methylation entropy reading; only a change in how well the cells hold their marks does.

**The gauge.** Healthy is 1 (the healthy reference, measured). Normal is each cell's measured healthy width on each instrument (the atlas's own donors read against the atlas, confirmed by the A-score database), never a chosen band; the earlier 0.95 to 1.05 design tolerance is superseded, and the printed state still uses it until the measured widths replace it. The floor (derived: thermal kicks against about one
ATP per site, M = {{canon:M_cell:.2f}}) sits millions of times below any reading; the ceiling (derived: one bit per site, every identity site
scrambled) sits about three times above healthy. What the physics fixes is the scale and its two ends. The healthy reference is measured
once and never fitted to the sample. Its level at fully maintained methylated sites follows from M alone: the paid hold of two ATP per restore (one S-adenosylmethionine) loses
{{canon:eps0_candidate:.4f}} per site, so a fully maintained methylated site reads 1 − ε0 in sequencing units (derived, the same quantity as Maintenance reading's derived
baseline; blind test met), and the atlas's measured transfer maps it to about {{canon:MetA_array_held_height:.4f}} on the array scale,
0.0044 below the array's saturation 0.959 and inside the transfer's calibration error, so no array test can resolve it. Methylation entropy reading's identity
sites are cell-type marks, not fully maintained methylated sites, and their healthy reference stays measured. The chain reads against the measured reference;
the derivation explains it and does not replace it.

**The ceiling caveat (`_ceiling`).** H(β) peaks at β = 0.5. Methylation entropy reading rises with loss of the pattern only while the methylated sites stay
above 0.5. Every reading records the mean β of the cell's methylated sites and flags `past_entropy_ceiling` when it has fallen below 0.5,
because past that point further loss lowers Methylation entropy reading.

**The physics, step by step.** From IAM's Law to Methylation entropy reading's reading on arrays, each step marked with its kind and register row.

1. **M and the gauge's ends (derived, A1 and M1).** M = ΔG_ATP / RT = {{canon:M_cell:.2f}}. The floor is the disorder of a mark lost with probability
   1/(1 + e^M), {{canon:H_min_cell:.1e}} bits; the ceiling is one bit per site, H(β) = 1 at β = 0.5, every identity site scrambled.
2. **The bit (calculated).** A site's disorder is H(β) = −β log₂ β − (1 − β) log₂(1 − β), with β clipped to [10⁻⁶, 1 − 10⁻⁶] (`stage_m_met_a._H`).
   A maintained methylated site sits near 0 or 1; a loss moves it toward 0.5, so its disorder rises.
3. **The healthy level at fully maintained methylated sites (derived, S1 and M2).** The paid hold of M alone loses ε0 = {{canon:eps0_candidate:.4f}} per site (A4),
   so a fully maintained methylated site reads 1 − ε0 = 0.95546 in sequencing units (S1, derived as A6; the blind test met), disorder H(ε0) = 0.2627 bits. Arrays read
   it through the atlas's measured transfer (calibrated): about {{canon:MetA_array_held_height:.4f}} array units, 0.0044 below the array's
   saturation 0.959 and inside the transfer's calibration error. No array test resolves it (M2), so on arrays the atlas stays the reference and
   the derived value is kept beside it, flagged not resolvable.
4. **Identity sites are cell-type marks (measured, M4).** Methylation entropy reading reads each cell at its own identity sites (healthy level 0.75 to 0.95 or 0.05 to
   0.25, spread at most 0.05, at most 3,000 a side). They are not fully held, so their healthy disorder is a fact of the cell type, measured on
   the atlas; part of it may follow once each type's own level is derived (A8).
5. **The healthy reference (measured, M5).** For isolated neutrophils H_ref = {{canon:Met_A_floor_EPIC_neutrophil:.5f}} bits, the mean over 6 purified
   healthy EPIC arrays (`metA_floors_v1_3.json`). In whole blood the reference is the expectation e_i = Σ_g f_g μ_g,i for this blood's own mix
  (Stage A, standard method). Methylation entropy reading = mean_i H(β_i) / H_ref, or / mean_i H(e_i).
6. **The array's own response (calibrated, M3).** Each array's offset at unmarked sites (about 5 points, nearly constant across types) is the
   meter, measured per array and never derived; on the unmarked side the cells' own contribution is the writer's one selection step,
   1/(1 + D) with D 47.4 to 80, 0.0123 to 0.0207 (A15, accounted). The noise index N reads the instrument at 48,528 sites no cell has anything
   to say about (calibrated).
7. **Normal (measured).** Normal is each cell's measured healthy width on the atlas's own donors (`donor_widths_v1.json`); the 0.95 to 1.05
   tolerance is superseded and still printed by `stage_m_met_a.read` until the widths replace it.
8. **The development path (`stage_m_met_a.derived_baseline`).** The healthy mark from the cell's own steady-state maintenance errors: 1 − ε_loss where the cell holds
   the mark and ε_gain where it is held absent, each put on the array scale through the transfer (`transfer_v21_smooth.json`), the mark the
   mean entropy over the sites. Nothing fitted; the array's own blur not included.
9. **What is open.** Each type's own level (A8); the per-type comparison of the derived held level with the Sequencing Atlas (S1, carried to
   A8); printing the derived held height beside each array reading (a chain item).


### Why these sites: Methylation entropy reading's site rule

Methylation entropy reading reads each cell at that cell's own identity sites. The rule is fixed (`stage_m_met_a.py`; for every atlas cell,
`stage_metaa_atlas.identity_sites`): healthy spread at most 0.05, healthy level 0.75 to 0.95 (held methylated) or 0.05 to 0.25 (held
unmethylated), at most 3,000 a side, the tightest first. Each part of it is one of three kinds:

- **Maintained methylated sites. Label: from IAM's physics.** Disorder H(β) is lowest where a mark is held and highest at 0.5. A loss of hold moves a held
  site toward 0.5, so its disorder rises; a site already near 0.5 is at the ceiling, where a loss cannot show (the ceiling caveat above). So
  Methylation entropy reading reads the sites a cell holds, on both sides: held methylated and held unmethylated, because a loss moves either toward 0.5.
- **A small healthy spread. Label: from the reading itself.** Where healthy people differ, their ordinary differences look like a loss. Sites
  where healthy people agree keep the healthy reading tight, so a loss stands out against it.
- **The window's ends (0.95 and 0.05) and the count (3,000 a side). Label: operational, stated.** Neither is derived. The ends are part of the
  rule as first written, and no reason for them is recorded; the count gives a stable reading. Both are tested rather than defended; the ends
  against windows reaching 1 and 0.

**Tested: 6,000 identity sites against every atlas site.** Reading every site, each counted by the shift a
loss of the cell would make there, is far more sensitive to a loss across a cell's whole pattern (45 to 187 of its own errors, against 6 to 30
for the identity sites) but moves every cell alike, so it cannot say which cell is losing its pattern. The identity sites say which cell (other
cells move 15 to 26 % as much) when the loss sits at that cell's own sites. A loss across a cell's whole pattern cannot be put on one cell by
either, because most maintained methylated sites are held by its relatives too. So Methylation entropy reading for each cell keeps the identity sites; a rule using sites specific to each cell is kept as a development option (`specific_sites`).

**Each cell has its own set.** On the atlas, every cell's sites come from its own column by the same rule, so the CD4 T cells' sites differ
from the neutrophils'. Sets overlap where cells hold the same sites, and that overlap is why a loss in one cell moves its relatives a little:
in a whole blood, up to 26 % of the planted cell's move (a synthetic test).

### Stage A, the cell mix (whole blood)

**Label: standard method** (reference-based deconvolution by non-negative least squares, used in the field for over a decade).

The blood's shares of 8 cell groups (neutrophils, eosinophils, basophils, monocytes, B, NK, CD4 T, CD8 T) are solved from 963 marker
sites: minimize |y − M f| with f ≥ 0, then f is scaled to sum to 1. M holds each group's mean β at each marker, from 91 purified-cell
EPIC arrays of two published purified-blood-cell studies (GSE110554 and GSE167998), calibrated by this chain's own Stage 1.

- **Why its own reader, not the atlas:** the expectation e must come from the same platform and the same reference as the profiles it
  multiplies, or any platform difference leaks into Methylation entropy reading. the array atlas v2.1 and the Deconvolver report the shares separately (Stage D21).
- **Why no marker is an identity site:** solving the mix from the sites Methylation entropy reading reads would let a change in the cells' marks move the mix
  that is supposed to explain them.
- **Gate:** at least 90 % of the 963 markers measured (867); otherwise no mix, no Methylation entropy reading, and the reason gives the count.
- **Built from, tested on:** built from the 91 purified arrays (`chain_tests/blood_comp.py`). Rebuilt from GEO by the builder's own rule, reproducing every group mean to 5 × 10⁻⁶, and again from a fresh clone (`metaa_rebuild`, PASS).

### Stage M, Methylation entropy reading

- **Identity sites:** 6,000 EPIC sites the healthy neutrophil holds fixed, chosen on the purified neutrophil arrays (across-array SD
  ≤ 0.05; mean β 0.75 to 0.95, or 0.05 to 0.25; up to 3,000 per state). The isolated and whole-blood paths read the same 6,000.
- **The healthy reference (H_ref = {{canon:Met_A_floor_EPIC_neutrophil:.5f}} bits):** the mean entropy at those sites on 6 purified healthy neutrophil arrays, each
  physical array counted once. The file holding it is still named `metA_floors_v1_3.json`, and its key is `floor`; it is the middle
  mark, not the floor.
- **Held-out precision:** each of the 6 arrays read with the sites re-chosen on the other 5 (`metA_floors_v1_3_loo.csv`) gives 0.983 to
  1.045. This is printed with every isolated reading.
- **Gate:** at least 90 % of the 6,000 sites measured; otherwise no Methylation entropy reading, and the reason gives the count. In whole blood, a neutrophil
  share of 0 also withholds the reading.
- **Detection at this person's mix:** the reading records how far a 1 % loss of the neutrophils' pattern, planted at this blood's own
  neutrophil share, would move it (`shift_per_1pct_loss`). Stage T turns this into the person's detection limit.
- **The departure map** for the Clustering reading: per site, z_i = (H(β_i) − H(ref_i)) / s_i, with ref the healthy neutrophil (isolated) or the
  expectation e (blood), and s_i the shrunk healthy SD of H among neutrophils.

### The noise index and its gate

The array's own noise is read where no blood cell has anything to say: 48,528 EPIC sites that every purified blood group holds fixed (each
group's mean ≤ 0.03 or ≥ 0.97 and SD ≤ 0.02; none an identity site). N is their mean entropy, read before self-tare II. **Gate:** with fewer
than 90 % of these sites measured the noise is unknown and no gauge state is shown, tared or not. With N above N_max = 0.149 (the top of the
reference arrays' range, `noise_gate_EPIC_v1.json`), the state is shown only after the same-run tare.

### Stage T, the tare

**Retired.** Healthy comes only from the atlases; Stage T runs only when `--ref-table` or `--slide-ref-A` is given, to rebuild the first commissionings' records, and the gate refuses a reference built from other samples for any new reading. Kept below as it was built.

**Label: standard method** (normalization against references run the same way).

- **Step 1, self-tare II** (`stage_toolkit.selftare_map`, on every reading since). Each probe design (type I, type II) is mapped
  onto the 6 reference arrays' scale by this array's own anchors: β' = L_r + (β − L)(U_r − L_r)/(U − L), with L and U this array's mean β
  over its own fixed low and high sites of that design, and L_r and U_r the same means on the reference arrays (type I 0.0186 and 0.9820;
  type II 0.0555 and 0.9486). It maps only the 6,963 sites Stages A and M read (the 6,000 identity sites and the 963 markers). A design
  whose anchors are missing, or closer than 0.1, is left unmapped. No other array enters; nothing is fitted.
- **Step 2, the median tare.** A_rel = A / median(A of at least 3 healthy arrays run the same way: same slide, else same batch). Normal is
  0.95 ≤ A_rel ≤ 1.05. The reference spread is the SD of the references' A over their median. The **detection limit** is 2 × spread /
  shift per 1 % loss: the smallest loss of the cell's pattern, in percent, this person's reading could show. A sample that is itself in
  the reference list is excluded from it. Fewer than 3 references: the reading is printed as untared, and the reason says what to give.
- **Why:** untared Methylation entropy reading in whole blood carries a laboratory offset of several percent. The tare cancels it, which is why Methylation entropy reading needs no
  cohort: it compares the person with a prediction for their own blood and centers it on their own run.

### Stage MC, the Clustering reading

**Label: standard statistic (register C1: statistics, not IAM's Law), read on the departure map Methylation entropy reading's physics makes.** Drift that comes from holding marks against noise is scattered: each site
fails on its own. Loss that comes from a process acting on a region, such as a tumor's, is clustered along the genome.

- **The statistic:** take the departure map z in genomic order, average blocks of 10 consecutive sites, and take the variance of the
  block means times the block length over the variance of z. For scattered departures it is 1. Divided by the healthy median of that
  number (1.0103, from the 6 reference arrays held out one at a time), healthy reads about 1.
- **Its tare:** the same rule as Methylation entropy reading's: C_rel = C / median(C of at least 3 same-run healthy references).
- **The band (commissioned on whole blood):** 0.877 to 1.152, the 2.5 to 97.5 % range of tared C on 617 healthy arrays from
  19 studies. One-sided: above 1.152 is a clustered departure; below 0.877 is less clustered than healthy, not a departure.

**How to break it.** Plant a 1 % loss of the neutrophils' pattern scattered across sites: Methylation entropy reading must move and the Clustering reading must not (seen
on Group-A's 278 arrays: Methylation entropy reading by up to 0.036, the Clustering reading by at most 0.006). Plant the same loss in runs of neighboring sites: the Clustering reading
must rise. Give 2 references: the tare must refuse. Remove 15 % of the identity sites: Methylation entropy reading must withhold its reading and say how many
were measured.

**The physics, step by step.** Where IAM's Law is in the Clustering reading, and where it is not.

1. **The departure map carries the physics (from Methylation entropy reading).** z_i = (H(β_i) − H(ref_i)) / s_i at the identity sites in genomic order: each site's
   disorder against its healthy reference, the quantity of Section 5.
2. **The statistic is standard (calculated, C1).** Average blocks of 10 consecutive sites; C = variance of the block means × 10 / variance of z.
   For independent departures C = 1, with a band 0.894 to 1.111 from independence over 6,000 sites in blocks of 10: statistics, not IAM's Law.
   Holding marks against thermal noise predicts scattered failure, so a clustered departure is what the statistic is there to find.
3. **The healthy baseline (measured).** 1.0103, from the 6 reference arrays held out one at a time; the commissioned band 0.877 to 1.152 on
   617 healthy whole bloods, its upper edge wider by whole blood's measured clustering. Each cell's limit factor (`cell_factors_v1.json`) and the
   450K platform term are measured.
4. **What is open.** Reading the healthy clustering from its derivation rather than a stored number (Part I action).

### conductor_v3.py::ref
Loads the neutrophil reference (`neutrophil_reference_v1_2.json`) once: the 6,000 sites in genomic order, the healthy mean and shrunk SD
of H at each, and the Clustering reading's block length and healthy baseline.

### conductor_v3.py::noise_sites
Loads the 48,528 noise sites once.

### conductor_v3.py::noise_gate
Loads N_max and its rule once.

### conductor_v3.py::noise_index
N = mean H(β) over the noise sites this array measured, or nothing when fewer than 90 % were measured; with the counts.

### conductor_v3.py::_bc
Loads the blood composition matrix (`blood_composition_EPIC_v1.json`) once: the 963 markers and 8 group means at each, and the 8 groups'
healthy means at the 6,000 identity sites.

### conductor_v3.py::min_markers
The number of markers Stage A needs: 90 % of 963, rounded up (867).

### conductor_v3.py::stage_a_composition
Stage A: solves the 8 shares by non-negative least squares on the measured markers and scales them to sum to 1; records the fit's mean
absolute residual. Refuses, with the count, below 867 markers.
How it agrees with the chain's other cell-mix reader, Stage D21 (the IAM-Deconvolver): on Group-A's 278 healthy whole bloods (GSE318173), the
neutrophil shares correlate at 0.960; the Deconvolver reads 0.021 lower on average, and 95 % of arrays agree within -0.113 to +0.071 (`doors/data/GROUPA_COMMISSIONING/two_readers_01_summary.txt`). Stage A's share sets Methylation entropy reading's whole-blood expectation; the
Deconvolver's shares are the ones printed on the report.

### conductor_v3.py::_clustering
The Clustering reading's statistic on a departure map: variance of block means of 10 sites (× √10) over the site variance; nothing with fewer than 10
blocks.

### conductor_v3.py::_state
Normal from 0.95 to 1.05, otherwise above or below Normal: the first commissioning's band, still printed until each cell's healthy width, measured from the atlas's own donors, replaces it.

### conductor_v3.py::stage_m_blood
Stage M in whole blood: the expectation e for this blood's mix, Methylation entropy reading = mean H(β) / mean H(e) over the measured identity sites, the shift a
1 % loss would make at this neutrophil share, the ceiling check and the departure map. Withholds the reading, with the reason, when there is
no mix, no neutrophils, or under 90 % of the sites.

### conductor_v3.py::_ceiling
The mean β of the neutrophil's methylated identity sites, and whether it has fallen below 0.5, past which Methylation entropy reading no longer rises with loss.

### conductor_v3.py::stage_m_isolated
Stage M on isolated neutrophils: Methylation entropy reading against the healthy reference (`stage_m_met_a.read`), the 1 % shift, the ceiling check and the
departure map against the healthy neutrophil. Keeps the untared state as `state_own_floor` and marks the reading untared until Stage T.

### conductor_v3.py::stage_mc_cscore
Stage MC: the Clustering reading from the departure map, divided by the healthy baseline, with the share of sites more than 3 SD out. With no map,
no Clustering reading and the reason.

### conductor_v3.py::_ref_records
Turns the same-run references into records (A, neutrophil share, N, C), skipping empty values and the sample itself.

### conductor_v3.py::stage_t_tare
Stage T step 2: the median tare of Methylation entropy reading, the reference spread and the detection limit; untared, with the reason, under 3 references.

### conductor_v3.py::stage_t_cscore
The Clustering reading's same-run tare and its call against the band (above 1.152 a clustered departure).

### conductor_v3.py::stage_t_selftare_ii
Stage T step 1: runs `stage_toolkit.selftare_map` on the array and returns the mapped values with the anchors and maps; unmapped values and a
NOT_RUN record if the map file is missing.

### conductor_v3.py::platform_refusal
Nothing for an EPIC v1 array; otherwise the refusal: another array type from Stage 0, EPIC v2 probe names, or 700,000 probes or fewer.

### conductor_v3.py::plant_neutrophil_loss
A constructed 1 % loss for tests, Group-A's sealed rule: at the neutrophil sites, beta + f_neu x 1 % x (0.5 - mu_NEU), f_neu the array's own
neutrophil fraction. Used by the series runner's `--plant neutrophil`; never by a reading.

### conductor_v3.py::run_neutrophil
The whole conductor, in the order above. Returns the array reading's records (mix, Methylation entropy reading, tare, Clustering reading) and the departure map for the sky. Since the healthy reference comes only from the atlases, this first-commissioning path runs on every array, flagged: its neutrophil Methylation entropy reading and whole-blood Clustering reading carry their first commissioning as `commissioning_first` with the status 'being re-commissioned against the array atlas v2.1 alone', never as a current commissioning; the chain's reading of each cell is `cells_found` and `met_a_each_cell`. Group-A still reads this path's whole-blood Methylation entropy reading (to be moved to the per-cell readings).

### stage_toolkit.py::_json
Loads a file from `Runtime Matrices/Development` once and keeps it; the self-tare matrix's old name reads the moved file
(`stage_t_selftare._json`), so older scripts still run.

### stage_t_selftare.py::curve_cal

Each array's response curve, per probe design, measured on its own calibrators and mapped onto the array atlas v2.1 before the cell shares (`run_sample.py --curve-cal`, development). Calibrators: sites where every cell found holds the same atlas level, never the islands or domains (cancer's regions) and never a cell's identity sites; binned by atlas level, one point per bin, made monotone. Added when the GMP share was traced to a laboratory-dependent departure on each probe design, which the two-point line of the self-tare cannot take out. Like a CMB detector calibrated on its own data against known calibrators. Nothing comes from other samples.

Not called by the one button: the option that called it was deleted (no job, workflow or check used it). Listed for removal in the release's dead-code sweep.

### stage_t_selftare.py::_json
Loads the self-tare matrix once, `Runtime Matrices/Stage_T/selftare_typeII_EPIC_v1.json`: the four fixed-site sets, each site's probe design,
and the reference arrays' anchors. Moved unchanged from `Runtime Matrices/Development/` (finding F23; the same sha256) and
pinned by the release check as a frozen input (F1): Stage T step 1 runs on every reading, so its matrix is frozen like every other reference.

### stage_seq_values.py::values_from_bigwig
Reads a public pair of GRCh38 bigWig tracks (per-CpG methylation level and read coverage, the form consortia such as BLUEPRINT release whole-genome bisulfite calls in) at each atlas site's GRCh38 position (the C of the CpG, or the next base where the caller reports the reverse strand), giving a value at each site for every reader but Maintenance reading, which needs molecules. Used by `run_sample.py --seq-beta CALL.bw,COV.bw`.

### stage_seq_values.py::plant_ends

TESTS ONLY: a molecule file with known errors planted: at each molecule's outermost calls a methylated call read unmethylated or the reverse, at set rates, and optionally a change at every call wherever it sits (a change in the cell). For the self-calibration synthetic.

### stage_seq_values.py::end_calls_from_pat

From a molecule file, at every atlas site, the calls made at the outermost CpG of each molecule end, and how many were methylated. Counts only.

### stage_seq_values.py::end_calls_from_pat.flush

Inside end_calls_from_pat: adds the buffered end calls to the per-site counts.

### stage_seq_values.py::key
Loads the frozen site key (`atlas/v2.1/sites_sequencing_key.parquet`: each the array atlas v2.1 site's EPIC v1 probe name, hg19 position and CpG index
in the .pat files' numbering) once, sorted by CpG index. A development function, not on the one button's path.

### stage_seq_values.py::construct_draw
TESTS ONLY: a constructed blood draw with a known answer, built by the chain from spent values (`run_sample.py --build constructed-draw
--build-input BLOOD_VALUES --build-mix TISSUE:SHARE,... --build-depth BUFFY,PLASMA --build-out DIR`). Buffy coat: the blood's own levels;
plasma: that blood in the remaining share plus each named atlas tissue's best value at its share. Each half is drawn as k of n reads per atlas
site (seeded) and written as a `.beta` count file with a truth record. With `--plant CELL:LOSS` a loss of that cell's pattern is planted in the blood's levels before the reads are counted, scaled by
the cell's six-cell share as the one command scales a plant, so the counting noise falls on the planted levels as it would on a real loss. Made because the open matched set (GSE186888) is reserved unread for
the one-draw test that counts.

### stage_seq_values.py::values_from_beta
A value at each atlas site from a `.beta` file, the standard binary per-CpG count file (methylated reads and all reads at every CpG, hg19 CpG
numbering, the numbering of the frozen site key); a file of another length is refused with both counts. Per-site counts only, so every reader
runs but Maintenance reading, which needs molecules (`run_sample.py --seq-beta`, `run_draw.py --buffy-seqbeta / --plasma-seqbeta`). Checked on a
constructed file (the example blood GSM7508429 drawn at 30 reads per site): the IAM-Deconvolver's six shares within 1.2 points of the array's.

### stage_seq_values.py::genome_coverage
The intake check every sequenced sample passes before any reading: for each autosome, the share of the array atlas v2.1's sites on it that carry a
value, against the median autosome's share; an autosome under half the median refuses the sample (GENOME_COVERAGE_REFUSED). Why it exists: a
run stored on SRA in genome order and read from its first read pairs holds only the first chromosomes (GSE98837's first 140 million pairs were
chromosomes 1 to 8), and the readings made from it are wrong in a way no later stage names. Comparing chromosomes with each other lets a thin
library (plasma) pass and stops a partial one. The rule behind it: never read the first N pairs of a run; read it whole,
or check its order first.

### stage_seq_values.py::values_from_pat
A value at each atlas site from sequencing molecules, for `--seq-values MIN_CALLS`: every call at the exact CpG the site names is counted,
and the value is methylated calls over calls, kept only where there are at least MIN_CALLS calls; the summary gives how many sites have a value
and the calls per site, so a reading can say what depth it needed. Every line counts (Maintenance reading's own count keeps its line split). Development.

### stage_seq_values.py::values_from_pat.flush
Adds the buffered calls to their sites in one step, matching each call's CpG index to the key exactly; calls at CpGs that are not atlas sites
are dropped.

### stage_seq_values.py::pat_to_lbeta

A molecule file counted into a per-CpG count file (`.lbeta`, uint16 methylated and all calls at every hg19 CpG, the layout the atlas build reads). Run as `run_sample.py --build seq-pat-lbeta --pat FILE [--seq-trim-ends N] --build-out OUT.lbeta`; with a trim, the file is trimmed once by `trim_pat` and then counted. Untrimmed it equals the published `.beta` of the same molecules below that file's cap of 255. Used to count the sequencing atlas's own donors with the trim a sample is read with, so sample and reference take the same path (the CMB rule: the theory goes through the instrument's processing, not the data cleaned toward the theory). A file with no molecules (empty or unreadable) is refused and nothing is written.

### stage_seq_values.py::pat_to_lbeta.flush

Inside `pat_to_lbeta`: adds the buffered calls (CpG position, methylated or not, molecule count) into the two per-CpG totals in one vectorized step every five million calls. Counts only.

### stage_seq_values.py::trim_pat

A copy of a molecule file with the N outermost CpG calls at each end of every molecule left out, for `run_sample.py --seq-trim-ends N` (development): the calls where library chemistry at the read ends lands, found by the floor by molecule position (one outside laboratory's end calls read 9 times its interior floor, reaching about 4 CpGs in). Geneticists call this trimming for M-bias. The bundle records what was kept.

### stage_seq_values.py::thin_pat
Tests only, for `--thin FRACTION`: a seeded thinned copy of a .pat file, each molecule kept with probability FRACTION (a line counting w
molecules keeps a binomial draw from w), so a deep sample stands in for a shallower one; it returns the molecules before and after.

### stage_t_selftare.py::anchors
This array's mean β over each of the four fixed-site sets (type I low and high, type II low and high), with how many it measured.

### stage_t_selftare.py::selftare_map
Stage T step 1, as described above: maps each design's values by β' = L_r + (β − L)(U_r − L_r)/(U − L) at the sites whose design is
recorded and returns the maps' anchors and slopes. Moved unchanged from `stage_toolkit.py` (finding F23); `stage_toolkit` keeps
both names for older scripts.

### stage_m_met_a.py::derived_baseline
Methylation entropy reading's healthy mark derived from the cell's own steady-state maintenance errors (development): at each identity site the healthy level is 1 - eps_loss where the cell holds the mark and eps_gain where it is held absent, put on the array scale through the array atlas v2.1's measured transfer, and the mark is the mean entropy over the sites. Nothing is fitted; the array's own measurement blur is not included.

### stage_m_met_a.py::_floors
Loads `metA_floors_v1_3.json` (the 6,000 identity sites and the healthy reference H_ref) once.

### stage_m_met_a.py::_H
The entropy of a beta value in bits, with β clipped to [10⁻⁶, 1 − 10⁻⁶] so a value of exactly 0 or 1 gives 0, not an error.

### stage_m_met_a.py::platform_of
The platform from the values themselves: EPIC v2 when any probe name carries the v2 design suffix; else EPIC when more than 700,000 probes,
else 450K.

### stage_m_met_a.py::available
The cell types with a healthy reference on each platform that are in scope (neutrophils).

### stage_m_met_a.py::precision
The held-out readings of the reference arrays for one cell type: how many, the share in Normal, the SD and the range.

### stage_m_met_a.py::read
Methylation entropy reading on a purified specimen of one cell type: refuses a cell outside scope, a platform without a reference, or under 90 % of the sites;
otherwise A = mean H(β) / H_ref with its state and the held-out precision.

[Contents](README.md) · [Previous](DC_09_4_stage_1_calibration.md) · [Next](DC_11_6_chain_v4_the_cell_shares_maintenance_readi.md)
