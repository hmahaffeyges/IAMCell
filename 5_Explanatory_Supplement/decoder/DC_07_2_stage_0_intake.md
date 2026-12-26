[Contents](README.md) · [Previous](DC_06_1_the_one_command.md) · [Next](DC_08_3_the_qc_hand_off.md)

## 2. Stage 0, intake: `stage_0_intake.py`

**What it is for.** Deciding whether this pair of files is a usable array from the specimen it claims to be, before anything is
calibrated or read. A quarantine here means nothing about the biology was looked at.

**Label: standard method.** These are the array maker's and the field's quality checks (control probes, detection against background,
bead counts, call rate, a sex check from the X and Y signals), applied to one array on its own. None of the limits comes from IAM's
physics. Every limit lives in a named constant or in `Runtime Matrices/Intake/intake_thresholds_v1.json`, never as a bare number
in a gate.

**The specimen check (before Stage 0).** `specimen_refusal` accepts whole blood (and the words blood, peripheral blood, venous blood),
isolated, sorted or purified neutrophils, buffy coat (read on the whole-blood path, labeled as its own specimen, preliminary), the
constructed DNA mixtures used as test material, isolated, sorted or purified cells of any the array atlas v2.1 type (`atlas_cell_of`; read by
Methylation entropy reading against the atlas, flagged where not commissioned), plasma (`is_plasma`) and tissue (`is_tissue`). PBMC, bone marrow, cell lines,
an unstated specimen and anything else are refused with the reason, and nothing is read.

**The steps, in the order the run calls them.**

| Step | What it measures | Outcome | Limit and source |
|---|---|---|---|
| 0.1 arrival | the manifest's required fields (Sentrix ID, array type, identifier, intake date, specimen); both channels present; each IDAT at least 1 MB; the array type in the IDAT header against the declared one | quarantine on a missing field, a missing channel, a truncated file, or a 450K/EPIC family swap; a note on an EPIC v1/v2 subtype difference; a soft warning on the same Sentrix ID taken in within 24 h | fixed rules (SOP 11): `MIN_PLAUSIBLE_IDAT_BYTES` 1,000,000; header address count below 800,000 is 450K, below 1,080,000 EPIC v1, above EPIC v2 |
| 0.2 manifest | builds the immutable per-sample record; the identifier must already be a hash | quarantine on a cleartext identifier (spaces, an @, under 16 characters) or a missing core field | fixed rules (SOP 12) |
| 0.3 integrity | SHA-256 of both files against earlier intakes of the same Sentrix ID in this intake log | identical bytes again: re-transmission, the run stops; same Sentrix ID with different bytes: a re-run of a fresh array, read | fixed rule (SOP 13) |
| 0.4 control probes | bisulfite conversion (C/(C+U) per matched BS Conversion I pair, each pair in its own channel, median over pairs), hybridization (the spread between the high and low concentration controls, with medium between them, green) and extension (green C and G against red A and T) controls, from the array's own control addresses | a failed hybridization or extension stops the array; a high/low swap with the spread intact is recorded, not a stop; a bisulfite conversion below the line stops the array | from `intake_thresholds_v2.json`, set on 337 healthy whole-blood arrays of three laboratories (GSE318173, GSE315366, GSE184269): bisulfite at least **0.80** (the 2.5th percentile with each laboratory counted equally; healthy medians 0.93 to 0.97 by laboratory; stops 1 of the 337, GSM5583015 at 0.576, low on every pair in its own channel); hybridization spread at least 2.0 (healthy 2.69 and above) and extension balance 0.2 to 5.0 (healthy 0.45 to 1.22), stopping none of the 337 |
| 0.5 detection | per probe, p = 1 − Φ((I − μ_bg)/σ_bg) against this array's negative-control background; the share of probes with p ≤ 0.01 | above 0.99 passes; 0.93 to 0.99 is read with a penalty flag; below 0.93 stops | `intake_thresholds_v1.json` detection |
| 0.6 bead counts | the share of probes resting on at least 3 beads | below 0.995 a penalty flag; never stops | `BEAD_COUNT_MIN` 3; `intake_thresholds_v1.json` bead |
| 0.7 call rate | the share of probes passing both detection and bead count | 0.98 or more passes; 0.93 to 0.98 penalty; below 0.93 stops | `intake_thresholds_v1.json` call_rate; the 0.93 line was set from 48 arrays, 12 from each of four commissioning laboratories |
| 0.7b coverage | the platform tag; on a 450K array, the share of the commissioned neutrophil identity sites measured | on 450K, below 0.80 the gate fails and stays in the record; when it is the only failure, `run_sample.py` advances the array flagged (`ADVANCE_FLAGGED_450K`): the commissioned Methylation entropy reading and Clustering reading refuse 450K themselves and the atlas readers read it, each with its own coverage; on EPIC, `NA_EPIC` (passes) | `HM450_COVERAGE_MIN` 0.80 |
| 0.8 sex | median log2 intensity of the Y probes minus the X probes | Y − X below −2 is female, otherwise male; a mismatch with a declared sex stops the array; with no declared sex the array's sex is recorded | `SEX_GETSEX_CUTOFF` −2.0, the rule of the minfi package's getSex (SOP 18) |
| 0.9 decision gate | every step's outcome | any hard failure: QUARANTINE; any penalty: PROCEED_WITH_PENALTY; else PROCEED | a detection or call rate that could not be measured is a hard failure, never a pass (added after a low-signal laboratory had walked through for a week) |

