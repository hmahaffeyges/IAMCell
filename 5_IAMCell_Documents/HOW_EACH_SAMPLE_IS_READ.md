# How each kind of sample is read

One page per path. The path is chosen by what the sample's own data show (the Deconvolver's found cells, its mixture check, the input form), never by the specimen label; the label is recorded and compared with what was found.
Every instrument is listed in the order it runs, with its Handbook row, and marked from evidence: **seen working** means it wrote a result on a real one-button run of that path.

## Plasma cell-free DNA (sequencing)

**When:** the Deconvolver finds a cell-free composition (blood cells with organ cells, the plasma background template supported by the fit); fragment lengths, when the reads carry them.

**Evidence run:** plasma pd01 (PRJNA952575, deep healthy plasma).

### intake

read the input (.pat, BAM, coverage) into per-CpG calls and molecules; meters (conversion, depth, read halves); the label recorded, never used. It must receive: the raw input.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): seen working
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working

### 1 mask

remove chrX, chrY, chrM, allelic candidates and the ENCODE blacklist before calibration. It must receive: intake's per-CpG calls.

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16): seen working
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29): feeds other readings (no output of its own)
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### 2 calibrate

the instrument line on the axis CpGs (all-held, all-bare): offset a, gain b, the held-call term (the platform calibration line). It must receive: masked calls.

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): seen working
- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): belongs to another path
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): seen working
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24): seen working
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04): seen working

### 3 noise

the sample's read halves (phi) and noise maps 1 and 2 (sigma2) and the genome covariance in one weight per CpG and marker; null test of the halves. It must receive: calibrated calls.

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05): seen working
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06): feeds other readings (no output of its own)
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07): seen working
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08): seen working
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### 4 detect

detection by address: matched filter on birthmarks (ILC per cell), brilliance-weighted stacking, look-elsewhere, injection reliability. It must receive: calibrated calls, weights.

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): seen working
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): seen working
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27): feeds other readings (no output of its own)
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09): seen working
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10): feeds other readings (no output of its own)
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working

### 5 separate

the Deconvolver's call on the law's levels with weights, plasma background and unknown fitted jointly; the second method (NILC / B13); the chi-square confidence mask; the Globe as the residual map. It must receive: calibrated calls, weights, candidates.

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): seen working
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): seen working
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): seen working
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): seen working
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17): seen working

### 5 plasma pieces

plasma background template and unknown cell kept where the fit supports them; fragment channel (size, footprint, fuzziness) as a second band when fragments exist. It must receive: molecules with fragment lengths.

- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **AT28** [Fragment channel: size, footprint, fuzziness](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28): seen working
- **B22** [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22): seen working
- **B23** [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23): seen working
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B42** [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working

### 6 validate

confirmed = detected (4) and carries a share (5) and its own signature agrees: evidence families, marker halves, Sphere with-and-without, restore balance, unique runs, valleys, law fingerprint, read by origin, lab halves; banana; lineages and Fisher; rejected shares refit once. It must receive: 4 and 5.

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
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12): feeds other readings (no output of its own)
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19): feeds other readings (no output of its own)
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26): seen working
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20): seen working
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): seen working

### 7 measure

each confirmed cell scored through the same objects (stage 1 masks, stage 2 line, stage 3 noise, stage 5 confidence mask): per-cell readings (unique runs; component separation with measured templates and noise maps), each cell's place on the gauge. It must receive: confirmed cells, banana draws, masks, line, noise, confidence mask.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): seen working
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): seen working
- **B46** Per-cell maintenance and de novo readings by component separation: feeds other readings (no output of its own)
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): seen working
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): seen working

### 8 whole-sample and location

