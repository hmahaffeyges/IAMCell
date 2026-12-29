[Contents](../IAMCell_Instrument_Handbook.md#contents)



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
| [Depth readability: each reading against its measured depth floor](#row-s04) | Is this sample deep enough for each reading to resolve its distance from the law's derived point? | None |

<a id="row-i01"></a>
### Within-person change between two samples

**Basis:** DERIVED

**Read against.** DERIVED: the person's own earlier sample, with the person's sixth canceled

**Question.** How far has this person's methylation reading moved between an earlier sample and a later one, counted in the same bands both times?

**Purpose.** Measures how far one person's reading has moved between an earlier and a later sample, both counted in the same bands, so the person serves as their own reference and change over time is seen that a single-sample operating-range check cannot show.

**Equation.** `d = ln(later) - ln(earlier); |d| > WITHIN_PERSON_HALFWIDTH(sqrt(se1^2 + se2^2), W, 1)`

**What it does.** This is the person acting as their own reference: the same person's earlier cfDNA/methylation reading is subtracted from the later one instead of being set against a cohort reference range. It is the serial-sampling analog of subtracting a baseline frame to see what changed (field_ref: difference imaging), applied here to track departure in held-CpG fraction, stray methylation, or methylation entropy for one individual over time, which an operating-range check on a single sample cannot show.

**IAM's Law used.** WITHIN_PERSON_HALFWIDTH (the derived person share)

**Why it is built this way.** One sixth of the person-to-person variance (PERSON_SHARE = 1/6, derived: half a settled record times the pump's third) is an offset the person carries across all their cells; it appears in both samples and cancels. A within-person comparison therefore uses the remaining five sixths, narrower than two independent persons and wider than no person term. Using the law readings already on the gauge keeps both samples on one scale.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, I01](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-i01).

**What is new against the field.** Longitudinal within-person comparisons exist in the field, judged by changes in scores or by population reference ranges. New: the change is read on the law's gauge with a half-width in which the person's derived shared sixth cancels. No planted check yet covers a person's share of the width. Both samples are read against the law, not against each other's controls, so the change is a difference of two measurements.

**In power-system terms.** *trending against the unit's own baseline test* (same job). A unit's test results are trended against its own earlier results, a tighter comparison than the spread across the fleet. One person's later reading is compared with the same person's earlier reading in the same bands, so change over time shows that a single-sample check cannot.

**Other inputs.** the two prior readings for this person (each already banded/scored upstream), the counting-band definition, and the decoder run_sample.py (24 entries) with the --prior-pat option that pairs a sample with its earlier one for the same person

**In the chain.** [stage_within_person.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_within_person.py)

**What it produces.** [Each cell against the person's other cells](HB_6_everything_iamcell_reports.md#res-each-cell-within-person).

**Credit.** References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x.

**Beware.** Both samples must go through the same chain, laboratory and counting rules; a change smaller than the two counting bands combined is not a measured move, and low-depth cfDNA widens those bands. The two readings' covariance (same person, same reference, possibly the same run) is not propagated; the band uses the two standard errors as if independent.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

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

**How to change or replicate it.** The rule (|t| >= 2) and tare are in the series group-comparison stage (functions tare, welch, compare). Constants for this are computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. Re-run release_check_v4.py V10 after any change. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 IAMCell_Instrument/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Welch's t-test (1947) is standard for group comparison; nothing new is claimed for the method itself. In stage_groupa, A_rel = A / median(A_ref) normalizes each group's reading A by a reference group average, using a control-sample reference. No planted check yet covers removal of this normalization. As currently computed, the group shift is a comparison of each group's readings against reference arrays of the same series, not a direct difference of law readings. If the normalization is removed, each group's reading A is already on the law's gauge, so no control group sets its scale, and the group shift would be computed as the difference of these law readings A. This is not an identification test.

**In power-system terms.** *fleet comparison (two groups of units)* (same job). Two fleets of units are compared on their average per-unit performance. Two groups on the same series are compared with Welch's test on their relative readings, a group summary beside the per-person readings, never instead of them.

**Other inputs.** A and A_ref are per-person instrument readings (platform: sequencing); group membership, n1, n2, s1^2, s2^2 are properties of the two cohorts being compared; median(A_ref) is the normalizing reference drawn from the reference set. None of these come from the law module.

**Credit.** Welch, B. L. (1947), 'The generalization of Student's problem when several different population variances are involved' - unequal-variance t-test used here

**Beware.** As a comparison, its answer moves with the reference group chosen, unlike the per-person reading on the law's gauge; small groups give little power. When both groups are divided by the same reference median the normalization cancels in the Welch statistic; it matters only when the groups use different reference estimates, whose joint uncertainty then has to be carried.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-t08"></a>
### Blind analysis and pre-registration

**Basis:** STATISTICS

**Read against.** STATISTICS: Blind pre-registration is a statistical/procedural convention, not derived from IAM's Law module pieces.

**Question.** Was the pass line set before the data were seen?

**Purpose.** Ensures every test's pass line is written before the result is seen, including validation on never-seen samples, so verdicts on the chain's readings cannot be tuned to the data.

**What it does.** Every test's bar is written before the result; used in validation on never-seen samples.

**IAM's Law used.** none: a statistical or geometric method

**Why it is built this way.** A bar set after the result can be moved to fit it, consciously or not; writing it first makes a pass or a fail mean what it says. Never-seen samples guard against tuning the chain to the data that judge it. Bars at k = 2 tie every verdict to the measurement's own uncertainty (GUM). A replicating laboratory can then see that the bar did not move with the result.

**How it was tested.** Procedural, not code: the planted checks embody it (bars set in the code before running). No planted check yet covers an automated verification that each bar predates its result. This means no automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** Changes are made in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun. The planted checks' bars are in each check's docstring and body (wire_checks*.py). To change a bar, a new bar is written and dated before any new result is read; a bar is never moved after its result is seen, and conditions are never added after reading. The verdict is computed only by the agreed-bar code (k = 2, coverage at the stated rate), so a researcher replicating the work uses the same code with the same bar. New validation samples are chosen from data sets the chain has never read.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, T08](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-t08).

**What is new against the field.** Blind analysis (Klein and Roodman 2005) and pre-registration are established practice in physics and in clinical trials. Nothing new is claimed for the practice. The chain applies it to every validation test and every planted check: the bar is fixed before the result, and the verdict is computed only by the agreed-bar code at k = 2. A replicating laboratory can run the same code with the same bars.

**In cosmology.** *blind analysis: the result hidden until the pipeline is frozen (cosmology and particle physics)*.

**In power-system terms.** *settings fixed and approved before energization* (same job). Relay settings are calculated, reviewed and filed before the equipment is energized, not adjusted after an event. Every pass line is written before the result is seen, including validation on never-seen samples.

**Credit.** Klein J.R. & Roodman A. (2005) Annu. Rev. Nucl. Part. Sci. 55:141-163, doi 10.1146/annurev.nucl.55.090704.151521

**Beware.**  Blindness is a procedure: what counts is the record (sealed test files with their hashes, the order of unmasking, any amendments, every result). Recovery on synthetic samples is not the same as transfer to a new platform or donor population.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-t09"></a>
### End-to-end simulation (inject and recover)

**Basis:** STATISTICS

**Read against.** STATISTICS: Row's own basis is STATISTICS; it's an inject-and-recover check using counting/pass conventions, no law pieces listed.

**Question.** Does the whole chain read back a known planted change?

**Purpose.** Plants a known change in real or synthetic data and reads it back through the whole chain, checking that the instruments recover a known answer end to end.

**What it does.** A known change planted in real or synthetic data and read back through the whole chain.

**IAM's Law used.** none: a statistical or geometric method

**Why it is built this way.** A reading is believed only if the chain recovers a known answer through the same code that reads real samples. Synthetic data drawn from the law at known shares make the truth exact; planting a change of known size tests both recovery and false calls. Judging by the check's own counting uncertainty avoids arbitrary tolerances. Planting on the law itself means every check also confirms that the chain reads the law's own point as 1, its reference.

**How it was tested.** This row is the testing itself; its correctness rests on the checks being independent of the code they test (for example, wire_checks.py states q = eps independently of the chain). The identification checks had their bars defined in code before they ran, and all passed. Each check builds its synthetic data with a seeded generator, so a failure can be reproduced on any machine; the suite reruns after every wiring change.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, T09](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-t09).

**What is new against the field.** Injection-and-recovery tests are established in astronomy (for example Kepler transit recovery, Christiansen et al. 2013) and in silico mixtures are used for deconvolution. New in use: every law reading of the chain is checked by planting on the law itself. The difference from common practice is that the truth is the law itself: samples are drawn at the law's levels in known shares, so every check also tests that the chain reads the law's own point as 1.

**In cosmology.** *end-to-end simulations: a known sky injected, the whole pipeline run, the input recovered (Planck's full focal plane simulations)*.

**In power-system terms.** *end-to-end protection testing* (same job). A known fault is injected at the instrument transformers and the whole scheme, through communications, must trip correctly. A known change is planted in real or synthetic data and read back through the whole chain.

**In the chain.** [wire_checks_ident.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/wire_checks_ident.py)

**Credit.** An established practice with no single originator; credited to its standard reference in astronomy: Christiansen J.L., Clarke B.D., Burke C.J. et al. (2013) Measuring transit signal recovery in the Kepler pipeline. I. Individual events, ApJS 207:35, doi 10.1088/0067-0049/207/2/35 (simulated signals injected into the real data and recovered through the full pipeline). References: Kang et al., Genome Biology 18, 53 (2017), doi:10.1186/s13059-017-1191-5; Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. References: Benjamini et al., Journal of the Royal Statistical Society Series B: Statistical Methodology 57, 289-300 (1995), doi:10.1111/j.2517-6161.1995.tb02031.x; Benjamini et al., The Annals of Statistics 29, 1165-1188 (2001), doi:10.1214/aos/1013699998.

**Beware.** Synthetic data recover only what the simulation models; a recovery on a plant is a check of the chain, not of the biology of real samples.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-t10"></a>
### Cross-calibration of two methods (Bland-Altman)

**Basis:** STATISTICS

**Read against.** STATISTICS: Bland-Altman cross-method offset is a calibration/statistical convention, not a law-derived reference.

**Question.** Do two routes to one reading agree?

**Purpose.** Points two routes to one reading at the same samples (Bland-Altman) and treats a uniform offset between them as a calibration error of the method, not as anything about the cells.

**What it does.** Two methods pointed at the same samples; a uniform offset between them is a calibration error, not biology.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** It runs as a standalone tool on paired readings (python3 stage_cross_calibration.py PAIRS.csv), not inside the one button. The intended use: read the maintenance error rate by two routes on the same samples (the whole-sample route through the Information Sphere, and the sorted-cell route through the per-cell stage), and study their differences against their means (Bland-Altman): the mean difference (a uniform offset between routes), its limits of agreement (mean plus or minus twice the spread of differences), and any trend of the difference with level. A uniform offset is a calibration difference between routes, not biology. The comparison belongs to the maintenance family, not identification.

**Why it is built this way.** Correlation between two methods says nothing about agreement; Bland-Altman separates a constant offset, a level-dependent bias and random disagreement. On the law's gauge both routes should read 1 on reference samples, so any offset found is a calibration matter to be traced to its source, not absorbed into a correction. It is one of the few tools that can show a calibration problem between two law-based routes without a third instrument.

**How it was tested.** No planted check yet covers this step. A check would plant a known offset between routes and require it read back with its limits of agreement. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added to the chain's checks.

**How to change or replicate it.** Requires a series of samples read by both routes, a comparison function in the maintenance family, and a planted check. No planted check yet covers this comparison, so no reading of it appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it; the planted check is written with its bar before it is run, and the function enters the chain only after the check passes. The law's constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**What is new against the field.** Bland-Altman analysis (1986) is the standard method-comparison tool in clinical measurement. Nothing new is claimed for it. Its use here would be to check that the whole-sample and sorted-cell routes of the maintenance reading agree on the law's gauge; any offset would be traced to its source and reported, not absorbed into a correction factor.

**In power-system terms.** *main meter against check meter (a uniform offset is a meter error)* (same job). Two meters on the same circuit are compared; a steady offset between them is a calibration error, not a change in the circuit. Two routes to one reading on the same samples are compared, and a uniform offset is treated as a calibration error of the method.

**Credit.** Two methods read on the same objects and their differences studied: Bland J.M. & Altman D.G. (1986) Statistical methods for assessing agreement between two methods of clinical measurement, Lancet 327(8476):307-310 (the standard method-comparison reference); in cosmology the same move is the cross-calibration of two distance ladders. References: Martin Bland et al., The Lancet 327, 307-310 (1986), doi:10.1016/S0140-6736(86)90837-8.

**Beware.** The whole-sample route reads about 6-8% below the sorted-cell route on never-used libraries, a uniform method offset. The offset comes from the mix weights used on a sorted library and disappears when the library's own type is used, but a library-level scatter of about +-0.18 remains, and only 2 of 12 libraries met the written prediction. Limits of agreement and proportional bias are not given; a per-unit ratio needs a nonzero reference of the same dimension, and jackknife blocks must match the unit being compared.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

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

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, T17](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-t17).

**What is new against the field.** Weighted non-negative least squares for cell mixtures and bootstrap intervals are established; nothing new is claimed for them. What the chain adds is that the profiles are redrawn from the atlas's person spread in every refit, so each share's interval carries the difference between this person's cells and the atlas average, and every share of one sample is stated with its interval.

**In power-system terms.** *calibration uncertainty statement (expanded uncertainty, k = 2)* (same equation). Metering laboratories state each calibration with its expanded uncertainty under the GUM, at coverage factor 2. Every verdict here uses the same GUM rule, each result judged against its bar within its stated uncertainty.

**Credit.** Joint Committee for Guides in Metrology (2008) JCGM 100:2008, Evaluation of measurement data: Guide to the expression of uncertainty in measurement (GUM 1995 with minor corrections), BIPM

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-t18"></a>
### Jackknife errors

**Basis:** STATISTICS

**Read against.** STATISTICS: Leave-one-block-out resampling, a counting/noise convention, basis explicitly STATISTICS.

**Question.** How uncertain is a reading, from the data themselves?

**Purpose.** Gives each reading its uncertainty from the data themselves by leave-one-block-out resampling, without assuming a distribution.

**What it does.** Leave-one-block-out resampling gives each reading its uncertainty without assuming a distribution.

**IAM's Law used.** none: a statistical or geometric method

**Why it is built this way.** Leaving out contiguous blocks, not single units, keeps correlation between neighboring units inside each left-out piece, so the spread of the refitted shares carries it, along with any mismatch between the person and the reference. The jackknife needs no model of the errors, which makes it a useful cross-check on the bootstrap interval, whose profile redraws assume the atlas's spread is right.

**How it was tested.** The method is the delete-a-group jackknife (Quenouille 1956; Tukey 1958; the block form for dependent data, Kunsch 1989). No planted check yet covers the jackknife itself; the reported interval is checked by the planted Deconvolver test (coverage of planted shares over 40 mixtures; a 5% share seen in 20 mixtures). Every check named here runs with a fixed seed, so a failure can be reproduced on any machine.

**How to change or replicate it.** NB (50) and jackknife are computed in stage_deconv_tools.py; the signed-off interval is produced in stage_deconv_v21.deconvolve (BOOT). Changing the block count, or making the jackknife part of the reported interval, requires updating the law's constants in stage_law_constants.py, computed from the law's measured inputs. Changes are made there, and the chain's planted checks and release checks are rerun, with the bundle key and this row updated together so that readings from old and new bundles can be distinguished.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, T18](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-t18).

**What is new against the field.** Nothing new is claimed for the jackknife. Its use here is as an error-model-free cross-check on each share's interval in one sample, so that a cell's presence can be stated with an uncertainty that does not rest on one assumption. The search covered methylation place-calling, clustering and single-sample methods (); the claim concerns how the reading is constructed, not any result on data, which rests on the tests above.

**In cosmology.** *jackknife errors from leaving out patches of the data*.

**In power-system terms.** *none* (none). No grid counterpart: the grid takes a meter's uncertainty from its accuracy class, not from leave-one-block-out resampling of the data.

**Credit.** Quenouille M.H. (1949) Approximate tests of correlation in time-series, J. R. Stat. Soc. B 11:68-84, doi 10.1111/j.2517-6161.1949.tb00023.x; Tukey J.W. (1958) Bias and confidence in not-quite large samples (abstract), Ann. Math. Stat. 29:614

**Beware.** With few blocks (few markers or low-depth cfDNA) the jackknife error is itself uncertain; blocks must be large enough to carry the correlation between neighboring CpGs.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-t23"></a>
### Per-unit readings (per-unit system)

**Basis:** DERIVED

**Read against.** DERIVED: per-unit values on the law's base (floor, 1, ceiling)

**Question.** How far is a reading from its reference, in units of the reference?

**Purpose.** Expresses every sequencing score as the reading divided by the law's derived reference, so 1 is the reference point and each score states directly how far left or right of it the cell sits.

**What it does.** Every score is the reading divided by the law's reference (1 = the reference point), as power engineers express quantities as fractions of a base.

**IAM's Law used.** the base is the law's derived reference

**How it works.** Every sequencing score is written as the reading divided by the law's own reference for that reading, so 1 is the reference point. The chain does this inside each score rather than in one place: the held reading is A_CONTROL_FREE(rate, eps) = rate / (ATLAS_TERM_LAW x eps), with eps the law's steady-state maintenance error at the CpG's looseness and the cell's loose share; the per-cell held score is the fitted per-call loss over the law's per-call loss; the unmethylated-side score is the cell's stray rate, less the sample's meter, over the law's stray level 1/(1 + D). On the gauge, the floor 1/(1 + e^M) is far to the left, 1 is the law's reference point, and readings to the right mean less fidelity toward the full surface where every identity site is equal odds. Shares are already fractions of the sample.

**Why it is built this way.** Dividing by the law's own reference makes every score dimensionless and comparable across readings, cells and laboratories, and gives it a fixed zero and scale from physics: 1 means the cell writes as the law predicts, a value right of 1 means less fidelity, and how far right is read against the ceiling. Without a common base, scores in different units (error rates, ln D, per-million counts) could not be placed on one gauge. Power engineers use the same device: quantities as fractions of a defined base make equipment of different ratings comparable.

**How it was tested.** The per-unit form is checked wherever a score is checked at the law: W_EXACT (molecules drawn whole on the law read 1 on the Information Sphere and on the control-free reading), W6 (the maintenance block and the unmethylated side read 1, and 1.3 times the law's error reads its known answer), W2 (per-cell held and unmethylated scores read 1), W_ATLAS_LAYERS (the constitutive background reads 1 and 1.3). No planted check yet covers every score in the bundle carrying its base and reading 1 on one planted sample.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, T23](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-t23).

**What is new against the field.** The per-unit system is the standard of power-system analysis (Grainger and Stevenson, Power System Analysis, 1994, section on per-unit quantities), credited. Normalizing methylation readings to a control mean is common; this row's difference is the base: the law's derived reference, not a control sample, so every score has a fixed zero and a fixed scale. The device itself is borrowed; the derived base is what makes it a measurement rather than a comparison.

**In power-system terms.** *per-unit system* (same equation). Every quantity is divided by its base, so a 230 kV bus and a 13.8 kV feeder both read 1.00 pu at nominal. Every score is the reading divided by the law's own reference for that reading, so 1 is the reference point and the score says how far left or right of it the cell sits.

**Credit.** The per-unit system of power-system analysis: quantities expressed as fractions of a defined base; standard textbook treatment, e.g. Grainger J.J. & Stevenson W.D. Jr., Power System Analysis (McGraw-Hill, 1994), section 1.10 Per-unit quantities

**Beware.** A score is only as good as the reference it is divided by; a reading beyond the operating range is an exceedance to re-check.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-h10"></a>
### Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)

**Basis:** derived values at a measured input's band

**Question.** How far do the floor, the reference point and the ceiling move across the measured range of the ATP free energy?

**Equation.** `every law value evaluated at DG_ATP = 53.5 and 61.7 kJ/mol (DG_ATP_BAND); e.g. the reference steady-state maintenance error 0.045 to 0.039`

**What it does.** The free energy of one ATP is a measured input with a published range. Evaluating every derived value at both ends of that range gives the gauge's own uncertainty from its one measured physical input, stated beside every reading as metrology requires (GUM, Type B).

**Why it is built this way.** The gauge has one measured physical input, the free energy of the ATP, which is set by the cell's own ATP, ADP and phosphate concentrations and is published as a range. Every fixed point (the floor, the reference point, the ceiling's position in balance units) scales with it. Evaluating the whole law at both ends of the range states how much of a reading's distance from 1 could come from that input alone, which is the Type B uncertainty metrology asks for beside every reading. Using the same law() function guarantees the band is computed by the same equations as the central values.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, H10](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-h10).

**What is new against the field.** Type B evaluation of uncertainty from the stated range of an input is specified in JCGM 100:2008 (the GUM). Methylation readings are reported without a physical gauge, so there is no such input to propagate. This item concerns the uncertainty of the gauge itself, from its one measured physical input, printed with every run by IAMCell_equations.py. The bundle carries the band at iamrcell.gauge.atp_band, and the report prints it. No prior use of a physical-input band as the gauge uncertainty of methylation readings is known.

**In power-system terms.** *ratings evaluated at both ends of the ambient range* (same job). Ratings are computed at the extremes of the ambient assumptions, so the operator knows how far they move with the one input that is not fixed. Every law value is evaluated at both ends of the measured ATP free-energy band, giving the gauge's own uncertainty from its one measured physical input.

**Other inputs.** DG_ATP, DG_ATP_BAND, T_CELL (law module)

**In the chain.** `IAMCell_equations.py`

**What it produces.** [The readings gathered for the report](HB_6_everything_iamcell_reports.md#res-iamrcell); [Readings by family](HB_6_everything_iamcell_reports.md#res-iamrcell-families); [Readings gathered](HB_6_everything_iamcell_reports.md#res-iamrcell-gathered); [The gauge's marks for this run](HB_6_everything_iamcell_reports.md#res-iamrcell-gauge); [Readings not gathered](HB_6_everything_iamcell_reports.md#res-iamrcell-not-gathered); [Operating range](HB_6_everything_iamcell_reports.md#res-maintenance-operating-range).

**Credit.** JCGM 100:2008 (GUM), Type B evaluation

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-s02"></a>
### Report safeguards: claim scan, scope, red flags

**Basis:** rule

**Question.** Does every report claim only what its readings support?

**Equation.** `every rendered claim is scanned against the allowed wording; readings without a passing planted check are labeled as such; scope is stated; red flags are listed`

**What it does.** Was in the earlier report (report_v3: claim scan, red flags, scope); the current report builder lacks it. Rebuilt with the report.

**Why it is built this way.** A report must not claim what its readings do not support: a reading of distance from the law is a measurement, not a diagnosis, and readings without a passing planted check must be labeled. Scanning the rendered prose (not the template) catches wording introduced anywhere in the build. Building red flags from the bundle alone keeps them reproducible from the stored record. A red flag that can be rebuilt from the stored bundle can be audited by a third party.

**How it was tested.** Release checks V11 (release_check_v4.py: every stop of the one command explained and shown in the report) and E10 (incomplete blocks are labeled) apply. The claim scan itself raises an error in report_v4 when it matches. No planted claim is yet included in the rebuilt report. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output is confirmed only by the upstream checks named here until a planted check with a known answer is written and added.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, S02](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-s02).

**What is new against the field.** Report validation and wording controls are standard in clinical reporting. Nothing new is claimed for the method. Its purpose here is specific: a law-based reading is a measurement of distance from the law, and the report must not turn it into a diagnosis or a population claim. The scan enforces that on every rendered page; the scope statement and red flags still owe their rebuild in the current report.

**In power-system terms.** *per-unit system with tiered facility ratings; No grid counterpart named for the scope statement. The Report it belongs to corresponds to the per-unit system with tiered facility ratings.* (same equation; no counterpart). same mathematics, different quantities: every score divided by its cell type's reference base, exactly as the per-unit system divides each quantity by its base; tiered reference ratings in the structure NERC FAC-008 and FAC-011 require for facility ratings and operating limits.

**Other inputs.** the bundle; the allowed-wording list

**In the chain.** [report_v3.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/interface/report_v3.py)

**What it produces.** [Report safeguards](HB_6_everything_iamcell_reports.md#res-report-safeguards); [Claim scan](HB_6_everything_iamcell_reports.md#res-report-safeguards-claim-scan); [Red flags](HB_6_everything_iamcell_reports.md#res-report-safeguards-red-flags).

**Credit.** IAM (this work).

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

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

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, S03](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-s03).

**What is new against the field.** A report whose every reading on the law carries a scale set by physics (floor, 1, full surface) and an operating range from the sample's own counts and one measured width, rather than a comparison with control samples.

**In cosmology.** *The Planck Legacy Archive's product pages and the Explanatory Supplement's per-product description: each delivered map and number listed with its units, its uncertainty and the pipeline step that produced it.*.

**Why cosmologists invented it.** Planck released dozens of maps and hundreds of numbers; without a product list tied to the pipeline, users could not tell which number came from where, or how far to trust it.

**How IAMCell adapts it.** Each IAMCell result is a product: named, linked to the instrument that makes it and to its equation, and delivered with its uncertainty and, on the law's scale, its gauge.

**In power-system terms.** *The control-room summary display* (same equation; no counterpart). Every meter in the station on one board, each with its operating limits marked, so an operator sees at once what is inside its limits and what has exceeded them.

**Other inputs.** the bundle; the allowed-wording list

**In the chain.** [report_v3.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/interface/report_v3.py)

**Credit.** IAM (this work). Uncertainty bands follow the Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008).

**Beware.** The report shows what the bundle holds; a result the chain does not write on a route is shown as not assessed with its reason, and the showcase runs are the test that every result is written on at least one route.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-s04"></a>
### Depth readability: each reading against its measured depth floor

**Basis:** None

**Question.** Is this sample deep enough for each reading to resolve its distance from the law's derived point?

**Equation.** `depth = calls / 28,217,448 (calls per hg19 CpG); a reading is readable when depth >= its floor; a cell is NOT ASSESSABLE when its molecules n < 30`  
*Symbols:* {'calls': "the sample's own measured calls", 'floor': "the reading's depth floor on the readability table", 'n': "molecules read at the cell's own runs"}

**What it does.** Each reading's floor is the lowest depth at which it stayed inside its normal operating range on four sorted libraries of normal blood cells cut to cfDNA length and thinned to 10, 5, 2, 1 and 0.5 calls per CpG; clock sites use the counting rule (their binomial counting uncertainty must stay below a quarter of the middle of their range), and the mixture check's call holds at every depth. Below its floor a reading is marked 'not readable at this depth': its value stays in the bundle, the report does not print it as a result. The sample's depth is measured from its own molecules; the specimen's label plays no part.

**IAM's Law used.** none directly: it says where each reading of the law can be read

**How it works.** stage_depth_readability.read in the one button before the report: each reading on the table that the bundle carries, its floor, readable yes/no; cells under 30 molecules listed NOT ASSESSABLE.

**Why it is built this way.** A reading printed below its floor reports counting noise as a result; a fixed table from a measured ladder is the simplest honest rule.

**How it was tested.** On the 24 stored depth-ladder bundles the marks agree with the depths where all four libraries stayed in range (clock sites, mixture check, Methylation entropy reading whole and regions domains by their recorded rules); on the current known answers no value changes and every mark is listed.

**How to change or replicate it.** change a floor in the readability table (depth_floors.json) with its new measured depth ladder

**What is new against the field.** Every reading carries its measured depth floor, judged on the sample's own depth.

**In power-system terms.** *relay pickup setting* (same job). A relay acts only above its measured pickup; below it the reading is shown as below pickup, not as a fault.

**Other inputs.** the sample's intake count of calls; the readability table (depth_floors.json)

**Credit.** IAM (this work). Detection limits by dilution series (thinning ladder), as in limit-of-detection practice.

**Beware.** Floors measured on four sorted blood libraries thinned in silico, not on plasma or other cell types; a reading's floor may differ on other cells.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="testing_on_the_law"></a>

## 5.2 Testing a reading against the law: synthetic samples and the arithmetic on paper

Every reading on IAM's Law is a ratio: what the sample shows over what the law expects for the same cell type, at the same CpGs. A reading can sit away from 1 for two different reasons: the cell is away from the law, or the reading counts something the law does not describe. The second must be ruled out before the first is claimed, and it can be ruled out without any real sample.

**Test 1: the re-draw (does the code do its own arithmetic?).** Take the sample's own molecules and redraw every call that the reading selects at exactly the value the reading's expectation uses, then read the result. It must read 1 within its counting interval. A pass shows the counting and the expectation agree; it cannot show that the reading selects the right sites, because the re-draw inherits the reading's own assumption about which sites follow which part of the law.

**Test 2: the law copy (does the reading select the right sites?).** Take the sample's own molecules (the same positions, lengths and copy counts) and redraw every call at the law's own level for that CpG in that cell type, from the atlas's law layer: a held CpG at the law's steady-state maintenance error, an unmethylated CpG at the writer's stray level 1/(1 + D), a loose CpG at one half. Each molecule first draws its cell of origin from the sample's shares. The copy obeys the law at every CpG by construction and keeps the real mix of held, unmethylated and loose sites. Any reading of it that is not 1 within its counting interval is reading something other than the law. The generator is the chain's own `tools/plant_law_copy.py`, written independently of the readings it tests.

**The arithmetic on paper (why selection matters so much).** A held-error reading compares losses at held CpGs with the law's steady-state maintenance error ε, a few percent. Suppose a share f of the calls it counts are at CpGs the cell does not hold, which lose at a rate r instead of ε. The reading then sits near

$$A \approx 1 + f\,(r/\varepsilon - 1).$$

With ε near 0.03 and a non-held CpG near one half, r/ε is about 16, so f = 1.3 % of misplaced calls lifts the reading by about 20 %. A held-error reading is therefore only as good as its list of maintained methylated sites, and the law copy is how that list is tested.

**The order of tests for any new reading on the law.** (1) the re-draw reads 1; (2) the law copy reads 1; (3) the known-answer samples read inside their operating range; only then (4) a real sample's distance from 1 is reported as the cell's.


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="tested"></a>
## 5.3 What sets each cell type's own level: every input tested

Each input tested as a source of each cell type's own maintenance level, with the result and the evidence (34 inputs). An input that does not set the level is a result too.

| Input | Value or range tested | Result | Evidence |
|---|---|---|---|
| ATP free energy (dG_ATP) | 53.5-61.7 kJ/mol | Does not set the level | not met alone; could carry up to ~40 % |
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
| Delivery share (gentleness of restores) | counter by push | Sets part of the level | raw tracks the slope; self-referenced, no type above two ATP equivalents, -0.86 vs A but largely by construction |
| Processive crew (recruitment saving) | cell simulator | Sets part of the level | viable in the simulator, no between-type support |
| Whole held record offset (Information Sphere, atlas side) | 237,850 units | Sets the level | one cell-wide offset; its ATP span mixes the slope |
| 5hmC in neurons |  | Not assessable on these data | source unusable (11-19) |
| Unused islands (written in no type) | island reference v0, 947 off-array | Does not set the level at the atlas's depth | no link, -0.15 (-0.36 to +0.09); strays 0.48x the writer's rate |


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)