**Every stop explains itself.** `explain_stage0` attaches, for every check that stopped, penalized or deferred the array: what was
measured on this array, the limit, where the limit comes from and whether it is provisional, what it means and what to do.
`run_sample.py` prints these on a quarantine. Release check V9 builds each kind of stop and fails if any one is not explained.

**Built from what, tested on what.** The detection and call-rate lines were measured on 48 arrays, 12 from each of the four
laboratories of Methylation entropy reading's commissioning panel (`intake_thresholds_v1.json`, `_meta`): Uppsala 0.985, Karolinska 0.975, UCLA 0.953,
Munich 0.878. The detected fraction, not the signal-to-background ratio, separated the low-signal laboratory. The control-probe limits
are provisional: they have not been set from healthy arrays. Until then a provisional limit is printed
with the word PROVISIONAL wherever it is used.

**How to break it.** Hand it a single channel, a 900 KB IDAT, a 450K pair declared as EPIC, the same pair twice under one Sentrix ID,
a declared sex that disagrees with the array, or a low-signal array: each must quarantine with its reason printed in five parts. The
file's own self-test (`python3 stage_0_intake.py`) runs every gate on constructed inputs.

### stage_0_intake.py::_intake_thresholds
Loads `intake_thresholds_v2.json` (v1 kept as the record, its detection, bead and call-rate lines unchanged in v2) from the chain's `Runtime Matrices/Intake` folder (never from a RETIRED folder) when the module is
imported. Stage 0 refuses to start without it, so no gate can run on a number typed into the code.

### stage_0_intake.py::normalise_specimen
Lowercases the specimen text, turns underscores into spaces and collapses repeated spaces, so `Whole_Blood` and `whole blood` are the
same specimen.

### stage_0_intake.py::atlas_cells
The 79 cell names of the array atlas v2.1 (its best-value columns), read once.

### stage_0_intake.py::atlas_cell_of
An isolated, sorted or purified cell of any the array atlas v2.1 type other than neutrophils (case-insensitive): its atlas name, else nothing. Such a
specimen is accepted at intake and takes the single-cell route (development, not commissioned); the commissioned Methylation entropy reading is not applied. The name it returns is the specimen's claim only: it chooses the route and is checked by `label_check`; it never sets the cell a
reading uses (rule 23b-h).

### stage_0_intake.py::is_isolated
Route 3 of three: one named cell type. True when the word starts with an atlas cell name (ATLAS_CELL_WORDS) or is 'isolated/sorted/purified cells'; and, for a cell named without those words: after excluding cell-free DNA, cell lines, culture, PBMC, mononuclear, tissue, tumor, marrow, blood and buffy coat, True when the word matches `\b(cells?|cytes?|phages?|phils?|blasts?|cd[0-9]+|t cells?|b cells?|nk|neurons?|epithelium|endothelium|fibroblasts?|adipocytes?|monocytes?|macrophages?|granulocytes?|erythro\w*|megakaryocytes?|hepatocytes?|cardiomyocytes?|oligodendrocytes?|muscle)\b`. The label picks the route, never the cell: the IAM-Deconvolver decides which cells the sample holds and label_check records any disagreement; each found cell is read against its own atlas reference. Isolated neutrophils keep the commissioned neutrophil route.

### stage_0_intake.py::cells_found
The cells the IAM-Deconvolver found in the sample, largest share first, each at or above 1 % (`CELL_FLOOR`, the presence gate).

### stage_0_intake.py::chain_cell
The cell the Deconvolver found most of, or nothing when it did not run. The only source of a single-cell reading's cell when the operator set
none.