the Law Sphere, domains and regions, islands, clusters, the Globe and the Locator naming places; the whole sample a summary line; array-blind regions (G09): changes in CpGs no 450K or EPIC probe covers, so an array's silence there is not read as no change. It must receive: the same objects and the confirmed cells.

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): seen working
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11): feeds other readings (no output of its own)
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13): feeds other readings (no output of its own)
- **AV06** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06): did not run on this path
- **AV09** [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09): feeds other readings (no output of its own)
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): seen working
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): seen working
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): seen working
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): seen working
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02): seen working
- **F08** [Law Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08): seen working
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): seen working
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): feeds other readings (no output of its own)
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): seen working
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): seen working
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): seen working
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): belongs to another path
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): seen working

### 9 report

every result to the bundle and the report; the label compared with what was found. It must receive: the bundle.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): seen working
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): seen working

### Also wrote a result on this run (not yet placed in a stage above)

- **A02** Genetic sex from the molecules
- **A03** Per-chromosome CpG coverage
- **A04** Read depth (calls per CpG, per unit)
- **A05** Bisulfite non-conversion rate (CpH, lambda spike-in)
- **A06** Sequencing T>C error rate
- **A08** M-bias / read-end damage
- **A13** Reference integrity and provenance
- **AT01** Per-CpG methylation level, atlas layout (74 cell types)
- **AT02** Methylation state per CpG (methylated / unmethylated / intermediate)
- **AT14** Array probe coverage
- **AT15** Fragment-length windows
- **AT21** Simulation set (synthetic plasma)
- **B15** Anomalous read detection, then tissue of origin (score first, identify after)
- **B18** Sporadic de novo errors versus coordinated methylation blocks on one read
- **B20** Cell-type consistency check (law fingerprint check)
- **B25** Fragmentomics versus methylation discordance per cell
- **B26** Mixture check (second lineage above its limit)
- **B27** Dominant cell type and its share
- **B28** Unmethylated runs where every cell type is methylated (loss side of score first)
- **B39** Identification side by side: every tool's finding for each candidate cell
- **B41** Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)
- **C01** Maintenance error rate at methylated CpGs (observed over the law)
- **C02** Maintenance error rate (raw), interior lone losses on held reads
- **C04** Retention energy per methylated CpG
- **C05** Thermodynamic efficiency of the methylation hold (phi)
- **C06** ATP cost per restore (coins paid per mark restored)
- **C08** Hold alarm (steady-state maintenance error vs reference, in sigma)
- **C09** Steady-state maintenance error by molecule length and by CpG distance
- **C10** Loss over-dispersion across molecules
- **C11** Co-methylation loss between neighboring CpGs
- **C12** Run lengths of consecutive losses (processive vs distributive)
- **C13** Error in firm vs loose (intermediate) tiles
- **C14** PMD fraction (loose share L)
- **C15** U/X/M read fractions
- **C16** Mitotic clock (epiTOC2) gain and loss
- **C17** Late- vs early-replication hypomethylation
- **C18** Whole-sample maintenance error in a mixture
- **C20** Retention energy per CpG (map, kT)
- **D01** Stray writing rate at unmethylated CpGs (1/(1+D))
- **D02** Writer selectivity (odds against writing a unmethylated site)
- **D03** De novo methylation rate on IAM's Law (D_law / D, with its operating range)
- **D05** Active demethylation share (TET share of losses, e)
- **D06** Stray-traffic power (t)
- **E01** Normalized methylation entropy at cell-identity CpGs
- **E02** Methylation entropy ratio by genomic compartment
- **E03** Distance to maximum entropy (headroom)
- **E04** Sensitivity: entropy shift per 1 % methylation loss
- **F01** Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)
- **F03** Angle to the law's predicted state, and its alarm over the counting floor
- **F04** State fidelity to the law (cos^2)
- **F05** Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)
- **F06** Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)
- **F07** Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)
- **G02** Epimutation load (stochastic epigenetic mutations, SEM load)
- **G03** Overdispersion of maintenance error between regions
- **G04** Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)
- **G10** Per-CpG detection limit at sequencing depth
- **G13** Windows of changed co-methylation and run lengths (2 kb and 10 kb)
- **G14** Changed places vs reference chance-call allowance
- **G15** Morphology of methylation-departure regions (Minkowski functionals)
- **G16** Large-scale tilt of the departure map (monopole, dipole)
- **H10** Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)
- **I01** Within-person change between two samples
- **K11** Genome build and sex chromosomes
- **K17** Atlas column calibration flag
- **K24** Copy overdispersion (read-half phi)
- **K25** Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)
- **R05** Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it
- **V01** Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)
- **V03** Copy-timing lag layer (the extra loss while the new strand waits for its marks)
- **V04** Coin size by cell type (ATP free energy per type)
- **V05** Methyl-donor pressure (SAM/SAH) by tissue

