[Contents](README.md) · [Previous](DC_19_10b_genome_builds_which_genome_each_reading_.md) · [Next](DC_21_10c_the_alignment_step_byte_identical_on_any.md)

## 10b. Genome builds: which genome each reading counts on, and how the chain keeps them apart (lesson C34)

**Why it matters.** A sequencing file (.pat) names each CpG by its index in one genome assembly's list of CpGs. hg19 and hg38 number the
genome differently, so the same index points at a different CpG on each. A file made on hg38 and counted on hg19 does not fail loudly: every
count lands on the wrong site, and a globe drawn from it looks like a real picture. The withdrawn Maintenance reading genome globes  did exactly this: GEO holds each healthy-cell sample of the published sequencing atlas twice, `..._name.hg38.pat.gz` and
`..._name.pat.gz` (hg19); the test's own download took the first name in alphabetical order, the hg38 one, and counted it on hg19 positions.

**The rule.** Every.pat file is read on **hg19** (wgbstools 0.1.0's CpG index, `stage_q0_intake.GEO_BUILD`): Stage Q0's index ranges, Stage
Q2's tiles and the whole-genome globe's layout are all hg19 indexes. An aligned BAM is different: Stage Q2 reads the bases themselves against
the reference sequence given, on hg19 or hg38 (`--assembly`, default hg19; mm10 for `--count-only` only), so the only requirement is that the BAM and its reference are the
same build (Maintenance reading's line was built this way from ENCODE's GRCh38 files and from the published atlas's hg19.pat files). The arrays carry their
own probe names and have no build question.

**How the chain enforces it, three times over.**
1. **The chain fetches the file.** `run_sample.py --geo-pat GSM` (and `--prior-geo-pat` for a second reading) lists the sample's files on
   GEO and takes the one that declares no other build (`stage_q0_intake.geo_pat`); if none or several remain it stops and lists what GEO holds.
   The bundle records which file it took, the others it saw, and the file's checksum (`geo_fetch`). This record is the one place a typed id
   is not hashed: a public GEO accession is the file's address, not a person's id, and hashing it would leave an address that points nowhere.
2. **Stage Q0 stops a wrong build twice.** First by the name: a file named as hg38, GRCh38, hg18 or a mouse build is stopped before a line is
   read, and the refusal says which build it is and what to do (`stage_q0_intake.build_named`). Then by the content: every line's CpG index
   must lie inside its chromosome's hg19 range (check Q0.2); the hg38 file of the withdrawn steps had 48,859,268 lines outside them.
3. **The push gate refuses side downloads.** Rule 23b-g: a changed test or picture script that downloads a.pat file itself, instead of
   letting the chain fetch it, is refused (controls C13 and C14).

### stage_q0_intake.py::build_named
The build a file's name declares when it is not hg19 (hg38, GRCh38, hg18, mm9, mm10, GRCm38, GRCm39), else nothing; read from the name alone.

### stage_q0_intake.py::_geo_wait
How long the chain waits before asking GEO again for a sample's file: the server's own Retry-After when it sends one, otherwise one
minute doubling to a ten-minute cap, over eight tries. GEO refuses by request rate per address, for longer than a few minutes.

### stage_q0_intake.py::geo_pat
A GEO sample's .pat file on the build the chain reads, as described above, with its name, address, the other files GEO holds, its size
and checksum; stops, with what GEO holds, when it cannot pick exactly one.

[Contents](README.md) · [Previous](DC_19_10b_genome_builds_which_genome_each_reading_.md) · [Next](DC_21_10c_the_alignment_step_byte_identical_on_any.md)
