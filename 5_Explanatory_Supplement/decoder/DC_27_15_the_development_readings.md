[Contents](README.md) · [Previous](DC_26_14b_the_report_s_globe.md) · [Next](DC_28_16_methylation_entropy_reading_against_the_a.md)

## 15. The development readings: `stage_toolkit.py`, `stage_comp_methods.py`, `deconv_v2.py`, `sky_statistics.py`

**What they are for.** Readings under development, run only when a `--dev-*` flag asks for them. Each writes its own record under
`bundle["development"]`, labeled "development (not commissioned)", and none changes the reading, the gauge or the tare. They are in the
chain so a development result is made by the same code a researcher can run. The one exception is `stage_toolkit.selftare_map` (section 5),
which has been Stage T step 1 on every reading and still lives in this file.

**Labels.** Direction, brightness and the per-cell B reading follow Methylation entropy reading's physics; the composition methods and the sky statistics
are standard methods (deconvolution, the angular power spectrum of a sphere with a shuffled null).

### stage_toolkit.py::_H
The entropy of a beta value in bits.

### stage_toolkit.py::_bc
Loads the blood composition matrix once.

### stage_toolkit.py::_rec
A development record with its label.

### stage_toolkit.py::selftare_ii
The development form of self-tare II: Methylation entropy reading re-read on the mapped values beside the reading. Kept for its earlier records; the one command
no longer calls it, because step 1 now runs on every reading.

### stage_toolkit.py::anchor_range
Development (preliminary): the span between the array's type II fixed-site anchors, R = U − L, the number the self-tare
divides by. A loss of the neutrophils' pattern that reaches every site is mapped away by the self-tare but narrows this span: tared against at
least 3 same-run healthy references, R_rel = R / median(R_refs), and the loss is (1 − R_rel) / f_neu with a limit of 2 × the references' spread /
f_neu. On synthetic bloods planted 1, 2 and 5 % read back as 0.97, 1.95 and 4.94 %. Not called by the one command yet; changes no reading.

### stage_toolkit.py::site_uncertainty
This array's own per-site uncertainty: the SD of β against the reference value over its fixed sites, per design and state.

### stage_toolkit.py::s_for
The per-site uncertainty for a list of sites, by design and state (low when the reference value is below 0.5).

### stage_toolkit.py::direction
D = mean over the identity sites of |r − 0.5| − |β − 0.5|: above 0, the sites have moved toward 0.5, toward disorder; below 0, away from it.

### stage_toolkit.py::direction_record
The direction record at the neutrophil identity sites against the cell's own reference (the expectation in whole blood), tared on the
same-run references' D.

Retired from the one button: the array route's oriented departure (stage_array_law, positive = less fidelity toward the full
surface) carries the direction on the gauge; in the planted test every called direction (41 of 60 arrays) agreed in sign and was called there too.
The development flag still runs it.

### stage_toolkit.py::trace_cell
In an isolated-neutrophil specimen, another blood group's contamination, called above 3 × this array's own standard error.

Retired from the one button: the Deconvolver's presence call found every planted 2 % and 5 % trace with no false call, and this
tool found no more. The development flag still runs it.

### stage_toolkit.py::foreign_cell
In whole blood, a non-blood template solved beside the 8 blood groups, called above 3 × this array's own standard error.

Kept on the full chain as a development tool: the reference-free unknown column did not recover an absent cell (AT18), so the
template fit stays; its call line of 3 standard errors is stated in its record.

### stage_toolkit.py::brightness
A 95 % interval on Methylation entropy reading by Monte Carlo from this array's per-site uncertainty.

Retired from the one button: its Monte Carlo half-width (0.00694 +/- 0.00042) equals the analytic per-site interval (0.0072).
The development flag still runs it.

### stage_toolkit.py::_mapping
Loads the CpG-to-HEALPix map of the development sky (NSIDE 128).

### stage_toolkit.py::residual_z
The development sky's per-site departure: z = (β − Σ f_g μ_g) / √(Σ f_g² (sd² + s_bp²) + 0.02²), with s_bp the atlas's between-person SD.

### stage_toolkit.py::_pixmap
The mean departure in each pixel.

### stage_toolkit.py::block_shuffle_order
A permutation that moves whole runs of consecutive sites within each chromosome: the null keeps short-range structure along the genome and
breaks where it sits.

### stage_toolkit.py::sky_from_z
The development sky's band powers against the block-shuffle null and the look-elsewhere statistic by simulation.

### stage_toolkit.py::sky_from_z.shuf
The band powers of one block-shuffled sky.

### stage_toolkit.py::_has_cols
Whether a parquet file holds the named columns.

### stage_toolkit.py::load_atlas_parents
Loads the atlas v2 parent blood cells' means, SDs and between-person SDs.

### stage_toolkit.py::sky
The development residual sky of one whole blood, with its null.

### stage_toolkit.py::_atlas_e
Builds the atlas_e solver once on the 12 array-measured circulating cells of atlas v2, with the neutrophil identity sites removed.

### stage_toolkit.py::atlas_e
The atlas_e composition, summed into the 8 blood groups.