**This path, by evidence:** 68 seen working; 13 feeds other readings (no output of its own); 2 belongs to another path; 1 did not run on this path.

## Whole blood, buffy coat and tissue (sequencing, a cellular mixture)

**When:** the Deconvolver finds several cell types in a cellular sample.

**Evidence run:** the full-mix known answer E4 (synthetic, drawn on the law).

### intake

read the input (.pat, BAM, coverage) into per-CpG calls and molecules; meters (conversion, depth, read halves); the label recorded, never used. It must receive: the raw input.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): seen working
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working

### 1 mask

remove chrX, chrY, chrM, allelic candidates and the ENCODE blacklist before calibration. It must receive: intake's per-CpG calls.

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16): seen working
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29): feeds other readings (no output of its own)
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### 2 calibrate

the instrument line on the axis CpGs (all-held, all-bare): offset a, gain b, the held-call term (the platform calibration line). It must receive: masked calls.

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): seen working
- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): belongs to another path
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): seen working
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24): seen working
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04): seen working

### 3 noise

the sample's read halves (phi) and noise maps 1 and 2 (sigma2) and the genome covariance in one weight per CpG and marker; null test of the halves. It must receive: calibrated calls.

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): seen working
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05): seen working
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06): feeds other readings (no output of its own)
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07): seen working
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08): seen working
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): seen working

### 4 detect

detection by address: matched filter on birthmarks (ILC per cell), brilliance-weighted stacking, look-elsewhere, injection reliability. It must receive: calibrated calls, weights.

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): seen working
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): seen working
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27): feeds other readings (no output of its own)
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09): seen working
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10): feeds other readings (no output of its own)
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): seen working

### 5 separate

the Deconvolver's call on the law's levels with weights, plasma background and unknown fitted jointly; the second method (NILC / B13); the chi-square confidence mask; the Globe as the residual map. It must receive: calibrated calls, weights, candidates.

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): seen working
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): seen working
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): seen working
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): feeds other readings (no output of its own)
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): seen working
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): seen working
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): seen working
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17): seen working

### 6 validate

confirmed = detected (4) and carries a share (5) and its own signature agrees: evidence families, marker halves, Sphere with-and-without, restore balance, unique runs, valleys, law fingerprint, read by origin, lab halves; banana; lineages and Fisher; rejected shares refit once. It must receive: 4 and 5.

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
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12): feeds other readings (no output of its own)
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19): feeds other readings (no output of its own)
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26): seen working
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20): seen working
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): seen working

### 7 measure

each confirmed cell scored through the same objects (stage 1 masks, stage 2 line, stage 3 noise, stage 5 confidence mask): per-cell readings (unique runs; component separation with measured templates and noise maps), each cell's place on the gauge. It must receive: confirmed cells, banana draws, masks, line, noise, confidence mask.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): seen working
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): seen working
- **B46** Per-cell maintenance and de novo readings by component separation: feeds other readings (no output of its own)
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): seen working
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): seen working

### 8 whole-sample and location

