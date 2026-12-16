<a id="top"></a>

# How each kind of sample is read

The path is chosen by what the sample's own data show (the Deconvolver's found cells, its mixture check, the input form), never by the specimen label; the label is recorded and compared with what was found.
Every instrument is listed in the order it runs, linked to its Handbook row, and marked from evidence: **seen working** means it wrote a result on a real one-button run of that path.

<a id="path-plasma"></a>

## Plasma cell-free DNA (sequencing)

**Taken when** the Deconvolver finds a cell-free composition: blood cells together with organ cells, and the plasma background where the fit supports it; fragment lengths are used when the reads carry them.

**What it gives:** which cells are present and their shares, each with its interval; each found cell's maintenance and de novo readings on IAM's Law; the whole sample's readings; where along the genome the writing departs, named by gene; the fragment readings.

**Evidence run:** plasma pd01 (PRJNA952575, deep healthy plasma).

### Intake

The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **A02** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02): seen working
- **A03** [Per-chromosome CpG coverage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03): seen working
- **A04** [Read depth (calls per CpG, per unit)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04): seen working
- **A05** [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05): seen working
- **A06** [Sequencing T>C error rate](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06): seen working
- **A08** [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08): seen working
- **A13** [Reference integrity and provenance](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13): seen working
- **K04** [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04): feeds other readings (no output of its own)
- **K07** [Pile-up mask](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07): feeds other readings (no output of its own)
- **K09** [Variant guard (common-variant CpG mask)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09): feeds other readings (no output of its own)
- **K11** [Genome build and sex chromosomes](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11): seen working
- **K12** [Counting band](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12): feeds other readings (no output of its own)
- **K15** [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15): feeds other readings (no output of its own)
- **K17** [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17): seen working
- **K20** [Calibrated uncertainty of each share](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20): feeds other readings (no output of its own)
- **K21** [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21): feeds other readings (no output of its own)
- **K23** [Array probe and sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23): feeds other readings (no output of its own)
- **K24** [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24): seen working
- **K25** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25): seen working

### Mask

Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### Calibrate

The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): seen working
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): seen working
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **R05** [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05): seen working
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): seen working
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): seen working

### Noise

The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### Detect

Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): seen working
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): seen working
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working

### Separate

