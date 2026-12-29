[Contents](README.md) · [Previous](DC_32_18_the_information_sphere_development.md) · [Next](DC_34_18c_iam_s_law_from_m.md)

## 18b. IAM's Information Sphere (development): `stage_law_sphere.py`

**What it is for.** Showing a sequenced sample against IAM's Law itself, pixel by pixel and job by job, with one layer per result the
law's inputs allow. The Information Sphere reads each pixel of the sequencing atlas v3 (a CpG island, or 50 consecutive CpGs outside islands) from the
sample's own molecules and compares it with the state the law predicts for the sample's own cells. Development.

**Label: established mathematics on IAM's derived values.** The angle between two Bernoulli states b and e is the Fisher-Rao angle
arccos(sqrt(b e) + sqrt((1 - b)(1 - e))); fidelity is its cos^2. The law's expected level at every CpG comes from the atlas v3 in the
sample's own shares (`expect_v3`): each share cell's law level, with the per-call loss q (q = T eps, T the laboratory's term) at
the CpGs the cell holds. Each angle is judged against its counting floor. The maintenance error rate (hold against the law) is the
held-error counter's isolated losses on the sample's qualifying molecules over their exact expectation under the law in the sample's own
cells, divided by the laboratory's term (`A_CONTROL_FREE`). The implied ATP equivalents per restore invert the slow-write rule. The restore balance
(1 + lost/held)/3 is output only through a law-module function and is otherwise NOT_RUN.

**The older path is retired.** The reading on the older sequencing atlas (`reading`), its input card (`CARD`, `card_of`,
`eps_of`: the self-reference line and typed stray, eraser and conversion values), the hold alarm (`hold_alarm`, `type_positions`) and
`--law-set` / `--law-card` are gone; git history keeps them. The sweep and fit tools now read the v3 reading (`sweep_v3`, `fit_v3`):
`--build law-sphere-sweep` and `law-sphere-fit` take `--pat` (the molecules), `--law-counts` (the run's saved counts, for its shares) and
`--law-vary KEY=LO:HI:N` with KEY the laboratory term `ATLAS_TERM_LAW` or `share` (with `--law-vary-cell`).

**The layers.** Angle to the law; that angle over its floor; fidelity to the law; the power-factor reading (cos of the angle, an analogy);
the angle between the law's and the atlas's expected points; angle to the atlas's counted level; hold against the law (the maintenance
error rate); energy held per mark (kT); share of each ATP kept as hold (phi); implied ATP equivalents per restore; the restore balance (only through
the law-module function); agreement of the file's two halves over their floor (the instrument's own check); depth. Every law number comes from
the law module (stage_law_constants); none is typed in the stage.

### stage_law_sphere.py::loss_of_eps
The per-call loss at a maintained CpG: the law's steady-state maintenance error itself, from the law function PER_CALL_LOSS. The law's steady-state maintenance error is per site, the steady-state probability that one site is in the lost state, so the maintained level is 1 - eps. The counter sees an isolated loss only with both neighbors held, and the exact expectation (expect_molecules) carries that factor (1 - eps)^2 itself: it is counting geometry, not a laboratory property. The chain solved q(1 - q)^2 = eps, which treated eps as the isolated-loss rate; the measured laboratory term 0.9114 was that factor, (1 - eps)^2 = 0.9129.

### stage_law_sphere.py::save_counts
As before (the per-unit counts written for re-reading), with the meter islands from atlas v3 (stage_entropy_law.meter_units; decision D12, Rule 0) in place of the older sequencing atlas's islands file.

### stage_law_sphere.py::load_counts
Reads saved counts back onto the sphere's units, with the run's shares; the sweep and fit tools take the shares from it (changed).

### stage_law_sphere.py::departure
Each pixel's departure from its reference value for one output: the law's value where it gives one; the angles from what counting
alone gives; depth from the sample's own median.

### stage_law_sphere.py::dilution_calibrate
dilution_calibrate(x, N): (development: calibration K14, depth dilution; the field's regression calibration, Fuller 1987, credited). A unit's counted neighborhood looseness x = loose / N carries counting noise var = x(1 - x)/N, which shrinks every slope fitted on x at low depth. Reliability lambda = 1 - mean(var)/var(x); each x is replaced by mean(x) + lambda (x - mean(x)). From the sample's own counts, nothing fitted. Used by stage_law_expect.read and both sides of stage_bare_side.read; the bundle records lambda per side. Restores the slopes down to 1/10 depth; D's own depth drift is not removed (open, with K13).

### stage_law_sphere.py::texture
The mean of the units' values in each cell of an equirectangular grid on the sphere (the information sphere's direction convention).

### stage_law_sphere.py::spec
The Information Sphere page's explanation: pixels of the sequencing atlas v3, departures from IAM's Law in the sample's own cell shares; the place of a point on the sphere is drawing layout.