### stage_0_intake.py::lineage_group
The group a cell is pooled into before the mixture test: a blood cell by its lineage (`LINEAGE`: T cells, B cells, monocytes with the
macrophages), any other atlas cell by its tissue family (`FAMILY`: epithelial, endothelial, neural, stromal, from the atlas's own family
of each type), and anything else as its own group. Used by `mixture_check` (overhaul step E2c).

Every the sequencing atlas v3 cell is in a group. Blood by lineage, siblings that share a progenitor pooled: erythrocyte progenitors with
megakaryocytes; granulocytes and NK cells each their own lineage; liver macrophages with the monocytes and macrophages; cerebellar neurons with
the neural cells. Other cells by the tissue each column comes from: epithelial adds epidermal keratinocytes, esophagus, gallbladder, larynx,
ovary and pharynx epithelium and the gastric antrum and small intestine endocrine cells; endothelial adds liver endothelium; stromal adds dermal
fibroblasts, lung bronchus and prostate smooth muscle, lung pleura and osteoblasts.

### stage_0_intake.py::mixture_check
The cord blood B cell column of the sequencing atlas is in the B cell lineage group (LINEAGE), so a sorted cord blood CD19+ sample read as cord blood and adult B cells is one cell type for Maintenance reading.
One cell type or a mixture? The cells found are pooled into lineage groups (`LINEAGE`: the T-cell subsets, the B cells, monocytes with the
macrophages, neurons with oligodendrocytes, and the sibling kidney, stomach, islet, breast and tonsil types; any other cell is its own group),
and the sample is a mixture when a second group holds more than 0.12 (`MIX_FLOOR`). The floor is measured: in 154 sorted atlas libraries the
largest second share was 0.112, always a sibling type. A planted 100-million-molecule blood mixture is recovered within 0.02 per group.
Written to the bundle as `mixture_check`.
Since overhaul step E2c, blood cells keep these lineage groups (a blood mixture must stay a mixture) and every other atlas cell is pooled by
tissue family (`FAMILY`: epithelial, endothelial, neural, stromal; `lineage_group`). Reason: read outside the reference, 19 of 49 sorted
atlas libraries never used before were refused although the Deconvolver's first group was the true type; the second group was a sibling of
the same tissue family. With family pooling all 154 atlas inputs stay single, the planted blood mixture stays a mixture, and 12 of the 19 are
read; the other 7 carry a second family above 0.12 and stay refused. `MIX_FLOOR` is unchanged.

A sample is a mixture when the second group holds more than the limit (0.12, the sorted maximum 0.112 on the earlier atlas; re-measured on the
atlas v3 sorted libraries by the job owed_mixture_limit.py before it changes). Planted check W_OWED_B26: 74/74 cells grouped; sibling pairs read
single-lineage, a T-cell and hepatocyte mixture reads mixed.

After the Deconvolver, the mixture check pools sibling cells and reads a mixture when the second group exceeds 0.12. Every atlas v3 cell is grouped.

### stage_0_intake.py::label_check
The specimen's claimed cell against what the Deconvolver found: the claimed cell, its measured share, the cells found, the chain's cell, and
whether they agree. Written to the bundle as `label_check`; nothing is read from the claim.

**450K arrays and the atlas readers.** On a 450K array the conductor refuses the commissioned Methylation entropy reading and Clustering reading (no 450K healthy
neutrophil reference; `conductor_v3.platform_refusal`), but `run_sample.py` still runs the atlas readers, which work by site name on IAM-Atlas
v2.1: the IAM-Deconvolver's shares, Methylation entropy reading for each cell and the globe, each flagged development and each reporting how many of its sites the
array measured. The bundle records this under `atlas_readers_on_450k`.

### stage_0_intake.py::is_plasma
Route 1 of three: cell-free DNA. Returns True when the normalized specimen word (lower case, spaces collapsed) is one of PLASMA_WORDS or matches CELL_FREE_RE = `\b(cfdna|ccfdna|cell[- ]free|liquid biopsy|serum|plasma(?! cells?\b))\b`. So plasma, serum, cfDNA, cell-free DNA, liquid biopsy, and urine or CSF cell-free DNA take this route; 'plasma cells' (the B lineage) does not (negative lookahead). Method on this route: fragment rules on; the IAM-Deconvolver reads the sample on the full atlas panel (every cell and tissue type, since cell-free DNA is shed from cells all over the body) and Methylation entropy reading reads each found source in the sample's own shares. Earlier, only plasma, cfDNA and cell-free DNA were accepted; serum was refused and 'liquid biopsy' fell to the tissue route.

