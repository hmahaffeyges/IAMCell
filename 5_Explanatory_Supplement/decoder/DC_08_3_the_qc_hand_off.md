[Contents](README.md) · [Previous](DC_07_2_stage_0_intake.md) · [Next](DC_09_4_stage_1_calibration.md)

## 3. The QC hand-off: `stage_0_1_qc_handoff.py`

**What it is for.** Stage 0's gates 0.4 to 0.8 need intensities, and intensities come from decoding the IDAT files. This module decodes
the pair just far enough to give those gates real numbers from the array itself, using the same decoder Stage 1 uses (methylprep) and
the control addresses of the array's own manifest. Nothing from any other sample enters.

**Label: standard method** (Illumina's control probes, read by design type the way the minfi package reads them).

**What it returns.**

- **Control summary.** Bisulfite conversion: for each matched BS Conversion I pair (C1 with U1, C2 with U2, ...), the converted signal
  over converted plus unconverted, C/(C+U), and the median over the pairs. Each pair is read in its own channel, the one where the pair's
  total C + U is brighter: on EPIC v1, pairs 1 and 2 are green probes and 3 to 5 red. Every pair was read in green, which
  put three of five at background on both probes and gave every healthy array about 0.7 (on 61 healthy arrays, mostly GSE318173: median
  0.738 as written, 0.970 read correctly, range 0.927 to 0.978; `doors/data/PROC_STAGE0_04/bs_channel_explore.py`). Read correctly, other
  laboratories differ: GSE315366 0.899 to 0.941, GSE184269 0.576 to 0.975 (`doors/data/GROUPA_COMMISSIONING/diag_ctrl.py`). The sum C + U is used to find the channel because
  it stays bright whether conversion worked (C bright) or failed (U bright). Each pair's channel and contrast are recorded. Hybridization:
  the medians of the high-, medium- and low-concentration controls (green). Extension: the median of the C and G controls (green) and of the A and T controls (red).
- **Negative-control background.** The negative controls summed over both channels, summarized robustly as the median and 1.4826 times
  the median absolute deviation (MAD). The mean and standard deviation are returned beside them. The robust form was adopted after a few EPIC negative controls carrying real signal (one at 29,110 against a median of 134) pushed the standard
  deviation to 1,676 and failed half the probes of a good array; on a clean 450K array the two estimates agree.
- **Per-probe total intensity.** A type II probe is read at its one address in both channels; a type I probe at its two addresses in
  its own color only (the other color would add only background).
- **Bead counts**, per probe the smaller of the two channels' counts (and of the two addresses for type I).
- **Sex intensities**: log2 of the median total intensity of the X probes and of the Y probes.

**How to break it.** A truncated or corrupt IDAT makes the decoder fail; `run_sample.py` then quarantines the array as a corrupt IDAT.
A missing manifest on the machine is an environment failure (exit code 3), never a judgment of the array.

### stage_0_intake.py::specimen_route
The route a specimen's words choose. In order: a commissioned specimen returns its own route from ACCEPTED_SPECIMENS ('whole blood', 'buffy coat', 'isolated neutrophils', 'constructed DNA mixture'); is_plasma gives 'cell-free DNA'; is_isolated or an atlas cell name gives 'named cell'; everything else gives 'cellular mixture'. Recorded in the bundle. Known answer : 35 specimen words, each to its expected route, none refused.

### stage_0_1_qc_handoff.py::_manifest
Loads the array type's manifest from methylprep once and keeps it for the rest of the run.

### stage_0_1_qc_handoff.py::_channel_means
Reads one IDAT file (gzipped or plain) with methylprep and returns the mean intensity at every address and, when asked, the bead count.

### stage_0_1_qc_handoff.py::_median
The median intensity over a list of control addresses, ignoring addresses the file lacks; nothing if none are present.

### stage_0_1_qc_handoff.py::decode_qc_inputs
Builds everything Stage 0's gates read, as listed above, from the two files and the manifest. Returns the probe identifiers in the same
order as the intensities and bead counts, so Stage 1's call rate can line them up later.

### stage_0_1_qc_handoff.py::decode_qc_inputs.ctl_addr
The manifest addresses of one control type, optionally narrowed to extended types containing (or not containing) a word.

### stage_0_1_qc_handoff.py::decode_qc_inputs._at
The intensity at each probe's address, with a gap where the probe has no such address.

### stage_0_1_qc_handoff.py::decode_qc_inputs.sex_median
log2 of the median total intensity over the X (or Y) probes the array measured, and how many probes that was.

[Contents](README.md) · [Previous](DC_07_2_stage_0_intake.md) · [Next](DC_09_4_stage_1_calibration.md)