### stage_law_sphere.py::unit_map
CpG index to sphere unit: each island one unit, then blocks of 50 consecutive CpGs outside islands.

### stage_law_sphere.py::load_ref
Reads the runtime reference: island bounds, block size, and the per-unit table of jobs, levels and held shares.

### stage_law_sphere.py::count_pat_units
The held-error counter's molecule rule per unit: levels from even lines; from odd lines held, unmarked and loose molecules, isolated errors
and gains on interior calls, with their opportunities.

### stage_law_sphere.py::_theta
The Fisher-Rao angle between two Bernoulli states.

### stage_law_sphere.py::push_for_odds
Inverts the slow-write rule held/lost = (x/2)/(1 - (1 - e^-x)/x) for the push x in kicks.

### stage_law_expect.py::read
the maintenance error rate on IAM's Law (control-free) (exact expectation): a sample's firm sites' steady-state maintenance error against IAM's Law derived from M, at the sample's own map of loosely held region, with nothing fitted to biology. Each firm unit's law steady-state maintenance error is the law module's EPS_DOMAIN(x, L) (IAM-Web eq:EPS_DOMAIN: E_HOLD, the reference hold from M; Q_CELL, the cell's Koide number from the same restore odds; L_STAR = 1/e, the looseness term's stationary point); x the unit's counted domain looseness (the loose share of molecules within 60 Information Sphere units on either side, the unit left out, depth-calibrated, K14); L the sample's loose share from Maintenance reading's count. Firm units: Information Sphere reference units with level >= 0.85 at >= 20 calls, pile-ups out, with x in 0.05-0.30 (the range the derivation was tested on; law.A_law_all_units gives every firm unit).
 Measured and expected: the held-error counter's isolated losses on the sample's qualifying molecules that lie wholly in the firm units read, and the counter's exact expectation on those same molecules (law_read). A_control_free = A_CONTROL_FREE(observed rate, exact expected rate): the ratio divided by the atlas laboratory's term on this reading, ATLAS_TERM_LAW (IAM-Web in:ATLAS_TERM_LAW, measured by role); the expectation itself carries no term. Needs the sample's molecules (held_molecules) and the pixel map; without them the reading is NOT_RUN with that reason. It goes to the headline as iam_a.A_control_free; the full record (the raw value, the bins, derived_level) is in the Information Sphere's record. The bins and derived_level (the sample's own intercept and its distance from l* = 1/e) stay on the unit counts: they read the held energy, not this ratio. Every law value and formula come from the law module; nothing is typed in the stage.
 The laboratory term was measured on the per-CpG form; through the exact expectation it is re-measured on the atlas libraries before this reading is used on samples (planted check W_EXACT: 1.0003 +- 0.0041 at term 1, 10 seeds).

### stage_law_expect.py::derived_level
Each cell type's reference level as DERIVED, printed beside the measured-constant form of read(). The law: a firm site's held energy E = ln((1 - eps)/eps) answers the looseness l of its domain (about 150-500 kb) in one term,

  E = E_law - n ln(l / l*),   n = Q_cell (1 - L).

Method, step by step: (1) take read()'s neighborhood bins of firm units (reach 60 Information Sphere units each side, the unit left out), each with its mean neighborhood loose share x, its steady-state maintenance error and its held opportunities; keep bins with 0.05 <= x <= 0.30 and 0 < steady-state maintenance error < 1; (2) n = Q_cell (1 - L), L the sample's own loose share from Maintenance reading's count; if n <= 0.02 (an almost wholly loose cell) the intercept cannot be read and the step stops with that reason; (3) in each bin, E0 = ln((1 - eps)/eps) + n ln x; their opportunity-weighted mean is the sample's intercept energy E0; (4) l* = exp((E0 - E_law) / n); (5) the distance from the lead, E0 - (E_law + n ln(1/e)), in kT.

Constants (module level), each with its source: EPS_LAW_A8 = {{canon:eps0_candidate:.5f}}, the law's steady-state maintenance error from M (the slow-write rule at x = 2M; the same value as stage_law_sphere.EPS_LAW); HELD_OVER_LOST = {{canon:odds_restore:.2f}}, the restore odds of that rule; E_LAW = ln((1 - EPS_LAW_A8)/EPS_LAW_A8) = {{canon:E_hold_candidate:.3f}} kT; Q_CELL = (1 + 1/HELD_OVER_LOST)/3 = 0.34887, the cell's Koide number (derived from M given the identification; met blind as the amount on 31 unread libraries); L_STAR_LEAD = L_STAR = 1/e from the law module (DERIVED: the stationary point of the looseness term; exact on the atlas, two other laboratories within, the rest a laboratory term; the unmethylated side's D read through it matches the field's measured D), against which each sample's own intercept is reported.

Tags: E_law and Q_cell DERIVED from M; the fall (1 - L) DERIVED in form, met blind; l* = 1/e DERIVED; each sample's own intercept MEASURED, its departure carrying a laboratory component (the atlas laboratory reads about 1/4 raw, through its held-error term 1.128, and about 0.37 on the law's scale). Known answer: on the 24 blind atlas libraries this function reproduces the stored per-library l* to 5e-5.

