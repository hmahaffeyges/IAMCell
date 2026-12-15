[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)



<a id="part-5"></a>
# 5. Validation

<a id="sec-statistics"></a>
## 5.1 Statistics, validation and the measurement standard

How every number gets its uncertainty and every test its pass line.

| Row | Question | Basis |
|---|---|---|
| [Within-person change between two samples](#row-i01) | How far has this person's methylation reading moved between an earlier sample and a later one, counted in the same bands both times? | DERIVED |
| [Group shift (two groups of one series)](#row-i02) | When two groups of people are each read for the same series and every person's reading is put on a relative scale by dividing by the reference group's median, do the two groups' relative readings differ in their average level, allowing for each group having its own spread and its own size? | STATISTICS |
| [Blind analysis and pre-registration](#row-t08) | Was the pass line set before the data were seen? | STATISTICS |
| [End-to-end simulation (inject and recover)](#row-t09) | Does the whole chain read back a known planted change? | STATISTICS |
| [Cross-calibration of two methods (Bland-Altman)](#row-t10) | Do two routes to one reading agree? | STATISTICS |
| [Measurement uncertainty (GUM)](#row-t17) | Does a result meet its bar within its uncertainty? | ESTABLISHED |
| [Jackknife errors](#row-t18) | How uncertain is a reading, from the data themselves? | STATISTICS |
| [Per-unit readings (per-unit system)](#row-t23) | How far is a reading from its reference, in units of the reference? | DERIVED |
| [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](#row-h10) | How far do the floor, the reference point and the ceiling move across the measured range of the ATP free energy? | derived values at a measured input's band |
| [Report safeguards: claim scan, scope, red flags](#row-s02) | Does every report claim only what its readings support? | rule |
| [The sample's results report: every result in its place, with its gauge and operating range](#row-s03) | What did this sample show, on every one of IAMCell's results, and where does each reading sit against the law and against the same person? | rule |

<a id="row-i01"></a>
### Within-person change between two samples

**Basis:** DERIVED

**Read against.** DERIVED: the person's own earlier sample, with the person's sixth canceled

**Question.** How far has this person's methylation reading moved between an earlier sample and a later one, counted in the same bands both times?

**Purpose.** Measures how far one person's reading has moved between an earlier and a later sample, both counted in the same bands, so the person serves as their own reference and change over time is seen that a single-sample operating-range check cannot show.

**Equation.** `d = ln(later) - ln(earlier); |d| > WITHIN_PERSON_HALFWIDTH(sqrt(se1^2 + se2^2), W, 1)`

**What it does.** This is the person acting as their own reference: a later cfDNA/methylation reading is subtracted from that same person's earlier reading instead of being set against a cohort reference range. It is the serial-sampling analog of subtracting a baseline frame to see what changed (field_ref: difference imaging), applied here to track departure in held-CpG fraction, stray methylation, or methylation entropy for one individual over time, which an operating-range check on a single sample cannot show.

**IAM's Law used.** WITHIN_PERSON_HALFWIDTH (the derived person share)

**How it works.** The person as their own reference, between two samples (stage_within_person.change, command line: stage_within_person.py EARLIER LATER, two bundles made by the one button). Whole sample: the maintenance error rate on the law from each bundle's Law Sphere (law_sphere.whole.hold_vs_law with its standard error), read in ln; d = ln(later) - ln(earlier); called beyond WITHIN_PERSON_HALFWIDTH(sqrt(se1^2 + se2^2), SD_PERSON_LN_HELD, 1) = 2 sqrt(se^2 + (1 - 1/6) W^2 (1 + 1/K)) with K = 1. Each cell found in both samples: its per-cell held score and unmethylated-side score (from the per-cell stage), in ln, with W = SD_PERSON_LN_HELD or SD_PERSON_LND_BARE. Output: state 'more writing', 'less writing' or 'unchanged within the person's range'. The same stage reads each cell against the person's other cells in one sample (within_sample).

**Why it is built this way.** One sixth of the person-to-person variance (PERSON_SHARE = 1/6, derived: half a settled record times the pump's third) is an offset the person carries across all their cells; it appears in both samples and cancels. A within-person comparison therefore uses the remaining five sixths, narrower than two independent persons and wider than no person term. Using the law readings already on the gauge keeps both samples on one scale.

**How it was tested.** W_PERSON (wire_checks.py) on 4,000 synthetic persons with four cells each (se 0.011): false "departs" calls between 0.02 and 0.08 (nominal 0.0455), a cell planted at twice its half-width called in at least 90% of cases, false shared-offset calls between 0.02 and 0.08. Each planted check builds a synthetic input with a known answer, runs the stage function on it, and compares the result with the answer by its own counting uncertainty at k = 2, the required threshold; wire_checks.py exits 0 only when every check passes.

**How to change or replicate it.** PERSON_SHARE (derived), SD_PERSON_LN_HELD and SD_PERSON_LND_BARE (measured once by role), and the functions WITHIN_PERSON_HALFWIDTH and SHARED_OFFSET_HALFWIDTH are computed from the law's measured inputs in stage_law_constants.py; the stage reads them by name and types none. The reading code is stage_within_person.py: change() for two samples, within_sample() for each cell against the person's other cells (called by run_sample on every sample with per-cell scores). The inputs are two bundles produced together, so a change upstream (the maintenance error rate, the per-cell scores) requires both samples to be re-read before the change is recomputed. After any change, run W_PERSON (wire_checks.py); it exits 0 only when its pre-written bars are met.

**What is new against the field.** Longitudinal within-person comparisons exist in the field, judged by changes in scores or by population reference ranges. New: the change is read on the law's gauge with a half-width in which the person's derived shared sixth cancels. No planted check yet covers a person's share of the width. Both samples are read against the law, not against each other's controls, so the change is a difference of two measurements.

**In power-system terms.** *trending against the unit's own baseline test* (same job). A unit's test results are trended against its own earlier results, a tighter comparison than the spread across the fleet. One person's later reading is compared with the same person's earlier reading in the same bands, so change over time shows that a single-sample check cannot.

**Other inputs.** the two prior readings for this person (each already banded/scored upstream), the counting-band definition, and the decoder run_sample.py (24 entries) with the --prior-pat option that pairs a sample with its earlier one for the same person

**In the chain.** [stage_within_person.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_within_person.py)

**What it produces.** [Each cell against the person's other cells](HB_6_everything_iamcell_reports.md#res-each-cell-within-person).

**Beware.** Both samples must go through the same chain, laboratory and counting rules; a change smaller than the two counting bands combined is not a measured move, and low-depth cfDNA widens those bands.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-i02"></a>
### Group shift (two groups of one series)

**Basis:** STATISTICS

**Read against.** STATISTICS: Uses unequal-variance t-test convention comparing group means/variances/sizes, not a law-module reference.

**Question.** When two groups of people are each read for the same series and every person's reading is put on a relative scale by dividing by the reference group's median, do the two groups' relative readings differ in their average level, allowing for each group having its own spread and its own size?

**Purpose.** Tests whether two groups read on the same series differ in their average relative reading (each reading divided by the reference group's median), using Welch's unequal-variance t-test; a group summary alongside the per-person measurements, never in place of them.

**Equation.** `t = (A_rel,1 - A_rel,2) / sqrt(s1^2/n1 + s2^2/n2), A_rel = A / median(A_ref)`

**What it does.** This is a group-level read-out, not a per-person one: it asks whether two cohorts, after each person's reading is normalized to the reference median, sit at different average relative levels. Because the two groups can have different spreads and different sizes, the comparison uses the unequal-variance form of the t-test (Welch's t-test, credited to B. L. Welch) rather than assuming the groups share one variance. It is a standard cohort-comparison tool sitting alongside the per-person readings, used when the question is about a shift between groups rather than about any single person's addressing-rate reading.

**IAM's Law used.** none: this is a group statistic (Welch's t-test) computed on relative readings; it does not call EPS_LAW, Q_CELL, or any other law function or derived constant from the law module - it sits outside the sphere by design.

**How it works.** Group comparison within one series (series group-comparison stage, collect and compare). Each person's reading comes from their bundle (default the array identity-site entropy ratio; on sequencing, the sorted, whole, or islands reading). Each reading is normalized: A_rel = A divided by the median of at least three reference readings run the same way (same slide, else same series). The two groups' normalized means are compared by Welch's unequal-variance test: difference, standard error sqrt(s1^2/n1 + s2^2/n2), t. Groups differ when |t| >= 2; otherwise no difference found, with the smallest difference the design could have found (twice the standard error). No planted check yet covers reading per cell against the atlas alone, without normalization.

The normalization step is removed. Instead, the group shift is stated as the difference of law readings A, already on the law's gauge. This is not an identification method. The law's constants are computed from the law's measured inputs and live in stage_law_constants.py; changes are made there and the chain's checks are rerun.

**Why it is built this way.** A single array reading is too noisy to call a small change; a group mean is not. Same-series comparison is required because untared readings differ between laboratories by several percent. Welch's form allows unequal spreads and sizes. The tare divides by reference readings, which is the compare-against-controls step the law makes unnecessary for readings already on the law's gauge, so the normalization is retired and the group shift is stated as the difference of law readings A. Printing the smallest detectable difference keeps "no difference" from being read as "no change."

**How it was tested.** Release check V10 (release_check_v4.py): on the committed readings of the validation series, the stage reproduces the sealed bars to every printed digit; its tare is word for word the sealed scorer's; groups in other specimens are labeled preliminary. The release check runs these from a fresh clone and exits 0 only when every check passes; a check that cannot run counts as a FAIL, never as a pass, and is never skipped silently.

**How to change or replicate it.** The rule (|t| >= 2) and tare are in the series group-comparison stage (functions tare, welch, compare). Constants for this are computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. Re-run release_check_v4.py V10 after any change. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Welch's t-test (1947) is standard for group comparison; nothing new is claimed for the method itself. In stage_groupa, A_rel = A / median(A_ref) normalizes each group's reading A by a reference group average, using a control-sample reference. No planted check yet covers removal of this normalization. As currently computed, the group shift is a comparison of each group's readings against reference arrays of the same series, not a direct difference of law readings. If the normalization is removed, each group's reading A is already on the law's gauge, so no control group sets its scale, and the group shift would be computed as the difference of these law readings A. This is not an identification test.

**In power-system terms.** *fleet comparison (two groups of units)* (same job). Two fleets of units are compared on their average per-unit performance. Two groups on the same series are compared with Welch's test on their relative readings, a group summary beside the per-person readings, never instead of them.

**Other inputs.** A and A_ref are per-person instrument readings (platform: sequencing); group membership, n1, n2, s1^2, s2^2 are properties of the two cohorts being compared; median(A_ref) is the normalizing reference drawn from the reference set. None of these come from the law module.

**Credit.** Welch, B. L. (1947), 'The generalization of Student's problem when several different population variances are involved' - unequal-variance t-test used here

**Beware.** As a comparison, its answer moves with the reference group chosen, unlike the per-person reading on the law's gauge; small groups give little power.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t08"></a>
### Blind analysis and pre-registration

**Basis:** STATISTICS

**Read against.** STATISTICS: Blind pre-registration is a statistical/procedural convention, not derived from IAM's Law module pieces.

**Question.** Was the pass line set before the data were seen?

**Purpose.** Ensures every test's pass line is written before the result is seen, including validation on never-seen samples, so verdicts on the chain's readings cannot be tuned to the data.

**What it does.** Every test's bar is written before the result; used in validation on never-seen samples.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Checks are run against pass thresholds set before the results are seen, not determined afterward. Validation uses samples the chain has not previously processed, and a verdict is computed only by the agreed threshold code at k = 2. In the chain, the planted checks carry their thresholds in the code, written before they ran (wire_checks_ident.py and wire_checks.py state 'bars written before the run'; W_PERSON names its plan). No link from this row to a sequence step is established. Output: the entry with its threshold and result.

**Why it is built this way.** A bar set after the result can be moved to fit it, consciously or not; writing it first makes a pass or a fail mean what it says. Never-seen samples guard against tuning the chain to the data that judge it. Bars at k = 2 tie every verdict to the measurement's own uncertainty (GUM). A replicating laboratory can then see that the bar did not move with the result.

**How it was tested.** Procedural, not code: the planted checks embody it (bars set in the code before running). No planted check yet covers an automated verification that each bar predates its result. This means no automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** Changes are made in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun. The planted checks' bars are in each check's docstring and body (wire_checks*.py). To change a bar, a new bar is written and dated before any new result is read; a bar is never moved after its result is seen, and conditions are never added after reading. The verdict is computed only by the agreed-bar code (k = 2, coverage at the stated rate), so a researcher replicating the work uses the same code with the same bar. New validation samples are chosen from data sets the chain has never read.

**What is new against the field.** Blind analysis (Klein and Roodman 2005) and pre-registration are established practice in physics and in clinical trials. Nothing new is claimed for the practice. The chain applies it to every validation test and every planted check: the bar is fixed before the result, and the verdict is computed only by the agreed-bar code at k = 2. A replicating laboratory can run the same code with the same bars.

**In power-system terms.** *settings fixed and approved before energization* (same job). Relay settings are calculated, reviewed and filed before the equipment is energized, not adjusted after an event. Every pass line is written before the result is seen, including validation on never-seen samples.

**Credit.** Klein J.R. & Roodman A. (2005) Annu. Rev. Nucl. Part. Sci. 55:141-163, doi 10.1146/annurev.nucl.55.090704.151521

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t09"></a>
### End-to-end simulation (inject and recover)

**Basis:** STATISTICS

**Read against.** STATISTICS: Row's own basis is STATISTICS; it's an inject-and-recover check using counting/pass conventions, no law pieces listed.

**Question.** Does the whole chain read back a known planted change?

**Purpose.** Plants a known change in real or synthetic data and reads it back through the whole chain, checking that the instruments recover a known answer end to end.

**What it does.** A known change planted in real or synthetic data and read back through the whole chain.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Known changes are planted in synthetic data and read back through the chain's own functions. The identification family (wire_checks_ident.py): W_IDENT_SHARES (planted mixtures on the chain's v3 reference of 74 cell types and 6,646 marker CpGs read back unbiased, shares plus or minus 2 u covering at the stated rate, Benjamini-Hochberg keeping false discoveries at or below 5 %); W_IDENT_READ (a whole planted sample: the planted cells present and only they); W_IDENT_UNKNOWN (an unknown cell at the law's level absent and at 15 %); W_IDENT_ORIGIN (read-level origin); W_IDENT_LAYOUT; W_IDENT_MEMORY (full size under 4 GB). The Deconvolver on Atlas_IAMCell_v3 has its own planted checks in wire_checks.py: W5 (each type's own levels read back as that type at share 0.9 or more; planted mixtures of 2 to 6 types with each share inside its 95 % interval in at least 90 % of cells; a type planted at 0 with an interval that includes 0 in at least 90 %) and W5U (the same over 20 seeds, on the chain's path and without calls). The readers: W3, W6, W_EXACT, W_LOCATOR, W_WINDOW, W_PERSON (wire_checks.py), W_SPHERE and W_GLOBE (wire_checks_sphere_globe.py), W_ENTROPY. Each judges at k = 2 by its own counting uncertainty; wire_checks.py exits 0 only when all pass.

**Why it is built this way.** A reading is believed only if the chain recovers a known answer through the same code that reads real samples. Synthetic data drawn from the law at known shares make the truth exact; planting a change of known size tests both recovery and false calls. Judging by the check's own counting uncertainty avoids arbitrary tolerances. Planting on the law itself means every check also confirms that the chain reads the law's own point as 1, its reference.

**How it was tested.** This row is the testing itself; its correctness rests on the checks being independent of the code they test (for example, wire_checks.py states q = eps independently of the chain). The identification checks had their bars defined in code before they ran, and all passed. Each check builds its synthetic data with a seeded generator, so a failure can be reproduced on any machine; the suite reruns after every wiring change.

**How to change or replicate it.** Add or edit checks in wire_checks*.py and list them in wire_checks.CHECKS; run on standard compute. Planted copies of real samples use the cell simulator. A new reading is not wired until its planted check passes: the check states its synthetic input, the known answer, the bar written before the run, and the counting uncertainty it uses. Checks must stay small (the sphere-globe checks run in under a minute and under 1 GB) so that the full suite can run after every change, and each check solves the law's quantities independently of the code it tests where it can. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**What is new against the field.** Injection-and-recovery tests are established in astronomy (for example Kepler transit recovery, Christiansen et al. 2013) and in silico mixtures are used for deconvolution. New in use: every law reading of the chain is checked by planting on the law itself. The difference from common practice is that the truth is the law itself: samples are drawn at the law's levels in known shares, so every check also tests that the chain reads the law's own point as 1.

**In power-system terms.** *end-to-end protection testing* (same job). A known fault is injected at the instrument transformers and the whole scheme, through communications, must trip correctly. A known change is planted in real or synthetic data and read back through the whole chain.

**In the chain.** [wire_checks_ident.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/wire_checks_ident.py)

**Credit.** An established practice with no single originator; credited to its standard reference in astronomy: Christiansen J.L., Clarke B.D., Burke C.J. et al. (2013) Measuring transit signal recovery in the Kepler pipeline. I. Individual events, ApJS 207:35, doi 10.1088/0067-0049/207/2/35 (simulated signals injected into the real data and recovered through the full pipeline)

**Beware.** Synthetic data recover only what the simulation models; a recovery on a plant is a check of the chain, not of the biology of real samples.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t10"></a>
### Cross-calibration of two methods (Bland-Altman)

**Basis:** STATISTICS

**Read against.** STATISTICS: Bland-Altman cross-method offset is a calibration/statistical convention, not a law-derived reference.

**Question.** Do two routes to one reading agree?

**Purpose.** Points two routes to one reading at the same samples (Bland-Altman) and treats a uniform offset between them as a calibration error of the method, not as anything about the cells.

**What it does.** Two methods pointed at the same samples; a uniform offset between them is a calibration error, not biology.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** It runs as a standalone tool on paired readings (python3 stage_cross_calibration.py PAIRS.csv), not inside the one button. The intended use: read the maintenance error rate by two routes on the same samples (the whole-sample route through the Law Sphere, and the sorted-cell route through the per-cell stage), and study their differences against their means (Bland-Altman): the mean difference (a uniform offset between routes), its limits of agreement (mean plus or minus twice the spread of differences), and any trend of the difference with level. A uniform offset is a calibration difference between routes, not biology. The comparison belongs to the maintenance family, not identification.

**Why it is built this way.** Correlation between two methods says nothing about agreement; Bland-Altman separates a constant offset, a level-dependent bias and random disagreement. On the law's gauge both routes should read 1 on reference samples, so any offset found is a calibration matter to be traced to its source, not absorbed into a correction. It is one of the few tools that can show a calibration problem between two law-based routes without a third instrument.

**How it was tested.** No planted check yet covers this step. A check would plant a known offset between routes and require it read back with its limits of agreement. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added to the chain's checks.

**How to change or replicate it.** Requires a series of samples read by both routes, a comparison function in the maintenance family, and a planted check. No planted check yet covers this comparison, so no reading of it appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it; the planted check is written with its bar before it is run, and the function enters the chain only after the check passes. The law's constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**What is new against the field.** Bland-Altman analysis (1986) is the standard method-comparison tool in clinical measurement. Nothing new is claimed for it. Its use here would be to check that the whole-sample and sorted-cell routes of the maintenance reading agree on the law's gauge; any offset would be traced to its source and reported, not absorbed into a correction factor.

**In power-system terms.** *main meter against check meter (a uniform offset is a meter error)* (same job). Two meters on the same circuit are compared; a steady offset between them is a calibration error, not a change in the circuit. Two routes to one reading on the same samples are compared, and a uniform offset is treated as a calibration error of the method.

**Credit.** Two methods read on the same objects and their differences studied: Bland J.M. & Altman D.G. (1986) Statistical methods for assessing agreement between two methods of clinical measurement, Lancet 327(8476):307-310 (the standard method-comparison reference); in cosmology the same move is the cross-calibration of two distance ladders

**Beware.** The whole-sample route reads about 6-8% below the sorted-cell route on never-used libraries, a uniform method offset. The offset comes from the mix weights used on a sorted library and disappears when the library's own type is used, but a library-level scatter of about +-0.18 remains, and only 2 of 12 libraries met the written prediction.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t17"></a>
### Measurement uncertainty (GUM)

**Basis:** ESTABLISHED

**Read against.** STATISTICS: Coverage factor, Type A/B uncertainty combination are counting/statistical conventions, not IAM Law pieces.

**Question.** Does a result meet its bar within its uncertainty?

**Purpose.** Applies the Guide to the expression of uncertainty in measurement to every verdict, with expanded uncertainty at coverage factor k = 2, so each result is judged against its bar within its stated uncertainty.

**What it does.** Every verdict uses the Guide to the expression of uncertainty in measurement: expanded uncertainty, coverage factor k = 2.

**IAM's Law used.** none: metrology standard

**How it works.** Shares from the Deconvolver carry the uncertainty of the fit used in stage_deconv_v21. The fit is weighted non-negative least squares on the marker sites: each site's weight is 1/sqrt(sum_k f_k^2 sd_k^2 + lab_sd^2), combining the cell profiles' spread at the current shares with a laboratory term (0.02 on arrays, already included in sd in version 2), refined over three passes starting from equal shares. Shares are reported normalized to sum to 1, with the raw sum shown alongside. Each share's 95% interval comes from 200 refits, each on marker sites resampled with replacement and on cell profiles redrawn from the atlas's spread (a new person's cells are not the average cell); the interval is the 2.5th to 97.5th percentile of the refitted shares, with their median recorded beside the best fit. Checks on these readings use k = 2 (about 95%).

**Why it is built this way.** Weighting each site by the spread the model itself predicts at the current shares lets well-measured, low-spread sites count most without using the noisy data to set the weights. Redrawing the profiles in each refit puts the person-to-person difference of real cells into the interval; resampling sites puts the choice of markers in. A percentile interval needs no normal assumption, which matters for shares near 0 or 1, and the 95 % level matches the agreed bar's k = 2 for verdicts.

**How it was tested.** Main's planted test (stage_deconv_v21.py planted) builds arrays from the atlas itself with each cell's DNA drawn from the donor spread, one laboratory shift and array noise: pure cells must come back at a share of at least 0.80; over 40 random mixtures the mean absolute error must be at most 0.03 and the intervals must cover the planted share in at least 80 % of cells; a planted 5 % share must have an interval excluding 0 in at least 70 % of 20 mixtures. On the v3 reference, W5 and W5U (wire_checks.py) plant mixtures and require each share inside its 95 % interval in at least 90 % of cells.

**How to change or replicate it.** LAB_SD (0.02), BOOT (200), PER_CELL (50 markers per direction) and the three passes are at the top of stage_deconv_v21.py and in _solve; the reference spread comes from the atlas (version 2 spread: range, donor spread and laboratory term). Changes to the fit or to the interval rule are made in stage_law_constants.py, which holds the law's constants computed from its measured inputs. Changes are made there and the chain's checks are rerun, and the bundle key and this row are updated together, so that readings from old and new bundles can be told apart.

**What is new against the field.** Weighted non-negative least squares for cell mixtures and bootstrap intervals are established; nothing new is claimed for them. What the chain adds is that the profiles are redrawn from the atlas's person spread in every refit, so each share's interval carries the difference between this person's cells and the atlas average, and every share of one sample is stated with its interval.

**In power-system terms.** *calibration uncertainty statement (expanded uncertainty, k = 2)* (same equation). Metering laboratories state each calibration with its expanded uncertainty under the GUM, at coverage factor 2. Every verdict here uses the same GUM rule, each result judged against its bar within its stated uncertainty.

**Credit.** Joint Committee for Guides in Metrology (2008) JCGM 100:2008, Evaluation of measurement data: Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections), BIPM

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t18"></a>
### Jackknife errors

**Basis:** STATISTICS

**Read against.** STATISTICS: Leave-one-block-out resampling, a counting/noise convention, basis explicitly STATISTICS.

**Question.** How uncertain is a reading, from the data themselves?

**Purpose.** Gives each reading its uncertainty from the data themselves by leave-one-block-out resampling, without assuming a distribution.

**What it does.** Leave-one-block-out resampling gives each reading its uncertainty without assuming a distribution.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** No planted check yet covers the full propagation path from stage_deconv_tools.jackknife_v3 to deconv_tools.cells[].se_jackknife, lineages[].se, and instrument a_se/b_se (through share_u).

The jackknife method gives an estimate of the shares' uncertainty alongside the bootstrap interval of the fit. The reference's units are divided into 50 contiguous blocks (NB) in their stored order; for each block the shares are refitted with that block left out (fit_all, the same model and weights), and the share covariance is (nb - 1)/nb times the sum of outer products of the refitted shares' deviations from their mean. The square roots of its diagonal are the shares' jackknife standard errors. The reported interval for each share is the 95% bootstrap interval of the weighted non-negative least squares fit (200 refits on resampled marker sites with profiles redrawn from the atlas's spread).

On planted data with a platform line, the jackknife alone came out about 6% low (0.0116 against an empirical 0.0124), so the headline u is the larger of the jackknife and bootstrap estimates. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**Why it is built this way.** Leaving out contiguous blocks, not single units, keeps correlation between neighboring units inside each left-out piece, so the spread of the refitted shares carries it, along with any mismatch between the person and the reference. The jackknife needs no model of the errors, which makes it a useful cross-check on the bootstrap interval, whose profile redraws assume the atlas's spread is right.

**How it was tested.** The method is the delete-a-group jackknife (Quenouille 1956; Tukey 1958; the block form for dependent data, Kunsch 1989). No planted check yet covers the jackknife itself; the reported interval is checked by the planted Deconvolver test (coverage of planted shares over 40 mixtures; a 5% share seen in 20 mixtures). Every check named here runs with a fixed seed, so a failure can be reproduced on any machine.

**How to change or replicate it.** NB (50) and jackknife are computed in stage_deconv_tools.py; the signed-off interval is produced in stage_deconv_v21.deconvolve (BOOT). Changing the block count, or making the jackknife part of the reported interval, requires updating the law's constants in stage_law_constants.py, computed from the law's measured inputs. Changes are made there, and the chain's planted checks and release checks are rerun, with the bundle key and this row updated together so that readings from old and new bundles can be distinguished.

**What is new against the field.** Nothing new is claimed for the jackknife. Its use here is as an error-model-free cross-check on each share's interval in one sample, so that a cell's presence can be stated with an uncertainty that does not rest on one assumption. The search covered methylation place-calling, clustering and single-sample methods (); the claim concerns how the reading is constructed, not any result on data, which rests on the tests above.

**In power-system terms.** *none* (none). No grid counterpart: the grid takes a meter's uncertainty from its accuracy class, not from leave-one-block-out resampling of the data.

**Credit.** Quenouille M.H. (1949) Approximate tests of correlation in time-series, J. R. Stat. Soc. B 11:68-84, doi 10.1111/j.2517-6161.1949.tb00023.x; Tukey J.W. (1958) Bias and confidence in not-quite large samples (abstract), Ann. Math. Stat. 29:614

**Beware.** With few blocks (few markers or low-depth cfDNA) the jackknife error is itself uncertain; blocks must be large enough to carry the correlation between neighboring CpGs.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t23"></a>
### Per-unit readings (per-unit system)

**Basis:** DERIVED

**Read against.** DERIVED: per-unit values on the law's base (floor, 1, ceiling)

**Question.** How far is a reading from its reference, in units of the reference?

**Purpose.** Expresses every sequencing score as the reading divided by the law's derived reference, so 1 is the reference point and each score states directly how far left or right of it the cell sits.

**What it does.** Every score is the reading divided by the law's reference (1 = the reference point), as power engineers express quantities as fractions of a base.

**IAM's Law used.** the base is the law's derived reference

**How it works.** Every sequencing score is written as the reading divided by the law's own reference for that reading, so 1 is the reference point. The chain does this inside each score rather than in one place: the held reading is A_CONTROL_FREE(rate, eps) = rate / (ATLAS_TERM_LAW x eps), with eps the law's steady-state maintenance error at the CpG's looseness and the cell's loose share; the per-cell held score is the fitted per-call loss over the law's per-call loss; the unmethylated-side score is the cell's stray rate, less the sample's meter, over the law's stray level 1/(1 + D). On the gauge, the floor 1/(1 + e^M) is far to the left, 1 is the law's reference point, and readings to the right mean more writing toward the full surface where every identity site is a coin flip. Shares are already fractions of the sample.

**Why it is built this way.** Dividing by the law's own reference makes every score dimensionless and comparable across readings, cells and laboratories, and gives it a fixed zero and scale from physics: 1 means the cell writes as the law predicts, a value right of 1 means more writing, and how far right is read against the ceiling. Without a common base, scores in different units (error rates, ln D, per-million counts) could not be placed on one gauge. Power engineers use the same device: quantities as fractions of a defined base make equipment of different ratings comparable.

**How it was tested.** The per-unit form is checked wherever a score is checked at the law: W_EXACT (molecules drawn whole on the law read 1 on the Law Sphere and on the control-free reading), W6 (the maintenance block and the unmethylated side read 1, and 1.3 times the law's error reads its known answer), W2 (per-cell held and unmethylated scores read 1), W_ATLAS_LAYERS (the constitutive background reads 1 and 1.3). No planted check yet covers every score in the bundle carrying its base and reading 1 on one planted sample.

**How to change or replicate it.** The bases are law-module functions (A_CONTROL_FREE, EPS_DOMAIN, STRAY_DOMAIN, LND_DOMAIN and the laboratory term), set in stage_law_constants.py, computed from the law's measured inputs. A score's division is handled in its own stage (stage_law_expect, stage_bare_side, stage_percell_law, stage_atlas_layers). No planted check yet unifies them into one final tare. Changes are made in stage_law_constants.py and the chain's checks are rerun. Until then each stage names its base in its own record.

**What is new against the field.** The per-unit system is the standard of power-system analysis (Grainger and Stevenson, Power System Analysis, 1994, section on per-unit quantities), credited. Normalizing methylation readings to a control mean is common; this row's difference is the base: the law's derived reference, not a control sample, so every score has a fixed zero and a fixed scale. The device itself is borrowed; the derived base is what makes it a measurement rather than a comparison.

**In power-system terms.** *per-unit system* (same equation). Every quantity is divided by its base, so a 230 kV bus and a 13.8 kV feeder both read 1.00 pu at nominal. Every score is the reading divided by the law's own reference for that reading, so 1 is the reference point and the score says how far left or right of it the cell sits.

**Credit.** The per-unit system of power-system analysis: quantities expressed as fractions of a defined base; standard textbook treatment, e.g. Grainger J.J. & Stevenson W.D. Jr., Power System Analysis (McGraw-Hill, 1994), section 1.10 Per-unit quantities

**Beware.** A score is only as good as the reference it is divided by; a reading beyond the operating range is an exceedance to re-check.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-h10"></a>
### Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)

**Basis:** derived values at a measured input's band

**Question.** How far do the floor, the reference point and the ceiling move across the measured range of the ATP free energy?

**Equation.** `every law value evaluated at DG_ATP = 53.5 and 61.7 kJ/mol (DG_ATP_BAND); e.g. the reference steady-state maintenance error 0.045 to 0.039`

**What it does.** The coin's size is a measured input with a published range. Evaluating every derived value at both ends of that range gives the gauge's own uncertainty from its one measured physical input, stated beside every reading as metrology requires (GUM, Type B).

**How it works.** The law module evaluates every derived quantity twice more, at both ends of the measured band of the in-cell ATP free energy, DG_ATP = 53.5 and 61.7 kJ/mol (DG_ATP_BAND), by calling the same law() function with only DG_ATP changed. The result is stored as BAND, one pair per derived value: for example the reference steady-state maintenance error EPS_LAW runs from 0.0449 to 0.0393 across the band (0.0445 at the central 54 kJ/mol), and M from 20.75 to 23.93. stage_iamrcell.assemble writes the gauge into the bundle (M, the floor, the reference hold in kT, the reference steady-state maintenance error, the restore balance, l*) with an atp_band entry carrying both ends of the band for every derived value. Resolution: one gauge per run; it does not depend on the sample.

**Why it is built this way.** The gauge has one measured physical input, the size of the coin, which is set by the cell's own ATP, ADP and phosphate concentrations and is published as a range. Every fixed point (the floor, the reference point, the ceiling's position in balance units) scales with it. Evaluating the whole law at both ends of the range states how much of a reading's distance from 1 could come from that input alone, which is the Type B uncertainty metrology asks for beside every reading. Using the same law() function guarantees the band is computed by the same equations as the central values.

**How it was tested.** IAMCell_equations.py prints this value. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; its equations are re-evaluated independently by the physics audit (CANON/physics_audit.py), which refuses a module that differs from the constants. Changes are made in stage_law_constants.py and the chain's checks are rerun. No planted check yet covers the bundle's gauge carrying the band and its values equaling law() at both ends in wire_checks.py. The band values in this row were reproduced by evaluating the module's law() at both ends of DG_ATP_BAND.

**How to change or replicate it.** The band is the measured input DG_ATP with its band, computed into stage_law_constants.py (DG_ATP_BAND, BAND). The bundle entry is built in stage_iamrcell.py::assemble. A new band or a second banded input (for example the cell temperature) means changing the input, recomputing the constants in stage_law_constants.py, extending the band loop, and rerunning the physics audit. The bundle entry carries the band of every derived value, so no change is needed in the assembly when a value is added to the law.

**What is new against the field.** Type B evaluation of uncertainty from the stated range of an input is specified in JCGM 100:2008 (the GUM). Methylation readings are reported without a physical gauge, so there is no such input to propagate. This item concerns the uncertainty of the gauge itself, from its one measured physical input, printed with every run by IAMCell_equations.py. The bundle carries the band at iamrcell.gauge.atp_band, and the report prints it. No prior use of a physical-input band as the gauge uncertainty of methylation readings is known.

**In power-system terms.** *ratings evaluated at both ends of the ambient range* (same job). Ratings are computed at the extremes of the ambient assumptions, so the operator knows how far they move with the one input that is not fixed. Every law value is evaluated at both ends of the measured ATP free-energy band, giving the gauge's own uncertainty from its one measured physical input.

**Other inputs.** DG_ATP, DG_ATP_BAND, T_CELL (law module)

**In the chain.** `IAMCell_equations.py`

**What it produces.** [The readings gathered for the report](HB_6_everything_iamcell_reports.md#res-iamrcell); [Readings by family](HB_6_everything_iamcell_reports.md#res-iamrcell-families); [Readings gathered](HB_6_everything_iamcell_reports.md#res-iamrcell-gathered); [The gauge's marks for this run](HB_6_everything_iamcell_reports.md#res-iamrcell-gauge); [Readings not gathered](HB_6_everything_iamcell_reports.md#res-iamrcell-not-gathered); [Operating range](HB_6_everything_iamcell_reports.md#res-maintenance-operating-range).

**Credit.** JCGM 100:2008 (GUM), Type B evaluation

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-s02"></a>
### Report safeguards: claim scan, scope, red flags

**Basis:** rule

**Question.** Does every report claim only what its readings support?

**Equation.** `every rendered claim is scanned against the allowed wording; readings without a passing planted check are labeled as such; scope is stated; red flags are listed`

**What it does.** Was in the earlier report (report_v3: claim scan, red flags, scope); the current report builder lacks it. Rebuilt with the report.

**How it works.** Report safeguards as they exist in code. In the earlier report (report_v3.py): red_flags builds STOP, FLAG, WITHHELD, CAUTION, and NOTE entries from the bundle alone (refusals, out-of-scope readings, readings without a passing planted check). The safeguards block runs a rendered-claim scan of the report prose against CLAIM_SCAN, a regular expression of words the report may not print (disease, cancer, cohort, population, risk, diagnosis, patient, and related terms), plus a formula self-test and anchors. The current v4 report (report_v4.py) imports the same CLAIM_SCAN and refuses to write front or globe prose that matches it. No planted check yet covers the scope statement and red flags for the report built from the report specification. Constants used by the law are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun.

**Why it is built this way.** A report must not claim what its readings do not support: a reading of distance from the law is a measurement, not a diagnosis, and readings without a passing planted check must be labeled. Scanning the rendered prose (not the template) catches wording introduced anywhere in the build. Building red flags from the bundle alone keeps them reproducible from the stored record. A red flag that can be rebuilt from the stored bundle can be audited by a third party.

**How it was tested.** Release checks V11 (release_check_v4.py: every stop of the one command explained and shown in the report) and E10 (incomplete blocks are labeled) apply. The claim scan itself raises an error in report_v4 when it matches. No planted claim is yet included in the rebuilt report. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output is confirmed only by the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** CLAIM_SCAN and red_flags in report_v3.py; the v4 checks in report_v4.py; the rebuilt report's builder (private). Re-run release_check_v4.py. The list of forbidden words is one regular expression shared by the v3 and v4 builders, so a change made there applies to both. The scope statement and the red flags must be rebuilt in the report generated from the report specification, each with a planted claim that must be caught; release_check_v4.py is then re-run (V4 and V11 check the report's sections and explained stops).

**What is new against the field.** Report validation and wording controls are standard in clinical reporting. Nothing new is claimed for the method. Its purpose here is specific: a law-based reading is a measurement of distance from the law, and the report must not turn it into a diagnosis or a population claim. The scan enforces that on every rendered page; the scope statement and red flags still owe their rebuild in the current report.

**In power-system terms.** *per-unit system with tiered facility ratings; No grid counterpart named for the scope statement. The Report it belongs to corresponds to the per-unit system with tiered facility ratings.* (same equation; no counterpart). same mathematics, different quantities: every score divided by its cell type's reference base, exactly as the per-unit system divides each quantity by its base; tiered reference ratings in the structure NERC FAC-008 and FAC-011 require for facility ratings and operating limits.

**Other inputs.** the bundle; the allowed-wording list

**In the chain.** [report_v3.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/report_v3.py)

**What it produces.** [Report safeguards](HB_6_everything_iamcell_reports.md#res-report-safeguards); [Claim scan](HB_6_everything_iamcell_reports.md#res-report-safeguards-claim-scan); [Red flags](HB_6_everything_iamcell_reports.md#res-report-safeguards-red-flags).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-s03"></a>
### The sample's results report: every result in its place, with its gauge and operating range

**Basis:** rule

**Question.** What did this sample show, on every one of IAMCell's results, and where does each reading sit against the law and against the same person?

**Purpose.** A measurement is only useful when it reaches the reader with its uncertainty and its limits. Without one report built from the full list of results, readings that the chain computes are lost on the way to the page (when this report was first built, 64 of 396 results had never reached a page). The report is that list, filled from one sample.

**Equation.** `placed(r) for every r in the 396 results; for a reading on the law: band against the law 1 x exp(+/- 2 sqrt(u^2 + W^2)); band against the same person's earlier sample 1 x exp(+/- 2 sqrt(u^2 + (5/6) W^2 (1 + 1/K))), K = 1; u = SE / reading`  
*Symbols:* {'u': "the reading's own relative standard error, from the sample's counts", 'W': 'the person-to-person width: 0.040 (methylated side), 0.080 (unmethylated side)', '5/6': "the person's own sixth cancels between two samples of one person", 'K': 'the number of samples or cells compared with (1 for an earlier sample)'}

**What it does.** Each run of the one button writes, beside its bundle, one self-contained report. It lists every result IAMCell reports under its kind and route, gives each one's value at a glance, and then gives each its entry: read on this sample (value, uncertainty, the gauge from floor through 1 to the full surface, the two operating ranges), not assessed on this run with the run's own reason, or a result of the other route. The Globe and the Information Sphere appear as pictures and in the turnable viewers.

**How it works.** report_hb.render reads the bundle and report_catalog.json (generated from the same list of results as this Handbook); resolve finds each result, under each cell's name for per-cell results and in the run's layers file for the Sphere's layers; gauge_block and bands draw each reading on the law's scale from the law module's own marks and half-widths; report_globes draws the two spheres. Nothing is computed: every number is the chain's.

**Why it is built this way.** The list of results is one record, so the Handbook and every report carry the same results in the same order; a result added to the chain without a place in the report stops the build.

**How it was tested.** Planted check W_REPORT_PLACES: every one of the 396 results placed; a reading planted at 1 reads inside its range; one at 1.30 reads as an exceedance right of 1; the same-person band for two samples is wider than the band against the law; per-cell fields resolve under every cell's name. Read on the real plasma pd01 (268 results read) and the synthetic full mix.

**How to change or replicate it.** CLAIM_SCAN and red_flags in report_v3.py; the v4 checks in report_v4.py; the rebuilt report's builder (private). Re-run release_check_v4.py. The list of forbidden words is one regular expression shared by the v3 and v4 builders, so a change made there applies to both. The scope statement and the red flags must be rebuilt in the report generated from the report specification, each with a planted claim that must be caught; release_check_v4.py is then re-run (V4 and V11 check the report's sections and explained stops).

**What is new against the field.** A report whose every reading on the law carries a scale set by physics (floor, 1, full surface) and an operating range from the sample's own counts and one measured width, rather than a comparison with control samples.

**In cosmology.** *The Planck Legacy Archive's product pages and the Explanatory Supplement's per-product description: each delivered map and number listed with its units, its uncertainty and the pipeline step that produced it.*.

**Why cosmologists invented it.** Planck released dozens of maps and hundreds of numbers; without a product list tied to the pipeline, users could not tell which number came from where, or how far to trust it.

**How IAMCell adapts it.** Each IAMCell result is a product: named, linked to the instrument that makes it and to its equation, and delivered with its uncertainty and, on the law's scale, its gauge.

**In power-system terms.** *The control-room summary display* (same equation; no counterpart). Every meter in the station on one board, each with its operating limits marked, so an operator sees at once what is inside its limits and what has exceeded them.

**Other inputs.** the bundle; the allowed-wording list

**In the chain.** [report_v3.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/report_v3.py)

**Beware.** The report shows what the bundle holds; a result the chain does not write on a route is shown as not assessed with its reason, and the showcase runs are the test that every result is written on at least one route.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="tested"></a>
## 5.2 What sets each cell type's own level: every input tested

Each input tested as a source of each cell type's own maintenance level, with the result and the evidence (34 inputs). An input that does not set the level is a result too.

| Input | Value or range tested | Result | Evidence |
|---|---|---|---|
| Coin size (dG_ATP) | 53.5-61.7 kJ/mol | Does not set the level | not met alone; could carry up to ~40 % |
| Temperature | x1.003 per K | Does not set the level | not met; the spread would need ~134 K |
| Cell division rate |  | Does not set the level | not met (null test 11-13) |
| Age within a type | 19 libraries | Does not set the level | not met |
| Eraser share by 5hmC (TAB-seq) and TET knockouts | Hohos 2016; a recorded test, a recorded test | Does not set the level | not met by 5hmC or TET knockouts; see active demethylation (TET) route row |
| Writer precision by type | unmarked-side error, referee lab | Does not set the level | not met (11-15) |
| Open-chromatin extent (traffic as extent) | CATLAS cCREs | Does not set the level | not met twice |
| Packing (ChromHMM packed share) | Roadmap 15-state | Does not set the level | not met |
| Double loss, run lengths, damaged minority | 150 libraries | Does not set the level | not met |
| Location in late-replicating DNA | Repli-seq thirds, 12 libraries | Does not set the level | not met (A8L2T); late excess is a family trait |
| Tissue oxygen | Carreau pO2; GSE197512 | Does not set the level at this depth | sign as predicted, not significant |
| Hormone and sugar uptake (GLUT4, INSR) | HPA | Does not set the level | not met |
| Synchronous orders (stretch or region rewrites) | injection on a real library | Does not set the level | lowers A, ruled out |
| Replication-independent histone H3.3 | HPA | Does not set the level | opposite sign, likely nuclei artifact |
| Immediate-early (activity) genes | HPA | Does not set the level | not met |
| Within-type asynchrony | Tabula Sapiens 2.0 | Does not set the level | too weak |
| Cell lifespan across tissues | Sender-Milo 2021 | Does not set the level | no relation |
| Donor effect | 152 libraries | Does not set the level | each cell type's own reference level is a type property |
| Repeats in unused dense tiles |  | Does not set the level | no effect |
| Coupling (losses next to each other), corrected |  | Does not set the level | no order after the loss-level correction |
| Duty-cycle crew form |  | Does not set the level | 2.4x too steep (11-14) |
| Own-program dense places |  | Does not set the level | own genes held best, no link to level |
| Eraser route (islands gain vs held loss) |  | Sets part of the level | ~43 % (13-81 %) of the spread on active demethylation (TET) route; no stray signature on the sphere's variable units; simulator cap x1.16 |
| Crew expression, DNMT1 + UHRF1 RNA | HPA, 29 groups | Partial evidence | rho -0.37, mostly the copying signal; needs crew PROTEIN by type |
| Activation history, asynchronous orders | T cells, same donors | Partial evidence | naive low, memory high; simulator and injection support the asynchronous form; order-frequency table not built |
| Slow residue per day spent ordered | CD4 lifespans | Partial evidence | central memory highest in 3 of 3 donors |
| Clock sites (call-up count) |  | Partial evidence | weak, +0.32 |
| Dense-over-sparse steady-state maintenance error (feeder slope) |  | Sets the level | +0.36; excess in dense places no program uses |
| Open-chromatin held floor |  | Sets the level | the level follows the open-tile error +0.42 |
| Delivery share (gentleness of restores) | counter by push | Sets part of the level | raw tracks the slope; self-referenced, no type above two coins, -0.86 vs A but largely by construction |
| Processive crew (recruitment saving) | cell simulator | Sets part of the level | viable in the simulator, no between-type support |
| Whole held record offset (Law Sphere, atlas side) | 237,850 units | Sets the level | one cell-wide offset; its coin span mixes the slope |
| 5hmC in neurons |  | Not assessable on these data | source unusable (11-19) |
| Unused islands (written in no type) | island reference v0, 947 off-array | Does not set the level at the atlas's depth | no link, -0.15 (-0.36 to +0.09); strays 0.48x the writer's rate |


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