the Law Sphere, domains and regions, islands, clusters, the Globe and the Locator naming places; the whole sample a summary line; array-blind regions (G09): changes in CpGs no 450K or EPIC probe covers, so an array's silence there is not read as no change. It must receive: the same objects and the confirmed cells.

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): seen working
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11): feeds other readings (no output of its own)
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13): feeds other readings (no output of its own)
- **AV06** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06): did not run on this path
- **AV09** [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09): feeds other readings (no output of its own)
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): seen working
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): seen working
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): seen working
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): seen working
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): seen working
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): seen working
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): seen working
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): seen working
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02): seen working
- **F08** [Law Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08): seen working
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): seen working
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): feeds other readings (no output of its own)
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): seen working
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): seen working
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): seen working
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): belongs to another path
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): seen working

### 9 report

every result to the bundle and the report; the label compared with what was found. It must receive: the bundle.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): seen working
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): seen working

### Also wrote a result on this run (not yet placed in a stage above)

- **A02** Genetic sex from the molecules
- **A03** Per-chromosome CpG coverage
- **A04** Read depth (calls per CpG, per unit)
- **A05** Bisulfite non-conversion rate (CpH, lambda spike-in)
- **A06** Sequencing T>C error rate
- **A08** M-bias / read-end damage
- **A13** Reference integrity and provenance
- **AT01** Per-CpG methylation level, atlas layout (74 cell types)
- **AT02** Methylation state per CpG (methylated / unmethylated / intermediate)
- **AT14** Array probe coverage
- **AT15** Fragment-length windows
- **AT21** Simulation set (synthetic plasma)
- **AT28** Fragment channel: size, footprint, fuzziness
- **B15** Anomalous read detection, then tissue of origin (score first, identify after)
- **B18** Sporadic de novo errors versus coordinated methylation blocks on one read
- **B20** Cell-type consistency check (law fingerprint check)
- **B22** cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)
- **B23** Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)
- **B25** Fragmentomics versus methylation discordance per cell
- **B26** Mixture check (second lineage above its limit)
- **B27** Dominant cell type and its share
- **B28** Unmethylated runs where every cell type is methylated (loss side of score first)
- **B39** Identification side by side: every tool's finding for each candidate cell
- **B41** Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)
- **B42** The nucleosome footprint as a witness of a called cell's presence
- **C01** Maintenance error rate at methylated CpGs (observed over the law)
- **C02** Maintenance error rate (raw), interior lone losses on held reads
- **C04** Retention energy per methylated CpG
- **C05** Thermodynamic efficiency of the methylation hold (phi)
- **C06** ATP cost per restore (coins paid per mark restored)
- **C08** Hold alarm (steady-state maintenance error vs reference, in sigma)
- **C09** Steady-state maintenance error by molecule length and by CpG distance
- **C10** Loss over-dispersion across molecules
- **C11** Co-methylation loss between neighboring CpGs
- **C12** Run lengths of consecutive losses (processive vs distributive)
- **C13** Error in firm vs loose (intermediate) tiles
- **C14** PMD fraction (loose share L)
- **C15** U/X/M read fractions
- **C16** Mitotic clock (epiTOC2) gain and loss
- **C17** Late- vs early-replication hypomethylation
- **C18** Whole-sample maintenance error in a mixture
- **C20** Retention energy per CpG (map, kT)
- **D01** Stray writing rate at unmethylated CpGs (1/(1+D))
- **D02** Writer selectivity (odds against writing a unmethylated site)
- **D03** De novo methylation rate on IAM's Law (D_law / D, with its operating range)
- **D05** Active demethylation share (TET share of losses, e)
- **D06** Stray-traffic power (t)
- **E01** Normalized methylation entropy at cell-identity CpGs
- **E02** Methylation entropy ratio by genomic compartment
- **E03** Distance to maximum entropy (headroom)
- **E04** Sensitivity: entropy shift per 1 % methylation loss
- **F01** Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)
- **F03** Angle to the law's predicted state, and its alarm over the counting floor
- **F04** State fidelity to the law (cos^2)
- **F05** Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)
- **F06** Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)
- **F07** Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)
- **G02** Epimutation load (stochastic epigenetic mutations, SEM load)
- **G03** Overdispersion of maintenance error between regions
- **G04** Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)
- **G10** Per-CpG detection limit at sequencing depth
- **G13** Windows of changed co-methylation and run lengths (2 kb and 10 kb)
- **G14** Changed places vs reference chance-call allowance
- **G15** Morphology of methylation-departure regions (Minkowski functionals)
- **G16** Large-scale tilt of the departure map (monopole, dipole)
- **H10** Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)
- **I01** Within-person change between two samples
- **K11** Genome build and sex chromosomes
- **K17** Atlas column calibration flag
- **K24** Copy overdispersion (read-half phi)
- **K25** Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)
- **R05** Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it
- **V01** Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)
- **V03** Copy-timing lag layer (the extra loss while the new strand waits for its marks)
- **V04** Coin size by cell type (ATP free energy per type)
- **V05** Methyl-donor pressure (SAM/SAH) by tissue