The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): seen working
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): seen working
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): seen working
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): seen working
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT21** [Simulation set (synthetic plasma)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT01** [Per-CpG methylation level, atlas layout (74 cell types)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT02** [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT14** [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT15** [Fragment-length windows](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working

### Plasma pieces

For plasma, the background and the unknown column are kept only where the fit needs them. When the reads carry fragment lengths, the fragments give a second, independent view of which cells are present.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **AT28** [Fragment channel: size, footprint, fuzziness](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B22** [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22): seen working
- **B23** [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23): seen working
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B42** [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working

### Validate

A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B03** [Small-share credible interval](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03): seen working
- **B04** [Lineage-level fraction (cell types the reference cannot separate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04): seen working
- **B14** [Sibling-pair markers](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14): seen working
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working
- **B34** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34): seen working
- **B35** [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B37** [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37): seen working
- **B38** [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38): seen working
- **B44** [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44): seen working
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): seen working
- **B15** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15): seen working
- **B18** [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18): seen working
- **B20** [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20): seen working
- **B25** [Fragmentomics versus methylation discordance per cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25): seen working
- **B26** [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26): seen working
- **B27** [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27): seen working
- **B28** [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28): seen working
- **I01** [Within-person change between two samples](handbook/HB_5_validation.md#row-i01): seen working
- **I02** [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02): feeds other readings (no output of its own)
- **T18** [Jackknife errors](handbook/HB_5_validation.md#row-t18): feeds other readings (no output of its own)
- **T09** [End-to-end simulation (inject and recover)](handbook/HB_5_validation.md#row-t09): feeds other readings (no output of its own)
- **T10** [Cross-calibration of two methods (Bland-Altman)](handbook/HB_5_validation.md#row-t10): feeds other readings (no output of its own)
- **T23** [Per-unit readings (per-unit system)](handbook/HB_5_validation.md#row-t23): feeds other readings (no output of its own)
- **T17** [Measurement uncertainty (GUM)](handbook/HB_5_validation.md#row-t17): feeds other readings (no output of its own)
- **H10** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](handbook/HB_5_validation.md#row-h10): seen working
- **B39** [Identification side by side: every tool's finding for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39): seen working
- **B41** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41): seen working
- **S03** [The sample's results report: every result in its place, with its gauge and operating range](handbook/HB_5_validation.md#row-s03): feeds other readings (no output of its own)

### Measure

Each confirmed cell is scored on IAM's Law at its own layout, through the same masks, calibration and noise as the call: its maintenance reading and its de novo reading, each with its uncertainty, and its place on the gauge between the floor, 1 and the ceiling.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): seen working
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): seen working
- **B46** [Per-cell maintenance and de novo readings by component separation](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b46): feeds other readings (no output of its own)
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): seen working
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): seen working

### Whole-sample and location

The whole sample is then read on IAM's Law as a summary line: the maintenance and de novo readings and every reading derived from them (steady-state maintenance error, retention energy, efficiency, cost per restore, the loose share, entropy and headroom, the mitotic clock), the Information Sphere's readings (fidelity to the law's predicted state, its angle and overlap), the Globe across all 28.2 million CpGs, and the Locator, which names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): seen working
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): seen working
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): seen working
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): seen working
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): seen working
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02): seen working
- **F08** [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08): seen working
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): seen working
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): feeds other readings (no output of its own)
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): seen working
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): seen working
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): seen working
- **C01** [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01): seen working
- **C02** [Maintenance error rate (raw), interior lone losses on held reads](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02): seen working
- **C04** [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04): seen working
- **C05** [Thermodynamic efficiency of the methylation hold (phi)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05): seen working
- **C06** [ATP cost per restore (coins paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06): seen working
- **C08** [Hold alarm (steady-state maintenance error vs reference, in sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08): seen working
- **C09** [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09): seen working
- **C10** [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10): seen working
- **C11** [Co-methylation loss between neighboring CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11): seen working
- **C12** [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12): seen working
- **C13** [Error in firm vs loose (intermediate) tiles](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13): seen working
- **C14** [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14): seen working
- **C15** [U/X/M read fractions](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15): seen working
- **C16** [Mitotic clock (epiTOC2) gain and loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16): seen working
- **C17** [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17): seen working
- **C18** [Whole-sample maintenance error in a mixture](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18): seen working
- **C20** [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20): seen working
- **D01** [Stray writing rate at unmethylated CpGs (1/(1+D))](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01): seen working
- **D02** [Writer selectivity (odds against writing a unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02): seen working
- **D03** [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03): seen working
- **D05** [Active demethylation share (TET share of losses, e)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05): seen working
- **D06** [Stray-traffic power (t)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06): seen working
- **D08** [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08): feeds other readings (no output of its own)
- **E01** [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01): seen working
- **E02** [Methylation entropy ratio by genomic compartment](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02): seen working
- **E03** [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03): seen working
- **E04** [Sensitivity: entropy shift per 1 % methylation loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04): seen working
- **F01** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01): seen working
- **F03** [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03): seen working
- **F04** [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04): seen working
- **F05** [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05): seen working
- **F06** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](handbook/HB_4_5_the_information_sphere.md#row-f06): seen working
- **F07** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07): seen working
- **G02** [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02): seen working
- **G03** [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03): seen working
- **G04** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04): seen working
- **G07** [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07): feeds other readings (no output of its own)
- **G10** [Per-CpG detection limit at sequencing depth](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10): seen working
- **G13** [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13): seen working
- **G14** [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14): seen working
- **G15** [Morphology of methylation-departure regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15): seen working
- **G16** [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16): seen working
- **T02** [Equal-area genome map (HEALPix pixelization)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02): feeds other readings (no output of its own)
- **T04** [Null tests (shuffled and sign-flipped)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04): feeds other readings (no output of its own)
- **T05** [Scale of departures along the genome (angular power spectrum, MASTER)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05): feeds other readings (no output of its own)
- **T16** [Methylation entropy (Shannon entropy)](handbook/HB_4_5_the_information_sphere.md#row-t16): feeds other readings (no output of its own)
- **T20** [False discovery rate (Benjamini-Hochberg)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20): feeds other readings (no output of its own)
- **T21** [Mitotic clock CpGs (epiTOC2)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21): feeds other readings (no output of its own)
- **T22** [Replication timing (Repli-seq)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22): feeds other readings (no output of its own)
- **T12** [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12): feeds other readings (no output of its own)
- **T11** [Mean and large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11): feeds other readings (no output of its own)
- **T06** [Shape of departing regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06): feeds other readings (no output of its own)
- **T32** [Block-shuffle null](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32): feeds other readings (no output of its own)
- **T34** [Index of dispersion](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34): feeds other readings (no output of its own)
- **T35** [Within-person comparison of two samples (difference imaging)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35): feeds other readings (no output of its own)
- **V01** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01): seen working
- **V02** [Suddenness by region (where restores come in bursts rather than steadily)](handbook/HB_4_5_the_information_sphere.md#row-v02): feeds other readings (no output of its own)
- **V03** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03): seen working
- **V04** [Coin size by cell type (ATP free energy per type)](handbook/HB_4_5_the_information_sphere.md#row-v04): seen working
- **V05** [Methyl-donor pressure (SAM/SAH) by tissue](handbook/HB_4_5_the_information_sphere.md#row-v05): seen working

### Report

Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): seen working
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): seen working

**This path, by evidence:** 140 seen working; 43 feeds other readings (no output of its own).

[Back to the top](#top)

<a id="path-mixture"></a>

## Whole blood, buffy coat and tissue (sequencing)

**Taken when** the Deconvolver finds several cell types in a cellular sample.

**What it gives:** the cell composition with intervals; each found cell's readings on IAM's Law; the whole sample's readings; the Globe and the Locator.

**Evidence run:** the full-mix known answer E4 (synthetic, drawn on the law).

### Intake

The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **A02** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02): seen working
- **A03** [Per-chromosome CpG coverage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03): seen working
- **A04** [Read depth (calls per CpG, per unit)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04): seen working
- **A05** [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05): seen working
- **A06** [Sequencing T>C error rate](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06): seen working
- **A08** [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08): seen working
- **A13** [Reference integrity and provenance](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13): seen working
- **K04** [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04): feeds other readings (no output of its own)
- **K07** [Pile-up mask](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07): feeds other readings (no output of its own)
- **K09** [Variant guard (common-variant CpG mask)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09): feeds other readings (no output of its own)
- **K11** [Genome build and sex chromosomes](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11): seen working
- **K12** [Counting band](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12): feeds other readings (no output of its own)
- **K15** [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15): feeds other readings (no output of its own)
- **K17** [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17): seen working
- **K20** [Calibrated uncertainty of each share](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20): feeds other readings (no output of its own)
- **K21** [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21): feeds other readings (no output of its own)
- **K23** [Array probe and sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23): feeds other readings (no output of its own)
- **K24** [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24): seen working
- **K25** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25): seen working