### stage_0_intake.py::is_tissue
Route 2 of three: a cellular mixture. Order of the rule: (1) cultured cells and cell lines: True; (2) anything is_plasma accepts: False (cell-free DNA keeps its own route); (3) True for any specimen word containing pbmc, mononuclear, stool, feces/faeces, fecal/faecal, urine, urinary, sediment, ductal, nipple, breast fluid, saliva, buccal, sputum, lavage, swab, brushing, placenta, organoid, aspirate, smear, effusion or ascites; (4) True for TISSUE_WORDS, a word ending in ' tissue', ' tumor' or ' biopsy', an empty or unspecified specimen, and any word that is neither a commissioned specimen (ACCEPTED_SPECIMENS) nor a named cell (is_isolated). Method on this route: no cell is assumed; the IAM-Deconvolver reads the sample on the full atlas panel and says what it holds; every instrument reads it (no reading is withheld for the specimen's type). Bone marrow keeps its progenitors in the mix.

### stage_0_intake.py::specimen_refusal
No specimen is refused for its type, and this function says so: it always returns nothing. Every specimen word lands on a route: whole blood; buffy coat; isolated or sorted cells; cell-free DNA (plasma, serum, cfDNA, liquid biopsy, urine or CSF cell-free DNA); or the cellular-mixture route, which takes every other word (tissue, tumor, biopsy, bone marrow, PBMC, stool, urine sediment, saliva, buccal swab, cell lines, an unnamed specimen). The Deconvolver says what the sample holds. A sample stops only for a defect in its data (Stage Q0). The earlier refusal reasons could no longer be reached and were removed.

### stage_0_intake.py::_infer_platform
Turns the IDAT header's address count into a platform: below 800,000 is 450K, below 1,080,000 EPIC v1, otherwise EPIC v2.

### stage_0_intake.py::read_idat_nsnps
Reads only the start of the green IDAT: the four-byte `IDAT` mark, the field table, and field 1000 (the number of addresses). It never
decodes intensities. Returns the count and a status (OK, NOT_IDAT, NO_NSNPS_FIELD, FILE_NOT_FOUND or a read error).

### stage_0_intake.py::step_0_1_idat_arrival
Step 0.1: checks the manifest's required fields and array type, that both channels exist, that each file is at least 1 MB, and that the
header's platform family agrees with the declared one; warns on a repeat intake within 24 hours. Stamps a run identifier and the
arrival time, and logs the result.

### stage_0_intake.py::_log_intake
Appends one row per intake step to the intake log, when one is given: time, run identifier, Sentrix ID, declared and detected array
type, specimen, declared sex and age, status and flags.

### stage_0_intake.py::_is_duplicate_within_24h
True when the intake log already holds the same Sentrix ID from the last 24 hours. Only a warning; the array still advances.

### stage_0_intake.py::_is_null_answer
For storing questionnaire answers: a blank or "prefer not to say" becomes no answer; "No" is kept as a real answer.

### stage_0_intake.py::_answer_present
For the questionnaire's context modes: true only for an affirmative answer (not blank, not "prefer not to say", not No, none or not
applicable).

### stage_0_intake.py::_age_from_dob
Age in decimal years from a date of birth and the intake date, rounded to 0.1.

### stage_0_intake.py::parse_questionnaire
Maps a digital questionnaire's answers to the stored covariate record: each field, the age from the date of birth, a smoking bin, and
a list of context modes. The record is stored with the manifest. No stage of the current chain reads these covariates or modes; the
stage names in its field table belong to an earlier engine.

### stage_0_intake.py::_looks_like_cleartext_pii
True when an identifier looks like a name rather than a hash: empty, containing a space or an @, shorter than 16 characters once
dashes and underscores are removed, or not purely letters and digits.

### stage_0_intake.py::_write_manifest
Writes the per-sample manifest as `patient_manifest_<run id>.json` in the manifest folder, when one is given.

### stage_0_intake.py::step_0_2_manifest_creation
Step 0.2: builds the immutable manifest from the 0.1 record (and questionnaire answers, when given), quarantines a cleartext
identifier or a missing core field, and writes the file.

### stage_0_intake.py::_sha256_file
The SHA-256 of a whole file, read in 1 MB pieces.

### stage_0_intake.py::_prior_hashes_for_sentrix
The pairs of file hashes earlier intakes recorded for the same Sentrix ID in the integrity log.

