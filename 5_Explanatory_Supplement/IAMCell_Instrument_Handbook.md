# IAMCell Instrument Handbook

*Generated from the project's single record (fingerprint 72a8e41a992fed6e; law module d7a3a470b8c3c7ce). One of the three instrument documents, with the book and the Decoder.*

<a id="contents"></a>
## Contents

**[1. Introduction](#part-1)**

- [1.1 IAMCell: Physics of Informational Fidelity and Metrology of the Methylome](#masthead)
- [1.2 How this Handbook and the repository are laid out](#guide)
- [1.3 What knowing the equations of state lets you do](#lets)
- [1.4 What IAMCell is, and how one sample is read](#intro)
- [1.5 M, the Mach of the methylome](#mach)
- [1.6 Where the 1 comes from: the law sets the level, the atlas gives the layout](#where_one)
- [1.7 The equations of state in plain words](#plain)
- [1.8 Calibration and thermodynamics](#thermo)
- [1.9 Laboratories: one number, not a batch correction](#labterm_vs_batch)
- [1.10 What each quantity says about the cell](#cell_says)
- [1.11 Numbers worth knowing](#numbers)
- [1.12 A translator: IAMCell's words and the field's](#translator)
- [1.13 IAMCell beside current practice](#beside)

**[2. IAM's Law](#part-2)**

- [2.1 IAM's Law and its equations of state](#law)

<details>
<summary>&#9654; Show the 50 entries in 2.1</summary>

- [Boltzmann constant (`K_B`)](#law-k-b)
- [Avogadro constant (`N_A`)](#law-n-a)
- [Cell temperature (37 C) (`T_CELL`)](#law-t-cell)
- [In-cell free energy of ATP hydrolysis (`DG_ATP`)](#law-dg-atp)
- [The atlas laboratory's calibration term (`ATLAS_TERM_LAW`)](#law-atlas-term-law)
- [Pooled response of the unmethylated side (`KAPPA_POOLED`)](#law-kappa-pooled)
- [Person-to-person width on the unmethylated side (`SD_PERSON_LND_BARE`)](#law-sd-person-lnd-bare)
- [Person-to-person width, maintenance side (`SD_PERSON_LN_HELD`)](#law-sd-person-ln-held)
- [One ATP in thermal kicks (`M`)](#law-m)
- [Lower fixed point (the least error one ATP can buy) (`FLOOR`)](#law-floor)
- [Work per maintenance restore (`W`)](#law-w)
- [Restores per loss (maintenance odds) (`G_OVER_F`)](#law-g-over-f)
- [Reference maintenance error per methylated CpG (`EPS_LAW`)](#law-eps-law)
- [Retention energy of a methylated CpG (`E_HOLD`)](#law-e-hold)
- [Maintenance efficiency (`PHI`)](#law-phi)
- [The person's share of the person-to-person variance (1/6) (`PERSON_SHARE`)](#law-person-share)
- [Maintenance efficiency, compact form (`PHI_COMPACT`)](#law-phi-compact)
- [Restore balance (held plus lost) (`Q_CELL`)](#law-q-cell)
- [Domain-term amount at a typical cell (`N_TYPICAL`)](#law-n-typical)
- [Lower fixed point in balance units (`BALANCE_AT_FLOOR`)](#law-balance-at-floor)
- [Balance of a sudden write (`BALANCE_AT_COIN_FLIP`)](#law-balance-at-coin-flip)
- [Pump ceiling (`PUMP_CEILING`)](#law-pump-ceiling)
- [Upper fixed point (the full surface) (`CEILING_EPS`)](#law-ceiling-eps)
- [Hold gained per extra kick of push (`DEDW_2M`)](#law-dedw-2m)
- [Hold gained per extra ATP (`DE_DC`)](#law-de-dc)
- [ATP equivalents lost per e-fold of domain looseness (`DRIVE_COEF`)](#law-drive-coef)
- [Reference domain looseness (1/e) (`L_STAR`)](#law-l-star)
- [Reference de novo selectivity (before the cell's own amount) (`LND_LEVEL`)](#law-lnd-level)
- [Maintenance error rate on the law (control-free) (`A_CONTROL_FREE`)](#law-a-control-free)
- [ATP equivalents per restore from the push (`COINS_OF_PUSH`)](#law-coins-of-push)
- [Push lost per e-fold of looseness at a sample's L (`DRIVE_SLOPE`)](#law-drive-slope)
- [Reference maintenance error at one CpG (`EPS_DOMAIN`)](#law-eps-domain)
- [Reference retention energy at one CpG (`E_DOMAIN`)](#law-e-domain)
- [Retention energy from an observed error (`E_OF_EPS`)](#law-e-of-eps)
- [Response of the unmethylated side (`KAPPA_OF`)](#law-kappa-of)
- [De novo selectivity at the reference looseness (`LND_AT_LSTAR`)](#law-lnd-at-lstar)
- [De novo selectivity at one CpG (`LND_DOMAIN`)](#law-lnd-domain)
- [The law's de novo selectivity for a sample (`LND_LAW`)](#law-lnd-law)
- [Shift of selectivity with PMD fraction (`LND_SHIFT`)](#law-lnd-shift)
- [Domain intercept from a sample's line (`LSTAR_OF_E0`)](#law-lstar-of-e0)
- [Unmethylated-side amount (`NB_BARE`)](#law-nb-bare)
- [Methylated-side amount (`N_HELD`)](#law-n-held)
- [Maintenance odds from a push (`ODDS_OF_PUSH`)](#law-odds-of-push)
- [Efficiency from observed odds (`PHI_OF_ODDS`)](#law-phi-of-odds)
- [Restore balance of the unmethylated side (`Q_BARE`)](#law-q-bare)
- [Reference de novo stray level at one CpG (`STRAY_DOMAIN`)](#law-stray-domain)
- [Steady-state maintenance error as a laboratory reads it (`EPS_LAB`)](#law-eps-lab)
- [Normal operating range (`OPERATING_HALFWIDTH`)](#law-operating-halfwidth)
- [Half-width of a reading against the same person (`WITHIN_PERSON_HALFWIDTH`)](#law-within-person-halfwidth)
- [Half-width of the mean of a sample's cells around 1 (`SHARED_OFFSET_HALFWIDTH`)](#law-shared-offset-halfwidth)

</details>


**[3. The reference: the atlas and everything the instrument reads](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#part-3)**

- [3.1 The two atlases, and what each is for](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#atlases)
- [3.2 The atlases and their tools: Atlas_IAMCell v3 (sequencing) and IAM-Atlas v2.1 (arrays)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#sec-atlas)

<details>
<summary>&#9654; Show the 38 entries in 3.2</summary>

- [Per-CpG methylation level, atlas layout (74 cell types)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01)
- [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02)
- [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03)
- [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04)
- [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)
- [Read-half noise per CpG (counting)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06)
- [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07)
- [Covariance of person differences along the genome](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08)
- [Marker informativeness per CpG (brilliance)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09)
- [Cell-type-specific markers (identifiers)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10)
- [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11)
- [Unmethylated regions and DNA methylation valleys (unmethylated runs)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12)
- [Genomic region (CpG island context)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13)
- [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14)
- [Fragment-length windows](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15)
- [Masks](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16)
- [Problematic regions set aside (ENCODE Blacklist v2)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29)
- [Plasma background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17)
- [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19)
- [Laboratory-split map](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20)
- [Simulation set (synthetic plasma)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21)
- [Packaging and deposit](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at23)
- [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24)
- [Atlas dictionary (one entry per cell type)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25)
- [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26)
- [Signal stacking with brilliance weights](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27)
- [Fragment channel: size, footprint, fuzziness](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28)
- [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-t01)
- [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01)
- [IAM-Atlas v2.1: the 95 % range of every reference value](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02)
- [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03)
- [IAM-Atlas v2.1: convergence certificate and observation count at every value](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04)
- [IAM-Atlas v2.1: the site table and its genome keys](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05)
- [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06)
- [IAM-Atlas v2.1: sex-chromosome sites](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07)
- [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08)
- [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09)
- [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10)

</details>

- [3.3 The atlas, Atlas_IAMCell v3, layer by layer and file by file](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#sec-atlasfiles)
- [3.4 The references the instrument reads](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#sec-lib)
- [3.5 References outside the repository](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#sec-external)

**[4. Processing a sample, in run order](handbook/HB_4_1_what_iamcell_accepts.md#part-4)**

- [4.1 What IAMCell accepts](handbook/HB_4_1_what_iamcell_accepts.md#sec-accepts)
- [4.2 Sample quality: measuring the run's own errors first](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#sec-meters)

<details>
<summary>&#9654; Show the 25 entries in 4.2</summary>

- [Sample intake checks (file, genome build, conversion, coverage, duplicates)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01)
- [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02)
- [Per-chromosome CpG coverage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03)
- [Read depth (calls per CpG, per unit)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04)
- [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04)
- [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05)
- [Sequencing T>C error rate](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06)
- [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07)
- [Pile-up mask](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07)
- [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08)
- [Variant guard (common-variant CpG mask)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09)
- [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10)
- [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11)
- [Genome build and sex chromosomes](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11)
- [Counting band](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12)
- [Reference integrity and provenance](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13)
- [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15)
- [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17)
- [Library purity rule for coefficients](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k18)
- [Calibrated uncertainty of each share](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20)
- [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21)
- [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22)
- [Array probe and sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23)
- [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24)
- [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25)

</details>

- [4.3 Identification: the Deconvolver and its tools](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#sec-deconvolver)

<details>
<summary>&#9654; Show the 46 entries in 4.3</summary>

- [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01)
- [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47)
- [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04)
- [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)
- [Array composition (constrained internal linear combination)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33)
- [The array's own calibration line (offset and gain before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45)
- [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02)
- [Small-share credible interval](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03)
- [Lineage-level fraction (cell types the reference cannot separate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04)
- [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05)
- [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06)
- [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07)
- [Sample identity / purity check (declared cell type vs measured)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09)
- [Joint unknown component (reference-free extra column in cfDNA deconvolution)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10)
- [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12)
- [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13)
- [Sibling-pair markers](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14)
- [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15)
- [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16)
- [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17)
- [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18)
- [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19)
- [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20)
- [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21)
- [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22)
- [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23)
- [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24)
- [Fragmentomics versus methylation discordance per cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25)
- [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26)
- [Dominant cell type and its share](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27)
- [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28)
- [Each cell against the person's own other cells (organ-specific departure)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29)
- [Shared offset of all cells of one sample (sample-level check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30)
- [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31)
- [Candidate confirmation by its own evidence (reliability by injection, second method)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32)
- [Marker confidence map (where the named cells cannot explain the sample)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33)
- [Candidate witnesses (independent evidence for each called cell before its scores are reported)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34)
- [Marker halves: the call on two disjoint halves of the identifying CpGs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35)
- [The Information Sphere's with-and-without test for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36)
- [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37)
- [Evidence families: the confirmation rule for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38)
- [Is each called cell needed? Its share at its own unmethylated runs](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44)
- [Identification side by side: every tool's finding for each candidate cell](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39)
- [Every flagged place side by side, named with its genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40)
- [The nucleosome footprint as a witness of a called cell's presence](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42)
- [Fragment places: footprint blocks and size bins, named with their genes](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43)

</details>

- [4.4 Readings on IAM's Law: maintenance, de novo writing and entropy](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#sec-law_readings)

<details>
<summary>&#9654; Show the 31 entries in 4.4</summary>

- [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01)
- [Stray writing rate at unmethylated CpGs (1/(1+D))](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01)
- [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01)
- [Maintenance error rate (raw), interior lone losses on held reads](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02)
- [Writer selectivity (odds against writing an unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02)
- [Methylation entropy ratio by genomic compartment](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02)
- [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)
- [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03)
- [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04)
- [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04)
- [Sensitivity: entropy shift per 1 % methylation loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04)
- [Thermodynamic efficiency of the methylation hold (phi)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05)
- [Active demethylation share (TET share of losses, e)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05)
- [Island and PMD regions (entropy, level change)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05)
- [ATP cost per restore (ATP equivalents paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)
- [Stray-traffic power (t)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06)
- [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)
- [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07)
- [Hold alarm (steady-state maintenance error vs reference, in sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08)
- [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08)
- [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09)
- [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10)
- [Co-methylation loss between neighboring CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11)
- [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12)
- [Error in firm vs loose (intermediate) tiles](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13)
- [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14)
- [U/X/M read fractions](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15)
- [Mitotic clock (epiTOC2) gain and loss](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16)
- [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17)
- [Whole-sample maintenance error in a mixture](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18)
- [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20)

</details>

- [4.5 The Information Sphere](handbook/HB_4_5_the_information_sphere.md#sec-sphere)

<details>
<summary>&#9654; Show the 15 entries in 4.5</summary>

- [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01)
- [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02)
- [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03)
- [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04)
- [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05)
- [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f06)
- [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07)
- [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08)
- [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12)
- [Methylation entropy (Shannon entropy)](handbook/HB_4_5_the_information_sphere.md#row-t16)
- [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](handbook/HB_4_5_the_information_sphere.md#row-v01)
- [Suddenness by region (where restores come in bursts rather than steadily)](handbook/HB_4_5_the_information_sphere.md#row-v02)
- [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](handbook/HB_4_5_the_information_sphere.md#row-v03)
- [ATP free energy by cell type (ATP free energy per type)](handbook/HB_4_5_the_information_sphere.md#row-v04)
- [Methyl-donor pressure (SAM/SAH) by tissue](handbook/HB_4_5_the_information_sphere.md#row-v05)

</details>

- [4.6 The Globe and the Locator: where along the genome](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#sec-globe)

<details>
<summary>&#9654; Show the 25 entries in 4.6</summary>

- [Spatial clustering of departures (entropy side, whole genome, own cell)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01)
- [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02)
- [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03)
- [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04)
- [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05)
- [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07)
- [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08)
- [Array-blind regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09)
- [Per-CpG detection limit at sequencing depth](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10)
- [Region families (copy timing, clock, islands, domains runs)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12)
- [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13)
- [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14)
- [Morphology of methylation-departure regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15)
- [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16)
- [Equal-area genome map (HEALPix pixelization)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02)
- [Null tests (shuffled and sign-flipped)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04)
- [Scale of departures along the genome (angular power spectrum, MASTER)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05)
- [Shape of departing regions (Minkowski functionals)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06)
- [Mean and large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11)
- [False discovery rate (Benjamini-Hochberg)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20)
- [Mitotic clock CpGs (epiTOC2)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21)
- [Replication timing (Repli-seq)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22)
- [Block-shuffle null](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32)
- [Index of dispersion](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34)
- [Within-person comparison of two samples (difference imaging)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35)

</details>

- [4.7 The array route (450K and EPIC)](handbook/HB_4_7_the_array_route_450k_and_epic.md#sec-arrays)

<details>
<summary>&#9654; Show the 12 entries in 4.7</summary>

- [Array intake QC (control probes, detection p, bead counts, call rate, sex)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01)
- [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02)
- [Array noise index and gate](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03)
- [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05)
- [Normalized methylation entropy at identity CpGs (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06)
- [Spatial clustering of departures (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07)
- [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09)
- [Fisher-Rao distance from the expected reference state (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10)
- [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11)
- [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)
- [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r13)
- [Foreign DNA template fit, arrays](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03)

</details>


**[5. Validation](handbook/HB_5_validation.md#part-5)**

- [5.1 Statistics, validation and the measurement standard](handbook/HB_5_validation.md#sec-statistics)

<details>
<summary>&#9654; Show the 12 entries in 5.1</summary>

- [Within-person change between two samples](handbook/HB_5_validation.md#row-i01)
- [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02)
- [Blind analysis and pre-registration](handbook/HB_5_validation.md#row-t08)
- [End-to-end simulation (inject and recover)](handbook/HB_5_validation.md#row-t09)
- [Cross-calibration of two methods (Bland-Altman)](handbook/HB_5_validation.md#row-t10)
- [Measurement uncertainty (GUM)](handbook/HB_5_validation.md#row-t17)
- [Jackknife errors](handbook/HB_5_validation.md#row-t18)
- [Per-unit readings (per-unit system)](handbook/HB_5_validation.md#row-t23)
- [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](handbook/HB_5_validation.md#row-h10)
- [Report safeguards: claim scan, scope, red flags](handbook/HB_5_validation.md#row-s02)
- [The sample's results report: every result in its place, with its gauge and operating range](handbook/HB_5_validation.md#row-s03)
- [Depth readability: each reading against its measured depth floor](handbook/HB_5_validation.md#row-s04)

</details>

- [5.2 Testing a reading against the law: synthetic samples and the arithmetic on paper](handbook/HB_5_validation.md#testing_on_the_law)
- [5.3 What sets each cell type's own level: every input tested](handbook/HB_5_validation.md#tested)

**[6. Everything IAMCell reports](handbook/HB_6_everything_iamcell_reports.md#part-6)**

- [6.1 The gauge: how every reading on IAM's Law is placed](handbook/HB_6_everything_iamcell_reports.md#gauge)
- [6.2 How the reference point 1 is set, step by step](handbook/HB_6_everything_iamcell_reports.md#refpoint)
- [6.3 The operating range: how the middle band is set](handbook/HB_6_everything_iamcell_reports.md#band)
- [6.4 Everything IAMCell reports](handbook/HB_6_everything_iamcell_reports.md#results)

<details>
<summary>&#9654; Show the 413 entries in 6.4</summary>

- [**Identification: which cells are present**](handbook/HB_6_everything_iamcell_reports.md#res-kind-identification)
- [Birthmark stack on array probes](handbook/HB_6_everything_iamcell_reports.md#res-array-identifier-stack)
- [Is each called cell needed? (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-array-needed)
- [Sphere with-and-without witness (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-array-sphere)
  - [Sphere witness per cell (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-array-sphere-cells)
- [Confirmation across evidence families](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses)
  - [Each called cell's witnesses and verdict](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells)
  - [Nucleosome footprint witness (each called cell)](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-footprint)
  - [Laboratory split witness](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split)
  - [Is each called cell needed? (sequencing)](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-needed)
  - [Cells not confirmed](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed)
  - [Reliability by injection](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection)
  - [Restore-balance witness](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance)
  - [Sibling-marker witness](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-siblings)
  - [Sphere with-and-without witness](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere)
  - [Valley witness](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys)
- [Cell-type composition (the Deconvolver's shares)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares)
  - [Fit with every atlas cell](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-all-cell-fit)
  - [Array identification record](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification)
  - [Plasma background share](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-background)
  - [Each cell's share](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells)
  - [Cells called present](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells-called)
  - [Confidence map](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confidence-map)
  - [Confirmation of each called cell](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation)
  - [Banana interval of each small share](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana)
  - [Marker halves](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-halves)
  - [Lineages in the confirmation](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-lineages)
  - [Cells rejected by their own evidence](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-rejected)
  - [Reliability by injection](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-reliability-by-injection)
  - [Second method](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-second-method)
  - [Each called cell's own stacked evidence (z)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z)
  - [Signed-off array solver's shares](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-main-solver-beside)
  - [Cells the needed test would have removed](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-needed-check)
  - [Reading name](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-reading)
  - [Refit without cells not needed](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-refit)
  - [Unknown-cell share](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-unknown-cell)
- [Composition on arrays (the array Deconvolver)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6)
  - [Fit with every atlas cell (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-all-cell-fit)
  - [Array identification record](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-array-identification)
  - [Six blood cells' shares (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells)
  - [Cells called present (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells-called)
  - [Confidence map (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confidence-map)
  - [Confirmation (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confirmation)
  - [Signed-off solver's shares (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-main-solver-beside)
  - [Unknown-cell share (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-unknown-cell)
  - [Cells withheld (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-withheld)
- [The comparison call on the sequencing atlas v3](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-v3)
- [Cells found, each read on its own reference](handbook/HB_6_everything_iamcell_reports.md#res-cells-found)
  - [Cells found and their instruments](handbook/HB_6_everything_iamcell_reports.md#res-cells-found-cells)
- [The Deconvolver's tools](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools)
  - [Per-cell tool readings](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-cells)
  - [Goodness of fit](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-goodness-of-fit)
  - [Calibration line inside the Deconvolver (offset a, gain b)](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-instrument)
  - [Laboratory correction in the tools](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction)
  - [Shares on the law's channels](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-law-channel)
  - [Lineage shares](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-lineages)
  - [Copy overdispersion phi](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion)
  - [Cells present by the tools](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-present)
  - [Read origin summary](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin)
  - [Unknown cell (tools)](handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-unknown-cell)
- [Direction of departure toward another cell type](handbook/HB_6_everything_iamcell_reports.md#res-direction)
- [Stand-in null (in-sample)](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-standin-null)
- [Foreign DNA template fit (extras)](handbook/HB_6_everything_iamcell_reports.md#res-foreign)
  - [Foreign DNA called](handbook/HB_6_everything_iamcell_reports.md#res-foreign-called)
  - [Foreign DNA share](handbook/HB_6_everything_iamcell_reports.md#res-foreign-f)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-foreign-se)
- [Identification side by side](handbook/HB_6_everything_iamcell_reports.md#res-identification-compare)
  - [Identification side by side](handbook/HB_6_everything_iamcell_reports.md#res-identification-compare-cells)
- [Identification preparation (Planck's order, stages 1-3)](handbook/HB_6_everything_iamcell_reports.md#res-identification-prep)
- [Label check](handbook/HB_6_everything_iamcell_reports.md#res-label-check)
  - [Label agrees with the cells found](handbook/HB_6_everything_iamcell_reports.md#res-label-check-agrees)
  - [Cell named in the label](handbook/HB_6_everything_iamcell_reports.md#res-label-check-claimed-cell)
  - [Cells found against the label](handbook/HB_6_everything_iamcell_reports.md#res-label-check-found)
- [Mixture check](handbook/HB_6_everything_iamcell_reports.md#res-mixture-check)
  - [Lineage groups](handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-groups)
  - [Mixture called](handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-mixed)
  - [Mixture refusal](handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-refusal)
- [Array composition by matched combination (extras)](handbook/HB_6_everything_iamcell_reports.md#res-nilc)
- [Trace blood-cell candidates](handbook/HB_6_everything_iamcell_reports.md#res-trace)
- [**Readings on IAM's Law**](handbook/HB_6_everything_iamcell_reports.md#res-kind-reading)
- [Clustering of departures on the array map](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering)
  - [Clustering ratio](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c)
  - [Clustering ratio, wide runs](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c-wide)
  - [Clustering limit](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit)
  - [Clustering limit, wide runs](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit-wide)
  - [Neighbor correlation](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-neighbor-corr)
  - [Pixels read](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-pixels)
  - [Run length](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run)
  - [Wide run length](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run-wide)
  - [Within the limit](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within)
  - [Within the wide limit](handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within-wide)
- [Derived physics in the array readings](handbook/HB_6_everything_iamcell_reports.md#res-array-derived)
- [Distance from the expected state (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-array-distance)
  - [Angle to the expected state](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-angle)
  - [Angle, methylated side](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-held-side)
  - [Reference angle](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-reference-angle)
  - [Site groups past their limit](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-site-groups)
  - [Angle, unmethylated side](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-unmethylated-side)
  - [Angle over its reference, whole sample](handbook/HB_6_everything_iamcell_reports.md#res-array-distance-whole)
- [Entropy on the array](handbook/HB_6_everything_iamcell_reports.md#res-array-entropy)
  - [mean H expected bits](handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-expected-bits)
  - [mean H sample bits](handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-sample-bits)
  - [Entropy ratio on the array](handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio)
  - [Entropy ratio's error](handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio-se)
- [Angle to the law's predicted state (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-array-law-projection)
- [Methylation entropy against the atlas (extras)](handbook/HB_6_everything_iamcell_reports.md#res-atlas-e)
- [IAM's Law on the unmethylated side](handbook/HB_6_everything_iamcell_reports.md#res-bare-side)
  - [De novo selectivity D](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-d)
  - [Loose share used](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-l)
  - [Unmethylated-side bins](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-bins)
  - [Unmethylated-side line](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-line)
  - [Depth dilution of the counted looseness](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-dilution)
  - [The law's drive](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-law)
  - [Drive slope](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-slope)
  - [Eraser's share](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-eraser-share)
  - [Held-side amount on the law](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-amount-on-law)
  - [Held-side bins](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-bins)
  - [Response of the unmethylated side](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-kappa)
  - [ln D](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd)
  - [lnD counting se](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-counting-se)
  - [lnD less nb](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb)
  - [lnD less nb law](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb-law)
  - [Unmethylated-side amount n_b](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-b)
  - [Held-side amount n_h](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-h)
  - [De novo reading (unmethylated side)](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-score)
  - [Stray power t](handbook/HB_6_everything_iamcell_reports.md#res-bare-side-t)
- [Each cell confirmed](handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells-confirmed)
- [Each cell scored on IAM's Law](handbook/HB_6_everything_iamcell_reports.md#res-each-cell)
  - [Per-cell scores](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells)
  - [Each cell's stray writing rate](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-bare)
  - [Each cell's maintenance error rate](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-held)
  - [Each cell's law fingerprint](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-law-fingerprint)
  - [Island excess per cell](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-island-excess)
  - [Cells not detected for scoring](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-not-detected)
  - [Cells separated on the law](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-separated)
  - [Each cell against the person's other cells](handbook/HB_6_everything_iamcell_reports.md#res-each-cell-within-person)
- [The readings gathered for the report](handbook/HB_6_everything_iamcell_reports.md#res-iamrcell)
  - [Readings by family](handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-families)
  - [Readings gathered](handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gathered)
  - [The gauge's marks for this run](handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gauge)
  - [Readings not gathered](handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-not-gathered)
- [The Information Sphere](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere)
  - [Sphere on the unmethylated side](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-bare-side)
  - [Chromosomes read](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes)
  - [Maintenance error rate on the law (control-free)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-control-free)
  - [Readings by tissue family](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-jobs)
  - [The law's values used](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law)
  - [E_hold](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold)
  - [M, one ATP in kT](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-m)
  - [The law's steady-state maintenance error](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-eps-law)
  - [The floor](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-floor)
  - [Per-unit layers](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers)
  - [Alarm over the counting floor (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-alarm-law)
  - [Angle to the atlas (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-atlas)
  - [Angle to the law (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law)
  - [Angle between law and atlas (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law-atlas)
  - [ATP equivalents per restore (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-coins-per-restore)
  - [State fidelity to the law (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-fidelity-law)
  - [Held-versus-lost balance (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance)
  - [The law's balance (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance-law)
  - [Hold against the law (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law)
  - [Hold against the law before the term (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law-raw)
  - [Kicks held (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-kicks-held)
  - [Efficiency phi (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-phi)
  - [Power factor (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-power-factor)
  - [Retention energy per pixel](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-retention-energy)
  - [Whole-sample Sphere readings](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole)
  - [Alarm over the counting floor](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law)
  - [Angle to the atlas (rms)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms)
  - [Angle between law and atlas (rms)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-atlas-rms)
  - [Angle to the law (rms)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-rms)
  - [ATP equivalents per restore](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-coins-per-restore)
  - [State fidelity to the law](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-fidelity-law)
  - [Counting floor angle (rms)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-floor-rms)
  - [Read halves agreement](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves)
  - [Steady-state maintenance error (Sphere)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-err)
  - [Held losses counted](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-counted)
  - [Held losses expected by the law](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-expected)
  - [Restore balance (held against lost)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance)
  - [The law's restore balance](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-law)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-se)
  - [Hold against the law, whole sample](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law)
  - [Hold against the law, all molecules](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-all-molecules)
  - [Hold against the law before the term](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-raw)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-se)
  - [Retention energy (kicks held), kT](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-kicks-held)
  - [Efficiency phi](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-phi)
  - [Power factor](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-power-factor)
- [Maintenance error rate (whole sample)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance)
  - [Molecule counts behind the maintenance reading](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count)
  - [Non-conversion rate (CpH)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail)
  - [Non-conversion on the lambda spike-in](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail-lambda)
  - [Coupling of neighboring losses](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling)
  - [Coupled share of losses](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-err-share)
  - [Coupled pair share](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-pair-share)
  - [Molecule-end damage](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-end-damage)
  - [Gains at unmethylated sites (measured)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-gain-err)
  - [Steady-state maintenance error by CpG distance](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-distance)
  - [Steady-state maintenance error by molecule length](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-length)
  - [Steady-state maintenance error per call](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-e-call)
  - [Steady-state maintenance error per site (measured)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err)
  - [Steady-state maintenance error by tile call](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-by-tile-call)
  - [Steady-state maintenance error, firm tiles](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-firm-tiles)
  - [Steady-state maintenance error, length bias removed](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-length)
  - [Steady-state maintenance error, loose tiles](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-loose-tiles)
  - [Loose share L (counted)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loose-share)
  - [Loss overdispersion across molecules](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-dispersion)
  - [Excess of runs of 2](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-2)
  - [Excess of runs of 3 or more](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-3)
  - [Loss-run ratio](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-ratio)
  - [Loss runs counted](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-runs)
  - [The run's false-call meter](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-meter)
  - [Sequencer T>C miscall rate](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tc-err)
  - [Held slope n_h (tiles)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-line-n)
  - [Tile held-error 10th percentile](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-p10)
  - [Steady-state maintenance error](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-err)
  - [Steady-state maintenance errors counted](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted)
  - [The law's expected steady-state maintenance error](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error)
  - [Maintenance error rate on IAM's Law](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate-se)
  - [Measured steady-state maintenance error](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error)
  - [Mixture check for maintenance](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-mixture)
  - [Operating range half-width](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln)
  - [Operating range](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-range)
  - [Per cell](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-per-cell)
  - [Error on the log scale](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-se-ln)
  - [Single-layout reading](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading)
  - [Sites behind the maintenance reading](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites)
  - [Mitotic clock sites (epiTOC2): gains and losses](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-epitoc2)
  - [Islands steady-state maintenance error and gain (islands meter)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-islands)
  - [Copy timing: early against late replicating](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing)
  - [Copy timing by tissue family](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing-by-family)
- [Whole-sample maintenance in a mixture](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture)
  - [Whole-sample maintenance in a mixture](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-beside)
  - [Each cell's part](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-each-cell)
  - [Steady-state maintenance error (mixture)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-held-error)
  - [The law's steady-state maintenance error (mixture)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-law-held-error)
  - [Maintenance error rate (mixture)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate-se)
  - [Operating range half-width (mixture)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-halfwidth-ln)
  - [Operating range (mixture)](handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-range)
- [Methylation entropy against the atlas (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas)
  - [Methylation entropy against the atlas](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-a)
  - [H ref atlas](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-h-ref-atlas)
  - [Levels at identity sites](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-levels-at-identity)
  - [Methylation entropy self-tare](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-selftare)
  - [Sensitivity per 1 % loss](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-shift-per-1pct-loss)
  - [Methylation entropy values](handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-values)
- [Methylation entropy on the law](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy)
  - [Entropy readings beside](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside)
  - [Entropy by compartment](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-by-compartment)
  - [Entropy per cell](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-each-cell)
  - [Entropy at identity CpGs](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity)
  - [Headroom to the full surface](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-headroom)
  - [Level change at identity CpGs](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-level-change)
  - [Entropy ratio on the law](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio)
  - [Ratio at the floor](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-floor)
  - [Ratio at the full surface (the ceiling)](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-full-surface)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-se)
  - [Shift per 1 % loss](handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-sensitivity-per-1pct-loss)
- [Stray writing at never-marked islands](handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands)
  - [Stray writing at never-marked islands](handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-all)
  - [Islands meter beside](handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside)
  - [Never-marked islands off the array](handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-off-array)
- [Second per-cell score (extras)](handbook/HB_6_everything_iamcell_reports.md#res-percell-b)
- [Inputs to the Information Sphere](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs)
  - [ATP free energy by cell type](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-coin-by-type)
  - [Copy-timing lag](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-copy-lag)
  - [Methyl-donor pressure](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-donor-pressure)
  - [Dyad triple](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-dyad-triple)
  - [Loose share L](handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-loose-share)
- [**Location: where on the genome**](handbook/HB_6_everything_iamcell_reports.md#res-kind-location)
- [Array Globe: where on the genome the sample departs](handbook/HB_6_everything_iamcell_reports.md#res-array-globe)
  - [Array blocks called](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks)
  - [Array blocks changed](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed)
  - [Array blocks changed, by direction](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed-by)
  - [Clustering on the array map](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-clustering)
  - [Maintained methylated sites read](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-held-sites)
  - [Shape of departing regions on the array map](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-morphology)
  - [Per-site departure](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-site-z)
  - [Angular spectrum of the array map](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-spectrum)
  - [Tilt of the array map](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-tilt)
  - [Unmethylated sites read](handbook/HB_6_everything_iamcell_reports.md#res-array-globe-unmethylated-sites)
- [Fragment-size places](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1-places)
- [Footprint places](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2-places)
- [The Globe: where on the genome the sample departs from the law](handbook/HB_6_everything_iamcell_reports.md#res-globe)
  - [Blocks read](handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks)
  - [Blocks changed](handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed)
  - [Blocks changed, by direction](handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-by)
  - [Blocks changed on X and Y](handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-on-xy)
  - [Blocks changed per cell](handbook/HB_6_everything_iamcell_reports.md#res-globe-cell-blocks-changed)
  - [Clustering of departures](handbook/HB_6_everything_iamcell_reports.md#res-globe-clustering)
  - [Entropy of the Globe against the law](handbook/HB_6_everything_iamcell_reports.md#res-globe-entropy)
  - [Epimutation load](handbook/HB_6_everything_iamcell_reports.md#res-globe-epimutation-load)
  - [Shape of departing regions](handbook/HB_6_everything_iamcell_reports.md#res-globe-morphology)
  - [Overdispersion between pixels](handbook/HB_6_everything_iamcell_reports.md#res-globe-overdispersion-between-pixels)
  - [Places called, with genes](handbook/HB_6_everything_iamcell_reports.md#res-globe-places)
  - [Angular spectrum of the Globe](handbook/HB_6_everything_iamcell_reports.md#res-globe-spectrum)
  - [Maintenance by region](handbook/HB_6_everything_iamcell_reports.md#res-globe-territories)
  - [Each region's angle over its floor](handbook/HB_6_everything_iamcell_reports.md#res-globe-territories-territories)
  - [Regions changed](handbook/HB_6_everything_iamcell_reports.md#res-globe-territories-territories-changed)
  - [Tilt of the map (monopole and dipole)](handbook/HB_6_everything_iamcell_reports.md#res-globe-tilt)
- [Sky in the mixture](handbook/HB_6_everything_iamcell_reports.md#res-sky)
- [The Locator: places that depart, at full resolution](handbook/HB_6_everything_iamcell_reports.md#res-where)
  - [Places gaining marks](handbook/HB_6_everything_iamcell_reports.md#res-where-gain)
  - [Places losing marks](handbook/HB_6_everything_iamcell_reports.md#res-where-loss)
  - [Pixels tested](handbook/HB_6_everything_iamcell_reports.md#res-where-pixels)
  - [Variant check of each place](handbook/HB_6_everything_iamcell_reports.md#res-where-variant-check)
- [Every flagged place, side by side](handbook/HB_6_everything_iamcell_reports.md#res-where-compare)
  - [Every flagged place, side by side](handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places)
  - [Places flagged by two or more readings](handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places-flagged-by-two-or-more)
  - [Readings without places](handbook/HB_6_everything_iamcell_reports.md#res-where-compare-unplaced)
- [Places judged per reader](handbook/HB_6_everything_iamcell_reports.md#res-where-judged)
  - [Places judged per cell](handbook/HB_6_everything_iamcell_reports.md#res-where-judged-cell)
  - [Places judged changed](handbook/HB_6_everything_iamcell_reports.md#res-where-judged-changed)
- [Departures by region family](handbook/HB_6_everything_iamcell_reports.md#res-where-regions)
  - [Region families](handbook/HB_6_everything_iamcell_reports.md#res-where-regions-families)
- [Shape of losses on single molecules](handbook/HB_6_everything_iamcell_reports.md#res-where-shape)
  - [Expected under the law](handbook/HB_6_everything_iamcell_reports.md#res-where-shape-expected)
  - [Molecules read](handbook/HB_6_everything_iamcell_reports.md#res-where-shape-molecules)
  - [Sites read](handbook/HB_6_everything_iamcell_reports.md#res-where-shape-sites)
  - [Whole-sample shape reading](handbook/HB_6_everything_iamcell_reports.md#res-where-shape-whole)
  - [By window size](handbook/HB_6_everything_iamcell_reports.md#res-where-shape-windows)
- [**Fragments**](handbook/HB_6_everything_iamcell_reports.md#res-kind-fragments)
- [The fragment channel](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel)
  - [Fragment size profile (short/long)](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1)
  - [Nucleosome footprint](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2)
  - [Nucleosome positioning sharpness](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f3)
  - [Fragments versus methylation](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f4)
  - [Anomalous molecules, scored first](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-anomalous)
  - [Read-level cell of origin](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-assignment)
  - [All-bare-site background](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-background)
  - [Sporadic versus coordinated writing](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-blocks)
  - [Loss runs on molecules](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-loss-runs)
  - [Sibling-pair molecule classes](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-siblings)
  - [U/X/M molecule fractions on the law](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-uxm)
  - [Fragment-length windows](handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-windows)
- [**The run's own meters, intake and calibration**](handbook/HB_6_everything_iamcell_reports.md#res-kind-the)
- [Array's own fixed-probe line](handbook/HB_6_everything_iamcell_reports.md#res-array-needed-line)
- [CpGs this array can report](handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-n-cpgs)
- [Probes placed on a CpG](handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-keyed)
- [Probes with a value](handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-with-value)
- [Atlas cell named for the sample](handbook/HB_6_everything_iamcell_reports.md#res-atlas-cell)
- [Atlas layers applied to this sample](handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers)
  - [Unmethylated runs of the present cells](handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs)
  - [Loose and highly methylated domains](handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains)
  - [Library purity rule](handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule)
- [Brightness (level-scale interval)](handbook/HB_6_everything_iamcell_reports.md#res-brightness)
- [Array's own calibration line](handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification-calibration-line)
- [EPIC v2 through SeSAMe](handbook/HB_6_everything_iamcell_reports.md#res-epic-v2)
- [Hard failures at intake](handbook/HB_6_everything_iamcell_reports.md#res-hard-failures)
- [Calibration line and certificate](handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-line)
- [Masks before the call](handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-mask)
- [Read-half noise and its null test](handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-noise)
- [Intake (arrays)](handbook/HB_6_everything_iamcell_reports.md#res-intake)
  - [Array platform](handbook/HB_6_everything_iamcell_reports.md#res-intake-array-type)
  - [Bead-count check](handbook/HB_6_everything_iamcell_reports.md#res-intake-bead-qc)
  - [Call rate](handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate)
  - [Call-rate status](handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate-status)
  - [Control-probe check](handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc)
  - [Control-probe measurements](handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc-metrics)
  - [Detection-p check](handbook/HB_6_everything_iamcell_reports.md#res-intake-detection-qc)
  - [EPIC identity-site coverage](handbook/HB_6_everything_iamcell_reports.md#res-intake-epic-identity-site-coverage)
  - [450K coverage gate](handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-coverage-gate)
  - [450K reference coverage](handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-reference-coverage)
  - [File integrity](handbook/HB_6_everything_iamcell_reports.md#res-intake-integrity-status)
  - [Probes with 3 or more beads](handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-bead-count-ge-3)
  - [Probes detected](handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-detected-p-le-01)
  - [Sex predicted from the array](handbook/HB_6_everything_iamcell_reports.md#res-intake-predicted-sex)
  - [Sex check](handbook/HB_6_everything_iamcell_reports.md#res-intake-sex-check)
  - [Borderline checks](handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-borderline)
  - [Stopping checks](handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-hard-fail)
  - [Intake verdict](handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-verdict)
  - [Stage 1 record](handbook/HB_6_everything_iamcell_reports.md#res-intake-stage1-qc)
- [Laboratory false-call correction](handbook/HB_6_everything_iamcell_reports.md#res-lab-correction)
  - [Atlas laboratory's floor](handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-atlas)
  - [This sample's floor](handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample)
  - [Its standard error](handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample-se)
  - [Shift applied](handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-shift)
- [Depth (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-depth)
- [Read halves (per unit)](handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-halves)
- [The reference used](handbook/HB_6_everything_iamcell_reports.md#res-reference)
  - [Sequencing atlas used](handbook/HB_6_everything_iamcell_reports.md#res-reference-atlas-v3)
  - [Calibration terms used](handbook/HB_6_everything_iamcell_reports.md#res-reference-calibrated-terms)
  - [Reference files checked](handbook/HB_6_everything_iamcell_reports.md#res-reference-files-checked)
  - [Atlas columns on the law](handbook/HB_6_everything_iamcell_reports.md#res-reference-law-calibration)
  - [References refused](handbook/HB_6_everything_iamcell_reports.md#res-reference-refused)
- [Report safeguards](handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards)
  - [Claim scan](handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-claim-scan)
  - [Red flags](handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-red-flags)
- [Genetic sex from the molecules](handbook/HB_6_everything_iamcell_reports.md#res-sample-sex)
  - [Agreement with the record](handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-agreement)
  - [Sex read](handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-read)
- [Self-tare II (alias)](handbook/HB_6_everything_iamcell_reports.md#res-selftare-ii)
- [Intake (sequencing)](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake)
  - [File checks failed](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake-file-checks-failed)
- [Depth and coverage of the run](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values)
  - [Atlas CpGs](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-atlas-sites)
  - [Median calls per CpG](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-median)
  - [10th percentile of calls per CpG](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-p10)
  - [Genome coverage](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-genome-coverage)
  - [CpGs with a call](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-any-call)
  - [CpGs with a value](handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-value)
- [CpGs set aside before any reading](handbook/HB_6_everything_iamcell_reports.md#res-set-aside)
  - [Set-aside mask](handbook/HB_6_everything_iamcell_reports.md#res-set-aside--aside)
  - [Set aside, by reason](handbook/HB_6_everything_iamcell_reports.md#res-set-aside-by-bit)
  - [Calls set aside](handbook/HB_6_everything_iamcell_reports.md#res-set-aside-calls-total)
  - [CpGs left out](handbook/HB_6_everything_iamcell_reports.md#res-set-aside-cpgs-left-out)
  - [Reasons applied](handbook/HB_6_everything_iamcell_reports.md#res-set-aside-set-aside-from-readings)
- [Probes detected (Stage 1)](handbook/HB_6_everything_iamcell_reports.md#res-stage1-detection)
- [Probes carried forward](handbook/HB_6_everything_iamcell_reports.md#res-stage1-n-cpgs)
- [**The run record**](handbook/HB_6_everything_iamcell_reports.md#res-kind-run)
- [What every run records about itself](handbook/HB_6_everything_iamcell_reports.md#res-run-record)

</details>


**[7. Running IAMCell](handbook/HB_7_running_iamcell.md#part-7)**

- [7.1 Running IAMCell](handbook/HB_7_running_iamcell.md#sec-running)

**[A. Annexes](handbook/HB_A_annexes.md#part-a)**

- [A.1 Every input, option and route in detail](handbook/HB_A_annexes.md#sec-inputs-detail)
- [A.2 Stages of identification and measurement, beside Planck and the CMB](handbook/HB_A_annexes.md#stages)
- [A.3 New to the field](handbook/HB_A_annexes.md#new)
- [A.4 Methods carried over from cosmic-microwave-background analysis](handbook/HB_A_annexes.md#cmbtools)
- [A.5 The four releases](handbook/HB_A_annexes.md#releases)
- [A.6 Prior art: what the field has, and what this adds](handbook/HB_A_annexes.md#sec-prior)
- [A.7 The power-grid primer](handbook/HB_A_annexes.md#primer)

**[I. Index](handbook/HB_I_index.md#part-i)**

- [I.1 The instruments and tools](handbook/HB_I_index.md#index-instruments)
- [I.2 The pieces of IAM's Law](handbook/HB_I_index.md#index-law)
- [I.3 The results](handbook/HB_I_index.md#index-results)


<a id="part-1"></a>
# 1. Introduction

<a id="masthead"></a>

## 1.1 IAMCell: Physics of Informational Fidelity and Metrology of the Methylome

*IAMPerformance Inter-Domain Research Institute*

*IAM's Law: Informational Actualization and the Mach of the Methylome*

IAMCell measures DNA methylation as what it physically is: not a static mark, but a record whose fidelity is held against constant loss and paid for as it is kept, in ATP at the cell's own temperature, the way a powered circuit holds its state. Its error and its cost are set by thermodynamics, not described by statistics after the fact.

It offers the field a physically derived reference scale for DNA methylation: an energy scale in units of k_BT whose fixed points (a lower bound, a reference point and an upper bound) are computed from the free energy of ATP hydrolysis and the cell's temperature, not set from control samples. Its values are traceable to the SI's defining constants and are stated with their uncertainty, and each laboratory enters only through one measured calibration term. The scale follows from a candidate physical law, the foundation of the Informational Actualization Model; its application is a physical metrology of the methylome. Most methylation research asks what changed and where. IAMCell also asks how well the record is being kept, and why it sits where it does.


[Back to contents](#contents)

<a id="guide"></a>

## 1.2 How this Handbook and the repository are laid out

**The Handbook**, in the order of Planck's Explanatory Supplement:
1. **Introduction** (this part): what IAMCell is, what its equations let you do, how one sample is read, what each quantity says about the cell, and a translation between IAMCell's words and the field's.
2. **[IAM's Law](#law)**: every piece of the law the chain uses, its equation, its derivation in brief and its tag (derived, measured by role, measured in the sample).
3. **[The reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#sec-atlas)**: the two atlases, layer by layer and file by file, and every reference file the chain reads, with what it holds and which instrument reads it.
4. **[Processing a sample, in run order](handbook/HB_4_1_what_iamcell_accepts.md#sec-accepts)**: what IAMCell accepts, then each instrument in the order it runs: the run's own meters, identification (the Deconvolver and its tools), the readings on IAM's Law, the Information Sphere, the Globe and the Locator, and the array route.
5. **[Validation](handbook/HB_5_validation.md#sec-statistics)**: the statistics, the measurement standard and the tests every instrument passed.
6. **[Everything IAMCell reports](handbook/HB_6_everything_iamcell_reports.md#gauge)**: the gauge and the operating range, then every result the chain writes for a sample, each linked to the instrument that computes it.
7. **[Annexes](handbook/HB_A_annexes.md#stages)**: the stages beside Planck's, what is new to the field, the releases, prior art and the power-grid primer.

**The repository** carries one instrument, the chain, whole in one folder, and four releases that describe its parts. Folders 1 to 4 are guides that link into the chain; they hold no second copy of its code.
| Folder | Release | What it is | The field's word | What only IAMCell does |
|---|---|---|---|---|
| `IAMCell_Instrument/` | the chain | the whole instrument: one program, run from one button (`chain/interface/run_sample.py`), that uses all four parts below together | pipeline or workflow | one sample in; every reading on the law's scale, cell by cell, with its uncertainty |
| `1_atlases/` | IAMCell Atlases | Atlas_IAMCell v3 (sequencing) and IAM-Atlas v2.1 (arrays) | reference methylation atlas | each CpG carries the law's state and level; noise maps separate the person from the counting; birthmarks are graded by uniqueness |
| `2_reference_scale/` | IAMCell Reference Scale | the law module, its equations and their checks | none (nearest: a reference standard) | the floor, the reference point and the ceiling from ATP and temperature, with no controls |
| `3_deconvolution_suite/` | IAMCell Deconvolution Suite | the Deconvolver and its tools, one procedure for sequencing and arrays | reference-based cell-type deconvolution | identification in Planck's order: masks, a calibration line, weighting, the call with an unknown-cell column, confirmation across independent evidence, an interval on every share |
| `4_fidelity_suite/` | IAMCell Fidelity Suite | the readings: intake, the meters, every reading and the report (code in `IAMCell_Instrument/`) | methylation scoring and quality control | every reading on the law's scale, cell by cell, with its uncertainty, from one sample |


[Back to contents](#contents)

<a id="lets"></a>

## 1.3 What knowing the equations of state lets you do

*The methylome is a continuously paid record: a live, driven system, like a power grid, in which every mark is restored against loss at a price set by the cell's energy. Knowing its equations of state lets you:*

1. **Read one sample without a control group.** The reference point, floor and ceiling come from the free energy of ATP and the cell's temperature, so your answer does not move with the controls you happened to choose. The laboratory term and the operating widths are measured once on reference material, as a meter's calibration certificate, not chosen per study. *(the hold, the floor, the ceiling)*
2. **Compare laboratories, platforms and years on one scale.** A laboratory enters as one measured term, the same for every cell type, so sequencing and arrays, your laboratory and another, meet on one physical scale. *(one ATP; the laboratory term)*
3. **Score each cell type in a sample, not just the mixture.** Each cell type the instrument finds is read on the law at its own neighborhood, including cell types for which no reference cohort exists anywhere. In cell-free DNA, the cells present are identified and the whole sample is scored at ordinary depth; scoring each cell separately needs deeper sequencing than most plasma libraries carry. *(the neighborhood, the unmethylated side)*
4. **See direction, not just abnormality.** A reading is less fidelity (toward the ceiling) or more fidelity (toward the floor), with its distance from the reference point and its distance to the ceiling. *(the gauge)*
5. **Ask why the methylome sits where it does, not only where.** Why a maintained site holds 95.5 %, why islands stay clear (a stray mark about 1 call in 59), why partially methylated domains begin at 1/e: segmentation thresholds become constants. *(the hold, the unmethylated side, the neighborhood)*
6. **Put an energy on fidelity.** 3.07 k_BT holds each mark, 14.6 % of every ATP: methylation connects to metabolism (ATP state, methyl-donor supply) as a cost you can compute. *(the price of fidelity)*
7. **Follow one person over time with a narrower band than between people.** One sixth of person-to-person variance is the person's own, from the double helix; it cancels when a person is compared with themself, so a change is judged against a narrower range than a comparison between two different people (for two samples, five thirds of W² instead of two W²; still wider than one sample against the law alone, since both samples carry their own five sixths). *(the person)*
8. **Run it the way an operator runs a grid.** Operating ranges, a power factor and an angle to the law, a restore balance between 1/3 and 2/3, a load against the ceiling: a cell's record monitored against its ratings, not against its neighbors. *(the restore balance)*
9. **Put an uncertainty on every number.** Each reading carries its counting band and the person-to-person width (GUM practice), so a real change can be told from noise.
10. **Rebuild it yourself.** Every equation ships with its full derivation and a script that recomputes it; every instrument with known-answer tests you can run.



[Back to contents](#contents)

<a id="intro"></a>

## 1.4 What IAMCell is, and how one sample is read

### What it measures
IAMCell reads DNA methylation from a single sample and places each cell type in it on a fixed scale. The scale comes from IAM's Law: every irreversible write of a record pays at least k_BT ln 2 per bit on the surface that holds it, at that surface's own temperature. For a cell the surface is chromatin at body temperature and the payment is one ATP. From those two outside numbers the law gives the expected value of every CpG, so a sample is measured against physics, not against other samples.

The scale has three fixed marks:
- **the floor** on the left: the least error one ATP can buy, the most faithful record a cell's fuel allows;
- **1, the reference point**: the law's expected state for that cell type;
- **the ceiling** on the right: the full surface, every identity site at equal odds.

A reading right of 1 means less fidelity than the reference point, toward the full surface (the direction of rising entropy on the cell's surface). Tumors read there, and they keep their identity. A reading outside the operating range around 1 is an exceedance: it is re-checked and monitored, never a diagnosis.

### Why a fixed scale matters
No one reads a methylation level directly. Bisulfite chemistry, the sequencer, alignment and the counting rules all shift the numbers a little, so two laboratories reading the same blood report different levels. Without an expected value the field can only compare: a sample against controls run beside it, normalized toward them. The answer then moves when the controls change, and there is no zero and no scale.

IAM's Law supplies the expected value. Every maintained CpG has a steady-state maintenance error of 0.04454 (a level of 95.55 %) at the reference looseness, and every CpG has its own value from its neighborhood. Calibration then becomes ordinary metrology. A thermometer is calibrated at a fixed point, not by averaging other people's foreheads; in the same way, one known thing is read on the instrument, compared with its known value, and one correction is recorded.

### What happens to one sample, in order
1. **The sample is read in.** Sequencing (molecule files, aligned reads or raw reads) or methylation arrays (450K, EPIC v1, EPIC v2, or level files). What each input gives, and the path each kind of sample takes, are in [How each kind of sample is read](HOW_EACH_SAMPLE_IS_READ.md).
2. **The run's own errors are measured first** ([sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#sec-meters)). Before any biology is read, the chain measures how this particular run distorts the numbers. It reads places where the right answer is already known: CpG islands that every cell type keeps unmethylated should read zero, so whatever they read is this run's own false-call rate. Conversion, sequencer miscalls, damage, duplicates and the run's own scatter are measured the same way. The readings are corrected for them, as a scale is zeroed before anything is weighed.
3. **The sample is put on the law's scale.** Each laboratory's counter reads held marks with one constant factor of its own (its term), measured once on that laboratory's purified cells. It enters the law's expectation on held calls; for the atlas laboratory it is 1. Each molecule then carries its own expected value: its length, its CpGs each at its own neighborhood, and the cells present at their shares. There is no group average anywhere, which is why one thin plasma sample can be read.
4. **The cells present are identified** ([identification](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#sec-deconvolver)). The steps follow Planck's order:
   1. set aside markers that cannot be trusted;
   2. calibrate this sample's background;
   3. weigh each marker by its information;
   4. call the cells present, with an unknown-cell column for any tissue the atlas does not hold;
   5. confirm each one;
   6. map what the named cells cannot explain.
5. **Each cell is scored on IAM's Law** ([readings on the law](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#sec-law_readings)). Each cell is scored at the places where only that cell is held, or only that cell is bare. The scores are its maintenance error rate (methylated side), its stray writing rate (unmethylated side) and its entropy, each against the law's reference for that cell.
6. **Each cell is confirmed across independent evidence.** A cell counts as present when the call holds and evidence of another kind backs it: other CpGs (the two marker halves, its birthmarks), or other physics (the [Information Sphere](handbook/HB_4_5_the_information_sphere.md#sec-sphere), the restore balance on its own molecules, its nucleosome footprint). Only confirmed cells' scores are reported. Any other cell is listed with its score withheld and the reason.
7. **Changes are located along the genome** ([Globe and Locator](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#sec-globe)). Every place a reading flags is named with its genes and set beside the other readings in one table.
8. **The report** gives each reading with its uncertainty, its operating range and its place on the scale.

### What is derived and what is measured
- **Derived from physics:** the expected value at every CpG, the floor, the reference point and the ceiling.
- **Measured once, by role:** each laboratory's term; the person-to-person width.
- **Measured in every sample:** its own error meters and its scatter.

### Why one sample needs no control group
A reader who knows the field will ask where the controls went. Four things replace them, and none is a group of people to compare against:
- **IAM's Law gives the expected value.** At a CpG a cell keeps methylated, the law's maintenance error at that site's domain looseness and the cell's own loose share; at a CpG it keeps unmethylated, the law's stray-writing level. Both are computed from one ATP and body temperature, and they are the same for everyone.
- **The atlas gives the layout.** Measured once on purified cells (Loyfer et al. 2023, 74 cell types at all 28.2 million CpGs), it says which CpGs each cell type keeps methylated, unmethylated or loose, and how loose each domain is. The reference level at every kept site then comes from the law, not from the atlas donors' average; only loose sites carry a measured level. A sequenced sample is never scored against the people in the atlas. On arrays the methylation entropy reading is still read against the array atlas's measured level for each cell type (IAM-Atlas v2.1, posterior mean with its 95 % interval); the law's levels reach arrays through each platform's own response.
- **The sample calibrates itself.** Its own always-methylated and always-unmethylated sites give its offset and gain before any cell is named, and its two halves of reads give its own noise.
- **Two things are measured once, by their role.** Each laboratory's term is one number for that laboratory's chemistry, library preparation and counting; the atlas laboratory's is 1 (95 % 0.975 to 1.013). The person-to-person width (0.040 in ln on the maintenance side, 0.080 on the unmethylated side) sets how far a person normally sits from 1. It is a spread around the law's point, never the point itself; the part one person carries across all their cells is one sixth of it, derived from the two strands of a CpG.

So one sample from one person, read once, gets a distance from 1 and from the ceiling with its uncertainty.
### How to read a row
Each row is one thing the chain calculates: the question it answers, its equation, what it does, which pieces of IAM's Law it uses, how it works, how it was tested, its counterpart in cosmology and in power-system terms, and where it sits in the chain. **Basis** says where the row's reference comes from:
- **DERIVED:** the reference is IAM's Law, with nothing fitted to biology.
- **MEASURED:** read from data because the law cannot give it; the reason is stated on the row.
- **MEASURED BY ROLE:** stays measured because of its job (a laboratory's calibration, a person-to-person difference).
- **STATISTICS:** a counting or resampling method.
- **RULE:** a data rule.
- **ESTABLISHED:** a published method or annotation.


[Back to contents](#contents)

<a id="mach"></a>

## 1.5 M, the Mach of the methylome

Everything IAMCell expects of a cell's record, before it looks at any data, starts from a single dimensionless number, **M**. Both physicists and biologists tend to misread it the first time, each in a different way, so this section explains what it is and what it is not before anything is built on it.

### What M is

$$M = \frac{\Delta G_{\mathrm{ATP}}}{R\,T} = \frac{\Delta G_{\mathrm{ATP}}}{N_A\,k_B\,T} = \frac{54{,}000\ \mathrm{J/mol}}{8.314462\ \mathrm{J/(mol\,K)} \times 310.15\ \mathrm{K}} = 20.94$$

M is a ratio of two energies, so it has no units.

Every term is a textbook quantity:

- **ΔG<sub>ATP</sub> ≈ 54,000 J/mol**: the Gibbs free energy released by hydrolyzing one mole of ATP *under cellular conditions*. ATP is the cell's energy currency, the packet every enzyme spends to do one step of ordering work, including the enzymes that write methyl marks back onto DNA. Cell biology texts give the in-cell value as roughly 50 to 60 kJ/mol.
- **R = 8.314 J/(mol·K)**: the gas constant, the bookkeeping constant that puts energy and temperature into the same units (per molecule it is Boltzmann's constant, k<sub>B</sub>).
- **T = 310.15 K**: body temperature, exactly 37 °C in kelvin.

So the denominator, RT, is the size of one random thermal kick at 37 °C: the noise that works to randomize the record. Thermal kicks are what knock a record toward disorder.

These are not new numbers. ΔG<sub>ATP</sub> and body temperature were measured and published long before IAMCell existed, and the gas constant R only puts energy and temperature into the same units. Nothing in M is hidden or proprietary. What is new is not the ingredients but the recognition that their ratio fixes the state a kept record must hold, with the same form in physical systems that have nothing to do with biology (see the end of this section).

So M answers one question: **how many times larger is the energy one ATP can put into keeping order than the thermal noise working to undo it?** For a human cell the answer is 20.94. One unit of ordering energy stands about 21 thermal kicks above the noise. That margin of fidelity over the noise floor is what lets a cell keep a record at all.

M plays the role for the methylome that the Mach number plays for flight. A Mach number divides an aircraft's speed by the speed of sound in the air around it, which is set by that air's temperature. It has no units, the same value means the same regime at any altitude, and the regime it names decides which physics applies. M divides the cell's ordering energy by the thermal energy of the cell's own surroundings. Like Mach, it is read against the medium's own temperature, and its value decides how faithfully a record can be kept there.

Two measured physical quantities go in, and nothing is fitted to biological data. Every human cell type has the same M, because every human cell has the same energy supply and the same temperature. Cell types differ in what they write (their layout), not in M.

Because the denominator is the body's own temperature, M belongs to the organism, not to ATP alone. A dog runs at about 38.5 °C (311.65 K); with the same ATP its M is 20.84, a little lower than a human's 20.94, because the same energy stands fewer thermal kicks above a warmer bath. Mach works the same way: the same speed in warmer air is a lower Mach number.

### Three things, not two

Three different things are involved, and keeping them apart prevents most misreadings:

| | What it is | In the cell |
|---|---|---|
| **The noise** | what erases the record | thermal kicks at body temperature, RT |
| **The power that resists the noise** | what pays to write the record and keep it written | one ATP, ΔG<sub>ATP</sub> |
| **The record itself** | the information being protected | the methylation pattern, which differs by cell type |

M is the ratio of the first two. It is not the information; it measures how strongly that information can be held against the noise. The third item, the record, is what IAMCell reads in each sample.

### Why everything follows from M

Landauer showed that settling one bit of a record costs at least k<sub>B</sub>T ln 2 at the temperature where it is kept. M expresses the cell's energy supply in those same thermal units, so the rest of IAM's Law is arithmetic on M and the cell's own layout:

| Equation of state | From M | Value |
|---|---|---|
| The floor: the least error any record held by one ATP can have | 1 / (1 + e<sup>M</sup>) | about 8 × 10<sup>−10</sup> per site |
| The drive of one restore: one methyl transfer uses one SAM, made from one ATP with both phosphate bonds spent | W = 2M | 41.88 thermal kicks |
| The hold: restores per loss under the slow-write rule at W = 2M | g/f | 21.45 |
| The law's maintenance error per site | 1 / (1 + g/f) | 0.04454 (a held level of 95.55 %) |
| The energy holding each mark | ln(g/f) | 3.07 thermal kicks |
| The share of each ATP that ends up as hold | ln(g/f) / M | 0.146 (measured 0.147) |

Change M and every line of the table changes with it. That is why the gauge has a fixed reference point that no group of control samples sets. The floor is the left end of every gauge: readings to the left of 1 move toward it, toward fewer errors and a more faithful record, and no reading can pass it. The right end is the ceiling, where every identity site sits at equal odds.

### What M is not

**It is not metabolism or a metabolic rate.** Basal metabolic rate is a flow: energy per unit time, which rises with exercise and falls with rest. M is energy divided by energy, with no time in it. A cell frozen at one instant would still have M = 20.94. Metabolism is how fast fuel is burned; M is how far above the noise each unit of ordering work stands. Metabolism is a river's flow rate; M is the river's depth relative to the rocks. The tell is the units: metabolism has *per day* in it, and M has no time in it at all.

**It is not a difference.** M does not mean "20.94 more than the noise". It means 20.94 *times* the noise. As a ratio it compares directly across systems of any size and at any temperature; a difference in joules would not.

**It is not the hold odds, 21.45.** A second number close to M appears in every derivation: g/f = 21.45, the number of times a lost mark is restored for each time it is lost. It is computed from M (the slow-write rule at W = 2M), and for large M it sits almost exactly half a unit above it (g/f ≈ M + ½), which is why the two look alike. M is the margin of one ATP over the noise; 21.45 is what that margin buys at a maintained site.

**It is not a count of ATP molecules or a currency.** M does not say how many ATPs a cell spends, or how much a mark costs in ATP. It is the size of one ATP's energy expressed in units of thermal noise.

**It is not the textbook standard free energy of ATP.** The standard value, about −30.5 kJ/mol, applies at 1 M concentrations that no cell has. Inside a cell, ATP, ADP and phosphate are held far from equilibrium, and the measured free energy is roughly 50 to 60 kJ/mol. Using the standard value would give M ≈ 11.8 and every prediction would be wrong.

**It is not a count of bits.** M is measured in thermal kicks (k<sub>B</sub>T), not in Landauer bits (k<sub>B</sub>T ln 2). In bits, one ATP is worth 30.2 settlings of a binary record at the minimum cost.

**It does not change with how the energy is counted.** ΔG<sub>ATP</sub>/RT per mole and ΔG<sub>ATP</sub>/k<sub>B</sub>T per molecule are the same number, because the units cancel either way.

**It is not a reading of the sample.** M does not change when a cell drifts toward disease or age. Every human cell keeps the same M. What IAMCell measures is how far a cell's record sits from the state M fixes for it, on the gauge between the floor and the ceiling.

**It is not tuned.** No value of M was chosen to make the readings come out right. It is fixed by two measured quantities before any sample is read.

### How well M is known

Body temperature is known to a fraction of a percent. The in-cell free energy of ATP varies between tissues and conditions; the measured band of 53.5 to 61.7 kJ/mol corresponds to M between 20.75 and 23.93. IAMCell uses 54 kJ/mol (Nelson and Cox, *Lehninger Principles of Biochemistry*).

### The same ratio outside the cell

The ratio is not specific to biology. Any system that keeps a record against thermal noise has an M: the energy it spends on one ordering act divided by the thermal energy at its own temperature.

| System | What it spends to keep order | What it is measured against |
|---|---|---|
| A living cell | the free energy of one ATP | the thermal energy at 37 °C |
| A computer chip | the switching energy of one bit | the thermal energy at the chip's temperature, with Landauer's minimum of k<sub>B</sub>T ln 2 per bit |
| A quantum processor | the energy of one operation | the thermal energy near absolute zero: it is chilled to shrink the denominator so its fragile states survive |

Landauer's principle (1961), that settling one bit of a record has a minimum energy cost set by temperature, is established physics and is used every day in chip design. IAMCell evaluates M once, for the human cell, and everything IAMCell computes follows from that value.


[Back to contents](#contents)

<a id="where_one"></a>

## 1.6 Where the 1 comes from: the law sets the level, the atlas gives the layout

Every reading on IAMCell's gauge is a ratio: what the sample shows, divided by what IAM's Law says that same cell must show. A reading of 1 is the law's point. Left of 1 is more fidelity on the cell's surface, down to the floor; right of 1 is less fidelity, toward rising entropy, up to the ceiling where every identity site is at equal odds. This section explains exactly where the denominator, the 1, comes from, because it is the single most important difference between IAMCell and the way the field reads methylation today.

### On sequencing, the 1 always comes from IAM's Law

For every sequenced sample (whole-genome bisulfite or enzymatic conversion, plasma cell-free DNA, buffy coat, tissue, purified cells, single molecules), every reading that places a sample on the gauge takes its reference value from the law, computed from one ATP at body temperature ($M$ = 20.94) and the cell's own layout. None of them takes its reference value from the average of any group of people.

| Reading | What it divides by |
|---|---|
| Maintenance reading (the whole sample, and each cell the Deconvolver finds) | the law's maintenance error at each CpG's domain looseness and the cell's own loose share, $\varepsilon(x, L)$, times the laboratory's term |
| De novo reading (the unmethylated side) | the law's stray-writing level $D(L)$ at the sample's own layout |
| Methylation entropy reading (the whole sample, and each cell the Deconvolver finds) | the atlas's law layer: the law's level at every CpG for every cell type, mixed in the sample's own cell shares |
| The Information Sphere, the Globe, the Locator | the law's expected state at every unit of the genome |
| Per-cell maintenance and de novo readings by component separation | the law's levels at each found cell's own layout, fitted jointly with the shares |

### What the atlas is used for on sequencing

The atlas (Atlas_IAMCell v3, built from the purified-cell sequencing of Loyfer et al. 2023: 74 cell types at every one of the genome's 28,217,448 CpGs) still enters every sequenced reading, but never as the 1. It enters in five places:

1. **Identity: the layout.** Which CpGs each cell type keeps methylated, which it keeps unmethylated, which it leaves loose, and how loose each domain is ($x$, the share of loose CpGs among classed CpGs within ±125 kb). The law needs this layout to compute its level: the same law gives a different expected error at a CpG in a tight domain than in a loose one, so the law cannot be applied until the layout is known. This is the atlas's main job.
2. **Identification.** The Deconvolver names the cells in a sample, and their shares, by comparing the sample's molecules with each cell type's layout. Identification is by address (which sites), never by performance (how well they are kept), so a cancer cell that writes more is still recognized as the cell it came from.
3. **The band around 1.** The atlas's noise maps and the person-to-person widths say how far a sample normally sits from 1 by chance and by who the person is. They set the width of the band, never the center.
4. **Loose sites.** At CpGs a cell type leaves loose (neither kept methylated nor kept clear), the law's level is ½, equal odds: such a site is restored without a sustained push (long form 1d). In the purified-cell atlas the CpGs classed as loose average 0.553 instead (74 cell types; k = 2 interval 0.549 to 0.557), the same at every domain looseness, so the expected value there is the atlas's measured level. This is the one place a measured level enters an expected value, and it is confined to loose sites; the readings on the gauge are read at held and unmethylated sites.
5. **Two comparison readings.** The methylation-pattern distance from the depth-matched reference, and the angle to the reference atlas, are comparisons by design: they say how far a sample's pattern is from the atlas's purified cells. They are reported beside the gauge, never on it.

### Arrays are the exception

On Illumina arrays (450K, EPIC v1, EPIC v2) a probe reports a fluorescence ratio for one CpG, not molecules. The law's levels are stated per molecule and per call, and an array's response to a given level depends on its chemistry, probe design and dye. So on arrays:

- the methylation entropy reading of each found cell is read against the measured level of that cell type in IAM-Atlas v2.1 (a Bayesian fit of 702 purified-cell arrays, with each probe's posterior mean and 95 % interval), not against the law;
- the law reaches arrays through the array-transfer readings, which carry the law's levels through each platform's own response;
- every array's own calibration line (offset and gain, fitted on its fixed probes) is removed before any cell is named;
- what an array cannot see (the CpGs it has no probe for, and so most of each cell's domains) is stated in the report.

The array path is therefore a measured comparison anchored to the purified-cell reference with its full uncertainty, while the sequencing path is a measurement against the law. The report says which one it is.

### Two numbers measured once, by role

- **Each laboratory's term.** One number per laboratory that carries its chemistry, library preparation and counting; it scales the law's expectation and never touches the cell. The atlas laboratory's term on held calls is 1 (measured 0.992, 95 % 0.975 to 1.013, from one library of each of 73 cell types). See [Laboratories: one number, not a batch correction](#labterm_vs_batch).
- **The person-to-person widths.** 0.040 in ln on the maintenance side and 0.080 on the unmethylated side, measured across the atlas's donors. The part a person carries in every one of their cells is one sixth of it, derived from the two strands of a CpG (a pair has three states, no tag, one, two, and a quantity spread evenly over three states has variance 1/6).


[Back to contents](#contents)

<a id="plain"></a>

## 1.7 The equations of state in plain words

A methylated CpG is not a stored bit sitting still. It is a record kept alive by payment: the cell pays in ATP, at its own temperature, to put back the marks it loses. Given what one payment is worth, the equations say what the kept record must look like. In order (each in full in [IAM's Law](#law)):
1. **M.** M = ΔG_ATP / (N_A k_B T) = 20.94: the energy of one ATP divided by the thermal energy at body temperature, a dimensionless margin of ordering work over the noise ([M, the Mach of the methylome](#mach)). Everything that follows is computed from it.
2. **The floor.** 1/(1 + e^M) = 8.05e-10: the best fidelity one ATP could buy, the physical limit: no reading falls below it.
3. **The hold.** A methyl transfer costs one SAM, two ATP equivalents. A push of that size restores a lost mark 21.45 times for every time it fails, so a maintained methylated CpG carries an error of 0.04454: a level of about 95.5 %, predicted from physics, not read off control samples.
4. **The price of fidelity.** The energy holding each mark is ln 21.45 = 3.07 k_BT, 14.6 % of each ATP (measured 14.7 %). The rest is dissipated as heat: the cost of keeping the record. A paid pump keeps at most a third of what it pays.
5. **The neighborhood.** A site's hold weakens with how loose its surrounding domain is, and the turning point is exactly 1/e. The field draws partially methylated domains by segmentation; here their boundary is a constant of the law.
6. **The unmethylated side.** At CpGs the cell keeps clear, the writer makes one selection step whose strength also comes from M: ln D = E_hold + 1 = 4.07 at the turning point, rising as the sample's loose share falls. That is why islands stay clear, with a stray mark about 1 call in 59 or fewer.
7. **The ceiling.** Every identity site at equal odds: the full surface written. Right of the reference point means less fidelity, toward rising entropy; tumors sit there and keep their identity.
8. **The person.** The double helix (no mark, one or two) gives one sixth of person-to-person variance, which a person carries across all their cells; it cancels when a person is compared with themself.
9. **The restore balance.** Held and lost marks at a site balance at 0.3489, between 1/3 (nothing lost) and 2/3 (equal odds): one number that says how a cell's record is being kept, read the way an operator reads the balance of a grid.

In practice the reference point, the floor and the ceiling come from physics. One sample, measured cell by cell, gets a position on a fixed scale with its uncertainty: how much less or more fidelity than the law predicts, and how far from either end.


[Back to contents](#contents)

<a id="thermo"></a>

## 1.8 Calibration and thermodynamics

Reference materials and inter-laboratory studies (NIST's methylation standards, the EpiQC consortium) calibrate the thermometer: every instrument gives the same number for the same DNA. IAM's Law is the thermodynamics: it says what that number should be in a living cell, from physical constants, before anyone measures. The two meet in one place only, the laboratory's term: one number per laboratory and protocol, the same for every cell type and every CpG, so it cannot absorb biology. That gives a direct test of the law: a laboratory must need the same term for every cell type. If it needed a different term per cell type, the law would be failing there, not being calibrated.

What this allows:
- **across laboratories:** each sample is read with its own laboratory's term, so both land on one scale;
- **within one person:** the person's own sixth cancels, so a change is judged against a narrower range than a comparison between two different people (two samples: five thirds of W² instead of two W²), though wider than one sample read against the law alone;
- **a single sample:** read against the law alone.


[Back to contents](#contents)

<a id="labterm_vs_batch"></a>

## 1.9 Laboratories: one number, not a batch correction

Two laboratories that read the same purified cell types do not get the same numbers. The field and IAMCell handle this in fundamentally different ways.

### What the field does

The standard approach is batch correction. In ComBat's model each CpG has its own effect, and each batch has an additive and a multiplicative effect at every CpG; on an EPIC array that is two parameters per site per batch, hundreds of thousands of numbers, re-estimated for every study from that study's own mix of samples. The samples are pulled toward one another, toward the cross-batch average, not toward a fixed reference. That has costs the field itself has documented:

- **Batch effects are large.** In one EPIC study, laboratory factors and sample characteristics explained 30.4 % of the variability of raw β values; that fell to 17.9 % with the residuals method, 17.1 % with ComBat and 6.5 % with SVA (Perrier et al. 2018, Clinical Epigenetics 10:38).
- **The correction can create findings.** Simulations showed that ComBat applied to methylation data can introduce false positives under certain sample distributions; in one reported study, about 25,000 differentially methylated CpGs before correction became about 100,000 after it (Zindler et al. 2020, BMC Bioinformatics 21:271, citing Buhule et al.).
- **Every new batch reopens the correction**, because the parameters were estimated from the samples that were present.

### What IAMCell does

The law's reference point is set by $M$, body temperature and the price of one ATP, which are the same in every person. So when two laboratories disagree on the same cell type, the disagreement belongs to the instruments, not to the cells, and it is carried by one number per laboratory: its term.

| | Field (batch correction) | IAMCell |
|---|---|---|
| Parameters per laboratory | two per CpG per batch | one number |
| Estimated from | the study's own samples, every time | the laboratory's own reference libraries, once |
| Corrects toward | the average of the samples present | the law's fixed scale |
| Can absorb biology | yes, if the design is unbalanced | hardly: one number shared by every cell type and every site cannot fit a cell-specific change |
| Adding a sample or study | refit | nothing changes |
| The atlas laboratory | corrected like any batch | 1, nothing to correct |

The evidence that the term is the instrument's and not the cells': the donors' condition does not move it, age does not move it, four cell types from one donor sit off by one common amount, and at matched cell types the maintenance error itself agrees between laboratories. The atlas laboratory's term on held calls is 1 (measured, 95 % 0.975 to 1.013).

A single number per laboratory is almost too stiff to hide anything. If a laboratory's readings needed different corrections for different cell types or sites, one term could not make them agree, and that disagreement would itself be the warning. Per-site parameters can always fit, which is exactly why they can manufacture or erase signal.

### Measuring a new laboratory's term

A laboratory's term is read once, on its own reference libraries (purified cells, or plasmas from donors without cancer), as the median maintenance reading on held calls against the law's exact expectation. It is then stored and applied to every sample from that laboratory. The same procedure is used for every public dataset IAMCell reads.


[Back to contents](#contents)

<a id="cell_says"></a>

## 1.10 What each quantity says about the cell

| Quantity | What it says about the cell | Rows |
|---|---|---|
| Loose share L | how much of its region runs near equal odds (its partially methylated domains) | [C14](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14) |
| Maintenance error rate on the law | how well its maintained methylated sites keep their marks, against the law's expected losses (1 on the law, right of 1 less fidelity); its retention energy in k_BT | [C01](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01), [C04](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04), [B16](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16) |
| Held slope (drive slope) | how strongly domain looseness costs it hold | [C07](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07), [C13](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13) |
| D and the stray writing rate | how rarely it writes by mistake at sites it keeps unmethylated, and how that changes with looseness | [D01](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01), [D02](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02), [D03](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03), [B17](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17) |
| κ and the stray power t | how the unmethylated side answers its domain compared with the methylated side | [D04](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04), [D06](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06) |
| Writer/eraser share e = 1 + t − κ | how much of its upkeep is active erasing | [D05](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05) |
| Strays at never-marked islands | its writing noise on islands no cell type writes, after the run's meter is removed | [D07](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07) |
| Restore balance | how its restores stand against its losses: 1/3 a perfect hold, 2/3 equal odds | [F07](handbook/HB_4_5_the_information_sphere.md#row-f07), [D08](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08) |
| Entropy at identity CpGs, and headroom | how disordered its identity sites are, against the law and against the full surface | [E01](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01), [E03](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03) |
| Mitotic clock sites; copy timing | errors made heritable where the clock ticks; loss in late against early replicating DNA | [C16](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16), [C17](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) |
| Coupling, loss runs, overdispersion | whether losses fall singly or together, evenly or on a few molecules, and the run's copy noise | [C10](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10), [C11](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11), [C12](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12), [K24](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24) |
| Angle to the law, power factor | how far its whole record stands from the law's predicted state, in one geometry | [F03](handbook/HB_4_5_the_information_sphere.md#row-f03), [F05](handbook/HB_4_5_the_information_sphere.md#row-f05) |


[Back to contents](#contents)

<a id="numbers"></a>

## 1.11 Numbers worth knowing

Every number in this section is computed from the law module or from the cited source; none is typed by hand.

### What M sets

- **M.** The energy of one ATP at body temperature is $M$ = 20.94 times the thermal energy ($\Delta G_{\rm ATP}$ / $N_A k_B T$ at 310 K). Over the physiological range of ATP's free energy, 53.5 to 61.7 kJ/mol, $M$ runs from 20.75 to 23.93.
- **The floor.** The best fidelity any single ATP could buy is $1/(1+e^M)$ = 8.0e-10: about one error in 1.2 billion. No cell runs there; it is the physical limit, and no reading falls below it.
- **The price of a restore.** Putting back one lost methyl mark costs one S-adenosylmethionine, which costs two ATP: 41.9 $k_BT$.
- **The hold.** A push of that size restores a lost mark 21.45 times for every time it fails, so a maintained methylated CpG is methylated 95.55 % of the time, with a maintenance error of 0.04454. This is a prediction of the level from physics; nothing was fitted to methylation data.
- **The energy holding each mark.** $\ln$ 21.45 = 3.066 $k_BT$ = 7.91 kJ/mol, or 4.42 Landauer units ($k_BT \ln 2$ each).
- **Where one ATP goes.** The hold keeps 14.6 % of each ATP (measured: 14.7 %). The other 85.4 % leaves as heat: the running cost of keeping the record. A paid pump can keep at most one third of what it pays.

### The unmethylated side

- **Stray writing.** At CpGs a cell keeps clear, the writer's one selection step makes a stray mark about once in 59 calls at the turning point ($D$ = 58.3). That is why CpG islands stay clear, and how often they do not.
- **The turning point of a domain** is exactly $1/e$ = 0.3679 in domain looseness: the field draws partially methylated domains by segmentation; here their boundary is a constant of the law.

### The two strands

- **Half-marked pairs.** If each strand of a CpG is restored on its own, the share of maintained pairs carrying a mark on only one strand is $2\varepsilon(1-\varepsilon)$ = 0.0851. On single cells read on both strands, the strands of maintained pairs behave independently, as predicted.
- **The person's sixth.** A CpG pair has three states (no tag, one, two); a quantity spread evenly over three states has variance 1/6, and that is the share of person-to-person variation each person carries in every one of their cells.

### The scale of the work

- **Every methylation in the body.** Whole-body transmethylation in young adults runs at about 16.7 to 23.4 mmol of S-adenosylmethionine per day for a 70 kg person (stable-isotope infusion studies, reviewed by Mudd et al. 2007, American Journal of Clinical Nutrition 85:19). That is about 1.2 to 1.6 × 10¹⁷ methyl transfers per second, or about 3,100 to 4,400 per second for each of the body's roughly 3.7 × 10¹³ cells. Most of it goes to making creatine and phosphatidylcholine; DNA methylation is a small part of the total, so these numbers are the ceiling of the methyl economy the genome's record draws on, not the DNA's share of it.
- **The surface.** Each human cell keeps about 28 million CpGs, most of them methylated, every one paid for continuously at 41.9 $k_BT$ per restore.

### The same law at other scales

IAM's Law prices every irreversible record at $k_BT \ln 2$ per bit, written on the nearest surface at that surface's own temperature. A cell at 310 K is about 10³² times warmer than the cosmic horizon (about 2.7 × 10⁻³⁰ K at the measured expansion rate), which is why a cell can afford to write and the horizon books it at almost no cost per bit. The same rule spans black holes, processors, qubits and the cell; the methylome is the case where the record can be read molecule by molecule.


<a id="numbers"></a>
### IAMCell by the numbers

Counted from the chain's code and records each time this Handbook is built. **The code:** 118 modules; 1,526 functions (1,068 public, the rest internal helpers of their module), plus 172 small helpers defined inside other functions; 24,047 lines of code, 4,437 lines of documentation inside the code and 945 comment lines (blank lines not counted). **The checks:** 128 planted checks: each builds a sample whose right answer is known (cells at set shares, a steady-state maintenance error set on the law, a planted departure), runs the chain's own functions on it and passes only if the chain recovers the answer within its stated error; the chain is not released while any fails. **What is described:** 204 instruments and tools; 50 pieces of IAM's Law. **What goes in:** 90 options of the one button and 5 routes into it (listed in [What IAMCell accepts](handbook/HB_4_1_what_iamcell_accepts.md#sec-accepts)); 216 reference files, each with the instruments that read it. **What comes out:** 406 reportable results in all: 311 on the sequencing route and 152 on the array route (some on both); by kind 78 identification, 191 readings on IAM's Law, 51 locations, 13 fragment readings and 73 meter and calibration results; 23 of them come from options of the one button. Each is listed in [Everything IAMCell reports](handbook/HB_6_everything_iamcell_reports.md#results) and has its place in every sample's report; the run also records 263 settings and run details beside them.

| Part of the chain | Modules | Functions | Public | Inner helpers | Lines of code | Lines of documentation | Comment lines |
|---|---|---|---|---|---|---|---|
| the instruments (stage modules) | 64 | 907 | 701 | 61 | 12,215 | 2,854 | 515 |
| the one button and the report | 14 | 233 | 119 | 39 | 5,468 | 428 | 231 |
| the planted checks | 14 | 232 | 146 | 58 | 4,149 | 717 | 123 |
| the chain's tools | 9 | 30 | 13 | 3 | 370 | 57 | 9 |
| other chain modules | 17 | 124 | 89 | 11 | 1,845 | 381 | 67 |
| **Total** | **118** | **1,526** | **1,068** | **172** | **24,047** | **4,437** | **945** |

### IAMCell in numbers

Counted from the instrument's code and outputs at commit 13b65204a each time the documents are built.

| | Count |
|---|---:|
| Instruments and tools | 204 |
| Pieces of IAM's Law | 50 |
| Reportable results | 406 |
| &nbsp;&nbsp;&nbsp;On the sequencing route | 311 |
| &nbsp;&nbsp;&nbsp;On the array route | 152 |
| &nbsp;&nbsp;&nbsp;Identification | 78 |
| &nbsp;&nbsp;&nbsp;Readings on IAM's Law | 191 |
| &nbsp;&nbsp;&nbsp;Locations | 51 |
| &nbsp;&nbsp;&nbsp;Meter and calibration results | 73 |
| &nbsp;&nbsp;&nbsp;Fragment readings | 13 |
| &nbsp;&nbsp;&nbsp;From options | 23 |
| Planted checks | 128 |
| Options of the one button | 90 |
| Routes into it | 5 |
| Reference files | 216 |
| Settings and run details | 263 |
| Modules | 118 |
| Public functions | 1,068 |
| Lines of code | 24,047 |

### Terms used here

IAMCell uses the field's words wherever the field has one. Where the idea is new, it keeps its own word, defined here with the field's nearest term.

| Term | Meaning | Field's nearest term |
|---|---|---|
| **M** | the energy of one ATP divided by the thermal energy at the cell's temperature, M = ΔG_ATP / (N_A k_B T) = 20.94: a dimensionless margin of the cell's ordering work over the thermal noise that erases its record, the Mach of the methylome. Every fixed point of the scale follows from it. | none; built from the in-cell free energy of ATP hydrolysis, ΔG_ATP / RT |
| **steady-state maintenance error (ε)** | the chance that a maintained methylated CpG reads unmethylated at steady state: the balance of losses against restores, ε = 1/(1 + g/f) = 0.04454, from M alone. | related to, but not the same as, the per-division maintenance (copy) error measured from hairpin bisulfite data |
| **restore** | one maintenance event that puts back a lost methyl mark; it costs one SAM, two ATP-equivalents. | maintenance methylation (DNMT1-UHRF1) |
| **restore balance (g/f)** | restores per loss at a site: 21.45 for a maintained site. | none (new) |
| **domain looseness (l)** | a measured number for each domain: the share of its CpGs that are not maintained. A site's hold turns over at l* = 1/e, a constant of the law, not a fitted cutoff. | PMD (partially methylated domain), which the field calls by segmentation as a yes/no; the domains past 1/e are the field's PMDs |
| **loose share (L)** | the share of a sample's or cell type's CpGs that sit in loose domains (past 1/e). | PMD fraction (from segmentation) |
| **floor** | the least error a single ATP can buy, 1/(1 + e^M) ≈ 8 × 10⁻¹⁰: the most faithful record one ATP can buy; no reading falls below it. | none (new) |
| **reference point** | the value 1 on the scale: the level a maintained record must read, computed from M, not taken from control samples. | none; the field compares with control samples |
| **ceiling (full surface)** | every identity site at equal odds: the record saturated, at its most disorder (entropy). Right of the reference point is less fidelity: kept-methylated sites losing marks and kept-unmethylated sites gaining them both move a site right, toward equal odds. | none (new) |
| **right and left of 1** | Right of 1 is the direction of rising entropy on the cell's surface: maintained marks lost and stray marks written at sites the cell keeps unmethylated, toward the full surface. Left is a tighter record than the law, toward the floor. Gain and loss name which way a methylation level moved; left and right name where that places the cell. | none; the field reports gain and loss (hyper- and hypomethylation) |
| **equal odds** | a site written either way equally often: level ½, the maximum-entropy state of a two-state site. It is the law's level for a site written without a sustained push, and the state of every identity site at the ceiling. | 50 % (intermediate) methylation; maximal methylation entropy |
| **equations of state** | the relations that fix what a continuously paid record must read: a driven steady state, not equilibrium. | none (new) |
| **power-system terms** | operating range, rating, load, power factor and angle are used beside the field's terms because the record behaves like a driven grid, paid continuously, with losses and restores. | none (analogy) |
| **instrument** | a measurement procedure that returns a value traceable to a physical reference, with its uncertainty (the metrology sense); IAMCell's readings and scores are each made by one. | tool, pipeline step |
| **the Deconvolver** | IAMCell's reference-based deconvolution: which cell types' DNA is in the sample and in what shares, with 95 % intervals, from the atlas's 74 purified cell types (sequencing) or 79 (arrays). | reference-based cell-type deconvolution |
| **maintenance reading** | a cell's steady-state maintenance error read against IAM's Law, as a ratio: 1 at the reference point, left of 1 more fidelity, right of 1 less fidelity. | maintenance error rate, against control samples |
| **de novo reading** | a cell's writing at sites it keeps unmethylated, read against IAM's Law the same way. | de novo methylation rate |
| **methylation entropy reading** | the disorder of a cell's methylation at its identity sites, read against IAM's Law. | methylation entropy |
| **clustering reading** | whether departures from the law gather in particular regions of the genome rather than spread evenly. | differentially methylated regions |
| **operating range** | the band around 1 within which a reading on the law falls for a person without disease: twice the combined uncertainty of the sample's own measurement and the person-to-person spread. | reference interval |
| **laboratory term** | one number per laboratory that places its libraries on the law's scale, measured once on that laboratory's own non-cancer samples. | batch correction |
| **the Information Sphere** | a map of the genome's units that differ between cell types, laid out so that units behaving alike sit close together; each sample is drawn on it. | none (new) |
| **the Globe** | every CpG of the genome on one equal-area map of the sphere (HEALPix), so samples and cell types can be compared site for site. | genome browser track |
| **the Locator** | names where along the genome a departure sits: the region, the nearby genes and the CpG-island context. | region annotation |
| **self-tare** | an array's own fixed sites, which every cell type holds alike, used to put its levels on the reference arrays' scale. | normalization |
| **the one button** | the single command that reads a sample from intake to report. | pipeline run |



[Back to contents](#contents)

<a id="translator"></a>

## 1.12 A translator: IAMCell's words and the field's

| IAMCell | What the field calls it |
|---|---|
| `Held side, held sites` | methylated CpGs kept by maintenance methylation (DNMT1 after each division) |
| `Held error` | maintenance failure; at the read level, discordant reads (PDR) |
| `Unmethylated side, bare sites` | CpGs the cell keeps unmethylated: CpG islands, active promoters |
| `Strays` | aberrant or spurious de novo methylation; epimutations |
| `Writer / eraser` | DNMT1, DNMT3A and DNMT3B / TET enzymes (active demethylation) |
| `D` | how selective the writer is against marking an unmethylated site (about 60 to 80 to 1) |
| `Loose territory, L` | partially methylated domains (PMDs), the PMD fraction |
| `Strays on unused islands` | CpG island hypermethylation, a classic early sign in cancer |
| `Hemi-methylation at held sites` | P_H = 2ε(1 − ε) = 0.085 on the law, strands independent; published single-copy loci 4-7 %, repeats 9-14 % |
| `The laboratory's term` | a calibration certificate: one constant per laboratory and protocol |
| `The operating range` | a measurement uncertainty interval (GUM, k = 2): the counting part plus the person-to-person width |
| `Exceedance` | a reading outside the operating range: re-checked and monitored, never a diagnosis |


[Back to contents](#contents)

<a id="beside"></a>
## 1.13 IAMCell beside current practice

Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at equal odds); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once (the reference laboratory's: 1 (95 % 0.975–1.013), read through the counter's exact expectation) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), equal odds ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
| **Partially methylated domains** | regions found by segmentation (hidden Markov models or tuned thresholds), a yes-or-no call | a continuous looseness for every domain, with the turning point at the constant 1/e from the law | the boundary is the same in every sample and every laboratory; a domain's state is a number, not a call | domain amount 0.2928 predicted, 0.291 measured blind |
| **Disorder in the methylation record** | methylation entropy and related scores, read against control samples; no expected value for a maintained cell | the expected disorder of a maintained cell is fixed by the law (steady-state maintenance error 0.04454), so the same counts become a distance on the scale | disorder read as departure from a known value, not as rank among samples | planted known-answer check met on molecules drawn on the law |
| **Telling person-to-person difference from counting noise** | replicate concordance across samples | split-half noise maps at every CpG (a cosmic-microwave-background method), separating the counting from the person | an uncertainty for each CpG that says how much is the person and how much is the measurement | built in the atlas (noise maps 1 and 2) |
| **Change within one person** | a sample compared with population ranges | the person's own share of variance (one sixth, from the double helix) cancels against the person's own cells and earlier samples | a person-specific width for change over time and for one organ against the person's other cells, narrower than between two different people (the person's sixth cancels) | width 0.096 to 0.088 on the planted check; false calls 4.3 %, planted organ caught 97.7 % |
| **Where in the genome the methylation departs** | differentially methylated regions called between groups of samples | one sample read against the law at each place, by region family and along single molecules, each place named | places found in one sample without a comparison group, including regions arrays cannot see | planted windows: 10 of 10 called, none false |
| **Whether one sample's maintenance is off** | a z-score against a matched control distribution | a z against the law's derived steady-state maintenance error, with the uncertainty from the sample's own molecules | an alarm for one sample with no control group | planted check: maintenance exact expectation reads 1.0002 ± 0.0046 on the law |
| **What keeping the methylation costs** | maintenance fidelity as a probability per site; DNMT1 processivity measured in vitro | the share of each ATP kept as hold, and the ATP equivalents paid per restored mark, each against the law's reference (0.1464; two ATP equivalents per restore) | a sample's maintenance stated in energy and bits, at the cell's own temperature | share of each ATP kept as hold: 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Whether losses cluster along a molecule** | correlation between neighboring CpGs and read-level disorder, against other samples | losses on maintained molecules counted in pairs and runs against the exact count independent losses give each molecule | clustered loss (one failed pass) told apart from scattered loss, in one sample | planted clustering at 1.5 times: 10 of 10 windows called, none false |
| **Distance between methylation states** | differences in beta or M values against controls | the Fisher-Rao angle from the sample's state to the state the law predicts for its own cell mix, with a counting floor | a distance with a zero and a scale; on arrays, through the platform's measured transfer | a sample drawn on the law reads 1.004 ± 0.012 (arrays, planted) |
| **Seeing the whole methylome at once** | linear genome browsers and circular plots | an equal-area map of the genome (HEALPix, from cosmic-microwave-background analysis), every region weighing the same | one sample's departures from the law compared pixel for pixel with the law or with the same person's earlier sample | built; the Globe's planted checks met |
| **Reading tissues** | tissues or cell types compared with each other | every Information Sphere reading repeated for each tissue family against the same law | a family that departs is seen departing from the law, not from the other families |  |
| **Methylation arrays** | normalization, then beta or M-value differences against controls | the law's levels carried onto each array platform through its measured response (probe design, dye bias), so an array reading can be placed on the same scale as sequencing | array and sequencing samples on one scale | array transfer, distance and globe built and checked on planted arrays; the test on purified-cell arrays is planned with its bars written |
| **The uncertainty of a result** | p-values and false discovery rates for group differences | an expanded uncertainty (k = 2) on each reading, as in measurement science, traceable to the SI's defining constants through k_B and N_A | a result that can be stated, reproduced and audited like any physical measurement | every reading carries its interval; the measured range of ATP free energy (53.5–61.7 kJ/mol) is carried into the law's numbers (maintenance error 0.0393–0.0449) |

*Current practice as described in:* Bell et al. 2011; Landau et al. 2014; Burger et al. 2013 (MethylSeekR); Feng et al. 2014 (DSS); Gorski et al. 2005; Johnson et al. 2007 (ComBat); Wang et al. 2025 (ComBat-met); Laird et al. 2004; Fu et al. 2010; Moss et al. 2018 (meth_atlas); Loyfer et al. 2023 (UXM); Xie et al. 2011.

### Placing a laboratory on the scale, in detail

| | Batch correction (current practice) | IAMCell |
|---|---|---|
| Parameters per laboratory | two per CpG per batch (hundreds of thousands on an array) | one number |
| Estimated from | each study's own samples, every time | the laboratory's own libraries, once |
| Corrects toward | the average of the samples present | the law's fixed scale |
| Can absorb biology | yes, when the design is unbalanced; false differences have been shown (Price and Robinson 2018; Zindler et al. 2020) | hardly: one number shared by every cell type and site cannot fit a cell-specific change |
| Adding a sample or study | refit (incremental forms exist for this, iComBat 2025) | nothing changes |
| The reference laboratory | corrected like any other batch | 1: nothing to correct |

One number per laboratory is too stiff to hide anything: a laboratory whose readings needed different corrections for different cell types or sites could not be brought onto the scale by one term, and that disagreement is itself the warning. Per-site, per-batch parameters can always fit, which is why they can create or erase differences.



[Back to contents](#contents)


<a id="part-2"></a>
# 2. IAM's Law

<a id="law"></a>
## 2.1 IAM's Law and its equations of state

Every irreversible write of a record pays at least k_B T ln 2 per bit on the nearest surface that holds it, at that surface's own temperature. For the cell the surface is chromatin at body temperature and the payment is one ATP. From two outside inputs the law gives the expected value of every CpG and the three fixed marks of the scale (the floor, the reference point 1, the ceiling). Nothing is fitted to methylation data. Each entry below gives the piece's value or equation, what it means for the methylome, what it lets the chain calculate, and the instruments and readings that use it.


### What goes in from outside


<a id="law-k-b"></a>
#### Boltzmann constant (`K_B`)

**Value.** 1.380649e-23

**What it means.** Converts temperature into energy: one thermal kick at the cell's temperature is k_B T.

**Why it is measured.** An exact SI defining constant (2019): it defines the kelvin. A unit, not a result.


<a id="law-n-a"></a>
#### Avogadro constant (`N_A`)

**Value.** 6.02214076e+23

**What it means.** Converts the ATP free energy from per mole to per molecule.

**Why it is measured.** An exact SI defining constant (2019). A unit, not a result.

**Instruments that use it.** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)


<a id="law-t-cell"></a>
#### Cell temperature (37 C) (`T_CELL`)

**Value.** 310.15

**What it means.** The temperature of the encoding surface (chromatin); sets the size of one thermal kick.

**Why it is measured.** Measured: body temperature is a property of the organism, not of the law. The law tells you what to do with the temperature; it cannot tell you what the temperature is.

**Instruments that use it.** [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)


<a id="law-dg-atp"></a>
#### In-cell free energy of ATP hydrolysis (`DG_ATP`)

**Value.** 54000.0

**What it means.** The free energy of the ATP each methyl transfer is paid with (via SAM). Every derived number below scales with it; the chain also prints the whole law at both ends of the measured band.

**Why it is measured.** Measured: it is set by the cell's own ATP, ADP and phosphate concentrations (its metabolism), a property of the living cell, not of the law. The law needs the price; biochemistry measures it.

**Instruments that use it.** [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04); [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)


<a id="law-atlas-term-law"></a>
#### The atlas laboratory's calibration term (`ATLAS_TERM_LAW`)

**Value.** 1.0

**What it means.** One number that puts one laboratory's maintenance error readings on the law's scale (its conversion chemistry, library preparation and caller). The same number serves every cell type that laboratory measured.

**Why it is measured.** Measured by role: it is a property of a laboratory's instrument and protocol, like a meter's calibration certificate. No physical law can know how a given laboratory prepares its libraries, so every laboratory gets its own term, measured once.

**Instruments that use it.** [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05)


<a id="law-kappa-pooled"></a>
#### Pooled response of the unmethylated side (`KAPPA_POOLED`)

**Value.** 0.806

**What it means.** Stand-in value of kappa = (1 - e) + t for a cell type whose own eraser share e and stray traffic t are not available; flagged wherever used.

**Why it is measured.** Measured by role: e (the TET share of losses) and t (how strongly de novo strays cluster near losses) are properties of each cell type's own enzymes, read from that cell's data. The law gives the form kappa = (1 - e) + t; the cell supplies e and t.


<a id="law-sd-person-lnd-bare"></a>
#### Person-to-person width on the unmethylated side (`SD_PERSON_LND_BARE`)

**Value.** 0.08028

**What it means.** The same person-to-person width on the unmethylated side: 0.08028 in ln of the de novo selectivity, from the atlas's purified libraries.

**Why it is measured.** Measured once: the difference between people comes from each person's own genome and life history, which no physical law fixes. The law fixes the reference point and the counting part of the range per sample; the person part is measured once across donors.

**Instruments that use it.** [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)

**Readings that use it.** [De novo score vs the cell type's reference D (sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)


<a id="law-sd-person-ln-held"></a>
#### Person-to-person width, maintenance side (`SD_PERSON_LN_HELD`)

**Value.** 0.04

**What it means.** How much people differ, measured once: the spread of the maintenance error rate between people, 0.04 in ln, from purity-cleaned atlas libraries (one number for every cell type). The law sets the reference point; how much people vary around it is a property of people, measured the way an engineer measures a fleet's normal operating variation around its design point.

**Why it is measured.** Measured by role: how much people differ is a property of people, not of the law; the law sets the reference point, not the spread around it.


### The derived constants


<a id="law-m"></a>
#### One ATP in thermal kicks (`M`)

**Equation.** `M = DG_ATP / (N_A * K_B * T_CELL)` = 20.9405

**What it means.** One ATP. Every restore of a methyl mark is paid from the cell's fuel, and the unit of payment is one ATP. Its free energy in the cell, divided by the thermal energy at body temperature (k_B T at 310.15 K), gives how many thermal kicks one ATP is worth: M = 20.94. Every other number on the scale follows from M and the layout of the cell's genome; nothing is fitted to methylation data.

**Instruments that use it.** [Conversion correction to the reference's scale (to_ref)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04); [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08); [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17); [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22); [Array probe and sample quality](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23); [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [Per-CpG methylation level, atlas layout (74 cell types)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01); [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02); [Biological variability per CpG (donor-to-donor)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05); [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47); [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06); [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23); [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26); [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28); [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07); [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09); [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01); [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02); [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f06); [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13); [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05)


<a id="law-floor"></a>
#### Lower fixed point (the least error one ATP can buy) (`FLOOR`)

**Equation.** `FLOOR = 1 / (1 + exp(M))` = 8.04713e-10

**What it means.** The left end of the gauge. If one whole ATP of M kicks guarded a single mark, the chance of finding it lost at equilibrium is the Boltzmann factor 1/(1 + e^M) = 8.05e-10. No cell can keep a mark better than that with its fuel, so no reading falls below the floor.

**Instruments that use it.** [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12); [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02)

**Readings that use it.** Error floor (least error one ATP buys)


<a id="law-w"></a>
#### Work per maintenance restore (`W`)

**Equation.** `W = 2 * M` = 41.8811

**What it means.** One restore of a lost mark uses one S-adenosylmethionine, made from one ATP with both of its phosphate bonds spent, so a restore costs two ATP equivalents: the push behind each restore is W = 2M = 41.88 kicks.

**Instruments that use it.** [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28)


<a id="law-g-over-f"></a>
#### Restores per loss (maintenance odds) (`G_OVER_F`)

**Equation.** `G_OVER_F = (W / 2) / (1 - (1 - exp(-W)) / W)` = 21.4528

**What it means.** The maintenance odds. A push of W kicks applied gradually (the slow-write rule for a driven two-state record, the same function as the charge kept on a slowly ramped capacitor) gives restores to losses of (W/2) / (1 - (1 - e^-W)/W) = 21.45: about 21 restores for every loss at a maintained CpG.

**Instruments that use it.** [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02); [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28); [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14); [Normalized methylation entropy at identity CpGs (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06)

**Readings that use it.** Restore-to-loss odds


<a id="law-eps-law"></a>
#### Reference maintenance error per methylated CpG (`EPS_LAW`)

**Equation.** `EPS_LAW = 1 / (1 + G_OVER_F)` = 0.0445379

**What it means.** The reference point of the maintenance side. With 21.45 restores per loss, the steady-state share of a maintained CpG found unmethylated is 1/(1 + odds) = 0.04454: a maintained CpG reads 95.55 % methylated at the reference looseness. Each CpG then gets its own value from its domain's looseness (EPS_DOMAIN). This is the expected value the field does not have: a sample's maintenance error is read against it, and 1 on every maintenance reading means exactly this.

**Instruments that use it.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Islands meter (library false-call floor)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [M-bias / read-end damage](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08); [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22); [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24); [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02); [Constitutively methylated background](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24); [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47); [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07); [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23); [Mixture check (second lineage above its limit)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26); [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28); [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [Maintenance error rate (raw), interior lone losses on held reads](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02); [Hold alarm (steady-state maintenance error vs reference, in sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08); [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09); [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10); [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12); [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01); [Regions changed on the information sphere](handbook/HB_4_5_the_information_sphere.md#row-f02); [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f06); [Epimutation load (stochastic epigenetic mutations, SEM load)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13); [Changed places vs reference chance-call allowance](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14); [Normalized methylation entropy at identity CpGs (arrays)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06); [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11); [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02)

**Readings that use it.** reference maintenance error from M (before eraser)


<a id="law-e-hold"></a>
#### Retention energy of a methylated CpG (`E_HOLD`)

**Equation.** `E_HOLD = log(G_OVER_F)` = 3.06585

**What it means.** The energy each held mark carries, ln(odds) = 3.066 k_B T: the part of the push that stays in the record rather than being spent as heat.

**Instruments that use it.** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06); [Steady-state maintenance error by molecule length and by CpG distance](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09); [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13)

**Readings that use it.** reference retention energy


<a id="law-phi"></a>
#### Maintenance efficiency (`PHI`)

**Equation.** `PHI = E_HOLD / M` = 0.146408

**What it means.** The share of each ATP kept as hold, E_hold / M = 0.1464. Measured cells keep about 0.147.

**Instruments that use it.** [Deconvolution goodness of fit (residual, unexplained signal)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06)


<a id="law-person-share"></a>
#### The person's share of the person-to-person variance (1/6) (`PERSON_SHARE`)

**Equation.** `PERSON_SHARE = PUMP_CEILING / 2` = 0.166667

**What it means.** Why one sixth. A CpG is a pair of sites, one on each strand, so its methyl record has three states: no tag (0), one tag (1/2), two tags (1). A quantity spread evenly over three such states has variance (0 + 1/4 + 1)/3 - (1/2)^2 = 1/6, the same number as half a settled record times the pump's third (1/2 x 1/3). It was fixed this way before any data were read. It is the part of the person-to-person variation that follows one person across all of their cell types: one person reads a little high or low everywhere. It met its bars on the deep atlas (31 persons) on both sides and on a second laboratory's methylated side. Two consequences: a single reading against 1 uses the full person-to-person width, because across people all of it applies; when a person is compared with themself (one cell against their other cells, or a later sample against an earlier one) the sixth cancels, so the range is narrower and an organ's own departure cannot hide in the person's offset.

**What it changes.** Does not move any reading's distance from 1 and does not change the range of a single reading against 1. Narrows every comparison of a person with themself: each cell against the person's own other cells (B29), and a later sample against an earlier one (I01). Adds the shared-offset check (B30).

**Without it.** A within-person comparison had to use the full person width (too wide: an organ's departure could hide inside the person's own offset) or none (too narrow). There was no way to tell a whole-sample movement from one organ's.

**What it also makes possible.** In plasma, the person's own cells are the control for each organ (no outside cohort); a sample-level offset beyond the person's sixth flags laboratory or handling; tighter monitoring of one person over time.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25)


<a id="law-phi-compact"></a>
#### Maintenance efficiency, compact form (`PHI_COMPACT`)

**Equation.** `PHI_COMPACT = log(M) / M` = 0.145254

**What it means.** ln M / M: the efficiency in its strong-push form, from M alone (0.1453), within 1 % of E_hold/M (0.1464) and of the measured 0.147.


<a id="law-q-cell"></a>
#### Restore balance (held plus lost) (`Q_CELL`)

**Equation.** `Q_CELL = (1 + 1 / G_OVER_F) / 3` = 0.348871

**What it means.** The restore balance of a maintained record, (1 + losses/restores)/3 = 0.3489. It runs from 1/3 for a perfectly held record to 2/3 for an equal-odds write, and the law's maintained hold sits just above 1/3. The Information Sphere reads it per unit of the genome.

**Instruments that use it.** [Split-half reproducibility (noise-corrected)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22); [Copy overdispersion (read-half phi)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24); [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20); [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07); [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08); [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10); [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f01); [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](handbook/HB_4_5_the_information_sphere.md#row-f06); [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](handbook/HB_4_5_the_information_sphere.md#row-f07); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13); [Group shift (two groups of one series)](handbook/HB_5_validation.md#row-i02)

**Readings that use it.** [Restore balance of held versus lost (per unit, per tissue job, whole)](handbook/HB_4_5_the_information_sphere.md#row-f07); The cell's restore balance


<a id="law-n-typical"></a>
#### Domain-term amount at a typical cell (`N_TYPICAL`)

**Equation.** `N_TYPICAL = 2 * PHI` = 0.292815

**What it means.** Two strands per CpG pair times the efficiency: the size of the looseness effect at a typical cell.


<a id="law-balance-at-floor"></a>
#### Lower fixed point in balance units (`BALANCE_AT_FLOOR`)

**Equation.** `BALANCE_AT_FLOOR = (1 + exp(-M)) / 3` = 0.333333

**What it means.** The floor expressed as a restore balance (1 + floor)/3.


<a id="law-balance-at-coin-flip"></a>
#### Balance of a sudden write (`BALANCE_AT_COIN_FLIP`)

**Equation.** `BALANCE_AT_COIN_FLIP = 2 / 3` = 0.666667

**What it means.** 2/3: one restore per loss, equal odds; the balance of the upper fixed point.


<a id="law-pump-ceiling"></a>
#### Pump ceiling (`PUMP_CEILING`)

**Equation.** `PUMP_CEILING = 1 / 3` = 0.333333

**What it means.** A paid pump keeps at most a third of what it pays (1/3): the most of any ATP a driven record can hold rather than spend. It also gives the person's sixth (PERSON_SHARE).


<a id="law-ceiling-eps"></a>
#### Upper fixed point (the full surface) (`CEILING_EPS`)

**Equation.** `CEILING_EPS = 1 / 2` = 0.5

**What it means.** The right end of the gauge: every identity CpG at equal odds (error 1/2), the full writing surface. Readings right of 1 mean less fidelity than the reference point, moving toward this ceiling. A tumor reads here and keeps its identity: it writes more, it does not lose who it is. On the entropy reading the full surface sits at 3.03; on the maintenance error rate at 0.5 / eps_pred(L), between 6.68 and 12.42 depending on the sample's looseness.

**Instruments that use it.** [Normalized methylation entropy at cell-identity CpGs](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01)


<a id="law-dedw-2m"></a>
#### Hold gained per extra kick of push (`DEDW_2M`)

**Equation.** `DEDW_2M = 1 / W - ((1 - exp(-W) - W * exp(-W)) / W ** 2) / (1 - (1 - exp(-W)) / W)` = 0.0232931

**What it means.** Slope of the maintenance odds at the operating push: how much retention energy one more kick buys.

**Instruments that use it.** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)


<a id="law-de-dc"></a>
#### Hold gained per extra ATP (`DE_DC`)

**Equation.** `DE_DC = M * DEDW_2M` = 0.487769

**What it means.** Retention energy gained per extra ATP of push at the operating point (about 0.49 kT per ATP).

**Instruments that use it.** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)


<a id="law-drive-coef"></a>
#### ATP equivalents lost per e-fold of domain looseness (`DRIVE_COEF`)

**Equation.** `DRIVE_COEF = Q_CELL / DE_DC` = 0.715238

**What it means.** How many ATP equivalents of push a site loses for each e-fold of looseness in its domain, per unit of (1 - L).

**Instruments that use it.** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)


<a id="law-l-star"></a>
#### Reference domain looseness (1/e) (`L_STAR`)

**Equation.** `L_STAR = exp(-1)` = 0.367879

**What it means.** The looseness at which a site holds exactly the reference retention energy; the stationary point of the looseness term. Nothing fitted.

**Instruments that use it.** [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11); [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22)

**Readings that use it.** Domain intercept


<a id="law-lnd-level"></a>
#### Reference de novo selectivity (before the cell's own amount) (`LND_LEVEL`)

**Equation.** `LND_LEVEL = log(G_OVER_F) + 1` = 4.06585

**What it means.** ln D at the reference looseness: the writer's (DNMT3A/B) one-step selection against writing an unmethylated CpG, E_hold + 1, before the cell's own unmethylated-side amount.

**Instruments that use it.** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Methylation state per CpG (methylated / unmethylated / intermediate)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02); [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Platform calibration line (offset and gain of methylation levels)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07); [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03); [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08)

**Readings that use it.** [De novo score vs the cell type's reference D (sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)


### The law functions the instruments call


<a id="law-a-control-free"></a>
#### Maintenance error rate on the law (control-free) (`A_CONTROL_FREE`)

**Equation.** `A_CONTROL_FREE(RATE, EPS) = RATE / (ATLAS_TERM_LAW * EPS)`

**What it means.** The sample's maintenance error divided by the law's own error at its layout, after the laboratory's term. 1 = the reference point; no control samples.

**Instruments that use it.** [Laboratory term (instrument calibration to the law)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01)

**Readings that use it.** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Maintenance error rate at methylated CpGs (observed / law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01)


<a id="law-coins-of-push"></a>
#### ATP equivalents per restore from the push (`COINS_OF_PUSH`)

**Equation.** `COINS_OF_PUSH(X) = X / M`

**What it means.** Converts a push in kicks into ATP equivalents per restore (push / M).

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [ATP cost per restore (ATP equivalents paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)

**Readings that use it.** [ATP cost per restore (energy per error correction)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)


<a id="law-drive-slope"></a>
#### Push lost per e-fold of looseness at a sample's L (`DRIVE_SLOPE`)

**Equation.** `DRIVE_SLOPE(L) = -DRIVE_COEF * (1 - L)`

**What it means.** -DRIVE_COEF (1 - L): how a sample's maintenance push falls with domain looseness.

**Instruments that use it.** [Push lost per e-fold of domain looseness (drive slope)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)


<a id="law-eps-domain"></a>
#### Reference maintenance error at one CpG (`EPS_DOMAIN`)

**Equation.** `EPS_DOMAIN(X, LS) = 1 / (1 + exp(E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)))`

**What it means.** The law's error at a methylated CpG whose domain has looseness x, in a cell of PMD fraction L. Looser domains hold less; cells with larger PMD fractions feel it less. This makes every cell type's reference methylome from M and its layout.

**Instruments that use it.** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02); [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15); [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04); [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11); [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19); [Atlas dictionary (one entry per cell type)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25); [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13); [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20); [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21); [Nucleosome positioning sharpness by domain (fuzziness)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24); [Unmethylated runs where every cell type is methylated (loss side of score first)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28); [Maintenance error rate at methylated CpGs (observed over the law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Error in firm vs loose (intermediate) tiles](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13); [Whole-sample maintenance error in a mixture](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18); [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20); [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03); [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04); [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05); [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08); [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12); [Overdispersion of maintenance error between regions](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03); [Differentially methylated blocks (genome globe; on X/Y separately)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05); [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16); [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02); [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)

**Readings that use it.** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Maintenance error rate at methylated CpGs (observed / law)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03); [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04); [Bhattacharyya coefficient (power-factor reading)](handbook/HB_4_5_the_information_sphere.md#row-f05)


<a id="law-e-domain"></a>
#### Reference retention energy at one CpG (`E_DOMAIN`)

**Equation.** `E_DOMAIN(X, LS) = E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)`

**What it means.** E_hold - Q_cell (1 - L) ln(x / l*): the hold at a site of domain looseness x in a cell of PMD fraction L.

**Instruments that use it.** [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23); [Loss over-dispersion across molecules](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10); [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17); [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20); [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)

**Readings that use it.** Domain intercept


<a id="law-e-of-eps"></a>
#### Retention energy from an observed error (`E_OF_EPS`)

**Equation.** `E_OF_EPS(EPS) = log((1 - EPS) / EPS)`

**What it means.** ln((1 - eps)/eps): reads an observed maintenance error as energy held, in kT.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Retention energy per CpG (map, kT)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20)

**Readings that use it.** [Retention energy per methylated CpG](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04)


<a id="law-kappa-of"></a>
#### Response of the unmethylated side (`KAPPA_OF`)

**Equation.** `KAPPA_OF(E, T) = (1 - E) + T`

**What it means.** (1 - e) + t, from the TET share of losses e and the strays' traffic t.

**Instruments that use it.** [Atlas column calibration flag](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17); [Law fingerprint per library](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04); [Active demethylation share (TET share of losses, e)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05); [Stray-traffic power (t)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06)


<a id="law-lnd-at-lstar"></a>
#### De novo selectivity at the reference looseness (`LND_AT_LSTAR`)

**Equation.** `LND_AT_LSTAR(A, NB) = A - NB * log(L_STAR)`

**What it means.** ln D at l* = 1/e for a sample with unmethylated-side amount n_b.

**Instruments that use it.** [Writer selectivity (odds against writing an unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02)

**Readings that use it.** [Writer selectivity (odds against writing a unmethylated site)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02)


<a id="law-lnd-domain"></a>
#### De novo selectivity at one CpG (`LND_DOMAIN`)

**Equation.** `LND_DOMAIN(X, L, KAPPA) = LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))`

**What it means.** ln D at a site of domain looseness x: the writer's selection against strays there.

**Instruments that use it.** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20); [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08); [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16); [noob background and dye-bias calibration; SNP-probe array noise read](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02); [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)


<a id="law-lnd-law"></a>
#### The law's de novo selectivity for a sample (`LND_LAW`)

**Equation.** `LND_LAW(NB, L, LREF) = LND_LEVEL + NB + log((1 - LREF) / (1 - L))`

**What it means.** The reference ln D for this sample from its own unmethylated-side amount and its PMD fraction against its cell type's layout. The de novo score is the distance from it.

**Instruments that use it.** [Genetic sex from the molecules](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02); [Laboratory-term calibration of the held-CpG methylation level](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04); [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)

**Readings that use it.** [De novo score vs the cell type's reference D (sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)


<a id="law-lnd-shift"></a>
#### Shift of selectivity with PMD fraction (`LND_SHIFT`)

**Equation.** `LND_SHIFT(L, LREF) = log((1 - LREF) / (1 - L))`

**What it means.** ln((1 - L_ref)/(1 - L)): more PMD region concentrates the same budget on fewer firm sites; coefficient 1, derived.

**Instruments that use it.** [Anomalous read detection, then tissue of origin (score first, identify after)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15); [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03); [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11)

**Readings that use it.** [De novo score vs the cell type's reference D (sigma)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)


<a id="law-lstar-of-e0"></a>
#### Domain intercept from a sample's line (`LSTAR_OF_E0`)

**Equation.** `LSTAR_OF_E0(E0, LS) = exp((E0 - E_HOLD) / (Q_CELL * (1 - LS)))`

**What it means.** Reads the reference looseness back from a sample's own intercept (a check that l* = 1/e).


<a id="law-nb-bare"></a>
#### Unmethylated-side amount (`NB_BARE`)

**Equation.** `NB_BARE(KAPPA, L) = KAPPA * Q_CELL * (1 - L)`

**What it means.** kappa Q_cell (1 - L): how strongly a cell's unmethylated side answers domain looseness.

**Instruments that use it.** [Reference methylation level per CpG](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03); [Atlas dictionary (one entry per cell type)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25); [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04); [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08); [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)


<a id="law-n-held"></a>
#### Methylated-side amount (`N_HELD`)

**Equation.** `N_HELD(L) = Q_CELL * (1 - L)`

**What it means.** Q_cell (1 - L): the strength of the domain term on the methylated side at PMD fraction L.

**Instruments that use it.** [Borrowed noise for thin cells](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Cell-type consistency check (law fingerprint check)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20); [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08); [Run lengths of consecutive losses (processive vs distributive)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12); [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)

**Readings that use it.** Domain intercept


<a id="law-odds-of-push"></a>
#### Maintenance odds from a push (`ODDS_OF_PUSH`)

**Equation.** `ODDS_OF_PUSH(X) = (X / 2) / (1 - (1 - exp(-X)) / X)`

**What it means.** Restore-to-loss odds of a constant paid push x (first passage); at x = 2M it gives the reference odds.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [ATP cost per restore (ATP equivalents paid per mark restored)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)

**Readings that use it.** [ATP cost per restore (energy per error correction)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)


<a id="law-phi-of-odds"></a>
#### Efficiency from observed odds (`PHI_OF_ODDS`)

**Equation.** `PHI_OF_ODDS(ODDS) = log(ODDS) / M`

**What it means.** ln(odds) / M: the share of each ATP a sample delivers as hold.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [Thermodynamic efficiency of the methylation hold (phi)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05)

**Readings that use it.** [Thermodynamic efficiency (share of ATP kept as hold)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05)


<a id="law-q-bare"></a>
#### Restore balance of the unmethylated side (`Q_BARE`)

**Equation.** `Q_BARE(NB) = (1 + exp(-LND_LEVEL - NB)) / 3`

**What it means.** (1 + 1/D)/3 for the unmethylated record.

**Instruments that use it.** [Restore balance of the unmethylated record](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08)


<a id="law-stray-domain"></a>
#### Reference de novo stray level at one CpG (`STRAY_DOMAIN`)

**Equation.** `STRAY_DOMAIN(X, L, KAPPA) = 1 / (1 + exp(LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))))`

**What it means.** 1/(1 + D) at an unmethylated CpG of domain looseness x in a cell of PMD fraction L: the expected rate of de novo marks where the cell keeps CpGs unmethylated. More strays than this is less fidelity (right of 1).

**Instruments that use it.** [CpG-density standardization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15); [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21); [Array dye bias, background and probe-type normalization](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22); [PMDs and HMDs (loose and highly methylated domains)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11); [Array probe coverage](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Per-cell reference](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19); [Atlas dictionary (one entry per cell type)](handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25); [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13); [Per-cell de novo methylation rate in a mixture (bare score per cell)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17); [Sporadic de novo errors versus coordinated methylation blocks on one read](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18); [Unknown cell type (reference-free deconvolution catch-all column)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21); [Identification preparation (masks, calibration line and read-half noise before the call)](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [Stray writing rate at unmethylated CpGs (1/(1+D))](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Response of the unmethylated side to domain looseness (kappa)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04); [Stray hypermethylation at never-marked CpG islands (array and off-array)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07); [PMD fraction (loose share L)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Late- vs early-replication hypomethylation](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17); [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03); [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04); [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](handbook/HB_4_5_the_information_sphere.md#row-f05); [Information Sphere readings per tissue family (Jobs)](handbook/HB_4_5_the_information_sphere.md#row-f08); [Distance between methylation states (Fisher-Rao, Bhattacharyya)](handbook/HB_4_5_the_information_sphere.md#row-t12); [Large-scale tilt of the departure map (monopole, dipole)](handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16); [Array globe of per-CpG departure from atlas](handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09)

**Readings that use it.** [Methylation-level deconvolution with physics-based reference channels](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13); [Per-cell de novo methylation rate in a mixture](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17); [De novo methylation rate at unmethylated CpGs (stray writing)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Distance to maximum entropy (headroom)](handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Angle to the law's predicted state, and its alarm over the counting floor](handbook/HB_4_5_the_information_sphere.md#row-f03); [State fidelity to the law (cos^2)](handbook/HB_4_5_the_information_sphere.md#row-f04); [Bhattacharyya coefficient (power-factor reading)](handbook/HB_4_5_the_information_sphere.md#row-f05)


<a id="law-eps-lab"></a>
#### Steady-state maintenance error as a laboratory reads it (`EPS_LAB`)

**Equation.** `EPS_LAB(EPS) = ATLAS_TERM_LAW * EPS`

**What it means.** T x eps: the law's steady-state maintenance error multiplied by the laboratory's term, the rate a sample from that laboratory shows at the reference point. The term is measured once, on held molecules, so it enters only there; the expected methylation level at a held CpG uses it.


<a id="law-operating-halfwidth"></a>
#### Normal operating range (`OPERATING_HALFWIDTH`)

**Equation.** `OPERATING_HALFWIDTH(SE, W) = 2 * exp(0.5 * log(SE ** 2 + W ** 2))`

**What it means.** How the middle band is set. Around 1 the normal operating range has two parts, combined as metrology combines uncertainties (GUM, coverage k = 2): the sample's own metering uncertainty SE, derived from its own counts and its own scatter, and the person-to-person width W, measured once. Half-width = 2 sqrt(SE^2 + W^2) in ln. For a well-read sample (SE 0.011) on the maintenance side that is 0.083 in ln, about +/- 9 %. A reading beyond it is an exceedance: re-checked and monitored, never a diagnosis.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [The restore balance on a candidate cell's own molecules](handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37)


<a id="law-within-person-halfwidth"></a>
#### Half-width of a reading against the same person (`WITHIN_PERSON_HALFWIDTH`)

**Equation.** `WITHIN_PERSON_HALFWIDTH(SE, W, K) = 2 * exp(0.5 * log(SE ** 2 + (1 - PERSON_SHARE) * W ** 2 * (1 + 1 / K)))`

**What it means.** The band when a person is compared with themself: one cell against the person's own K other cells, or a later sample against an earlier one (K = 1). The person's sixth cancels, so only the remaining five sixths of the person width enter: 2 sqrt(SE^2 + (5/6) W^2 (1 + 1/K)).

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25); [Within-person change between two samples](handbook/HB_5_validation.md#row-i01)


<a id="law-shared-offset-halfwidth"></a>
#### Half-width of the mean of a sample's cells around 1 (`SHARED_OFFSET_HALFWIDTH`)

**Equation.** `SHARED_OFFSET_HALFWIDTH(SE, W, K) = 2 * exp(0.5 * log(SE ** 2 + PERSON_SHARE * W ** 2 + (1 - PERSON_SHARE) * W ** 2 / K))`

**What it means.** The band for the mean of all K cells of one sample around 1: 2 sqrt(SE^2 + W^2/6 + (5/6) W^2 / K). When every cell moves together beyond it, the cause is the laboratory, the handling or the whole person rather than one organ.

**Instruments that use it.** [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25)



[Back to contents](#contents)
