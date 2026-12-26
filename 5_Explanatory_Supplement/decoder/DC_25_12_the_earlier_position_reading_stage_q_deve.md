[Contents](README.md) · [Previous](DC_24_12_the_retired_position_reading_stage_q.md) · [Next](DC_26_13_two_draws_of_one_person_stage_12b.md)

## 12. The earlier position reading, Stage Q (development, kept so earlier records reproduce): `stage_q_iam_a.py`

**Retired.** Maintenance reading was first read against a frozen position P per cell type, measured on purified granulocytes. That reading was replaced by Stage Q2, each sample against its own reference. The one command runs Stage Q only with `--site-table` or
`--iama-position`, and labels it development. It is kept so earlier records can be reproduced. Its text still uses the retired term
"copy error"; what it counts is the steady-state maintenance error described in section 9.

### stage_groupa.py::compare_cells_sites

Which cell changed between two groups, site by site. In one array every cell's row blends that cell with its neighbors in proportion to their DNA, so a change in one cell moves every row. At each site, each person's value is the sum of the cells found, each weighted by its share (the IAM-Deconvolver's), with each cell's own value in the series shared by both groups and each cell's difference between the groups estimated by least squares, as a mean difference is estimated. Each cell's difference is then read against its own atlas pattern at its own identity sites, each site weighted by its own measured noise in the series (the matched filter of the CMB maps); a 1 % loss of the cell's pattern reads +1 %. Healthy enters only from the atlas. Standard errors from resampling the people. Reads the saved values of run_sample.py --keep-values. Development.

### stage_groupa.py::compare_cells_sites.est

Inside compare_cells_sites: for a set of people (all of them, or one resample), the per-site least-squares solution and each cell's noise-weighted reading against its own atlas pattern at its own identity sites.

### stage_groupa.py::compare_law
compare_law(rows, group_col, a, b). The group shift as the difference of the readings themselves, already on the law's gauge; no reference group
and no tare. Welch: difference, standard error, t; 'groups differ' at |t| >= 2. A common divisor leaves t unchanged (tested:
3.053 with and without either reference group); the shift no longer moves with the reference group chosen. The command line 'compare' reads it.

To compare two groups, give each person's reading (already on the law's gauge); no reference group is needed or used.

### stage_q_iam_a.py::positions
Loads the frozen positions file (`iama_positions_v2.json`).

### stage_q_iam_a.py::_H
The entropy of a rate in bits.

### stage_q_iam_a.py::_pat_lines
Streams the lines of a `.pat` file, gzipped or plain, optionally cut at a byte count (the retired version 1 read only part of each file).

### stage_q_iam_a.py::pat_site_table
The per-site table (opportunities and holes in two halves of the molecules) from a `.pat` file.

### stage_q_iam_a.py::_genomic_order
Sorts a site table by chromosome and CpG index.

### stage_q_iam_a.py::cscore
The retired Maintenance reading clustering score over the site table, pooled and per half.

### stage_q_iam_a.py::cscore.one
The clustering score of one table.

### stage_q_iam_a.py::read
The retired reading, Maintenance reading = H(ε) / (P × H(ε₀)), refused for a pipeline other than the one P was measured on, or for part of a file.

### stage_q_iam_a.py::tare
The retired reading's same-run tare.

[Contents](README.md) · [Previous](DC_24_12_the_retired_position_reading_stage_q.md) · [Next](DC_26_13_two_draws_of_one_person_stage_12b.md)
