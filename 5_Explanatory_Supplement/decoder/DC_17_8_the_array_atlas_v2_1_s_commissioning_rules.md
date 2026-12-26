[Contents](README.md) · [Previous](DC_16_7d_the_deconvolver_s_tools_which_function_co.md) · [Next](DC_18_9_maintenance_reading_each_sample_against_it.md)

## 8. the array atlas v2.1's commissioning rules: `stage_atlas_commission.py`

**What it is for.** The scorers the array atlas v2.1 was commissioned by, and the table that says which uses of the atlas are commissioned.
The chain loads it for the laboratory spread (`lab_sd`) and for that table.

**Label: standard method** (a posterior predictive interval for a new sample from a new laboratory, scored by coverage).

**The uses.** U1, reference profiles: a healthy cell from any laboratory reads inside the atlas's range for that cell. Commissioned for
cortical neurons, lung bronchus epithelium and naive CD4 T cells on 450K. U2a, blind sites: commissioned for colon and lung. U3,
composition: development. A use not listed is development wherever it appears.

**The bars (as amended and sealed before the atlas existed).** U1: at least 95 % of a cell's healthy held-out samples, all
laboratories pooled, cover 80 % to 97 % of their sites inside the atlas's 90 % predictive range. U2: a tissue passes when its epithelium
is assessed and at least 95 % of its assessed cells reach a share of 0.90. U3: neutrophil mean absolute error ≤ 0.02 and at least 95 % of
samples within 0.05. A sample the chain withholds is listed, not scored.

### stage_atlas_commission.py::lab_sd
The SD of the atlas fit's array-laboratory offsets, read from `transfer_v21_final.json` at run time, never typed.

### stage_atlas_commission.py::predictive_interval
The 90 % predictive range for a new sample from a new laboratory. Arrays: N(μ, sd² + lab² + floor). Sequencing: the array value carried
through the platform map, plus binomial counting noise at the sample's coverage, the laboratory scatter and the floor.

### stage_atlas_commission.py::u1_coverage
The share of a sample's sites that fall inside the predictive range.

### stage_atlas_commission.py::u1_verdict
U1's verdict for one cell: commissioned when at least 95 % of its scored samples have coverage between 0.80 and 0.97.

### stage_atlas_commission.py::u2_share
The share of a tissue set's sites within tolerance of the anchor.

### stage_atlas_commission.py::u2_verdict
U2's verdict for one tissue.

### stage_atlas_commission.py::u3_neutrophil
U3's neutrophil error: the mean absolute error, the share within 0.05, the largest error, and whether both bars are met.

### stage_atlas_commission.py::atlas_v21_use_status
Commissioned or development for one use of the atlas, read from the table above.

[Contents](README.md) · [Previous](DC_16_7d_the_deconvolver_s_tools_which_function_co.md) · [Next](DC_18_9_maintenance_reading_each_sample_against_it.md)
