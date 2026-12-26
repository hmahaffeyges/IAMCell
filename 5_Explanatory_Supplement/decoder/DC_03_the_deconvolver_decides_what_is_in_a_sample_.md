[Contents](README.md) · [Previous](DC_02_inputs_every_number_the_chain_reads_with_its.md) · [Next](DC_04_the_atlases_are_the_only_healthy_reference_i.md)

## The Deconvolver decides what is in a sample, in every instrument

**The rule.** A specimen's words (whole blood, plasma, tissue, "sorted CD4 T cells") choose only the route a sample takes: array or sequencing,
and which kind of specimen. What is in the sample, and which atlas reference each part is read against, come only from the IAM-Deconvolver's
measured shares (Stage D21), which run first on every input that has values, a sequencing file included. Every cell found at 1 % or more is
read against its own atlas reference (Methylation entropy reading for each cell). A single-cell reading (the sorted-cell Methylation entropy reading, Maintenance reading, coupling-A) reads the cell
the Deconvolver found most of. A label the Deconvolver disagrees with is recorded in the bundle (`label_check`), never obeyed. A cell set by
hand (`--metaa-atlas`, `--seq-cell`) is recorded as the operator's (`operator_cell`), not as a reading of the sample.

**Why it is written here.** At one stage of development three paths in `run_sample.py` took the cell from the specimen's words, and `run_series.py`
let a sample list's `atlas_cell` column do the same. The cross-laboratory tests on sorted cells were then scored by their labels: one healthy
"CD4" sample the Deconvolver read as 64 % monocytes was scored as CD4, and outside "sorted" samples, which hold 24 to 80 % of the labeled cell,
were read as one cell. Days of results compared labels, not samples. The physics reads the molecules in the tube; only the Deconvolver says
what those molecules came from. `CANON/chain_gate.py` rule 23b-h now refuses chain code that sets a cell or a mix from the specimen's words,
and any scorer that reads the label's cell without the chain's `label_check`.

[Contents](README.md) · [Previous](DC_02_inputs_every_number_the_chain_reads_with_its.md) · [Next](DC_04_the_atlases_are_the_only_healthy_reference_i.md)