**This path, by evidence:** 60 seen working; 12 feeds other readings (no output of its own); 2 belongs to another path; 1 did not run on this path.

## Purified or sorted cells, or one cell type dominant (sequencing)

**When:** the Deconvolver's mixture check finds one cell type dominant.

**Evidence run:** none yet; this path has not been confirmed on a real run.

### intake

read the input (.pat, BAM, coverage) into per-CpG calls and molecules; meters (conversion, depth, read halves); the label recorded, never used. It must receive: the raw input.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): no real run of this path read yet
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): no real run of this path read yet
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet

### 1 mask

remove chrX, chrY, chrM, allelic candidates and the ENCODE blacklist before calibration. It must receive: intake's per-CpG calls.

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16): no real run of this path read yet
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### 2 calibrate

the instrument line on the axis CpGs (all-held, all-bare): offset a, gain b, the held-call term (the platform calibration line). It must receive: masked calls.

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): no real run of this path read yet
- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): no real run of this path read yet
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): no real run of this path read yet
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24): no real run of this path read yet
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04): no real run of this path read yet

### 3 noise

the sample's read halves (phi) and noise maps 1 and 2 (sigma2) and the genome covariance in one weight per CpG and marker; null test of the halves. It must receive: calibrated calls.

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05): no real run of this path read yet
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06): no real run of this path read yet
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07): no real run of this path read yet
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### 4 detect

detection by address: matched filter on birthmarks (ILC per cell), brilliance-weighted stacking, look-elsewhere, injection reliability. It must receive: calibrated calls, weights.

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): no real run of this path read yet
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): no real run of this path read yet
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27): no real run of this path read yet
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09): no real run of this path read yet
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet

### 5 separate

the Deconvolver's call on the law's levels with weights, plasma background and unknown fitted jointly; the second method (NILC / B13); the chi-square confidence mask; the Globe as the residual map. It must receive: calibrated calls, weights, candidates.

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): no real run of this path read yet
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): no real run of this path read yet
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): no real run of this path read yet
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): no real run of this path read yet
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): no real run of this path read yet
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): no real run of this path read yet
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): no real run of this path read yet
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17): no real run of this path read yet

### 5 one cell

the mixture check finds one dominant cell: it is read as that cell, the Deconvolver confirming it; the whole-sample maintenance reading (Maintenance reading) on its own molecules. It must receive: the call's shares.

- **B26** [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26): no real run of this path read yet
- **B27** [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

### 6 validate

confirmed = detected (4) and carries a share (5) and its own signature agrees: evidence families, marker halves, Sphere with-and-without, restore balance, unique runs, valleys, law fingerprint, read by origin, lab halves; banana; lineages and Fisher; rejected shares refit once. It must receive: 4 and 5.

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
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12): no real run of this path read yet
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19): no real run of this path read yet
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26): no real run of this path read yet
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20): no real run of this path read yet
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet

### 7 measure

