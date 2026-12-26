[Contents](README.md) · [Previous](DC_15_7c_iam_s_law_on_the_unmethylated_side.md) · [Next](DC_17_8_the_array_atlas_v2_1_s_commissioning_rules.md)

## 7d. The Deconvolver's tools: which function computes each one

Book chapter "The Deconvolver"; SOP section "The Deconvolver"; IAMCell database, Deconvolver rows. Each tool, its function, and its status. Per-function details are in the entries `stage_deconv_tools.py::*` and `stage_percell_law.py::*` (Decoder, by function name).

Identify (`stage_deconv_tools.py`):
- Cell shares: `fit_all` (non-negative least squares on levels and the two molecule tallies) with `jackknife` (50 genome blocks). In the chain.
- Presence call with false-discovery control (look-elsewhere): `look_elsewhere`. In the chain.
- Interval for small shares (posterior on the simplex): `sample`, `sample_from_counts`, `gaussian_in_f`, `_trunc_normal`. In the chain; likelihood corrected in the wiring edit (instrument line and class channels).
- One cell's filter (constrained internal linear combination): `ilc`. In the chain; atlas covariance added in the wiring edit.
- Fit check (reduced chi-square, out-of-span residual): `gof`. In the chain.
- The law's channel (held and bare molecule tallies): `_class_rows`, inside `fit_all`. Measured channels today; law levels in the wiring edit.
- The sample's own copy overdispersion from its two read halves: `measure_phi`. In the chain.
- Reference loading: `load_ref`; whole stage: `read`.
- Lineages, top share, mixture check, label check: `read` and `run_sample.py` (mixture_check, label_check).
- Plasma background template, catch-all column, sibling pairs, fragment naming, stacking: with the wiring edit (atlas v3 products).

Score each cell (`stage_percell_law.py`, information-sphere branch, enters with the wiring edit):
- Each cell at its unique runs (A_cell, B_cell): `em_cell` (the mixture likelihood, one cell at a time), `gather` (molecules at the cell's runs), `cell_params` (its L, kappa, domain looseness), `law_levels` (every other cell's law level there), `load_ref` (the per-cell reference), `read` (whole stage, with score first).
- Planted synthetic answers met before wiring: bare x1 -> 1.14 +- 0.21, x3 -> 3.44 +- 0.36; held x1 -> 1.00 +- 0.09, x2 -> 2.06 +- 0.13.

### stage_bare_side.py::read
The unmethylated side on one sample. Methylated side: the Information Sphere reference's firm units (level >= 0.85 at >= 20 calls, pile-ups out, opportunities > 0), binned by their neighborhood's loose share (60 units each side, the unit left out; ten bins); n_h is the held energy's fall per e-fold of looseness, fitted on bins with at least 20 steady-state maintenance errors, weighted by errors. Unmethylated side: the sample's own bare units (level <= 0.15 at >= 20 calls, at least one stray opportunity), the islands bare in every healthy type left out (they are the meter: their isolated-stray rate is removed from every bin), the same bins; n_b fitted over the methylated side's looseness range on bins with at least 20 strays; kappa = n_b / n_h. The bare line over all its bins gives a_b and the writer's selection step D through l* = 1/e. The traffic power t: bare units grouped by looseness at reach 60 and reach 10 and by the nearby firm units' held loss rate (thirds), the meter removed, the log stray rate fitted on the groups with the log nearby loss rate (t is its coefficient). Also: ATP equivalents per restore in each held bin (the slow-write rule inverted, divided by M) and its slope on ln l beside link 2's derived value -DRIVE_COEF (1 - L). Known answer: t and D reproduce the record exactly, n_h to 0.0003; kappa by this written recipe keeps every kappa result (pooled 0.806, the second laboratory's kappa - t = 1.17 against 1, the slope and the zero point consistent).



**The bare level against the law.** `lnD_less_nb` is the sample's ln D at l* = 1/e less its own bare amount n_b; `lnD_less_nb_law` is the derived value ln(g/f) + 1 = 4.0659 from M (the +1 is the looseness term's gradient at a fully loose domain). Their difference is the sample's bare level against the law, with no healthy reference. `lnD_counting_se` is its counting standard error.

 Counted looseness on the held and the unmethylated side is depth-calibrated (dilution_calibrate, K14) before the lines are fitted; out['dilution'] gives lambda_held and lambda_bare.

Takes eps_unit, the law's steady-state maintenance error per pixel (expect_v3 in the sample's shares); when given, the record carries held_amount_on_law
(held_line_forward) beside n_h. n_h itself is kept (all data stays). The depth calibration of the counted looseness is unchanged.

Read held_amount_on_law (1 on the law) for the held line's amount; n_h beside it is the counted amount, which falls with depth.