### Mask

Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### Calibrate

The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): seen working
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): seen working
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **R05** [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05): seen working
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): seen working
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): seen working

### Noise

The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### Detect

Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): seen working
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): seen working
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working

### Separate

The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): seen working
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): seen working
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): seen working
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): seen working
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT21** [Simulation set (synthetic plasma)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT01** [Per-CpG methylation level, atlas layout (74 cell types)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT02** [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT14** [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT15** [Fragment-length windows](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT28** [Fragment channel: size, footprint, fuzziness](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working

### Validate

A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B03** [Small-share credible interval](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03): seen working
- **B04** [Lineage-level fraction (cell types the reference cannot separate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04): seen working
- **B14** [Sibling-pair markers](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14): seen working
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working
- **B34** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34): seen working
- **B35** [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B37** [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37): seen working
- **B38** [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38): seen working
- **B44** [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44): seen working
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) (sequencing atlas, 74 cell types, 28.2 million CpGs): seen working
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): seen working
- **B15** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15): seen working
- **B18** [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18): seen working
- **B20** [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20): seen working
- **B22** [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22): seen working
- **B23** [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23): seen working
- **B25** [Fragmentomics versus methylation discordance per cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25): seen working
- **B26** [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26): seen working
- **B27** [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27): seen working
- **B28** [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28): seen working
- **I01** [Within-person change between two samples](handbook/HB_5_validation.md#row-i01): seen working
- **I02** [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02): feeds other readings (no output of its own)
- **T18** [Jackknife errors](handbook/HB_5_validation.md#row-t18): feeds other readings (no output of its own)
- **T09** [End-to-end simulation (inject and recover)](handbook/HB_5_validation.md#row-t09): feeds other readings (no output of its own)
- **T10** [Cross-calibration of two methods (Bland-Altman)](handbook/HB_5_validation.md#row-t10): feeds other readings (no output of its own)
- **T23** [Per-unit readings (per-unit system)](handbook/HB_5_validation.md#row-t23): feeds other readings (no output of its own)
- **T17** [Measurement uncertainty (GUM)](handbook/HB_5_validation.md#row-t17): feeds other readings (no output of its own)
- **H10** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](handbook/HB_5_validation.md#row-h10): seen working
- **B39** [Identification side by side: every tool's finding for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39): seen working
- **B41** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41): seen working
- **B42** [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42): seen working
- **S03** [The sample's results report: every result in its place, with its gauge and operating range](handbook/HB_5_validation.md#row-s03): feeds other readings (no output of its own)

### Measure

Each confirmed cell is scored on IAM's Law at its own layout, through the same masks, calibration and noise as the call: its maintenance reading and its de novo reading, each with its uncertainty, and its place on the gauge between the floor, 1 and the ceiling.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): seen working
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): seen working
- **B46** [Per-cell maintenance and de novo readings by component separation](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b46): feeds other readings (no output of its own)
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): seen working
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): seen working

### Whole-sample and location

The whole sample is then read on IAM's Law as a summary line: the maintenance and de novo readings and every reading derived from them (steady-state maintenance error, retention energy, efficiency, cost per restore, the loose share, entropy and headroom, the mitotic clock), the Information Sphere's readings (fidelity to the law's predicted state, its angle and overlap), the Globe across all 28.2 million CpGs, and the Locator, which names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): seen working
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) (sequencing atlas, 74 cell types, 28.2 million CpGs): feeds other readings (no output of its own)
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): seen working
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): seen working
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): seen working
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): seen working
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02): seen working
- **F08** [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08): seen working
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): seen working
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): feeds other readings (no output of its own)
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): seen working
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): seen working
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): seen working
- **C01** [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01): seen working
- **C02** [Maintenance error rate (raw), interior lone losses on held reads](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02): seen working
- **C04** [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04): seen working
- **C05** [Thermodynamic efficiency of the methylation hold (phi)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05): seen working
- **C06** [ATP cost per restore (coins paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06): seen working
- **C08** [Hold alarm (steady-state maintenance error vs reference, in sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08): seen working
- **C09** [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09): seen working
- **C10** [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10): seen working
- **C11** [Co-methylation loss between neighboring CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11): seen working
- **C12** [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12): seen working
- **C13** [Error in firm vs loose (intermediate) tiles](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13): seen working
- **C14** [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14): seen working
- **C15** [U/X/M read fractions](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15): seen working
- **C16** [Mitotic clock (epiTOC2) gain and loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16): seen working
- **C17** [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17): seen working
- **C18** [Whole-sample maintenance error in a mixture](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18): seen working
- **C20** [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20): seen working
- **D01** [Stray writing rate at unmethylated CpGs (1/(1+D))](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01): seen working
- **D02** [Writer selectivity (odds against writing a unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02): seen working
- **D03** [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03): seen working
- **D05** [Active demethylation share (TET share of losses, e)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05): seen working
- **D06** [Stray-traffic power (t)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06): seen working
- **D08** [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08): feeds other readings (no output of its own)
- **E01** [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01): seen working
- **E02** [Methylation entropy ratio by genomic compartment](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02): seen working
- **E03** [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03): seen working
- **E04** [Sensitivity: entropy shift per 1 % methylation loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04): seen working
- **F01** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01): seen working
- **F03** [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03): seen working
- **F04** [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04): seen working
- **F05** [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05): seen working
- **F06** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](handbook/HB_4_5_the_information_sphere.md#row-f06): seen working
- **F07** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07): seen working
- **G02** [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02): seen working
- **G03** [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03): seen working
- **G04** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04): seen working
- **G07** [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07): feeds other readings (no output of its own)
- **G10** [Per-CpG detection limit at sequencing depth](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10): seen working
- **G13** [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13): seen working
- **G14** [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14): seen working
- **G15** [Morphology of methylation-departure regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15): seen working
- **G16** [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16): seen working
- **T02** [Equal-area genome map (HEALPix pixelization)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02): feeds other readings (no output of its own)
- **T04** [Null tests (shuffled and sign-flipped)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04): feeds other readings (no output of its own)
- **T05** [Scale of departures along the genome (angular power spectrum, MASTER)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05): feeds other readings (no output of its own)
- **T16** [Methylation entropy (Shannon entropy)](handbook/HB_4_5_the_information_sphere.md#row-t16): feeds other readings (no output of its own)
- **T20** [False discovery rate (Benjamini-Hochberg)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20): feeds other readings (no output of its own)
- **T21** [Mitotic clock CpGs (epiTOC2)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21): feeds other readings (no output of its own)
- **T22** [Replication timing (Repli-seq)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22): feeds other readings (no output of its own)
- **T12** [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12): feeds other readings (no output of its own)
- **T11** [Mean and large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11): feeds other readings (no output of its own)
- **T06** [Shape of departing regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06): feeds other readings (no output of its own)
- **T32** [Block-shuffle null](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32): feeds other readings (no output of its own)
- **T34** [Index of dispersion](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34): feeds other readings (no output of its own)
- **T35** [Within-person comparison of two samples (difference imaging)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35): feeds other readings (no output of its own)
- **V01** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01): seen working
- **V02** [Suddenness by region (where restores come in bursts rather than steadily)](handbook/HB_4_5_the_information_sphere.md#row-v02): feeds other readings (no output of its own)
- **V03** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03): seen working
- **V04** [Coin size by cell type (ATP free energy per type)](handbook/HB_4_5_the_information_sphere.md#row-v04): seen working
- **V05** [Methyl-donor pressure (SAM/SAH) by tissue](handbook/HB_4_5_the_information_sphere.md#row-v05): seen working

### Report

Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): seen working
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): seen working