each confirmed cell scored through the same objects (stage 1 masks, stage 2 line, stage 3 noise, stage 5 confidence mask): per-cell readings (unique runs; component separation with measured templates and noise maps), each cell's place on the gauge. It must receive: confirmed cells, banana draws, masks, line, noise, confidence mask.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): no real run of this path read yet
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): no real run of this path read yet
- **B46** Per-cell maintenance and de novo readings by component separation: no real run of this path read yet
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): no real run of this path read yet
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): no real run of this path read yet

### 8 whole-sample and location

the Law Sphere, domains and regions, islands, clusters, the Globe and the Locator naming places; the whole sample a summary line; array-blind regions (G09): changes in CpGs no 450K or EPIC probe covers, so an array's silence there is not read as no change. It must receive: the same objects and the confirmed cells.

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): no real run of this path read yet
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11): no real run of this path read yet
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13): no real run of this path read yet
- **AV06** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06): no real run of this path read yet
- **AV09** [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09): no real run of this path read yet
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): no real run of this path read yet
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): no real run of this path read yet
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): no real run of this path read yet
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): no real run of this path read yet
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): no real run of this path read yet
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): no real run of this path read yet
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02): no real run of this path read yet
- **F08** [Law Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08): no real run of this path read yet
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): no real run of this path read yet
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): no real run of this path read yet
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): no real run of this path read yet
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): no real run of this path read yet
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): no real run of this path read yet
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): no real run of this path read yet
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): no real run of this path read yet

### 9 report

every result to the bundle and the report; the label compared with what was found. It must receive: the bundle.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

**This path, by evidence:** 78 no real run of this path read yet.

## Single molecules (sequencing; readings that need whole molecules)

**When:** molecule files (.pat or BAM) on any sequencing path.

**Evidence run:** none yet; this path has not been confirmed on a real run.

### intake

read the input (.pat, BAM, coverage) into per-CpG calls and molecules; meters (conversion, depth, read halves); the label recorded, never used. It must receive: the raw input.

- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): no real run of this path read yet
- **R01** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01): no real run of this path read yet
- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet

### 1 mask

remove chrX, chrY, chrM, allelic candidates and the ENCODE blacklist before calibration. It must receive: intake's per-CpG calls.

- **AT16** [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16): no real run of this path read yet
- **AT29** [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### 2 calibrate

the instrument line on the axis CpGs (all-held, all-bare): offset a, gain b, the held-call term (the platform calibration line). It must receive: masked calls.

- **B07** [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07): no real run of this path read yet
- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): no real run of this path read yet
- **A11** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11): no real run of this path read yet
- **AT24** [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24): no real run of this path read yet
- **AT04** [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04): no real run of this path read yet

### 3 noise

the sample's read halves (phi) and noise maps 1 and 2 (sigma2) and the genome covariance in one weight per CpG and marker; null test of the halves. It must receive: calibrated calls.

- **A10** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10): no real run of this path read yet
- **AT05** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05): no real run of this path read yet
- **AT06** [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06): no real run of this path read yet
- **AT07** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07): no real run of this path read yet
- **AT08** [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08): no real run of this path read yet
- **B31** [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31): no real run of this path read yet

### 4 detect

detection by address: matched filter on birthmarks (ILC per cell), brilliance-weighted stacking, look-elsewhere, injection reliability. It must receive: calibrated calls, weights.

- **B05** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05): no real run of this path read yet
- **B19** [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19): no real run of this path read yet
- **AT27** [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27): no real run of this path read yet
- **AT09** [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09): no real run of this path read yet
- **AT10** [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10): no real run of this path read yet
- **B32** [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32): no real run of this path read yet

### 5 separate

the Deconvolver's call on the law's levels with weights, plasma background and unknown fitted jointly; the second method (NILC / B13); the chi-square confidence mask; the Globe as the residual map. It must receive: calibrated calls, weights, candidates.

