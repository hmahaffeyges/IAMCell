[Contents](README.md) · [Previous](DC_10_5_the_conductor_and_methylation_entropy_read.md) · [Next](DC_12_7_the_iam_deconvolver.md)

## 6. Chain v4: the cell shares, Maintenance reading and the sky: `stage_v4.py`

**What it is for.** Bringing the instruments commissioned after chain v3 into the one run: Stage D21 (each blood cell's share, from
the IAM-Deconvolver against the array atlas v2.1), Stage Q2 (Maintenance reading on sequencing data) and the sky (a picture of the Clustering reading's departures).
Nothing here is fitted at run time; every reference is a committed, stamped file.

**Stage D21's gate.** The six-cell blood panel (neutrophils, monocytes, B, CD4 T, CD8 T, NK) is read on the sites that separate those
cells in the array atlas v2.1. With fewer than half of those marker sites measured, the shares are withheld and the reason gives the count.
The 50 % line is operational, not measured. Shares of neutrophils, monocytes, CD4 T and CD8 T cells carry the commissioned label; B and NK
cells are printed as development. The error bars are information, not calibrated intervals.

**Stage Q2's order.** Count the molecules (from a `.pat` file or an aligned BAM), refuse a file with no qualifying molecules or tiles,
run the sample-shape check, then read A against the sample's own reference and band v1. The commissioned label attaches to CD8 T cells
(the parent type and its subsets) read by whole-genome bisulfite; every other cell type or chemistry is labeled development.

**The sky.** The Clustering reading's departure map, in the Clustering reading's own genomic order, laid on a HEALPix sphere in NESTED order: consecutive
indices fill compact patches, so a run of neighboring departures (what the Clustering reading scores) shows as a patch and scattered departures as
speckle. NSIDE is the smallest power of 2 giving at least one pixel per two sites. Departures are drawn in units of the sample's own
spread (median and 1.4826 × MAD), which leaves the Clustering reading unchanged, because the Clustering reading is unchanged by shifting or rescaling every
departure. The pixel-to-angle conversion is the standard HEALPix NESTED algorithm (Górski et al. 2005), written out here so the chain
does not need healpy; it matches healpy to 10⁻¹⁴ radians. **Label: standard method** (the HEALPix sphere of cosmology, used as a
display). Nothing is scored from the picture.

### stage_v4.py::_ex
The five-part explanation of a stop, for the cell shares and Maintenance reading (the same parts as `run_sample._why`).

### stage_v4.py::atlas_panel
Every cell type of the array atlas v2.1, read from the atlas's own columns, for `--cell-panel atlas`: the IAM-Deconvolver splits the sample into all
of them instead of the six blood cells. Development: the Deconvolver is commissioned on the six-cell panel only, so every share from another
panel is flagged.

### stage_v4.py::signed_call_levels
The signed-off sequencing call's input, exactly as at sign-off: each level is corrected by the islands meter, o_ref = q_atlas + (o - q_s)(1 - q_atlas)/(1 - q_s), where q_s is the sample's islands meter (marks at islands no reference cell writes) and q_atlas the atlas's own value from conversion_ref_v1.json, unclipped. It is used for the call only (stage_d21 with signed=True); every other reading keeps the rule that island marks are never taken as non-conversion. When the islands meter was not counted the levels pass unchanged and the record says so. Returns the corrected levels and a one-line record of the correction.
### stage_v4.py::stage_d21
Changed on the sequencing path only (when a v3 reference is passed). The array path, the commissioned v2.1 Deconvolver, is unchanged. With a v3 reference the shares now come from deconvolve_v3 instead of the v2.1 solver (non-negative least squares with weights refit from its own shares and a 200-refit bootstrap). The record names the tool as version 3, states that each interval is share ± 2 standard uncertainties, gives each cell's standard uncertainty, the interval's construction and its coverage factor, and drops the resampled median, which no longer exists on this path. When calls are given it states that the weights are fixed at equal shares and the interval uses each marker's calls.

Restored to the signed-off math: The Deconvolver's share stage. For every reference (the array atlas, or the sequencing atlas v3 for sequencing) it calls the signed-off solver `stage_deconv_v21.deconvolve` and records, for each cell, its share, its 95 % resampled interval, the resampled median, a resolution flag when the share lies outside its own interval, and the commissioning status. The reference field names the atlas read (`Atlas_IAMCell_v3` for sequencing). The error bars are recorded as "information, not calibrated", the same wording as on main. The closed-form interval (share ± 2 standard uncertainties from a sandwich covariance) has been removed together with the unconstrained solver that produced it.

Solver by reference. A sequenced sample read on the sequencing atlas v3 goes to stage_seq_atlas.deconvolve_v3, the sequencing solver. It starts from main's weighted non-negative fit on every cell, calls the cells present (Benjamini-Hochberg 5 % and a share of at least 2 standard errors), and refits the called cells alone. Each interval comes from bootstrapping the whole procedure. The record names the solver, the cells called and the all-cell fit. An array sample read on the array atlas v2.1 keeps main's solver unchanged. Before this date the v3 case called main's solver directly, so the called-cell refit never reached the one button.

Arrays (ARRAY_PLANCK_ORDER): an array sample is identified in Planck's order (stage_array_identify.identify) on the array atlas v2.1, and main's commissioned array solver's shares are kept beside (main_solver_beside) for comparison, never in place of the call.

### stage_v4.py::count_sequencing
Counts a `.pat` file (gzipped or plain) on the hg19 tiles, or an aligned BAM against its reference FASTA, with Stage Q2's one counter.

### stage_v4.py::counting_error
Maintenance reading's counting error, stated by every reading (finding F38): the steady-state maintenance error is holes counted among held-error chances, so its
counting error is binomial, √(ε(1 − ε)/n) for n chances, and A carries the same relative error. The record gives the chances, A's 95 % range
from counting alone, and that range's width as a share of the Normal band's width. It is recorded only: it never refuses a reading and never
changes A or its state, so a shallow sample, plasma included, is read and says itself how much of the band its counting uses. For example, at a steady-state maintenance error of 0.02: ten million chances use 3 % of the band's width, one million
9 %, a hundred thousand 30 %, ten thousand 94 % (`stage_v4.counting_error` on those counts).

### stage_v4.py::stage_q2
As before, without the sample-shape check and without the CpG-density standardization.

### stage_q2_selfref.py::_runs_expected
The expected number of runs of exactly 1, 2, 3, 4 and 5 or more consecutive losses when a molecule's own k losses fall at random among its
L calls: a run inside the molecule needs both neighbors unlost, one at either end needs one; divided by the number of ways to place k
losses. Exact (checked against every arrangement of small molecules); nothing fitted. Development, recorded only.

### stage_q2_selfref.py::_loss_runs
The run-length spectrum of losses on held molecules: observed runs by length beside the expectation above, and loss_run_ratio = observed
runs / expected runs (1 for independent losses, below 1 when losses come in stretches). Recorded only, never used in A.

### stage_q2_selfref.py::_tile_line
The locality test of Maintenance reading's line inside one sample: the steady-state maintenance error pooled in tiles judged firm and loose, the tile's mean call from the even
half of the sample and its steady-state maintenance error from the odd half, so no half judges itself; also by four bands of tile mean call. If the line is local,
firm tiles read the line at loose share 0 and loose tiles at loose share 1. Development, recorded only, never used in A (TERR, GLB).

### stage_v4.py::_compress
Takes every other bit of an integer: the step of the HEALPix algorithm that splits a NESTED pixel index into its x and y coordinates.

### stage_v4.py::nest_pix2ang
HEALPix NESTED pixel centers to colatitude and longitude.

### stage_v4.py::cscore_sky
Draws the Clustering reading's departures on the sphere in a Mollweide view and returns a summary (NSIDE, sites, pixels drawn, the share of
departures beyond 3). Without a departure map it draws nothing and says why.

### stage_v4.py::png_data_uri
Embeds a figure in the HTML report as a data URI.

[Contents](README.md) · [Previous](DC_10_5_the_conductor_and_methylation_entropy_read.md) · [Next](DC_12_7_the_iam_deconvolver.md)