**This path, by evidence:** 136 seen working; 42 feeds other readings (no output of its own).

[Back to the top](#top)

<a id="path-one-cell"></a>

## Purified or sorted cells (sequencing)

**Taken when** the Deconvolver's mixture check finds one cell type dominant.

**What it gives:** that cell's maintenance and de novo readings on IAM's Law, its distance from 1 and to the ceiling with uncertainties, from the one sample with no control samples; the methylation entropy reading; the Globe and the Locator.

**Evidence run:** none yet; this path has not been confirmed on a real run.

### Intake

The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): no real run of this path read yet
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet
- **A02** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02): no real run of this path read yet
- **A03** [Per-chromosome CpG coverage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03): no real run of this path read yet
- **A04** [Read depth (calls per CpG, per unit)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04): no real run of this path read yet
- **A05** [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05): no real run of this path read yet
- **A06** [Sequencing T>C error rate](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06): no real run of this path read yet
- **A08** [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08): no real run of this path read yet
- **A13** [Reference integrity and provenance](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13): no real run of this path read yet
- **K04** [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04): no real run of this path read yet
- **K07** [Pile-up mask](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07): no real run of this path read yet
- **K09** [Variant guard (common-variant CpG mask)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09): no real run of this path read yet
- **K11** [Genome build and sex chromosomes](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11): no real run of this path read yet
- **K12** [Counting band](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12): no real run of this path read yet
- **K15** [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15): no real run of this path read yet
- **K17** [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17): no real run of this path read yet
- **K20** [Calibrated uncertainty of each share](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20): no real run of this path read yet
- **K21** [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21): no real run of this path read yet
- **K23** [Array probe and sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23): no real run of this path read yet
- **K24** [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24): no real run of this path read yet
- **K25** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25): no real run of this path read yet

