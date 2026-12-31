[Contents](../IAMCell_Instrument_Handbook.md#contents)


<a id="sec-meters"></a>
## 4.2 Sample quality: measuring the run's own errors first

Before any biology is read, the chain measures how this run distorts the numbers, on places whose right answer is known (conversion, sequencer miscalls, damage, duplicates, depth, the run's own scatter), corrects the readings for them, and applies the laboratory's calibration to the law.

| Row | Question | Basis |
|---|---|---|
| [Sample intake checks (file, genome build, conversion, coverage, duplicates)](#row-a01) | Before any CpG methylation calling or scoring begins, is this bisulfite sequencing file readable end-to-end, on the correct genome build, adequately bisulfite-converted, and sufficiently covered? | RULE |
| [Genetic sex from the molecules](#row-a02) | Do the X-chromosome and Y-chromosome methylation call ratios, taken against the autosomal call count, match the sample's declared sex? | RULE (the ratios x and y are MEASURED) |
| [Per-chromosome CpG coverage](#row-a03) | What share of the annotated CpG sites on each chromosome received at least one bisulfite-sequencing call, and are any short chromosomes under-covered? | MEASURED |
| [Read depth (calls per CpG, per unit)](#row-a04) | How many sequencing calls support each CpG site, and how many support each Information Sphere unit? | MEASURED |
| [Conversion correction to the reference's scale (to_ref)](#row-k04) | When a sample's bisulfite conversion runs a little differently from the atlas libraries, how do we rescale its unmethylated-site readings onto the atlas's own scale before comparing or scoring them? | MEASURED BY ROLE |
| [Bisulfite non-conversion rate (CpH, lambda spike-in)](#row-a05) | What fraction of cytosines known to carry no methylation are nonetheless called methylated because bisulfite conversion failed to turn them into thymine? | MEASURED |
| [Sequencing T>C error rate](#row-a06) | What fraction of base-calls at reference-T positions are mistakenly recorded as C by the sequencer/basecaller itself, independent of bisulfite conversion, and so would falsely mimic a methylated CpG call? | MEASURED |
| [Islands meter (library false-call floor)](#row-a07) | At CpG islands that no reference cell type in the atlas ever methylates, what fraction of calls still come back methylated, and so what is this library's own false-mark rate at CpGs? | MEASURED |
| [Pile-up mask](#row-k07) | Which units in a sequencing sample show depth pile-ups so inflated that their calls cannot represent a single CpG locus, and must be withheld from the metering set? | RULE |
| [M-bias / read-end damage](#row-a08) | Does bisulfite-conversion and end-repair chemistry inflate apparent lone (unmethylated) calls near the ends of sequenced molecules, making this library a noisy meter rather than a usable reference? | MEASURED |
| [Variant guard (common-variant CpG mask)](#row-k09) | At a given locator place, does a common genetic variant destroy or create the CpG itself, so that an apparent change in methylation there is genetics rather than a true methylation event? | RULE |
| [Split-half reproducibility (noise-corrected)](#row-a10) | When the bisulfite sequencing file's reads are split into two independent halves, do their per-CpG methylation call-outs agree with each other once the counting (shot-noise) floor set by read depth is subtracted out? | STATISTICS |
| [Laboratory term (instrument calibration to the law)](#row-a11) | By what fixed factor does a given sequencing laboratory's methylation readings sit off IAM's Law scale, so that its CpG methylation calls can be placed on the same reading as every other laboratory before scoring? | MEASURED BY ROLE |
| [Genome build and sex chromosomes](#row-k11) | Are this sample's CpG coordinates on the correct genome build, and are X and Y read separately according to the sample's sex, before any methylation reading is trusted? | RULE |
| [Counting band](#row-k12) | How much spread does a single reading's error carry just because it was built from a finite number of covered CpG opportunities, rather than infinitely many? | STATISTICS |
| [Reference integrity and provenance](#row-a13) | Which reference genome build, CpG manifest, and annotation files were actually used to make methylation calls on this run, and have any of those files changed since they were recorded? | RULE |
| [CpG-density standardization](#row-k15) | When a short cfDNA fragment's held (stray) error is compared to the reference level, how do we strip out the part of the shift that comes only from fragment length moving the mix of dense and sparse CpG stretches, not from a change in writing? | MEASURED |
| [Atlas column calibration flag](#row-k17) | Which columns of the methylation atlas sit off the law's reference level for reasons such as purity, donor condition, or 5hmC content, and does that flag travel forward into any reading that names that atlas cell? | MEASURED |
| [Library purity rule for coefficients](#row-k18) | How pure must a nominally 'purified' library be, in terms of the fraction belonging to the target cell type, before its data can be used to calibrate a coefficient read across that type's libraries? | RULE |
| [Calibrated uncertainty of each share](#row-k20) | When a Deconvolver read reports a 90% interval and error for a called cell type's share, does that interval come from the same fit that produced the share itself? | STATISTICS |
| [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](#row-k21) | In plasma from donors labeled reference controls, what is the measured rate and donor-to-donor spread of fully methylated (fully written) fragments at CpG sites that every atlas cell keeps bare, so this background can be modeled and removed before bare-side scoring in plasma? | MEASURED BY ROLE |
| [Array dye bias, background and probe-type normalization](#row-k22) | How are raw IDAT intensities from the array corrected for dye bias, optical background and the two probe-chemistry designs before any methylation fraction is computed? | ESTABLISHED |
| [Array probe and sample quality](#row-k23) | Before any beta values from an array are energized into the pipeline, do its bisulfite conversion, hybridization and extension control probes, detection p-values, bead counts, file integrity and HM450 reference-CpG coverage all clear intake thresholds? | RULE |
| [Copy overdispersion (read-half phi)](#row-k24) | How much more scattered are a sample's own methylation calls, across independent halves of its reads, than plain binomial counting would predict? | MEASURED BY ROLE |
| [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](#row-k25) | How far could this sample's reading move if the same cells were read again, from this run's own counts, so that every reading carries its own uncertainty into the operating range? | DERIVED (counting) and MEASURED BY ROLE (resampling) |

<a id="row-a01"></a>
### Sample intake checks (file, genome build, conversion, coverage, duplicates)

**Basis:** RULE

**Read against.** NONE: Plain QC gate; no law-module reference, calibration, or statistic cited in row text.

**Question.** Before any CpG methylation calling or scoring begins, is this bisulfite sequencing file readable end-to-end, on the correct genome build, adequately bisulfite-converted, and sufficiently covered?

**Purpose.** Gates every bisulfite sequencing file before methylation calling: it confirms the file is readable end to end, on the hg19 build the atlas expects, adequately bisulfite-converted and covered, and carries a known specimen label, so no cell in plasma is deconvolved or scored on IAM's Law from a broken input.

**Equation.** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads from public SRA through the alignment script doors/data/DEV_ERASE_01/erase_gh.sh (read pairs taken in spread blocks planned by erase_blocks.py; bwa-meth 0.2.0, SAMtools 1.9, Sambamba 0.6.5 duplicate marking, wgbstools 0.1.0 bam2pat; RRBS libraries trimmed by Trim Galore 0.6.10 and not duplicate-marked); checks: (Q0.1, rule) readable to the end, four fields on every line; (Q0.2, rule) every CpG index inside its hg19 chromosome range, the build the atlas and the position reference were measured on (a file named for another build, such as hg38, is refused with the advice to use the same sample's hg19 file, which GEO usually holds; no liftover is applied); (Q0.3, limit) bisulfite conversion >= 0.98 when the alignment record gives it, the ENCODE WGBS data standard; (Q0.4, rule) molecules on every autosome, so the file is a whole genome; (Q0.5, Q0.6) the share of molecules with at least 6 calls and the duplicate fraction, recorded but never a refusal; a refused file is stopped with the reason. The specimen named on the sample is recorded only and never refuses a file.`  
*Symbols:* file readable = .pat(.gz) via wgbstools, aligned BAM via bwa-meth or Bismark, a named per-site pipeline table, or raw reads through erase_gh.sh alignment; build hg19 = reference genome assembly match; conversion_rate = fraction of non-CpG cytosines converted by bisulfite treatment, ENCODE floor 0.98; coverage_per_chromosome = read depth check per chromosome; specimen word = recognized sample/tissue label

**What it does.** This is the intake gate for every DNA methylation read before it enters the deconvolution and scoring pipeline: it confirms the bisulfite sequencing file parses, sits on the hg19 build the atlas expects, cleared the bisulfite conversion standard, and covers every autosome. A sample that fails any check is stopped here with the reason, so downstream CpG-level methylation entropy, epipolymorphism, or cell-type deconvolution is never computed on an unreadable, mis-built, under-converted, or under-covered file.

**IAM's Law used.** none: this is a format and quality-control gate on the raw sequencing file, run before any methylation level enters IAM's Law; it checks readability, genome build, bisulfite conversion rate, and coverage, not a position on the reference/hold/stray calculation

**Why it is built this way.** Q0.1, Q0.2 and the autosome half of Q0.4 are written as rules, not fitted limits, because they are correctness conditions, not statistical ones: a mis-read line or a CpG index built on the wrong genome assembly does not shift a reading by some bounded error, it points every count at the wrong site, so there is no threshold to tune around it: the file must stop. build_named checks the filename before any line is parsed so a wrong-build file is named for what it is rather than only failing silently deep inside the index-range scan. The conversion floor (0.98) is the one quality number borrowed outright, the ENCODE WGBS standard, because bisulfite non-conversion biases every held/unmethylated call the same direction and the field has already set that number empirically. The read-length-share and duplicate limits are left unset on purpose: the code's own note says they must be set from reference files' own distributions before being enforced, not guessed, so until that measurement exists the check records the value rather than stopping files on an arbitrary cutoff. Running this gate before IAM's Law is read protects every downstream reading (entropy, deconvolution, the Locator) from being computed on an unreadable, mis-built, or under-converted file with no way to detect the error afterward.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A01](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a01).

**What is new against the field.** The field already runs every check this row performs: ENCODE's WGBS conversion-rate standard (0.98 floor, credited directly in Q0_LIMITS), wgbstools' .pat(.gz) format and its genome-index convention, and Bismark/bwa-meth alignment practice are the field's own established tools and standards, not something this row invents. What this row's code adds is operational: a single streaming pass (scan_pat) that validates .pat line structure while decompressing, so a truncated or malformed file is caught without a second pass; a filename-level build check (build_named) that refuses a declared non-hg19 file before any line is parsed, added after a GEO folder listing once handed back an hg38 file ahead of its hg19 sibling; and a GEO fetch (geo_pat) that filters out filenames declaring another build before picking a sample's .pat file automatically. These are intake robustness and provenance safeguards around standard field practice, not a new quality statistic: the row's own law_use is 'none' because it sits upstream of any Law-level claim, and the equation field's other accepted-input paths (aligned BAM, a named per-site table, raw reads through alignment) are not present in the file shown here.

**In power-system terms.** *telemetry data-quality validation before the state estimator accepts a scan* (same job). A control center checks every incoming telemetry point for quality flags, stale values and impossible readings before the state estimator uses the scan. The intake checks do the same for a sequencing file: readable to the end, on the right genome build, converted and covered, or refused with the reason before any reading is made.

**Other inputs.** ENCODE WGBS conversion-rate standard (0.98 floor); hg19 reference FASTA for alignment; wgbstools .pat(.gz) format; bwa-meth and Bismark alignment conventions; erase_gh.sh fixed-batch-size raw-read path; GEO GSM accession lookup for fetched files

**In the chain.** [stage_q0_intake.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q0_intake.py)

**What it produces.** [Hard failures at intake](HB_6_everything_iamcell_reports.md#res-hard-failures); [Intake (arrays)](HB_6_everything_iamcell_reports.md#res-intake); [Array platform](HB_6_everything_iamcell_reports.md#res-intake-array-type); [Bead-count check](HB_6_everything_iamcell_reports.md#res-intake-bead-qc); [Call rate](HB_6_everything_iamcell_reports.md#res-intake-call-rate); [Call-rate status](HB_6_everything_iamcell_reports.md#res-intake-call-rate-status); [Control-probe check](HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc); [Control-probe measurements](HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc-metrics); [Detection-p check](HB_6_everything_iamcell_reports.md#res-intake-detection-qc); [EPIC identity-site coverage](HB_6_everything_iamcell_reports.md#res-intake-epic-identity-site-coverage); [450K coverage gate](HB_6_everything_iamcell_reports.md#res-intake-hm450-coverage-gate); [450K reference coverage](HB_6_everything_iamcell_reports.md#res-intake-hm450-reference-coverage); [File integrity](HB_6_everything_iamcell_reports.md#res-intake-integrity-status); [Probes with 3 or more beads](HB_6_everything_iamcell_reports.md#res-intake-pct-probes-bead-count-ge-3); [Probes detected](HB_6_everything_iamcell_reports.md#res-intake-pct-probes-detected-p-le-01); [Sex predicted from the array](HB_6_everything_iamcell_reports.md#res-intake-predicted-sex); [Sex check](HB_6_everything_iamcell_reports.md#res-intake-sex-check); [Borderline checks](HB_6_everything_iamcell_reports.md#res-intake-stage0-borderline); [Stopping checks](HB_6_everything_iamcell_reports.md#res-intake-stage0-hard-fail); [Intake verdict](HB_6_everything_iamcell_reports.md#res-intake-stage0-verdict); [Stage 1 record](HB_6_everything_iamcell_reports.md#res-intake-stage1-qc); [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [Intake (sequencing)](HB_6_everything_iamcell_reports.md#res-sequencing-intake); [File checks failed](HB_6_everything_iamcell_reports.md#res-sequencing-intake-file-checks-failed).

**Credit.** ENCODE WGBS standard; wgbstools; bwa-meth; Bismark. References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. References: Pedersen et al., arXiv:1401.1129 (2014) (bwa-meth). References: Krueger et al., Bioinformatics 27, 1571-1572 (2011), doi:10.1093/bioinformatics/btr167. References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. Conversion standard: ENCODE Consortium, WGBS data standards (encodeproject.org/data-standards/wgbs).

**Beware.** Bisulfite conversion below 0.98 stops the sample; a file on another genome build is refused with the reason, not silently converted. Read length and duplicates have no limit yet: they are recorded, and a thin or duplicated file carries its own counting uncertainty into every reading.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a02"></a>
### Genetic sex from the molecules

**Basis:** RULE (the ratios x and y are MEASURED)

**Read against.** NONE: Read-count ratios reflect genome mapping/karyotype, a plain measurement with no IAM Law reference.

**Question.** Do the X-chromosome and Y-chromosome methylation call ratios, taken against the autosomal call count, match the sample's declared sex?

**Purpose.** Reads the sample's genetic sex from the share of methylation calls on chrX and chrY against the autosomes, so a sample swap or mislabel is caught before any CpG is deconvolved or scored.

**Equation.** `x = (chrX molecules per CpG) / (autosomal molecules per CpG), y likewise for chrY (measured); sex (rule): male if y >= 0.08 and x <= 0.75, female if y <= 0.04 and x >= 0.80, otherwise unclear. Bands set between the values on 54 GSE186458 libraries with GEO's recorded sex: female x 0.87-1.13, y 0.014-0.021; male x 0.44-0.56, y 0.17-0.37`

**What it does.** This is a sample-identity check: it compares the share of methylation calls landing on chrX and chrY against the autosomal background to the sex recorded in the sample's metadata. Because male and female samples differ sharply and predictably in X and Y dosage, a mismatch flags a sample swap or mislabeling before any CpG is scored for maintenance methylation, de novo methylation, or TET demethylation activity. It is run on raw sequencing calls, upstream of any deconvolution or entropy work on the sample.

**IAM's Law used.** none: this is a chromosome-dosage identity check on raw sequencing call counts, not a hold, a stray-writing rate, or an IAM's Law reading, so it does not call EPS_DOMAIN, LND_LAW, or any other law function

**Why it is built this way.** Genetic sex is a karyotype fact, not a quantity IAM's Law produces, so this reading is deliberately kept off the law path (law_use none): it is pure measurement, judged against bands, not against a derived reference point. Normalizing each chromosome's molecules by its own position-range length, then dividing by the sample's own autosomal density, keeps the ratio a dosage measure rather than a raw count: without that step, two samples sequenced to different depths or covering different fractions of chrX/chrY would read different ratios for the same actual sex, and the bands would need resetting per run. Because mislabeling would corrupt every downstream reading that assumes a particular cell-type reference or layout, the check runs at intake, before Stage Q0's own composition reading and before deconvolution. It is recorded as a flag rather than a stop so one suspect label does not discard an otherwise usable specimen, leaving the decision to whoever reads the report.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A02](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a02).

**What is new against the field.** Inferring genetic sex from the chrX/chrY share of methylation signal against the autosomal background, to catch sample swaps and mislabeling, is routine in the field: minfi's getSex (Aryee et al. 2014) does exactly this from array intensities. This row applies the same dosage logic to single-molecule sequencing counts rather than array probes: it reads per-chromosome molecule totals from a .pat file's Stage Q0 intake, normalizes each chromosome's molecule density by its own position-range length and by the sample's own autosomal density (so depth and coverage differences wash out), and compares the result to a declared sex before any IAM Law reading, deconvolution or entropy scoring proceeds. The addition here is the placement, not the principle: a molecule-level dosage check wired as an intake gate ahead of this chain's own downstream readings, flagging a mismatch without halting the run rather than scoring sex itself as a result.

**In power-system terms.** *point-to-point checkout (each telemetry point confirmed against the equipment it claims to be)* (same job). At commissioning every point is traced to the device it is labeled as, so a swapped wire does not put one breaker's status on another's display. Reading genetic sex from the molecules confirms the sample is the person it is labeled as, so a swap is caught before any cell is identified or scored.

**Other inputs.** per-CpG call counts on chrX, chrY, and autosomes from the aligned bisulfite reads; declared sex from sample metadata; band thresholds and the 24-entry decoder table (run_sample.py) that assign a ratio pair to a sex class

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/interface/run_sample.py)

**What it produces.** [Genetic sex from the molecules](HB_6_everything_iamcell_reports.md#res-sample-sex); [Agreement with the record](HB_6_everything_iamcell_reports.md#res-sample-sex-agreement); [Sex read](HB_6_everything_iamcell_reports.md#res-sample-sex-read).

**Credit.** References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6.

**Beware.** Low depth leaves few chrY calls and can blur the sex bands. A sample between the bands (mixed donors, mosaic loss of chrY, an extra X) is read as unclear, never forced to a sex; a declared sex that disagrees is flagged as a mismatch, not stopped. sex-chromosome sites carry dosage and X-inactivation effects, so this check stays separate from the methylation readings.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a03"></a>
### Per-chromosome CpG coverage

**Basis:** MEASURED

**Read against.** NONE: Plain sequencing/annotation measurement, no IAM law piece, calibration, or statistic involved; basis explicitly "MEASURED".

**Question.** What share of the annotated CpG sites on each chromosome received at least one bisulfite-sequencing call, and are any short chromosomes under-covered?

**Purpose.** Reports, chromosome by chromosome, what share of annotated CpGs received at least one bisulfite call, so coverage gaps are seen before per-CpG methylation calls on that chromosome are trusted for deconvolution and scoring.

**Equation.** `coverage_c = CpGs with >= 1 call on chromosome c / CpGs on c`  
*Symbols:* coverage_c: covered-CpG fraction for chromosome c; CpGs with >= 1 call on chromosome c: count of annotated CpG sites on that chromosome with at least one sequencing read call; CpGs on c: total annotated CpG sites on that chromosome

**What it does.** This reports, chromosome by chromosome, how much of the CpG map was actually seen by the bisulfite sequencing run, flagging short chromosomes where the small CpG count makes the coverage share noisy or incomplete. It is a genome-coverage check that has to pass before per-CpG methylation calls -- maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, TET demethylation -- are trusted on that chromosome, since coverage gaps otherwise bias downstream methylation entropy and epipolymorphism estimates.

**IAM's Law used.** none: this is a sequencing-coverage QC tally on raw calls, not a reading of IAM's Law; the source row itself marks it 'not a law reading'

**Why it is built this way.** Comparing each autosome's share against the run's own median, rather than against a fixed absolute coverage floor, is a measurement choice: sequencing depth varies enormously by platform and specimen (a plasma cfDNA library at roughly one read per site is expected and must pass), so an absolute threshold would either refuse legitimate thin libraries or miss a genuinely partial genome. A relative ratio cancels overall depth and isolates the specific failure this check targets: a library read only in part, such as a truncated download or a run stored in genome order and cut off partway (the documented case covered chromosomes 1-8 only). Restricting the comparison to the 22 autosomes, and to the atlas's own marker-site key, keeps the denominator matched to what the rest of the chain actually reads from this sample rather than diluting the signal against the full genome's CpG count, most of which no downstream stage touches. None of this is set by IAM's Law; coverage is a property of the instrument, library prep and mappability, which the law's equations do not compute, so the whole check is a measured QC rule, not a derived quantity.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A03](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a03).

**What is new against the field.** The field already runs intake coverage and depth QC as a matter of course: ENCODE's WGBS standards, conversion-rate checks from non-CpG cytosines or a lambda spike-in (Lister et al. 2009), and alignment-level coverage reporting from Bismark or bwa-meth are all routine before any methylation call is trusted. This row does the same kind of gatekeeping, not a new kind of measurement: it is a QC tally on raw calls, explicitly marked 'not a law reading.' What it adds, as implemented, is a specific comparison: rather than a fixed per-chromosome depth floor, it measures each autosome's share of the chain's own atlas v2.1 marker sites carrying a value against the run's own median autosome share, so a library that is uniformly thin (and otherwise fine) passes while one read only in part (covering some chromosomes and not others, as happened when a run stored in genome order was read from its first chunks only) is caught and refused with a stated reason before Stage Q2 or any per-CpG reading runs.

**In power-system terms.** *Observability check: every section reporting before the estimator runs.* (analogy). Like confirming every section of the system has telemetry before running the state estimator: if part of the system is dark, refuse the case and say why rather than solve on part of the network.

**Other inputs.** CpG annotation per chromosome (reference genome build) and per-base call counts from the bisulfite-sequencing pipeline (run_sample.py, 24 entries), read from sequencing_values.genome_coverage

**Why it is measured, not derived.** Coverage per chromosome is a property of the sequencing instrument and run (read depth, mappability, library prep) combined with the genome annotation (how many CpGs are annotated on that chromosome); it is a fact of the platform and reference assembly, not a quantity IAM's Law computes.

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/interface/run_sample.py)

**What it produces.** [Depth and coverage of the run](HB_6_everything_iamcell_reports.md#res-sequencing-values); [Genome coverage](HB_6_everything_iamcell_reports.md#res-sequencing-values-genome-coverage); [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where); [Pixels tested](HB_6_everything_iamcell_reports.md#res-where-pixels); [Variant check of each place](HB_6_everything_iamcell_reports.md#res-where-variant-check).

**Credit.** References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x.

**Beware.** Short chromosomes have few CpGs, so their coverage share is noisy; low-depth or low-input cfDNA libraries leave gaps that can bias entropy and epipolymorphism estimates.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a04"></a>
### Read depth (calls per CpG, per unit)

**Basis:** MEASURED

**Read against.** NONE: Plain coverage count from sequencer; no law term predicts call counts, per basis/not_derivable text.

**Question.** How many sequencing calls support each CpG site, and how many support each Information Sphere unit?

**Purpose.** Counts the sequencing calls behind each CpG and behind each Information Sphere unit, so thin coverage is flagged before a unit is handed to IAM's Law for scoring.

**Equation.** `depth = calls per CpG, and calls per Information Sphere unit (a unit is one CpG island, or a block of 50 consecutive CpGs outside islands); a unit's level is read only at 20 or more calls`  
*Symbols:* calls = number of bisulfite-sequencing calls (methylated + unmethylated reads) observed; CpG = the individual methylation site being called; Information Sphere unit = the scoring unit the calls are later pooled into for a law reading

**What it does.** Read depth is the coverage count that bisulfite sequencing produces at each CpG before any methylation fraction, entropy, or epipolymorphism estimate can be trusted. The same tally is also kept per Information Sphere unit so that thin coverage in a unit can be flagged before that unit is handed to the law for scoring. It is the counter that sits upstream of every methylation call, not a reading of the law itself.

**IAM's Law used.** none: this is a raw instrument/sequencing count (calls per site, calls per unit), not a law reading

**Why it is built this way.** Read depth records how many calls a sequencer gives a CpG; it is a property of the run and is kept as measured, not predicted by the law. It matters because every reading's counting uncertainty is set by it: a level from n calls has binomial noise of order p(1 - p)/n, the Information Sphere's angle has a counting floor near 1/(4n), and the maintenance error rate's standard error falls with the number of chances. Keeping depth per CpG and per unit lets each reading print its own detection limit and lets thin units be left out before they reach a law comparison. A pile-up, many times the median depth, is an assay artifact, not a property of the cell. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How it was tested.** The check W3 in wire_checks.py builds a synthetic atlas of three cells on 6,000 CpGs and requires per-CpG counts summed into pixels to equal counts computed directly on the pixels, verifying the per-CpG to per-unit summation. The minimum-call and pile-up rules are applied inside W3, W6, and W_EXACT. No planted check yet covers an under-depth or pile-up unit to confirm its exclusion.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A04](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a04).

**What is new against the field.** Reporting read depth per CpG and per region is standard practice in every bisulfite pipeline (Bismark, MethylDackel, wgbstools). This row does the same counting and claims nothing new for it. What the chain adds is that each law reading carries the uncertainty its own depth implies, so the distance from the reference point is printed with a detection limit set by the sample itself.

**In power-system terms.** *Dynamic ratings* (analogy). Just as ratings move with ambient temperature and wind, the operating range here moves with the sample's read depth: a thinly read sample gets a wider band. In the grid, ratings move with ambient temperature and wind; here the reference bands move with the sample's read depth, so a thinly read sample gets a wider band.

**Other inputs.** raw call counts from the sequencer; CpG site coordinates from the reference/annotation; Information Sphere unit boundaries from chain_key law_sphere.whole.units

**Why it is measured, not derived.** coverage depth is a fact of the particular sequencing run and instrument (library prep, read length, lane yield) - IAM's Law has no term that predicts how many calls a sequencer produced at a site; it is a property of the data format/platform, not of the methylation process

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_law_sphere.py)

**What it produces.** [The Information Sphere](HB_6_everything_iamcell_reports.md#res-law-sphere); [Chromosomes read](HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes); [E_hold](HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold); [Depth (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-depth); [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [Depth and coverage of the run](HB_6_everything_iamcell_reports.md#res-sequencing-values); [Atlas CpGs](HB_6_everything_iamcell_reports.md#res-sequencing-values-atlas-sites); [Median calls per CpG](HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-median); [10th percentile of calls per CpG](HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-p10); [Genome coverage](HB_6_everything_iamcell_reports.md#res-sequencing-values-genome-coverage); [CpGs with a call](HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-any-call); [CpGs with a value](HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-value).

**Credit.** Standard sequencing coverage. References: Ziller et al., Nature Methods 12, 230-232 (2015), PMID 25362363 (coverage for whole-genome bisulfite sequencing).

**Beware.** Units with few calls give unstable methylation fractions; cfDNA depth is often low, so check depth per unit before reading a score.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k04"></a>
### Conversion correction to the reference's scale (to_ref)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Rescales to q_ref, the atlas libraries' measured median non-conversion background, a laboratory calibration term.

**Question.** When a sample's bisulfite conversion runs a little differently from the atlas libraries, how do we rescale its unmethylated-site readings onto the atlas's own scale before comparing or scoring them?

**Purpose.** Rescales a sample's unmethylated-site readings linearly onto the atlas's own non-conversion scale, so differences in bisulfite conversion between a laboratory and the atlas libraries do not bias deconvolution or level comparisons.

**Equation.** `o_ref = q_ref + (o - q_s) * (1 - q_ref) / (1 - q_s)`

**What it does.** Bisulfite sequencing reports a CpG as methylated or unmethylated depending on whether unconverted cytosine survives conversion, and every laboratory's bisulfite conversion runs at a slightly different efficiency. If a sample's residual non-conversion (its islands meter, [Islands meter (library false-call floor)](#row-a07)) sits above or below the reference median, every unmethylated-site reading comes out systematically high or low relative to the reference, which would bias deconvolution and level comparisons. This correction rescales each reading linearly so it lands on the reference's own q_ref, matching the sample's background rate to the reference before any level is reported. Readings built from whole-molecule, within-read information (steady-state maintenance error, coupling, run structure) do not need this correction, since planted non-conversion up to 1% changes them by under 3%.

**IAM's Law used.** none: this is a per-laboratory bisulfite conversion efficiency, a property of the instrument/protocol run, not a quantity IAM's Law derives from M, DG_ATP, or the cell's layout

**Why it is built this way.** q_s and q_ref are both calibration properties of a laboratory's bisulfite chemistry (how much unconverted cytosine survives) not quantities the law derives from M, DG_ATP or a cell's layout; the module's own law_use is explicitly 'none'. The linear form follows from the forward model for a single CpG: an unmethylated site reads methylated with probability q, so an observed level o = m + (1 - m)q; solving for the true methylated fraction m and reapplying the atlas's own q_ref gives the stated formula exactly, with no fitted parameter beyond the two measured rates. Putting the sample on the atlas's q_ref rather than removing non-conversion to zero is the measurement choice: it matches the sample to the same background the reference libraries carry, so a level comparison or mixture fit is not biased by a laboratory offset. It is applied only to level and gain-counting readings, not to readings built from agreement within one molecule (steady-state maintenance error, coupling, run structure), because those already cancel most of a shared background and were measured to move under 3% for 1% planted non-conversion: correcting them too would add noise without removing bias.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K04](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k04).

**What is new against the field.** The field already corrects bisulfite non-conversion this way: Lister et al. (2009) and later work use ML_corrected = (ML - r)/(1 - r) with r the non-conversion rate, removing the background to zero. This row's correction is the same linear inversion but lands the sample on the atlas's own measured background q_ref rather than zero, so a sample's levels sit on the same scale as the reference libraries used for comparison and mixture fitting, not on an idealized zero-background scale. What this row adds beyond the standard correction is the explicit split by reading type: it states, and the chain's own measured finding backs, that readings built from agreement within one molecule (steady-state maintenance error, coupling, run structure) need no correction because a shared background mostly cancels there, while absolute levels and molecule-counted gain rates do need it. The code shows this applied to levels (apply_levels, wired into the main path) and, per run_sample.py and stage_law_sphere.py, to at least the clock's gain rate and the Information Sphere's write rate.

**In power-system terms.** *two-point (zero and span) calibration of a transducer* (same equation). A transducer is set at two known points, zero and full scale, and every reading in between is mapped linearly onto the true scale. The conversion correction maps a sample's unmethylated-site readings linearly onto the atlas's non-conversion scale from its own and the atlas's zero, so a laboratory's conversion offset does not move any reading.

**Other inputs.** q_s (this sample's islands meter, row [Islands meter (library false-call floor)](#row-a07), measured per sample); q_ref = 0.003767, the atlas median non-conversion rate over 153 atlas libraries, with sd 0.00097, from Runtime Matrices/Lab_Correction/conversion_ref_v1.json

**Why it is measured, not derived.** it is a calibration of a particular laboratory's bisulfite conversion chemistry (non-conversion background), which varies protocol to protocol and cannot be produced from M = DG_ATP/(N_A k_B T) or the cell's layout; it must be read off the sample and the atlas's own libraries

**In the chain.** [stage_conv_corr.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_conv_corr.py)

**Credit.** IAM (this work). The non-conversion estimate follows standard conversion QC: BCREval, BMC Bioinformatics (2019), doi:10.1186/s12859-019-3334-z.

**Beware.** With 1 % planted non-conversion and no correction, the islands region, the clock's gain, unused-island strays and the Information Sphere's writes moved by x1.6 to x2.8, while molecule-only readings held within 3 %; that is why the correction is applied. Intake accepts conversion down to 98%, so up to twice that shift is possible. The correction models one error only: unconverted unmethylated cytosines read as methylated (a one-direction error). It does not model over-conversion of methylated cytosines, position-specific errors or CpH methylation, which are separate quantities; a two-direction error model is not tested. For the site levels, q_s comes from a true non-conversion count (unconverted non-CpG cytosines or an unmethylated spike-in) and is not applied when the input carries none (a .pat file carries none). One path still differs: the Information Sphere's writes correction takes its sample rate from marks at islands no reference cell writes, which assumes those islands are truly unwritten and so would remove part of the stray writing that row [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](#row-k21) reads; this is open work (WRITES-CONV-ISLAND-Q). The map is linear: it sends a reading equal to the sample's own rate q_s to q_ref and a reading of 1 to 1, which assumes non-conversion adds to every reading as one offset in one direction.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a05"></a>
### Bisulfite non-conversion rate (CpH, lambda spike-in)

**Basis:** MEASURED

**Read against.** CALIBRATION: Measures run-specific bisulfite conversion failure, a laboratory/chemistry calibration, not IAM's Law.

**Question.** What fraction of cytosines known to carry no methylation are nonetheless called methylated because bisulfite conversion failed to turn them into thymine?

**Purpose.** Measures the bisulfite non-conversion rate from CpH calls or a lambda spike-in, so false methylation calls from incomplete conversion are flagged or corrected before any CpG, PMD or entropy reading is trusted.

**Equation.** `conv_fail = methylated calls at CpH / CpH calls (or at the lambda spike-in)`

**What it does.** Bisulfite chemistry should convert every unmethylated cytosine to thymine, so a C call survives only where a cytosine was truly methylated or where conversion simply failed. CpH sites are used because mammalian DNA methylation is overwhelmingly a CpG phenomenon, making CHH/CHG calls a close stand-in for a true-negative population, while the lambda spike-in gives a cleaner reading because it is unmethylated everywhere and so is not inflated by the real non-CpG methylation seen in neurons and progenitor cells. This conversion-failure rate is the meter used to flag or correct false methylation calls before any CpG methylation, PMD, or entropy reading is trusted downstream.

**IAM's Law used.** none: this is a bisulfite-conversion chemistry QC meter internal to library prep and sequencing, not a reading on IAM's Law; it carries no M, EPS_LAW, domain looseness, or reference-level term from the law module

**Why it is built this way.** Bisulfite converts every unmethylated cytosine to thymine, so a surviving C call is either a true methylation mark or a conversion failure; to separate the two you need a population you already know is unmethylated. Genome-wide CpH is used because mammalian methylation concentrates at CpG, so CHH/CHG calls are a large, free, close-to-true-negative population - the trade-off, carried in this row's own text, is that real non-CpG methylation in neurons and progenitor cells can inflate it. The lambda spike-in corrects that: it is unmethylated at every cytosine, so any C call there is unambiguously a conversion failure, not biology. The read filters (mapping quality 10, no duplicates or secondary/supplementary alignments, at least 50 aligned bases) are measurement choices, not law: the length guard specifically keeps short genomic fragments that mis-align onto the small lambda genome from posing as spike-in reads and corrupting the true-negative tally. None of this touches IAM's Law - it is laboratory chemistry (a transformer-ratio error of the conversion step itself), not a prediction DG_ATP, M or domain looseness could supply; conflating the two would let a bad run's chemistry masquerade as a biological finding.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A05](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a05).

**What is new against the field.** Reading non-conversion from genome-wide CpH calls or from an unmethylated lambda spike-in is the field's own established QC: ENCODE's WGBS standards set a conversion floor, and Lister et al. 2009 established both the CpH and spike-in routes that remain routine (Bismark, bwa-meth and their M-bias reports handle the aligned-read side of this). This row's code does not claim a new chemistry or a new statistic; it already does what the field does. What it adds is placement: conv_fail and conv_fail_lambda are carried as named keys inside the same per-molecule counting pass that also produces the steady-state maintenance error, loose share, substitution rate and end-damage meter, so one pass of the counter yields every QC number together; and the spike-in reading adds its own alignment-length and mapping-quality filters specifically to keep short, mis-aligned genomic fragments from posing as lambda reads. No claim is made that this combination is unpublished; the field notes do not mark it as searched.

**In power-system terms.** *meter zero check on a de-energized input* (same job). A meter connected to an input known to be dead should read zero; whatever it shows is the meter's own offset. CpH sites and the lambda spike-in should carry no marks, so the marks found there are the chemistry's false marks, measured and taken out before any CpG reading is trusted.

**Other inputs.** aligned sequencing reads (BAM) processed by stage_q2_selfref.py; genome-wide CHH/CHG cytosine calls (this row); lambda spike-in contig identities and per-read cytosine calls on reads with >=50 aligned bases (this row); chain keys iam_a.count.conv_fail and iam_a.count.conv_fail_lambda

**Why it is measured, not derived.** This is a transformer-ratio error of the bisulfite conversion step itself: it reflects how completely a given sequencing run's chemistry converted unmethylated cytosines, which is a calibration of the laboratory/run and a property of that sample's reads (or its spike-in control), not a quantity IAM's Law (built from DG_ATP, M, and domain looseness) can supply.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q2_selfref.py)

**What it produces.** [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [Non-conversion rate (CpH)](HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail); [Non-conversion on the lambda spike-in](HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail-lambda); [Steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-held-err); [Steady-state maintenance errors counted](HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted); [The law's expected steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error); [Measured steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error); [Mixture check for maintenance](HB_6_everything_iamcell_reports.md#res-maintenance-mixture); [Operating range half-width](HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln); [Per cell](HB_6_everything_iamcell_reports.md#res-maintenance-per-cell); [Error on the log scale](HB_6_everything_iamcell_reports.md#res-maintenance-se-ln); [Single-layout reading](HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading).

**Credit.** References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514.

**Beware.** CpH calls can be inflated by true non-CpG methylation in neurons and progenitor cells; the lambda spike-in is the cleaner reading when the library carries it.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a06"></a>
### Sequencing T>C error rate

**Basis:** MEASURED

**Read against.** CALIBRATION: Per-run instrument/basecaller miscall rate, measured directly, not derived from IAM's Law.

**Question.** What fraction of base-calls at reference-T positions are mistakenly recorded as C by the sequencer/basecaller itself, independent of bisulfite conversion, and so would falsely mimic a methylated CpG call?

**Purpose.** Measures the sequencer's own T>C miscall rate at reference-T positions, the instrument noise floor that would otherwise mimic a methylated CpG call.

**Equation.** `tc_err = T>C base-call error per read position`  
*Symbols:* {'tc_err': 'T>C base-call error rate (the meter reading)', 'T>C substitutions': 'count of read positions where the reference base is T but the sequencer records C', 'T calls': 'total read positions aligned to a reference T, as recorded with their base quality'}

**What it does.** In bisulfite sequencing a surviving methylated cytosine reads as C while an unmethylated, converted cytosine reads as T, so the whole method depends on trusting C versus T calls. This meter isolates the sequencer's own T>C miscall rate at non-bisulfite-convertible, reference-T positions, giving the instrument noise floor that would otherwise masquerade as a false methylated CpG mark. It has to be known and subtracted before any maintenance-methylation (DNMT1) or de novo methylation (DNMT3A/B) signal, or any downstream entropy/epipolymorphism reading, can be trusted.

**IAM's Law used.** none: this is an instrument noise-floor meter read directly off BAM reads, not a reading of IAM's Law; it is a pre-correction calibration applied before any law-level quantity (reference level, stray rate, domain looseness) is computed from the cleaned methylation calls.

**Why it is built this way.** tc_err is a measurement choice, not a law quantity: the row's own law_use says none, and no equation in IAM's Law predicts an instrument's miscall rate, so it has to be read off each run's own reads. Reference A/T positions are chosen because they are chemically inert to bisulfite conversion: a true T stays T and a true A stays A regardless of any cytosine's methylation state, so a C read where a T was expected isolates the sequencer's own substitution error from the conversion chemistry and from biology. Restricting the tally to the T>C/A>G direction, rather than every substitution, isolates the one miscall that can fake a held mark; the general A/T mismatch rate is kept beside it for comparison, not instead of it. The quality filter at 20 excludes low-confidence calls from the meter itself, so the meter reads a systematic platform bias rather than generic noise. Skipping this isolation would let a platform's intrinsic T>C bias be folded into the steady-state maintenance error and misread as a methylation signal.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A06](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a06).

**What is new against the field.** The field already reads sequencing substitution error from bisulfite-invariant or non-polymorphic positions as routine QC: the conversion rate itself is read from non-CpG cytosines or a lambda spike-in (Lister et al. 2009; ENCODE WGBS standards; BCREval, Zhou et al. 2019), and base-level mismatch and positional bias are read with tools such as Bismark's M-bias report, MethylDackel's mbias and the BSmooth M-bias method (Hansen et al. 2012). Reading a platform's mismatch rate at reference-invariant positions as a calibration statistic sits in that same family. What this row's code adds is narrower: it isolates specifically the one substitution direction that can fake a methylated call, T>C on the top strand and its complement A>G on the bottom, at a quality threshold, as its own number carried beside the conversion-failure rate and the general substitution rate into the Q2 counting block, meant to be subtracted before the steady-state maintenance error, loose share or any reading from IAM's Law is computed. This is a refinement of established bisulfite QC practice, not a new measurement concept.

**In power-system terms.** *meter accuracy class (the instrument's own noise floor)* (same job). Every meter has a stated error of its own that a reading must clear before it is believed. The sequencer's T-to-C miscall rate is that floor for the methylation meter: a miscall looks like a mark, so its rate is known before marks are counted.

**Other inputs.** BAM-aligned sequencing reads, reference base identity at each position, recorded base quality scores, from sequencing samples processed by stage_q2_selfref.py (read tally, tc_err); calibration id cal:this row.

**Why it is measured, not derived.** tc_err is a property of a particular sequencing run's instrument and basecaller (its intrinsic substitution error at non-bisulfite-convertible positions), not a quantity the law can predict; it must be measured directly from each run's reads and treated as a per-platform/per-run calibration.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q2_selfref.py)

**What it produces.** [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [Sequencer T>C miscall rate](HB_6_everything_iamcell_reports.md#res-maintenance-count-tc-err); [Steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-held-err); [Steady-state maintenance errors counted](HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted); [The law's expected steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error); [Measured steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error); [Mixture check for maintenance](HB_6_everything_iamcell_reports.md#res-maintenance-mixture); [Operating range half-width](HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln); [Per cell](HB_6_everything_iamcell_reports.md#res-maintenance-per-cell); [Error on the log scale](HB_6_everything_iamcell_reports.md#res-maintenance-se-ln); [Single-layout reading](HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading); [The reference used](HB_6_everything_iamcell_reports.md#res-reference).

**Credit.** References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6.

**Beware.** Must be known and subtracted before maintenance or de novo methylation signals are read; it is per run and per basecaller, so it does not carry over between runs. The rate is read at reference-T positions (base quality 20 or more) and stands in for the miscall that can turn a converted CpG back into a C; base-call error depends on quality, cycle and sequence context, and that the stand-in holds in CpG context is not tested.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a07"></a>
### Islands meter (library false-call floor)

**Basis:** MEASURED

**Read against.** CALIBRATION: Measures library's own false-mark rate (conversion/mapping error), cross-checked via lambda spike-in control, not law-derived.

**Question.** At CpG islands that no reference cell type in the atlas ever methylates, what fraction of calls still come back methylated, and so what is this library's own false-mark rate at CpGs?

**Purpose.** Reads the library's own false-methylation floor at CpG islands that no atlas cell type methylates, so incomplete conversion, mapping error and DNA damage can be corrected before a sample is compared with the law's reference level.

**Equation.** `u_islands = methylated calls / calls at islands no reference type methylates; slope 1.01 on the meter, intercept 0.0001`

**What it does.** This meter treats CpG islands that every cell type in the atlas leaves unmethylated as a zero reference: since true DNA methylation there should be ~0, any methylated call recorded is not a biological mark but incomplete bisulfite conversion, mapping error, or DNA damage. Reading this rate directly on the islands gives the library's own false-call floor at CpGs, so it can be subtracted or corrected for before any sample's methylation calls are compared against the law's reference level. The calibration line against planted non-conversion lets this in-sample reading be cross-checked rather than taken on faith.

**IAM's Law used.** none: this is a per-library technical floor read directly off CpG islands with ~0 true methylation across the atlas's reference cell types; it is a conversion-efficiency/mapping-error calibration of the sequencing run, not a quantity IAM's Law (M, EPS_LAW, or the domain functions) produces.

**Why it is built this way.** Islands the reference atlas marks bare in every cell type have essentially no true methylation to read, so any methylated call recorded there is, by construction, not biology but incomplete bisulfite conversion, mapping error, or DNA damage - a measurement choice, not something IAM's Law computes (hence no law piece sets this row's value). Building the never-marked set live from the atlas's own current cell-type classes, rather than from a fixed list, keeps the floor pure: if a cell type is added or reclassified, an island that turns out to be marked somewhere drops out automatically, so real biological hypermethylation (for example island gain in disease) is never folded into the technical floor. Cross-checking the in-sample reading against an independent calibration line (slope and intercept from a lambda spike-in non-conversion control) lets a wrong or drifting island-based estimate be caught rather than trusted alone. Without either step, a sample's own non-conversion or mapping-error rate would be inseparable from true hypermethylation at normally silent CpGs, over- or under-correcting the levels compared with the law's reference point.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A07](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a07).

**What is new against the field.** The field already reads a library's own non-conversion/mapping-error floor from an exogenous control - a lambda spike-in with no true methylation (credited: Lister et al. 2009; BCREval, Zhou et al. 2019) - and the chain's own calibration line against that control does the same job this row claims nothing new for. What this row adds is reading the same kind of floor from real genomic CpGs rather than a spike-in: CpG islands the reference atlas's own cell types all leave unmethylated, defined live from the atlas's current classification rather than a fixed list, counted at the sample's own chemistry and genomic context rather than an added sequence. It is also wired to feed directly into the sample's own laboratory correction and is read a second time, on the same CpGs, against the law's own stray level, so the technical floor and the per-sample departure reading share one address book rather than two unrelated QC steps. The lambda spike-in line remains the independent cross-check, not something this reading replaces.

**In power-system terms.** *instrument transformer error check on a dead bus; Instrument transformer error check on a dead bus* (analogy). The islands meter reads marks gained where DNA is always unmarked, like reading a meter on a bus that should be dead: anything it shows is the meter's own error.

**Other inputs.** slope 1.01 and intercept 0.0001 from PHY-093 planted non-conversion (lambda spike-in) controls; list of 'unused islands' (unmethylated in every reference atlas cell type) from Runtime Matrices/Seq_Atlas/law_sphere/unused_islands_v1.json; raw methylated/unmethylated call counts from the bisulfite-sequencing pipeline read at stage_bare_side.py::read, corrected at stage_conv_corr.py.

**Why it is measured, not derived.** This is a calibration of the particular sequencing library and chemistry run (bisulfite conversion completeness, mapping and damage error for this sample), not a fact IAM's Law supplies; the law gives the reference level and the spread of held/unmethylated CpGs around it, not an individual run's own false-mark rate at CpGs.

**What it produces.** [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [The run's false-call meter](HB_6_everything_iamcell_reports.md#res-maintenance-count-meter); [Steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-held-err); [Steady-state maintenance errors counted](HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted); [The law's expected steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error); [Measured steady-state maintenance error](HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error); [Mixture check for maintenance](HB_6_everything_iamcell_reports.md#res-maintenance-mixture); [Operating range half-width](HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln); [Per cell](HB_6_everything_iamcell_reports.md#res-maintenance-per-cell); [Error on the log scale](HB_6_everything_iamcell_reports.md#res-maintenance-se-ln); [Single-layout reading](HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading); [Islands steady-state maintenance error and gain (islands meter)](HB_6_everything_iamcell_reports.md#res-maintenance-sites-islands); [Stray writing at never-marked islands](HB_6_everything_iamcell_reports.md#res-never-marked-islands); [Islands meter beside](HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside); [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where); [Pixels tested](HB_6_everything_iamcell_reports.md#res-where-pixels); [Variant check of each place](HB_6_everything_iamcell_reports.md#res-where-variant-check).

**Credit.** Conversion QC as in BCREval, BMC Bioinformatics (2019), doi:10.1186/s12859-019-3334-z; unmethylated lambda spike-in as a non-conversion control.

**Beware.** A cell type missing from the atlas could methylate an island the atlas treats as never methylated. The meter reads planted non-conversion correctly. Its correction applies to levels; readings that count gains moved up to x2.77 when read without it. No planted check yet covers this correction. The calibration line (slope 1.01, intercept 0.0001) comes from planted non-conversion, not from a physical lambda spike-in; its interval and the number of planted points are not stated here.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k07"></a>
### Pile-up mask

**Basis:** RULE

**Read against.** STATISTICS: Threshold is sample's own median depth × PILEUP_X, a counting/noise convention, not Law module or calibration.

**Question.** Which units in a sequencing sample show depth pile-ups so inflated that their calls cannot represent a single CpG locus, and must be withheld from the metering set?

**Purpose.** Withholds from the metering set any unit whose calls run more than ten times the sample's own median depth, since such pile-ups come from repeats or collapsed regions and do not stand for a single CpG locus.

**Equation.** `mask(unit) = TRUE if calls(unit) > PILEUP_X * median(calls per unit, sample); PILEUP_X = 10`  
*Symbols:* calls(unit) = calls per unit, median(calls per unit, sample) = that sample's per-unit median depth, PILEUP_X = pile-up multiplier threshold (10)

**What it does.** In bisulfite sequencing, repeats and collapsed regions of the genome pull reads from many places onto one mapped unit, so its calls no longer stand for a single CpG locus. Flagging any unit whose calls run far above the sample's own median depth catches these mis-mapped pile-ups before they enter the metering set, so a methylation or demethylation read at that address is not mistaken for a true single-locus measurement.

**IAM's Law used.** none: this is a sequencing-depth/mapping quality rule that screens which units are even eligible to be metered; it does not call any derived constant or law function.

**Why it is built this way.** The threshold is set against the sample's own median depth, not a fixed genome-wide blacklist, because sequencing depth varies library to library and run to run; a fixed cutoff would under-flag a shallow library's pile-ups and over-flag a deep library's ordinary units. Using the median rather than the mean keeps one extreme outlier unit from shifting the reference depth that other units are compared to. Excluding zero-call units from the median avoids a degenerate reference when much of the sample has no coverage. The multiplier, 10, is a fixed rule threshold, not a law-derived quantity: the physical reason the rule exists at all is that repeats and collapsed genomic regions pull reads from many loci onto one mapped unit, so that unit's calls no longer represent a single CpG, and every downstream read (steady-state maintenance error, bare score, exact-expectation ratio, entropy) would mistake a many-locus average for a single-locus measurement if such units stayed in the metering set. Without the mask, these mixed-locus units would bias the maintenance error rate and the law comparisons with no readable flag.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K07](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k07).

**What is new against the field.** The field already masks mapping and signal artifacts: the ENCODE blacklist (Amemiya et al. 2019) withholds fixed, pre-identified high-signal genomic regions, and masking sex chromosomes or SNP-disrupted probes is likewise standard practice. This row's mask is a different kind of rule: instead of a static list of known-bad coordinates drawn from other samples, it computes, per sample, each unit's own calls against that same sample's own median calls-per-unit, and flags any unit whose depth runs past a fixed multiple (10x) of that sample's own distribution. It catches pile-ups specific to a library's own mapping behavior, including ones a blacklist built from other samples would miss, at the cost of depending on that sample having a stable median to compare against. The row calls no derived law quantity; the addition is the per-sample, self-referential depth rule, not a claim of priority over the established blacklist approach.

**In power-system terms.** *reasonability (limit) check on telemetry* (same job). A point reporting far outside any physically possible value is set aside rather than fed to the estimator. A unit with more than ten times the sample's median calls is a pile-up from repeats or collapsed regions, not one CpG, and is withheld from metering.

**Other inputs.** PILEUP_X = 10 (c11, fixed rule threshold); the sample's own median calls-per-unit (computed per sequencing sample, not a law constant)

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_law_sphere.py)

**Credit.** Masking of anomalous high-signal regions: Amemiya, Kundaje and Boyle, Scientific Reports 9, 9354 (2019), PMID 31249361 (the ENCODE Blacklist); IAM's mask is computed from each sample's own depth.

**Beware.** Repeat-rich and collapsed regions are masked, so CpGs there are not read; in very low-depth cfDNA libraries the median depth is small and the mask threshold sits low. The tenfold threshold is fixed in the code; how the readings move with it (for example at 5x and 20x) is not reported. Calls stacked at one unit are counted as reads, not as distinct source molecules, and the mask does not separate position bias from fragment length or sequence context. A shipped, frozen mask list for the reference genome is not used: the mask is computed from each sample's own depth.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a08"></a>
### M-bias / read-end damage

**Basis:** MEASURED

**Read against.** STATISTICS: Fixed-threshold comparison of lone-loss rates at two positions; a counting/noise convention, not law-derived or calibration.

**Question.** Does bisulfite-conversion and end-repair chemistry inflate apparent lone (unmethylated) calls near the ends of sequenced molecules, making this library a noisy meter rather than a usable reference?

**Purpose.** Compares lone unmethylated calls at molecule ends with those further in, catching end-repair and over-conversion artifacts that mimic demethylation, so a damaged library is still read but never trusted as a reference library.

**Equation.** `end_damage = lone-loss rate 1-2 calls from a molecule end minus that 4-6 calls in`

**What it does.** End repair and over-conversion during bisulfite sequencing library prep can manufacture false stray (unmethylated) calls right at molecule ends, mimicking methylation loss where none occurred. By comparing the lone-loss rate in the outermost 1-2 calls against the same rate 4-6 calls in on the same held molecules, this meter catches that artifact before it contaminates any CpG-level methylation or entropy reading. A library exceeding the threshold is still read and scored, but it is never trusted as a reference library. The threshold (0.002) is a chosen setting, not a law constant: it was set on 18 sorted reference libraries from three laboratories and is held in stage_q2_selfref.py as METER_END_MAX.

**IAM's Law used.** This is a library/instrument QC meter, not a law reading. It checks for a read-end chemistry artifact, not a quantity generated by M, EPS_LAW, or the law. Constants used here come from stage_law_constants.py, computed from the law's measured inputs; changes to these constants are made in that file and the chain's checks are rerun.

**Why it is built this way.** This is a measurement choice, not a law-derived one: the law supplies reference levels and held/stray statistics for CpGs by domain looseness and a cell's loose share, but it has no term for where bisulfite-conversion or end-repair chemistry corrupts calls near a molecule's physical terminus, that is a property of library preparation and sequencing platform, not of the encoding surface the law describes. Comparing the lone-loss rate at 1-2 calls from the end against 4-6 calls isolates a positional artifact from a true loss rate, because both numbers come from the same held molecules and the same isolated-loss definition used for the held-error reading itself; the only thing that differs between the two distances is proximity to the cut end. Pooling everything 6 calls or farther into one bin keeps the far-side rate from running out of counts on shorter molecules. The threshold is fixed from a calibration record across multiple sorted libraries and laboratories rather than fit to the sample at hand, because the question asked is whether this library's own chemistry can be trusted as a reference, not whether this sample differs from one. Without the check, end-repair or over-conversion artifacts (worst in short cfDNA fragments) could pass as real de novo demethylation. The law's constants are computed from its measured inputs and live in stage_law_constants.py; changes to them are made there, after which the chain's checks are rerun.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A08](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a08).

**What is new against the field.** The field already performs this diagnostic: M-bias plots and trimming (Hansen et al. 2012, BSmooth; the Bismark M-bias report; MethylDackel's mbias) chart methylation or conversion rates by position along the read so an analyst can see and trim damaged ends before calling. This row's addition is not a new phenomenon but a different delivery: instead of a plot for visual inspection, it is a single automatic number computed on the sample's own held molecules, using the same isolated-loss definition and the same molecule population as the held-error reading, that compares the lone-unmethylated-call rate at the outermost one-to-two calls against the rate four-to-six calls in and turns the result into a fixed pass or flag label carried inside the sample's own record. The library is still read and scored whichever way it falls; what is added is that the flag travels with the data as a standing reason never to trust a flagged library as a reference, rather than being left to a person inspecting a separate plot.

**In power-system terms.** *Excess failures at line terminals against the mid-span rate.* (no counterpart; analogy)

**Other inputs.** METER_END_MAX = 0.002 (fixed flag threshold, from calibration record); call-position windows (1-2 calls from end vs 4-6 calls in), from the decoder's binning convention, not from the law module

**Why it is measured, not derived.** End-repair fill-in and bisulfite over-conversion near molecule termini are artifacts of the sequencing library preparation chemistry and platform, not a quantity produced by IAM's Law; the law gives reference levels and held/stray statistics for CpGs, but it has no term for where a library's own chemistry corrupts calls near a molecule's physical end. This is a property of the sample/library preparation, flagged by a fixed rule threshold, not something M or EPS_LAW can supply.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q2_selfref.py)

**What it produces.** [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [Molecule-end damage](HB_6_everything_iamcell_reports.md#res-maintenance-count-end-damage).

**Credit.** M-bias (read-position bias in bisulfite libraries): Hansen et al., Genome Biology 13, R83 (2012), PMID 23034175.

**Beware.** No planted check yet covers read-end damage directly: short cfDNA fragments put a large share of calls near molecule ends, where this artifact concentrates; a library above the end-damage threshold is scored but must not serve as a reference.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k09"></a>
### Variant guard (common-variant CpG mask)

**Basis:** RULE

**Read against.** NONE: reason: Plain membership check against a SNP/CpG catalog, not a law-module scale or calibration; no law pieces used.

**Question.** At a given locator place, does a common genetic variant destroy or create the CpG itself, so that an apparent change in methylation there is genetics rather than a true methylation event?

**Purpose.** Checks every locator place against a catalog of common variants that destroy or create a CpG and marks hits as probable variants (or drops them), so genetics is not read as a methylation change in deconvolution or scoring.

**Equation.** `flag(place) = probable_variant  if place in variant_cpg_mask_v1 (common SNP disrupts or creates CpG); else place passes through unflagged to locator/law scoring. Optional: full_mask -> drop(place) for all place in variant_cpg_mask_v1.`  
*Symbols:* place = genomic coordinate of a candidate CpG locator site; variant_cpg_mask_v1 = pre-built catalog of common-variant CpG positions (SNP destroys or creates a CpG); probable_variant = flag attached to a place that sits on a cataloged variant; full mask = stricter option that removes all such places outright rather than flagging them

**What it does.** A CpG dinucleotide can be wiped out or newly created by a common SNP sitting under it, which then looks like a sudden loss or gain of methylation across people carrying that allele even though nothing happened to maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, or TET demethylation at that site. The variant guard checks every locator place against a catalog of such common-variant CpGs and marks hits probable_variant, with a full-mask option to drop them entirely, so genetic artifacts are not folded into methylation entropy, epipolymorphism, or deconvolution scoring as if they were real methylation change.

**IAM's Law used.** none: this is a genome/annotation fact check against an external variant catalog; IAM's Law scores the holding/writing performance at a CpG that exists, it cannot determine whether a CpG exists at a given genomic position in a given person's genome.

**Why it is built this way.** A SNP under a CpG removes or creates the dinucleotide itself, so every molecule carrying that allele reads a loss or gain at exactly that base through bisulfite conversion, while a true methylation change is a maintenance, de novo-writing or TET-erasure process that spreads more evenly across a place's CpGs and across molecules. variant_check's test (one or two CpGs carrying most of a place's changed calls, each on a high share of covering molecules) targets that distinction directly from the sample's own reads, because a documented case showed a donor-specific variant can pass a common-variant catalog, since it is not common, yet still read as a sharp single-CpG loss; a catalog alone would have missed it. The 60%/35% cut points are operational, set from that case, not derived from IAM's Law, which cannot know whether a CpG exists at a given base in a given genome. The separate catalog mask in Stage Q2 removes masked CpGs from the chances denominator rather than dropping the molecule, so a flagged position still serves as a neighbor for its unmasked neighbors' isolated-loss counts. Without either check, a static sequence difference would be scored and reported as a methylation event, inflating false-discovery-controlled calls with changes that are genetics, not writing.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K09](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k09).

**What is new against the field.** The common-variant CpG guard applies a pre-built list of common-variant CpGs as a mask (Bis-SNP, Liu et al. 2012; BISCUIT; dbSNP common-variant masks), implemented in this chain by stage_q2_selfref.py's load_variant_mask, which excludes listed positions from Stage Q2's isolated held-error count. stage_where.py's variant_check adds a read-level test, run on named places, that does not depend on a CpG appearing in any list: it reads the sample's own molecules at each called place and distinguishes a variant's signature (nearly all of a place's changed calls concentrated at one or two CpGs, each changed on most of the molecules covering it) from a spread methylation change, catching donor-specific variants a common-variant list would miss. One case: a homozygous variant at a single CpG read as a loss passed the common-variant mask and was only caught by this concentration test. A per-CpG concentration check, or reading the sample's own variants, alongside the list, is covered by stage_where.py's variant_check, which runs only on named places, not genome-wide.

**In power-system terms.** *topology processing (configuration known before states are estimated)* (same job). The estimator first builds the network's configuration from breaker statuses so a configuration difference is not read as a change of state. A common genetic variant that destroys or creates a CpG is a configuration difference in the DNA itself; the guard marks it so genetics is not read as a change in writing.

**Other inputs.** common-variant CpG catalog packaged as Runtime Matrices/Variant_Mask/variant_cpg_mask_v1.npz; locator place coordinates from the atlas; no law constants are used in this check. The catalog: UCSC's hg19 table snp151Common (dbSNP build 151; UCSC's common set, variants with a minor allele frequency of at least 1 % that map to one place in the genome), single-base variants only (class 'single'); a CpG is masked when its C or its G is such a variant. Built by Runtime Matrices/Variant_Mask/build_variant_mask.py from snp151Common.txt.gz (hgdownload.soe.ucsc.edu/goldenPath/hg19/database/) and the hg19 CpG dictionary (CpG.bed.gz, 28,217,448 CpGs) of the repository's index release. Variants without frequency data and a person's own rare variants are not in the mask.

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_where.py), [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q2_selfref.py)

**Credit.** References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x.

**Beware.** No planted check yet covers a loss place caused by a donor's own homozygous C>T variant at a single CpG, which bisulfite reads as a lost mark. The mask covers common variants only. Check per-CpG counts when one CpG carries most of a place's errors.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a10"></a>
### Split-half reproducibility (noise-corrected)

**Basis:** STATISTICS

**Read against.** STATISTICS: Compared against counting (shot-noise) floor, a statistical convention, not a law/calibration reference.

**Question.** When the bisulfite sequencing file's reads are split into two independent halves, do their per-CpG methylation call-outs agree with each other once the counting (shot-noise) floor set by read depth is subtracted out?

**Purpose.** Splits a file's reads into two independent halves and compares their per-CpG methylation estimates against the counting floor set by depth, telling whether apparent CpG-to-CpG variation exceeds read-depth noise.

**Equation.** `halves = (mean square difference of the two read halves) / (its counting floor)`

**What it does.** Each sequencing file is split into two independently read halves (analogous to a half-mission split), and the per-CpG methylation estimates from the two halves are compared. Dividing their mean square difference by the counting floor tests whether the file's apparent CpG-to-CpG variation is just finite-read-depth noise or whether it exceeds that floor (halves_excess), which would flag real heterogeneity in methylation entropy or epipolymorphism across the sample rather than sequencing noise. It is a reproducibility check on the raw read-out, done before any deconvolution or law scoring is applied.

**IAM's Law used.** none: this is a split-half noise-floor statistic on the raw sequencing read-out (the field's version of the CMB split-half / half-mission null test), not a reading of IAM's Law; it never calls M, EPS_LAW, Q_CELL or any LND/E/STRAY function

**Why it is built this way.** Splitting a file's own reads into two independent halves and differencing them is a measurement choice, not a law prediction: it isolates the part of CpG-to-CpG variation that is just finite read depth (shot noise) from the part that might be genuine heterogeneity (entropy, epipolymorphism), and it does so on the raw read-out, before any law scoring or deconvolution could bias the comparison. The counting floor is built from each half's own depth so the comparison is self-normalizing: a thinly covered unit is judged against its own wider floor, not a fixed threshold. The angle-transform distance (the same one used for the angle to the law) is used instead of a raw difference because it stabilizes the variance of a proportion near 0 or 1, where a plain difference would understate the noise and overcall an excess. Subtracting the floor in quadrature for halves_excess keeps only the part of the squared spread a counting-noise model cannot explain, rather than conflating the two.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A10](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a10).

**What is new against the field.** The field already runs split-sample reproducibility checks on sequencing read-outs (ENCODE WGBS QC conventions), and cosmology's half-mission/split-half null test (Planck Collaboration 2020) is the named source method: split the data in two, keep only noise in the difference, and measure the noise floor from the data themselves. This row applies that same split-half logic to one sample's own sequencing reads (the file's own two independently read halves, compared per CpG island or 50-CpG block, or per CpG pixel in the v3 path) rather than to donor halves pooled across a reference atlas, which is what the method-family record credits at the atlas-construction rows. What this row adds is doing the comparison with a variance-stabilizing angle distance rather than a raw level difference, dividing out each unit's own depth-dependent counting floor rather than a single fixed threshold, and reporting the excess over that floor (halves_excess) in quadrature, all on the raw read-out, before any law scoring or deconvolution is applied to the sample.

**In power-system terms.** *main meter against check meter* (same job). Revenue metering installs a check meter beside the main meter and compares their difference with what their accuracy classes allow. Splitting one file's reads into two halves gives two independent meters on the same CpGs; a difference larger than the counting floor is real variation, a smaller one is metering noise.

**Other inputs.** mean square difference between the two read halves (computed from the file's own CpG read-outs, cal:[Copy overdispersion (read-half phi)](#row-k24), cal:[Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](#row-k25)); counting floor from expected shot noise at the file's read depth (in:NOISE_MAP_2); no law constants used

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_law_sphere.py)

**What it produces.** [The Information Sphere](HB_6_everything_iamcell_reports.md#res-law-sphere); [Chromosomes read](HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes); [E_hold](HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold); [Read halves (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-halves); [Read halves agreement](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves).

**Credit.** Split-half / half-mission null test method, from CMB map validation (cosmology). References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x.

**Beware.** At low depth the counting floor dominates and the test has little power; an excess over the floor flags real heterogeneity or a technical issue that needs a re-check, not a conclusion. The two halves are splits of one file's reads, so they can share source molecules (copies of one molecule may fall in both halves); the statistic then measures technical agreement, not independent replicates. Its counting floor uses the level pooled from the same calls, the finite-sample point stated in row [Copy overdispersion (read-half phi)](#row-k24). Identical readings across aligner versions, reference builds and thread counts have not been shown.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a11"></a>
### Laboratory term (instrument calibration to the law)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Measured-by-role factor from a lab's own reference libraries, used to align readings to IAM's Law scale.

**Question.** By what fixed factor does a given sequencing laboratory's methylation readings sit off IAM's Law scale, so that its CpG methylation calls can be placed on the same reading as every other laboratory before scoring?

**Purpose.** Places each sequencing laboratory's methylation readings on IAM's Law scale with one fixed calibration term per laboratory, the same for every cell type it measures, so cfDNA deconvolution output and each cell's score are read against the same law whichever laboratory produced the data.

**Equation.** `T_lab = a laboratory's median maintenance reading on its own reference libraries, read on the law's scale through the counter's exact expectation with the per-site held error (per-call loss = eps; the counter's (1 - eps)^2 for two held neighbors is in the expectation). Atlas laboratory: ATLAS_TERM_LAW = 1 on held calls (measured 0.992, 95 % 0.975 to 1.013: one library per atlas cell type, 73 types, each read as its own type on Atlas_IAMCell v3 through the counter's exact expectation on held-only molecules, every call at a CpG the cell holds; the earlier 0.919 was the ratio on all molecules, pulled down by the expectation's model of non-held calls). Superseded readings of the same laboratory (earlier expectations or fewer libraries): 1 (residual 0.998 on 132 libraries), 1.109 (per-CpG form), 0.9114 (per-call conversion), 1.128 held and 1.046 levels (per-CpG form). Every other laboratory: one measured term on the law's scale, read the same way; it is never tested against the atlas's own median, from which the atlas term is taken.`

**What it does.** Every laboratory's library preparation, bisulfite conversion, sequencing depth, and choice of reference libraries read a fixed factor off IAM's Law scale, independent of the biology in any one sample. T_lab is that factor: it is estimated once from a laboratory's own reference libraries and then divided out of every sample's reading from that laboratory, so that maintenance-methylation holds, de novo CpG writing, PMD depth, cfDNA deconvolution output, and methylation entropy or epipolymorphism scores are all compared against the same law reading no matter which laboratory generated the bisulfite sequencing.

**IAM's Law used.** Calls **Reference maintenance error per methylated CpG** (`EPS_LAW`); **Retention energy of a methylated CpG** (`E_HOLD`); **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`); **Maintenance error rate on the law (control-free)** (`A_CONTROL_FREE`).

**Why it is built this way.** EPS_LAW is derived purely from M = delta-G(ATP) / (N_A k_B T_cell), the ATP's push against thermal kicks; nothing in that derivation can know how a particular laboratory converts, prepares, sequences or calls its libraries. The law fixes the physical reference point; a laboratory's protocol is a property of that laboratory, not of the cell, so it is measured once, by role, from the laboratory's own reference libraries, and divided out before any reading is scored. The term enters multiplicatively, through EPS_LAB, only on the held axis, because that is where it was measured; it is not applied to the writer's selection step or to the retention energy, which stand on M alone. Leaving it unmeasured, or applying it everywhere instead of only where it was read, would let a laboratory's systematic offset in conversion, depth or calling pass for biology, so every held-side reading would track the laboratory rather than the cell, and no two laboratories' readings could be placed on one scale. Read on all molecules rather than held calls only, the same atlas libraries give 0.919 to 0.925: that number also carries the expectation's model of the non-held calls inside held molecules, which treats calls on one molecule as independent, while real calls on a molecule hang together. The term is therefore measured on held calls, where the law's steady-state maintenance error is the whole model.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A11](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a11).

**What is new against the field.** The field corrects each library for known assay artifacts, for example the non-conversion correction (ML - r)/(1 - r) (Lister et al. 2009) and the ENCODE conversion floor, and removes batch effects between laboratories by comparing samples with each other. This row calibrates a laboratory once, by role, against a reference point derived from the ATP free energy and the cell's temperature rather than against other samples, and applies that one term as a pure divisor on the held axis. Calibrating an instrument is not new; the derived reference it is calibrated to, and the use of one number for every cell type of that laboratory, are the addition.

Against batch correction: the field's standard (ComBat and its methylation forms such as ComBat-met; Johnson et al. 2007; Wang et al. 2025) estimates an additive and a multiplicative effect for every CpG and every batch, from the study's own samples, and pulls batches toward their common average; it is refit when a batch is added (iComBat, 2025, exists for that), and under unbalanced designs it can create false positive differences (Price and Robinson 2018; Zindler et al. 2020). IAMCell carries ONE number per laboratory, measured once on that laboratory's own libraries, against a fixed scale from the law; adding a sample or a study changes nothing; and one number shared by every cell type and site cannot fit a cell-specific change, so a laboratory that needed different corrections by cell type would show it as a failed calibration rather than hide it. The atlas laboratory's own term is measured once (1 on held calls; 0.992 measured on held-only molecules) and held in the law module. What remains per sample are its own meters (non-conversion, lambda, T>C miscall), which measure that sample and are not fitted to make samples agree; arrays also carry their platform's measured transfer.

**In power-system terms.** *instrument transformer ratio correction factor* (same equation). Each CT or PT carries one ratio correction factor, found by testing against a reference standard and then applied to every reading through it. The laboratory term is one number per laboratory, measured by calibration and applied to every held reading from that laboratory, the same for every cell type it measures.

**Other inputs.** the sample's observed maintenance error; T_lab, the laboratory's calibration term (measured by role) Cell sets: the sequencing atlas has 74 columns (58 base cell types and 16 added so the Deconvolver can recognize them); the Deconvolver searches all 74; the laboratory term and the column calibration use 73, every column except megakaryocytes, which are identification only (never a reference) and have no library from the atlas laboratory. Scale: each reading is a ratio (counted over expected, 1 on the law); its uncertainty, the person-to-person width and the operating range are taken on the ln scale, so a reading at the edge of the range sits the same distance from 1 above and below in ln terms.

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.8 (The domain law: why each cell type sits where it does); 1e.14 (Each laboratory's term: measured by role, always). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** A property of one laboratory's protocol (bisulfite conversion, library preparation, caller), like a meter's calibration certificate. The law fixes the scale every laboratory is read on; it cannot know how a given laboratory prepares its libraries, so each laboratory carries one measured term, the same for every cell type it measures.

**In the chain.** [stage_law_constants.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_law_constants.py)

**What it produces.** [Laboratory false-call correction](HB_6_everything_iamcell_reports.md#res-lab-correction); [Atlas laboratory's floor](HB_6_everything_iamcell_reports.md#res-lab-correction-q-atlas); [This sample's floor](HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample); [Its standard error](HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample-se); [Shift applied](HB_6_everything_iamcell_reports.md#res-lab-correction-shift); [Hold against the law before the term](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-raw); [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [Atlas columns on the law](HB_6_everything_iamcell_reports.md#res-reference-law-calibration).

**Credit.** References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514.

**Beware.** A single reference library carries its laboratory's term to about 7% (median), so one stored reference library per batch should be checked against the law. After the atlas term is applied, 13 of 57 atlas cell types still fall outside +-10% of the law, attributable to low purity, 5hmC signal in neurons, and single-library types. A control-free reading based on the derived law places every atlas type at 0.96-1.19, and the known answers as originally written were not met.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k11"></a>
### Genome build and sex chromosomes

**Basis:** RULE

**Read against.** NONE: Plain QC rule on genome build & X/Y coordinates, no law-module or calibration reference listed.

**Question.** Are this sample's CpG coordinates on the correct genome build, and are X and Y read separately according to the sample's sex, before any methylation reading is trusted?

**Purpose.** Rejects any file not on hg19 and calls sex from X/Y ratios so that chrX and chrY CpGs are scored on their own tracks, never pooled with the autosomes or each other, ahead of every methylation reading.

**Equation.** `IF build != hg19: reject(sample, reason) ELSE: sex = f(ratio_X, ratio_Y); score(X_CpGs | sex) and score(Y_CpGs | sex) computed on separate tracks, never pooled with autosomes or each other`  
*Symbols:* build = genome assembly label attached to the input coordinates; hg19 = required reference build; ratio_X, ratio_Y = X- and Y-chromosome read/call ratios used to infer sample sex; score(X), score(Y) = chromosome-specific scoring tracks kept apart from the autosomal CpGs

**What it does.** A CpG coordinate only means something relative to the build it was called on, so an hg38 file run through an hg19-tuned pipeline quietly lands reads on the wrong CpG island, PMD, or domain and every downstream call is off from the first base. X and Y also cannot be treated like the autosomes or like each other: copy number differs by sex (one X in men, two in women, Y only in men), so sex must be called from the X/Y read ratios and the two chromosomes scored on their own track. This gate sits ahead of methylation entropy, epipolymorphism, deconvolution, and every other read on the sample, so a wrong build or a mishandled sex chromosome would corrupt all of them at once.

**IAM's Law used.** none: identifying the genome build and calling/handling sex chromosomes are facts about the reference annotation and the sequencing file format, not quantities IAM's Law computes

**Why it is built this way.** The filename check runs first because a prior case showed a GEO download, picking the first alphabetically sorted file, silently fetch a different-build copy where the matched build was wanted; checking the name before any line is parsed catches that case cheaply, ahead of the cost of a full scan. The per-line index-range check follows because a CpG coordinate only means something relative to the build it was measured on, so Q0.2 verifies every line against the exact ranges the reference positions were built on, rather than trusting the file name alone; if that ranges file is absent, the check is itself refused rather than silently skipped. The whole-genome completeness check counts autosomes only because X and Y differ in copy number by sex (one X in men, two in women, Y only in men); folding them into a rule meant for autosomal ploidy would wrongly fail a sample for missing the chromosome its sex does not carry two copies of. A mismatch between declared and read sex is flagged rather than stopped because the disagreement can reflect a real biological loss of chrY rather than a swapped specimen, and discarding the reading would lose real information over an ambiguous signal.

**How it was tested.** Check E11 in release_check_v3.py plants a constructed whole-genome .pat file together with a set of negative controls, including a build shift and a file covering one chromosome only, and requires Stage Q0 to stop each with its own named reason; this exercises this row's build-mismatch refusal (GENOME_BUILD_MISMATCH) and the whole-genome completeness refusal that keeps chrX and chrY out of the autosome coverage count. No planted check yet builds a synthetic chrX/chrY molecule count and verifies that sex_reading() reads back a planted sex, or that a mismatch sets SEX_MISMATCH without stopping the run. Likewise, no planted check yet covers the claim that X and Y CpGs are scored, as methylation levels rather than molecule counts, on tracks kept apart from the autosomes and from each other; the code shown performs no such scoring step, so that part of the row's equation is not tested.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K11](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k11).

**What is new against the field.** Calling sex from chrX/chrY read share against an autosome baseline is already routine in the field: minfi's getSex does this for arrays, and the same logic is standard for sequencing coverage. ENCODE's WGBS data standard already sets the conversion-rate floor this intake gate borrows for its own conversion check, cited directly in the code; the .pat molecule format and its dependence on a specific genome build are wgbstools' (Loyfer et al. 2023). What this row adds is not a new sex-calling statistic but where it sits: a build check that refuses a file by name before any line is parsed and again, line by line, against the exact index ranges the reference positions were measured on, placed ahead of every other reading in the chain so a wrong build or an ambiguous sex call is caught once, at intake, rather than risked separately in each downstream instrument. The sex-call thresholds are measured on one specific blood sequencing dataset rather than taken from a generic rule. The claimed separate X/Y methylation-scoring track beyond the sex call itself is not demonstrated in the code shown.

**In power-system terms.** *network model version check, with unlike circuits accounted separately* (same job). Telemetry is mapped only onto the network model version it was built for, and circuits of a different kind are metered on their own accounts rather than pooled. A file not on the genome build the atlas uses is refused, and the X and Y chromosomes, present in one or two copies by sex, are scored on their own tracks.

**Other inputs.** required build label hg19 (reference-annotation fact, fixed by the pipeline's intake rule); X/Y chromosome read or probe call ratios from the sequencing output (a fact of the sample's file); CANON/sex_chromosomes.py calibration logic that turns those ratios into a sex call and a separate X/Y scoring path

**In the chain.** [stage_q0_intake.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_q0_intake.py), `CANON/sex_chromosomes.py`

**What it produces.** [Genetic sex from the molecules](HB_6_everything_iamcell_reports.md#res-sample-sex).

**Credit.** References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514.

**Beware.** Sex-chromosome CpGs (X inactivation in women, Y only in men) are scored separately and should not be compared with autosomal readings; hg38 files must be lifted or re-aligned, not passed through. The build check and the sex check are rules applied before any reading; every count after them is conditional on the build being right and on the reference used.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k12"></a>
### Counting band

**Basis:** STATISTICS

**Read against.** STATISTICS: SE[ln D] from finite CpG coverage is Poisson counting-statistics error, not law-module reference.

**Question.** How much spread does a single reading's error carry just because it was built from a finite number of covered CpG opportunities, rather than infinitely many?

**Purpose.** Gives each reading the counting band that comes from a finite number of covered CpG opportunities, so a thin-coverage cfDNA read is never reported with the confidence of a deeply covered one and every score and deconvolution step carries that band forward.

**Equation.** `SE[ln eps_held] = 1 / sqrt(N_opportunities_held * eps_held) (eps_held the held error; a Poisson count of held losses)  [0.0006 at full atlas depth, 0.015 at the intake floor]; SE[ln D_bare] = sqrt(g^T (X^T W X)^-1 g), X = [1, ln x] over the domain-looseness bins, W = diag(stray counts per bin) (Poisson weights), g = [1, ln l*]: the fit error on the stray-count tally used to estimate D_bare`  
*Symbols:* N_opportunities_held = number of covered CpG read-opportunities contributing to the held-side (methylated, maintenance-methylation) error estimate at that site or sample; D_held = held-side error ratio from the fit, the paid-hold error being counted; SE[ln D_held] = standard error of the log of D_held coming from counting noise alone; D_bare = bare-side (unmethylated) stray ratio from its own fit; SE[ln D_bare] = its counting-noise band, from Poisson statistics on the stray count

**What it does.** Every methylation call, held or bare, is a tally over a finite number of sequenced molecules at a CpG or domain, so the error ratio reported for that reading carries its own counting-statistics band the way any count-based instrument does (Poisson counting statistics): few events in, wide band; deep atlas coverage in, narrow band. This is what keeps a thin-coverage cfDNA or low-input bisulfite-sequencing read from being reported with false confidence next to a deeply covered one, and it is what every downstream score's band and the deconvolution step must carry forward rather than drop.

**IAM's Law used.** none: this is the sampling/counting-noise term on a finite read tally (counting statistics, i.e. Poisson statistics), not a quantity produced by IAM's Law equations; the law module supplies the reference odds and levels the counted error sits on, not the depth-driven noise around the count itself

**Why it is built this way.** The code computes this band from a weighted least-squares covariance rather than a single closed-form count ratio because D_bare is not read off one tally: it is the intercept of a two-parameter line (a_b, n_b) fit across several domain-looseness bins, then evaluated at the law's own reference point L_STAR = 1/e, usually outside the fitted bins. Propagating uncertainty through the fit's full covariance, including the intercept-slope covariance term, is the only way to get the sampling error of that evaluated, extrapolated value right; a flat 1/sqrt(N x D)-style count formula, as this row's own equation field states for the methylated side, would drop that correlation and misstate the spread. Weighting each bin by its own stray count follows Poisson counting statistics: fewer strays, less certain odds, lower weight. Carrying the result forward into OPERATING_HALFWIDTH, combined in quadrature with the measured person-to-person spread, keeps a thin-coverage reading from being judged by the same tight band as a deeply covered one.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K12](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k12).

**What is new against the field.** Counting-statistics (Poisson) error bands on count-based assays are standard practice in the field, and regression-dilution/attenuation correction for finite-sample noise is established statistics, credited in the field notes to Spearman, and to Frost and Thompson; beta-binomial overdispersion models such as DSS and methylKit likewise carry count-driven uncertainty forward into downstream calls. What this implementation adds is narrower: it propagates the counting noise of a two-parameter weighted line fit across domain-looseness bins, evaluated not at an observed point but at the law's own derived reference looseness (l* = 1/e), through the fit's full covariance rather than a single tally's variance, and carries that one number forward explicitly into the sample's operating half-width rather than dropping it. For the methylated side, the row's own stated closed-form expression is not realized in this code; only the bare-side band is actually computed and output.

**In power-system terms.** *measurement standard deviation (the weight a meter gets)* (same job). Every measurement enters the estimator with its standard deviation, and a reading is judged against it. The counting band is that standard deviation for a methylation reading, set by how many CpG opportunities were counted, so a thinly read sample never carries the confidence of a deeply read one.

**Other inputs.** Number of covered opportunities (sequencing depth at the CpG/domain) from the sample's own counts; the fitted D_held and D_bare values from the sample's own held- and bare-side fits; no DG_ATP, M, or other law constants enter this band directly

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_bare_side.py)

**Credit.** Poisson counting statistics (NIST/SEMATECH e-Handbook of Statistical Methods, section 1.3.5.2); weighted least squares for the bare-side fit.

**Beware.** The counting band is 0.0006 at full atlas depth but 0.015 at the intake floor, up to 13% of the person-to-person variance. This is a lower bound because losses on the same molecule are not independent.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-a13"></a>
### Reference integrity and provenance

**Basis:** RULE

**Read against.** CALIBRATION: Verifies files match recorded versions via checksum gate, a measured-by-role lab/provenance calibration, not IAM law.

**Question.** Which reference genome build, CpG manifest, and annotation files were actually used to make methylation calls on this run, and have any of those files changed since they were recorded?

**Purpose.** Checks every reference genome, CpG manifest and annotation file by SHA-256 against the run manifest and refuses the run if any is missing or changed, so no methylation call is made against the wrong coordinates.

**Equation.** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`  
*Symbols:* {'file': 'a reference artifact required for methylation calling: genome build FASTA, CpG site manifest, bisulfite-conversion reference, annotation track', 'SHA-256(file_on_disk)': 'checksum computed from the reference file as it exists at run time', 'SHA-256(file_in_manifest)': "checksum recorded for that same file in the run's versions manifest", 'halt': 'pipeline stop; no CpG methylation calls, methylation entropy, epipolymorphism, or deconvolution output are emitted from this run'}

**What it does.** Before any CpG can be scored as a maintained hold, a de novo write, a TET-demethylation event, or folded into a PMD or cfDNA deconvolution, the pipeline has to know it is reading against the exact reference genome build and CpG manifest that were intended, not a stale, substituted, or silently corrupted copy. This checksum gate is the chain-of-custody check for that reference: it names which reference was read and refuses the run rather than reporting methylation calls against the wrong coordinates. It sits upstream of every instrument reading, so nothing downstream can be trusted unless this gate passed.

**IAM's Law used.** none: this is a chain-of-custody and file-provenance rule, not a reading of IAM's Law; it gates whether a run is permitted to reach a law reading, it does not compute a law quantity itself

**Why it is built this way.** The choice is a measurement and engineering one, not a physics one: SHA-256 is exact and collision-resistant, so a single flipped bit in a genome build, CpG manifest, conversion reference or annotation track is caught before it can silently shift coordinates under every downstream per-CpG count the law readings depend on. Gating at intake, before Stage 1 calibration and before any law reading (EPS_DOMAIN, LND_DOMAIN, the Locator's expected point) runs, means a corrupted or substituted reference never reaches a calculation that would otherwise look plausible and report a number with no warning attached. Checking the whole file's content against a recorded manifest value, rather than trusting a path, filename or modification time, is the only way to catch a silent substitution; paths and timestamps can be wrong without the content changing, and the reverse. Without this gate, the chain's law readings would be computed against coordinates the law's derivation may not match, and nothing downstream would reveal the discrepancy; refusing outright, rather than flagging and continuing, keeps a bad reference from quietly becoming a reported reading.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, A13](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-a13).

**What is new against the field.** The field notes name no published method for SHA-256 manifest gating of reference files; version-pinning and checksummed references are routine software-engineering practice in bioinformatics pipelines, not a methylation-specific method, so there is nothing in methylation biology to credit here beyond the field's general intake and QC discipline (ENCODE WGBS standards, alignment and conversion-rate checks noted elsewhere in this database). What this row adds, on top of that general practice, is scope and consequence: it ties the hash check explicitly to the whole IAMCell instrument suite (no CpG methylation call, methylation entropy, epipolymorphism, or deconvolution share is emitted from a run whose reference files do not match the manifest) making the gate a hard upstream precondition for every law reading in the chain rather than a side log entry. The code shown implements that scope for the Atlas_IAMCell_v3 tables specifically; whether the same hard refusal governs the alignment-time genome build and conversion reference is not shown in the functions this row names.

**In power-system terms.** *meter calibration and reference standards; Meter calibration and reference standards; centering before taring.* (analogy). Which reference each instrument is checked against; the maintenance error rate calibrates against its own loading. Which reference each instrument is checked against, and the meter corrections taken before trusting its readings: correct a meter's ratio error first, and never widen the alarm band to hide a bad CT.

**Other inputs.** reference genome build file(s) and CpG manifest file(s) on disk; checksums recorded in the run manifest under the reference / versions.inputs chain key; node cal:K10; read by run_sample.py

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/interface/run_sample.py)

**What it produces.** [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [Sequencing atlas used](HB_6_everything_iamcell_reports.md#res-reference-atlas-v3); [Calibration terms used](HB_6_everything_iamcell_reports.md#res-reference-calibrated-terms); [Reference files checked](HB_6_everything_iamcell_reports.md#res-reference-files-checked); [Atlas columns on the law](HB_6_everything_iamcell_reports.md#res-reference-law-calibration); [References refused](HB_6_everything_iamcell_reports.md#res-reference-refused).

**Credit.** References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k15"></a>
### CpG-density standardization

**Basis:** MEASURED

**Read against.** CALIBRATION: Standard mixture w_d is a fixed reference-atlas calibration, not derived from IAM's Law pieces.

**Question.** When a short cfDNA fragment's held (stray) error is compared to the reference level, how do we strip out the part of the shift that comes only from fragment length moving the mix of dense and sparse CpG stretches, not from a change in writing?

**Purpose.** Re-weights the steady-state maintenance error measured in each CpG-density class onto one fixed standard mixture, so the shift that comes only from short cfDNA fragments landing in denser CpG stretches is removed before a plasma reading is set against the reference level.

**Equation.** `eps_std = sum_d ( w_d * eps_d ), summed over CpG-density classes d (calls per 100 bp; class edges 0, 2, 3, 4, 5, 6, 8, 10, 15), with w_d a single fixed mixture`

**What it does.** Short cfDNA fragments only carry calls where CpGs happen to be dense, and dense stretches hold methylation differently from sparse ones. Shortening fragments therefore shifts the mix of dense versus sparse calls, which shifts the apparent steady-state maintenance error even when nothing about the underlying methylation changed. Re-weighting each density class's measured steady-state maintenance error onto one fixed mixture removes this compositional effect before the result is compared against the reference level. This is the same correction made when gas volumes are quoted at standard temperature and pressure (direct standardization, as used in demography and epidemiology).

**IAM's Law used.** none: this step reweights measured eps_d values by a fixed measured mixture w_d before any comparison is made; it does not call EPS_DOMAIN, STRAY_DOMAIN, or any other law function. The law only supplies the reference level that eps_std is later checked against, not the standardization itself.

**How it works.** Retired from the readings: the exact expectation carries each molecule's own CpGs and length, which removes the fragment-length composition effect this standardization was built for. The density classes remain a recorded description of a sample's fragments.

**Why it is built this way.** The choice of one fixed mixture w_d, measured once from the atlas's own 55 libraries, is a measurement choice, not a law derivation: the law module is built only from DG_ATP, N_A, K_B and T_CELL, and nothing in it describes how CpG density is laid out across the genome or how often a given read length samples a dense versus a sparse stretch, that being a property of the genome's annotation and of the sample's own fragment-length composition. Direct standardization onto one shared mixture is the field's established move for exactly this problem, the same correction gas chemists make quoting volumes at standard temperature and pressure; holding w_d fixed, rather than refitting it per run, is what lets eps_std from different fragment-length mixes be compared on the same footing. The density-class edges are chosen to resolve the range of local densities short fragments actually see. Without this step, a reading on cfDNA would read a change in writing where, by the row's own traced evidence, most of a roughly 6% observed cut-length shift in steady-state maintenance error is CpG-density composition moving under a shortened fragment, while fragment length alone under a uniform law moves the counter well under 1%.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K15](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k15).

**What is new against the field.** Direct standardization onto a fixed reference mixture is an established method outside methylation, the demography and epidemiology move of standardizing a rate onto one population, and the same logic as quoting a gas volume at standard temperature and pressure, as the row's own explanation credits. What this row would add, if wired, is applying that reweighting specifically to the methylation held-error counter, per CpG-density class, ahead of a comparison with a derived reference level for a cfDNA reading rather than a fitted or control-based one. As the code shown stands, though, the chain does not realize that addition: the retirement decision removes the standardization rather than running it, so the field currently gets only the established general method, applied nowhere in this instrument's cfDNA reading; the row's own weakness and upgrades notes already say the correction still has to be wired in.

**In power-system terms.** *normalization to standard conditions (a fixed reference mix)* (same job). Readings taken under different conditions are restated at one standard condition before they are compared. Steady-state maintenance error in each CpG-density class is re-weighted to one fixed mix, so a shift that comes only from short plasma fragments landing in denser stretches is removed.

**Other inputs.** measured steady-state maintenance error eps_d per CpG-density class from the cfDNA/short-fragment sample; the fixed standard mixture w_d, set once from 55 atlas libraries; density-class edges 0, 2, 3, 4, 5, 6, 8, 10, 15 calls per 100 bp (DENSITY_EDGES)

**Why it is measured, not derived.** The standard mixture w_d is a calibration drawn once from a specific reference atlas of 55 libraries describing how CpG density is distributed across the genome; it is a property of that atlas/annotation and of fragment-length composition in the sample, not a quantity IAM's Law (built from DG_ATP, N_A, K_B, T_CELL) can supply.

**Credit.** References: Cristiano et al., Nature 570, 385-389 (2019), doi:10.1038/s41586-019-1272-6. References: Breslow and Day, Statistical Methods in Cancer Research, Vol. II, IARC Scientific Publications 82 (1987) (direct standardization).

**Beware.** Fragment length alone under a uniform law moves the held-error counter by under 1%, while the observed cut-length shift is about -6%. Most of this shift traces to CpG-density composition. Readings on cfDNA without this standardization carry that composition shift. The top class is open above 15 calls per 100 bp. That the standardized error stays put as fragment length changes, on libraries not used to set w_d, is not shown.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k17"></a>
### Atlas column calibration flag

**Basis:** MEASURED

**Read against.** CALIBRATION: Column flag derives from measured-by-role atlas calibration (purity/donor/5hmC), not IAM law module pieces.

**Question.** Which columns of the methylation atlas sit off the law's reference level for reasons such as purity, donor condition, or 5hmC content, and does that flag travel forward into any reading that names that atlas cell?

**Purpose.** Tags each atlas column that sits off the law's reference level for a stated reason (purity, donor condition, 5hmC content) and carries that tag into every deconvolution result or per-cell score that names that atlas cell type.

**Equation.** `r_col = median over the column's libraries of (counted isolated losses / the counter's exact expectation, on held-only molecules) / ATLAS_TERM_LAW; u = standard uncertainty of ln r_col from its number of libraries and SD_PERSON_LN_HELD; flag_col = off the law when |ln r_col| > 2u (k = 2)`

**What it does.** The atlas's reference columns stand in for each cell type's loose share and domain looseness, but some of those columns were built from samples that are impure, from donors in an atypical condition, or that carry 5-hydroxymethylcytosine rather than true 5-methylcytosine signal, so a law reading taken against them is already off before any CpG, DNMT3A/B-written site, or TET-demethylated region is scored. This flag is not a correction to the law; it is a tag that says 'this particular reference column is known to sit off-law for a stated reason.' It matters because any downstream reading that names that atlas cell type -- deconvolution of cfDNA mixtures, per-cell methylation entropy or epipolymorphism scoring -- inherits the flag silently unless it is carried forward explicitly.

**IAM's Law used.** Calls **One ATP in thermal kicks** (`M`); **Response of the unmethylated side** (`KAPPA_OF`).

**How it works.** The calibration table (Runtime Matrices/Atlas_Law_Calibration/atlas_law_calibration_v3.json, 73 columns) is built once from the atlas laboratory's own libraries: 173 libraries, each read as its own cell type on Atlas_IAMCell v3 through the counter's exact expectation, counting only molecules whose every call is at a CpG the cell holds, where the law applies site by site. For each column the table holds the median of its libraries' readings over the law module's laboratory term (ATLAS_TERM_LAW, 1 on held calls), its standard uncertainty u on the ln scale from the number of libraries and the measured person width SD_PERSON_LN_HELD, and the flag: off the law when the median lies more than 2u from 1 on the ln scale. Across the 73 columns the medians center on 0.992 (95 % of columns between 0.77 and 1.08). After a sample is read, the one-command run walks every record in the bundle that names an atlas cell type (the Deconvolver's shares, the per-cell scores on the law, the Information Sphere's per-cell records) and attaches that column's record. The bundle's reference section lists every column read in the sample and which are flagged. Resolution: one atlas column (cell type); nothing is recomputed per sample.

**Why it is built this way.** An atlas column is the reference for identifying its cell and for the laboratory term that every held reading is divided by. If a column was built from impure libraries, an atypical donor, or carries 5-hydroxymethylcytosine read as methylation, any reading that names that cell inherits the offset without saying so. Attaching the record wherever the cell is named, rather than in one place in the report, makes the inheritance visible in every reading regardless of which stage reached the cell first. The flag is a tag, not a correction: the law's reference point stays derived from one ATP M, and the column's offset is reported beside it as a measured fact about that column, so a researcher can see whether a reading right of 1 could come from the column rather than the cell.

**How it was tested.** Planted check W_OWED_K17: columns built from simulated libraries at the measured person width, some on the law and some planted off it; the rule flags 0.0447 of on-law columns (0.0455 expected at k = 2) and detects 0.984 of planted offsets (0.983 expected). The table's laboratory term is checked against the law module's when a bundle is reported.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K17](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k17).

**What is new against the field.** This row records per-sample and per-library quality metrics, including purity estimates and conversion rates, while the published atlas reports library purity and batch-correction methods adjust references against control samples. This addition compares each reference column against the law's own values, as held in stage_law_constants.py, on both the methylated side and the level side, so a column's departure is expressed as a number on that scale rather than as a difference from other columns. The resul

**In power-system terms.** *calibration record carried with every reading through a meter* (same job). A meter known to sit off its calibration carries a tag, and every reading through it carries the tag with the reason. An atlas column that sits off the law's reference for a stated reason (purity, donor condition, 5hmC) carries its calibration record into every result that names that cell type.

**Other inputs.** each atlas library's maintenance reading on held-only molecules (read as its own cell type on Atlas_IAMCell v3); ATLAS_TERM_LAW (1); SD_PERSON_LN_HELD (0.04) Cell sets: the sequencing atlas has 74 columns (58 base cell types and 16 added so the Deconvolver can recognize them); the Deconvolver searches all 74; the laboratory term and the column calibration use 73, every column except megakaryocytes, which are identification only (never a reference) and have no library from the atlas laboratory.

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** Whether a given atlas reference column is pure, drawn from a donor in an atypical condition, or carries 5hmC rather than 5mC is a fact about that particular sample and how the atlas column was built -- a property of the sample itself and of the atlas's own annotation, not something the ATP push (M) can predict from first principles.

**Credit.** References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x.

**Beware.** 20 of 73 atlas columns are off the law: B cells, breast basal and luminal epithelium, cardiomyocytes, cortical neurons, effector memory CD8 T cells, endometrium epithelium, granulocytes, kidney tubular endothelium, lung bronchus smooth muscle, monocytes, ovary epithelium, pancreatic alpha, beta, delta and duct, pharynx epithelium, prostate smooth muscle, central memory CD4 T cells and thyroid epithelium. Five of them rest on a single library (effector memory CD8, lung bronchus smooth muscle, ovary epithelium, pharynx epithelium, prostate smooth muscle), so their flag carries a wide u. A flag records that a column sits off the law; its cause (purity, donor condition, 5hmC) is a separate reading of the column's own libraries.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k18"></a>
### Library purity rule for coefficients

**Basis:** RULE

**Read against.** STATISTICS: Purity cutoff is a calibration/data-quality convention, not derived from IAM Law pieces.

**Question.** How pure must a nominally 'purified' library be, in terms of the fraction belonging to the target cell type, before its data can be used to calibrate a coefficient read across that type's libraries?

**Purpose.** Admits only libraries at purity 0.85 or above into any coefficient read across a cell type's atlas libraries, and names those left out, so the reference carries the cell type's own value rather than one diluted by other cells.

**Equation.** `libraries used for a coefficient = { atlas libraries in use with purity >= 0.85 }`  
*Symbols:* purity = the fraction of a nominally purified library's cells that belong to its named cell type, as the atlas's library table lists it; 0.85 = PURITY_MIN, the bar (a rule).

**What it does.** Cells of other types sitting inside a nominally purified library pull any coefficient read across that type's libraries toward a blend instead of the single-type value. The worked case: a slope that should read 1 read 0.67 until the libraries below purity 0.85 were removed (20 libraries of the atlas list sat at purity 0.48 to 0.85). So every coefficient IAMCell reads across a cell type's atlas libraries uses only the libraries at purity 0.85 or above, and the libraries left out are named in the record.

**IAM's Law used.** none: this is a library-composition quality-control rule for assembling clean reference tables, not a Information Sphere computation; IAM's Law supplies the reference level and operating range once a clean, single-cell-type coefficient is in hand, but it cannot tell you whether a given library is cross-contaminated with other cell types.

**Why it is built this way.** The law has no way to know whether a nominally purified library holds other cells, so purity is a measurement rule, not a law value. A contaminated library's coefficient is a mixture of the target type's and the contaminant's, weighted by their cell fractions, so a coefficient read across such libraries drifts from the single-type value as purity falls. Leaving the impure libraries out, and naming them, keeps the reference coefficient that of the cell type itself.

**How it was tested.** Planted check W_PURITY: (a) a table of six libraries at purity 0.95, 0.90, 0.85, 0.849, none and 0.99 (the last not in use) keeps the first three and names the two left out; (b) a table with no purity column records NOT_CHECKED and keeps all five in use; (c) on a planted atlas the fingerprint's type point is read from the three pure libraries only (A = 1 exactly, four libraries left out); (d) the person-variance source uses a type's own donor halves from kept libraries and names a borrowed source otherwise; (e) a full read records the rule as applied.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K18](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k18).

**What is new against the field.** The field already screens purified reference libraries for cross-contamination before using them in reference-based methylation deconvolution. What this row adds is one stated bar applied everywhere a coefficient is read across a cell type's libraries, with every library left out named in the sample's own record.

**In power-system terms.** *test results corrected to rated conditions* (same job). Equipment is calibrated only on test results taken under clean, defined conditions. Only libraries of high purity calibrate a coefficient, so it is the cell type's own value.

**Other inputs.** the atlas's library table (libraries.csv: library, cell type, purity, in use); PURITY_MIN = 0.85

**Credit.** IAM (this work). Leaving out the impure libraries is treated as a foreground cut, as cosmology masks contaminated sky before it calibrates.

**Beware.** The bar 0.85 is a rule chosen from the measured dilution, not derived. Even above it a residual contamination remains, so a coefficient read at purity 0.85 to 0.90 can sit slightly below the single-type value. Each library's purity is itself an estimate whose uncertainty is not carried into the coefficient.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k20"></a>
### Calibrated uncertainty of each share

**Basis:** STATISTICS

**Read against.** STATISTICS: Block jackknife/posterior resampling convention fixes mismatched estimator; not a law-module reference.

**Question.** When a Deconvolver read reports a 90% interval and error for a called cell type's share, does that interval come from the same fit that produced the share itself?

**Purpose.** Makes each cell type's share, its error and its 90% interval in a Deconvolver read come from the same called-cell refit, by block resampling over CpG blocks and posterior draws, so the interval stated for a plasma cell share is calibrated to that share.

**Equation.** `share_i, error_i, interval90_i = refit_called({i}) via block-resampling over CpG blocks and posterior draws, all from one fit`  
*Symbols:* share_i = estimated proportion of called cell type i in the mixture; error_i = standard error on share_i; interval90_i = 90% interval bounding share_i; all-cell fit = deconvolution regression using the full reference panel of cell types; called-cell refit = deconvolution regression restricted to the cell types actually called present; block jackknife = resampling contiguous blocks of CpGs to estimate variance under spatial correlation; posterior sampler = draws from the fitted posterior over cell-type shares to build the interval

**What it does.** A deconvolution read assigns methylation signal (e.g. from cfDNA or a bulk sample) to its constituent cell types and reports each type's share; that share is only useful if its stated error bar actually describes the same estimator. The fix reruns block jackknife and posterior sampling directly on the called-cell refit so share, error and interval all come from one fit, giving a calibrated interval for every Deconvolver read.

**IAM's Law used.** none: this is a statistical calibration of the deconvolution interval against known mixtures, not a quantity IAM's Law predicts or constrains.

**Why it is built this way.** Presence is established on the all-cell fit because that fit includes every cell the atlas holds; establishing it on a refit would let the called cells absorb the signal of cells left out. Once a cell is called, the all-cell sampler spreads noise mass over the many absent cells and takes it from the present ones, so its interval for a present cell is pulled low. The called-cell refit removes that pull, so the interval printed for a called cell describes the cells actually in the sample. This is a measurement choice, not a law value. Known-mixture tests on plasma showed the truth for monocytes and colon falling outside intervals borrowed from the all-cell fit.

**How it was tested.** W_IDENT_SHARES (wire_checks_ident.py) checks on 50 planted mixtures that shares within +/- 2u of the all-cell fit cover the planted shares at its stated rate. W_IDENT_READ checks one planted three-cell sample: every planted share lies inside its interval_05 to interval_95, widened by 2u. No planted check yet covers whether the called-cell interval_05 to interval_95 covers the truth at its stated 90% rate.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K20](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k20).

**What is new against the field.** The field already attaches uncertainty to cell shares: nonparametric bootstrap intervals and detection limits for blood methylation deconvolution (Epigenomics, 2023), EM-based posteriors in CelFiE (Caggiano et al. 2021), and MCMC credible intervals in decemedip (2025). This adds no new statistic. It adds one rule of the Deconvolver: presence is determined on the all-cell fit with false-discovery control, and the interval reported for a called cell comes from a refit on the called cells, so the stated range belongs to the cells actually present.

**In power-system terms.** *state estimate error covariance (inverse of the gain matrix)* (same job). The estimator reports each state with the uncertainty that comes from the same solution, the inverse of its gain matrix. Each cell share, its error and its interval come from the same fit, taking the larger of the model's own covariance and a resampling over blocks of marker CpGs.

**Other inputs.** block jackknife resampling over CpG blocks; posterior sampler draws from the called-cell refit; known-mixture ground truth used to check interval coverage; code change at restricting the refit to called cells

**In the chain.** [stage_deconv_tools.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_deconv_tools.py)

**Credit.** Block resampling for dependent data: Künsch, Annals of Statistics 17, 1217-1241 (1989); Efron and Tibshirani, An Introduction to the Bootstrap (1993).

**Beware.** On the ten-cell plasma known mixture, the headline shares are within about 0.005-0.007 mean absolute error down to 7.3 M molecules, but granulocytes read 0.015-0.021 low and hepatocytes read 0.014 high. Intervals borrowed from the all-cell fit did not cover the true values for monocytes and colon.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k21"></a>
### Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Observed background across 33 reference-control plasma donors, measured by role, not derived from law pieces.

**Question.** In plasma from donors labeled reference controls, what is the measured rate and donor-to-donor spread of fully methylated (fully written) fragments at CpG sites that every atlas cell keeps bare, so this background can be modeled and removed before bare-side scoring in plasma?

**Purpose.** Measures the background of fully written (fully methylated) plasma cfDNA fragments at CpGs that every atlas cell keeps unmethylated, and its donor-to-donor spread, so it can be carried as its own term and removed before bare-side scoring of cells in plasma.

**Equation.** `Two comparisons at the CpGs every atlas cell keeps unmethylated (all-bare), each against the law. Per site: written_calls_per_million = 1e6 x written calls / calls, against law_stray_per_million = 1e6 x mean STRAY_DOMAIN(x, L, kappa) over the same calls (of order 10^4 per million at a typical layout). Per fragment: written fragments per million (fragments with at least 4 calls at all-bare CpGs, at least half of them written), against the law's expectation if every site strayed independently at its own STRAY_DOMAIN level (22 to 24 per million fragments in the deep plasma pd01). excess = observed - law expected, with its counting standard error; whole_fragment_written_share = the share of written calls that sit on fully written fragments.`

**What it does.** This row flags a standing excess of plasma cfDNA fragments that come back fully methylated at CpG sites which every atlas cell's address keeps unmethylated: addresses with no owning cell type in the deconvolution atlas. The observed load, on the order of 10,000 written fragments per million, sits far above the 22 to 24 per million fragments that independent single-site strays (the writer's one-step selection error at each site) would produce, so it cannot be absorbed into bare-side stray accounting; it has to be measured and carried as its own background term, together with its spread across the 33 reference-control plasma donors, before any bare-side (unmethylated-side) stacking is attempted on plasma.

**IAM's Law used.** Calls **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** Measured in every sample by the calibration line before the call: the offset a and gain b are read on the atlas's all-held and all-unmethylated CpGs (identification preparation, [Identification preparation (masks, calibration line and read-half noise before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31)); the background share is recorded and removed before the shares and the scores. The same background is read on molecules (fragment_channel.background): one pass over the sample's molecules classes every CpG by whether all atlas cell types agree, and counts written calls and fully written fragments at CpGs every cell keeps unmethylated, beside the law's stray level.

**Why it is built this way.** STRAY_DOMAIN is the physics-set baseline: the law's own writer's one-step selection error at an unmethylated address, carrying nothing fitted to plasma: it depends only on the site's domain looseness, the sample's loose share and each cell's kappa, the same quantities the chain already reads elsewhere. Comparing the observed written rate at all-bare addresses to that baseline, rather than to any other plasma sample, keeps the measurement a reading against the law, not against controls. The counting standard error on the excess (the square root of observed written calls) is a measurement choice: it treats the written tally as the dominant source of noise, appropriate because calls, not molecules, are what the all-unmethylated sites supply in bulk. Requiring three or more all-bare calls before counting a molecule toward the fully-written tally keeps that signature from being inflated by low-coverage molecules that would otherwise read as trivially 'fully written' on only one or two calls.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K21](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k21).

**What is new against the field.** Masking sites no instrument can safely call (sex chromosomes, allele-linked CpGs) is already standard field practice, and the method-family record pairs this row with the CMB's foreground-template approach (Planck Collaboration 2020): remove what a known structure dominates, then model what remains with its own template rather than discard it. The field already treats plasma cfDNA fragments as readable objects (fragmentomics). What this row adds is the address: reading the written rate specifically at genome-wide CpGs where every cell type in the deconvolution atlas agrees the site is kept bare (addresses with no owning cell type at all) and comparing that rate to the law's own derived writer-stray expectation (STRAY_DOMAIN) rather than to any control plasma. The large excess over that reference point is what identifies a standing, unowned background that must be carried and modeled as its own term, rather than folded into any cell type's bare-side score, with the owning cell type left as an open question.

**In power-system terms.** *no-load (core) losses separated from load losses* (same job). A transformer loses some energy whatever load it carries; those no-load losses are measured and subtracted before the load losses are judged. Plasma carries a background of fully written fragments at CpGs every atlas cell keeps unmethylated; that background and its person-to-person spread are measured and removed before any cell's unmethylated side is scored.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** This is a property of the plasma sample population itself: the count of fully-written fragments at unowned, all-bare atlas addresses, and its donor-to-donor spread across the 33 reference-control plasmas, is a fact of that sample set, not something IAM's Law supplies. The law gives the expected writer's stray range (6-22 per million) but not the empirical excess background actually present in real plasma, so it must be measured and modeled as a background term, not computed.

**Credit.** References: Cristiano et al., Nature 570, 385-389 (2019), doi:10.1038/s41586-019-1272-6.

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** The per-fragment background is far above the law's independent-stray expectation: in the deep plasma pd01, 9,644 to 10,812 written fragments per million (at the two all-bare unit sets) against 22 to 24 per million expected, roughly 400 to 500 times. Written calls clustered on whole fragments, not scattered single-site strays, so it is not counted as the writer's stray. Masking the megakaryocyte column does not remove it. EM-seq libraries carry it too, so it is not bisulfite chemistry. No atlas cell type owns these fragments, which points to a cell type missing from the atlas. The per-site rate and the per-fragment rate are different quantities and are reported separately.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k22"></a>
### Array dye bias, background and probe-type normalization

**Basis:** ESTABLISHED

**Read against.** CALIBRATION: Raw IDAT intensities corrected using sample's own control/out-of-band probes (noob) and probe-type normalization: a measured calibration, not IAM's Law.

**Question.** How are raw IDAT intensities from the array corrected for dye bias, optical background and the two probe-chemistry designs before any methylation fraction is computed?

**Purpose.** Corrects raw array IDAT intensities for dye bias, optical background and the Type I/Type II probe-chemistry offset (noob plus probe-type normalization) before any beta value is computed, so array methylation levels sit on a common scale for later scoring.

**Equation.** `methylprep 1.7.1 run_pipeline, its default steps in order: infer_channel_switch (Type I probes read in the channel they actually emit in) -> poobah (detection p-value from out-of-band intensities) -> quality_mask (probes with a known design problem removed) -> noob (each channel's intensity modeled as normal background, estimated from the out-of-band Type I signal, plus exponential signal; the corrected intensity is the expected signal given the observed one) -> nonlinear dye-bias correction (red and green brought onto one scale using the sample's own intensities). beta = M / (M + U + offset). No Type I / Type II probe-design normalization is applied at this stage; the design difference is handled later by the self-tare (Stage T), which maps each design onto the reference scale using this array's own fixed-site anchors.`

**What it does.** This is the instrument-calibration stage that sits before any CpG-level methylation value is trusted: raw IDAT intensities carry dye bias between the two fluorescent channels and a systematic offset between Infinium Type I and Type II probe chemistries, so an uncorrected methylated peak sits lower than it should: Type II probes have a compressed range relative to Type I (Dedeurwaerder et al. 2011; Teschendorff et al. 2013). The noob (normal-exponential out-of-band) correction uses the sample's own control and out-of-band probes to estimate and remove background and dye bias, and probe-type normalization reconciles the two probe designs, giving a corrected beta that later stages (and ultimately any entropy or methylation-level scoring) can build on.

**IAM's Law used.** none: this is photometric/instrument-level calibration of raw array intensities, upstream of any methylation-fraction scoring; IAM's Law (M, EPS_LAW, Q_CELL, the LND_* and STRAY_DOMAIN functions) acts on methylation levels and their looseness/domain structure after this stage, not on dye channels or probe chemistry.

**Why it is built this way.** The row marks this stage's law use as none, and the code matches: dye bias between the two fluorescent channels and the offset between Infinium Type I and Type II chemistries are properties of the scanner, the reagents and the bead chemistry, not of methylation thermodynamics, so no energy, odds or restore-balance term from IAM's Law belongs here. Pinning the methylprep version and the manifest sha256 hashes (_check_pins) is a measurement choice: a different normalization implementation or a different manifest's probe-to-CpG mapping can move every beta on the array, so the pin keeps the reported numbers reproducible, with an explicit environment override reserved for non-public use. Masking a probe when its own poobah p exceeds 0.05 is likewise a measurement choice, replacing an older minfi detectionP threshold of 0.01 that the code's own comment says was written for a different statistic. Without either correction the methylated peak reads low (the Type II compression; Dedeurwaerder et al. 2011), and every downstream scoring stage inherits it.

**How it was tested.** Release checks E1 and E2 run the calibration on the bundled EPIC and 450K IDAT pairs end to end, and F1 pins its frozen inputs by sha256: the established noob method (methylprep), reproduced exactly. No check exercises calibrate_idat_to_beta, _check_pins or _detect_array_type against a known planted calibration answer: no synthetic IDAT pair with a planted dye-bias offset or a planted background term is run through this stage and compared to an expected beta. release_check_v3.py's E1 and E2 do run this stage as part of the v3 end-to-end check, on a bundled EPIC v1 pair and a bundled 450K pair respectively, and both require that Stage 1 runs before the platform check or the array-quarantine step acts on its output; but neither asserts that the noob correction's or the probe-type normalization's numeric output is correct against a known answer, only that the stage executes. A check must actually exercise a row's function or output to count here. No planted check yet covers this stage's own calibration arithmetic.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K22](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k22).

**What is new against the field.** The field already does exactly this: noob (normal-exponential out-of-band) background and dye-bias correction is Triche et al. 2013's method, Type I/Type II probe-chemistry reconciliation follows BMIQ (Teschendorff et al. 2013) and SWAN (Maksimovic 2012), and per-probe detection calling against the array's own negative controls follows minfi's detection p-value approach (Aryee et al. 2014), credited here in its poobah form. This row adds nothing new to the correction itself; the code's own contribution is reproducibility plumbing around an established method: pinning the exact methylprep release and the exact manifest file hashes so the same IDAT pair always yields the same beta, auto-installing methylprep into the running interpreter when missing, carrying the sample's own control-probe medians and an SNP-probe noise model out alongside the beta for later stages, and masking by each probe's own detection p-value rather than a fixed threshold borrowed from a different statistic. Every later reading, including every reading against IAM's Law, depends on this stage having run, but this stage itself remains instrument calibration, not a law reading.

**In power-system terms.** *transducer offset and gain correction per channel* (same job). Each analog channel is corrected for its offset and its gain before its value is used. The array's two dye channels and two probe chemistries are corrected for background, dye bias and probe-type offset before any beta value is computed.

**Other inputs.** Pinned methylprep 1.7.1 software version; pinned manifest files for HM450K and EPIC v1 (EPIC v2 handled via SeSAMe; no planted check yet covers this). Uses the sample's own control probes and out-of-band probes internally via noob to estimate background and dye bias.

**In the chain.** [stage_1_idat_calibration.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_1_idat_calibration.py)

**What it produces.** [EPIC v2 through SeSAMe](HB_6_everything_iamcell_reports.md#res-epic-v2).

**Credit.** noob background correction: Triche et al., Nucleic Acids Research 41, e90 (2013), doi:10.1093/nar/gkt090. Channel-switch inference, poobah, quality mask and nonlinear dye-bias correction as in SeSAMe: Zhou, Triche, Laird and Shen, Nucleic Acids Research 46, e123 (2018), doi:10.1093/nar/gky691; implemented here by pinned methylprep 1.7.1 with pinned manifests. Probe-design differences: Dedeurwaerder S. et al. (2011) Epigenomics 3:771, doi:10.2217/epi.11.105; Teschendorff A.E. et al. (2013) Bioinformatics 29:189, doi:10.1093/bioinformatics/bts680 (the problem the self-tare addresses, not a method applied here).

**Beware.** EPIC v2 is processed through its own route. Uncorrected arrays place the methylated peak too low (the Type II compression), so confirm this stage has run before comparing levels.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k23"></a>
### Array probe and sample quality

**Basis:** RULE

**Read against.** STATISTICS: Fixed intake thresholds/conventions for acceptance, not IAM law-module pieces or calibration.

**Question.** Before any beta values from an array are energized into the pipeline, do its bisulfite conversion, hybridization and extension control probes, detection p-values, bead counts, file integrity and HM450 reference-CpG coverage all clear intake thresholds?

**Purpose.** Holds an array sample at intake unless its file integrity, bisulfite-conversion, hybridization and extension control probes, detection p-values, bead counts and at least 80% coverage of the reference CpGs all clear their thresholds, so array beta values are trusted only when the CpG signal can be told apart from noise.

**Equation.** `ACCEPT = PASS(SHA-256 checksum) AND PASS(file size) AND PASS(bisulfite-conversion control probes) AND PASS(hybridization control probes) AND PASS(extension control probes) AND (detection_p <= 0.01 per probe, against the negative-control background) AND (bead_count >= bead_min) AND (HM450_reference_CpG_coverage >= 0.80)`

**What it does.** This is the intake checkpoint that decides whether an array's measured beta values can be trusted at all before they are turned into methylation calls and handed to any downstream scoring. Poor bisulfite conversion, weak hybridization or extension chemistry, low bead counts, high detection p-values, or thin coverage of the HM450 reference CpGs all mean the raw signal cannot be told apart from noise at the CpG level, so the sample is held at the door rather than let through to maintenance- or de novo-methylation calling.

**IAM's Law used.** none: this is a pre-processing file- and probe-quality gate on raw array data (checksum, control-probe performance, bead counts, detection p, reference-CpG coverage); it runs before beta values exist and does not call IAM's Law, M, or any derived law quantity.

**How it works.** This row is the chain's Stage 0 intake gate (stage_0_intake.py), run once per IDAT pair before any methylation call, deconvolution, or law-based reading exists, and it calls none of IAM's Law's pieces or derived quantities: it is a file- and probe-quality screen on raw array signal, upstream of the law. Step by step: step_0_3_integrity_hash computes the SHA-256 of both Grn and Red IDAT files and compares file size and hash against prior intakes of the same Sentrix ID, flagging a re-transmission or re-run; the control-probe step (Step 0.4) reads Illumina's bisulfite-conversion, hybridization and extension control probes and passes or fails each; Step 0.5 reads each probe's detection p-value; Step 0.6 reads each probe's bead count; Step 0.7 folds detection and bead results into one sample-level call rate, read against the 0.98 and 0.93 lines held in intake_thresholds_v1.json; Step 0.7b reads HM450 reference-CpG coverage against the 0.80 line and tags the platform. The six results are ANDed into one accept/quarantine decision at the sample level, before any CpG-, pixel-, or molecule-level output is produced.

**Why it is built this way.** Every choice here is a measurement choice, not a law choice, because this gate runs before any quantity the law governs exists. The checksum and file-size check guard against a corrupted or duplicated transmission, which no downstream statistic can detect once it is treated as real data. The bisulfite-conversion, hybridization and extension control probes test the chemistry steps that, if they fail, make a CpG's measured intensity indistinguishable from noise: reading a failed-chemistry probe as a methylation call would hand the Locator and the Deconvolver a number with no relation to the true CpG state. Detection p-value and bead count are per-probe signal-strength and replicate-count checks; folding them into one sample-level call rate against fixed lines (0.98, 0.93) avoids passing a sample on probe-by-probe luck. The 80% HM450 reference-CpG coverage line exists because the Deconvolver's atlas markers are fixed; below it, too many markers are simply absent, not merely noisy, and no amount of correction downstream restores a marker that was never measured.

**How it was tested.** release_check_v3.py's check E2 exercises the HM450 reference-CpG coverage sub-gate (Step 0.7b) directly: a bundled 450K IDAT pair is run end to end, Stage 0.7b quarantines the array for too few of the EPIC-specific neutrophil sites, and the run must exit 2 and write nothing, that is the known answer this check reads. E1 exercises the overall Stage 0 decision gate (Step 0.9, PROCEED) end to end on a bundled EPIC pair, confirming the gate runs and advances a passing sample, but it does not plant a failure on any individual sub-check.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K23](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k23).

**What is new against the field.** The field already does every piece of this: ENCODE WGBS-style file and conversion QC, Illumina's own bisulfite-conversion, hybridization and extension control probes, minfi's detection p-value calling (Aryee et al. 2014), and routine bead-count and array reference-coverage thresholds are all established array QC practice, and this row claims none of them as original. What this row adds is wiring: it collects those established checks into one explicit Boolean ACCEPT condition that gates entry into this chain's law-based readings, so that no beta value, CpG-level call, region reading, or molecule-level reading is produced for a sample that fails any one of file integrity, control-probe performance, detection p, bead count, or the 80% HM450 reference-CpG coverage line. The novelty, if any, is the gate's placement and completeness in this pipeline, not a new QC method.

**In power-system terms.** *telemetry data-quality validation before the scan is accepted* (same job). Every point is checked for quality flags and plausibility before it enters the estimator. An array sample is held at intake unless its file, control probes, detection p-values, bead counts and reference coverage all clear their thresholds.

**Other inputs.** SHA-256 checksum and file size (file-format integrity checks); Illumina HM450 control-probe metrics for bisulfite conversion, hybridization, and extension; per-probe detection p-values; per-probe bead counts; an 80% HM450 reference-CpG coverage threshold; all read by stage_0_intake.py.

**In the chain.** [stage_0_intake.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_0_intake.py)

**Credit.** References: Aryee et al., Bioinformatics 30, 1363-1369 (2014), doi:10.1093/bioinformatics/btu049.

**Beware.** Arrays cover a fixed subset of CpGs, so samples near the 80% reference-CpG coverage threshold leave gaps in the atlas markers used for deconvolution; probes failing detection p or bead count are lost from scoring. The detection p-value uses a normal background from the negative controls, not minfi's detectionP; the two are not reconciled.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k24"></a>
### Copy overdispersion (read-half phi)

**Basis:** MEASURED BY ROLE

**Read against.** STATISTICS: Compares excess variance to binomial counting-noise convention, not IAM's Law pieces or a calibration term.

**Question.** How much more scattered are a sample's own methylation calls, across independent halves of its reads, than plain binomial counting would predict?

**Purpose.** Measures the sample's own overdispersion of methylation calls from two independent halves of its reads, so every Deconvolver fit, jackknife error and sampler uses the scatter actually present in that run rather than an assumed inflation factor.

**Equation.** `phi = sum_over_units [ (p_a - p_b)^2 ] / sum_over_units [ p(1-p) * (1/n_a + 1/n_b) ], summed over CpG units with >= 10 calls in each half, and the pooled level's own bias removed: the pooled level comes from the same calls, so E[p(1-p) as read] = p(1-p)(1 - phi/N) with N = n_a + n_b, which at phi = 1 is the finite-sample correction N/(N-1); phi is the fixed point of this relation, floored at 1`

**What it does.** Because a methylation level comes from finitely many DNA molecule copies, not from an idealized binomial draw, splitting a sample's reads in half and comparing the two halves' calls reveals extra scatter beyond counting noise. Phi captures that real excess variance for the meter as it is actually running in that sample, rather than assuming a single fixed inflation factor for every run. Every Deconvolver fit, jackknife error bar, sampler and filter that reports a methylation level's uncertainty depends on this number being the sample's own, not a borrowed nameplate value.

**IAM's Law used.** none: phi is a meter-burden calibration of the instrument's own call variance in this run; it is not an entropy-functional quantity computed from M, EPS_LAW, Q_CELL or any LND/E-domain function, and downstream fits consume it as an input rather than the law module producing it.

**Why it is built this way.** Splitting a sample's own reads into two independent halves measures the real molecule-copy and read-depth scatter present in that particular run, rather than assuming counting alone or borrowing one dispersion value for every sample; because the split is the counter's own random halves, person and cell-mixture effects cancel in the comparison (the same construction as a cosmic-microwave-background half-mission noise map), leaving only the meter's own extra scatter. The pooled-level bias is removed by solving the exact relation between the pooled binomial variance and phi rather than ignoring the known finite-count bias of p(1-p), which would otherwise understate phi systematically. The adaptive per-half cutoff (10 calls, falling to 5, 3, then 2, with a 200-unit floor before giving up) trades resolution for enough qualifying units in thin or low-depth samples such as cell-free DNA, without ever accepting fewer units than needed for a stable estimate. Phi is never let fall below 1.0 because extra scatter cannot be negative; allowing it below the counting value would understate every downstream variance (the Deconvolver's fit and jackknife, the Locator's and Globe's nulls), narrowing intervals and inflating false discoveries.

**The code.** How the code carries this out, how it is tested and how to change it: [the Decoder, K24](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/manual/OM_v4_decoder.md#walk-k24).

**What is new against the field.** The field already estimates overdispersion beyond simple binomial or Poisson variance through quasi-likelihood dispersion parameters, credited here to McCullagh and Nelder's Generalized Linear Models (1989), and through beta-binomial models for methylation counts specifically (DSS, methylKit). What this row adds is not a new dispersion concept but a specific per-run, per-sample estimator: it splits that sample's own sequencing reads into two independent halves and measures the real excess variance between them directly, at CpG-unit or pixel resolution, with an explicit finite-sample bias correction solved exactly from the pooled-level relation, rather than fitting one dispersion parameter across a whole dataset or assuming a fixed nominal value. It replaces, and is flagged whenever it falls back to, the chain's earlier fixed counting floor, so that every downstream fit, jackknife, sampler and false-discovery null carries the overdispersion actually present in that run instead of a borrowed nameplate figure.

**In power-system terms.** *measurement variance estimated from redundant meters* (same job). Where two meters read the same quantity, their disagreement gives the real measurement variance, which then weights the estimator. The sample's two read halves give its own overdispersion, and every share fit, error and sampler uses that measured scatter instead of an assumed factor.

**Other inputs.** Per-unit read-half call counts n_a, n_b and methylated counts (to form p_a, p_b, pooled p) from the sample's own sequencing reads; unit inclusion threshold of >= 10 calls per half; no inputs from the law module.

**Why it is measured, not derived.** Phi is a property of the sample itself: the real molecule-copy and read-depth variance of methylation calls in that particular run's two read halves. IAM's Law gives the thermodynamic push and the reference entropy behavior, not the finite-sampling/copy-number scatter of a given sequencing run, so a fixed assumed dispersion value can never stand in for measuring it directly each time.

**In the chain.** [stage_deconv_tools.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_deconv_tools.py)

**What it produces.** [Read halves (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-halves); [Read halves agreement](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves).

**Credit.** Plain-words: read-half overdispersion statistic for methylation call counts. Borrowed method: quasi-likelihood overdispersion (dispersion parameter), credit McCullagh & Nelder, Generalized Linear Models, 1989.

**Beware.** On known-answer tests, the measurement met the bar at phi 1.0 and 2.5, but read 0.7% high at phi 1.5, which did not meet the bar. Units require at least 10 calls in each half, so low-depth cfDNA samples supply fewer units. The two halves are random splits of the same library's reads, so phi measures technical overdispersion of the counting (copies, within-unit heterogeneity, meter noise); it is not a comparison of independent biological replicates. The correction (1 - phi/N) is exact for phi = 1 and a first-order form above it, which may be why the known answer at phi 1.5 read 0.7 % high; that check is open. This phi is the read-half overdispersion ratio (1 for pure counting noise), not the law's PHI = 0.1464. Copy noise is read for the whole sample only. Read for each found cell it cannot be told apart from the library's own spread between molecules, and in a mixture the noise of a large cell is attributed to small ones; it is listed among the open questions for researchers with long-read or time-course data.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="row-k25"></a>
### Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)

**Basis:** DERIVED (counting) and MEASURED BY ROLE (resampling)

**Read against.** STATISTICS: Compares excess variance to binomial counting-noise convention, not IAM's Law pieces or a calibration term.

**Question.** How far could this sample's reading move if the same cells were read again, from this run's own counts, so that every reading carries its own uncertainty into the operating range?

**Purpose.** Gives every whole-sample reading its own uncertainty from this run, so each reading's operating range can be drawn, an exceedance told from counting, and no reading printed bare. Added after the line-by-line report audit found 53 measured readings with no uncertainty.

**Equation.** `Counts: SE(h) = sqrt( h (1 - h) / n x phi ), h = losses / chances, n the chances, phi the run's copy overdispersion (the read halves' agreement squared); a reading f(h) built from h by the law's functions carries SE(f) = |df/dh| SE(h) (kicks held: SE / (h (1 - h)); phi: that / M; ATP equivalents per restore: through ODDS_OF_PUSH and COINS_OF_PUSH). Genome-wide sums (angles to the law and to the atlas, alarm, fidelity, power factor, halves): SE = the spread of the reading over 200 resamples of genome blocks (500 contiguous units, about 2-3 Mb), each recomputed from the blocks' own subtotals. The SE is u in the operating range 1 x exp(+/- 2 sqrt(u^2 + W^2)).`  
*Symbols:* {'h': "the steady-state maintenance error counted on the sample's molecules (isolated losses over chances)", 'n': 'the held-error chances counted', 'phi': "the run's copy overdispersion: the two random read halves' disagreement over counting alone, squared ([Copy overdispersion (read-half phi)](#row-k24)'s measurement in the Sphere's form)", 'f': "any reading built from h by the law's functions", 'u': "the reading's relative SE, the sample's own metering term", 'W': "the person-to-person width (measured once; the person's sixth cancels against the same person's earlier sample)"}

**What it does.** Every reading the report prints must carry its own uncertainty, or its operating range cannot be drawn and an exceedance cannot be told from counting. A reading that is a count (a steady-state maintenance error is losses over chances) has an uncertainty the counts themselves give: the binomial error of the count, widened by how much more the run's calls scatter than counting alone, which the two random halves of its reads measure. Readings built from that count by the law's own functions (the energy held per mark, the share of each ATP held, the ATP equivalents per restore) carry the same uncertainty through those functions; nothing new is measured. Readings that are sums over the whole genome (the angle to the law, its alarm over the counting floor, the fidelity, the power factor) scatter with the genome's real departures as well as with counting, so their uncertainty is read by resampling the sample's own genome blocks: runs of neighboring units, kept together because neighbors share their domain. The uncertainty is only the sample's own term u; the operating range adds the person-to-person width W, and against the same person's earlier sample the person's sixth of W cancels. Neither the reference point nor the gauge's marks move.

**IAM's Law used.** The counting SEs pass through the law's functions (E_OF_EPS for the energy held, PHI_OF_ODDS with M for the share of one ATP, ODDS_OF_PUSH and COINS_OF_PUSH for the ATP equivalents per restore); the SE enters the operating range through OPERATING_HALFWIDTH, WITHIN_PERSON_HALFWIDTH and SHARED_OFFSET_HALFWIDTH (with PERSON_SHARE, the person's sixth). It never changes a law value.

**How it works.** After the Sphere sums the sample's units into its whole-sample readings, two steps add each reading's SE. (1) The hold readings: the steady-state maintenance error h = losses / chances over the units read; its SE is sqrt(h (1 - h) / n) times the square root of the run's copy overdispersion (the read halves' agreement squared, at least 1); the energy held per mark, the share of each ATP held and the ATP equivalents per restore take their SEs through the law's own functions (derivatives exact or by a centered difference of the law module's function). (2) The genome-wide sums: the units, which lie in genome order, are cut into blocks of 500; for each block the subtotals each reading needs are kept (squared angles and units read, squared counting floors, read-half disagreement and its floor, squared angles to the atlas); 200 resamples draw the blocks with replacement (a multinomial weight per block), each reading is recomputed from the weighted subtotals exactly as from the units, and its SE is the spread over the draws. Each SE is written beside its reading (<reading>_se), with the method (hold_se_basis, block_se). Every other measured whole-sample reading takes its uncertainty in one step run on the finished record (stage_se_fill.fill): a rate's binomial error on its own chances times the run's copy overdispersion, a fitted line's covariance with counting weights, first-order propagation to quantities built from them; a percentile by a bootstrap over tiles and a clustering ratio by its shuffle spread, where they are computed.

**Why it is built this way.** The counts carry their own error, so where a reading is a count its uncertainty is derived, not estimated: the same rule as the long form's operating width (the counting part derived per sample) and as the counter's exact ratio. Only where a reading is a sum over the genome, whose scatter includes real departures, is the scatter measured, and then from the sample's own genome, in blocks so that neighbors sharing a domain are not counted as independent.

**How it was tested.** Planted check W_SPHERE_BLOCK_SE: a Sphere of 3,000 units read 40 times with fresh counting noise; for each reading the SE from one sample is compared with the scatter of the reading across the 40 replicates: steady-state maintenance error 1.10, energy held 1.11, share of one ATP 1.12, halves 1.06, angle 0.78, alarm 0.80 (bar: within a factor 1.6).

**How to change or replicate it.** BLOCK_UNITS and BLOCK_BOOT in stage_law_sphere.py set the block length and draws; the counting SE follows any change to the law's functions automatically, since it passes through them.

**What is new against the field.** The field reports a methylation statistic with a confidence interval from its control group or a bootstrap over samples. Here each reading of one sample carries its own metering uncertainty, from its own counts and its own genome, and that uncertainty enters an operating range around a reference point derived from physics.

**In cosmology.** *Planck's noise and error estimation: the noise of each map read from the data's own splits (half-ring and half-mission difference maps), and the errors of statistics summed over the sky estimated from the data and from simulations that keep the sky's correlations.*.

**Why cosmologists invented it.** Cosmologists needed each map's noise measured from the instrument's own data, not assumed, so that a departure could be told from noise; splitting the data and differencing the halves cancels the sky and leaves the noise.

**How IAMCell adapts it.** The sample's two random read halves play the half-mission's part (they give the run's copy overdispersion); the counts give the counting error directly; sums over the genome are resampled in genome blocks, as sky statistics keep the sky's correlations.

**In power-system terms.** *meter accuracy class (metering uncertainty)* (same job). A revenue meter states its accuracy class, and the operator adds it to the load's normal variation before calling a reading out of range. Here each reading states its own metering error, from this run's counts, and the operating range adds the person-to-person width before a reading is called an exceedance.

**Other inputs.** The sample's own counts at its units (held losses and chances; calls in each read half) and its Sphere layers per unit; nothing from control samples.

**Derivation.** Counting: var(h) = h (1 - h) / n for n chances, times the run's overdispersion; first-order propagation through the law's functions. Resampling: the reading is a ratio of genome sums, so resampling blocks of those sums and recomputing gives its sampling spread with the genome's own correlation kept inside the blocks.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAMCell/blob/instrument/IAMCell_Instrument/chain/stage_law_sphere.py)

**What it produces.** [Alarm over the counting floor](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law); [Angle to the atlas (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms); [Angle between law and atlas (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-atlas-rms); [Angle to the law (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-rms); [ATP equivalents per restore](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-coins-per-restore); [State fidelity to the law](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-fidelity-law); [Read halves agreement](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves); [Steady-state maintenance error (Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-err); [Retention energy (kicks held), kT](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-kicks-held); [Efficiency phi](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-phi); [Power factor](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-power-factor).

**Credit.** Counting error and its propagation: Gauss; the guide to the expression of uncertainty in measurement (GUM, JCGM 100:2008) for the k = 2 coverage. Overdispersion: McCullagh and Nelder (1989). Block resampling of a dependent series: Kunsch (1989), the moving-block bootstrap; Efron (1979) for the bootstrap.

**Beware.** The genome-block resample reads 0.78-0.80 of the true scatter for the angle readings on the planted Sphere (inside the bar, slightly narrow, as block resampling is with few blocks); the block length (500 units) is set, not derived. The counter's own readings (coupling, loss runs, tiles), the unmethylated side's (D, kappa, n_b, t, the drive slope), Methylation entropy reading and the islands meter take their counting SEs from their own counts in their own stages, built next with planted checks.

[Back to contents](../IAMCell_Instrument_Handbook.md#contents)


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)