### stage_0_intake.py::_log_integrity
Appends one row to the integrity log (also used for the decision gate's verdict row).

### stage_0_intake.py::step_0_3_integrity_hash
Step 0.3: hashes both files and compares them with earlier intakes of the same Sentrix ID. Identical bytes again is a re-transmission
and stops the run; the same Sentrix ID with different bytes is flagged as a fresh re-run and advances.

### stage_0_intake.py::extract_control_probes
Gets the control-probe medians by class from the IDAT pair through the QC hand-off (`stage_0_1_qc_handoff.decode_qc_inputs`), the
same decoder Stage 1 uses. The array's own controls only.

### stage_0_intake.py::validate_control_probes
Step 0.4's arithmetic. Bisulfite: `bs1 / (bs1 + bs2)` against 0.80, where the QC hand-off passes in the matched-pair conversion
efficiency and its complement under the keys `bisulfite_conversion_I_median` and `bisulfite_conversion_II_median` (so the ratio is the
efficiency itself; the key names are older than the pair method). Hybridization: the spread, the larger of the high- and low-concentration
medians over the smaller, at least 2, with the medium control between them. A high control reading where the low one should (and the
reverse) with the spread intact is recorded as a swapped order, not a stop: on two whole slides of GSE184269 High and Low trade values
exactly (21,304 and 20,040; 6,514 and 6,845) while Medium is unchanged (12,822 and 12,834), which a failed hybridization cannot do. Extension: the green-channel (C and G) extension median over the red-channel (A and T) median, between 0.2 and 5;
the record calls these "meth" and "unmeth", which they are not. The three limits are read from `intake_thresholds_v2.json`; while a bisulfite
limit is marked provisional in that file, a bisulfite failure alone is recorded and the array advances (the rule before). Records the
raw medians the gates tested.

### stage_0_intake.py::step_0_4_control_probe_validation
Step 0.4: runs `validate_control_probes` on the hand-off's control summary and stamps the verdict and its numbers. With no decoder
available it marks the check deferred rather than inventing a pass.

### stage_0_intake.py::_normal_sf
The normal survival function, 1 − Φ(z), from scipy when it is installed, otherwise from the complementary error function.

### stage_0_intake.py::compute_detection_p
Per probe, the detection p-value 1 − Φ((I − μ_bg)/σ_bg), with μ_bg and σ_bg this array's negative-control background.

### stage_0_intake.py::validate_detection_p
The share of probes with detection p ≤ 0.01, graded against the thresholds file: above 0.99 PASS, from 0.93 BORDERLINE, below FAIL.

### stage_0_intake.py::step_0_5_detection_pvalue_qc
Step 0.5: computes and grades detection. Without intensities the check is deferred, and a deferred detection never advances.

### stage_0_intake.py::validate_bead_count
The share of probes with at least 3 beads: 0.995 or more PASS, otherwise a warning. Never stops an array.

### stage_0_intake.py::step_0_6_bead_count_qc
Step 0.6: grades the bead counts and flags a low count. Always advances.

### stage_0_intake.py::validate_call_rate
The share of probes passing both detection and bead count, graded: 0.98 or more PASS, from 0.93 BORDERLINE, below FAIL.

### stage_0_intake.py::step_0_7_call_rate
Step 0.7: combines the detection and bead masks probe by probe and grades the call rate. Without masks the check is deferred, and a
deferred call rate never advances.

### stage_0_intake.py::step_0_7b_platform_coverage
Step 0.7b: stamps the platform tag. On a 450K array it stops below 80 % of the reference sites; on EPIC it records `NA_EPIC` and passes.

### stage_0_intake.py::predict_sex
Female when the median log2 Y intensity minus the median log2 X intensity is below −2, otherwise male (minfi's getSex rule).

### stage_0_intake.py::validate_sex
Compares the predicted sex with a declared one. No declared sex: the array's sex is recorded and nothing is compared. A mismatch stops
the array.

### stage_0_intake.py::step_0_8_sex_check
Step 0.8: runs the sex check on the hand-off's X and Y medians and stamps the result.

### stage_0_intake.py::_fmt
Formats a measured number for an explanation, or says "not measured".

### stage_0_intake.py::explain_stage0
Builds the five-part explanation of every check that stopped, penalized or deferred the array (measured on this array, the limit, the
limit's source and whether it is provisional, what it means, what to do). Changes no decision.

### stage_0_intake.py::explain_stage0.add
Adds one explanation to the list.

### stage_0_intake.py::step_0_9_decision_gate
Step 0.9: sorts every step's outcome into hard failures, penalties and deferrals and gives the verdict (QUARANTINE, PROCEED_WITH_PENALTY
or PROCEED). A deferred detection or call rate is a hard failure; a deferred bead count is recorded.
Attaches the explanations and logs the verdict.

[Contents](README.md) · [Previous](DC_06_1_the_one_command.md) · [Next](DC_08_3_the_qc_hand_off.md)