### Mask

Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### Calibrate

The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): no real run of this path read yet
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): no real run of this path read yet
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet

### Noise

The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### Detect

Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): no real run of this path read yet
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): no real run of this path read yet
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet

### Separate

The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): no real run of this path read yet
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): no real run of this path read yet
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): no real run of this path read yet
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): no real run of this path read yet
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): no real run of this path read yet
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): no real run of this path read yet
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): no real run of this path read yet
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet

### One cell

When the mixture check finds one cell type dominant, the sample is read as that cell, the Deconvolver confirming it. Its own held molecules are read against the law at its own loose share: the sample is its own reference, with no control samples.

- **B26** [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26): no real run of this path read yet
- **B27** [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

### Validate

A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B03** [Small-share credible interval](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03): no real run of this path read yet
- **B04** [Lineage-level fraction (cell types the reference cannot separate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04): no real run of this path read yet
- **B14** [Sibling-pair markers](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet
- **B34** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34): no real run of this path read yet
- **B35** [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B37** [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37): no real run of this path read yet
- **B38** [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38): no real run of this path read yet
- **B44** [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44): no real run of this path read yet
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet
- **B15** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15): no real run of this path read yet
- **B18** [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18): no real run of this path read yet
- **B20** [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20): no real run of this path read yet
- **B22** [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22): no real run of this path read yet
- **B23** [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23): no real run of this path read yet
- **B25** [Fragmentomics versus methylation discordance per cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25): no real run of this path read yet
- **B28** [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28): no real run of this path read yet
- **I01** [Within-person change between two samples](handbook/HB_5_validation.md#row-i01): no real run of this path read yet
- **I02** [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02): no real run of this path read yet
- **T18** [Jackknife errors](handbook/HB_5_validation.md#row-t18): no real run of this path read yet
- **T09** [End-to-end simulation (inject and recover)](handbook/HB_5_validation.md#row-t09): no real run of this path read yet
- **T10** [Cross-calibration of two methods (Bland-Altman)](handbook/HB_5_validation.md#row-t10): no real run of this path read yet
- **T23** [Per-unit readings (per-unit system)](handbook/HB_5_validation.md#row-t23): no real run of this path read yet
- **T17** [Measurement uncertainty (GUM)](handbook/HB_5_validation.md#row-t17): no real run of this path read yet
- **H10** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](handbook/HB_5_validation.md#row-h10): no real run of this path read yet
- **B39** [Identification side by side: every tool's finding for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39): no real run of this path read yet
- **B41** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41): no real run of this path read yet
- **B42** [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42): no real run of this path read yet
- **S03** [The sample's results report: every result in its place, with its gauge and operating range](handbook/HB_5_validation.md#row-s03): no real run of this path read yet

### Measure

Each confirmed cell is scored on IAM's Law at its own layout, through the same masks, calibration and noise as the call. For a purified sample the whole set of readings is that cell's own: the maintenance and de novo readings and every reading derived from them, the Information Sphere's readings, each with its uncertainty and its place on the gauge between the floor, 1 and the ceiling.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): no real run of this path read yet
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): no real run of this path read yet
- **B46** [Per-cell maintenance and de novo readings by component separation](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b46): no real run of this path read yet
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): no real run of this path read yet
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): no real run of this path read yet
- **C01** [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01): no real run of this path read yet
- **C02** [Maintenance error rate (raw), interior lone losses on held reads](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02): no real run of this path read yet
- **C04** [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04): no real run of this path read yet
- **C05** [Thermodynamic efficiency of the methylation hold (phi)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05): no real run of this path read yet
- **C06** [ATP cost per restore (coins paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06): no real run of this path read yet
- **C08** [Hold alarm (steady-state maintenance error vs reference, in sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08): no real run of this path read yet
- **C09** [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09): no real run of this path read yet
- **C10** [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10): no real run of this path read yet
- **C11** [Co-methylation loss between neighboring CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11): no real run of this path read yet
- **C12** [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12): no real run of this path read yet
- **C13** [Error in firm vs loose (intermediate) tiles](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13): no real run of this path read yet
- **C14** [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14): no real run of this path read yet
- **C15** [U/X/M read fractions](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15): no real run of this path read yet
- **C16** [Mitotic clock (epiTOC2) gain and loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16): no real run of this path read yet
- **C17** [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17): no real run of this path read yet
- **C18** [Whole-sample maintenance error in a mixture](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18): no real run of this path read yet
- **C20** [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20): no real run of this path read yet
- **D01** [Stray writing rate at unmethylated CpGs (1/(1+D))](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01): no real run of this path read yet
- **D02** [Writer selectivity (odds against writing a unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02): no real run of this path read yet
- **D03** [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03): no real run of this path read yet
- **D05** [Active demethylation share (TET share of losses, e)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05): no real run of this path read yet
- **D06** [Stray-traffic power (t)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06): no real run of this path read yet
- **D08** [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08): no real run of this path read yet
- **E01** [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01): no real run of this path read yet
- **E02** [Methylation entropy ratio by genomic compartment](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02): no real run of this path read yet
- **E03** [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03): no real run of this path read yet
- **E04** [Sensitivity: entropy shift per 1 % methylation loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04): no real run of this path read yet
- **F01** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01): no real run of this path read yet
- **F03** [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03): no real run of this path read yet
- **F04** [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04): no real run of this path read yet
- **F05** [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05): no real run of this path read yet
- **F06** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](handbook/HB_4_5_the_information_sphere.md#row-f06): no real run of this path read yet
- **F07** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07): no real run of this path read yet
- **T16** [Methylation entropy (Shannon entropy)](handbook/HB_4_5_the_information_sphere.md#row-t16): no real run of this path read yet
- **T12** [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12): no real run of this path read yet
- **V01** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01): no real run of this path read yet
- **V02** [Suddenness by region (where restores come in bursts rather than steadily)](handbook/HB_4_5_the_information_sphere.md#row-v02): no real run of this path read yet
- **V03** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03): no real run of this path read yet
- **V04** [Coin size by cell type (ATP free energy per type)](handbook/HB_4_5_the_information_sphere.md#row-v04): no real run of this path read yet
- **V05** [Methyl-donor pressure (SAM/SAH) by tissue](handbook/HB_4_5_the_information_sphere.md#row-v05): no real run of this path read yet

### Whole-sample and location

The whole sample's readings follow as a summary line. The Globe maps all 28 million CpGs, and the Locator names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): no real run of this path read yet
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): no real run of this path read yet
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): no real run of this path read yet
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): no real run of this path read yet
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): no real run of this path read yet
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): no real run of this path read yet
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): no real run of this path read yet
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02): no real run of this path read yet
- **F08** [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08): no real run of this path read yet
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): no real run of this path read yet
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): no real run of this path read yet
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): no real run of this path read yet
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): no real run of this path read yet
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): no real run of this path read yet
- **G02** [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02): no real run of this path read yet
- **G03** [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03): no real run of this path read yet
- **G04** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04): no real run of this path read yet
- **G07** [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07): no real run of this path read yet
- **G10** [Per-CpG detection limit at sequencing depth](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10): no real run of this path read yet
- **G13** [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13): no real run of this path read yet
- **G14** [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14): no real run of this path read yet
- **G15** [Morphology of methylation-departure regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15): no real run of this path read yet
- **G16** [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16): no real run of this path read yet
- **T02** [Equal-area genome map (HEALPix pixelization)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02): no real run of this path read yet
- **T04** [Null tests (shuffled and sign-flipped)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04): no real run of this path read yet
- **T05** [Scale of departures along the genome (angular power spectrum, MASTER)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05): no real run of this path read yet
- **T20** [False discovery rate (Benjamini-Hochberg)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20): no real run of this path read yet
- **T21** [Mitotic clock CpGs (epiTOC2)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21): no real run of this path read yet
- **T22** [Replication timing (Repli-seq)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22): no real run of this path read yet
- **T11** [Mean and large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11): no real run of this path read yet
- **T06** [Shape of departing regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06): no real run of this path read yet
- **T32** [Block-shuffle null](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32): no real run of this path read yet
- **T34** [Index of dispersion](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34): no real run of this path read yet
- **T35** [Within-person comparison of two samples (difference imaging)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35): no real run of this path read yet

