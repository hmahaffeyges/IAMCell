[Contents](README.md) · [Previous](DC_25_12_the_earlier_position_reading_stage_q_deve.md) · [Next](DC_27_14_the_report.md)

## 13. Two draws of one person, Stage 12b: `serial_mode.py`

**What it is for.** Comparing two draws of the same person. `run_sample.py` calls two of these functions when `--prior-betas` is given;
the rest are tools.

**Label: standard method.**

### serial_mode.py::check_same_person
Refuses unless the two draws carry the same identifier hash, array type and pipeline.

### serial_mode.py::delta_cells
The change in each cell's A for cells present in both draws; cells that appeared or disappeared are listed, not differenced. Reads the
per-cell layout of an older bundle (`cells_all`); a tool, not called by the one command.

### serial_mode.py::delta_sky
β now minus β before, at the sites both draws measured. No expectation, no composition.

### serial_mode.py::snp_noise_floor_A
The two arrays' own noise (Stage 1's SNP-probe model, σ²(β) = a + b·β(1 − β)) carried through to A over the cell's identity sites:
ΔA ≈ 2.576 × |dH/dβ| × √(var_now + var_prior) / H_ref at the mean β, the 99 % two-sided change the noise alone could make. A lower bound
on the smallest change that means anything. It reads the identity sites from an older bundle layout (`loci` of a per-cell entry)
that chain v4 bundles do not carry; it is a tool, not a stage.

### serial_mode.py::snp_noise_floor_A.var_mean
For one array, the variance of the mean β over the identity sites from its noise model, Σ(a + b·β(1 − β)) / n², and the mean β.

### serial_mode.py::trajectory
A person's readings in draw order with their dates and the step between draws: numbers in order, no fit, no slope. Reads the same older
per-cell layout as `delta_cells`.

[Contents](README.md) · [Previous](DC_25_12_the_earlier_position_reading_stage_q_deve.md) · [Next](DC_27_14_the_report.md)