- **B01** [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01): no real run of this path read yet
- **B02** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02): no real run of this path read yet
- **B06** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06): no real run of this path read yet
- **B10** [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10): no real run of this path read yet
- **B21** [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21): no real run of this path read yet
- **B13** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13): no real run of this path read yet
- **B33** [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33): no real run of this path read yet
- **AT17** [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17): no real run of this path read yet

### 6 validate

confirmed = detected (4) and carries a share (5) and its own signature agrees: evidence families, marker halves, Sphere with-and-without, restore balance, unique runs, valleys, law fingerprint, read by origin, lab halves; banana; lineages and Fisher; rejected shares refit once. It must receive: 4 and 5.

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
- **AT12** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12): no real run of this path read yet
- **AT19** [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19): no real run of this path read yet
- **AT26** [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26): no real run of this path read yet
- **AT20** [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20): no real run of this path read yet
- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet

### 7 measure

each confirmed cell scored through the same objects (stage 1 masks, stage 2 line, stage 3 noise, stage 5 confidence mask): per-cell readings (unique runs; component separation with measured templates and noise maps), each cell's place on the gauge. It must receive: confirmed cells, banana draws, masks, line, noise, confidence mask.

- **B16** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16): no real run of this path read yet
- **B17** [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17): no real run of this path read yet
- **B46** Per-cell maintenance and de novo readings by component separation: no real run of this path read yet
- **B29** [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29): no real run of this path read yet
- **B30** [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30): no real run of this path read yet

### 7 single molecules

molecule-level instruments: read-level origin, sporadic versus block errors, half-marked sites, coherent molecules. It must receive: molecules.

- **B12** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12): no real run of this path read yet
- **B18** [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18): no real run of this path read yet
- **B15** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15): no real run of this path read yet

### 8 whole-sample and location

the Law Sphere, domains and regions, islands, clusters, the Globe and the Locator naming places; the whole sample a summary line; array-blind regions (G09): changes in CpGs no 450K or EPIC probe covers, so an array's silence there is not read as no change. It must receive: the same objects and the confirmed cells.

- **A07** [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07): no real run of this path read yet
- **AT11** [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11): no real run of this path read yet
- **AT13** [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13): no real run of this path read yet
- **AV06** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06): no real run of this path read yet
- **AV09** [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09): no real run of this path read yet
- **B24** [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24): no real run of this path read yet
- **B36** [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36): no real run of this path read yet
- **B40** [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40): no real run of this path read yet
- **B43** [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43): no real run of this path read yet
- **C07** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07): no real run of this path read yet
- **D04** [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04): no real run of this path read yet
- **D07** [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07): no real run of this path read yet
- **E05** [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05): no real run of this path read yet
- **F02** [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f02): no real run of this path read yet
- **F08** [Law Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere_law_sphere.md#row-f08): no real run of this path read yet
- **G01** [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01): no real run of this path read yet
- **G05** [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05): no real run of this path read yet
- **G08** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08): no real run of this path read yet
- **G09** [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09): no real run of this path read yet
- **G12** [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12): no real run of this path read yet
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): no real run of this path read yet
- **R09** [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09): no real run of this path read yet

### 9 report

every result to the bundle and the report; the label compared with what was found. It must receive: the bundle.

- **S02** [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02): no real run of this path read yet
- **B09** [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09): no real run of this path read yet

**This path, by evidence:** 78 no real run of this path read yet.

## Arrays (450K, EPIC v1, EPIC v2)

**When:** IDAT pairs or a beta table.

**Evidence run:** a 450K blood array (GSM2794387).

### intake (arrays)

IDAT calibration (noob, dye bias), SNP noise read and gate; the label recorded, never used. It must receive: IDAT pair.

- **R02** [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02): seen working
- **R03** [Array noise index and gate](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03): feeds other readings (no output of its own)
- **A01** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01): seen working

### 2 calibrate (arrays)