### Report

Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

**This path, by evidence:** 170 no real run of this path read yet.

[Back to the top](#top)

<a id="path-molecules"></a>

## Single molecules (sequencing)

**Taken when** the input carries whole molecules (molecule files or aligned reads) on any sequencing path.

**What it gives:** the readings that need whole molecules: the restore balance on each molecule, the held-error count by the counter's molecule rule, the two strands of a CpG pair, the runs that mark one cell.

**Evidence run:** none yet; this path has not been confirmed on a real run.

### Intake

The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): no real run of this path read yet
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet

### Mask

Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### Calibrate

The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): no real run of this path read yet
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): no real run of this path read yet
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet

### Noise

The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### Detect

Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): no real run of this path read yet
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): no real run of this path read yet
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet

### Separate

The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): no real run of this path read yet
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): no real run of this path read yet
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): no real run of this path read yet
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): no real run of this path read yet
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): no real run of this path read yet
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): no real run of this path read yet
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): no real run of this path read yet
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet

### Validate

A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **B03** [Small-share credible interval](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03): no real run of this path read yet
- **B04** [Lineage-level fraction (cell types the reference cannot separate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04): no real run of this path read yet
- **B14** [Sibling-pair markers](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet
- **B34** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34): no real run of this path read yet
- **B35** [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B37** [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37): no real run of this path read yet
- **B38** [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38): no real run of this path read yet
- **B44** [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44): no real run of this path read yet
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet

### Measure

Each confirmed cell is scored on IAM's Law at its own layout, through the same masks, calibration and noise as the call: its maintenance reading and its de novo reading, each with its uncertainty, and its place on the gauge between the floor, 1 and the ceiling.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): no real run of this path read yet
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): no real run of this path read yet
- **B46** [Per-cell maintenance and de novo readings by component separation](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b46): no real run of this path read yet
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): no real run of this path read yet
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): no real run of this path read yet

