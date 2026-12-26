[Contents](README.md) · [Previous](DC_20_10b_genome_builds_which_genome_each_reading_.md) · [Next](DC_22_10d_the_instrument_s_own_errors_and_their_ca.md)

## 10c. The alignment step: `erase_gh.sh` (byte-identical on any machine)

Every sequencing route that starts from raw reads (the one command's GEO route, the split alignment and the Google reads) aligns through one script, a synthetic known-answer script (development record), with bwa-meth 0.2.0 over bwa mem. Both of its alignment calls (the genome and the lambda spike-in) pass `-K 100000000` to bwa mem: a fixed number of input bases per batch.

Why: bwa mem estimates each pair's insert-size distribution batch by batch, and without `-K` a batch's size depends on the number of threads, so the same reads aligned on machines with different core counts could give slightly different alignments, and so different molecule files. With the batch size fixed, the estimate no longer depends on threads (bwa's manual documents `-K` for exactly this purpose).

Checked: the plasma canary (the same raw reads, confirmed by checksum) aligned with `-K` at 4 threads and at 8 threads, on two machine types, gives a molecule file of 4,973,318 lines with the same content hash as the stored canary: identical. A researcher repeating any read from the raw reads gets the same molecules, whatever machine they use.

Nothing else in the step changed: the reference index, the duplicate marking, the molecule-file conversion and every later stage are as before.

[Contents](README.md) · [Previous](DC_20_10b_genome_builds_which_genome_each_reading_.md) · [Next](DC_22_10d_the_instrument_s_own_errors_and_their_ca.md)
