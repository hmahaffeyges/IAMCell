[Contents](README.md) · [Previous](DC_12_6_the_cell_shares_maintenance_reading_and_th.md) · [Next](DC_14_7b_the_deconvolver_s_development_tools.md)

## 7. The IAM-Deconvolver: `stage_deconv_v21.py`

**What it is for.** Given a mixed sample's array values, each cell's share, with a 95 % interval.

**Label: standard method** (weighted non-negative least squares against reference cell profiles), with the array atlas v2.1 as the reference.

**The reference.** For each site and cell, the atlas's best value μ and the spread a new person's cell has around it:
sd² = ((hi − lo)/3.92)² + donor_sd² + lab_sd² + 0.01². The first term is the uncertainty of the atlas's average (its 95 % range); donor_sd
is the person-to-person spread the atlas fit measured; lab_sd is the laboratory-to-laboratory spread, the SD of the fit's own
array-laboratory offsets (18 laboratories, 0.0065 when sealed); 0.01² is a floor. Version 1 used only the first term and is kept as
`SPREAD="mean_only"`.

**The markers.** For each cell, the 50 sites where it sits furthest above, and the 50 furthest below, its nearest other cell in the panel,
in units of their combined spread: z = |μ_c − μ_nearest| / √(sd_c² + sd_nearest²).

**The solver.** Non-negative least squares on the markers, each site weighted by 1 / √(Σ_k f_k² sd_k² + lab²), starting from equal shares
and refined over three passes. The shares are scaled to sum to 1 and the raw sum is reported.

**The intervals.** 200 refits, each on resampled marker sites and on cell profiles redrawn from the atlas's spread (a new person's cells
are not the average cell). The 2.5th and 97.5th percentiles give the interval. On held-out data they covered the truth 78 % of the time,
below the 95 % their name implies: they are information, not calibrated intervals (see below).

**Built from, tested on.** Built from the array atlas v2.1 alone. Tested by planted mixtures drawn from the atlas's own spread with a laboratory
shift (the file's `planted` test), then by the sealed real test: 200 mixtures of held-out purified arrays from E-MTAB-2145, a laboratory
the atlas never saw. Commissioned on the shares of neutrophils, monocytes, CD4 T and CD8 T cells: mean share error 0.016, every
number reproduced from a fresh clone (on AWS and on GitHub). Both sealed tests carried two bars: the mean share
error at most 0.03 (met: 0.029 for version 1, 0.016 for version 2), and the true share inside the 95 % interval at least 80 % of the time
(not met: 0.42, then 0.78). After both scores, limits study held the tool to its job, the share, so the
interval bar no longer gates it; the commissioning note discloses that the decision came after the scores, and the scores stand
unchanged. The intervals are therefore printed as information, labeled not calibrated.

**What it reads outside its own folder.** The laboratory spread comes from a synthetic known-answer script (development record), a file in a
test-record folder. It is a runtime input and belongs in the chain's references.

**How to break it.** Read a pure array of one cell: its own share should be at least 0.80. Plant a 5 % share of one cell into a mixture:
its interval should exclude 0 in most mixtures. Remove half the markers: the shares must be withheld.

**The physics, step by step.** The IAM-Deconvolver carries no quantity of IAM's Law (register D1: measured, atlas identity, not a law
quantity). Its place in the physics is that it decides which healthy reference every other reading uses.

1. **The reference (measured).** For each site and cell, the atlas's best value μ and the spread a new person's cell has around it,
   sd² = ((hi − lo)/3.92)² + donor_sd² + lab_sd² + 0.01².
2. **The solver (standard method).** Weighted non-negative least squares on 50 markers above and 50 below each cell's nearest neighbor, shares
   scaled to sum to 1; 200 refits for the interval (information, not calibrated).
3. **What it hands on.** Every cell found at 1 % or more is read against its own atlas reference (Methylation entropy reading for each cell), and the single-cell
   readings read the cell found most of. Maintenance reading's one-line reading needs no cell type for its prediction; the cell named here sets only the
   shape check's reference and the commissioned label.
4. **Status.** Commissioned on arrays for neutrophils, monocytes, CD4 T and CD8 T cells, share error 0.016; nothing of it is to be derived.

### stage_deconv_v21.py::reference
Reads μ, its range and the donor spread for the named cells from the atlas's compact parquet files (only those columns; 65,535 marks a
missing value) and builds sd as above.

### stage_deconv_v21.py::markers
The marker sites for the panel, as above.

The sites are kept in a cache on each machine under a key made from the reference's own numbers, its cells and `per_cell`, so an array after the first reads them instead of recomputing them (78 of 364 seconds on one array); a changed atlas, provisional column or panel makes a new key, so a stale list can never be used.

### stage_deconv_v21.py::markers_compute

The marker sites themselves, as `markers` computed them before the cache: for each cell, the sites that separate it most from its nearest other cell in the panel, in both directions.

### stage_deconv_v21.py::_solve
The three-pass weighted non-negative least squares. On sequencing with `--seq-noise-weight` (development), each site's own counting noise p(1-p)/n joins its weight, n the site's read count and p the model's prediction from the current shares, not the site's own noisy value (the way each sky pixel is weighted by its noise in a CMB fit); one more pass is made.

### stage_deconv_v21.py::deconvolve
The shares, raw sum, 95 % intervals and sites used for one sample.

It also records each cell's `resampled_median`, the middle of the resampled shares, beside the best fit, so a wide panel's two
estimates can be compared against known mixtures (development; the commissioned six-cell shares are the best fit, unchanged). `counts` (development): each site's read count on sequencing, passed to `_solve` for the counting noise, and resampled with the sites.

### stage_deconv_v21.py::sample
Inside the planted test only: builds a planted array, each cell's DNA drawn from the atlas's donor spread, mixed in known shares, plus a
laboratory shift and array noise.

### stage_deconv_v21.py::sample_check
For the second sealed test: a pure array passes when it reads at least 0.80 of its own cell. Failing arrays are listed and not mixed.

[Contents](README.md) · [Previous](DC_12_6_the_cell_shares_maintenance_reading_and_th.md) · [Next](DC_14_7b_the_deconvolver_s_development_tools.md)
