[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


<a id="sec-arrays"></a>
## 4.7 The array route (450K and EPIC)

The same readings on methylation arrays.

| Row | Question | Basis |
|---|---|---|
| [Array intake QC (control probes, detection p, bead counts, call rate, sex)](#row-r01) | Does this IDAT pair, or a beta table already calibrated at Stage 1, meet the file-integrity and probe-quality thresholds required before any CpG methylation calibration is attempted? | RULE |
| [noob background and dye-bias calibration; SNP-probe array noise read](#row-r02) | After converting raw array intensities to a methylation beta value, how much of what we see is background fluorescence and dye-channel bias, and how noisy is this particular array according to its own built-in SNP genotyping probes? | ESTABLISHED |
| [Array noise index and gate](#row-r03) | How noisy is this array's SNP-probe signal around its expected genotype clusters, compared to the reference arrays' range, and should the sample pass the gate before its methylation calls are used? | MEASURED |
| [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](#row-r05) | What is the per-CpG reference methylation level (beta value), and its person-to-person and lab-to-lab spread, for each of the 79 array-covered cell/tissue types? | MEASURED |
| [Normalized methylation entropy at identity CpGs (arrays)](#row-r06) | At the CpGs used to call cell identity on the array, how does the observed methylation entropy compare to the reference entropy level the law sets for this sample's mixture, once that reference is carried through the array's own measurement scale? | DERIVED |
| [Spatial clustering of departures (arrays)](#row-r07) | On array platforms, do identity-site departures from the reference level clump together along the genome into domains, rather than occurring independently probe-to-probe? | STATISTICS |
| [Array globe of per-CpG departure from atlas](#row-r09) | At each CpG probed on the methylation array, how far does the measured methylation level sit from its atlas reference, expressed in reference widths and summarized in blocks of ten consecutive sites? | STATISTICS |
| [Fisher-Rao distance from the expected reference state (arrays)](#row-r10) | On a methylation array platform, which CpG site groups have moved away from the derived reference methylation level, measured as a distance in the natural geometry of probability rather than a flat difference? | DERIVED |
| [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](#row-r11) | Once a given methylation array's own hybridization line and probe noise are folded in, what held (methylated) and bare (unmethylated) CpG levels does IAM's Law predict, and how far off that predicted line — in angle — does the array's own island and shore readings actually fall? | MEASURED BY ROLE |
| [Derived physics in the array readings (law levels through the array transfer, pooled sites)](#row-r12) | Once a methylation array's pooled-site (island) beta values are available, what law-domain levels — hold fraction, stray fraction, held-coin count — do they give for each island, without comparing to a control cohort? | DERIVED |
| [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](#row-r13) | Does this array read its levels on the same scale as the reference arrays, and if not, what straight map per probe design brings it there, using only sites whose level is fixed in every cell type? | MEASURED |
| [Foreign DNA template fit, arrays](#row-j03) | Does a template not in the atlas explain part of the sample? | statistics |

<a id="row-r01"></a>
### Array intake QC (control probes, detection p, bead counts, call rate, sex)

**Basis:** RULE

**Read against.** STATISTICS: thresholds are counting/QC conventions (call rate, bead counts, detection p), not IAM law pieces.

**Question.** Does this IDAT pair, or a beta table already calibrated at Stage 1, meet the file-integrity and probe-quality thresholds required before any CpG methylation calibration is attempted?

**Purpose.** Gates every array input (an IDAT pair from HM450K, EPIC v1 or EPIC v2, or a beta table already calibrated at Stage 1) on file integrity, platform match to the header, control probes, detection p, bead counts, reference-CpG coverage and specimen label, so quality problems never pass into calibration, deconvolution or scoring.

**Equation.** `Accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; via SeSAMe, no planted check yet covers this); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80%, specimen word. Constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.`  
*Symbols:* IDAT pair = raw green/red channel intensity files from the Illumina scanner; nSNPsRead = SNP-count field in the IDAT header used to fingerprint the array platform; HM450K/EPIC v1/EPIC v2 = Illumina 450K, 850K and 935K methylation array platforms; SHA-256 = file checksum confirming the IDAT was not corrupted or truncated in transfer; control probes = Illumina's built-in bisulfite-conversion, hybridization and extension controls; detection p = per-probe p-value that the methylated/unmethylated signal exceeds background; bead count = number of bead replicates read per probe; call rate = fraction of probes passing detection across the array; HM450 reference-CpG coverage = fraction of the cross-platform CpG reference set present on this array; specimen word = sample-identity tag carried in the file metadata

**What it does.** This is the gate before any DNA methylation calibration happens: it asks whether the raw IDAT pair, or an already-calibrated beta table handed up from Stage 1, is technically trustworthy enough to proceed. A bisulfite sequencing-style array run with failed conversion controls, too few beads, low call rate, or a declared platform that does not match the header is refused here rather than silently propagated into downstream CpG-level calculations. Getting this right matters because every later methylation entropy, epipolymorphism, or deconvolution step inherits whatever quality problems slip past intake.

**IAM's Law used.** none: this is an instrument- and file-format-level accept/refuse gate on raw array data, run before any CpG methylation value is calibrated or scored; no entropy-law reading of a reference level, hold, or stray occurs at this stage

**How it works.** Stage 0, intake of an array (stage_0_intake.py). Steps: arrival of the IDAT pair; a sample manifest; SHA-256 integrity and re-transmission check; platform read from the IDAT header (nSNPsRead) against the declared HM450K, EPIC v1 or EPIC v2; control probes (bisulfite conversion at least 0.80, the spread between high and low hybridization controls at least 2.0, extension balance between 0.2 and 5.0); detection p per probe at 0.01 with a detected-fraction gate; bead counts (at least 3 beads, warn-only); sample call rate; at least 80 % coverage of the HM450 reference CpGs; sex check by the minfi getSex rule (cutoff -2.0) against the declared sex; then a decision gate (proceed, proceed with penalty, quarantine). Specimen words choose the route only. Thresholds come from Runtime Matrices/Intake/intake_thresholds_v2.json. Output: the stage0 record, with a five-part explanation (measured, limit, source of the limit, meaning, what to do) for every stop.

**Why it is built this way.** Every later reading inherits the array's technical state; a failed conversion, a swapped label or a thin array must stop here, not silently move downstream. The control-probe limits are calibrated on reference arrays from three laboratories; the sex check catches mislabels. Each stop prints its own explanation so a laboratory can act on it. These are measurement rules of the platform; the law has no term for hybridization or bead counts.

**How it was tested.** Release checks: V9 (release_check_v4.py) constructs every kind of Stage 0 stop and requires each to stop and carry its five-part explanation, while a clean array proceeds; E1 and E2 (release_check_v3.py) run bundled EPIC and 450K IDAT pairs end to end; E6 checks specimen refusals. The release check runs these from a fresh clone and exits 0 only when every check passes; a check that cannot run counts as a FAIL, never as a pass, and is never skipped silently.

**How to change or replicate it.** Thresholds in intake_thresholds_v2.json; constants (DETECTION_P_THRESHOLD, BEAD_COUNT_MIN, HM450_COVERAGE_MIN, SEX_GETSEX_CUTOFF) in stage_0_intake.py. Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Array intake QC is standard (Illumina control metrics, minfi). This row adds nothing new in method; what it adds is that every stop is explained in five parts and none is silent. The thresholds of the control-probe gates were calibrated on reference arrays of three laboratories, and the sex check follows minfi's getSex rule; both are the field's conventions, kept so that a laboratory can compare the chain's intake with its own.

**In power-system terms.** *telemetry data-quality validation before the scan is accepted* (same job). Each point is checked for integrity, quality flags and plausibility before it enters the estimator. Every array input is checked for file integrity, platform match, control probes, detection p-values, bead counts, reference coverage and specimen label.

**Other inputs.** Illumina IDAT file header fields (platform type, nSNPsRead); Illumina manifest-defined control probe design for HM450K/EPIC v1/EPIC v2; SeSAMe decoding path for EPIC v2 (935K); no planted check yet covers this path; detection p-value and bead-count tables computed per probe; HM450 reference-CpG list used for the 80% coverage check; none of these are constants in stage_law_constants.py.

**In the chain.** [stage_0_intake.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_0_intake.py)

**What it produces.** [Probes with a value](HB_6_everything_iamcell_reports.md#res-array-visibility-probes-with-value); [EPIC v2 through SeSAMe](HB_6_everything_iamcell_reports.md#res-epic-v2); [Hard failures at intake](HB_6_everything_iamcell_reports.md#res-hard-failures); [Intake (arrays)](HB_6_everything_iamcell_reports.md#res-intake); [Array platform](HB_6_everything_iamcell_reports.md#res-intake-array-type); [Bead-count check](HB_6_everything_iamcell_reports.md#res-intake-bead-qc); [Call rate](HB_6_everything_iamcell_reports.md#res-intake-call-rate); [Call-rate status](HB_6_everything_iamcell_reports.md#res-intake-call-rate-status); [Control-probe check](HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc); [Control-probe measurements](HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc-metrics); [Detection-p check](HB_6_everything_iamcell_reports.md#res-intake-detection-qc); [EPIC identity-site coverage](HB_6_everything_iamcell_reports.md#res-intake-epic-identity-site-coverage); [450K coverage gate](HB_6_everything_iamcell_reports.md#res-intake-hm450-coverage-gate); [450K reference coverage](HB_6_everything_iamcell_reports.md#res-intake-hm450-reference-coverage); [File integrity](HB_6_everything_iamcell_reports.md#res-intake-integrity-status); [Probes with 3 or more beads](HB_6_everything_iamcell_reports.md#res-intake-pct-probes-bead-count-ge-3); [Probes detected](HB_6_everything_iamcell_reports.md#res-intake-pct-probes-detected-p-le-01); [Sex predicted from the array](HB_6_everything_iamcell_reports.md#res-intake-predicted-sex); [Sex check](HB_6_everything_iamcell_reports.md#res-intake-sex-check); [Borderline checks](HB_6_everything_iamcell_reports.md#res-intake-stage0-borderline); [Stopping checks](HB_6_everything_iamcell_reports.md#res-intake-stage0-hard-fail); [Intake verdict](HB_6_everything_iamcell_reports.md#res-intake-stage0-verdict); [Stage 1 record](HB_6_everything_iamcell_reports.md#res-intake-stage1-qc).

**Credit.** Illumina/minfi QC

**Beware.** The EPIC v2 route through SeSAMe has no planted check yet. A declared platform that does not match the IDAT header is refused. Arrays near the 80% reference-CpG coverage threshold carry fewer atlas markers.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r02"></a>
### noob background and dye-bias calibration; SNP-probe array noise read

**Basis:** ESTABLISHED

**Read against.** CALIBRATION: Noob/dye-bias correct array chemistry; SNP probes read instrument noise floor, not IAM's Law.

**Question.** After converting raw array intensities to a methylation beta value, how much of what we see is background fluorescence and dye-channel bias, and how noisy is this particular array according to its own built-in SNP genotyping probes?

**Purpose.** Converts raw IDAT fluorescence into per-CpG beta values by removing background (noob) and dye bias and rescaling the probe designs, and reads the array's own noise floor from its SNP genotyping probes, so every later array reading starts from corrected beta values.

**Equation.** `noob background and dye-bias; beta = M / (M + U + 100); self-tare II`

**What it does.** This step turns raw IDAT fluorescence into the beta value used everywhere downstream as the per-CpG methylation read-out, by stripping background signal (noob) and correcting the systematic dye bias between probe designs before rescaling to the array's own layout. The SNP probes are genotype controls rather than CpG sites, so their scatter is read as a direct estimate of this array's intrinsic noise floor, not as any methylation signal. Everything that follows — maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, entropy or epipolymorphism statistics, deconvolution of cfDNA — depends on beta values that have already passed through this correction, so it has to be settled first and is strictly a fluorescence-to-beta conversion, not a biological measurement.

**IAM's Law used.** none: this is pre-processing that produces the beta value the law later scores; it corrects raw array fluorescence and platform dye chemistry, it does not read a methylation hold-state, so no EPS_DOMAIN/LND_DOMAIN/E_DOMAIN call applies here

**How it works.** Stage 1 (stage_1_idat_calibration.py) turns one array's raw IDAT pair into calibrated beta values with the standard per-sample preprocessing in methylprep 1.7.1 with pinned Illumina manifests: noob background correction (normal-exponential, from the array's own out-of-band probes) and dye-bias correction, with probe-type normalization, using only the patient's own on-chip control and out-of-band probes. Array type is detected from the probe count. Beta = M/(M + U + 100). Then Stage T step 1, self-tare II (stage_t_selftare.selftare_map): per probe design, beta' = Lr + (beta - L)(Ur - Lr)/(U - L), mapping this array's own low and high fixed-site anchors L, U onto the frozen reference scale Lr, Ur. A SNP-probe noise model, sigma^2(beta) = a + b beta(1 - beta) from the array's own SNP probes, exists in the toolkit (stage_4_6_patient_cmb.snp_noise), not in Stage 1.

**Why it is built this way.** Without dye-bias and type normalization the methylated peak sits near 0.85 instead of 0.95 and inflates every later reading (the reason given in the stage). Using only the array's own probes keeps the step free of any cohort. The self-tare maps each array onto one frozen scale by its own fixed sites, so no other person enters. These are calibrations of the platform's chemistry and optics; the law supplies nothing here.

**How it was tested.** Release checks: E1 and E2 (release_check_v3.py) run Stage 1 on bundled EPIC and 450K IDAT pairs; F1 pins the frozen inputs (including the self-tare matrix) by sha256; E3 sets self-tare fixed sites to the reference scale on a constructed specimen. The release check runs these from a fresh clone and exits 0 only when every check passes; a check that cannot run counts as a FAIL, never as a pass, and is never skipped silently.

**How to change or replicate it.** Pinned methylprep version and manifests in stage_1_idat_calibration.py; the self-tare matrix Runtime Matrices/Stage_T/selftare_typeII_EPIC_v1.json (a frozen input; changing it changes its sha256 in FROZEN_INPUTS). Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** noob (Triche et al. 2013, as implemented in methylprep and minfi) and dye-bias correction are standard. Nothing new is claimed for Stage 1; the self-tare onto a frozen scale by each array's own fixed sites is a chain convention. A researcher can reproduce Stage 1 with methylprep 1.7.1 and the pinned manifests; the self-tare uses only the array's own fixed sites mapped onto a frozen scale, so no other person's array enters the calibration.

**In power-system terms.** *transducer offset and gain correction, with a meter check on known test points* (same job). Each channel is corrected for offset and gain, and the meter is checked on inputs of known value. Raw fluorescence is corrected for background and dye bias, and the array's own noise is read from its genotyping probes, whose true values are known.

**Other inputs.** M and U intensities from IDAT files (Illumina methylation array platform); offset constant 100 (established methylprep convention); noob normal-exponential background parameters fit per array batch; per-design self-tare II rescale factors; SNP control-probe intensities from the array manufacturer's design

**What it produces.** [Probes detected (Stage 1)](HB_6_everything_iamcell_reports.md#res-stage1-detection); [Probes carried forward](HB_6_everything_iamcell_reports.md#res-stage1-n-cpgs).

**Credit.** noob (methylprep)

**Beware.** SNP probes report genotype, not methylation, and are used only as a noise read; background parameters are fitted per array batch, so mixed batches need the correction run per batch.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r03"></a>
### Array noise index and gate

**Basis:** MEASURED

**Read against.** CALIBRATION: Measured against laboratory's own reference-array spread, a measured-by-role calibration, not IAM's Law.

**Question.** How noisy is this array's SNP-probe signal around its expected genotype clusters, compared to the reference arrays' range, and should the sample pass the gate before its methylation calls are used?

**Purpose.** Reads how far the array's SNP genotyping probes blur away from their three expected genotype clusters (0, 0.5, 1) and blocks deconvolution and scoring on any array whose noise exceeds the range seen on the laboratory's reference arrays.

**Equation.** `noise index from SNP probes' spread around 0, 0.5, 1`  
*Symbols:* {'SNP_probe_beta_values': "beta-value readings from the array's built-in SNP genotyping control probes", '0, 0.5, 1': 'expected beta-value cluster centers for the three genotype calls (homozygous unmethylated allele, heterozygous, homozygous methylated allele) these probes should resolve to', 'spread(...)': 'dispersion of probe signal around each expected center, reported in bits', 'noise_index': 'the resulting per-array noise score', 'reference_array_spread_threshold': "the acceptable spread set from the laboratory's own batch of reference arrays", 'gate': "pass/fail flag that admits or blocks a sample's methylation calls from entering the chain"}

**What it does.** This is an array-platform quality gate: SNP genotyping control probes on the methylation array should cluster tightly at 0, 0.5, and 1 (DNA methylation beta-value calls for homozygous-unmethylated, heterozygous, and homozygous-methylated alleles), and any blur around those three points is read out as a noise index. The gate compares that noise against the spread seen on the laboratory's own reference arrays and blocks downstream CpG methylation calls, deconvolution, or entropy/epipolymorphism scoring on any array that fails it.

**IAM's Law used.** none: this is a meter reading from the array platform's built-in SNP control probes (background-noise QC), not a reading of IAM's Law

**How it works.** The array noise index as the code computes it (conductor_v3.noise_index). Over 48,528 EPIC sites that every purified blood group holds fixed (group mean at most 0.03 or at least 0.97, group SD at most 0.02; no neutrophil identity site; the identity-site floors folder under Runtime Matrices (file noise_sites_EPIC_v1.json)), it takes the mean binary entropy H(beta) in bits of the sites measured on this array, before the self-tare. If fewer than 90 % of the sites are measured, the index is not formed and the gauge state is withheld with the reason. The gate N_max is the top of the reference arrays' range (noise_gate_EPIC_v1.json): above it, the gauge state of the array reading is withheld unless the reading is tared. Output: noise_index, noise_sites_measured, noise_gate_N_max. Resolution: one number per array.

**Why it is built this way.** At sites every blood cell holds fixed, any entropy above zero is the array's own noise (hybridization, background, probe chemistry), not biology. Reading it in the same unit as the identity-site entropy (bits) puts the noise on the reading's own scale. The gate is set from reference arrays because array noise is a property of the platform and laboratory, measured, not derived; the law has no term for it.

**How it was tested.** Release check E8 (release_check_v3.py): with 10,000 noise sites removed (below 90%), the array returns its reading as a number, with no gauge state, no gauge drawn, and a plain explanation. No planted check yet covers the gate's value. This means a change to the code would not cause any check to fail, so the step's output depends on code review and the upstream checks named here until a planted check with a known answer is written.

**How to change or replicate it.** The site list and gate files in the identity-site floors folder under Runtime Matrices (frozen inputs, pinned by sha256); MIN_NOISE_FRACTION and noise_index in conductor_v3.py. Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Array noise is assessed in the field from control probes, detection p-values and SNP-probe outliers. New: a noise index read as entropy at sites every blood cell holds fixed, in the same bits as the reading it gates. No prior use of this form has been identified. The gate itself is measured on reference arrays, as array gates are in the field.

**In power-system terms.** *meter test at known points (a meter outside its accuracy class is removed from service)* (same job). A meter is tested at known reference points, and one that scatters beyond its accuracy class is taken out of service. The genotyping probes have three known values (0, 0.5, 1); an array whose spread around them exceeds the laboratory's reference range is blocked from scoring.

**Other inputs.** SNP control-probe beta values and their three expected cluster centers (0, 0.5, 1), as output by the array platform; the acceptable spread (reference range) is set from the laboratory's own batch of reference arrays; units (bits) are as given by the array software

**Why it is measured, not derived.** The noise index is a property of this particular array platform and this particular laboratory's reference-array batch — probe hybridization noise and batch-to-batch spread are instrument/laboratory calibration facts, not a cell-biology quantity that follows from M = DG_ATP/(N_A k_B T); IAM's Law has no term for array hybridization noise, so it cannot supply this number.

**Beware.** The gate's acceptable range comes from the laboratory's own reference-array batch, so a laboratory with few reference arrays has a less certain gate.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r05"></a>
### Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it

**Basis:** MEASURED

**Read against.** CALIBRATION: Empirical array platform/lab reference atlas pooled across donors/studies, not derived from IAM's Law.

**Question.** What is the per-CpG reference methylation level (beta value), and its person-to-person and lab-to-lab spread, for each of the 79 array-covered cell/tissue types?

**Purpose.** Holds the array-platform reference methylome: the per-CpG methylation level for each of 79 cell and tissue types pooled from 21 source studies, with its person-to-person and laboratory-to-laboratory spread, used to identify and deconvolve a sample's cells before any site is scored on IAM's Law.

**Equation.** `per-CpG reference levels, 79 types, 21 sources`

**What it does.** This row holds the array-platform ruler: the measured methylation level at each CpG for each of 79 reference cell types, pooled across 21 source studies, together with the spread seen between people and between labs. It is the address-side reference (the atlas/Globe) used to identify and deconvolve a sample's cell-type composition before any methylation site is scored against the law.

**IAM's Law used.** none: this is the atlas reference (address), not a law reading; per the input it is measured and only afterward calibrated to the law through the laboratory term (one number per laboratory/platform), not generated from M, ATLAS_TERM_LAW, or the law functions

**How it works.** The array reference methylome holds, for 79 cell and tissue types at 813,951 array sites, the posterior mean level per site and cell, its 2.5th and 97.5th percentiles, and the fitted person-to-person spread (posterior mean of the donor standard deviation), from one Bayesian fit across 21 sources (arrays and sequencing from many laboratories) with each source's offset fitted beside the cell values. The chain carries a compact copy (values rounded to 4 decimals and stored as 16-bit integers; 65535 = not measured; three parts per table) with a sequencing key mapping each array site to its CpG index in the sequencing atlas. The array Deconvolver (stage_deconv_v21) reads mu, the 95 % range and donor spread to build its reference spread and choose markers. Resolution: array site by cell type.

**Why it is built this way.** Arrays read a probe's light, not molecules, so an array sample must be identified against a reference on the same platform's sites. Pooling 21 sources into one fit, with each source's offset estimated rather than averaged in, makes the same cell measured by two laboratories one cell rather than two. Keeping the person spread and the uncertainty of each average lets the Deconvolver weight each site by how much a new person's cell can differ from the reference. This is the address side: it identifies cells before any site is read on the law.

**How it was tested.** F2 in release_check_v4.py checks that every table of the compact copy hashes to its manifest. The array Deconvolver's planted test (planted mixtures built from the atlas itself, in stage_deconv_v21) and its validation for four blood cells on arrays are recorded in the chain. The full fit's convergence diagnostics (R-hat and effective sample size per site and cell) are stored with the full atlas.

**How to change or replicate it.** The compact copy lives in Biological_Physics/MethylPhys/atlas/v2.1 (mu, mu_lo, mu_hi, donor_sd parts, sites, keys, compact_manifest.json); the full fit and its draws are in the public deposit. A new source or cell type requires refitting the hierarchical model, re-exporting the compact copy, updating the manifest, and re-running release check F2 and the array Deconvolver's planted test. The array Deconvolver reads only the named cells' columns, so the compact copy's column names must match.

**What is new against the field.** Reference methylomes for deconvolution are established (Moss et al. 2018 array atlas; the FlowSorted blood references of Salas et al.; Loyfer et al. 2023), credited, and hierarchical Bayesian models fitted by MCMC are used for methylation variance decomposition and deconvolution (for example decemedip, 2025). This row's difference is one fit across 21 sources with each source's offset fitted beside the cell values and an uncertainty and convergence record per site. Its own documentation notes that a blended atlas with posteriors is not new in itself.

**In power-system terms.** *network model database (each element's parameters with tolerances)* (same job). The network model holds each element's parameters with their tolerances, the reference every reading is solved against. The array reference methylome holds each cell type's level at each array site, with its person-to-person and source-to-source spread.

**Other inputs.** 79 reference cell/tissue types; 21 source studies; array platform beta values; chain_key atlas_v21

**Why it is measured, not derived.** These per-site, per-type beta values and their person-to-person and lab-to-lab spread come from real array measurements pooled across many donors and studies; IAM's Law derives the reference point and operating range from M and a cell's layout, but it cannot generate the empirical array ruler itself or the between-person/between-lab variation around it — that is a property of the sample population and a calibration of the array platform/laboratory.

**What it produces.** [The reference used](HB_6_everything_iamcell_reports.md#res-reference); [Sequencing atlas used](HB_6_everything_iamcell_reports.md#res-reference-atlas-v3); [Calibration terms used](HB_6_everything_iamcell_reports.md#res-reference-calibrated-terms); [Reference files checked](HB_6_everything_iamcell_reports.md#res-reference-files-checked); [Atlas columns on the law](HB_6_everything_iamcell_reports.md#res-reference-law-calibration); [References refused](HB_6_everything_iamcell_reports.md#res-reference-refused).

**Beware.** Types built from few donors or a single source carry less certain reference levels; any cell type not among the 79 cannot be identified from arrays.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r06"></a>
### Normalized methylation entropy at identity CpGs (arrays)

**Basis:** DERIVED

**Read against.** DERIVED: law-set reference mapped via array calibration, not a plain tare

**Question.** At the CpGs used to call cell identity on the array, how does the observed methylation entropy compare to the reference entropy level the law sets for this sample's mixture, once that reference is carried through the array's own measurement scale?

**Purpose.** Compares the normalized methylation entropy at an array's identity CpGs with the reference entropy level set by IAM's Law and carried through the array's own transfer, showing whether identity CpGs sit at, left of or right of the reference point without a same-run control.

**Equation.** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: the law's held level 1 - eps = 0.9555, carried through the array transfer`

**What it does.** Methylation entropy (normalized methylation entropy, NME) measures how close the methylation states are to a coin flip across identity CpGs - high entropy means more identity CpGs written toward a coin flip (the upper fixed point) at the loci used to type the sample. Rather than comparing entropy to a same-run control tare, this row pulls the reference entropy level from IAM's Law and carries it through the array's transfer function so it lands on the same beta-value footing as the observed data; the ratio [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01) then shows directly whether identity CpGs on this array are sitting at, below, or above that reference level. This matters because an array's probes and normalization do not read methylation fraction the same way bisulfite sequencing does, so the law's reference has to be translated, not just copied across.

**IAM's Law used.** Calls **Restores per loss (maintenance odds)** (`G_OVER_F`); **Reference maintenance error per methylated CpG** (`EPS_LAW`).

**How it works.** The array identity-site entropy ratio as the code computes it (conductor_v3 and its identity-site stage). At the 6,000 neutrophil identity sites on an EPIC v1 array (after Stage 1 and the self-tare), the mean binary entropy H(beta_i) in bits is divided by a reference: for isolated neutrophils, the reference entropy of purified neutrophil arrays, 0.33026 bits (the identity-site floors file, version 1.3, under Runtime Matrices); for whole blood, the mean of H(e_i) with e_i = sum_g f_g mu_g,i, the sample's own composition (NNLS on 963 markers) applied to purified group profiles. At least 90 % of the sites must be measured. A tare against at least three same-run reference arrays (Stage T step 2) gives the tared ratio. The row's law-derived reference through an array transfer is not in the code.

**Why it is built this way.** Entropy at identity sites reads writing: sites written toward the coin flip raise it toward the full surface (1 bit). Dividing by the entropy expected for the same cell mix puts the reference at 1 and the direction on the gauge. On arrays the reference is measured (purified arrays) because the array's transfer from true level to beta is a platform property; replacing it with the law's level through a measured array transfer is the open array-transfer work.

**How it was tested.** Check E3 (release_check_v3.py): a constructed whole-blood specimen equal to its composition-matched expectation must read 1, and tare against three references to 1. W_ENTROPY (wire_check_entropy.py) checks the sequencing entropy family, not this array reading. Each planted check builds a synthetic input with a known answer, runs the wired stage function on it, and compares the result with the answer by its own counting uncertainty at k = 2, the agreed bar; wire_checks.py exits 0 only when every check passes.

**How to change or replicate it.** Frozen inputs in the identity-site floors folder under Runtime Matrices (site list, reference entropy, composition profiles); code in conductor_v3.py and its identity-site stage. A law-based reference needs the array transfer built first. Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Shannon's binary entropy of a methylation level, and entropy measures of methylation in general, are established. On arrays this reading is a ratio to a measured reference, as in the field; what differs is the composition-matched reference for each sample and the tare.

**In power-system terms.** *per-unit reading of each unit against its own base* (same job). Each unit reads 1.00 pu at its own base. The entropy ratio at an array's identity CpGs is read against the law's reference carried through the array's own transfer, showing whether the cell sits at, left of or right of the reference point without a same-run control.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.5 (The slow-write rule: how much a paid restore holds); 1e.6 (The reference point: the maintained hold, from M alone). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Entropy on the array (Met-A route)](HB_6_everything_iamcell_reports.md#res-array-entropy); [mean H expected bits](HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-expected-bits); [mean H sample bits](HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-sample-bits); [Entropy ratio on the array](HB_6_everything_iamcell_reports.md#res-array-entropy-ratio); [Entropy ratio's error](HB_6_everything_iamcell_reports.md#res-array-entropy-ratio-se).

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** Arrays read methylation fraction differently from bisulfite sequencing, so array and sequencing entropy ratios are not interchangeable; few identity CpGs on the array for a cell type widen the reading.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r07"></a>
### Spatial clustering of departures (arrays)

**Basis:** STATISTICS

**Read against.** TO BE READ ON THE LAW: arrays: departures still from the array atlas; law levels through the array transfer ([Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](#row-r11), [Derived physics in the array readings (law levels through the array transfer, pooled sites)](#row-r12))

**Question.** On array platforms, do identity-site departures from the reference level clump together along the genome into domains, rather than occurring independently probe-to-probe?

**Purpose.** Tests whether departures from the reference level at array CpG probes clump along the genome into domains (as in partially methylated domains) rather than scattering probe by probe, telling coordinated domain-level writing apart from single-site noise.

**Equation.** `the departure score (as G01) on array departures`  
*Symbols:* C_array: clustering score for array-measured departures; C_G01: the departure-score formula defined in row [Spatial clustering of departures (entropy side, whole genome, own cell)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01); d_i^array: departure of CpG probe i from its reference level, read off the array; neighboring probes: array probes close together in genomic coordinate, used to test for clumping rather than independence

**What it does.** This asks whether the departures measured at array CpG probes — stray writing at unmethylated sites or shortfall at held, methylated sites — bunch up along the genome into domains, the signature of partially methylated domains and other block-structured methylation loss, instead of scattering as independent single-site noise. Clumped departures point to coordinated domain-level departure (maintenance or de novo methylation failing together across a stretch of CpGs), which matters for epipolymorphism and for domain-aware deconvolution of mixed samples such as cfDNA.

**IAM's Law used.** none: this is a spatial-statistics computation (spatial autocorrelation) layered on top of departure values that are themselves defined by the law (as in row [Spatial clustering of departures (entropy side, whole genome, own cell)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01)); the law module has no spatial-weighting or clustering function of its own, so nothing here reads from the law pieces directly.

**How it works.** The array clustering ratio as the code computes it (conductor_v3, Stage MC). At the neutrophil identity sites, each site's residual z_i = (H(beta_i) - H(ref_i))/s_i, with ref_i the neutrophil mean (isolated) or the composition-matched expectation H(e_i) (whole blood) and s_i the shrunk reference spread of H among purified neutrophil arrays. Sites are kept in the reference's order; c = var(block means of w consecutive sites x sqrt(w))/var(z), with w the reference's clustering block, and C = c divided by the reference arrays' median clustering. On whole blood the validated band is 0.877-1.152, one-sided. Output: the array clustering record with its band and flags.

**Why it is built this way.** Departures that move together along the genome (domain-like change) raise the variance of block means above the site variance; scattered noise does not. Dividing by the reference arrays' median clustering removes the arrays' own correlation structure, which is a platform and probe-design property and cannot be derived. The array route uses this measured normalization; the sequencing Globe reading normalizes by the sample's own shuffles against the law instead.

**How it was tested.** Release checks: E9 (release_check_v3.py: independent copy errors give C within 1 plus or minus 4 sqrt(2/blocks), one clustered block of ten above it); V5 and V6 (release_check_v4.py: the same-run reference table reaches the tare; a planted clustered departure is flagged); V3 (the sky layout keeps neighbors together). The release check runs these from a fresh clone and exits 0 only when every check passes; a check that cannot run counts as a FAIL, never as a pass, and is never skipped silently.

**How to change or replicate it.** Reference profile, spreads, clustering block and median in the identity-site floors folder under Runtime Matrices (file neutrophil_reference_v1_2.json) and companions (frozen inputs); code in conductor_v3._clustering. Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Spatial correlation of methylation changes is studied in the field (co-methylation, block calling). On arrays this reading is normalized by reference arrays, as the field would; what differs is that it is read on the identity-site entropy residuals of one sample. The law-referenced form is the sequencing Globe's clustering row. The array form is validated on whole blood with a one-sided band from reference arrays, which is the field's way of setting a band.

**In power-system terms.** *state estimator chi-square bad-data test (normalized residuals)* (same job). The bad-data test asks whether residuals exceed what measurement noise gives. The array test asks whether departures clump along the genome into domains rather than scattering probe by probe.

**Other inputs.** Per-probe departure scores computed as in row [Spatial clustering of departures (entropy side, whole genome, own cell)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01); array manifest genomic coordinates for each probe, used to define which probes count as spatial neighbors; platform = array; route = counts (array levels).

**What it produces.** [Clustering of departures on the array map](HB_6_everything_iamcell_reports.md#res-array-clustering); [Clustering ratio](HB_6_everything_iamcell_reports.md#res-array-clustering-c); [Clustering ratio, wide runs](HB_6_everything_iamcell_reports.md#res-array-clustering-c-wide); [Clustering limit](HB_6_everything_iamcell_reports.md#res-array-clustering-limit); [Clustering limit, wide runs](HB_6_everything_iamcell_reports.md#res-array-clustering-limit-wide); [Neighbor correlation](HB_6_everything_iamcell_reports.md#res-array-clustering-neighbor-corr); [Pixels read](HB_6_everything_iamcell_reports.md#res-array-clustering-pixels); [Run length](HB_6_everything_iamcell_reports.md#res-array-clustering-run); [Wide run length](HB_6_everything_iamcell_reports.md#res-array-clustering-run-wide); [Within the limit](HB_6_everything_iamcell_reports.md#res-array-clustering-within); [Within the wide limit](HB_6_everything_iamcell_reports.md#res-array-clustering-within-wide).

**Beware.** Array probes are sparse and unevenly spaced, so neighbor definitions and the power to see clustering vary across the genome.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r09"></a>
### Array globe of per-CpG departure from atlas

**Basis:** STATISTICS

**Read against.** TO BE READ ON THE LAW: arrays: as [Spatial clustering of departures (arrays)](#row-r07)

**Question.** At each CpG probed on the methylation array, how far does the measured methylation level sit from its atlas reference, expressed in reference widths and summarized in blocks of ten consecutive sites?

**Purpose.** Displays, for every array CpG, the departure of its methylation level from the atlas reference in reference widths, averaged in blocks of ten sites, so regions of departure are visible across the genome before per-cell scoring; a display, not a scored measurement.

**Equation.** `array globe of differences`

**What it does.** This is the array-platform rendering of the genome globe of differences: for every CpG the array reports, the measured methylation level is expressed as a departure from the atlas reference in reference widths, then the departures are averaged into blocks of ten adjacent sites so the whole genome can be scanned for regions of departure at a glance, much as DMR calling scans a genome track for differentially methylated regions. It is a display and counting convenience, not a scored measurement, and exists to make clusters of departing CpGs visible before any per-cell scoring is done.

**IAM's Law used.** none: this is a per-site statistical binning and display aggregation across array probes, not a law computation (no EPS_DOMAIN, LND_DOMAIN, or STRAY_DOMAIN call involved)

**How it works.** The array globe the code holds (MethylPhys_Interface/report_globe_v4.py) is a picture, not a reading: every site of the chain's atlas version 2.1 sits on a frozen genome-order NESTED HEALPix pixel (NSIDE 256); layers show the sample's methylation, its reference (the atlas cell for an isolated type, or the six blood cells weighted by the Deconvolver's shares), their difference with a reader-set size below which differences fade, and at the 6,000 identity sites the array clustering's departure map and the purified-array reference. Nothing on it is scored. A per-CpG departure in reference widths averaged in blocks of ten, as the row describes, was not found as an array globe stage on the branch; the blocks-of-ten departure map is the array clustering's.

**Why it is built this way.** The picture lets a reader see where a sample differs before any per-cell scoring, on the same layout as the atlas pages, so a whole-blood sample is compared with its own blood mix and not with one cell type (which would light up every site where blood differs from that cell). It is kept as display because its reference is measured atlas data and its threshold is a reader's choice.

**How it was tested.** Release checks V12 (release_check_v4.py: the atlas's reference neutrophil against itself shows no difference; blood weights rescale to 1; the script parses) and V13 (the globe page in a browser lights under 1 % on a reference blood and more on its planted copy). The release check runs these from a fresh clone and exits 0 only when every check passes; a check that cannot run counts as a FAIL, never as a pass, and is never skipped silently.

**How to change or replicate it.** Layout file Runtime Matrices/Atlas_V21/sky_order_v21.npz; code in report_globe_v4.py and globe_viewer.py. Wiring it as a reading would need a law-based reference on arrays (the open array-transfer work). Re-run release_check_v4.py. The array route's frozen inputs are pinned by sha256 in FROZEN_INPUTS_v4.json and compared by release check F1, so any change to a reference file shows as a changed hash and must be recorded with its reason. The release check (python3 Biological_Physics/MethylPhys/chain/release_check_v4.py after a fresh clone) runs every array check and exits 0 only when every check passes; a check that cannot run counts as a FAIL.

**What is new against the field.** Genome-wide difference displays are common. Nothing new is claimed for a picture; the equal-area genome-order layout is the chain's shared address. The array globe is a display that lets a reader see where an array sample differs from its own blood mix on the same layout as the atlas pages; it is not scored, and its reference is measured atlas data. A law-referenced array globe would need the array transfer, which is not built.

**In power-system terms.** *one-line diagram with alarms by substation* (same job). The one-line shows where the problem is. The array globe shows each CpG's departure from the atlas reference in reference widths, a display rather than a scored reading.

**Other inputs.** atlas reference level and reference width per site (from the atlas/Globe calibration), array platform beta values from methylation array measurement, block size of 10 CpGs (a display/engineering choice for this data format)

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Blocks read](HB_6_everything_iamcell_reports.md#res-globe-blocks); [Blocks changed](HB_6_everything_iamcell_reports.md#res-globe-blocks-changed); [Blocks changed, by direction](HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-by); [Blocks changed on X and Y](HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-on-xy); [Blocks changed per cell](HB_6_everything_iamcell_reports.md#res-globe-cell-blocks-changed); [Clustering of departures](HB_6_everything_iamcell_reports.md#res-globe-clustering); [Entropy of the Globe against the law](HB_6_everything_iamcell_reports.md#res-globe-entropy); [Epimutation load](HB_6_everything_iamcell_reports.md#res-globe-epimutation-load); [Shape of departing regions](HB_6_everything_iamcell_reports.md#res-globe-morphology); [Overdispersion between pixels](HB_6_everything_iamcell_reports.md#res-globe-overdispersion-between-pixels); [Places called, with genes](HB_6_everything_iamcell_reports.md#res-globe-places); [Angular spectrum of the Globe](HB_6_everything_iamcell_reports.md#res-globe-spectrum); [Maintenance by region](HB_6_everything_iamcell_reports.md#res-globe-regions); [Each region's angle over its floor](HB_6_everything_iamcell_reports.md#res-globe-regions-regions); [Regions changed](HB_6_everything_iamcell_reports.md#res-globe-regions-regions-changed); [Tilt of the map (monopole and dipole)](HB_6_everything_iamcell_reports.md#res-globe-tilt).

**Beware.** Blocks of ten array probes can span very different genomic distances; a bulk sample's departures mix all its cells, so the display is not a per-cell reading.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r10"></a>
### Fisher-Rao distance from the expected reference state (arrays)

**Basis:** DERIVED

**Read against.** DERIVED: Distance measured from derived expected reference state, not calibration or plain difference.

**Question.** On a methylation array platform, which CpG site groups have moved away from the derived reference methylation level, measured as a distance in the natural geometry of probability rather than a flat difference?

**Purpose.** Measures, on array platforms, how far each CpG site group has moved from the law-derived reference methylation level as a Fisher-Rao distance, so movement near full methylation and near zero is weighted correctly rather than read as a flat beta difference.

**Equation.** `Fisher-Rao distance (as F01) on arrays`  
*Symbols:* D_FR = Fisher-Rao distance for a site group; p_ref = reference methylation fraction at that group (the expected hold level); p_obs = observed methylation fraction for the group from array beta values; group = a defined cluster of CpG sites (a domain or probe cluster) in the information sphere

**What it does.** This gives the array-platform readout of which CpG site groups have shifted from the reference methylation state, using the Fisher-Rao metric so that movement is weighted correctly near full methylation (maintenance by DNMT1) and near unmethylated (writer error) rather than being measured as a plain beta-value difference. It flags domains undergoing de novo methylation by DNMT3A/B, loss of maintenance, or TET-driven demethylation even when array probes only report an averaged beta value per site rather than full read-level methylation entropy or epipolymorphism.

**IAM's Law used.** none: the distance formula itself is a statistical/information-geometry construction (Fisher-Rao), not a law function; the reference point p_ref it measures distance from is established elsewhere via IAM's Law (as in [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere_law_sphere.md#row-f01)), but this row only computes geometry on top of that, as stated by its own law_link ('not the law: geometry')

**How it works.** To build. On arrays, each CpG site group (for example a CpG island's probes, pooled) would be read as a two-outcome state from its calibrated beta value and compared with the state the law predicts for the sample's cell mix, carried through the array's own transfer from true level to beta. The distance would be the Fisher-Rao angle theta = arccos(sqrt(b e) + sqrt((1 - b)(1 - e))) as on sequencing (stage_law_sphere._theta), and its floor would come from the array's own per-site noise rather than binomial counting. Output would be per site group, per region and whole array. The sequencing form exists; the array form needs the transfer and the noise model.

**Why it is built this way.** The angle weighs a change near full methylation or near zero correctly, where beta differences compress. Carrying the law's level through the array's transfer, rather than normalizing the array to another platform, keeps the reference physical and the array's distortion measured. The floor must be the array's own noise because arrays do not count molecules. The same angle on both platforms lets one person's array and sequencing readings be compared directly.

**How it was tested.** No planted check yet covers this step. A check would plant arrays drawn at the law's level through a known transfer and noise, then require the alarm to read about 1, then plant a shift and confirm it is read back. No automated check yet guards this step: a change to the code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Requires the array transfer (line and noise per platform, measured) as inputs, a site-group definition from the manifest, and a stage reusing stage_law_sphere._theta. A planted check is also needed. Until these are in place, the row remains open and no reading of it appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it. The planted check must have its bar defined before it is run, and the function enters the chain only after the check passes. Constants for this law are computed from its measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun.

**What is new against the field.** Array distances in this field are beta or M-value differences against controls. No published use of the Fisher-Rao angle in DNA methylation was identified. No planted check yet covers this approach. Once covered, the difference would be that each array site group would carry an angle to the law's predicted state, computed from the law's measured inputs in stage_law_constants.py, through the array's own measured transfer, with a floor set by the array's own noise, so an array sample would have a zero and a scale without a control cohort.

**In power-system terms.** *displacement angle from the true power factor* (same equation). The true power factor is the cosine between two waveforms taken as vectors; its arccos is the displacement angle. The array Fisher-Rao distance is the arccos of the same cosine between the square-root state vectors, so movement near full methylation and near zero is weighted correctly.

**Other inputs.** array beta (or M-value) per CpG site group from the array platform (platform/assay measurement); site-group/probe-cluster definitions from the array manifest and genome annotation (a fact of the annotation); the reference methylation fraction p_ref carried over from the sequencing-platform sphere ([Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere_law_sphere.md#row-f01)), itself seeded by IAM's Law

**What it produces.** [Distance from the expected state (arrays)](HB_6_everything_iamcell_reports.md#res-array-distance); [Angle to the expected state](HB_6_everything_iamcell_reports.md#res-array-distance-angle); [Angle, methylated side](HB_6_everything_iamcell_reports.md#res-array-distance-held-side); [Reference angle](HB_6_everything_iamcell_reports.md#res-array-distance-reference-angle); [Site groups past their limit](HB_6_everything_iamcell_reports.md#res-array-distance-site-groups); [Angle, unmethylated side](HB_6_everything_iamcell_reports.md#res-array-distance-unmethylated-side); [Angle over its reference, whole sample](HB_6_everything_iamcell_reports.md#res-array-distance-whole).

**Credit.** Fisher-Rao distance in information geometry: C. R. Rao (1945), building on R. A. Fisher's information metric

**Beware.** Arrays report an averaged beta per probe with no read-level information, so the distance cannot separate within-molecule structure; site groups with few probes give unstable distances.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r11"></a>
### Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Array's own hybridization line and probe noise are a measured-by-role platform calibration, per "basis".

**Question.** Once a given methylation array's own hybridization line and probe noise are folded in, what held (methylated) and bare (unmethylated) CpG levels does IAM's Law predict, and how far off that predicted line — in angle — does the array's own island and shore readings actually fall?

**Purpose.** Carries the law's predicted held-site level (1 - eps) and unmethylated-site level (1/(1 + D)) through a specific array's own hybridization line and noise, and reports the angle by which the array's island and shore readings fall off that line, so a platform or batch issue is seen before any CpG is read for exceedance.

**Equation.** `held-site level 1 - eps through each array's line and noise; bare-site level 1/(1 + D(L)) likewise`

**What it does.** This row carries the law's predicted held-site methylation level (1-eps) and bare-site level (1/(1+D)) through a specific array's own measurement line and noise, so that raw CpG island and shore beta-values from that platform can be checked against IAM's Law without first normalizing them against another instrument. The angle-to-law number gives a reviewer one figure per array run for how far the observed maintenance-methylation (DNMT1) and de novo (DNMT3A/B) readouts have moved off the law's expected line, which flags platform or batch issues before any individual CpG is scored for exceedance.

**IAM's Law used.** Calls **Reference maintenance error per methylated CpG** (`EPS_LAW`); **Shift of selectivity with PMD fraction** (`LND_SHIFT`).

**How it works.** To build. The law's predicted levels would be carried through one array's own measurement line and noise. Maintained methylated sites: the law's level 1 - eps (EPS_LAW, or EPS_DOMAIN(x, L) at a site's domain looseness). Unmethylated sites: the stray level 1/(1 + D), with ln D for the sample from LND_LAW(NB, L, LREF), which shifts the reference selectivity by the sample's loose share L against the cell's own layout share L_ref (LND_SHIFT). Each level would pass through the array's line (beta = a + b x level, measured per platform from its own fixed sites) and its per-site noise, giving the expected beta and its spread at each island and shore probe. The angle between the array's observed and transferred levels (as in the Fisher-Rao rows) would be one figure per run. The Deconvolver already meters a platform line a + b x level beside its fit (stage_deconv_tools), never applied to the levels.

**Why it is built this way.** Arrays do not read true levels: dye balance, probe design and island chemistry compress and shift them. Rather than normalize the array to another instrument, the law's level is carried forward through the array's own measured transfer, so the reference stays physical and the distortion stays measured. One angle per run flags platform or batch problems before any site is scored.

**How it was tested.** No planted check yet covers this step. W_PLATFORM_METER (wire_checks_decisions.py) checks only that the Deconvolver's platform line, metered beside the fit, reads a = 0 and b = 1 on planted data and is never applied. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written. Constants used here are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Needs the per-platform line and noise as measured inputs, the sample's L and the cell's L_ref (atlas dictionary), and a stage applying LND_LAW and EPS_DOMAIN through the transfer. No planted check yet covers this. Until then, no reading of this row appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it; the planted check is written with its bar before it is run, and the function enters the chain only after the check passes. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**What is new against the field.** Array normalization methods in the field map arrays onto each other or onto sequencing (for example BMIQ, noob, cross-platform harmonization). New, once built: the law's levels carried forward through each array's own measured transfer, with no second instrument and no controls. Nothing is claimed until built. The difference would be that no second instrument and no control cohort define the array's scale: the law's levels and the array's measured line and noise do.

**In power-system terms.** *expected value carried through the instrument transformer's own transfer* (same job). Before comparing a reading with the model, the model's value is passed through the CT or PT's own ratio and phase error. The law's held and unmethylated levels are passed through the array's own hybridization line and noise, and the angle by which island and shore readings fall off that line shows a platform or batch issue.

**Other inputs.** L, the sample's PMD fraction (loose share); L_ref, the cell type's own layout PMD fraction (atlas dictionary)

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone); 1e.11 (D rises with the cell's loose share: one coin budget). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** The array's hybridization line (dye bias, probe design, island/shore chemistry) and its noise floor are a calibration of that particular instrument/platform/batch. IAM's Law supplies the expected held- and bare-site reference levels, but it cannot predict how a specific array's chemistry distorts or adds noise to those levels — that transfer has to be measured per platform.

**What it produces.** [Angle to the law's predicted state (arrays)](HB_6_everything_iamcell_reports.md#res-array-law-projection).

**Beware.** The array transfer must be measured per platform and batch; a large angle to the law is a reason to re-check the run, not a reading about the cells.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r12"></a>
### Derived physics in the array readings (law levels through the array transfer, pooled sites)

**Basis:** DERIVED

**Read against.** DERIVED: Levels are derived through EPS_LAW and domain functions (EPS_DOMAIN, FLOOR/CEILING) rather than a control cohort. No planted check yet covers this.

**Question.** Once a methylation array's pooled-site (island) beta values are available, what law-domain levels — hold fraction, stray fraction, held-coin count — do they give for each island, without comparing to a control cohort?

**Purpose.** Plans to pool the array probes in each CpG island through the islands meter and read the law's domain levels (hold fraction, stray fraction, held-coin count) directly, placing array readings on the same operating range and exceedance scale as sequencing without a control cohort.

**Equation.** `all derived law values in the array readings via pooled sites and the islands meter`

**What it does.** This row is the plan to carry IAM's Law all the way through the array platform: instead of comparing an EPIC or 450K beta value to a control distribution, pool the probes inside each CpG island with the islands meter and feed that pooled level into the law's domain functions to read off the hold fraction, the stray fraction, and the held-coin count directly. That would let an array reading, which is cheap and genome-wide but lower-resolution than bisulfite sequencing, be placed on the same operating range and exceedance scale as sequencing-based instruments. It matters because arrays dominate large-cohort epigenetic work, and right now their outputs sit outside the law chain.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference retention energy at one CpG** (`E_DOMAIN`); **De novo selectivity at one CpG** (`LND_DOMAIN`); **Unmethylated-side amount** (`NB_BARE`); **Methylated-side amount** (`N_HELD`).

**How it works.** To build. The plan: pool the probes inside each CpG island (the islands meter's island sets) to a pooled level per island on one array, then read the law's domain functions from it. Hold: the steady-state maintenance error at the island's domain looseness, EPS_DOMAIN(x, L) = 1/(1 + exp(E_HOLD - Q_CELL (1 - L) ln(x/L_STAR))), and its retention energy E_DOMAIN. Stray: STRAY_DOMAIN(x, L, kappa) at unmethylated islands, with kappa the cell's response of the unmethylated side (KAPPA_POOLED only for a cell without its own, flagged). Amounts: N_HELD(L) = Q_CELL (1 - L) and NB_BARE(kappa, L). Each through the array transfer (the array-transfer row), so each island's pooled level gives its own law reading and the array is placed on the same operating range and exceedance scale as sequencing.

**Why it is built this way.** Arrays dominate existing cohorts; placing them on the law's scale opens those data. Pooling probes per island trades resolution for noise, as the islands meter does on sequencing, and reaches the domain level where the law's functions are defined. Without controls, the only reference is the law at the island's own looseness and the sample's own loose share. Every value read this way would be a law quantity, not a fitted parameter, so the array reading would carry the law's reference point and its operating range.

**How it was tested.** No planted check yet covers this step. No automated check currently guards it: a change to its code would not cause any check to fail, so its output relies on code review and on the upstream checks named here, until a planted check with a known answer is written. When written, the check would draw island probes at the law's domain levels through a known array line and noise, pool them, and require each law reading to return its planted value within its stated uncertainty. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Requires the array transfer, island probe sets from the manifest, and a stage evaluating the law module's domain functions on pooled levels. No planted check yet covers this computation. Until a check is in place and passes, the row stays open in the instrument database and no reading of it appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun. The planted check is written with its bar before it is run, and the function enters the chain only after the check passes.

**What is new against the field.** Region-level summarization of array probes is standard (island means, DMR tools). New, once built: island-level law readings (hold, stray, amounts) from one array with no control cohort. Nothing is claimed until built. The difference, once built, would be that a cheap array reading of one person is placed on the same law-based operating range and exceedance scale as a sequencing reading of the same person, so the two platforms answer on one gauge.

**In power-system terms.** *per-unit readings on a second metering system* (same job). A second metering system is brought onto the same per-unit scale so its readings share one set of operating limits. Array probes would be pooled so the law's domain levels are read directly and arrays share the sequencing scale (planned).

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Derived physics in the array readings](HB_6_everything_iamcell_reports.md#res-array-derived).

**Beware.** Arrays have few probes per island for many islands and no read-level information, so pooled island levels are coarser than sequencing.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r13"></a>
### Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale

**Basis:** MEASURED

**Read against.** CALIBRATION: Mapped onto the reference arrays' anchors, a measured calibration by role.

**Question.** Does this array read its levels on the same scale as the reference arrays, and if not, what straight map per probe design brings it there, using only sites whose level is fixed in every cell type?

**Purpose.** Puts every array on one level scale from its own known sites before any reading, so a run's offset and stretch per probe design are not read as biology.

**Equation.** `beta' = L_r + (beta - L)(U_r - L_r)/(U - L), per probe design (Infinium I, II)`  
*Symbols:* {'beta': "the array's level at a site", 'L, U': "this array's mean level over its fixed-low and fixed-high sites of that design", 'L_r, U_r': "the reference arrays' means over the same sites", "beta'": 'the level on the reference scale'}

**What it does.** An array's two probe designs each read with their own offset and stretch, and these shift from run to run. The self-tare reads them on the array itself: at sites every purified cell type keeps fully unmethylated or fully methylated, the right answer is known, so the array's own means there (its zero and span) are mapped linearly onto the reference arrays' means. Nothing comes from other people's samples in the same run.

**IAM's Law used.** none directly: a calibration of the array's level scale, applied before the array is read against IAM-Atlas v2.1

**How it works.** anchors(beta) takes this array's mean level over each of the four fixed-site sets and how many it measured; selftare_map(beta) maps each design's levels by the equation, at sites whose design is recorded, and returns the anchors and slopes (bundle metaa_atlas.selftare I and II). The sets: EPIC sites that are not identity sites or composition markers, with every purified group mean at most 0.15 (low) or at least 0.85 (high), group SD at most 0.02, spread of group means at most 0.03; type I sets are the noise sites by design and state.

**Why it is built this way.** A two-point map on sites whose level is known is the least that corrects offset and stretch and the most that cannot absorb biology: the anchors hold the same level in every cell type, so a cell-type change cannot move them.

**How it was tested.** Pinned by the release check as a frozen input (same sha256 since); runs on every array reading; the anchors and slopes are recorded in each bundle (on GSM2794387: type I 1.0075, type II 1.029).

**How to change or replicate it.** The matrix in Runtime Matrices/Stage_T (frozen, pinned by sha256) and stage_t_selftare.py.

**What is new against the field.** Array normalization in the field uses each study's samples (quantile, BMIQ, functional normalization) or the array's control probes (noob). New: a two-point map per probe design on sites fixed in every purified cell type, from the array alone, so adding or removing other samples changes nothing.

**In cosmology.** *Planck's gain calibration of each detector on a signal of known amplitude (the orbital dipole)*.

**Why cosmologists invented it.** Each detector's gain drifts; calibrating it on a signal whose amplitude is known exactly, rather than on the sky being measured, keeps the calibration independent of the result.

**How IAMCell adapts it.** The known signal is the array's own fixed-low and fixed-high sites; the map is fitted per probe design, as Planck calibrates per detector.

**In power-system terms.** *zero and span adjustment of a meter* (same job). A meter is set at two known points, zero and full scale, and everything between is read on the straight line through them. The array's fixed-unmethylated and fixed-methylated sites are its zero and its span.

**Other inputs.** the array's own levels at four fixed-site sets (type I low 40,711; type I high 7,499; type II low 50,359; type II high 166,379), and the reference arrays' anchors (6 reference arrays), frozen in Runtime Matrices/Stage_T/selftare_typeII_EPIC_v1.json

**Why it is measured, not derived.** The reference anchors belong to the reference arrays' laboratory and platform; they are a calibration, not a property of the cell.

**What it produces.** [Met-A self-tare](HB_6_everything_iamcell_reports.md#res-metaa-atlas-selftare); [Self-tare II (alias)](HB_6_everything_iamcell_reports.md#res-selftare-ii).

**Beware.** Assumes a straight map per design between the fixed-low and fixed-high anchors; a curved response between them is not corrected (the forward array transfer is the route for that). The fixed sites come from blood purified groups (GSE110554), so a tissue that methylates one of them would move its anchor slightly.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-j03"></a>
### Foreign DNA template fit, arrays

**Basis:** statistics

**Question.** Does a template not in the atlas explain part of the sample?

**Equation.** `share of a non-atlas template, z against counting noise (line 3.0)`

**What it does.** Tests a named outside template (for example a donor or a tumor line) as an extra column. Overlaps the joint unknown column ([Joint unknown component (reference-free extra column in cfDNA deconvolution)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10)); decision: fold into [Joint unknown component (reference-free extra column in cfDNA deconvolution)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10) or keep as the named-template form.

**How it works.** Arrays, whole blood (stage_toolkit.foreign_cell, --dev-foreign). Non-negative least squares at the template's sites with the blood-group profiles plus one non-blood template (placenta by default, from a supporting file), each site weighted by the array's own per-site uncertainty. The template's coefficient f and its se come from the residual variance (computed with the template entered when f sits at zero); called when f > 3 se. Output foreign_cell. Resolution: one array.

**Why it is built this way.** A known foreign source adds its template to the blood mixture; fitting it as one more column beside blood gives its share and a call on the array's own noise. The template is a measured profile of the foreign source; non-negative least squares keeps the blood shares and the template on one scale. The line is the array's own noise, not other arrays.

**How it was tested.** Release check E10 (release_check_v3.py) runs it and confirms the readings are unchanged. No known-answer template test yet covers this. The non-interference check compares readings with and without every such flag on one constructed array; it does not test that a planted template share is recovered. A known-answer test would plant the template at a small share in a whole-blood array with the array's own noise and require the recovered share to fall within its error.

**How to change or replicate it.** stage_toolkit.py: foreign_cell (line, template). It uses a template file in JSON form. No planted check yet covers whether this is wired in or retired. A different foreign source would need its own template file in the same form (sites, blood profiles, template). The line uses 3 standard errors, which differs from the chain's standard of k = 2, and this difference would be stated if the line is wired in. The site weights come from the same per-site uncertainty as the trace test.

**What is new against the field.** Fitting a known non-blood component, such as placenta in pregnancy, is standard in methylation deconvolution (CelFiE estimated a placental component in pregnant women). This row does the same on arrays with a 3 se line; nothing new is claimed. On sequencing, the unknown-cell column and the Deconvolver's presence call cover a source the atlas lacks. This row is kept for arrays only.

**In power-system terms.** *a suspected unregistered source tested as an extra injection* (same job). A suspected source not in the model is added as one extra injection, and its size is tested against noise. A named outside template, such as placenta, is added as one extra column, and its share is tested against counting noise.

**Other inputs.** array beta, template

**What it produces.** [Foreign DNA template fit (extras)](HB_6_everything_iamcell_reports.md#res-foreign); [Foreign DNA called](HB_6_everything_iamcell_reports.md#res-foreign-called); [Foreign DNA share](HB_6_everything_iamcell_reports.md#res-foreign-f); [Its standard error](HB_6_everything_iamcell_reports.md#res-foreign-se).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