the array's own calibration line before the call. It must receive: calibrated betas.

- **B45** [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45): seen working
- **T33** [Array composition (constrained internal linear combination)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33): seen working

### 5 separate (arrays)

identification in Planck's order on arrays against IAM-Atlas v2.1. It must receive: calibrated betas.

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

### 7 measure (arrays)

each confirmed cell's per-cell entropy reading against IAM-Atlas v2.1. It must receive: confirmed cells.

- **R06** [Normalized methylation entropy at identity CpGs (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06): seen working
- **R07** [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07): seen working
- **R10** [Fisher-Rao distance from the expected reference state (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10): seen working
- **R11** [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11): seen working
- **R12** [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12): seen working

### Also wrote a result on this run (not yet placed in a stage above)

- **A02** Genetic sex from the molecules
- **A04** Read depth (calls per CpG, per unit)
- **A06** Sequencing T>C error rate
- **A07** Islands meter (library false-call floor)
- **A11** Laboratory term (instrument calibration to the law)
- **A13** Reference integrity and provenance
- **AT01** Per-CpG methylation level, atlas layout (74 cell types)
- **AT02** Methylation state per CpG (methylated / unmethylated / intermediate)
- **AT05** Biological variability per CpG (donor-to-donor)
- **AT14** Array probe coverage
- **B01** The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)
- **B05** Cell-type-specific matched filter (signal of one cell, nulling its close relatives)
- **B09** Sample identity / purity check (declared cell type vs measured)
- **B19** Stacked per-cell signal across marker CpGs (brilliance-weighted z)
- **B21** Unknown cell type (reference-free deconvolution catch-all column)
- **B27** Dominant cell type and its share
- **B32** Candidate confirmation by its own evidence (reliability by injection, second method)
- **B33** Marker confidence map (where the named cells cannot explain the sample)
- **B34** Candidate witnesses (independent evidence for each called cell before its scores are reported)
- **B35** Marker halves: the call on two disjoint halves of the identifying CpGs
- **B36** The Information Sphere's with-and-without test for each candidate cell
- **B37** The restore balance on a candidate cell's own molecules
- **B38** Evidence families: the confirmation rule for each candidate cell
- **B39** Identification side by side: every tool's finding for each candidate cell
- **B40** Every flagged place side by side, named with its genes
- **B42** The nucleosome footprint as a witness of a called cell's presence
- **B44** Is each called cell needed? Its share at its own unmethylated runs
- **C04** Retention energy per methylated CpG
- **C14** PMD fraction (loose share L)
- **E01** Normalized methylation entropy at cell-identity CpGs
- **E02** Methylation entropy ratio by genomic compartment
- **E03** Distance to maximum entropy (headroom)
- **E04** Sensitivity: entropy shift per 1 % methylation loss
- **E05** Island and PMD regions (entropy, level change)
- **F01** Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)
- **F02** Regions changed on the information sphere
- **G01** Spatial clustering of departures (entropy side, whole genome, own cell)
- **G02** Epimutation load (stochastic epigenetic mutations, SEM load)
- **G03** Overdispersion of maintenance error between regions
- **G04** Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)
- **G09** Array-blind regions
- **H10** Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)
- **I01** Within-person change between two samples
- **K11** Genome build and sex chromosomes
- **K17** Atlas column calibration flag
- **K22** Array dye bias, background and probe-type normalization
- **R01** Array intake QC (control probes, detection p, bead counts, call rate, sex)
- **R05** Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it
- **R09** Array globe of per-CpG departure from atlas
- **S02** Report safeguards: claim scan, scope, red flags
- **V01** Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)
- **V03** Copy-timing lag layer (the extra loss while the new strand waits for its marks)
- **V04** Coin size by cell type (ATP free energy per type)
- **V05** Methyl-donor pressure (SAM/SAH) by tissue

**This path, by evidence:** 12 seen working; 10 feeds other readings (no output of its own).

