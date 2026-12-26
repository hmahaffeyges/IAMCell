[Contents](README.md) · [Previous](DC_08_3_the_qc_hand_off.md) · [Next](DC_10_5_the_conductor_and_methylation_entropy_read.md)

## 4. Stage 1, calibration: `stage_1_idat_calibration.py`

**What it is for.** Turning one array's raw intensities into one calibrated methylation value (beta) per site, from this array alone,
and removing every probe that reads at background. Without calibration the methylated peak sits near 0.85 instead of 0.95 and every
later number moves.

**Label: standard method.** Noob (normal-exponential out-of-band background correction with dye-bias correction), as implemented in the
methylprep package, run on one array at a time with its own control and out-of-band probes. No cohort and no reference enters.

**The formula.** For each probe, beta = M / (M + U + offset) after noob correction of the methylated (M) and unmethylated (U)
intensities. Detection: methylprep's poobah p-value, each probe against this array's own out-of-band background; a probe with p above
0.05 is removed before any stage reads a value ("no measurement at background").

**What it pins.** The commissioned numbers were made with methylprep 1.7.1 and three Illumina manifests, fixed by their SHA-256
(`METHYLPREP_VERSION`, `MANIFEST_SHA256`). Stage 1 refuses to run on another version or a changed manifest, before and after
methylprep fetches its files. Development work can override this with `IAM_ALLOW_UNPINNED_STAGE1=1`; the results are then not the
commissioned chain's.

**What else it returns.** The detection summary (probes measured, detected, removed); the control medians; and the array's own noise,
from its SNP (rs) probes. Those probes cluster at 0, 0.5 and 1 by genotype, so their spread around each cluster is pure measurement
noise: σ²(β) = a + b·β(1 − β), with a the mean variance of the two homozygous clusters and b = 4·(variance of the heterozygous
cluster − a). The sky uses this as the array's own noise term.

**How to break it.** Run with methylprep 1.7.2, or edit one byte of a cached manifest: Stage 1 must refuse. An EPIC v2 pair reaching
Stage 1 is refused as an array type it does not calibrate; a truncated file is quarantined as a corrupt IDAT.

### stage_1_idat_calibration.py::_check_pins
Refuses to run unless methylprep is version 1.7.1 and every cached manifest matches its pinned SHA-256 (or the development override is
set). Called before calibration and again after methylprep fetches any missing manifest.

### stage_1_idat_calibration.py::_ensure_methylprep
Imports methylprep, installing the pinned version into the running Python once if it is missing, and explains what to do when the
install or import fails.

### stage_1_idat_calibration.py::_detect_array_type
Reads the green IDAT with methylprep and maps its address count to methylprep's array type; also returns the barcode.

### stage_1_idat_calibration.py::calibrate_idat_to_beta
Copies the pair into a private temporary folder with a one-row sample sheet (so methylprep processes this array alone), runs noob with
poobah detection and the control and SNP probes exported, keeps the cg probes with poobah p ≤ 0.05, and returns the betas with the
record described above. The temporary folder is always deleted.

### stage_1_idat_calibration.py::calibrate_idat_to_beta.med
The median of one control type in one channel, from methylprep's exported control table.

### stage_1_idat_calibration.py::_stage_idat
Copies an IDAT into the staging folder under the name methylprep expects, unzipping it if it is gzipped.

[Contents](README.md) · [Previous](DC_08_3_the_qc_hand_off.md) · [Next](DC_10_5_the_conductor_and_methylation_entropy_read.md)
