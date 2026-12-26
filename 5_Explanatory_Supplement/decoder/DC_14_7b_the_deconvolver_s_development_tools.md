[Contents](README.md) · [Previous](DC_13_7_the_iam_deconvolver.md) · [Next](DC_15_7c_iam_s_law_on_the_unmethylated_side.md)

## 7b. The Deconvolver's development tools: `stage_deconv_tools.py`
Development. Every sequenced sample, on every route (tissue, whole blood, sorted cells, plasma and other cell-free DNA), is also read by the Deconvolver's full development toolset, beside the commissioned Deconvolver of section 7, which stays unchanged until the new one is accepted. It works on the per-unit counts the Information Sphere's counter has already made for the sample (methylated calls and calls in two read halves; held, unwritten and loose molecules), so it adds no pass over the molecules. Its reference (`Runtime Matrices/Deconv_Tools/deconv_tools_ref_v1*`) is built once from the sequencing atlas's stored unit counts and the megakaryocyte column: each cell type's level and molecule-class profile per unit, its reference calls, the person-to-person spread from the atlas's deposited noise maps, the lineages the reference cannot separate, and each cell's range in 33 healthy plasmas measured by this same code. Written under bundle `development.deconv_tools` and printed in the report's page 'The Deconvolver's tools: which cells, how sure'. Development, not commissioned: it has had no acceptance test on a dataset it has never seen. Module constants: REF_DIR (Runtime Matrices/Deconv_Tools), VERSION ('deconv_tools_ref_v1'), PHI and PHI_B (the copy overdispersion, 1.5, in the fit and the zero-boundary sampler), NB (50 jackknife blocks) and STATUS_LABEL (the development label every reading carries). Reference files: deconv_tools_ref_v1.json (the record: cell types, lineage groups, region factors G, which types carry a measured class profile, the healthy-plasma ranges, the build's sources and each part's SHA-256), deconv_tools_ref_v1_units (the units read and the axis units), deconv_tools_ref_v1_P (levels), deconv_tools_ref_v1_Q_held, deconv_tools_ref_v1_Q_unm and deconv_tools_ref_v1_Q_loose (the held, unwritten and loose molecule profiles), deconv_tools_ref_v1_N (reference calls), deconv_tools_ref_v1_Nc (class counts) and deconv_tools_ref_v1_SIG (person-to-person spread). Built by jobs/deconv_ref_build.py from stored counts; rebuilt, never edited.

### stage_deconv_tools.py::look_elsewhere
Benjamini-Hochberg over all 74 cells searched: z = share / u (one-sided), q-values; called when q <= 0.05 (the false-discovery rate the Locator also uses). Field name: detection with false-discovery control (look-elsewhere correction; particle physics and cosmology credit).

### stage_deconv_tools.py::measure_phi
measure_phi(C): (development: calibration K24 beside map 2). The sample's own copy overdispersion phi from its two read halves at every unit: phi = sum (p_a - p_b)^2 / sum p(1-p)(1/n_a + 1/n_b), with the pooled level's own counting bias removed exactly (E[p(1-p) read] = p(1-p)(1 - phi/N), solved for phi). Replaces the fixed PHI = 1.5, which was never measured; known answer KA6 met at phi 1.0 and 2.5, +0.7 % at 1.5. Every share fit, jackknife, sampler and filter uses it; the bundle records it as overdispersion.

 When fewer than 200 units have 10 calls in each read half, phi is measured at 5, then 3, then 2 calls per half; only if that still fails is the counting floor phi = 1 (binomial, exact) used, and the record says measured = False with the reason. The old fixed 1.5 is gone. The bundle's phi record carries measured, min_calls and units.