### stage_toolkit.py::nilc_e
The NILC-e composition on the atlas_e templates, with each share's noise.

Array composition by a constrained internal linear combination in site space (decision T33; there is no needlet or scale step). Planted mixtures
from the array atlas: 0.958 of the fractions inside +/- 2 noise sd (expected 0.954); the fractions are not constrained to sum to 1 (0.9998-1.0001;
the sum is reported). Development until commissioned.

Run on every array sample, as the bundle's nilc section. The method is a constrained internal linear combination in site space; no needlet or scale step exists, because array sites are not a field on the sphere. Guarded by the planted check W_NILC (planted mixtures of the 12 templates: unbiased, and each fraction inside its own 2-sigma interval).

### stage_toolkit.py::percell_b
A B-cell Methylation entropy reading against the expectation for this blood's mix, on the development B-cell reference.

### stage_toolkit.py::epicv2_calibrate
An EPIC v2 IDAT pair through SeSAMe (an R package, run in its own environment) to β values on EPIC v1 probe names, replicate probes of one
CpG averaged and background-masked probes dropped. Development only: the chain's references are EPIC v1.

The one button calls this for every EPIC v2 IDAT pair (it is no longer a development option).

SeSAMe runs step by step (stage_epicv2_sesame.R): quality mask, type I channel, non-linear dye bias (linear when the non-linear step fails), pOOBAH, noob. The script records the probes, the quality-masked probes and the probes masked after pOOBAH; the record's detection block carries the detected fraction the intake gates on.

### stage_comp_methods.py::load_atlas
Loads an atlas parquet file indexed by site.

### stage_comp_methods.py::atlas_cells
The cell names in an atlas table.

### stage_comp_methods.py::subset_atlas
The columns of the named cells.

### stage_comp_methods.py::build_deconv
An atlas v2 solver on the named cells, with the neutrophil identity sites removed from its pool.

### stage_comp_methods.py::twin_merge
The atlas's own twin rule: a cell with no array measurement whose marker profile correlates with an array-measured cell above the
threshold is that cell on another platform, and the two merge.

### stage_comp_methods.py::mixture_twin
A cell whose template is reproduced by a non-negative, sum-to-1 mix of the other cells, above the twin correlation, cannot be told apart
from that mix in a specimen.

### stage_comp_methods.py::crlb
The Cramér–Rao bound on each share's SD for a solver's design at its markers.

### stage_comp_methods.py::NNLS8.__init__
Stage A's solver as a class: the 963 markers and 8 groups.

### stage_comp_methods.py::NNLS8.deconvolve
Stage A's shares, for comparison with the other methods.

### stage_comp_methods.py::ledoit_wolf
Analytic Ledoit–Wolf shrinkage of a covariance toward a multiple of the identity; no parameter to choose.

### stage_comp_methods.py::NILC.__init__
The NILC solver: sites, cells, means, variances and the noise model.

### stage_comp_methods.py::NILC._solve
One weighted, constrained solve.

### stage_comp_methods.py::NILC.deconvolve
The NILC shares in two passes.

### stage_comp_methods.py::to_groups
Sums atlas cells into the 8 blood groups.

### stage_comp_methods.py::met_a
Whole-blood Methylation entropy reading with another method's shares and profiles, for comparison with Stage M.

### stage_comp_methods.py::ceiling_flag
The entropy-ceiling flag for that comparison reading.

### stage_comp_methods.py::read_beta
Reads one β file.

### deconv_v2.py::DeconvV2.__init__
The atlas v2 solver: loci measured by every modeled cell; for each cell, markers chosen against its nearest other cell (margin at least
0.20, the top 200 by margin over pooled SD); variance v = μ_sd² + donor_sd².

### deconv_v2.py::DeconvV2._solve
One joint solve with f ≥ 0 and Σ f = 1, weights 1 / (Σ_c f_c² v_ci + σ²) iterated 5 times.

### deconv_v2.py::DeconvV2.deconvolve
The shares, and each cell's presence by 200 bootstrap resamples of the markers.

### sky_statistics.py::bandpowers
The mean power in each of six bands of the angular spectrum.

### sky_statistics.py::apodised_mask
A pixel weight that rises smoothly from 0 at the edge of the measured footprint to 1 a set angle inside it, so a sharp edge does not
spread power between multipoles.

### sky_statistics.py::_weights
Keeps the last mask's weights.

### sky_statistics.py::masked_spectrum
The pseudo angular power spectrum of a sky with masked pixels, with a hard or apodized mask.

### sky_statistics.py::shuffled_null
The band powers of skies made by shuffling the sky's own measured pixel values among its measured pixels: the mask, the count and the
distribution are kept, and only the arrangement is destroyed, so a difference from this null is spatial structure.

### sky_statistics.py::sky_spectrum_record
One sky's spectrum, band powers, measured fraction, share of pixels with |z| above 2, and its null.

[Contents](README.md) · [Previous](DC_26_14b_the_report_s_globe.md) · [Next](DC_28_16_methylation_entropy_reading_against_the_a.md)