### stage_law_expect.py::eps_law
eps_law(x, L) is the stage's call of the law module's EPS_DOMAIN: the law's steady-state maintenance error at each firm unit's domain looseness x (clipped to 0.0001-1) in a sample of loose share L. It holds no formula of its own.

### stage_law_expect.py::law_read
A_law = the counter's isolated losses over their EXACT expectation under IAM's Law, on the sample's qualifying molecules lying wholly in the firm units read. Each call's per-call loss is q with q = eps_law(x_unit, L) (loss_of_eps; no laboratory term); the expectation conditions on the molecule qualifying (expect_molecules, one component: the sample at its own layout). A molecule with any call outside the firm units read is left out of both counts (its other calls have no law level in this reading). A_law over units with x in the derivation's range, A_law_all_units over all firm units; each with its standard error (exact_ratio), measured and expected rates, units, errors, chances, expected count and molecules (the counts behind the maintenance block's counting error), and the qualifying molecules in the sample.

### stage_law_expect.py::_words
Added. Replaces the retired instrument name in a text another stage wrote (a refusal, a count note, a mixture note) with the reading's field name, "the maintenance error rate". It changes words only, never a number.

### stage_law_expect.py::maintenance_block
Added. Rebuilds the bundle's maintenance block around one reading, the control-free maintenance error rate: the steady-state maintenance error at the sample's firm methylated CpGs divided by IAM's Law's steady-state maintenance error at the sample's own domain looseness and loose share, on the atlas laboratory's calibration term. It reads the value `read()` already computed (stored by the Information Sphere at `development.law_sphere.control_free`) and adds four things:
- the counting standard error: se(ln rate) = 1/sqrt(steady-state maintenance errors counted), and the rate's standard error = rate × that;
- the operating half-width in ln around the reference point 1, from the law module's `OPERATING_HALFWIDTH(se, SD_PERSON_LN_HELD_ONLY)` (k = 2; the width measured on the held-only reading, 0.051 in ln), and the operating range exp(−half-width) to exp(+half-width);
- the state: "inside the operating range", "exceedance above" (more steady-state maintenance errors than the law gives) or "exceedance below";
- the gauge's two ends on the same scale, the lower fixed point (`FLOOR`) and the upper fixed point (`CEILING_EPS`), each read through `A_CONTROL_FREE` at the law's expected steady-state maintenance error.
It keeps the block's identity and raw counts (stage, cell, chemistry, input, count, count note, steady-state maintenance error, loose share, sites, mixture record, per-cell note, refusal code, intake, pipeline, the separate clustering record, laboratory calibration) and drops every other key, listing the dropped names in `dropped`. The fields dropped are the old fitted line's A, band, state and prediction, the derived-line fields and their band and state, the old A's counting error, the density-standardized and shape-check readings, and commissioning text. A file Stage Q0 stopped (any refusal code but MIXED_SAMPLE) is not read. A mixture or mixed specimen is read on the whole sample and marked as a summary line, because each cell's own score on the law is the answer. When the Information Sphere did not run, or its record predates the error count, the block says so and gives no number. NO_CHAIN_CELL no longer stops the reading; the law needs only the sample's own layout. Only a file refusal stops it.

For a mixture: the headline maintenance error rate is the Information Sphere's whole-sample reading (development.law_sphere.whole.hold_vs_law, each called cell at its own atlas layout in its Deconvolver share), with its counting uncertainty and the operating range. The control-free reading sets its expectation from one sample-wide layout, which is right for one cell type but misplaces it in a mixture, where a CpG firm in one cell is loose in another (on the whole-genome synthetic run at the law it read 1.70 against the mixture reading's 1.048 and the known answer 1.000); it is kept beside the headline as single_layout_reading.
A mixture whose held calls carry no counted loss (a thin plasma chunk at 1-2 calls per CpG) gives the Information Sphere's whole-sample reading 0; the block then states 'maintenance error rate not read' with that reason and returns, where it had stopped the run on the logarithm of 0.

### stage_law_expect.py::summary
Added. The maintenance part of the run summary line: "maintenance error rate R ± SE (state; operating range lo to hi)", or "maintenance error rate not read (reason)", or "not run (no sequencing input)".

[Contents](README.md) · [Previous](DC_32_18_the_information_sphere_development.md) · [Next](DC_34_18c_iam_s_law_from_m.md)