### Single molecules

The readings that need whole molecules: where each molecule came from, whether losses on a molecule come singly or in blocks, CpG pairs marked on one strand only, and molecules that lose their marks together.

- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet
- **B18** [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18): no real run of this path read yet
- **B15** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15): no real run of this path read yet
- **C09** [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09): no real run of this path read yet
- **C10** [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10): no real run of this path read yet
- **C11** [Co-methylation loss between neighboring CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11): no real run of this path read yet
- **C12** [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12): no real run of this path read yet
- **D08** [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08): no real run of this path read yet
- **F07** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07): no real run of this path read yet
- **V01** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01): no real run of this path read yet
- **V02** [Suddenness by region (where restores come in bursts rather than steadily)](handbook/HB_4_5_the_information_sphere.md#row-v02): no real run of this path read yet
- **V03** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03): no real run of this path read yet

### Whole-sample and location

The whole sample's readings follow as a summary line. The Globe maps all 28 million CpGs, and the Locator names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.

*Reads the sequencing atlas, Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs.*

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): no real run of this path read yet
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13) (sequencing atlas, 74 cell types, 28.2 million CpGs): no real run of this path read yet
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): no real run of this path read yet
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): no real run of this path read yet
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): no real run of this path read yet
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): no real run of this path read yet
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): no real run of this path read yet
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): no real run of this path read yet
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02): no real run of this path read yet
- **F08** [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08): no real run of this path read yet
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): no real run of this path read yet
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): no real run of this path read yet
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): no real run of this path read yet
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): no real run of this path read yet
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): no real run of this path read yet

