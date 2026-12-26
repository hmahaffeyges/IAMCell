[Contents](README.md) · [Next](DC_01_where_iam_s_law_is_in_the_chain.md)

## How to read the Decoder

The chain is the code that turns one sample into one report. This part of the manual takes it apart in the order a real run
executes it: a traced run of the one command on a real healthy whole-blood array (GSE235717, GSM7508429; `chain/trace/`), and a
second traced run on a small constructed sequencing file for Maintenance reading. Every function the one command can load has its own entry, in
the file where it lives, in the order the run first enters that file.

Each stage opens with what it is for, the physics in words and then the formula, what it decides, every gate with its measured value,
its limit, where the limit came from and whether it is provisional, the files it reads, and how to break it. Each function entry
then says what the function does and what it decides. Under every entry the manual prints, read from the code itself and checked
at every push: the file and line, the arguments, the module constants it reads, the data files it names, and how many times each
traced run called it.

Every stage carries one of two labels, so the physics can be told apart from the bookkeeping:

- **Standard method**: a technique used elsewhere in the field (array calibration, deconvolution of a cell mix, normalization
  against references run the same way). IAM uses it as a tool. It is not evidence for IAM's law, and a reviewer can check it
  against the literature.
- **From IAM's physics**: a quantity that follows from the cost of holding a mark against thermal noise. The entry gives the
  derivation and the test that could have failed.

**Names.** The gauge has three marks. The **floor** is the least entropy a held mark can carry, derived from thermal kicks against
about one ATP per site (M = {{canon:M_cell:.2f}}). The **ceiling** (saturation) is every identity site fully scrambled. **Healthy = 1**
is Methylation entropy reading's healthy reference, measured once on purified healthy cells of the same type, and, for Maintenance reading, Maintenance reading's baseline, computed at the
sample's own loose share. Some file names in the chain predate these names: `Runtime Matrices/Met_A_Floors/metA_floors_v1_3.json`
holds Methylation entropy reading's healthy reference, not the floor. The Decoder uses the canon's names and says which file holds what.

**One reference per reading.** An entropy is read only against a reference made the same way: the atlas measured with the sample's own chemistry, with the array's own line and noise measured on the array (the same-run tare that once served is retired). Methylation entropy reading's healthy
reference is purified arrays read by Stage 1; the array atlas v2.1 blends 21 sources, and on Methylation entropy reading's sites its neutrophil reads 1.062 against
Methylation entropy reading's reference although the values differ by 0.007 on average (a synthetic known-answer script (development record)): the entropy of a blend is higher than
the average entropy of its parts.

**Built from what, tested on what.** A reviewer's first question about any reference is whether it was tested on the data it was
built from. Every reference entry names both.

[Contents](README.md) · [Next](DC_01_where_iam_s_law_is_in_the_chain.md)