### stage_bare_side.py::read.xwin
Inside read: the loose share of a window of units each side of every unit (the unit itself left out), from running sums of the reference loose-unit flags; used at reach 60 and reach 10.

### stage_bare_side.py::score
Changed. The law's ln D at this sample is now `LND_LAW(NB_BARE(kappa, L), L, L_ref)`. The law's bare amount comes from the cell's OWN kappa in the atlas v3 dictionary (or `KAPPA_POOLED`, flagged), the sample's loose share L and the cell's layout L_ref. Before this edit the law's bare amount was the sample's own measured n_b. That read part of the law from the sample, so a sample could not depart from it on that term. The sample's measured n_b and kappa are still reported beside the law's, never used as the law.
- **Bare score:** D_law / D, the sample's stray writing at unmethylated CpGs over the law's. 1 = the law; right of 1 = less fidelity.
- **Standard error:** bare score × the counting standard error of ln D, from the sample's own bare line.
- **Operating range:** half-width from `OPERATING_HALFWIDTH(counting se, SD_PERSON_LND_BARE)`, with the same three states as the maintenance block.
- **Per bin:** each bare bin's measured ln-odds against `LND_DOMAIN` at its own looseness plus `LND_SHIFT`.
- **Kept fields:** `more_writing_lnD`, `ratio_to_law_strays`, `counting_se_lnD`, `person_width_lnD`, `exceedance`.
- **Replaced fields:** `operating_range_lnD` and `in_operating_range_units` give way to `operating_halfwidth_lnD` and `operating_range`. No chain file read the two old fields.
- **Not read:** when the sample has no loose share, the score is not read (before this edit it silently used 0).

### stage_bare_side.py::read.nwin
nwin(u, reach): (development: K14). The number of molecules N in a unit's neighborhood window (the same window as read.xwin), the denominator of its counted looseness; dilution_calibrate uses it for each unit's counting variance x(1 - x)/N.

### stage_bare_side.py::_E
The held (or unwritten) energy of an error rate e in kT: ln((1 - e)/e), the slow-write rule's odds read as an energy (Boltzmann).

### stage_bare_side.py::_wfit
Weighted straight line in ln x: returns the intercept and the slope (weights = counted errors).

### stage_bare_side.py::_coins
ATP equivalents per restore a steady-state maintenance error needs: the slow-write rule ln(g/f)(w) inverted for w at the observed energy (bisection), divided by M (one ATP = one ATP's M kT).

### stage_bare_side.py::_counting_se_lnD
`_counting_se_lnD(x, w)`: the counting standard error of the sample's ln D, from its own bare line. Each bin's log-odds carries counting variance of about 1/strays (Poisson), so the fit's covariance is (XᵀWX)⁻¹ with W the stray counts, and var(ln D) = var(a) + ln(l*)² var(b) + 2 ln(l*) cov(a, b). Checked on synthetic Poisson counts at two depths (formula 0.0038 against simulation 0.0039; 0.0379 against 0.0386). DERIVED (counting statistics); no healthy donors.

### stage_bare_side.py::layout_L
Changed. Now a thin wrapper over `layout()` that returns (L_ref, name), kept for older callers.

### stage_bare_side.py::layout
Added. Opens the atlas v3 dictionary (`tier0/dictionary.json`) through `stage_iamcell_atlas` with its manifest check and returns the named cell's layout loose share L_ref and its own bare-side response kappa. A cell with no kappa in the dictionary takes the law module's `KAPPA_POOLED` and is flagged. With no cell named, a cell absent from the dictionary, or no atlas v3, there is no L_ref and the cell takes `KAPPA_POOLED`; both outcomes are flagged and the reason is stated.

### stage_bare_side.py::held_line_forward
The held line's amount read like for like (decisions K13 and K14). The chain's bins and weighted line on E_OF_EPS are fitted twice at the same
units binned by the same counted looseness: on the observed losses, and on the law's expected losses (opportunities x EPS_LAB of the law's held
error at the pixel). The ratio is the held amount on the law's scale, 1 on the law; the counter's bend and the depth dilution of the counted
looseness enter both fits alike. Planted check W_OWED_K13_O4: on the law 0.991-1.008 at 600, 120, 60 and 30 window molecules; at 1.2 x the law
1.194-1.218; every value within 2 u of its planted answer.

### stage_bare_side.py::held_line_forward.fit
Inner helper of held_line_forward: the least-squares line of the counted held energy against ln looseness over the sample's bins, the same fit the counter's reading uses, so the law pushed through the counter is read exactly like the sample.

[Contents](README.md) · [Previous](DC_15_7c_iam_s_law_on_the_unmethylated_side.md) · [Next](DC_17_8_the_array_atlas_v2_1_s_commissioning_rules.md)
