[Contents](README.md) · [Previous](DC_18_9_maintenance_reading_each_sample_against_it.md) · [Next](DC_20_10b_genome_builds_which_genome_each_reading_.md)

## 10. Stage Q0, intake for sequencing files: `stage_q0_intake.py`

**What it is for.** Stage 0 for a `.pat` file: an array cannot reach Methylation entropy reading without Stage 0, and a `.pat` file cannot reach Maintenance reading without
Stage Q0. Each check stops the file with a named reason, and every measured value is recorded whether or not it stops the file.

**Label: standard method** (file integrity, genome build, coverage and conversion checks, as in the ENCODE whole-genome bisulfite standard).

| Check | What it measures | Stops the file when | Limit and source |
|---|---|---|---|
| Q0.7 specimen | the cell type | on the chain v4 route, the cell type has no healthy shape reference | rule |
| Q0.1 readable | the file decompresses to its end; every line has 4 fields (chromosome, CpG index, a pattern of C, T and dots, a count) | any malformed line or a truncated file | rule |
| Q0.2 build | every line's CpG index lies inside its chromosome's range in the hg19 CpG dictionary (`hg19_cpg_chrom_ranges.json`) | any line outside | rule |
| Q0.4 whole genome | molecules on every autosome | an autosome has none | rule |
| Q0.4 coverage | interior calls on molecules with at least 6 calls | never (recorded) | none |
| Q0.5 read length | the share of molecules with at least 6 calls | not set: recorded only | not set |
| Q0.3 conversion | the bisulfite conversion rate from the alignment record, when one is given | below 0.98 | the ENCODE whole-genome bisulfite standard |
| Q0.6 duplicates | the duplicate fraction from the alignment record, when given | not set: recorded only | not set |

**Not run on a BAM.** Q0's file checks are written for the `.pat` format. On the `--bam` route the intake record says so and why, and
Stage Q2's counter records the bisulfite conversion failure (from non-CpG calls) and the substitution rate on A and T; the sample-shape
check refuses a cell type with no healthy reference.

### stage_q0_intake.py::_ranges
Loads the hg19 CpG-index range of each chromosome, if the file is present.

### stage_q0_intake.py::scan_pat
One pass over the file, gzipped (including multi-member bgzip) or plain: completeness, malformed lines, molecules per chromosome, calls,
molecules with at least 6 calls, interior opportunities, and lines outside their chromosome's range.

### stage_q0_intake.py::scan_pat.line
Parses and counts one line.

### stage_q0_intake.py::intake
As before, without the specimen gate Q0.7: it rested on a reference-sample shape, and the law needs no chain cell, so no specimen is refused at intake. The remaining checks (Q0.1-Q0.6) and the gate Q0.8 are unchanged.

Intake of a sequencing file. Rule checks stop the file with a named code: readable to the end (QUARANTINE_UNREADABLE_PAT),
hg19 index ranges and file name (GENOME_BUILD_MISMATCH), molecules on every autosome (QUARANTINE_NOT_WHOLE_GENOME), bisulfite conversion at
least 0.98 when the alignment record gives it (QUARANTINE_CONVERSION, the ENCODE standard). Read length and duplicate fraction are recorded,
never a refusal: no limit is set from reference files, and a thin or duplicated file carries its own metering uncertainty into every reading.
The specimen's words never stop a file (the specimen gate is retired, D13); which cells are present is the Deconvolver's. Planted check
W_OWED_A01: 5/5 failures stopped with their codes, valid files and conversion 0.985 proceed, no specimen word stops, no reference file is read.

Before any reading, the intake runs on the file. A stop names its code and what to do. Read length and duplicate fraction are written in the
record and never stop a file. The specimen's words are recorded; they never stop a file and never choose a cell.

### stage_q0_intake.py::intake.chk
Records one check and, when it stops the file, the first refusal's code and reason, with its five-part explanation.

[Contents](README.md) · [Previous](DC_18_9_maintenance_reading_each_sample_against_it.md) · [Next](DC_20_10b_genome_builds_which_genome_each_reading_.md)