### stage_deconv_tools.py::_trunc_normal
One draw from a normal truncated to an interval (the sampler's step). Unchanged in substance from the v1 code.

### stage_deconv_tools.py::read
read(Ccpg, ..., site_counts=None, lab_ref=None). Every tool on one sequenced sample, as before, with three changes. Decision D3: when the islands meter's counts are given (run_sample passes them when the laboratory correction was applied), the sample's marker levels are put on the atlas's scale by stage_conv_corr.apply_levels (unclipped) before the fit; the bundle's instrument key is now platform_meter's record and laboratory_correction the correction's record. Decision D9: the goodness of fit receives the person spread, the marker CpG numbers and the layout's correlation by lag. Decision D2: with LAW_REFERENCE_MAIN True and the atlas layout at the markers, every tool (fit, jackknife, look-elsewhere, lineages, sampler, matched filter, stacked signal, goodness of fit, unknown cell, read-level origin) identifies on the law-level reference, the same one Stage D21 reads; reference_levels names it. The law channel's record carries its role, and the measured levels are read beside it as the labeled comparison (shares_measured_reference, chi2_red_measured). Without the layout the measured levels are read and reference_levels says why. Module constants: LINE_APPLIED = False (D3), LAW_REFERENCE_MAIN = True (D2, set by W_LAWREF).

The platform meter (instrument) is read against the refit on the called cells when the refit exists, the same fit that gives the called cells' headline shares.

The matched filter for each cell takes the other cells out at the shares the bundle reports (the refit on the called cells when it exists), not at the all-cell fit's shares.

### stage_deconv_tools.py::load_v3
Reads the Deconvolver's v3 reference (Runtime Matrices/IAMCell_v3/deconv_reference_v3.parquet, through stage_seq_atlas.deconv_reference_v3, the same file Stage D21 reads): 74 cell types, 6,646 marker CpGs, each cell's level mu and person spread sd per marker. Puts the markers in genomic order (CpG number, the counter's 1-based index). Law pieces: none (identification by address). Output: dict cells, cpg, A (markers x cells levels), S (markers x cells spread), version; None when the file is absent.

### stage_deconv_tools.py::counts_at
Reads the chain's per-CpG counter (stage_law_sphere.count_pat_cpg: meth_a, calls_a, meth_b, calls_b) at the marker CpGs only. It indexes first and casts after, so the genome-length arrays are never copied. Law pieces: none. Output: the four arrays at the markers.

### stage_deconv_tools.py::_var
Each marker's variance at a mixture level: counting with the sample's own overdispersion phi, plus the person's own cells (sum of share squared times person spread squared). The level in the counting term is kept half a call from 0 and 1, so an unconstrained fit landing just outside [0, 1] never gives a marker an infinite weight. Law pieces: none.

### stage_deconv_tools.py::_gls_op
The fixed-weight least-squares operator with the one linear condition sum of shares = 1, unconstrained in sign. Output: L (the linear map from levels to shares), the constant, the unconditioned operator.

### stage_deconv_tools.py::fit_v3
fit_v3(y, n, A, S, phi, w=None, iters=60, cov=True, line=None). Decision D3: ONE correction acts on the levels, the chain's laboratory correction (stage_conv_corr), made before the fit. With LINE_APPLIED False (the module default) the shares come from the corrected levels directly: f = L y + c0 under fixed weights and sum f = 1, unconstrained in sign; a = 0 and b = 1 are returned so every downstream tool (matched filter, sampler, read-level origin) reads the levels as they stand; the share covariance is L diag(v) L^T with v the model's variance at the fitted point; line_applied False is recorded. line=True keeps the former joint fit of shares and platform line (development only, never on the button). Law pieces: none (identification by address). Output: f, a, b, w, v, L, c0, z, p, and with cov the share covariance, cov_ab (zero when the line is not applied) and raw_sum.

Restored to the signed-off math: The development tools' share fit, returned to the fit signed off on main (`fit_all`, level rows). It is weighted non-negative least squares with a sum-to-one row of weight 300, and the shares are normalized to sum to 1. Each marker's weight is 1/sqrt(V), V = phi p(1 − p)/n + b² sum_k f_k² S_k² + 10⁻⁶, where p = a + b (A f) is kept within 0.005–0.995. The weights are refined from the current shares on every pass, for up to 15 passes, until no share moves by more than 10⁻⁶. Share covariance is the Fisher information on the simplex, J (Jᵀ H J)⁻¹ Jᵀ with H = (bA)ᵀ diag(1/V) (bA). The platform line a + b·level is fitted with the shares only when it is applied (b kept at or above 0.2, as on main); otherwise a = 0 and b = 1. phi is the sample's own copy overdispersion when it is measured. No share is below 0.

### stage_deconv_tools.py::share_u
Each share's standard uncertainty u = the larger of its two evaluations of the same component: the block jackknife (Type A: person mismatch, genomic correlation) and the joint model (Type B: counting, person spread, platform line). Same rule for a and b.

### stage_deconv_tools.py::jackknife_v3
Block jackknife over 50 contiguous blocks of marker CpGs in genomic order; each block left out, shares and line refitted. Output: share covariance; a and b errors. Field credit: block jackknife (Quenouille, Tukey; CMB and large-scale-structure practice).

### stage_deconv_tools.py::lineages_v3
Cells the reference cannot separate at this sample's own counts: two cells are linked when their share errors correlate at or below -0.5 (the reference's weak Fisher directions); connected groups are lineages. Reporting convention, not a gate. Output: a group index per cell; the correlation matrix.

### stage_deconv_tools.py::sample_simplex
The posterior of the shares on the simplex, flat prior, zero boundary kept (the banana near zero): pairwise moves that keep the sum at 1, each an exact draw from the Gaussian likelihood truncated to the simplex. Pairs pre-drawn per sweep. Output: the kept draws.

### stage_deconv_tools.py::ilc_v3
Matched filter for one cell (constrained ILC; Remazeilles et al. 2011): unit response to the cell, zero response to its lineage siblings and to the platform offset; every other cell taken out at its fitted share. Weights = inverse variance x the cell's brilliance at each marker (atlas tier1 brill10). The filter is linear in the levels, so its error is propagated exactly, including the fitted shares of the other cells. Output: filter share and its standard error.

### stage_deconv_tools.py::stack_z
Stacked signal of one cell over every marker (stacking, as in stacked cosmological maps): the sample is refitted without the cell, and the residual is summed with weights that never depend on the sample's levels: the cell's brilliance signed by its contrast with the other cells' mean reference level (or that contrast times the fixed weight when no brilliance is given). A data-dependent weight correlates with the residual it multiplies; this was measured (null mean z 0.14 to 0.19) and removed. Output: z.

### stage_deconv_tools.py::gof_v3
gof_v3(y, p, v, A, fit, S=None, cpg=None, rho=None). Goodness of fit as before (reduced chi-square; the part some re-weighting of the atlas cells could explain and the part none explains). Decision D9 (AT08): its null width carries the genome covariance of person differences. Markers closer than the largest measured lag share person variance sum_g f_g^2 S_ig S_jg rho_g(lag) (stage_atlas_layers.correlated_chi2_var); with R the correlation of the standardized residuals, var(chi2) = 2 sum_ij R_ij^2 and the half-width at k = 2 is 2 sqrt(var)/dof. Without the atlas layout's correlation by lag the markers are taken as independent (var = 2N) and null_basis says so. Output adds null_halfwidth_k2, null_state (within the null, above, below), correlated_pairs, null_basis.

### stage_deconv_tools.py::unknown_states
The law's three levels at each marker, for a cell the atlas lacks: held, 1 - q with q = T eps(x, L) (LC.EPS_DOMAIN, LC.EPS_LAB, the chain's loss_of_eps); bare, the stray level 1/(1 + D(x, L, kappa)) (LC.STRAY_DOMAIN with LC.KAPPA_POOLED, flagged); loose, equal odds (LC.CEILING_EPS, the full surface). x = the median atlas looseness at the marker (l* = 1/e, LC.L_STAR, without the atlas); L = the sample's own loose share.