### Report

Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

**This path, by evidence:** 81 no real run of this path read yet.

[Back to the top](#top)

<a id="path-arrays"></a>

## Arrays (450K, EPIC v1, EPIC v2)

**Taken when** the input is an IDAT pair or a table of array values.

**What it gives:** the cell composition against the array atlas v2.1 with posterior intervals; each found cell's methylation entropy reading; the array's own calibration; what the array cannot see, stated.

**Evidence run:** a 450K blood array (GSM2794387).

### Intake (arrays)

The array's raw files are calibrated (background and dye correction), and its probe quality and noise are read. The specimen label is recorded but never used to choose anything.

- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): seen working
- **R02** [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02): seen working
- **R03** [Array noise index and gate](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03): feeds other readings (no output of its own)
- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working
- **K17** [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17): seen working
- **A02** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02): seen working
- **A06** [Sequencing T>C error rate](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06): seen working
- **K22** [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22): seen working
- **A04** [Read depth (calls per CpG, per unit)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04): seen working
- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): seen working
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): seen working
- **A13** [Reference integrity and provenance](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13): seen working
- **K11** [Genome build and sex chromosomes](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11): seen working

### Calibrate (arrays)

The array calibrates itself on its own always-methylated and always-unmethylated probes before any cell is named.

- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): seen working
- **T33** [Array composition (constrained internal linear combination)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33): seen working

### Separate (arrays)

Identification in the same order as for sequencing, against the array atlas v2.1: the call, its posterior intervals and each found cell's confirmation.

- **B41** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41): seen working
- **R04** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04): seen working
- **AV01** [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01): feeds other readings (no output of its own)
- **AV02** [IAM-Atlas v2.1: the 95 % range of every reference value](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02): feeds other readings (no output of its own)
- **AV03** [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03): feeds other readings (no output of its own)
- **AV04** [IAM-Atlas v2.1: convergence certificate and observation count at every value](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04): feeds other readings (no output of its own)
- **AV05** [IAM-Atlas v2.1: the site table and its genome keys](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05): feeds other readings (no output of its own)
- **AV06** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06): seen working
- **AV07** [IAM-Atlas v2.1: sex-chromosome sites](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07): feeds other readings (no output of its own)
- **AV08** [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08): feeds other readings (no output of its own)
- **AV09** [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09): feeds other readings (no output of its own)
- **AV10** [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10): feeds other readings (no output of its own)
- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): seen working
- **AT01** [Per-CpG methylation level, atlas layout (74 cell types)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01): seen working
- **AT02** [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02): seen working
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05): seen working
- **AT14** [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14): seen working
- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): seen working
- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): seen working
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): seen working
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): seen working
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **B27** [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27): seen working
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): seen working
- **B34** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34): seen working
- **B35** [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B37** [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37): seen working
- **B38** [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38): seen working
- **B39** [Identification side by side: every tool's finding for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39): seen working
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): seen working
- **B42** [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42): seen working
- **B44** [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44): seen working
- **H10** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](handbook/HB_5_validation.md#row-h10): seen working
- **I01** [Within-person change between two samples](handbook/HB_5_validation.md#row-i01): seen working

### Measure (arrays)

Each confirmed cell's methylation entropy reading against the array atlas, with its uncertainty. What the array cannot see is stated, not read as no change.

- **R06** [Normalized methylation entropy at identity CpGs (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06): seen working
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): seen working
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): seen working
- **R10** [Fisher-Rao distance from the expected reference state (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10): seen working
- **R11** [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11): seen working
- **R12** [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12): seen working
- **F01** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01): seen working
- **R05** [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05): seen working
- **V04** [Coin size by cell type (ATP free energy per type)](handbook/HB_4_5_the_information_sphere.md#row-v04): seen working
- **C04** [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04): seen working
- **C14** [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14): seen working
- **E01** [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01): seen working
- **E02** [Methylation entropy ratio by genomic compartment](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02): seen working
- **E03** [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03): seen working
- **E04** [Sensitivity: entropy shift per 1 % methylation loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04): seen working
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): seen working
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02): seen working
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): seen working
- **G02** [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02): seen working
- **G03** [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03): seen working
- **G04** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04): seen working
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): seen working
- **V01** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01): seen working
- **V03** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03): seen working
- **V05** [Methyl-donor pressure (SAM/SAH) by tissue](handbook/HB_4_5_the_information_sphere.md#row-v05): seen working

**This path, by evidence:** 66 seen working; 10 feeds other readings (no output of its own).

[Back to the top](#top)