### stage_deconv_tools.py::unknown_column
The unknown cell's level at each marker: the law's level of the state most atlas cells are in there (the class most cells carry in the atlas layout; without the layout, held where most cells' levels lie above equal odds, bare where most lie below). The markers are the 74 cells' identity marks, so a cell the atlas lacks carries none of them. Output: the column; counts of held, bare and loose markers.

### stage_deconv_tools.py::catch_all
The unknown cell type (reference-free catch-all column): one more column beside the 74, solved with the shares and the platform line in the same unbiased fixed-weight fit (sum of all 75 shares = 1). Its person spread = the atlas cells' median at each marker. Interval share +/- 2u from the joint model; detected when it excludes 0. Output keys: share, u, interval, detected.

With keep (the called cells), the unknown cell is fitted beside the called cells alone, the same basis as the headline shares; the one button passes them. Fitted beside all 74 cells, the absent cells' small shares took share from the unknown column and its share read low.

### stage_deconv_tools.py::marker_layout
Unchanged reading of the atlas v3 layout at the markers (cls, x250, brill10; L and kappa from tier0/dictionary.json), plus, decision D9, each cell's person_covariance_by_lag from the dictionary as lay["rho"] ({} for a cell without donor halves). Measured by role.

### stage_deconv_tools.py::law_reference
Physics-based reference channels: each cell's level at a marker from IAM's Law where its class is held (1 - q, q = T eps(x, L); LC.EPS_DOMAIN, LC.EPS_LAB) or bare (LC.STRAY_DOMAIN(x, L, kappa)); its measured atlas level where loose or unclassed (layout, measured by role). A cell without its own L keeps its measured levels; one without its own kappa takes LC.KAPPA_POOLED on the unmethylated side, flagged. Output: the law reference, which entries are on the law, which cells took the pooled kappa.

### stage_deconv_tools.py::_brill_weights
A cell's brilliance at each marker as a weight, scaled to mean 1 over markers with a value; 0 where the atlas gives none; None without the layout.

### stage_deconv_tools.py::read_origin
Unchanged in method. Since decision D3 the fit's a = 0 and b = 1, so each molecule is scored at its cells' reference levels: the laboratory correction is already on the sample's levels and the platform line is a meter, never applied.

### stage_deconv_tools.py::_peak_rss_mb
The process's peak resident memory in MB (written into the output as peak_memory_mb, so every Google run reports it).

### stage_deconv_tools.py::lineages_v3.find
Union-find root lookup used to group cells into lineages.

### stage_deconv_tools.py::_norm_name
A cell name in one comparable form (lower case, words only), so names from the shares and the atlas match.

### stage_deconv_tools.py::platform_meter
platform_meter(y, n, A, S, phi, fit, nb=NB_V3). New, decision D3. The platform calibration line read as a meter beside the laboratory correction, never applied. With the shares fixed at the fit, the levels are regressed on the mixture's reference level, level = a + b (A f), using the fit's own fixed weights. Uncertainty: the larger of the joint model (sandwich at the fitted point) and the block jackknife over NB_V3 contiguous marker blocks (GUM, as decision D4). On the atlas's scale it reads a = 0, b = 1 within k = 2 (on_the_atlas_scale True); a departure says the laboratory correction left a residual line: it is recorded and never removed a second time. Field name: platform calibration line (offset and gain; a null channel, as in CMB null tests). Output: a, b, a_se, b_se, on_the_atlas_scale, applied False, name, note, uncertainty.

The meter regresses the levels on the mixture level that the headline shares give: on a sequenced sample whose Deconvolver calls two or more cells, the refit on the called cells alone; otherwise the all-cell fit. Reading the line against the all-cell fit, whose small shares on absent cells take share from the present ones, made the meter read a gain above 1 and an offset below 0 that belonged to the fit, not to the laboratory.

Its limit: a present cell below the Deconvolver's detection is not in the refit, and its signal enters the line. On synthetic mixtures at 12 calls per marker, with every present cell identified the meter reads offset and gain within 0.12 standard errors of the truth; in mixtures where a cell of about 3 % went undetected it read about 1.1 standard errors high in offset and 1.4 low in gain. A flagged line on a sample with small shares near the detection limit is read with that in mind.

### stage_deconv_tools.py::law_reference_v3
law_reference_v3(dsr, layout=None). New, decision D2. The main Deconvolver's identification reference on IAM's Law, adopted because the planted check W_LAWREF met its bar (law coverage of planted shares 0.600 against 0.352 for the measured-level reference; zero shares detected 4.6 % against 7.5 %). dsr is the v3 reference as Stage D21 reads it (stage_seq_atlas.deconv_reference_v3). Each cell's level at a marker becomes the law's level where the atlas layout classes it held (1 - q with q = T EPS_DOMAIN(x, L), through law_reference) or unmethylated (STRAY_DOMAIN(x, L, kappa); KAPPA_POOLED for a cell without its own kappa, flagged); its measured level where loose or unclassed (layout, measured by role); the person spread is unchanged. Without the atlas layout (IAMCELL_ATLAS not set) the measured-level reference is returned with the reason. Law pieces: EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN, KAPPA_POOLED (through law_reference). Output: ((R_law, markers), record: reference, law_levels_used, cells_on_the_law, kappa_pooled_cells, cells_without_their_own_L, decided_by).

### stage_deconv_tools.py::fit_v3._V
Inner helper of fit_v3: each marker's variance at the current shares, sum over cells of f_k^2 sd_k^2 plus the counting variance p(1 - p)/n, the weight of main's weighted non-negative least squares.

[Contents](README.md) · [Previous](DC_13_7_the_iam_deconvolver.md) · [Next](DC_15_7c_iam_s_law_on_the_unmethylated_side.md)
