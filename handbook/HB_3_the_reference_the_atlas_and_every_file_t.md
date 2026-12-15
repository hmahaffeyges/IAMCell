[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)



<a id="part-3"></a>
# 3. The reference: the atlas and every file the chain reads

<a id="sec-atlas"></a>
## 3.1 The atlases and their tools: Atlas_IAMCell v3 (sequencing) and IAM-Atlas v2.1 (arrays)

The references the chain reads identity from. Sequencing: Atlas_IAMCell v3, 74 cell types at 28.2 million CpGs, the law's level at every CpG, noise maps, markers, domains and masks. Arrays: IAM-Atlas v2.1, 79 cell types at 813,951 array sites, every value a posterior with its range, its donor spread and its convergence certificate (rows AV01-AV10).

| Row | Question | Basis |
|---|---|---|
| [Per-CpG methylation level, atlas layout (74 cell types)](#row-at01) | At a given CpG, what fraction of reads call methylation in each reference cell type, once library purity is cleaned? | MEASURED |
| [Methylation state per CpG (methylated / unmethylated / intermediate)](#row-at02) | For a given CpG in a given cell, does the pooled bisulfite methylation call best fit the held (methylated), bare (unmethylated), or loose (intermediate) state of IAM's Law, or is there not enough signal to call it at all? | DERIVED |
| [Reference methylation level per CpG](#row-at03) | What methylation level should this CpG read at its reference point, without averaging a control cohort? | DERIVED |
| [Laboratory-term calibration of the held-CpG methylation level](#row-at04) | What is the methylation level at held (maintenance-methylated) CpGs once this laboratory's own instrument term is corrected out, so the reading sits against the law's named reference term instead of an averaged control? | MEASURED BY ROLE |
| [Biological variability per CpG (donor-to-donor)](#row-at05) | At a given CpG, how much does the methylation fraction (beta value) genuinely differ from donor to donor, once ordinary read-sampling noise from bisulfite sequencing has been subtracted out? | MEASURED |
| [Read-half noise per CpG (counting)](#row-at06) | At a given CpG, how much of the scatter between two random halves of a library's reads is just the counting noise expected from finite read depth, rather than a real biological difference in methylation calls? | MEASURED BY ROLE |
| [Borrowed noise for thin cells](#row-at07) | When a cell type is too sparsely represented in the atlas to split into two halves and measure its own operating-range width, what noise level should be assigned to it, borrowed from better-sampled cell types that share its class, its methylation-level decile, and its genomic region (PMD vs non-PMD)? | MEASURED BY ROLE |
| [Covariance of person differences along the genome](#row-at08) | How far along the genome does the correlation between people's deviations from the reference level persist — are nearby CpGs' person-to-person differences correlated, or does each site behave independently? | MEASURED |
| [Marker informativeness per CpG (brilliance)](#row-at09) | How well does this CpG tell one cell type from all the others at this depth? | STATISTICS |
| [Cell-type-specific markers (identifiers)](#row-at10) | Which CpGs belong to exactly one cell type? | MEASURED |
| [PMDs and HMDs (loose and highly methylated domains)](#row-at11) | Where are each cell type's partially methylated domains? | DERIVED |
| [Unmethylated regions and DNA methylation valleys (unmethylated runs)](#row-at12) | Where does each cell type keep stretches of CpGs unmethylated? | DERIVED |
| [Genomic region (CpG island context)](#row-at13) | For a given CpG, what island-relative region does it sit in, and does it belong to the every-cell-bare reference set used for the plasma background template? | MEASURED BY ROLE |
| [Array probe coverage](#row-at14) | Which CpG sites can a given array platform (HM450K or EPIC) actually report, and which law readings fall outside what that platform can see? | MEASURED |
| [Fragment-length windows](#row-at15) | Which CpGs can one plasma fragment carry together? | ESTABLISHED |
| [Masks](#row-at16) | Which CpGs must be set aside before reading? | RULE |
| [Problematic regions set aside (ENCODE Blacklist v2)](#row-at29) | Which parts of the genome give readings that come from the sequencing itself rather than from the cell's methylation, and must be left out before any reading? | RULE |
| [Plasma background](#row-at17) | How much de novo-like signal does plasma carry where every cell type is unmethylated? | DERIVED |
| [Per-cell reference](#row-at19) | What does every other cell look like at one cell's unique runs? | DERIVED |
| [Laboratory-split map](#row-at20) | Does one laboratory read the same cell differently from another at particular CpGs? | MEASURED BY ROLE |
| [Simulation set (synthetic plasma)](#row-at21) | Does the chain recover known shares and scores? | STATISTICS |
| [Packaging and deposit](#row-at23) | In what file layout and verification scheme are the atlas's per-CpG layers and reference manifest packaged and deposited so that every downstream product can be rebuilt and checked? | RULE |
| [Constitutively methylated background](#row-at24) | Which CpGs are methylated in every cell type? | DERIVED |
| [Atlas dictionary (one entry per cell type)](#row-at25) | What is each cell type's layout and nearest relatives? | MEASURED |
| [Law fingerprint per library](#row-at26) | What does the law read in each reference library? | DERIVED |
| [Signal stacking with brilliance weights](#row-at27) | How much of cell X is present, adding up all its markers? | DERIVED |
| [Fragment channel: size, footprint, fuzziness](#row-at28) | What do cfDNA fragment lengths and positions say about each domain? | MEASURED |
| [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](#row-t01) | What is each cell type's level at each array CpG, with its interval? | STATISTICS |
| [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](#row-av01) | What is the methylation level of each of 79 purified cell types at each of 813,951 array sites, read across laboratories and platforms as one reference? | MEASURED |
| [IAM-Atlas v2.1: the 95 % range of every reference value](#row-av02) | How well is each reference value known? | STATISTICS |
| [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](#row-av03) | At each site and cell, how much does a new person's cell vary around the reference value? | MEASURED |
| [IAM-Atlas v2.1: convergence certificate and observation count at every value](#row-av04) | Did the sampler settle at this value, and how many observations stand behind it? | STATISTICS |
| [IAM-Atlas v2.1: the site table and its genome keys](#row-av05) | Which CpG does each atlas site measure, on hg19, on GRCh38 and in the sequencing numbering? | RULE |
| [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](#row-av06) | Where does each atlas site sit on the equal-area sphere the array Globe draws? | RULE |
| [IAM-Atlas v2.1: sex-chromosome sites](#row-av07) | Which atlas sites and array probes lie on chrX and chrY? | RULE |
| [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](#row-av08) | How does an atlas level on arrays map to the sequencing scale, as a straight line? | MEASURED |
| [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](#row-av09) | What range do reference sequencing samples read on the CpG-island and domain readings? | MEASURED |
| [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](#row-av10) | Where on the genome is each cell's reference value well known, and where is it not? | STATISTICS |

<a id="row-at01"></a>
### Per-CpG methylation level, atlas layout (74 cell types)

**Basis:** MEASURED

**Read against.** CALIBRATION: Purity-cleaned library counts from a specific curated reference cell-type collection, a measured calibration cut, not law-derived.

**Question.** At a given CpG, what fraction of reads call methylation in each reference cell type, once library purity is cleaned?

**Purpose.** This is the atlas itself: the per-CpG methylation level of each of 74 reference cell types after library-purity cleaning. It supplies the addresses on which every cell in a cfDNA sample is identified by deconvolution and then read on IAM's Law.

**Equation.** `level_c,i = m_c,i / n_c,i`

**What it does.** This is the atlas itself: the per-CpG, per-cell-type methylation calls that give the Globe its addresses, cell type by cell type, CpG by CpG. It is the layout the law is read on, not a law output — the loose share and domain looseness used downstream come from this table, and the deconvolution reference draws directly on it. Megakaryocytes sit here as an ordinary column because they are a large component of cfDNA and were previously splitting their signal across four other columns.

**IAM's Law used.** none: this is the identity layout the law is read against (atlas counts), not a quantity the law computes; M, the derived reference levels, and domain looseness per cell type are read from this layout, not generated by it

**How it works.** One pass reads every atlas library's per-CpG files (wgbstools .beta, methylated and covered counts per CpG; megakaryocytes from a 16-bit .lbeta) across all 28,217,448 CpGs of the hg19 numbering, in blocks of 1,000,000. For each of the 74 cell types it sums the methylated calls m and total calls n over the libraries marked use = 1 in the library list (177 libraries listed, 170 used), keeps donor halves A and B separate for the noise maps, and stores the level m/n at single-CpG resolution with m and n (capped at 65,534) as the atlas's m and n layers. The same pass writes the law class per CpG and the identifiers. Output: flat block files (m, n, d1, c1, sigma2, cls per cell) and, after packaging, one Parquet file per layer and chromosome. No law piece is used to make the level; it is the layout the law is read on.

**Why it is built this way.** The level is kept as counts, not as a rounded fraction, so every consumer can compute its own counting uncertainty and the law's readings can be made on calls rather than on averages. Libraries are pooled by cell type because the atlas column is the reference for identifying that cell; donors are kept apart as halves so that person-to-person spread can be measured rather than assumed. Purity screening matters because an impure library pulls a column toward its contaminant, and that offset would then appear as a departure from the law in every cell read against it. Megakaryocytes are an ordinary column because plasma carries their DNA, and without a column their share would be distributed over the wrong cells.

**How it was tested.** W1 in wire_checks.py checks that a synthetic atlas folder is read through its manifest, that a slice returns the planted rows, and that a one-bit change in a file is refused; this protects the level layer as read by the chain. No planted check yet covers the one-pass summation itself (pooling halves and libraries into m and n); a check that sums a small set of synthetic .beta files and compares with brute force would cover this. The completion builder's per-cell known answer (held and unmethylated median ratios against the law) is a check on the layer's use, not on its construction.

**How to change or replicate it.** The library list (gsm, cell, half, purity, condition, use, flag) is the input to change: set use or add a library in the build's library table (onepass_libs_v3.csv in the atlas build code). Re-run the one-pass builder (atlas_onepass.py, block by block), then every builder that reads its flat blocks: the domain builder (atlas_domains.py), the completion builder (atlas_complete.py), the read-half noise builder (noisemap2.py), the per-cell reference (percell_ref_build.py), the dictionary (atlas_dictionary.py) and packaging (atlas_package.py), and publish a new manifest. Every stage that reads the atlas through stage_iamcell_atlas will refuse the old files once the manifest changes.

**What is new against the field.** The per-CpG levels come from the published human methylation atlas of Loyfer et al. (Nature 2023), credited as the source library set; per-CpG pooled levels by cell type are what that atlas and its tools already provide. This row adds the reorganization around IAM's Law: the counts are kept so that every level can be read as calls against the law's derived levels, the donor halves are carried for the noise maps, a megakaryocyte column is added, and every file is manifest-checked. The level itself is the same quantity the field uses.

**In power-system terms.** *network model (each element's nameplate parameters)* (same job). The network model holds every element's parameters, the reference every reading is solved against. The atlas holds each of 74 cell types' level at every CpG, the addresses on which every cell in a sample is identified before it is read on the law.

**Other inputs.** Purity threshold >= 0.85, except 16 of the 170 used libraries (lowest 0.723) kept for a third donor or added for identification, flagged; 18 additional libraries added to the base atlas; Loyfer et al. Nature 2023 atlas (39 cell types, 205 libraries) as the source library set; megakaryocytes are an ordinary column of the atlas (one of the 74 types; a thin pool of 3 donors, purity noted), used mainly for identification.

**Why it is measured, not derived.** This is raw bisulfite-sequencing count data (methylated and total reads per CpG per cell type) pooled from a specific library set with a specific purity cut; it is a fact of the sample and the laboratory's library collection, not something IAM's Law predicts — the law reads reference levels and domain looseness off this layout, it does not generate the counts.

**In the chain.** the atlas build code (published with the atlas)

**Credit.** Loyfer et al. Nature 2023 atlas (39 cell types, 205 libraries): levels per CpG

**Beware.** Libraries below purity 0.85 are excluded. A downstream coefficient is set by library purity rather than by the choice of library list, so purity must be checked before any library is added. The megakaryocyte column is a thin pool of single cells from 3 donors.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at02"></a>
### Methylation state per CpG (methylated / unmethylated / intermediate)

**Basis:** DERIVED

**Read against.** DERIVED: the law's three states per CpG: held 1 - eps, unmethylated 1/(1+D), loose 1/2, chosen by likelihood (the field cuts at 0.2/0.8)

**Question.** For a given CpG in a given cell, does the pooled bisulfite methylation call best fit the held (methylated), bare (unmethylated), or loose (intermediate) state of IAM's Law, or is there not enough signal to call it at all?

**Purpose.** Sorts every CpG in every reference cell into the law's three states (methylated and held, unmethylated, or loose) by comparing the read counts with the law's fixed levels, so that no cutoff is fitted per class. Every per-cell score, deconvolution and summary downstream is built on this call.

**Equation.** `LL_s(m,n) = m*ln(p_s) + (n-m)*ln(1-p_s), for s in {held, bare, loose}; p_held = 1 - EPS_LAW = 0.95546; p_bare = P_B = 1/(1+D), D = exp(LND_LEVEL), P_B = 0.016859; p_loose = 1/2; state = argmax_s LL_s(m,n) if [max(LL_s) - second_best(LL_s) >= 3 nats] and n >= 10; else state = unclassed`

**What it does.** Each CpG in each cell is sorted into the law's three states - maintenance-held methylation sitting at the steady-state maintenance error level, bare (unmethylated) carrying the writer's one-step selection error, or loose (intermediate, unresolved) - by comparing the binomial likelihood of the pooled methylated/unmethylated read counts against each of the three fixed levels rather than fitting a class-specific cutoff. This per-CpG call is the atlas's basic unit: every downstream per-cell scoring, deconvolution of mixed cfDNA, and entropy- or epipolymorphism-style summary is built on top of it, and CpGs with too little pooled depth or too close a contest between classes are left unclassed instead of forced into one.

**IAM's Law used.** Calls **The coin in thermal kicks** (`M`); **Restores per loss (maintenance odds)** (`G_OVER_F`); **Reference maintenance error per methylated CpG** (`EPS_LAW`); **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`).

**How it works.** For every CpG and every cell type, the one-pass builder takes the cell's pooled calls (m methylated of n) and computes the binomial log-likelihood m ln p + (n - m) ln(1 - p) at three fixed levels set by IAM's Law: held at 1 - EPS_LAW = 0.95546, unmethylated at the stray rate 1/(1 + D) with ln D = LND_LEVEL, giving 0.016859, and loose at the coin flip 1/2. The state with the highest likelihood is kept only if it beats the next by at least 3 nats and n is at least 10; otherwise the CpG is unclassed for that cell. Output: the cls layer (0 unclassed, 1 held, 2 unmethylated, 3 loose), one value per CpG per cell. Law pieces: M, G_OVER_F, EPS_LAW, LND_LEVEL, CEILING_EPS.

**Why it is built this way.** The three levels are the law's own states, so no cutoff is fitted to the data: held at the reference steady-state maintenance error derived from M through the slow-write rule, unmethylated at the writer's selection step D derived from M, loose at the full surface where a site is a coin flip. Fixed cutoffs such as 0.2 and 0.8 put a site in a class by its level alone, ignoring how many calls support it; a likelihood margin in nats treats a CpG with 12 calls and one with 200 calls on the same footing of evidence. The 3-nat margin and the 10-call minimum are measurement choices: below them the class is left open rather than forced, so a thin or ambiguous CpG cannot create a false identifier or a false domain.

**How it was tested.** W_IDENT_LAYOUT in wire_checks_ident.py checks that each planted class is read back exactly through the manifest-checked atlas reader. No planted check yet covers the classifier itself (synthetic calls drawn at each of the three levels, recovered at the stated rate, and unclassed when the margin is not met). The run summary reports per cell the count of held, unmethylated, loose and unclassed CpGs per block, which is a record, not a known-answer test.

**How to change or replicate it.** The three levels come from the law module (EPS_LAW and LND_LEVEL). The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun. In the build they are passed to the one-pass builder (atlas_onepass.py) as its EPS and PB arguments, and the margin (MARGIN = 3.0 nats) and minimum calls (MINN = 10) are constants at the top of that file. Any change requires re-running the one-pass builder and everything downstream of the class layer: domains and runs, completion (law level, masks, identifiers), the per-cell reference, the dictionary, packaging and the manifest.

**What is new against the field.** Calling a CpG's methylation status from its read counts with a binomial model is established: the binomial method and binomial-mixture classifiers (the methylation status calling procedure in Bioinformatics 2014; Bis-class) assign methylated or unmethylated status per site, and segmentation tools use fixed level cutoffs. What this row adds: the class levels are not estimated from the data but fixed by the Law from the coin M, computed in stage_law_constants.py from the Law's measured inputs; a third state is the full surface at 1/2, and a CpG is classed only by a likelihood margin in nats. No prior use of physically derived class levels has been found.

**In power-system terms.** *double-point status indication (open, closed, intermediate)* (same job). A switch reports open, closed or intermediate from two contacts, and the status is determined against fixed definitions. Each CpG in each cell is placed in one of three states (held, unmethylated, loose) by likelihood at fixed levels defined in stage_law_constants.py, with no cutoff fitted.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.5 (The slow-write rule: how much a paid restore holds); 1e.6 (The reference point: the maintained hold, from M alone); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Beware.** CpGs with fewer than 10 pooled reads, or without a 3-nat margin between states, are left unclassed, so low-depth regions lose coverage. Allele-specific and imprinted sites sit near one half and call loose unless they are masked first.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at03"></a>
### Reference methylation level per CpG

**Basis:** DERIVED

**Read against.** DERIVED: Level derived from EPS_DOMAIN hold/bare physics equations (eps, D(x)), not cohort control mean.

**Question.** What methylation level should this CpG read at its reference point, without averaging a control cohort?

**Purpose.** Gives the methylation level each CpG should read at its reference point, computed from the cost of a hold and the domain looseness around the CpG rather than from a control cohort's mean, so that a single plasma or tissue read can be placed against its own reference level.

**Equation.** `held: p_held(x) = 1 - eps(x,L); eps(x,L) = 1 / (1 + exp(E_HOLD - Q_CELL*(1-L)*ln(x/L_STAR))) [EPS_DOMAIN]. bare: p_bare(x) = 1 / (1 + D(x)); ln D(x) = LND_LEVEL + n_b - n_b*ln(x/L_STAR), n_b = KAPPA*Q_CELL*(1-L) [LND_LEVEL, NB_BARE]. loose: measured layout share, not computed from the law.`

**What it does.** For both maintenance methylation by DNMT1 and de novo methylation by DNMT3A/B, this row gives the CpG's expected methylation fraction straight from the hold-and-write physics (ATP cost of a hold, domain looseness) rather than from a cohort's mean bisulfite-sequencing signal. That means a single plasma or tissue CpG read can be scored against its own physical reference level with no control panel at all. The atlas layout still supplies the addressing of which CpGs are held, bare or loose; the law supplies what level each should sit at.

**IAM's Law used.** Calls **Retention energy of a methylated CpG** (`E_HOLD`); **Restore balance (held plus lost)** (`Q_CELL`); **Reference domain looseness (1/e)** (`L_STAR`); **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Unmethylated-side amount** (`NB_BARE`).

**How it works.** The completion builder computes, for every CpG and every cell type, the level the law sets there. At a held CpG it uses EPS_DOMAIN: the steady-state maintenance error 1/(1 + exp(E_HOLD - Q_CELL (1 - L) ln(x / L_STAR))), where x is the cell's domain looseness at that CpG (the share of loose CpGs within 125 kb) and L is the cell's loose share; the level is 1 minus that error. At an unmethylated CpG it uses the stray level 1/(1 + D), ln D = LND_LEVEL + n_b - n_b ln(x / L_STAR), with n_b = kappa Q_CELL (1 - L) (NB_BARE). Loose and unclassed CpGs keep the measured level as layout. L and kappa come from the measured unmethylated-side reference per cell; cells without them take L from their classed loose share and the pooled kappa, flagged. Output: the law_level layer, one value per CpG per cell.

**Why it is built this way.** A reference level taken from a control cohort's mean moves with the choice of controls and has no zero. The law's level is fixed by the cost of a hold (E_HOLD from M), by the restore balance per restore (Q_CELL), and by the domain the CpG sits in: a held CpG in a looser domain is held with less energy, by the amount Q_CELL (1 - L) per e-fold of looseness, so its reference error rises. The domain intercept l* = 1/e is the stationary point of the looseness term, so at x = 1/e the domain term vanishes and the level is the reference hold. The loose level is left measured because the law does not set where a cell keeps its loose sites; that is layout. The result lets one read be placed against its own reference with no panel.

**How it was tested.** W_LAWREF in wire_checks_lawref.py compares, on the same planted mixtures, identification using the law-level reference against the measured-level reference (coverage of planted shares and detection of zero shares, k = 2); W_LAWREF_MAIN checks that the main Deconvolver's held and unmethylated levels equal the law channel's values exactly and its loose levels equal the measured values. The completion builder reports a known answer per cell (median held and unmethylated ratios of measured to law level on held molecules). No planted check yet covers the builder's own law_level arithmetic against stage_law_constants.py.

**How to change or replicate it.** The law pieces (E_HOLD, Q_CELL, L_STAR, LND_LEVEL and the functions EPS_DOMAIN, NB_BARE) are constants computed from the law's measured inputs and are kept in stage_law_constants.py; the completion builder loads that module file directly. Each cell's L and kappa come from the unmethylated-side reference and the dictionary. A change to either means re-running atlas_complete.py (function law_level) and packaging, then rerunning the law-level reference check in the Deconvolver (stage_deconv_tools.law_reference_v3) with W_LAWREF and W_LAWREF_MAIN.

**What is new against the field.** The reference level at a CpG is the mean of purified reference samples (Loyfer et al. 2023; Moss et al. 2018), providing a comparison with the reference cohort. This row replaces that mean, at held and unmethylated CpGs, with a level computed from physical constants: the cost of a hold from one ATP, the restore balance, and the CpG's own domain looseness. These constants are defined in stage_law_constants.py, computed from the law's measured inputs. The atlas still supplies the layout (which CpGs are held, unmethylated or loose) and the loose levels. No planted check yet covers a physically derived per-CpG reference level.

**In power-system terms.** *scheduled value from the network model (the design operating point at each bus)* (same job). Each bus has a scheduled value computed from the engineering model, not from an average of past readings. Each CpG's reference level is computed from the cost of a hold and its domain looseness, so one sample can be placed against it.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone); 1e.7 (the restore balance of one restore, and the pump's ceiling); 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** the atlas build code (published with the atlas)

**Beware.** Reference level is defined on held molecules, which the laboratory term calibrates; on molecules every atlas cell type reads 0.96-1.19 against it. Pooled per-CpG levels of one class are a different quantity: the class boundary puts low CpGs into the held class and high ones into the unmethylated class, so a per-CpG ratio does not test the law. Cells without their own kappa use the pooled value and are flagged. No planted check yet covers the per-CpG ratio against the law. Changes to the law's constants are made in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at04"></a>
### Laboratory-term calibration of the held-CpG methylation level

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: T_lab is a measured laboratory/instrument term (ATLAS_TERM_LAW), not a law-derived reference, per basis "MEASURED BY ROLE".

**Question.** What is the methylation level at held (maintenance-methylated) CpGs once this laboratory's own instrument term is corrected out, so the reading sits against the law's named reference term instead of an averaged control?

**Purpose.** Divides each laboratory's departure from full methylation at held CpGs by that laboratory's own named term, so that readings are placed against the law's reference rather than against an averaged set of control samples, and the offset stays visible as one number per laboratory.

**Equation.** `level_cal = 1 - (1 - level) / T_lab ; T_lab = ATLAS_TERM_LAW ; applied at held CpGs`

**What it does.** Held CpGs are the maintenance-methylated sites that should sit at the reference level; any laboratory's raw reading of them carries that lab's own instrument/batch term. This row divides the lab's departure from full methylation by its named term instead of running a standard batch correction against a chosen set of control samples, so the laboratory's offset (0.911) stays visible as a named quantity rather than being averaged away. That keeps every laboratory's held-CpG readings comparable as instances measured against the law's own reference, not as deviations from an arbitrary control cohort.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **The law's de novo selectivity for a sample** (`LND_LAW`).

**How it works.** At held CpGs the calibrated level is level_cal = 1 - (1 - level) / T_lab, where T_lab is a laboratory-specific term: the departure from full methylation is divided by one number per laboratory. The term enters through the law's constants: A_CONTROL_FREE(rate, eps) = rate / (ATLAS_TERM_LAW x eps) divides every steady-state maintenance error by the term, and EPS_LAB(eps) = ATLAS_TERM_LAW x eps gives the steady-state maintenance error as read by the atlas laboratory. The constant is ATLAS_TERM_LAW = 1 on held calls (measured 0.992, 95 % 0.975 to 1.013: one library per atlas cell type, 73 types, each read as its own type on Atlas_IAMCell v3 through the counter's exact expectation on held-only molecules, every call at a CpG the cell holds; the earlier 0.919 was the ratio on all molecules, pulled down by the expectation's model of non-held calls). Earlier readings (1.109 against the per-CpG form; 0.9114 on 132 libraries) are superseded. The term is computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. level_cal itself is a formula, not a stored layer. Resolution: one term per laboratory, applied at every held CpG.

**Why it is built this way.** Every laboratory's bisulfite counter reads held molecules with its own small offset (incomplete conversion, damage, 5-hydroxymethylcytosine read as methylation). If that offset is left in, every cell read by that laboratory appears off the law by the same factor. A batch correction against control samples would remove it by averaging toward the controls, and with it any real departure the controls happen to share. Dividing by one named term keeps the law's reference point derived and the laboratory's offset visible as one number. The term is applied on the methylated side only, on held molecules, because that is where it is measured; applying a held-side term to the level side would mix two quantities.

**How it was tested.** W_EXACT in wire_checks.py checks, on molecules drawn whole on the law, that the Law Sphere and the control-free reading read 1 and that the atlas laboratory's term acts as a pure divisor. W_ATLAS_LAYERS plants the constitutive background at the law's steady-state maintenance error as the atlas laboratory reads it and recovers 1 and 1.3. The completion builder's per-cell known answer reports the median of (1 - measured level) / term over held CpGs against the law's steady-state maintenance error for every atlas cell.

**How to change or replicate it.** The term is computed from the law's measured inputs in stage_law_constants.py, where A_CONTROL_FREE and EPS_LAB carry it. A second laboratory needs its own term measured on its own libraries; the laboratory-split map measures a second laboratory's held-side ratio and is where such a term is read. After a change, rerun the completion builder's known answer, the checks W_EXACT and W_ATLAS_LAYERS, and every sample reading that divides by the term (ATLAS_TERM_LAW).

**What is new against the field.** No planted check yet covers a laboratory-term correction measured against the law's reference rather than against control samples. Correcting laboratory or batch effects is standard practice (ComBat and related methods adjust samples toward a reference set; arrays use normalization against control probes). This differs in two ways: the correction is one named number per laboratory, measured against IAM's Law rather than against control samples, and it is applied only where it is measured, on held molecules. The offset remains visible instead of being absorbed. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**In power-system terms.** *instrument transformer ratio correction factor* (same equation). One ratio correction factor per instrument transformer is applied to every reading through it. Each laboratory's departure from full methylation at held CpGs is divided by its one laboratory term, so the offset stays visible as one number per laboratory.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); n_b, the unmethylated-side amount; L_ref, the cell type's own layout PMD fraction (atlas dictionary)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.11 (D rises with the cell's loose share: one coin budget). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** T_lab is a calibration of a particular laboratory's assay/instrument and batch, not a quantity IAM's Law produces; the law supplies the reference point the held CpGs are read against, but each laboratory's own offset from that point must be measured, one term per laboratory.

**In the chain.** the atlas build code (published with the atlas)

**What it produces.** [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where); [Pixels tested](HB_6_everything_iamcell_reports.md#res-where-pixels); [Variant check of each place](HB_6_everything_iamcell_reports.md#res-where-variant-check).

**Credit.** Credited to this work; methods are documented in the sections where they are used.

**Beware.** After the single term, 45 of 57 columns sit within 10% of the law; 13 are flagged, including erythrocyte progenitors (low purity), cortical neurons (5hmC and purity), and naive CD4 and CD8 T cells (one library each). The term measured on the level side (1.046) differs from the error-side term (1.128), so the term must match the quantity being read.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at05"></a>
### Biological variability per CpG (donor-to-donor)

**Basis:** MEASURED

**Read against.** CALIBRATION: Donor-to-donor variability width is measured by methylation role (0.040 for held, 0.080 for unmethylated). Its donor share of 1/6 is derived, computed in stage_law_constants.py.

**Question.** At a given CpG, how much does the methylation fraction (beta value) genuinely differ from donor to donor, once ordinary read-sampling noise from bisulfite sequencing has been subtracted out?

**Purpose.** Measures how much the methylation level at each CpG genuinely differs from donor to donor once read-sampling noise is subtracted, which sets the width of the operating range around the law's reference level so that a real exceedance is not mistaken for person-to-person spread.

**Equation.** `d1 = (pA - pB) / 2; c1 = [pA(1-pA)/(nA-1) + pB(1-pB)/(nB-1)] / 4; sigma2 = 4 * mean(d1^2 - c1) / (1/kA + 1/kB), averaged over CpGs within +-500 bp of each other in the same segment (one CpG island, or one inter-island stretch), requiring >=3 such CpGs, left unfloored`

**What it does.** This quantifies, CpG by CpG, how much the methylation call genuinely moves from one person to another -- distinct from the sampling noise that comes from finite read depth in bisulfite sequencing. By splitting each donor into two halves and comparing their methylation fractions, the sampling-noise term can be subtracted from the raw half-difference, leaving a cleaner estimate of true donor-to-donor spread within each segment (a CpG island or the stretch between islands, the unit relevant to how PMD-type domains and maintenance methylation behave). This person-variance term is what sets how wide the normal operating range has to be around the law's reference level for that region, so that real exceedances -- e.g. from altered DNMT1/DNMT3A/B activity or TET-driven demethylation -- are not mistaken for ordinary inter-individual variability when scoring bulk or deconvolved cfDNA samples.

**IAM's Law used.** none: the reference level itself still comes from M = DG_ATP/(N_A k_B T_CELL) and the cell's layout; this row only measures the biological spread of real donors around that reference and feeds the width of the operating range (the person layer), it does not call any law function to produce its own value

**How it works.** For each cell type with donor halves (libraries assigned to half A or half B), the one-pass builder pools each half's calls at every CpG and forms the half-difference d1 = (pA - pB)/2 and its counting part c1 = [pA(1 - pA)/(nA - 1) + pB(1 - pB)/(nB - 1)]/4, using only CpGs with at least 10 reads in each half. The person variance sigma2 = 4 mean(d1^2 - c1)/(1/kA + 1/kB), with kA and kB the number of libraries (donors) in each half, is averaged over the CpGs within plus or minus 500 bp in the same segment (one CpG island, or one stretch between islands, never across an island edge or chromosome) and kept only where at least 3 CpGs contribute. It is not floored, so it is unbiased; a consumer sums d1^2 - c1 over its own unit and floors once. Output: d1, c1, sigma2 per CpG per cell.

**Why it is built this way.** The law fixes the reference point; it does not fix how much real people differ around it, which is a property of the population. To set the operating range honestly that spread must be measured, and measured without the counting noise that finite depth adds: the difference of two independent donor halves contains person differences plus counting, and subtracting the exact counting expectation leaves the person part. Segments respect island edges because islands and the stretches between them behave differently. Leaving the window unfloored avoids a positive bias: flooring each few-CpG window at zero would inflate the average. The operating range around 1 then uses this width with the person share 1/6 derived by the law, so a reading beyond it is an exceedance, not ordinary person spread.

**How it was tested.** W_PERSON in wire_checks.py checks the within-person half-widths that use the measured person width on synthetic persons (false calls between 0.02 and 0.08, planted departures called at least 0.90). W_ATLAS_LAYERS checks the noise-source record and the covariance sum factor that consume this layer. No planted check yet covers the sigma2 estimator itself (synthetic donors with a known person variance recovered within its standard error).

**How to change or replicate it.** The donor-half assignment is the half column of the build's library table; the window (WIN = 500 bp), the minimum reads per half (MINR = 10) and the minimum CpGs (3) are constants in atlas_onepass.py. A change requires rerunning the one-pass builder, followed by completion (borrowed sigma2, brilliance, covariance), packaging and the manifest. The law's constants SD_PERSON_LN_HELD and SD_PERSON_LND_BARE live in stage_law_constants.py, computed from the law's measured inputs; they are updated only if those inputs change, and the chain's checks are rerun after any change.

**What is new against the field.** Separating biological from technical variance is established: BSmooth models biological variability apart from binomial sampling, and beta-binomial methods (DSS, RADMeth, MOABS, MACAU) estimate overdispersion across replicates. Split-half differencing with the counting expectation subtracted is credited to the Planck mission's half-mission maps. This row's addition is where the width is used: it sets the operating range around the law's derived reference point, per CpG and per cell, rather than the spread of a control group around its own mean.

**In power-system terms.** *unit-to-unit variation within a class (part of the normal operating range)* (same job). Units built to one design differ slightly from one another, and that spread is part of the operating range around the design point. Donor-to-donor variation at each CpG, with counting noise removed, sets the person part of the operating range around the law's level.

**Other inputs.** Purity-cleaned donor half-pair methylation fractions pA, pB and their read depths nA, nB (>=10 reads/half, a data-format and QC requirement); segment definition at +-500 bp within one island or one inter-island stretch; minimum 3 CpGs per segment; kA, kB segment CpG counts -- all sample- and assay-derived quantities, not law constants

**Why it is measured, not derived.** this is a person-to-person biological difference -- how much true methylation level varies across real donors at a CpG -- which is a property of the sampled population, not something M = DG_ATP/(N_A k_B T) or the cell's layout can predict

**In the chain.** the atlas build code (published with the atlas)

**Credit.** Split-half noise-map differencing method credited to the Planck CMB mission; field analog is inter-individual (donor-to-donor) variability tables used in methylation studies

**Beware.** Each half needs at least 10 reads and each segment at least 3 CpGs, so low-depth regions carry no width. Donors were reconstructed from donor traits because no donor identifier exists in the source data, so the donor assignment carries that uncertainty.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at06"></a>
### Read-half noise per CpG (counting)

**Basis:** MEASURED BY ROLE

**Read against.** STATISTICS: reason: pure sampling noise expectation

**Question.** At a given CpG, how much of the scatter between two random halves of a library's reads is just the counting noise expected from finite read depth, rather than a real biological difference in methylation calls?

**Purpose.** Splits each library's reads into two random halves and compares the half-to-half difference at each CpG with the exact counting variance, so that finite-depth sampling scatter is not read as real heterogeneity, stray writing or epipolymorphism.

**Equation.** `pA, pB = methylated-call fraction in read-half A, B at a CpG (per library, pooled per cell); d2 = (pA - pB) / 2; c2 = Var(pA - pB) / 4, using the per-library hypergeometric variance as the exact counting expectation`  
*Symbols:* pA/pB = fraction of methylated calls in random read-half A/B at a CpG; d2 = the half-difference noise realization at that CpG (map 2); c2 = the hypergeometric counting-variance expectation at that CpG, i.e. the predicted noise floor; one check compares d2/c2 against the read-half maps on six pieces; another check compares d2/c2 against the counting expectation itself.

**What it does.** This builds the second of the atlas's noise maps: each library's reads are split at random into two halves (a hypergeometric draw), and the half-to-half difference in methylated-call fraction at each CpG is compared to the exact counting variance expected from that split. It separates pure read-counting noise from the signal in the first noise map, so that any downstream reading of hold strength, stray writing, or methylation entropy at a CpG is not mistaking finite-depth sampling scatter for real heterogeneity or epipolymorphism. The method is the bisulfite-sequencing analog of splitting an instrument's data into independent halves and differencing them to expose the noise floor before trusting the signal.

**IAM's Law used.** none: this is a counting-statistics null test (per-library hypergeometric variance from a random read-half split), used to remove the counting-noise component already present in noise map 1 - it is not a quantity IAM's Law produces

**How it works.** For each library and each CpG, the read-half builder splits the library's calls (m methylated of n) at random into two halves by a hypergeometric draw (half A gets n//2 calls), pools the halves over the cell type's used libraries, and forms d2 = (pA - pB)/2. Its counting expectation c2 is computed exactly from the split: the summed hypergeometric variance of each library's half, times (1/nA + 1/nB)^2/4. Blocks of 1,000,000 CpGs are written as soon as finished (d2, c2 per CpG per cell). The builder's summary reports, per cell, the mean of d2^2 over the mean of c2, which should read 1 if the counting model is right, and, where the deposited read-half maps are available, the deposited half-difference beside its own on the same CpGs.

**Why it is built this way.** This is a null map: two random halves of the same reads differ only by counting, so any excess over the exact counting expectation would reveal a counting model that is wrong. Knowing that the counting term is exactly right is what allows the person map (from donor halves) to subtract it without bias, and what allows every downstream reading of stray writing or heterogeneity at a CpG to separate finite-depth scatter from real signal. The split is hypergeometric because the halves are drawn without replacement from fixed reads; a binomial approximation would slightly misstate the variance at low depth. The fixed random seed makes the map reproducible.

**How it was tested.** A synthetic run (200,000 CpGs, Poisson depth 20, true levels drawn uniformly) gives a known answer: the ratio of mean d2^2 to mean c2, reported per cell, must equal 1; this case is run before the real data. On the real data the same per-cell ratio is reported, and where deposited read-half maps exist, the deposited half-difference is compared with this one on the same CpGs. No planted check yet covers this map in wire_checks.py.

**How to change or replicate it.** The builder is noisemap2.py in the atlas build code (inputs: the library table, the per-library .beta files; the random seed is fixed in the file). A change to the library table or the split rule requires re-running it block by block and re-packaging the d2 and c2 layers with a new manifest. Nothing in the law module enters this map.

**What is new against the field.** Half-split null tests and difference maps are standard practice in cosmic microwave background analysis (Planck Collaboration 2020, half-mission, ring and detector-set nulls). In methylation analysis, the binomial sampling variance at a CpG is routinely assumed. No planted check yet covers an exact read-half null map per CpG per cell type, verifying the counting term before it is subtracted from the person map. The map itself is a statistical tool, not a law reading.

**In power-system terms.** *main meter against check meter* (same job). Two meters on one quantity show the metering noise. Each library's reads are split into random halves, and the half-to-half difference is compared with the exact counting variance, so sampling scatter is not read as real variation.

**Other inputs.** per-CpG, per-cell read calls from each library, split into two random halves (hypergeometric sampling); matched in scope to noise map 1; half-split/differencing methodology credited to half-mission, ring and detset null tests on difference maps

**Why it is measured, not derived.** it is a property of the sequencing measurement itself - the read depth, library construction, and random counting statistics of a given run - not a quantity IAM's Law predicts; the law gives hold errors from an ATP push, not read-counting noise

**In the chain.** the atlas build code (published with the atlas)

**Credit.** Planck Collaboration (2020) Planck 2018 results III, A&A 641:A3 (half-mission, ring and detset null tests and difference maps)

**Beware.** At low read depth the counting term dominates, and little signal remains to read beyond it.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at07"></a>
### Borrowed noise for thin cells

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Median split-half variance from matched better-sampled cell types (class, decile, region) is a measured-by-role calibration, not law-derived.

**Question.** When a cell type is too sparsely represented in the atlas to split into two halves and measure its own operating-range width, what noise level should be assigned to it, borrowed from better-sampled cell types that share its class, its methylation-level decile, and its genomic region (PMD vs non-PMD)?

**Purpose.** Assigns an operating-range width to cell types too thinly sampled to split into halves, by borrowing the median split-half variance of better-sampled cell types matched on class, methylation-level decile and PMD versus non-PMD region, so that rare lineages in a cfDNA mixture can still be scored.

**Equation.** `sigma2_thin(class, decile, region) = median over { halved cell types h in same (class, decile, region) } of sigma2_half(h); sigma2_half(h) = variance between the two halves of h's own cells`

**What it does.** Deconvolution and per-cell scoring need an operating-range width (noise) for every cell type at every CpG context, not just a central level. Well-sampled cell types get this directly by splitting their cells into two halves and comparing (sigma2 of cells with halves), but thin cell types in the reference atlas don't have enough cells to support that split. This instrument fills the gap by taking the median split-half variance from other cell types that match on class, on the same decile of reference methylation level, and on the same genomic region (PMD vs non-PMD), since methylation noise is known to track signal level and domain context. It lets rare lineages in a cfDNA mixture still be scored against a defined operating-range width instead of being left without one.

**IAM's Law used.** none: this is a data-adequacy fix for the atlas builder (how spread is assigned to sparsely represented cell types), not a quantity IAM's Law generates; the law supplies the reference methylation level M and the reference-derived operating-range terms (N_HELD, LND_DOMAIN, EPS_DOMAIN) per layout, but it has no mechanism to produce the sampling noise of a specific under-sampled cell population - that depends on how many cells of that type were profiled.

**How it works.** The completion builder decides, for each cell type, whether its person variance is its own: a cell with sigma2 at more than half of its CpGs keeps its own. For the others it builds a lookup from the cells that have their own: every CpG is placed in a stratum of (law class, decile of the cell's measured level, island region), and the stratum's value is the median sigma2 over all cells with halves in that stratum. Each thin cell then takes, CpG by CpG, the median of its own stratum. The filled layer (sigma2_filled) is what the atlas publishes as sigma2 and what the Deconvolver's v3 reference uses as its spread. In the chain, stage_atlas_layers.noise_source reports for each cell present whether its variance is its own donor halves or borrowed (19 of the 74 cells have no pair of halves in the library table).

**Why it is built this way.** Every cell in a mixture needs a width around the law's reference point to tell an exceedance from ordinary spread; leaving thin cells without one would either drop them from scoring or let them be scored with zero spread, which turns every departure into an apparent exceedance. Person variance is known to track the level and the genomic setting, so borrowing within the same class, level decile and region takes the width from cells measured under the same conditions. The median is used so that a single unusual donor in a neighboring cell does not set the width. The borrowed width is a measured quantity taken from other cells, and the record says so for every cell that uses it.

**How it was tested.** W_ATLAS_LAYERS in wire_checks.py plants one cell with both donor halves and one with a single half, and checks that noise_source reports the first as its own and the second as borrowed. A leave-one-out check evaluates the borrowing rule itself: for every seventh cell with its own halves, it computes the borrowed value as if the cell were thin and reports the median ratio of borrowed to own sigma2 per cell. No planted check yet covers whether the borrowed value equals the stratum median exactly.

**How to change or replicate it.** The stratum definition and the own-or-borrowed rule are in atlas_complete.py (the borrowed sigma2 step); the half assignment is in the library table. Changing either requires re-running the completion builder, re-packaging the sigma2 layer, rebuilding the Deconvolver's v3 reference spread, and publishing a new manifest. The reporting function is stage_atlas_layers.py::noise_source. The borrowing table is rebuilt block by block, so a change to the stratum definition affects every thin cell at once; the leave-one-out ratios in the completion summary should be compared before and after.

**What is new against the field.** Borrowing variance from similar features is established statistics: empirical Bayes shrinkage of dispersion (DSS, limma-style moderation) pools information across sites. What this row adds is a stratified borrowing across cell types, matched on the law's class, level decile and region, so that every atlas cell has a width around the law's reference point and the record states which cells carry a borrowed one. The row claims only that difference.

**In power-system terms.** *a rating borrowed from a sister unit* (same job). A unit with no history of its own is given a sister unit's operating range, and the borrowing is recorded. Cell types too thin to split take the median person variance of matched, better-sampled cell types.

**Other inputs.** sigma2 of cells with halves (direct split-half variance from the atlas v3 build); class label; level-decile stratification; region annotation (PMD/non-PMD); leave-one-out check value (0.21).

**Why it is measured, not derived.** The atlas records a per-cell-type noise (sigma2) that depends on how many cells of that type were sampled and on how methylation noise varies with signal level and genomic domain. Thin cell types have too few cells to split and measure directly - the law cannot supply this, since it is a property of the atlas's cell-type composition, not of the underlying physics - so the value is assigned by borrowing the measured split-half variance of better-sampled cell types matched on class, level decile, and region.

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers); [Unmethylated runs of the present cells](HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs); [Loose and highly methylated domains](HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains); [Library purity rule](HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule).

**Beware.** A thin cell type's width is borrowed from its matched neighbors, not measured on the cell itself; where its own noise departs from theirs, its score will carry that difference.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at08"></a>
### Covariance of person differences along the genome

**Basis:** MEASURED

**Read against.** CALIBRATION: covariance of person differences measured by role from the noise maps

**Question.** How far along the genome does the correlation between people's deviations from the reference level persist — are nearby CpGs' person-to-person differences correlated, or does each site behave independently?

**Purpose.** Measures how far along the genome people's departures from the reference level stay correlated (from 1 to 100 CpGs apart), so that errors on summed or binned CpGs (domains, PMDs, deconvolution scores) use the real covariance instead of assuming independent sites.

**Equation.** `corr(d1_i, d1_{i+k}) = Cov(d1_i, d1_{i+k}) / sqrt(Var(d1_i) * Var(d1_{i+k})), evaluated at k = 1, 2, 5, 10, 25, 50, 100 CpGs`  
*Symbols:* d1_i = a person's deviation from the reference level at CpG site i (the person's methylation value minus the derived reference); d1_{i+k} = that same person's deviation at the CpG k sites further along the genome; k = genomic lag, the number of CpGs separating the two sites; corr(.,.) = Pearson correlation computed across the cohort of people; Cov, Var = covariance and variance of the deviations across the cohort

**What it does.** This tells you whether the scatter of methylation levels across people at one CpG predicts the scatter at a nearby CpG, checked at separations from 1 up to 100 CpGs. It matters because any time CpGs are summed or binned into a domain, a PMD, or a cfDNA deconvolution score, correlated person-to-person noise means the errors do not shrink the way independent averaging would promise — the real noise covariance has to be used instead, the way the correlated-noise-across-pixels problem is handled in cosmic microwave background maps (CMB noise covariance, credited to cosmology's noise-covariance methodology) rather than treated pixel-by-pixel as independent.

**IAM's Law used.** none: this is the correlation structure of person-to-person deviations across genomic distance (how one individual's departure from the reference level at one site relates to their departure at another), which depends on cohort composition and genome domain organization, not on the per-CpG thermodynamic reference IAM's Law supplies

**How it works.** For each cell type with donor halves, the completion builder takes the half-difference d1 at every CpG (from the one-pass flat blocks) and, at lags of 1, 2, 5, 10, 25, 50 and 100 CpGs along the same chromosome, accumulates the mean product d1_i x d1_(i+k). Each lag's mean product is divided by the mean of d1^2 - c1 (the person variance with the counting part removed on the diagonal), giving the correlation by lag. The result is stored per cell in the atlas dictionary as person_covariance_by_lag. In the chain, stage_atlas_layers.person_covariance reports it for each present cell, and sum_factor turns it into the factor by which a sum over n consecutive CpGs carries person variance: 1 + 2 sum_(k<n) (1 - k/n) rho(k), holding rho at the nearest measured lag below. The Deconvolver's goodness of fit uses the same correlation to widen its null.

**Why it is built this way.** Readings that sum many CpGs (a region, a domain, a marker set) assume, if nothing else is said, that each CpG's departure is independent, so their error shrinks as 1 over the square root of the count. If neighboring CpGs move together in a person, that error is too small and a group of CpGs can appear to depart from the law when it is only one person's shift spread over several sites. Measuring the correlation by lag from the donor halves, with counting removed, gives the actual covariance; the sum factor then states how much larger the error of a sum must be. The lags are spaced roughly logarithmically so that both the short-range and the domain-scale correlation are seen.

**How it was tested.** W_ATLAS_LAYERS checks that sum_factor equals the brute-force sum of the correlation matrix to 1e-9 for several block sizes, that a constant correlation of 0.2 gives 1 + 0.2 (n - 1), and that a cell without halves is reported as not measured. W_GOF_COV in wire_checks_decisions.py checks that the chi-square variance under this covariance equals the brute-force double sum, that it is N with no correlation, and that a Monte Carlo of correlated residuals has the variance it states.

**How to change or replicate it.** The lags (LAGS) and the estimator are in atlas_complete.py (the person-covariance step); the result is written to the dictionary by the packaging of tier 0. The chain's use is in stage_atlas_layers.py (person_covariance, sum_factor, rho_at, correlated_chi2_var) and stage_deconv_tools.py (the goodness of fit). A change to the lags or estimator requires re-running completion, rebuilding the dictionary, and re-running W_ATLAS_LAYERS and W_GOF_COV. The chain holds lags beyond 100 CpGs at the value measured at 100.

**What is new against the field.** That methylation at neighboring CpGs is correlated across individuals, and that the correlation decays with distance, is established (for example Zhang et al., Genome Biology 2015, on 450K arrays; local correlation of maintenance kinetics, Busto-Moner et al. 2022). Treating correlated noise with a measured covariance is the practice of cosmic microwave background maps, credited. This row adds the measurement per atlas cell type from donor halves with counting removed, and its use as the error model of every summed reading on the law.

**In power-system terms.** *correlated measurement errors between neighboring meters* (same job). Errors of neighboring meters fed from common equipment are correlated, and the estimator's covariance carries that correlation. The correlation of person differences along the genome, from 1 to 100 CpGs apart, gives the real covariance for summed or binned readings.

**Other inputs.** person-level deviations d1_i drawn from the atlas v3 completion output, produced by atlas_complete.py; lag values k = 1, 2, 5, 10, 25, 50, 100 CpGs; jackknife procedure for cohort-level error estimation (step 3.2).

**Why it is measured, not derived.** this is a person-to-person difference property (how the cohort's deviations from the reference co-vary) compounded with a fact of genome organization (domain and PMD structure along the sequence) — IAM's Law supplies the single-cell reference and the spread around it, not how deviations from that reference correlate between individuals at different genomic positions

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers); [Unmethylated runs of the present cells](HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs); [Loose and highly methylated domains](HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains); [Library purity rule](HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule).

**Credit.** CMB noise covariance (credited)

**Beware.** Summing correlated neighboring CpGs does not shrink the error as independent averaging would; scores that bin CpGs must use this covariance.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at09"></a>
### Marker informativeness per CpG (brilliance)

**Basis:** STATISTICS

**Read against.** MEASURED LAYOUT: how strongly a CpG names its cell, from the atlas layout at 10x and 30x

**Question.** How well does this CpG tell one cell type from all the others at this depth?

**Purpose.** Scores every CpG for every cell type by the gap between that cell and all others divided by person-to-person plus counting noise, so that the most informative CpGs carry the identification of each cell in a mixture.

**Equation.** `b_c,i = |level_c,i - level_others,i| / sqrt(sigma2_c + sigma2_others + level(1 - level)/depth)`

**What it does.** A signal-to-noise score for every CpG and cell type: the gap between one cell type and the rest, divided by the person-to-person noise plus the counting noise. High-brilliance CpGs carry the identification; low ones are weighted down.

**IAM's Law used.** none: a statistic on the atlas's levels and noise maps

**How it works.** For every CpG and every cell type, the completion builder computes the brilliance b = |level_c - mean of the other cells' levels| / sqrt(sigma2_c + mean of the other cells' sigma2 + level_c (1 - level_c)/d), with sigma2 the (filled) person variance and d the depth in calls. It stores b at d = 10 as the brill10 layer, and for identifier CpGs also at d = 30 (brill30). The levels used are the measured pooled levels. The chain reads brill10 in two places: the Deconvolver's v3 reference picks markers by top brilliance per cell and class, and the atlas-layer signal stacking (stage_atlas_layers.identifier_stack) uses brill10 as each identifier's weight. Resolution: CpG by cell type, at a stated depth.

**Why it is built this way.** A CpG identifies a cell only if the gap between that cell and the rest is large compared with everything that can blur it: the person-to-person spread of the cell, the spread of the others, and the counting noise at the depth the sample is read. Writing the score as a signal-to-noise ratio with those three terms separated, rather than as a raw difference in level, means a large gap at a highly variable CpG is not over-trusted and a modest gap at a very stable CpG is not wasted. Stating the depth makes the score honest for shallow plasma: at 10 calls the counting term dominates many CpGs, at 30 calls fewer. The score is a statistic on the measured layout; the law does not set it.

**How it was tested.** W_IDENT_LAYOUT in wire_checks_ident.py checks that planted brilliance values are read back exactly through the manifest-checked reader at the marker CpGs. W_ATLAS_LAYERS uses brilliance weights in the stacking check and recovers the planted share. No planted check yet covers the brilliance formula itself (synthetic levels and variances, brute-force comparison). The layout check covers reading only: it does not test that the stored value equals the formula applied to the stored levels and sigma2.

**How to change or replicate it.** The formula and the depths (10 and 30) are in atlas_complete.py (the brilliance step); other depths can be computed from the stored levels and sigma2 by the same formula. Changing the formula requires re-running completion, re-packaging brill10, rebuilding the Deconvolver's v3 reference markers and the stable identifier table, and re-running W_IDENT_LAYOUT, W_IDENT_SHARES and W_ATLAS_LAYERS. The marker selection in the Deconvolver's reference reads the top brill10 per cell and class, so its marker list changes with the formula.

**What is new against the field.** Selecting cell-type markers by effect size is established (Loyfer et al. 2023; Moss et al. 2018), credited. The sensitivity-at-a-given-depth form is borrowed from observational astronomy, and the separation of person and counting noise from the half-mission practice. What this row adds is the combination of the two noise maps of this atlas into one score per CpG and depth, used both to choose markers and to weight them. The underlying idea, signal over noise, is the field's.

**In power-system terms.** *measurement sensitivity over its noise (how strongly a meter sees one state)* (same job). A measurement's contribution to a state is its sensitivity to that state divided by its standard deviation. Brilliance is the gap between one cell and the others at a CpG divided by person and counting noise, so the most informative CpGs carry the identification.

**Other inputs.** atlas levels ([Per-CpG methylation level, atlas layout (74 cell types)](#row-at01)), person noise ([Biological variability per CpG (donor-to-donor)](#row-at05)), counting noise ([Read-half noise per CpG (counting)](#row-at06))

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers); [Unmethylated runs of the present cells](HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs); [Loose and highly methylated domains](HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains); [Library purity rule](HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule).

**Credit.** marker selection by effect size (Loyfer; credited); denominator from the atlas noise maps (person and counting separated; Planck half-mission practice) and the sensitivity-at-a-given-depth form of observational astronomy

**Beware.** Informativeness depends on depth: the counting term grows at shallow coverage and lowers every CpG's weight.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at10"></a>
### Cell-type-specific markers (identifiers)

**Basis:** MEASURED

**Read against.** MEASURED LAYOUT: identity is where each cell type keeps each CpG, measured on purified cells (the atlas ruler); the law gives levels, not layout

**Question.** Which CpGs belong to exactly one cell type?

**Purpose.** Finds the CpGs where exactly one cell type is methylated, or exactly one is unmethylated; these are the addresses the deconvolution and the per-cell scores read.

**Equation.** `identifier: one cell holds a confident class at the CpG and every other confidently classed cell holds the opposite class`

**What it does.** The CpGs where only one cell type is methylated (or only one is unmethylated). They are the address the Deconvolver and the per-cell scores read.

**IAM's Law used.** uses the law's three states (held, bare, loose; [Methylation state per CpG (methylated / unmethylated / intermediate)](#row-at02)) to class each cell at each CpG

**How it works.** In the same pass that classes every CpG, the one-pass builder looks, in each law class (held, unmethylated, loose), for CpGs where exactly one cell type holds a confident class and every other confidently classed cell holds a different class, with at least all but two of the 74 cells confidently classed. For each such CpG it writes the cell, the class, the cell's level, the other cells' mean level, the smallest gap to any other cell, the cell's sigma2 and its read count. The completion builder enriches each identifier with brilliance at 10 and 30 calls, a stability flag (person spread under half the smallest gap), per-call log-likelihood ratios against the others' mean, the law's level, and the nearest gene and distance. The chain reads the stable set (tier0 identifiers_stable) for signal stacking.

**Why it is built this way.** Identifying a cell in a mixture needs addresses where that cell alone differs from all others; at such a CpG a methylated (or unmethylated) call is evidence for that cell and no other. Requiring confident classes on both sides, by the law's likelihood margin, avoids identifiers that rest on thin coverage. Allowing two cells to be unclassed keeps identifiers where a few columns are sparsely covered. The stability flag keeps identifiers whose gap is wider than the person spread, so that one person's variation does not cross the gap. These are addresses: the law gives the levels at them, the layout says where they are.

**How it was tested.** W_IDENT_LAYOUT reads planted classes, looseness and brilliance at markers exactly through the reader. W_ATLAS_LAYERS stacks synthetic identifiers and recovers a planted share of 0.05 for a present cell and 0 for an absent one, and leaves out identifiers on set-aside CpGs. No planted check yet covers the identifier rule in the builder (synthetic class tables with known unique CpGs). Constants used for this law live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** The rule (one confident cell in a class, at least all but MISS = 2 cells confident) is in atlas_onepass.py; enrichment and the stability rule are in atlas_complete.py. Changes require re-running both, rebuilding the stable identifier table in tier 0, re-packaging and a new manifest, then re-running W_IDENT_LAYOUT and W_ATLAS_LAYERS. The identifier tables are written per block (ident files), so a rule change touches every block; the stable flag uses the filled sigma2, so a change in noise borrowing also changes which identifiers are stable.

**What is new against the field.** Cell-type-specific markers, especially CpGs unmethylated in one cell type only, are the basis of the published atlas (Loyfer et al. 2023), credited. This row's difference is that the classes behind each identifier are the law's three states called by likelihood margin, that loose-class identifiers are included, and that each identifier carries the law's level as its reference. The concept of a unique marker is the field's.

**In power-system terms.** *dedicated metering point (a measurement that responds to one element only)* (same job). A meter that responds to one element alone identifies that element without ambiguity. An identifier CpG is one where exactly one cell type holds a confident state and every other cell holds the opposite.

**Other inputs.** atlas classes ([Methylation state per CpG (methylated / unmethylated / intermediate)](#row-at02))

**Why it is measured, not derived.** a property of the cell type's layout in the reference libraries (which CpGs it keeps methylated, unmethylated or loose), read from data; the law gives the levels, not the layout

**Credit.** Loyfer et al. 2023 unmethylated markers (credited)

**Beware.** Close relatives share most of their layout and may have few CpGs unique to one cell. A cell type missing from the atlas has no markers here.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at11"></a>
### PMDs and HMDs (loose and highly methylated domains)

**Basis:** DERIVED

**Read against.** DERIVED: x compared to l*=1/e (law's L_STAR), a law-derived threshold defining loose domains.

**Question.** Where are each cell type's partially methylated domains?

**Purpose.** Gives each CpG its domain looseness (the share of loose CpGs around it) and marks domains looser than the law's reference looseness 1/e as PMDs; the law's domain term reads this value at every CpG.

**Equation.** `x = loose / classed CpGs within +-125 kb; loose domain where x > l* = 1/e over >= 100 kb`

**What it does.** Each CpG gets its domain looseness x (the share of loose CpGs around it); domains looser than the law's reference looseness 1/e are the PMDs. x is what the law's domain term reads at every CpG.

**IAM's Law used.** Calls **Reference domain looseness (1/e)** (`L_STAR`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** From the stored law classes, the domain builder computes for each cell and each CpG the domain looseness x: the number of loose CpGs divided by the number of classed CpGs within plus or minus 125 kb on the same chromosome, kept only where at least 20 CpGs are classed (stored as x times 250, 255 meaning too few). A loose domain is a stretch where x exceeds l* = 1/e (L_STAR) over at least 100 kb; a highly methylated domain is a stretch below l* over at least 100 kb. Per cell it reports the share of the genome in each, every loose domain with its mean x, whether the domain is unique to the cell (at least 80 % of the other cells firm there) and how many array CpGs it holds. The x layer feeds every law function that takes x: EPS_DOMAIN, STRAY_DOMAIN and LND_DOMAIN.

**Why it is built this way.** The law's domain term needs a looseness at every CpG, not only a list of domains: the steady-state maintenance error at a CpG depends on ln(x / l*). Measuring x as the share of loose sites around each CpG ties it to the law's own classes rather than to a methylation-level cutoff. The boundary between loose and firm is the law's intercept l* = 1/e, the stationary point of the looseness term, so a domain is called loose where the law says the domain term starts to cost hold, not where a chosen percentage is crossed. The 125 kb half-window and the 100 kb minimum are measurement choices matched to the scale of partially methylated domains; the 20-CpG minimum avoids an x set by a handful of CpGs.

**How it was tested.** W_IDENT_LAYOUT checks that planted looseness values are read back exactly. The fragment checks (W_FRAG_BAM, W_FRAG_PAT) use x from a tiny atlas folder and split at l*. W_ATLAS_LAYERS uses planted x to set the law's steady-state maintenance error at each CpG, computed from stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun. No planted check yet covers the domain builder itself (a synthetic class track with domains of known x and length).

**How to change or replicate it.** The half-window, minimum domain length and uniqueness share are arguments of atlas_domains.py (HALF, MIN_DOM, UNIQ; the build used 125000, 100000, 0.8); the 20-CpG minimum is in the code. L_STAR is a constant computed from the law's measured inputs in stage_law_constants.py. Any change requires rerunning the domain builder and every product that reads x (completion, per-cell reference, dictionary, packaging), then rerunning the checks above. Because x enters every domain-term reading through ln(x / l*), any change in the window moves every law level at held and unmethylated CpGs and must be followed by the law-level reference check W_LAWREF.

**What is new against the field.** Partially methylated domains and highly methylated domains are established (Lister et al. 2011; Zhou et al. 2018), with callers such as MethylSeekR (Burger et al. 2013) using hidden Markov models or level cutoffs. This row adds a looseness value at every CpG for every cell, built from the law's classes, and a domain boundary set by the law's derived intercept 1/e rather than by a fitted or chosen level. No planted check yet covers a domain threshold derived from physics.

**In power-system terms.** *section loading map, with heavily loaded sections marked* (same job). Each section's loading sets its expected losses, and sections above a fixed loading are marked. Each CpG's domain looseness is the share of loose CpGs around it, and domains looser than the law's 1/e are marked as PMDs; the law's domain term reads this value at every CpG.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** the atlas build code (published with the atlas)

**Credit.** PMD callers (Lister 2011, Zhou 2018; credited)

**Prior art.** Partially methylated domains first described in IMR90 fibroblasts (Lister et al. 2009); PMD hypomethylation at solo-WCGW CpGs accumulates with cell division and age and is used as a mitotic clock (Zhou et al. 2018). [what this adds](HB_A_annexes.md#prior-pmd)

**Beware.** Cell types without their own kappa use the pooled value, which is flagged.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at12"></a>
### Unmethylated regions and DNA methylation valleys (unmethylated runs)

**Basis:** DERIVED

**Read against.** DERIVED: unmethylated runs read on the law's states

**Question.** Where does each cell type keep stretches of CpGs unmethylated?

**Purpose.** Maps each cell type's runs of unmethylated CpGs and the runs unique to one cell type; the unique runs are where a cell's own de novo strays and its share in a mixture are read.

**Equation.** `bare run: >= 3 consecutive unmethylated CpGs (unclassed CpGs bridged, never across a methylated or loose CpG); unique run: only one cell is unmethylated there`

**What it does.** The runs of unmethylated CpGs per cell type, and the runs unique to one cell type. Unique runs are where a cell's own de novo strays and its share in a mixture are read.

**IAM's Law used.** the unmethylated state is the law's bare class (links 2-3)

**How it works.** From the law classes, the domain builder walks each chromosome for each cell and finds runs of consecutive unmethylated CpGs, bridging unclassed CpGs but never a held or loose one, with at least 3 unmethylated CpGs. Each run is labeled short (under 5 kb; the field's unmethylated or low-methylated region) or a valley (5 kb or longer), with its lowest region, mean domain looseness and array CpG count. A CpG is unique to the cell when at least half of the other cells are classed there and at least 80 % of those hold the opposite class; a run is unique when at least 80 % of its CpGs are unique. Unique held runs are found the same way in the other direction. The per-cell reference takes the unique runs, and the dictionary builds stricter birth-mark runs from the same classes.

**Why it is built this way.** Unique unmethylated runs are where one cell type's own DNA can be read inside a mixture: there, every other cell holds, so the cell's de novo strays and its share are read against the law's level of the other cells rather than against a mixture average. Using runs rather than single CpGs gives several calls per molecule, which is what makes per-molecule assignment and per-cell scoring possible at plasma depth. Bridging unclassed CpGs keeps runs intact across thin coverage, while never bridging a held or loose CpG keeps the run's state clean. The 80 % rule tolerates a few cells that share part of a run, which otherwise would erase most runs of closely related cells.

**How it was tested.** W2 in wire_checks.py scores two planted cells at their unique runs and recovers held and unmethylated scores of 1; W_FRAG_PAT recovers planted shares from molecules at unique runs. No planted check yet covers the run builder itself (a synthetic class track with known runs, bridges and uniqueness). The rule that a run never bridges a held or loose CpG, and the 80% uniqueness rule, are not exercised by any check at present. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** The run rule, uniqueness share (UNIQ, 0.8) and valley length (5 kb) are in atlas_domains.py. Changing them requires re-running the domain builder, the per-cell reference builder (percell_ref_build.py), the dictionary, packaging and the manifest, then W2 and W_FRAG_PAT. The dictionary's stricter birth-mark runs (atlas_dictionary.py) are built separately from the same classes, so a change to the run rule should be made in both places or the two definitions documented side by side.

**What is new against the field.** Unmethylated and low-methylated regions (Burger et al. 2013) and DNA methylation valleys (Xie et al. 2013) are established, credited. This row calls them on the law's classes rather than on a level cutoff, and adds uniqueness to one cell type so that each run can serve as that cell's reading address in a mixture. The region types themselves are the field's.

**In power-system terms.** *normally-open sections, and open points unique to one configuration* (same job (link weak: for review)). Some sections are held open as part of the design, and some open points occur in one configuration only. Each cell type's runs of unmethylated CpGs are mapped, and the runs unique to one cell are where that cell's own strays and share are read.

**Other inputs.** atlas classes ([Methylation state per CpG (methylated / unmethylated / intermediate)](#row-at02))

**In the chain.** the atlas build code (published with the atlas)

**Credit.** UMR/LMR callers (Burger 2013), DMVs (Xie 2013); credited

**Beware.** Closely related cell types may have few unique runs, leaving little to read their de novo strays and shares on.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at13"></a>
### Genomic region (CpG island context)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: UCSC island/distance bands and ≥50-cell all-bare rule are atlas build/annotation conventions, not IAM's Law.

**Question.** For a given CpG, what island-relative region does it sit in, and does it belong to the every-cell-bare reference set used for the plasma background template?

**Purpose.** Places each CpG in its island, shore, shelf or open-sea region and marks the CpGs unmethylated in every classed cell, which form the reference set for the plasma background template.

**Equation.** `region(CpG) = ISLAND if in UCSC CpG island; SHORE if distance <= 2 kb from island edge; SHELF if 2 kb < distance <= 4 kb; else OPEN_SEA. ALL-BARE(CpG) = true if (n_classed_cells >= 50) AND (every classed cell at that CpG is bare, none held or loose); mask bit 16 flags this set.`  
*Symbols:* CpG = the cytosine-guanine dinucleotide site being classified; UCSC CpG island = annotated island boundary from the genome browser; shore/shelf = distance bands flanking an island; open sea = none of the above; n_classed_cells = count of per-cell calls at that site that could be assigned a law class; bare/held/loose = per-cell law classes (unmethylated low-hold, maintained hold, in-between); ALL-BARE set = sites where the full classed population agrees on bare; mask bit 16 = the bit encoding ALL-BARE membership in the per-cell reference mask.

**What it does.** 

**IAM's Law used.** none: this is address information (where a CpG sits relative to annotated island structure and whether the classed cell population at that site is unanimously bare), not a performance measurement; IAM's Law scores held/loose/bare behavior per cell once the address is known, but does not supply or derive the island/shore/shelf/open-sea boundaries or the >= 50-cell agreement threshold used to define the ALL-BARE set.

**How it works.** The domain builder places every CpG in a region from the UCSC CpG island annotation (hg19): island (inside an island), shore (within 2 kb of an island edge), shelf (2 to 4 kb), or open sea. The completion builder adds the all-unmethylated set as mask bit 16: CpGs where at least 85 % of the 74 cells are classed and every classed cell is unmethylated. The per-cell reference builder keeps its own list of all-unmethylated CpGs (at least 50 classed cells, all unmethylated, none held or loose), and that list is the one the chain reads for the plasma background and the per-cell meter. Region and mask are stored per CpG in the atlas sites layer; region also defines the strata for borrowed noise and the segments of the person map.

**Why it is built this way.** Region is an address: islands, shores and open sea differ in CpG density and in how they behave, so noise borrowing and person segments are kept within one region. The all-unmethylated CpGs are the sites every reference cell keeps unwritten; any methylated call there in a sample cannot come from an atlas cell at its reference, so they are the template for reading plasma's background and for metering a sample's own excess before any cell is scored. Requiring many classed cells makes the call reliable: a CpG that looks unmethylated in the few cells covering it is not enough.

**How it was tested.** W_ATLAS_LAYERS builds a synthetic sites layer with mask bits and checks the readings that use it. W_FRAG_PAT plants an all-unmethylated background at a known rate and recovers it over the law's stray level. W2 reads the all-unmethylated meter in the per-cell scores. No planted check yet covers the region assignment (synthetic island coordinates, known distances). The two all-unmethylated definitions (85% of cells for the mask bit, 50 classed cells for the per-cell reference list) are not compared by any check. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Region bands (2 kb, 4 kb) and the island file are in atlas_domains.py; mask bit 16 is in atlas_complete.py (the 85 % rule); the chain's all-unmethylated list is in percell_ref_build.py (the 50-cell rule). Changing any requires re-running the builder concerned and packaging, and the two all-unmethylated definitions should be made one before either is changed. The chain reads the per-cell reference list, not the mask bit, for the plasma background and the meter.

**What is new against the field.** CpG island, shore, shelf and open-sea annotation is the field's standard (UCSC annotation; shore and shelf bands as in array annotations), credited. Selecting CpGs unmethylated in all normal tissues as a low-background template for plasma is also practiced in marker design. This row's addition is that the all-unmethylated set is called on the law's classes and then read against the law's stray level, not against control plasma.

**In power-system terms.** *location class by distance from the station* (same job (link weak: for review)). Equipment is classed by its distance from a station (in the station, near it, on the line, remote). Each CpG is placed in island, shore, shelf or open sea by its distance from a CpG island, and CpGs unmethylated in every cell are marked as the reference set for the plasma background.

**Other inputs.** UCSC CpG island annotation (external genome annotation); fixed distance bands (<= 2 kb shore, <= 4 kb shelf) as a field convention; >= 50 classed cells as the minimum-count threshold for calling ALL-BARE; per-cell bare/held/loose classification comes from the law module applied per cell, but the aggregation rule itself (unanimity threshold, minimum count) is a data-format/annotation choice.

**Why it is measured, not derived.** the island/shore/shelf/open-sea boundaries are a fact of the genome annotation (UCSC islands) and an annotation convention for distance bands, not a quantity IAM's Law produces; the >= 50-cell minimum and the all-agree rule for the ALL-BARE set are a rule of the data format (atlas build convention) for when a reference region is called reliable, not a law-derived performance score.

**Credit.** UCSC CpG island annotation

**Beware.** The every-cell-unmethylated set needs at least 50 classed cells at a CpG, so poorly covered CpGs drop out of it.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at14"></a>
### Array probe coverage

**Basis:** MEASURED

**Read against.** NONE: Manifest design is a manufacturer fact, not a measurement against IAM's Law or calibration/statistics.

**Question.** Which CpG sites can a given array platform (HM450K or EPIC) actually report, and which law readings fall outside what that platform can see?

**Purpose.** Records which CpGs the HM450K and EPIC arrays actually probe, so that a law reading absent on an array is known to be outside the manifest rather than missing from the reference level.

**Equation.** `coverage_mask(site) = 1 if site in array manifest (HM450K or EPIC) else 0; readable_sites = sites_sequencing_key AND coverage_mask`

**What it does.** Array platforms only interrogate a fixed, manufacturer-defined set of CpGs, so any downstream scoring - whether a held CpG's maintenance methylation by DNMT1 or an unmethylated CpG's writer selection error - can only be reported for sites the array physically probes. This row records that coverage so the atlas can tell, before any Law Sphere scoring, which CpGs are visible on HM450K versus EPIC and which are simply absent from the manifest rather than absent from the reference level.

**IAM's Law used.** none: this is a probe-design lookup against the Illumina manifests, not a law calculation; it gates which CpGs are eligible for E_DOMAIN, LND_DOMAIN, or STRAY_DOMAIN evaluation downstream, but contributes no numbers of its own

**How it works.** The domain builder marks every CpG that an Illumina array probes: it reads the array atlas's sequencing key (each array site's CpG index in the sequencing atlas's numbering) and sets an array-visible flag where any HM450K or EPIC probe lands. The completion builder stores the flag as mask bit 32 in the sites layer; runs, loose domains and identifiers each carry their count of array CpGs, and the dictionary reports what share of each cell's unique runs no array can see. In a sequencing sample, stage_atlas_layers.set_aside_calls reports the sample's calls on bit 32 beside the other mask bits. The flag is one bit for both platforms; the two manifests are not separated.

**Why it is built this way.** A reading that is absent on an array may be absent because the array never probes that CpG, not because the cell does not differ there. Recording visibility per CpG lets every reading say whether an array could have seen it, and lets the atlas state how much of each cell's identity lies outside any array. It also prepares the array route on the new atlas: an array sample can only be read at array-visible CpGs, and the flag names them. The flag carries no law value; it gates where law readings can be made from array data.

**How it was tested.** Not applicable to sequencing samples. For arrays, no v3 array route exists yet (Stage D21 on arrays still reads IAM-Atlas v2.1). Array visibility is tier1 sites 'array' / mask bit 32; stage_atlas_layers.set_aside reports the sample's calls on bit 32.

W_ATLAS_LAYERS includes a bit-32 region in its synthetic sites layer and checks that the set-aside record counts calls per bit. No planted check yet covers the mapping from probe identifiers to CpG indices; it rests on the array atlas's sequencing key, whose files are hash-checked by the release check (F2 in release_check_v4.py checks the array atlas compact copy). No check of the mapping exists yet.

**How to change or replicate it.** The flag is built in atlas_domains.py from the array atlas's sites_sequencing_key.parquet. Distinguishing HM450K from EPIC requires a second key with platform membership, with two bits added to atlas_complete.py's mask. No planted check yet covers the array route on the new atlas, including the Deconvolver and the law readings at array-visible CpGs. After a change, the sites layer is re-packaged and the manifest rebuilt.

**What is new against the field.** Array manifests and their coverage are the manufacturer's (Illumina HM450K, EPIC), and annotating sequencing CpGs with array visibility is common practice. This row claims only the bookkeeping: per-CpG visibility carried into every run and identifier, and the share of each cell's identity that no array can see. The flag says only whether any array probes a CpG; it does not separate the 450K probes from the EPIC probes. The array route on the new atlas, when built, will read law levels only at these CpGs, which is where this flag becomes a gate rather than a note.

**In power-system terms.** *observability map (which points have telemetry)* (same job). The observability map shows which points the meters cover, so an unmetered point is not mistaken for a missing model value. The array coverage records which CpGs the arrays probe.

**Other inputs.** Array probe coverage applies only to array-based inputs, not sequencing samples. No v3 array route is yet in place; for arrays, Stage D21 still reads IAM-Atlas v2.1. Array visibility is defined by tier1 sites in the 'array' category, identified by mask bit 32; stage_atlas_layers.set_aside reports the sample's calls on bit 32.

Inputs: HM450K and EPIC manifest site lists (Illumina), sites_sequencing_key (tier1 CpG index), mask bit 32 in the atlas data.

No planted check yet covers a v3 array route. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**Why it is measured, not derived.** which CpGs a given array chemistry targets is a fact of the manifest design fixed by the manufacturer's probe set, not a quantity IAM's Law produces; the law scores methylation state at a site, it cannot tell you whether that site was ever printed onto a given array

**What it produces.** [CpGs this array can report](HB_6_everything_iamcell_reports.md#res-array-visibility-n-cpgs); [Probes placed on a CpG](HB_6_everything_iamcell_reports.md#res-array-visibility-probes-keyed); [Probes with a value](HB_6_everything_iamcell_reports.md#res-array-visibility-probes-with-value); [CpGs set aside before any reading](HB_6_everything_iamcell_reports.md#res-set-aside); [Set-aside mask](HB_6_everything_iamcell_reports.md#res-set-aside--aside); [Set aside, by reason](HB_6_everything_iamcell_reports.md#res-set-aside-by-bit); [Calls set aside](HB_6_everything_iamcell_reports.md#res-set-aside-calls-total); [CpGs left out](HB_6_everything_iamcell_reports.md#res-set-aside-cpgs-left-out); [Reasons applied](HB_6_everything_iamcell_reports.md#res-set-aside-set-aside-from-readings).

**Credit.** Illumina manifests (HM450K, EPIC)

**Beware.** Array data cover only the manufacturer's probe set; readings at array-blind sites cannot be made from array samples.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at15"></a>
### Fragment-length windows

**Basis:** ESTABLISHED

**Read against.** NONE: Plain structural/positional grouping rule derived from fragment length, not from IAM's law pieces or calibration.

**Question.** Which CpGs can one plasma fragment carry together?

**Purpose.** Groups CpGs that one cfDNA fragment of nucleosome length can carry together, so that fragment-level readings (per-read patterns, cell of origin) know what a single molecule can show.

**Equation.** `for each CpG: the CpGs within +-83 bp (one 167 bp cfDNA fragment)`

**What it does.** Groups CpGs that a single cfDNA fragment can cover, so the fragment-level readings (per-read patterns, cell-of-origin) know what one molecule can show.

**IAM's Law used.** none: genome geometry

**How it works.** For each CpG, the fragment window holds the CpGs within plus or minus 83 bp of it on the same chromosome, the span of one 167 bp cell-free fragment centered there. stage_fragments.windows computes the window by binary search on sorted positions; window_summary reports CpGs per window (mean, 10th, median, 90th percentile) and, at the Deconvolver's marker CpGs, how many other markers share a marker's window. When the atlas sites layer carries its published window column (the completion builder writes frag_n, frag_left, frag_right per CpG), the reading is the published column and the recomputation from positions is kept as its check, reported as the share of CpGs where the two agree. Resolution: CpG; geometry only, no law piece.

**Why it is built this way.** What one molecule can show is limited by its length: a cell-free fragment wraps one nucleosome plus linker, with a mode near 167 bp, so CpGs further apart than that are rarely seen on the same molecule. Molecule-level readings (cell of origin per molecule, sibling classes, runs on one molecule) need to know which CpGs can be read together, and marker choice needs to know when two markers are effectively one observation. Publishing the window with the atlas and recomputing it as a check makes the reading reproducible and catches a mismatch in coordinates.

**How it was tested.** W_FRAG_WINDOWS in wire_checks_fragments.py compares the windows with brute force and checks the marker windows. W_FRAG_PUBLISHED in wire_checks_decisions.py checks that the published column is the reading when present, that the recomputation is its check with the agreement share exact, and that without the column the recomputation is the reading. Both are planted checks with exact answers, since window membership is pure geometry and has no counting uncertainty.

**How to change or replicate it.** The fragment length is FRAGMENT_BP (167) and the half-window FRAGMENT_HALF_BP (83) in stage_fragments.py; the published column is written by atlas_complete.py with the same 83 bp. Changing the length means changing both, re-packaging the sites layer, and re-running W_FRAG_WINDOWS and W_FRAG_PUBLISHED. The marker-window summary reads the Deconvolver's marker list, so a change in markers changes that part of the record without any change here.

**What is new against the field.** The nucleosome core of 147 bp and the cell-free fragment mode near 167 bp are established (Luger et al. 1997; Lo et al. 2010; Snyder et al. 2016), credited. Grouping CpGs by what a read can cover is common in read-level methylation tools. This row claims only the per-CpG window stored with the atlas and its use to state what each molecule-level reading can see.

**In power-system terms.** *measurement span (the elements one meter's reading covers)* (same job). Each meter's reading spans a defined set of elements, which sets what one reading can show. Each CpG's fragment window holds the CpGs one 167 bp plasma fragment can carry together.

**Other inputs.** reference genome CpG positions; 167 bp nucleosome fragment length

**What it produces.** [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [All-bare-site background](HB_6_everything_iamcell_reports.md#res-fragment-channel-background); [Fragment-length windows](HB_6_everything_iamcell_reports.md#res-fragment-channel-windows).

**Credit.** nucleosome core 147 bp (physics)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Groups assume a 167 bp fragment; shorter fragments carry fewer CpGs together.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at16"></a>
### Masks

**Basis:** RULE

**Read against.** STATISTICS: Rule-based exclusion criteria (chromosome/allelic-frequency thresholds), a counting/filtering convention, not derived from IAM Law module.

**Question.** Which CpGs must be set aside before reading?

**Purpose.** Sets aside CpGs that would mislead a reading: sex chromosomes, mitochondrial DNA, and sites near one half because of the two alleles (imprinting or allele-specific methylation), which the law would otherwise read as a coin flip.

**Equation.** `mask bits per CpG: 1 chrX, 2 chrY, 4 chrM, 8 allelic candidate (level 0.30-0.70 in >= 90 % of cells), plus pile-up and variant masks`

**What it does.** Flags CpGs that would mislead a reading: sex chromosomes, mitochondrial DNA, and sites that sit near 1/2 because of the two alleles (genomic imprinting or allele-specific methylation), which the law would otherwise read as a coin flip.

**IAM's Law used.** protects the law's reading: an allelic 1/2 is a fact of the genome, not the upper fixed point

**How it works.** The completion builder writes mask bits per CpG: 1 chrX, 2 chrY, 4 chrM, 8 allelic candidate (a level between 0.30 and 0.70 in at least 90 % of the cells classed with at least 10 calls, with at least 20 such cells), 16 all-unmethylated, 32 array-visible. In the one-command run, stage_atlas_layers.apply_set_aside reads the bits named in the atlas dictionary, records the sample's calls on every bit first, and then sets every per-CpG count to zero at chrX, chrY, chrM and allelic-candidate CpGs, before the Law Sphere, the Locator and the per-cell scores read them. The atlas-layer readings take the same record. Without the atlas, nothing is changed and the record says why.

**Why it is built this way.** An allele-specific or imprinted CpG sits near one half because one allele is methylated and the other is not; the law would read that as a site at the coin flip, the full surface, which is a statement about writing that is false there. Sex chromosomes carry a single copy in some cells and an inactivated copy in others, and mitochondrial DNA is not chromatin; their levels follow different rules. Setting them aside before reading protects the gauge: a reading right of 1 must come from writing, not from the genome's own structure. Recording the calls first keeps every data point and lets a researcher see what was set aside.

**How it was tested.** W_SET_ASIDE in wire_checks_decisions.py, on a synthetic atlas with mask bits, checks that the set-aside CpGs are zeroed in every count array and only they, that their calls are recorded first per bit exactly, that the atlas-layer readings take the same record, and that without the atlas nothing changes. W_ATLAS_LAYERS plants every opportunity as an error at allelic CpGs and all calls written at chrX identifiers and checks both are left out.

**How to change or replicate it.** The mask rules are in atlas_complete.py (mask step); the names of the bits set aside are SET_ASIDE_NAMES in stage_atlas_layers.py, and the bit names come from the dictionary's mask_bits. Adding a pile-up or variant mask means a new bit in the builder, its name in the dictionary, and its name in SET_ASIDE_NAMES; then re-package and re-run W_SET_ASIDE and W_ATLAS_LAYERS. Because the set-aside counts are recorded before zeroing, adding a bit keeps every data point visible in the bundle.

**What is new against the field.** Excluding sex chromosomes, blacklisted regions and imprinted or allele-specific sites is common practice (ENCODE blacklists; imprinting catalogs), credited. This row adds an allelic-candidate mask called from the atlas itself across all cell types, applied before every law reading, with the reason stated in the law's terms: an allelic one half is a fact of the genome, not the upper fixed point.

**In cosmology.** *the Galactic and point-source masks*.

**Why cosmologists invented it.** Regions where the model is unreliable are removed before analysis so they cannot bias the result.

**How IAMCell adapts it.** chrX, chrY, chrM and allelic candidates set aside before calibration and before the call.

**In power-system terms.** *points excluded from the estimator for known non-standard configuration* (same job). Points whose reading reflects a known special configuration are set aside so the estimator does not misread them. Sex chromosomes, mitochondrial DNA and allelic sites, which read near one half by their two alleles, are set aside so the law does not read them as a coin flip.

**Other inputs.** genome annotation; atlas levels

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers); [CpGs set aside before any reading](HB_6_everything_iamcell_reports.md#res-set-aside); [Set-aside mask](HB_6_everything_iamcell_reports.md#res-set-aside--aside); [Set aside, by reason](HB_6_everything_iamcell_reports.md#res-set-aside-by-bit); [Calls set aside](HB_6_everything_iamcell_reports.md#res-set-aside-calls-total); [CpGs left out](HB_6_everything_iamcell_reports.md#res-set-aside-cpgs-left-out); [Reasons applied](HB_6_everything_iamcell_reports.md#res-set-aside-set-aside-from-readings).

**Credit.** blacklists, imprinting lists (field)

**Beware.** An allele-specific site the mask misses will read as a coin flip; the mask must be applied before any reading.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at29"></a>
### Problematic regions set aside (ENCODE Blacklist v2)

**Basis:** RULE

**Read against.** STATISTICS: Rule-based exclusion criteria (chromosome/allelic-frequency thresholds), a counting/filtering convention, not derived from IAM Law module.

**Question.** Which parts of the genome give readings that come from the sequencing itself rather than from the cell's methylation, and must be left out before any reading?

**Purpose.** Short reads pile up, or cannot be placed uniquely, in a few hundred regions of the genome: around centromeres and telomeres, in satellite repeats and in recently duplicated blocks. There a sample shows departures that belong to the reads, whatever the assay. On the first real plasma read, 17 of the 20 strongest flagged places sat in these regions; left in, they would crowd every real finding out of the regions table and add their departures to every whole-sample reading.

**Equation.** `bit 64 set at CpG i when start_r <= pos_i < end_r for a region r on its chromosome; set-aside CpGs = those with any of the bits chrX, chrY, chrM, allelic candidate, blacklist`  
*Symbols:* {'pos_i': "the CpG's hg19 position (atlas v3 sites layer)", 'start_r, end_r': 'a region of the ENCODE Blacklist v2 (BED, half-open), merged per chromosome'}

**What it does.** The ENCODE Blacklist v2 (Amemiya, Kundaje and Boyle 2019) lists 834 hg19 regions, 275 Mb in all, found from hundreds of sequencing experiments of every kind as the places where signal appears whatever the sample: 270 Mb of high-signal regions and 5 Mb of low mappability. Every CpG inside takes its own set-aside bit and leaves every per-CpG reading on IAM's Law (the Information Sphere, the Locator and the regions table, the Globe, entropy, the unmethylated side, each cell's score), like the sex chromosomes, chrM and the allelic candidates. Its calls are counted first and reported. Identification by address reads before the set-aside.

**IAM's Law used.** protects the law's reading: an allelic 1/2 is a fact of the genome, not the upper fixed point

**How it works.** The list ships with the chain (Runtime Matrices/Mappability_Blacklist, 7.7 KB). stage_atlas_layers.mask_index reads each chromosome's atlas sites with their positions and sets bit 64 where a position falls inside a merged region; mask_bits names the bit and adds it to the set-aside; apply_set_aside zeroes those CpGs in every count array after recording their calls.

**Why it is built this way.** The field's standard list of problematic regions, built from many assays and laboratories and used before any reading in sequencing work; a list made from our own samples would remove real departures along with artifacts. Set aside rather than down-weighted, as the sex chromosomes are: a reading there is not a reading of the cell.

**How it was tested.** Planted check W_SET_ASIDE_BLACKLIST: a planted list of two regions marks exactly the 1,100 CpGs inside them on the synthetic atlas, names the bit, and with the file absent changes nothing. On the real plasma pd01, 325 of the 600 places flagged without it fall inside the list.

**How to change or replicate it.** Replace the file (with its source and checksum in the folder's README and the reference record); for hg38 data, the hg38 list from the same release.

**What is new against the field.** Nothing new in the list itself; new here is that the regions leave the law readings before the reference point 1 is computed, so the whole-sample readings are not pulled by them.

**In cosmology.** *The Galactic and point-source masks: regions of the sky where the foreground, not the cosmic microwave background, sets the signal, removed before any power spectrum is computed.*.

**Why cosmologists invented it.** A few bright regions dominate any statistic taken over the whole sky; masking them first keeps the statistic about the signal.

**How IAMCell adapts it.** The regions where reads, not methylation, set the signal are removed before every reading on IAM's Law, as Planck removed the Galactic plane before every spectrum.

**In power-system terms.** *Excluding known faulty feeders from a system-wide reading* (same job). A few feeders with known metering faults are left out of the network's totals, so their errors do not appear as load.

**Other inputs.** Runtime Matrices/Mappability_Blacklist/hg19-blacklist.v2.bed.gz; the atlas v3 sites layer (cpg, pos, mask)

**Credit.** Amemiya HM, Kundaje A, Boyle AP. The ENCODE Blacklist: Identification of Problematic Regions of the Genome. Sci Rep 9, 9354 (2019).

**Beware.** The list is built from sequencing assays generally, not from bisulfite sequencing alone; a few regions it keeps may still misbehave under bisulfite reads, and a few it removes may hold readable CpGs. Arrays use their own list of probes that cannot be placed uniquely.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at17"></a>
### Plasma background

**Basis:** DERIVED

**Read against.** DERIVED: chain defines amplitude as sample's excess over law's STRAY_DOMAIN stray level, not a free fit.

**Question.** How much de novo-like signal does plasma carry where every cell type is unmethylated?

**Purpose.** Models the fully methylated fragments plasma carries at CpGs every reference cell keeps unmethylated, so that this background is removed before any cell's unmethylated-side score is read in plasma.

**Equation.** `written calls at CpGs unmethylated in every atlas cell type; amplitude fitted per sample`

**What it does.** Plasma carries fully methylated fragments at CpGs every reference cell keeps unmethylated. This background must be modeled before any cell's unmethylated-side score in plasma is read.

**IAM's Law used.** read against the law's stray level 1/(1 + D) at all-unmethylated CpGs

**How it works.** In one pass over the sample's molecules (.pat lines), stage_fragments.pat_pass collects every call at CpGs that every atlas cell keeps unmethylated (the per-cell reference's all-unmethylated list, autosomes only). For each such call it adds the law's stray level expected there: STRAY_DOMAIN(x, L, kappa) for each cell present, at that cell's own domain looseness and loose share, mixed by the Deconvolver's shares. It reports written calls per million, the law's stray level per million, their difference (the excess) with its counting standard error, the share of molecules with three or more such calls that are fully written against the law's expectation, and the written share on whole fragments. No amplitude is fitted: the background is the sample's own excess over the law's stray level, carried as its own term.

**Why it is built this way.** Plasma carries fully written molecules at CpGs that no reference cell writes. If that background is not read first, it is attributed to whichever cell is scored on its unmethylated side and appears as that cell writing more. Reading it against the law's stray level, at the looseness and loose share of the cells actually present, gives a zero set by physics: at the law, the excess is zero within counting. The excess is then reported as the sample's own term and removed before any cell's unmethylated-side score, so a right-of-1 score on that side must come from the cell, not from the background.

**How it was tested.** W_FRAG_PAT in wire_checks_fragments.py plants the all-unmethylated background at a known rate on a tiny atlas folder and recovers it over the law's stray level within its counting uncertainty (k = 2). W2 in wire_checks.py reads the per-cell meter as the excess over the law at the all-unmethylated CpGs and recovers unmethylated-side scores of 1. The background is also read before any cell is identified, at the all-unmethylated CpGs, by the per-cell stage's score-first record, which W2 covers.

**How to change or replicate it.** The site table is built by stage_fragments.tables_from_arrays and atlas_tables (the all-unmethylated list from percell_ref_v3, the stray level from STRAY_DOMAIN in the law module); the reading is in pat_pass and its record at the end of that function. Changing the all-unmethylated definition means changing percell_ref_build.py and re-packaging; changing the law's stray level means editing the law's measured inputs in stage_law_constants.py. Rerun W_FRAG_PAT and W2.

**What is new against the field.** The field knows that plasma from people without disease carries background methylation and designs markers to avoid it, typically by excluding CpGs methylated in control plasma (for example multi-CpG markers in Lehmann-Werman et al. 2016 and panel filters on cfDNA from controls). This row measures that background in each sample against the law's derived stray level, with no control plasma, and carries it as its own term before any cell is scored.

**In power-system terms.** *no-load (core) losses separated from load losses* (same job). No-load losses are present whatever the load and are subtracted before load losses are judged. The plasma background at CpGs every cell keeps unmethylated is modeled from the law's stray level and removed before any cell's unmethylated side is read.

**Other inputs.** atlas classes; the sample's own calls

**What it produces.** [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [All-bare-site background](HB_6_everything_iamcell_reports.md#res-fragment-channel-background); [Fragment-length windows](HB_6_everything_iamcell_reports.md#res-fragment-channel-windows).

**Credit.** none as a template

**Beware.** The background must be modeled in each plasma sample before any unmethylated-side score; reading those scores without it places the background on the cells.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at19"></a>
### Per-cell reference

**Basis:** DERIVED

**Read against.** DERIVED: Reference levels for other cells at X's unique CpGs come from IAM's Law module, not measured controls.

**Question.** What does every other cell look like at one cell's unique runs?

**Purpose.** Supplies, at the CpGs where only one cell type is unmethylated or methylated, the law's levels for every other cell, so that this cell's own maintenance error and de novo rate can be read inside a mixture.

**Equation.** `per cell X: its unique runs, and the law's levels of every other cell there`

**What it does.** The reference the per-cell scores use: at the CpGs where only cell X is unmethylated (or methylated), the other cells' levels come from the law, so X's own maintenance error and de novo rate can be read inside a mixture.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The per-cell reference builder takes every unique held and unmethylated run from the run table (CpG indices, first to last), and for every CpG inside a run stores every atlas cell's class, measured level, calls and domain looseness; it also stores the all-unmethylated and all-held CpG lists (at least 50 classed cells, every classed cell in the same state). stage_percell_law then scores each present cell X on its own unique runs: over the molecules overlapping those runs, a two-component mixture, X at its own fitted steady-state maintenance error or stray rate, or one of the other present cells, whose levels come from the law where they are classed held or unmethylated (EPS_DOMAIN and STRAY_DOMAIN at their own looseness and loose share) and are measured where loose, weighted by the Deconvolver's shares. The cell's held score and unmethylated score are read against the law's per-call level, so 1 is the law's reference point.

**Why it is built this way.** Unmixing gives shares, but a cell's maintenance error read out of an unmixed average is contaminated by every other cell's error. At a cell's unique runs only that cell differs; what the other cells contribute there can be predicted from the law, so the cell's own error and its own de novo rate can be read inside the mixture molecule by molecule. Using the law's levels for the other cells rather than their measured levels keeps the reading control-free. Measured levels are kept only where the law does not set them (loose sites).

**How it was tested.** W2 in wire_checks.py plants two cells at shares one half, draws molecules whole across unique runs, loose CpGs and all-unmethylated CpGs, each from one cell at its per-call level, and checks that the held and unmethylated scores read 1 (10-seed means within 2 standard errors). W_LAWPRINT reads a planted cell through stage_percell_law and checks its position against its type's point.

**How to change or replicate it.** The reference is built by percell_ref_build.py from the run table, flat blocks and looseness blocks; it is published as tier0/percell_ref_v3.npz. The scoring model is in stage_percell_law.py; constants used by the law are computed from its measured inputs and live in stage_law_constants.py. Changing the run rule means re-running the domain builder and this builder, re-packaging, and rerunning the checks W2 and W_LAWPRINT. Cells without their own kappa take the pooled value from the law constants and are flagged in the record; giving them their own value requires an unmethylated-side reading of their libraries.

**What is new against the field.** Read-level deconvolution at cell-type-specific markers is established (the UXM fragment-level method of Loyfer et al. 2023, and read-level methods such as CelFEER). This adds scoring of each cell's own maintenance error and de novo rate at its unique runs, with every other cell's level taken from the law. No prior per-cell maintenance-error reading inside a mixture against a physically derived reference has been identified.

**In power-system terms.** *expected losses of the other feeders at points one feeder owns* (same job). To separate one feeder's losses on a shared bus, the others' expected contributions at the same points are known first. At CpGs where only one cell is held or unmethylated, the law's levels for every other cell are stored so that cell's own error and stray rate can be read in a mixture.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_percell_law.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_percell_law.py), the atlas build code (published with the atlas)

**Credit.** none

**Beware.** Cell types without their own kappa use the pooled value, which is flagged.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at20"></a>
### Laboratory-split map

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Laboratory-term comparison (two protocols' discrepancy), explicitly "MEASURED BY ROLE", not law-derived.

**Question.** Does one laboratory read the same cell differently from another at particular CpGs?

**Purpose.** Maps where a second laboratory's reading of the same cell type departs from the atlas beyond counting and person noise; a uniform shift is that laboratory's term, and a regional pattern would call for a per-region calibration.

**Equation.** `the same cell types from two laboratories (atlas laboratory vs GSE173787: B cells, CD4, CD8, monocytes); per CpG z = d / sqrt(counting + person variance)`

**What it does.** Maps where a second laboratory's reading of the same cell type departs from the atlas's beyond counting and person noise. A uniform shift is the laboratory's term; a regional pattern would need a per-region calibration.

**IAM's Law used.** tests whether the single laboratory term suffices

**How it works.** The laboratory-split map compares the atlas laboratory's reading of a cell type with a second laboratory's reading of the same cell type (GSE173787: B cells, CD4 and CD8 T cells, monocytes), both counted by the chain's own counter, per unit of the Law Sphere. At each unit z = d / sqrt(counting variance + person variance). stage_atlas_layers.lab_split reads the published summary per cell type: units compared, mean z^2 overall and per side, the share of units with |z| above 3, the median differences, and the held-side ln ratio (the second laboratory's held reading over the atlas laboratory's). With the Locator's called places, it annotates each place with each cell type's z at its unit, after checking that the map and the sample have the same number of units.

**Why it is built this way.** The law's reference point is derived; a laboratory's offset is measured, and the chain divides by one term per laboratory. That is right only if the offset is uniform. A map of z per unit separates the two cases: if mean z^2 is near 1 apart from a uniform shift, the single term suffices and the held-side ln ratio is that shift; if large z clusters in particular regions, a regional calibration would be needed there. Annotating the Locator's places with z tells a researcher whether a place the Locator names is one where the two laboratories already disagree on the same cell type.

**How it was tested.** W_ATLAS_LAYERS checks that the Locator's places carry the laboratory-split z at their unit exactly from a planted map. The map's builder is not in the chain or in the atlas build code archive. No planted check yet covers z itself (two synthetic laboratories with a known uniform offset and one regional offset). The not-aligned guard (map and sample with different unit counts) is exercised by the stage but not by a planted case.

**How to change or replicate it.** The map is read from the atlas tier 0 (labsplit summary and per-cell z arrays); the reader is stage_atlas_layers.py::lab_split. Adding a laboratory or cell type requires counting its libraries with the chain's counter, building the z arrays with the builder, re-packaging and a new manifest. The map is read per Law Sphere unit, so a change in the unit definition requires rebuilding the map.

**What is new against the field.** Batch and laboratory effects are routinely mapped and corrected (ComBat and related methods; principal-component batch maps). This row reads the laboratory difference per unit against counting and person noise, to test whether a single laboratory term against the Law suffices, and carries the result to every place the Locator names. No planted check yet covers a per-unit map of the difference between two laboratories on the same purified cell type, expressed in units of counting plus person noise.

**In power-system terms.** *meter-to-meter comparison across the system (uniform offset or regional pattern)* (same job). Two metering systems are compared point by point; a uniform offset is one meter's ratio correction, a regional pattern calls for regional calibration. A second laboratory's reading of the same cell types is compared with the atlas at each unit, beyond counting and person noise.

**Other inputs.** the same chain counter on both laboratories' libraries

**Why it is measured, not derived.** a property of two laboratories' protocols, a calibration, not of the cell

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers).

**Credit.** batch maps

**Beware.** A regional pattern, rather than a uniform shift, would need a per-region calibration.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at21"></a>
### Simulation set (synthetic plasma)

**Basis:** STATISTICS

**Read against.** STATISTICS: Development set checks chain recovery against known injected values using noise/counting conventions, not law-derived reference.

**Question.** Does the chain recover known shares and scores?

**Purpose.** Builds synthetic plasma samples with known shares and scores from the atlas and its noise maps, and reads them through the whole chain to check that every share and score is recovered within its uncertainty.

**Equation.** `synthetic plasma: known cell shares + person noise (AT05, AT08) + counting noise + the chain's own counter`

**What it does.** Synthetic samples with a known answer, made from the atlas and its noise maps, read through the whole chain to check that every share and score is recovered within its uncertainty.

**IAM's Law used.** cells planted on the law's levels

**How it works.** The simulation set is a set of synthetic plasma samples with a known answer: chosen cell shares, each cell's levels drawn around the atlas level (or the law's level) with the per-person spread of its noise map and the measured correlation along the genome, counting drawn at a stated depth, with the result written in the chain's own counter format so that the whole chain reads it as it reads a sample. The answer key (shares, planted departures from the law's reference point) is kept beside it. It is not a per-sample reading. The law's constants are computed from the law's measured inputs and live in stage_law_constants.py; changes are made there and the chain's checks are rerun. At present the chain carries the building blocks as planted checks of single families (mixtures for the Deconvolver, molecules drawn whole for the Law Sphere and per-cell scores). No planted check yet covers an end-to-end set that passes through every stage.

**Why it is built this way.** Each stage's own planted check shows that the stage is right on its own input. Only a sample that passes through every stage in order shows that errors do not compound, that a share error does not become a score error, and that every reported uncertainty covers its truth at the stated rate. Making the synthetic samples from the atlas and its noise maps, rather than from an idealized model, puts the real person spread and correlation into the test. Writing them in the counter's format makes the test exercise the real code path.

**How it was tested.** Existing checks cover parts of this: W_IDENT_SHARES (planted mixtures read back unbiased, with intervals covering at their stated rate), W_IDENT_READ (the whole Deconvolver stage run on one planted sample), W2 and W6 (per-cell and Law Sphere scores read 1 on molecules drawn on the law), W_EXACT, and W_LAWREF. No planted check yet covers an end-to-end inject-and-recover test through the single command.

**How to change or replicate it.** No planted check yet covers which cells, depths and planted departures are used. Until it exists, recovery is shown family by family.

**What is new against the field.** In silico mixtures with known proportions are the field's standard validation of deconvolution (CelFiE, cfSort and others use simulated or spiked-in mixtures), and end-to-end injection and recovery is standard in cosmology pipelines, credited. This row adds planting on the law's levels, so that the recovered quantity is a distance from the law's reference point as well as a share. The method itself is established.

**In cosmology.** *the FFP10 end-to-end simulations*.

**Why cosmologists invented it.** Planck's pipeline was validated, and its errors calibrated, on full simulations of the instrument and sky, because only simulations with known inputs show what the pipeline does to real-like data.

**How IAMCell adapts it.** Synthetic samples drawn from the atlas and the law with known shares, read end to end by the one button.

**In power-system terms.** *study cases with a known answer read through the energy management system* (same job). Planted events with known answers are run through the control system to confirm it reports them correctly. Synthetic plasma with known shares and scores, built from the atlas and its noise maps, is read through the whole chain to check recovery within uncertainty.

**Other inputs.** atlas levels, noise maps, covariance

**Credit.** end-to-end simulation (inject and recover)

**Beware.** The synthetic samples are made from the atlas's own cell types and noise maps, so recovery of a cell type missing from the atlas is not tested this way.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at23"></a>
### Packaging and deposit

**Basis:** RULE

**Read against.** NONE: Engineering/packaging convention (chunking, row groups, checksums) not derived from IAM's Law or calibration/statistics.

**Question.** In what file layout and verification scheme are the atlas's per-CpG layers and reference manifest packaged and deposited so that every downstream product can be rebuilt and checked?

**Purpose.** Fixes how the atlas's per-CpG layers are chunked into Parquet files and deposited with per-file sha256 hashes, so that every downstream product can be rebuilt and verified rather than read from partial, unverifiable slices.

**Equation.** `none (data-engineering rule, not a law computation): package = { tier 0: reference manifest (< ~1 GB) } ; { tier 1: Parquet(layer x chromosome), row_group = 250,000 CpG, one column per cell } ; integrity = sha256(file) for each file`  
*Symbols:* tier 0 = small reference-manifest bundle carried in the runtime chain; tier 1 = full per-CpG, per-layer, per-chromosome Parquet tables; row group = 250,000 CpG rows per Parquet chunk; column = one cell per column; sha256 = per-file checksum verified on fetch

**What it does.** This row fixes how the DNA methylation atlas's CpG-level layers (methylation calls and related per-cell tracks) are chunked into Parquet files by layer and chromosome, with one column per cell and 250,000-CpG row groups, and deposited with per-file sha256 hashes to Zenodo and a data storage location. It matters because every other instrument row that reads atlas CpG data depends on this exact packaging and checksum scheme to fetch and rebuild tier 0/tier 1 products reproducibly rather than reading partial, unverifiable slices.

**IAM's Law used.** none: this is a packaging/storage/verification rule for the atlas data, not a measurement on IAM's Law or any derived law quantity

**How it works.** The packaging step writes tier 1 as one Parquet file per layer and chromosome (layers m, n, d1, c1, sigma2, cls, law_level, brill10, x250, plus one sites file per chromosome with region, array flag, mask bits, fragment window and the catch-all states), each with columns cpg, pos and one column per cell, in row groups of 250,000 CpGs, zstd-compressed. Tier 0 holds the dictionary, the stable identifiers, runs, loose domains, summaries, the per-cell reference and the unit tables. A manifest lists every file with its size, sha256, rows and CpG range. In the chain, stage_iamcell_atlas reads only through the manifest: it checks size always and sha256 the first time a file is opened, refuses a file that fails, and never falls back to an older atlas.

**Why it is built this way.** The full atlas is about 25.7 GB; most readings need a few layers at a few CpGs. Splitting by layer and chromosome with fixed row groups lets a reader fetch only the groups that hold its CpGs, which is how the Deconvolver reads 6,646 markers without loading the genome. One column per cell matches how readings select cells. Checksums on every file are what make the reference a fixed instrument: a reading is valid only if the atlas it was read against is exactly the published one, and the bundle records which atlas that was.

**How it was tested.** W1 in wire_checks.py reads a synthetic atlas folder through its manifest, returns a planted slice, and refuses a file with one bit changed. W_IDENT_LAYOUT reads markers across chromosomes and small row groups through the same reader.

**How to change or replicate it.** Row-group size (RG = 250,000) and the layer list are in atlas_package.py; the reader is stage_iamcell_atlas.py (root, manifest, checked, layer, tier0). A new layer needs a builder output, an entry in the packaging layer list, a name in the reader's LAYERS tuple, and a new manifest; every stage refuses the old manifest's files once the folder changes. Re-run W1 and W_IDENT_LAYOUT.

**What is new against the field.** Chunked columnar storage with checksums and public deposit is established data practice. This row claims only the package's design for this atlas and the rule that the chain reads nothing it has not verified. Manifest-checked reading with refusal on any mismatch and no fallback is common in software supply chains; its use as the gate of every reading on a methylation reference is this work's practice, not a new method.

**In power-system terms.** *none* (none). No grid counterpart: this is a data-packaging and deposit rule (files, chunks, hashes), not a reading of the system.

**Other inputs.** Tier thresholds (tier 0 under about 1 GB), row-group size of 250,000 CpG, one-column-per-cell convention, sha256 checksum per file, the atlas build code (published with the atlas), Zenodo deposit target, and documentation references (book chapter ch:atlasv3, SOP, Decoder section 21b).

**Credit.** Zenodo v3 deposit; sha256 checksums listed; the atlas build code (published with the atlas); book chapter ch:atlasv3 (p6_14d_atlas_v3.tex); SOP "The IAMCell atlas (v3)"; Decoder "21b. The IAMCell atlas (v3): how to rebuild every product".

**Beware.** Check each file's sha256 before reading.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at24"></a>
### Constitutively methylated background

**Basis:** DERIVED

**Read against.** DERIVED: A_CONTROL_FREE with EPS_LAW sets the error-rate reference used to call constitutive methylation.

**Question.** Which CpGs are methylated in every cell type?

**Purpose.** Identifies the CpGs every cell type keeps methylated; each call there is unmethylated with probability set by the laboratory term times the law's steady-state maintenance error, so they read the maintenance error of whatever DNA is present without needing to know its cell.

**Equation.** `CpGs where every classed cell (>= 50 of 74) holds and none is unmethylated or loose`

**What it does.** The CpGs every cell keeps methylated. Each call there is unmethylated with probability T eps_law, so they read the maintenance error of whatever DNA is present without needing to know its cell.

**IAM's Law used.** Calls **Reference maintenance error per methylated CpG** (`EPS_LAW`).

**How it works.** stage_atlas_layers.constitutive_background takes the CpGs every classed atlas cell holds (the per-cell reference's all-held list: at least 50 classed cells, all held), leaves out set-aside CpGs, and sums the sample's steady-state maintenance errors and held opportunities there with the same per-CpG molecule counts the Law Sphere reads. The law's steady-state maintenance error at each of those CpGs is EPS_DOMAIN at that CpG's domain looseness (the atlas x layer) and each present cell's own loose share, mixed in the Deconvolver's shares and weighted by the sample's opportunities. The reading is A_CONTROL_FREE(rate, law steady-state maintenance error) = rate / (ATLAS_TERM_LAW x law steady-state maintenance error), with its counting standard error, the operating half-width OPERATING_HALFWIDTH(se, SD_PERSON_LN_HELD), and an exceedance when ln A lies beyond it. Without cell shares the reading is not assessable.

**Why it is built this way.** At CpGs every cell keeps methylated, an unmethylated call is a maintenance loss whatever cell the molecule came from, so the maintenance error of all the DNA present can be read without first naming its cells. The law's steady-state maintenance error there is not one flat number: it depends on how loose the domain around each CpG is in each cell, so the reference is computed CpG by CpG and mixed in the cells actually present. Dividing by the laboratory term puts the reading on the law's scale, with 1 the reference point and more writing to the right. The operating range combines the sample's own counting uncertainty with the person-to-person width, so an exceedance is beyond both.

**How it was tested.** W_ATLAS_LAYERS plants steady-state maintenance errors at the law's steady-state maintenance error as the atlas laboratory reads it at each all-held CpG (EPS_DOMAIN at the planted looseness and the planted cells' loose shares) and checks that the reading is 1, that at 1.3 times it reads 1.3 with an exceedance above in every seed, and that allelic-candidate CpGs planted as all errors are left out (10-seed means within 2 standard errors of the mean).

**How to change or replicate it.** The all-held list is built in percell_ref_build.py (50-cell rule); the reading is stage_atlas_layers.py::constitutive_background and the looseness lookup ::_x_at. The law pieces (EPS_DOMAIN, A_CONTROL_FREE, EPS_LAB, OPERATING_HALFWIDTH, SD_PERSON_LN_HELD, ATLAS_TERM_LAW) are constants computed from the law's measured inputs, held in stage_law_constants.py. Changes are made there and W_ATLAS_LAYERS is rerun. The person width SD_PERSON_LN_HELD is a measured input, one number for every type; changing it changes the operating range and therefore which readings are called exceedances, not the reading itself.

**What is new against the field.** Maintenance failure rates have been estimated from hairpin-bisulfite data (Genereux et al. 2005; Fu et al. 2010, which also modeled conversion error), and error rates have been read at sites known in advance to be methylated (Wreczycka et al. 2017). This row reads a sample's maintenance error at the constitutively methylated CpGs against the law's steady-state maintenance error at each CpG, without control samples and without naming the cells. That reference is new to this work.

**In power-system terms.** *losses read on the always-energized trunk, whatever is connected* (same job). Losses on a section every feeder passes through can be read without knowing which feeder carries the load. At CpGs every cell keeps methylated, each unwritten call has the laboratory term times the law's steady-state maintenance error as its chance, so the maintenance error of whatever DNA is present is read without knowing its cell.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**What it produces.** [Atlas layers applied to this sample](HB_6_everything_iamcell_reports.md#res-atlas-layers).

**Credit.** constitutively methylated regions (field term)

**Beware.** The reading covers the whole mixture, not one cell type.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at25"></a>
### Atlas dictionary (one entry per cell type)

**Basis:** MEASURED

**Read against.** NONE: Row explicitly states this is measured layout from data; law gives levels not layout; no law/calibration/stat reference involved.

**Question.** What is each cell type's layout and nearest relatives?

**Purpose.** Holds one entry per cell type: its PMD fraction, its methylated, unmethylated and loose shares, and its two nearest relatives; the per-cell scores take each cell's L and kappa from here.

**Equation.** `Per cell type: the two nearest relative cell types (determined from data), PMD fraction L, layout shares, and reference looseness context.`

**What it does.** One entry per cell type: its PMD fraction, its methylated, unmethylated and loose shares, and its two closest relatives. The per-cell scores take each cell's L and kappa from here.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Unmethylated-side amount** (`NB_BARE`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The dictionary builder writes one entry per atlas cell from stored atlas products. It finds each cell's two nearest relatives by genome-wide agreement of law classes on a 1-in-37 subsample of CpGs. It counts the cell's birth marks at three levels of uniqueness (no other cell shares the class; all but its nearest relative; all but its two nearest) as CpGs and as runs (at least 3 CpGs, gaps under 1 kb) per class, with each run's domain looseness against 1/e, region, array CpGs and distances to the nearest loose-domain edge and the nearest run of the other class. It picks the scoring set as the first level with at least 20 held plus unmethylated runs. It adds the cell's loose share, donors, median purity and the median of its libraries' readings on the law. The chain takes each cell's L and kappa from this entry.

**Why it is built this way.** Each per-cell reading needs the cell's own layout numbers (its loose share L for the domain term, its kappa for the unmethylated side) and needs to know whether the cell has a set of places that belong to it alone. Close relatives share most of their layout, so uniqueness is relaxed one relative at a time rather than abandoned, and the entry states which level the cell is scored at. Relatives are determined by the data's own class agreement. Keeping everything about a cell in one manifest-checked entry means every stage reads the same numbers. The law's constants are computed from its measured inputs and live in stage_law_constants.py; changes are made there and the chain's checks are rerun.

**How it was tested.** W_IDENT_LAYOUT checks that each cell's L and kappa are read from the dictionary exactly and that a cell without kappa is blank. W_ATLAS_LAYERS and W_LAWPRINT build synthetic dictionaries and check the readings that use L, kappa and the covariance by lag. No planted check yet covers the dictionary builder (relatives, birth-mark counts, scoring-set rule). The five cells with no scoring set are reported in the dictionary itself.

**How to change or replicate it.** The rules (MINCLS = 50, SUB = 37, GAP = 1000 bp, MINC = 3, the 20-run scoring threshold) are in atlas_dictionary.py; L and kappa are carried from the unmethylated-side reference through the completion builder. Re-run the dictionary builder, re-package tier 0 and the manifest, then the checks above. Each cell's law numbers in the entry are medians of the per-library readings, so a re-reading of the libraries also changes the dictionary.

**What is new against the field.** Cell-type marker catalogs, low-methylated regions, valleys and partially methylated domains are the field's, credited (Loyfer et al. 2023; Burger et al. 2013; Xie et al. 2013; Lister et al. 2011). This row gathers them per cell with the law's numbers (loose share, kappa, readings on the law) and a stated scoring level for each cell. The catalog form is ordinary; the law's numbers per cell are this work's.

**In power-system terms.** *equipment record per unit (rating, loading class, nearest sister units)* (same job). Each unit's record holds its rating, its loading class and its sister units. Each atlas cell's entry holds its PMD fraction, its held, unmethylated and loose shares and its two nearest relatives; per-cell scores take each cell's loose share and response from here.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.12 (Link 3: how the unwritten side answers its domain); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** a property of the cell type's layout in the reference libraries (which CpGs it keeps methylated, unmethylated or loose), read from data; the law gives the levels, not the layout

**In the chain.** the atlas build code (published with the atlas)

**Credit.** cell-type-specific markers (Loyfer 2023), LMRs, valleys, PMDs (credited)

**Beware.** No planted check yet covers unique scoring sets for five cell types, including adipocytes and CD4 and CD8 T cells; four cell types rely on marks shared with their nearest relative and one on marks shared with two.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at26"></a>
### Law fingerprint per library

**Basis:** DERIVED

**Read against.** DERIVED: Each library's readings come from its chain's own Law Sphere (EPS_LAW/L_STAR-derived scale), per the equation/basis.

**Question.** What does the law read in each reference library?

**Purpose.** Reads each reference library on the law with the same chain that reads a sample, so that every atlas cell type has its own readings on the law's scale; tested, these readings are set by the cell type and name the cell well above chance.

**Equation.** `per library: steady-state maintenance error, L, n_h, n_b, kappa, ln D, t from the chain's own Law Sphere`

**What it does.** Each reference library read on the law by the same chain that reads a sample, so every atlas cell type has its own readings on the law's scale.

**IAM's Law used.** Calls **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Response of the unmethylated side** (`KAPPA_OF`).

**How it works.** Every atlas library was read on the law by the chain's own stage functions, exactly as a sample is read: the control-free held reading (stage_law_expect) and the unmethylated side (stage_bare_side: n_h, n_b, kappa, ln D, t, active demethylation (TET) share, the meter), with the library's loose share L. The table is published in tier 0 (lawprint_libraries.csv). stage_lawprint.type_points keeps libraries with use = 1 and takes each type's point as the median of its libraries: ln A, ln D read through l* = 1/e, L and kappa, plus the held numbers E_hold, phi and l* computed from A with law-module functions (EPS_DOMAIN, E_OF_EPS, PHI_OF_ODDS, LSTAR_OF_E0, N_HELD). A found cell's own numbers are then compared with its type's point on two axes, held and unmethylated, with half-widths from OPERATING_HALFWIDTH.

**Why it is built this way.** Naming a cell by its address (the Deconvolver) and scoring it on the law are two separate readings. A second question is whether the found cell's own law numbers sit where its cell type's law numbers sit; if they do not, the cell is either misnamed or departs from its type. Reading the reference libraries with the same functions that read the sample makes the comparison like with like. At A = 1 the held numbers return the law module's E_HOLD, PHI and L_STAR exactly, so the type points are on the law's own scale. Positive departures are right of the type's point, more writing.

**How it was tested.** W_LAWPRINT in wire_checks.py checks that at A = 1 the held numbers equal E_HOLD, PHI and L_STAR to 1e-9; that a planted cell off the law sits inside its own type's operating range on both axes, its own type is the nearest named by the law, a far type is not, and a library with use = 0 is not used; and that the same cell planted with three times its type's stray writing is an exceedance right of its type's point on the unmethylated axis and inside on the held axis.

**How to change or replicate it.** The table is produced by the library-reading script in the atlas build code (lawprint_read.py, run per library on its stored chain counts) and published in tier 0; the type point and comparison are in stage_lawprint.py (type_points, cell_numbers, compare). Re-reading the libraries after a change in the law module or in the stage functions requires re-running the script on every library, re-publishing the table, and re-running W_LAWPRINT.

**What is new against the field.** The field compares a sample with reference cell types by correlation or deconvolution. This row reads each reference library against the law's reference points, computed in stage_law_constants.py from the law's measured inputs, and names a cell by where its law numbers fall relative to each type's point, as a second, independent naming channel. Credited beside it: the spectral consistency check of separated components (Planck 2016) and template matching of source colors (Bolzonella et al. 2000). No planted check yet covers per-library reading of a methylation atlas against a physical law.

**In power-system terms.** *test record of each reference unit, made with the in-service test set* (same job). Reference units are tested with the same test set used in service, so their records compare directly. Every atlas library is read on the law by the same chain that reads a sample, so each cell type has its own readings on the law's scale.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); e, the TET share of losses (read in the sample); t, the strays' traffic (read in the sample)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.8 (The domain law: why each cell type sits where it does); 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell); [Island excess per cell](HB_6_everything_iamcell_reports.md#res-each-cell-island-excess); [Cells not detected for scoring](HB_6_everything_iamcell_reports.md#res-each-cell-not-detected); [Cells separated on the law](HB_6_everything_iamcell_reports.md#res-each-cell-separated).

**Credit.** none (performance readings per cell type are IAM's)

**Beware.** Libraries that fail the purity rule are excluded (149 of 156 kept).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at27"></a>
### Signal stacking with brilliance weights

**Basis:** DERIVED

**Read against.** DERIVED: stacking at the law's level, weighted by brilliance

**Question.** How much of cell X is present, adding up all its markers?

**Purpose.** Adds the evidence for one cell type over all its markers, weighting each by its informativeness, so that a cell present at a small share in a cfDNA mixture becomes visible.

**Equation.** `S_X = sum over X's identifiers i of w_i (written calls at i), w_i = brilliance_i / noise`

**What it does.** Adds the evidence for one cell type over all its markers, weighting each by how informative it is, so a cell present at a small share becomes visible.

**IAM's Law used.** the reference at each marker is the law's level ([Reference methylation level per CpG](#row-at03))

**How it works.** stage_atlas_layers.identifier_stack reads the stable identifiers (tier 0: identifiers stable across persons with brilliance at 30 calls of at least 1), each with its cell, the law's level for that cell l, the other cells' mean o, and the weight w = brill10. Set-aside CpGs and identifiers outside the sample's range are left out. Per cell it forms the matched filter f = sum_i w_i sgn(l_i - o_i)(k_i - n_i o_i) / sum_i w_i n_i |l_i - o_i|, with k_i of n_i the sample's methylated calls at identifier i, which estimates the cell's share; its counting error from the binomial variance at the stacked share; and S_X = sum_i w_i k_i beside its value with none of the cell's DNA, sum_i w_i n_i o_i. Output per cell: stacked share, its standard error and their ratio, S_X and S_X without the cell, identifiers and calls used.

**Why it is built this way.** A cell at a small share leaves too little at any single marker to be seen; adding all its markers, each weighted by how well it separates that cell, gathers the evidence into one number. The filter compares the sample with the other cells' mean at each identifier and measures the excess toward the cell's own level, normalized so that the result is a share. The cell's level is the law's level rather than a measured mean, so the stacked share is read against the law. Brilliance weights favor identifiers with a wide, stable gap. Reporting S_X beside its value without the cell gives the zero against which presence is judged.

**How it was tested.** W_ATLAS_LAYERS plants a present cell at share 0.05 and an absent cell at 0 and recovers 0.05 and 0 (10-seed means within 2 standard errors), with chrX identifiers planted fully written left out. W_IDENT_SHARES checks that the Deconvolver's matched filter is unbiased for planted cells and that the stacked signal of absent cells has mean 0. Both checks judge the mean over seeds against its standard error of the mean, k = 2, the agreed bar.

**How to change or replicate it.** The stable identifier table is built by atlas_complete.py (stability, brilliance, law level) and published in tier 0; the stack is stage_atlas_layers.py::identifier_stack. Changing the weight (for example to brill30) or the stability rule means re-publishing the table and re-running W_ATLAS_LAYERS and W_IDENT_SHARES. The law_level column in the identifier table comes from the completion builder's law level layer, so a change in the law module also requires re-publishing the table.

**What is new against the field.** Signal stacking is established in astronomy and cosmic microwave background analysis (galaxy and CMB stacking), credited, and aggregating signal over many methylation markers to detect a small fraction is common in cell-free DNA work (for example CancerDetector, Li et al. 2018; cfSort). This row adds a matched filter whose reference at each identifier is the law's level, weighted by the atlas's brilliance. The aggregation idea is the field's.

**In power-system terms.** *detection of a small hidden injection from its residual signature* (same job (link weak: for review)). A small source is found by summing the residuals across many measurements weighted by how well each sees it. One cell's evidence is summed over all its identifiers, each weighted by its informativeness, so a cell present at a small share becomes visible.

**Other inputs.** markers ([Cell-type-specific markers (identifiers)](#row-at10)), brilliance ([Marker informativeness per CpG (brilliance)](#row-at09))

**In the chain.** [stage_atlas_layers.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_atlas_layers.py)

**Credit.** signal stacking (galaxy and CMB stacking)

**Beware.** Cell types with few markers gain little from stacking.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-at28"></a>
### Fragment channel: size, footprint, fuzziness

**Basis:** MEASURED

**Read against.** NONE: Plain per-sample fragment measurements; basis MEASURED, no law pieces listed, not reference-compared.

**Question.** What do cfDNA fragment lengths and positions say about each domain?

**Purpose.** Reads cfDNA fragmentomics beside methylation (the short-to-long ratio, the nucleosome footprint at open chromatin and the sharpness of nucleosome positioning), split by PMD and HMD.

**Equation.** `F1 = short (100-150 bp) / long (151-220 bp) fragments, genome-wide and per loose and highly methylated domain; nucleosome footprint; positioning fuzziness`

**What it does.** Fragmentomics read beside methylation: the short-to-long ratio, the nucleosome footprint at open chromatin and how sharply nucleosomes are positioned, split by PMD and HMD.

**IAM's Law used.** tested by these readings: positioning fuzziness rises with domain looseness x

**How it works.** From an aligned paired-end BAM, stage_fragments.fragments_from_bam keeps proper pairs on autosomes at mapping quality 30 or more and records each fragment's start and length (up to 1,000 bp). size_profile counts short (100-150 bp) and long (151-220 bp) fragments genome-wide with a counting standard error, per 5 Mb bin, as a length histogram, and split at the law's l* = 1/e into firm (x at most l*) and loose domains by each fragment's midpoint. footprint measures, at each cell's unique unmethylated runs, fragment midpoints within half a core of the run center against the 1-3 kb flanks: 1 minus center density over flank density, with Poisson error, and shares from the footprints. sharpness takes sub-nucleosomal fragments (100-146 bp), the phase of one end relative to the other modulo 10.4 bp, and reports its circular standard deviation with a block-jackknife error, overall and firm against loose.

**Why it is built this way.** Where and how DNA was cut is a second, independent record of the chromatin a fragment came from: open chromatin at a cell's unmethylated runs is less protected, and loose domains are expected to hold nucleosomes less sharply. Reading fragments beside methylation lets the two meters check each other on the same sample. Splitting at l* = 1/e puts the fragment readings on the law's own domain boundary, so the candidate relation (positioning fuzziness rising with looseness) can be tested; no law function is called on fragment data. A .pat file carries no fragment ends, so these readings require a BAM and say so otherwise.

**How it was tested.** W_FRAG_BAM in wire_checks_fragments.py reads a planted paired-end BAM (junk reads skipped and counted exactly) on a tiny atlas folder and recovers the planted size profile, footprint, sharpness and discordance; .pat-only, single-end and hg38 inputs return not available with their reason and no number. The tiny atlas folder carries planted domain looseness, so the split at l* is exercised. The candidate relation between fuzziness and looseness is reported as loose minus firm with its error, not judged.

**How to change or replicate it.** The classes (SHORT_BP, LONG_BP), bin (DELFI_BIN_BP), mapping quality (MAPQ_MIN), footprint center and flanks (CENTRE_BP, FLANK_BP), helical repeat and jackknife blocks are constants in stage_fragments.py; the functions are fragments_from_bam, size_profile, footprint, sharpness. The run needs --bam or --fragment-bam. After a change re-run W_FRAG_BAM. The domain split needs atlas v3 and a BAM on hg19, the atlas's numbering; otherwise the domain part says not available.

**What is new against the field.** Fragment size ratios (DELFI, Cristiano et al. 2019), nucleosome footprints at open sites (Snyder et al. 2016; Griffin, Doebley et al. 2022) and positioning fuzziness (NucleoATAC, Schep et al. 2015) are established, credited. This row adds their split at the law's domain boundary 1/e and their reading at each atlas cell's unique unmethylated runs beside the same sample's methylation readings.

**In power-system terms.** *independent second measurement system beside the main one* (same job (link weak: for review)). A synchrophasor channel runs beside SCADA on different physics and different meters, as a check on the main estimate. Fragment size, nucleosome footprint and positioning sharpness are read beside methylation, split by loose and highly methylated domains.

**Other inputs.** the sample's fragments; domains ([PMDs and HMDs (loose and highly methylated domains)](#row-at11)); 147 bp core, 10.4 bp helical repeat

**Why it is measured, not derived.** a property of each sample's fragments

**What it produces.** [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [All-bare-site background](HB_6_everything_iamcell_reports.md#res-fragment-channel-background); [Fragment-length windows](HB_6_everything_iamcell_reports.md#res-fragment-channel-windows).

**Credit.** DELFI (Cristiano et al. 2019); Griffin (Doebley et al. 2022)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t01"></a>
### Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)

**Basis:** STATISTICS

**Read against.** STATISTICS: Bayesian MCMC posterior summary is a statistical convention, no law module pieces listed.

**Question.** What is each cell type's level at each array CpG, with its interval?

**Purpose.** Fits the array atlas as a Bayesian hierarchical model (Markov chain Monte Carlo, No-U-Turn sampler), giving each cell type at each array CpG a posterior level with its interval and each source study its own offset, so array deconvolution and scoring carry the reference's uncertainty.

**What it does.** Bayesian hierarchical fit of the array atlas: every cell type at every CpG gets a posterior mean and interval, every source an offset term.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** The array atlas was fitted as a Bayesian hierarchical model: at each array site, each cell type's level, each source's offset and the person-to-person spread are parameters, and the No-U-Turn sampler (NumPyro) draws from their joint posterior. The fit ran over 813,951 sites in 700 blocks and stores, for every site and cell, the posterior mean, the 95 % range, the number of observations, R-hat and the effective sample size, plus 100 posterior draws per block. The chain reads the posterior summaries through the compact copy; the draws and diagnostics are in the public deposit.

**Why it is built this way.** A reference used to identify cells should carry its own uncertainty: a level averaged from two donors and one source is less certain than one from twenty donors and five sources, and a deconvolution that ignores this over-trusts the thin ones. Sampling the full posterior returns every level with its interval and makes source offsets explicit. A convergence diagnostic at every site, as cosmological chains report, tells a user which reference values to trust before using them; flagged values are kept with the flag.

**How it was tested.** Convergence diagnostics are stored per site and cell (0.42% of values at R-hat of 1.01 or above, and 13 divergent transitions in 700 blocks, per the atlas documentation). F2 in release_check_v4.py checks the compact copy's hashes. No planted check in wire_checks.py refits synthetic data with known levels and offsets; no recovery test of the sampler setup yet exists.

**How to change or replicate it.** The fit's environment and records are under Biological_Physics/MethylPhys/atlas/v2 (environment requirements, inputs, records) and the fit record named in the atlas documentation; the outputs are exported to the compact copy in atlas/v2.1. Any change to the model, priors or inputs requires a full refit, re-export, new manifests and the release check. The compact copy carries only the posterior summaries and the donor spread; R-hat and effective sample size are in the full atlas file in the deposit.

**What is new against the field.** Markov chain Monte Carlo (Metropolis et al. 1953), the No-U-Turn sampler (Hoffman and Gelman 2014) and NumPyro (Phan et al. 2019) are established, as is MCMC parameter estimation in cosmology (CosmoMC, Lewis and Bridle 2002), all credited. Bayesian hierarchical models with MCMC are used in methylation analysis. This row claims only the application: a cross-source array reference with source offsets and per-site convergence records.

**In power-system terms.** *parameter estimation with uncertainty from many sources* (same job (link weak: for review)). Network parameters such as line impedance are estimated from many measurement sets, each with its own offset, and stored with their uncertainty. The array atlas was fitted as one Bayesian model over many sources, giving each cell's level at each site with its interval and each source its own offset.

**Credit.** Metropolis N., Rosenbluth A.W., Rosenbluth M.N., Teller A.H. & Teller E. (1953) J. Chem. Phys. 21:1087-1092, doi 10.1063/1.1699114; Hoffman M.D. & Gelman A. (2014) J. Mach. Learn. Res. 15:1593-1623 (NUTS); Phan D., Pradhan N. & Jankowiak M. (2019) arXiv:1912.11554 (NumPyro); in cosmology: Lewis A. & Bridle S. (2002) Phys. Rev. D 66:103511, doi 10.1103/PhysRevD.66.103511 (CosmoMC)

**Beware.** Cell types with few libraries or a single source get wide posterior intervals; this is the array atlas only, not the sequencing atlas.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av01"></a>
### IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)

**Basis:** MEASURED

**Read against.** CALIBRATION: 

**Question.** What is the methylation level of each of 79 purified cell types at each of 813,951 array sites, read across laboratories and platforms as one reference?

**Equation.** `level[site, cell] = posterior mean of a hierarchical model: observation = level[site, cell] + offset[source] + noise; fitted by the No-U-Turn sampler in 700 blocks`

**What it does.** The reference the array route reads against. Twenty-one sources, arrays and sequencing from many laboratories, are fitted together; each laboratory's offset is fitted apart from the cells, so the same cell measured by two laboratories is one reference cell. Every value is a posterior mean with its 95 % range, its observation count and its convergence certificate.

**IAM's Law used.** none: a measured reference of purified cells, the array route's identity map; the law's levels reach arrays through the array transfer (see the array route).

**How it works.** Each of the three parquet parts holds a block of cell columns over all 813,951 sites. The array Deconvolver, array identification and the array law module read the level of each cell at the sample's probes.

**Why it is built this way.** One reference across laboratories and platforms avoids one table per laboratory, whose differences would be read as biology. Fitting the offsets beside the cells is the standard way to make one map from many instruments.

**How it was tested.** Held-out cells from independent laboratories that share no contributor with any source, and head-to-heads against the two published reference atlases of human cell types (one on arrays, one on sequencing), on the jobs each was built for: three of three bars met against each, with the bars sealed before the atlas existed. The array Deconvolver's planted test (stage_deconv_v21 planted) and W_ARRAY_ID read it.

**How to change or replicate it.** A new cell type or source is added by refitting the hierarchical model with it, writing new parquet parts and a new compact_manifest.json, and rerunning the array checks.

**What is new against the field.** Purified-cell array references exist (published array atlases of blood and tissue cell types). New here: one reference across 21 sources and both platforms with the laboratory offsets fitted apart, and every value carried with its posterior range, observation count and convergence certificate.

**In cosmology.** *one sky map made from many detectors' scans, each scan's offset fitted beside the sky (destriping)*.

**Why cosmologists invented it.** Planck's detectors each carried their own offsets and drifts; fitting every scan together with its offset gives one map in which the same sky read by two detectors is one sky, not two.

**How IAMCell adapts it.** Every source laboratory's offset is fitted apart from the cells in one hierarchical model, so a cell measured by two laboratories becomes one reference cell.

**In power-system terms.** *the system model built from every substation's telemetry, each meter's bias fitted* (method). One model of the system from all the meters, each meter's own bias estimated beside the state, so two meters reading one bus agree.

**Other inputs.** purified-cell arrays (450K, EPIC) and sequencing libraries from 21 sources; the site table (AV07)

**Why it is measured, not derived.** Which sites a cell type holds and which it leaves unmethylated is the cell's identity, written as the cell type formed; IAM's Law gives what a held or unmethylated site should read, not which sites a cell holds.

**Credit.** Hierarchical Bayesian fitting with the No-U-Turn sampler (Hoffman and Gelman 2014); purified-cell array references of the field

**Beware.** Arrays read the sites their probes cover; the rest of each cell's identity is invisible to them ([Array probe coverage](#row-at14), [Array-blind regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09)). Where a cell's sources never measured a site the value is blank, never imputed.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av02"></a>
### IAM-Atlas v2.1: the 95 % range of every reference value

**Basis:** STATISTICS

**Read against.** CALIBRATION: 

**Question.** How well is each reference value known?

**Equation.** `mu_lo, mu_hi = 2.5th and 97.5th percentiles of the posterior draws at each site and cell; spread = (mu_hi - mu_lo) / 3.92`

**What it does.** Every reference value carries its 95 % range from the sampler's posterior draws, so a deconvolution or marker search built on the atlas can carry the reference's own uncertainty.

**IAM's Law used.** none (the reference's uncertainty)

**How it works.** Read beside the level at each probe; the array Deconvolver's error budget and the array noise index use the spread.

**Why it is built this way.** A reference value without its uncertainty cannot say how far a sample may depart from it by chance.

**How it was tested.** 0.42 % of values sit at R-hat 1.01 or above, and the whole fit had 13 divergent transitions in 700 blocks; flagged values are kept with the flag.

**How to change or replicate it.** Regenerated with the fit (AV01).

**What is new against the field.** Error bars on every reference value of a cell-type atlas, from the full posterior.

**In cosmology.** *posterior parameter estimation with full uncertainty*.

**Why cosmologists invented it.** Cosmologists sample the posterior so every parameter is reported with its full uncertainty, not a point value.

**How IAMCell adapts it.** Every cell-site value of the atlas is a posterior with its 95 % range.

**In power-system terms.** *the accuracy class of each meter* (analogy). Every reading carries the accuracy of the meter that made it.

**Other inputs.** the posterior draws of AV01

**Credit.** Markov chain Monte Carlo posteriors, as in cosmological parameter estimation

**Beware.** The range is the reference's own uncertainty; the spread between people is AV03.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av03"></a>
### IAM-Atlas v2.1: donor spread per site (the next person, not only the average)

**Basis:** MEASURED

**Read against.** CALIBRATION: 

**Question.** At each site and cell, how much does a new person's cell vary around the reference value?

**Equation.** `donor_sd[site, cell] = the donor-level standard deviation of the hierarchical model`

**What it does.** The fit separates how well each cell's average is known (AV02) from how much a new person's cell varies around it. The Deconvolver reads it as part of each marker's weight.

**IAM's Law used.** none (a property of people)

**How it works.** The array Deconvolver weights each marker by the reference spread, which includes the donor spread.

**Why it is built this way.** A deconvolution weighted only by how well the mean is known would trust markers that vary from person to person.

**How it was tested.** Read by the array Deconvolver's planted test and the held-out validation of AV01.

**How to change or replicate it.** Regenerated with the fit (AV01).

**What is new against the field.** Separating sample variance from the error on the mean, site by site, in a cell-type atlas.

**In cosmology.** *cosmic variance*.

**Why cosmologists invented it.** How well the average sky is known is a different question from how much one realization varies; cosmic variance is the spread a different sky would show.

**How IAMCell adapts it.** The donor spread is the spread a different person would show, kept apart from the error on the mean.

**In power-system terms.** *unit-to-unit variation within a class* (same job). Units built to one design differ slightly; that spread is part of the operating range.

**Other inputs.** the hierarchical fit (AV01)

**Why it is measured, not derived.** How much people differ is a property of the population, not of the law.

**Credit.** hierarchical models of donor variation

**Beware.** Cells with few donors carry a wide or unstable spread.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av04"></a>
### IAM-Atlas v2.1: convergence certificate and observation count at every value

**Basis:** STATISTICS

**Read against.** CALIBRATION: 

**Question.** Did the sampler settle at this value, and how many observations stand behind it?

**Equation.** `R-hat (Gelman-Rubin) and effective sample size per site and cell; n_obs per site and cell; blank where n_obs = 0`

**What it does.** Every value carries its convergence statistic and the number of observations behind it. Where a cell's sources never measured a site the value is left blank and masked, never imputed.

**IAM's Law used.** none (statistics)

**How it works.** A reading uses a site only where the cell's value exists; flagged values are kept with their flag.

**Why it is built this way.** A reference value the sampler did not settle on, or an imputed one, would pass into every deconvolution unseen.

**How it was tested.** 0.42 % of values at R-hat 1.01 or above; 13 divergent transitions in 700 blocks.

**How to change or replicate it.** Regenerated with the fit (AV01).

**What is new against the field.** A convergence certificate stored at every value of a reference atlas.

**In cosmology.** *the Gelman-Rubin convergence statistic of every cosmological chain; masks, never filling*.

**Why cosmologists invented it.** No cosmological chain is reported without its R-hat; where the galaxy hides the sky, cosmologists mask it rather than paint it over.

**How IAMCell adapts it.** R-hat and the observation count at every atlas value; unmeasured sites masked, never imputed.

**In power-system terms.** *data quality flags on each telemetry point* (method). Every point carries a quality flag; a point that was never metered is shown as missing, never estimated.

**Other inputs.** the fit (AV01)

**Credit.** Gelman and Rubin 1992

**Beware.** R-hat certifies the sampler, not the sources.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av05"></a>
### IAM-Atlas v2.1: the site table and its genome keys

**Basis:** RULE

**Read against.** CALIBRATION: 

**Question.** Which CpG does each atlas site measure, on hg19, on GRCh38 and in the sequencing numbering?

**Equation.** `sites.parquet: one row per site (813,951); sites_sequencing_key.parquet: each site's CpG number in the hg19 numbering the sequencing route uses; sites_key_hg38: each EPIC v1 probe's CpG position on GRCh38`

**What it does.** The keys that let the array route meet the sequencing route: array identification numbers probes by their CpG through the sequencing key (marker halves, block bootstrap), and the birthmark stack reaches the probes that carry the sequencing atlas's identifiers.

**IAM's Law used.** none (a data rule)

**How it works.** Each probe's CpG number is looked up once per run; probes the annotation does not place are left out.

**Why it is built this way.** Without one numbering, an array sample could not be split into genome blocks or met with the sequencing atlas's layers.

**How it was tested.** W_ARRAY_ID reads probes through the key; the GRCh38 key records its source file's sha256.

**How to change or replicate it.** Rebuilt from the manifests and the annotation; record the new source checksum.

**In cosmology.** *the pointing solution (which sky position each detector sample saw)*.

**Why cosmologists invented it.** Every sample is useless without knowing where on the sky it was taken.

**How IAMCell adapts it.** Every probe is placed at its CpG in each genome numbering.

**In power-system terms.** *the point-to-device map* (method). Every telemetry point traced to the device it is labeled as.

**Other inputs.** the Illumina manifests; the public Infinium annotation (zhou-lab/InfiniumAnnotationV1) for GRCh38

**Credit.** Illumina manifests; Zhou et al. Infinium annotation

**Beware.** Probes the annotation does not place have no key.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av06"></a>
### IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)

**Basis:** RULE

**Read against.** CALIBRATION: 

**Question.** Where does each atlas site sit on the equal-area sphere the array Globe draws?

**Equation.** `sky_order_v21.npz: order[site] = its HEALPix pixel position, set by its genome address`

**What it does.** Every site of the atlas at one fixed place on an equal-area HEALPix sphere, so every cell and every sample share one map site for site. Genome neighbors share small patches, so clustered change shows as patches and scattered noise as speckle.

**IAM's Law used.** none (a layout)

**How it works.** The array Globe and the array Sphere test order probes by their sky rank.

**Why it is built this way.** An equal-area sphere stretches no part of the genome and has no seams; the sky's masks and statistics apply unchanged.

**How it was tested.** W_ARRAY_GLOBE.

**How to change or replicate it.** Rebuilt from the site table; the manifests' checksums are stored in the file.

**In cosmology.** *HEALPix pixelization of the sky*.

**Why cosmologists invented it.** Equal-area pixels make every statistic on the sphere fair.

**How IAMCell adapts it.** The genome's sites laid on the same pixelization.

**In power-system terms.** *the one-line diagram's fixed layout* (analogy). Every device at one fixed place on the diagram, so alarms at neighboring places are seen together.

**Other inputs.** the site table (AV05) and the manifests (their checksums are stored)

**What it produces.** [Array Globe: where on the genome the sample departs](HB_6_everything_iamcell_reports.md#res-array-globe); [Array blocks called](HB_6_everything_iamcell_reports.md#res-array-globe-blocks); [Array blocks changed](HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed); [Array blocks changed, by direction](HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed-by); [Clustering on the array map](HB_6_everything_iamcell_reports.md#res-array-globe-clustering); [Maintained methylated sites read](HB_6_everything_iamcell_reports.md#res-array-globe-held-sites); [Shape of departing regions on the array map](HB_6_everything_iamcell_reports.md#res-array-globe-morphology); [Per-site departure](HB_6_everything_iamcell_reports.md#res-array-globe-site-z); [Tilt of the array map](HB_6_everything_iamcell_reports.md#res-array-globe-tilt); [Unmethylated sites read](HB_6_everything_iamcell_reports.md#res-array-globe-unmethylated-sites).

**Credit.** HEALPix (Gorski et al. 2005)

**Beware.** The layout is the genome's address, not the order a cell holds (that is the Information Sphere).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av07"></a>
### IAM-Atlas v2.1: sex-chromosome sites

**Basis:** RULE

**Read against.** CALIBRATION: 

**Question.** Which atlas sites and array probes lie on chrX and chrY?

**Equation.** `sex_chromosome_sites_v21.json: 14,759 atlas sites on X and 3 on Y; of 898,983 array probes, 20,105 on X and 590 on Y`

**What it does.** Probes on the sex chromosomes are set aside before the array call, because X inactivation and the Y chromosome make their levels depend on sex rather than cell type.

**IAM's Law used.** none (a mask)

**How it works.** The array identification's first stage masks these probes.

**Why it is built this way.** A mask applied before the call keeps sex from being read as composition.

**How it was tested.** W_ARRAY_ID leg (a): the planted chrX probes are set aside before the call.

**How to change or replicate it.** Rebuilt from the manifests by atlas/tools/sex_sites_v21.py.

**In cosmology.** *the Galactic mask*.

**Why cosmologists invented it.** The Galaxy's emission is masked before the sky is analyzed so a known foreground is not read as signal.

**How IAMCell adapts it.** The sex chromosomes are masked before the call.

**In power-system terms.** *excluding known-bad telemetry from the estimator* (method). Points known to read something else are excluded before the state is solved.

**Other inputs.** the manifests (checksums stored)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av08"></a>
### IAM-Atlas v2.1: the measured line from array levels to sequencing levels

**Basis:** MEASURED

**Read against.** CALIBRATION: 

**Question.** How does an atlas level on arrays map to the sequencing scale, as a straight line?

**Equation.** `sequencing level = a + b x atlas level; a = -0.0902, b = 1.1026 (95 % range 1.0903-1.1157), Deming regression on 767,672 site pairs in 17 shared cells`

**What it does.** A measured straight-line relation between the array atlas and the published sequencing atlas of the same cells, used by the entropy reading on whole-genome sequencing against the array atlas. The full relation is S-shaped; the forward platform response of the array route carries the curve.

**IAM's Law used.** none (a measured cross-calibration)

**How it works.** Applied once to the atlas levels before the entropy reading compares a sequencing sample with them.

**Why it is built this way.** Deming regression puts error on both sides, which a plain regression would not.

**How it was tested.** The 95 % range of b is stored with the line.

**How to change or replicate it.** Refit on the shared cells; store the new range.

**In cosmology.** *cross-calibration of two instruments on the same sky (Planck against WMAP)*.

**Why cosmologists invented it.** Two telescopes on one sky expose a calibration difference that neither could see alone.

**How IAMCell adapts it.** Arrays and sequencing measure the same cells; the relation between them is measured and carried.

**In power-system terms.** *cross-calibrating two meters on one circuit* (method). Two meters on the same circuit are compared and the difference between them recorded.

**Other inputs.** 17 cell types measured both ways

**Why it is measured, not derived.** How a platform's chemistry distorts a level is a property of the platform, not of the law.

**Credit.** Deming regression

**Beware.** A straight line misses the S-shape by up to 0.08 at the low end; the forward platform response carries the curve.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av09"></a>
### IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing

**Basis:** MEASURED

**Read against.** CALIBRATION: 

**Question.** What range do reference sequencing samples read on the CpG-island and domain readings?

**Equation.** `islands: 1.406-27.57 (median 13.94); domains: 0.834-1.306 (median 1.132); 2.5th to 97.5th percentile over 152 reference sequencing inputs, in sequencing units`

**What it does.** The range the region readings of the atlas's reference sequencing inputs span, used as the measured band for those readings.

**IAM's Law used.** none (a measured band)

**How it works.** A sample's region reading is placed against the band.

**Why it is built this way.** A measured percentile band is the plain way to place a reading that has no law level.

**How it was tested.** Recorded with its percentile rule and n.

**How to change or replicate it.** Recompute on the inputs; record n.

**In cosmology.** *None*.

**In power-system terms.** *the normal band of a measured quantity* (analogy). The range a quantity spans across the fleet in service.

**Other inputs.** 152 reference sequencing inputs of the atlas

**Why it is measured, not derived.** The region readings are measured readings without a law level.

**Beware.** A measured band, not a law level.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-av10"></a>
### IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)

**Basis:** STATISTICS

**Read against.** CALIBRATION: 

**Question.** Where on the genome is each cell's reference value well known, and where is it not?

**Equation.** `noise in a k-draw average = the site's posterior spread / sqrt(k); spread = (mu_hi - mu_lo) / 3.92; median spread per cell (neutrophils 0.0029 to NK cells 0.0060; on X and Y about 0.010-0.017)`

**What it does.** Maps of the width of each value's 95 % range, pixel by pixel, for every cell, drawn on the array sky (AV06).

**IAM's Law used.** none (statistics)

**How it works.** Drawn on a log scale per cell on the cell pages.

**Why it is built this way.** Seeing where a reference cannot be leaned on keeps a reader from trusting its weakest sites.

**How it was tested.** Cell pages checked by atlas/v2.1/sky/check_cell_pages.py.

**How to change or replicate it.** Redraw with noise_maps_v21.py.

**What is new against the field.** Per-site uncertainty maps of a cell-type atlas.

**In cosmology.** *noise maps released beside the sky maps*.

**Why cosmologists invented it.** Planck released noise simulations with its maps so others could tell signal from noise.

**How IAMCell adapts it.** Every cell's uncertainty map published with the atlas.

**In power-system terms.** *a map of meter accuracy across the system* (analogy). Where the measurements are good and where they are not.

**Other inputs.** AV02 on AV06

**In the chain.** `atlas/tools/noise_maps_v21.py`

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="sec-atlasfiles"></a>
## 3.2 The atlas, Atlas_IAMCell v3, layer by layer and file by file

The atlas is fetched from Zenodo (tools/fetch_atlas_v3.py; each archive checked against SHA256SUMS.txt) and named to the chain by IAMCELL_ATLAS. It holds 371 files, 26.3 GB: every one of the 28,217,448 CpGs of the hg19 sequencing numbering for 74 cell types. Tier 1 has one Parquet file per layer and chromosome (row groups of 250,000 CpGs, one column per cell, plus cpg and pos); tier 0 holds the small tables.

| Part | What it holds | Atlas products | Files | Size |
|---|---|---|---|---|
| `tier1/m` | methylated calls per CpG per cell (the layout, measured) | AT01 (Per-CpG methylation level and calls, 74 cell types) | 25 | 1,859 MB |
| `tier1/n` | calls per CpG per cell (the layout, measured) | AT01 (Per-CpG methylation level and calls, 74 cell types), AT22 (Unit count tables) | 25 | 1,921 MB |
| `tier1/cls` | the law's state per CpG per cell: 0 unclassed, 1 held, 2 bare, 3 loose (the best-fitting of the law's three levels) | AT02 (Methylation state per CpG (methylated / unmethylated / intermediate)) | 25 | 442 MB |
| `tier1/law_level` | the law's level per CpG per cell: held 1 - eps(x, L); bare 1/(1 + D(x, L)); loose measured | AT03 (Reference methylation level per CpG), AT04 (Reference calibrated to the law) | 25 | 1,727 MB |
| `tier1/d1` | noise map 1: the spread between donor halves per CpG per cell | AT05 (Biological variability per CpG (donor-to-donor)) | 25 | 2,803 MB |
| `tier1/c1` | noise map 1's counting part (the binomial share of the donor-half spread) | AT05 (Biological variability per CpG (donor-to-donor)) | 25 | 2,489 MB |
| `tier1/sigma2` | person variance per CpG per cell (borrowed for cells without donor halves; the borrowing listed in the dictionary) | AT05 (Biological variability per CpG (donor-to-donor)) | 25 | 3,265 MB |
| `tier1/d2` | noise map 2: the spread between read halves per CpG per cell | AT06 (Read-half noise per CpG (counting)) | 25 | 3,304 MB |
| `tier1/c2` | noise map 2's exact counting part | AT06 (Read-half noise per CpG (counting)) | 25 | 3,193 MB |
| `tier1/brill10` | brilliance at 10 calls: how strongly the CpG names its cell (the stacking weight) | AT09 (Marker informativeness per CpG), AT27 (Signal stacking with brilliance weights) | 25 | 4,001 MB |
| `tier1/x250` | domain looseness x 250 (loose domains where x > 1/e) | AT11 (Partially methylated domains / highly methylated domains) | 25 | 331 MB |
| `tier1/sites` | per CpG: genomic region, array visibility, mask bits, fragment-length window, catch-all states | AT13 (Genomic region), AT14 (Array probe coverage), AT15 (Fragment-length windows), AT16 (Masks), AT18 (Unknown cell type) | 25 | 210 MB |
| `tier1/identifiers` | each cell's birth marks with brilliance at 10x and 30x, stability across persons, per-call likelihood ratios, nearest gene | AT10 (Cell-type-specific markers), AT27 (Signal stacking with brilliance weights) | 25 | 114 MB |
| `tier0` | small tables always downloaded: the dictionary (per cell: relatives, birth marks at three uniqueness levels, the law's readings, which cells borrow person variance, and each cell's correlation of person differences by lag along the genome), stable identifiers, held and unmethylated runs with context, loose domains, the environment summary, the per-cell reference (each cell's unique runs with the other cells' law levels there, and the all-held and all-bare sets, the plasma background's sites), the laboratory-split maps, the law fingerprint of every library, the Law Sphere unit count tables, and the library list with purity and donor halves | AT07 (Borrowed noise for thin cells), AT08 (Covariance of person differences along the genome), AT10 (Cell-type-specific markers), AT11 (Partially methylated domains / highly methylated domains), AT12 (Unmethylated regions / DNA methylation valleys), AT17 (Plasma background), AT19 (Per-cell reference), AT20 (Laboratory-split map), AT22 (Unit count tables), AT24 (CpGs held in every cell type (the constitutively methylated background)), AT25 (Atlas dictionary (one entry per cell)), AT26 (Law fingerprint per library (LAWPRINT)) | 20 | 671 MB |
| `chrdone` | build receipts: one per chromosome, recording that its layers were written |  | 25 | 0 MB |
| `top` | the atlas README and the manifest of every file (sha256, rows, CpG range) | AT23 (Packaging and deposit) | 1 | 0 MB |

**Every file.** Path, size, rows, CpG range and sha256 (the first 12 characters; the full value is in the atlas manifest).

| File | Size | Rows | CpGs | sha256 |
|---|---|---|---|---|
| `README.md` | 0.0 MB |  |  | `657a5849e8bb` |
| `chrdone/chr1.json` | 0.0 MB |  |  | `8e0832b129c7` |
| `chrdone/chr10.json` | 0.0 MB |  |  | `5f456c92e706` |
| `chrdone/chr11.json` | 0.0 MB |  |  | `7dd1eaa6e4da` |
| `chrdone/chr12.json` | 0.0 MB |  |  | `d34cd40078d2` |
| `chrdone/chr13.json` | 0.0 MB |  |  | `96c74b4b3ff1` |
| `chrdone/chr14.json` | 0.0 MB |  |  | `e4b93d1a8a36` |
| `chrdone/chr15.json` | 0.0 MB |  |  | `6a406818c312` |
| `chrdone/chr16.json` | 0.0 MB |  |  | `ed23130b227f` |
| `chrdone/chr17.json` | 0.0 MB |  |  | `e2b30baa6143` |
| `chrdone/chr18.json` | 0.0 MB |  |  | `05170cf1b0fe` |
| `chrdone/chr19.json` | 0.0 MB |  |  | `3c91bca44eab` |
| `chrdone/chr2.json` | 0.0 MB |  |  | `048df3ab7a18` |
| `chrdone/chr20.json` | 0.0 MB |  |  | `0aa5dd49f78b` |
| `chrdone/chr21.json` | 0.0 MB |  |  | `d0bd873bfae5` |
| `chrdone/chr22.json` | 0.0 MB |  |  | `fc5c1d98a99d` |
| `chrdone/chr3.json` | 0.0 MB |  |  | `680d32cd78b5` |
| `chrdone/chr4.json` | 0.0 MB |  |  | `2d1aca6cfd39` |
| `chrdone/chr5.json` | 0.0 MB |  |  | `6ca037e3af20` |
| `chrdone/chr6.json` | 0.0 MB |  |  | `a726171c1cc8` |
| `chrdone/chr7.json` | 0.0 MB |  |  | `9de328aec869` |
| `chrdone/chr8.json` | 0.0 MB |  |  | `52f30d542b8f` |
| `chrdone/chr9.json` | 0.0 MB |  |  | `6d1c01816cd8` |
| `chrdone/chrM.json` | 0.0 MB |  |  | `65e8469c4163` |
| `chrdone/chrX.json` | 0.0 MB |  |  | `795e84987829` |
| `chrdone/chrY.json` | 0.0 MB |  |  | `473b755da1e3` |
| `tier0/README.md` | 0.0 MB |  |  | `657a5849e8bb` |
| `tier0/dict_runs.parquet` | 16.5 MB |  |  | `e89c9a00970b` |
| `tier0/dictionary.json` | 0.0 MB |  |  | `fe7dd1a5509b` |
| `tier0/dictionary_v1.csv` | 0.0 MB |  |  | `23c82a96b6ff` |
| `tier0/dictionary_v1.json` | 0.1 MB |  |  | `d5c5e0be4d43` |
| `tier0/env_summary.json` | 0.0 MB |  |  | `5ed3d376514a` |
| `tier0/identifiers_stable.parquet` | 59.7 MB |  |  | `b4591fd6a12a` |
| `tier0/labsplit/labsplit_b_cells.npz` | 12.0 MB |  |  | `d38abeefe155` |
| `tier0/labsplit/labsplit_cd4_t_cells.npz` | 9.2 MB |  |  | `9b8ae1abd17b` |
| `tier0/labsplit/labsplit_cd8_t_cells.npz` | 9.9 MB |  |  | `2b239a5ec7f9` |
| `tier0/labsplit/labsplit_monocytes.npz` | 8.9 MB |  |  | `8c07ea7601f9` |
| `tier0/labsplit/labsplit_summary.json` | 0.0 MB |  |  | `a51f2c34dcb0` |
| `tier0/lawprint_libraries.csv` | 0.1 MB |  |  | `c3c7baaa63e8` |
| `tier0/libraries.csv` | 0.0 MB |  |  | `5a046d998b49` |
| `tier0/loose_domains.parquet` | 1.1 MB |  |  | `2b80354734d6` |
| `tier0/percell_ref_v3.npz` | 59.9 MB |  |  | `7f5364fba7bc` |
| `tier0/runs.parquet` | 77.7 MB |  |  | `e5320bb01421` |
| `tier0/units_part_000_014.npz` | 203.2 MB |  |  | `d1ff81a42b70` |
| `tier0/units_part_014_028.npz` | 208.6 MB |  |  | `79904b80e1fe` |
| `tier0/units_part_028_029.npz` | 3.5 MB |  |  | `da046480542d` |
| `tier1/brill10/brill10_chr1.parquet` | 324.6 MB | 2284470 | 1-2,284,470 | `68faa7f88e68` |
| `tier1/brill10/brill10_chr10.parquet` | 192.3 MB | 1351291 | 14,633,027-15,984,317 | `8397d3b60738` |
| `tier1/brill10/brill10_chr11.parquet` | 183.3 MB | 1289987 | 15,984,318-17,274,304 | `587e4c57217c` |
| `tier1/brill10/brill10_chr12.parquet` | 181.5 MB | 1277218 | 17,274,305-18,551,522 | `b32cb291aaa3` |
| `tier1/brill10/brill10_chr13.parquet` | 114.6 MB | 803708 | 18,551,523-19,355,230 | `d526df486250` |
| `tier1/brill10/brill10_chr14.parquet` | 122.6 MB | 859779 | 19,355,231-20,215,009 | `c3420c7744ea` |
| `tier1/brill10/brill10_chr15.parquet` | 124.7 MB | 873464 | 20,215,010-21,088,473 | `0ec19056cb06` |
| `tier1/brill10/brill10_chr16.parquet` | 156.4 MB | 1097776 | 21,088,474-22,186,249 | `4b4b1f8149b2` |
| `tier1/brill10/brill10_chr17.parquet` | 164.5 MB | 1155600 | 22,186,250-23,341,849 | `fc7d09374183` |
| `tier1/brill10/brill10_chr18.parquet` | 96.3 MB | 677214 | 23,341,850-24,019,063 | `912ba76ae207` |
| `tier1/brill10/brill10_chr19.parquet` | 150.9 MB | 1057376 | 24,019,064-25,076,439 | `699ee24ac3a1` |
| `tier1/brill10/brill10_chr2.parquet` | 306.9 MB | 2164335 | 2,284,471-4,448,805 | `ae5b4847dbc3` |
| `tier1/brill10/brill10_chr20.parquet` | 101.8 MB | 717722 | 25,076,440-25,794,161 | `813b93a7a22e` |
| `tier1/brill10/brill10_chr21.parquet` | 54.7 MB | 380444 | 25,794,162-26,174,605 | `e475ed47f4d6` |
| `tier1/brill10/brill10_chr22.parquet` | 82.8 MB | 578097 | 26,174,606-26,752,702 | `b44c7fbe26fe` |
| `tier1/brill10/brill10_chr3.parquet` | 230.6 MB | 1623646 | 4,448,806-6,072,451 | `d11a09d59027` |
| `tier1/brill10/brill10_chr4.parquet` | 208.6 MB | 1473930 | 6,072,452-7,546,381 | `0b877787f2f2` |
| `tier1/brill10/brill10_chr5.parquet` | 213.5 MB | 1506454 | 7,546,382-9,052,835 | `5d843fd7437e` |
| `tier1/brill10/brill10_chr6.parquet` | 209.3 MB | 1475569 | 9,052,836-10,528,404 | `916c2e7b0398` |
| `tier1/brill10/brill10_chr7.parquet` | 223.3 MB | 1568666 | 10,528,405-12,097,070 | `40891e0695b3` |
| `tier1/brill10/brill10_chr8.parquet` | 186.0 MB | 1309135 | 12,097,071-13,406,205 | `9b34912a3fea` |
| `tier1/brill10/brill10_chr9.parquet` | 173.5 MB | 1226821 | 13,406,206-14,633,026 | `15b61ac1335b` |
| `tier1/brill10/brill10_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `6f9f5a1e159f` |
| `tier1/brill10/brill10_chrX.parquet` | 174.0 MB | 1246401 | 26,752,703-27,999,103 | `33b7d8f81518` |
| `tier1/brill10/brill10_chrY.parquet` | 23.8 MB | 217906 | 27,999,104-28,217,009 | `0305430873bf` |
| `tier1/c1/c1_chr1.parquet` | 201.5 MB | 2284470 | 1-2,284,470 | `b896113a85f5` |
| `tier1/c1/c1_chr10.parquet` | 121.1 MB | 1351291 | 14,633,027-15,984,317 | `9a68c77bcc60` |
| `tier1/c1/c1_chr11.parquet` | 116.2 MB | 1289987 | 15,984,318-17,274,304 | `fcb3e09c2de9` |
| `tier1/c1/c1_chr12.parquet` | 115.6 MB | 1277218 | 17,274,305-18,551,522 | `760fdf149e02` |
| `tier1/c1/c1_chr13.parquet` | 74.0 MB | 803708 | 18,551,523-19,355,230 | `047bad70e772` |
| `tier1/c1/c1_chr14.parquet` | 77.9 MB | 859779 | 19,355,231-20,215,009 | `6b7419b0bf73` |
| `tier1/c1/c1_chr15.parquet` | 76.6 MB | 873464 | 20,215,010-21,088,473 | `8d39df5223ff` |
| `tier1/c1/c1_chr16.parquet` | 96.0 MB | 1097776 | 21,088,474-22,186,249 | `0874f6f4ca21` |
| `tier1/c1/c1_chr17.parquet` | 100.4 MB | 1155600 | 22,186,250-23,341,849 | `faf3dfec77fd` |
| `tier1/c1/c1_chr18.parquet` | 62.1 MB | 677214 | 23,341,850-24,019,063 | `1de448428fba` |
| `tier1/c1/c1_chr19.parquet` | 90.1 MB | 1057376 | 24,019,064-25,076,439 | `88c012398407` |
| `tier1/c1/c1_chr2.parquet` | 194.7 MB | 2164335 | 2,284,471-4,448,805 | `bb83b65e0478` |
| `tier1/c1/c1_chr20.parquet` | 64.9 MB | 717722 | 25,076,440-25,794,161 | `0b793c6e4e2b` |
| `tier1/c1/c1_chr21.parquet` | 35.4 MB | 380444 | 25,794,162-26,174,605 | `9529e5cb9312` |
| `tier1/c1/c1_chr22.parquet` | 50.6 MB | 578097 | 26,174,606-26,752,702 | `39c1722cb30d` |
| `tier1/c1/c1_chr3.parquet` | 148.6 MB | 1623646 | 4,448,806-6,072,451 | `7466565440b1` |
| `tier1/c1/c1_chr4.parquet` | 133.8 MB | 1473930 | 6,072,452-7,546,381 | `c3d1785480bb` |
| `tier1/c1/c1_chr5.parquet` | 135.7 MB | 1506454 | 7,546,382-9,052,835 | `19fc9b7a3a74` |
| `tier1/c1/c1_chr6.parquet` | 130.1 MB | 1475569 | 9,052,836-10,528,404 | `981e4c208724` |
| `tier1/c1/c1_chr7.parquet` | 138.2 MB | 1568666 | 10,528,405-12,097,070 | `33c223bfb8ee` |
| `tier1/c1/c1_chr8.parquet` | 117.4 MB | 1309135 | 12,097,071-13,406,205 | `075a27a36e8a` |
| `tier1/c1/c1_chr9.parquet` | 104.7 MB | 1226821 | 13,406,206-14,633,026 | `283982cf15b8` |
| `tier1/c1/c1_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `2ccffffefca3` |
| `tier1/c1/c1_chrX.parquet` | 98.5 MB | 1246401 | 26,752,703-27,999,103 | `b21eb0f70ffd` |
| `tier1/c1/c1_chrY.parquet` | 4.5 MB | 217906 | 27,999,104-28,217,009 | `fddec8612cea` |
| `tier1/c2/c2_chr1.parquet` | 257.8 MB | 2284470 | 1-2,284,470 | `49952bcdadb0` |
| `tier1/c2/c2_chr10.parquet` | 154.6 MB | 1351291 | 14,633,027-15,984,317 | `f39604f03964` |
| `tier1/c2/c2_chr11.parquet` | 148.2 MB | 1289987 | 15,984,318-17,274,304 | `6301dc068f8f` |
| `tier1/c2/c2_chr12.parquet` | 146.3 MB | 1277218 | 17,274,305-18,551,522 | `88da90ea53c9` |
| `tier1/c2/c2_chr13.parquet` | 93.6 MB | 803708 | 18,551,523-19,355,230 | `b4650fbae072` |
| `tier1/c2/c2_chr14.parquet` | 99.7 MB | 859779 | 19,355,231-20,215,009 | `2fa174bd071a` |
| `tier1/c2/c2_chr15.parquet` | 98.8 MB | 873464 | 20,215,010-21,088,473 | `9a456e38a621` |
| `tier1/c2/c2_chr16.parquet` | 124.2 MB | 1097776 | 21,088,474-22,186,249 | `1ee2f74c138b` |
| `tier1/c2/c2_chr17.parquet` | 129.4 MB | 1155600 | 22,186,250-23,341,849 | `d999e494f0e2` |
| `tier1/c2/c2_chr18.parquet` | 79.0 MB | 677214 | 23,341,850-24,019,063 | `9ac92d172919` |
| `tier1/c2/c2_chr19.parquet` | 117.8 MB | 1057376 | 24,019,064-25,076,439 | `43048cd9dcc5` |
| `tier1/c2/c2_chr2.parquet` | 247.2 MB | 2164335 | 2,284,471-4,448,805 | `58d1b528109f` |
| `tier1/c2/c2_chr20.parquet` | 82.8 MB | 717722 | 25,076,440-25,794,161 | `da1ff8ac2a08` |
| `tier1/c2/c2_chr21.parquet` | 45.6 MB | 380444 | 25,794,162-26,174,605 | `205e7893ff84` |
| `tier1/c2/c2_chr22.parquet` | 65.6 MB | 578097 | 26,174,606-26,752,702 | `c2740a19b1e5` |
| `tier1/c2/c2_chr3.parquet` | 187.3 MB | 1623646 | 4,448,806-6,072,451 | `51ec4a8a263b` |
| `tier1/c2/c2_chr4.parquet` | 170.8 MB | 1473930 | 6,072,452-7,546,381 | `5da3488bcf3c` |
| `tier1/c2/c2_chr5.parquet` | 173.0 MB | 1506454 | 7,546,382-9,052,835 | `e446c91eb1a5` |
| `tier1/c2/c2_chr6.parquet` | 167.9 MB | 1475569 | 9,052,836-10,528,404 | `0c0883fcd089` |
| `tier1/c2/c2_chr7.parquet` | 177.7 MB | 1568666 | 10,528,405-12,097,070 | `c969efd5a6a6` |
| `tier1/c2/c2_chr8.parquet` | 150.3 MB | 1309135 | 12,097,071-13,406,205 | `a8531e728237` |
| `tier1/c2/c2_chr9.parquet` | 136.0 MB | 1226821 | 13,406,206-14,633,026 | `cafac5649cdc` |
| `tier1/c2/c2_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `b77181e1a709` |
| `tier1/c2/c2_chrX.parquet` | 130.4 MB | 1246401 | 26,752,703-27,999,103 | `b89f2f850582` |
| `tier1/c2/c2_chrY.parquet` | 8.9 MB | 217906 | 27,999,104-28,217,009 | `12c56585db27` |
| `tier1/cls/cls_chr1.parquet` | 35.1 MB | 2284470 | 1-2,284,470 | `229001baf3f8` |
| `tier1/cls/cls_chr10.parquet` | 21.4 MB | 1351291 | 14,633,027-15,984,317 | `ad709b7d657d` |
| `tier1/cls/cls_chr11.parquet` | 20.5 MB | 1289987 | 15,984,318-17,274,304 | `062818df4d8d` |
| `tier1/cls/cls_chr12.parquet` | 20.1 MB | 1277218 | 17,274,305-18,551,522 | `a2d7aa2d2659` |
| `tier1/cls/cls_chr13.parquet` | 12.8 MB | 803708 | 18,551,523-19,355,230 | `c532c85d907d` |
| `tier1/cls/cls_chr14.parquet` | 13.6 MB | 859779 | 19,355,231-20,215,009 | `80dd80b8a06c` |
| `tier1/cls/cls_chr15.parquet` | 13.6 MB | 873464 | 20,215,010-21,088,473 | `24ef23d3812b` |
| `tier1/cls/cls_chr16.parquet` | 17.3 MB | 1097776 | 21,088,474-22,186,249 | `976b6b7a3b96` |
| `tier1/cls/cls_chr17.parquet` | 17.4 MB | 1155600 | 22,186,250-23,341,849 | `087d1294493b` |
| `tier1/cls/cls_chr18.parquet` | 10.9 MB | 677214 | 23,341,850-24,019,063 | `8efb779f352d` |
| `tier1/cls/cls_chr19.parquet` | 15.9 MB | 1057376 | 24,019,064-25,076,439 | `d5fc937a0738` |
| `tier1/cls/cls_chr2.parquet` | 33.8 MB | 2164335 | 2,284,471-4,448,805 | `e3765beb6915` |
| `tier1/cls/cls_chr20.parquet` | 11.4 MB | 717722 | 25,076,440-25,794,161 | `ad607575a621` |
| `tier1/cls/cls_chr21.parquet` | 6.3 MB | 380444 | 25,794,162-26,174,605 | `e9eee7b743d0` |
| `tier1/cls/cls_chr22.parquet` | 9.1 MB | 578097 | 26,174,606-26,752,702 | `d3ba2cae8c6f` |
| `tier1/cls/cls_chr3.parquet` | 25.4 MB | 1623646 | 4,448,806-6,072,451 | `3c04983e5a8e` |
| `tier1/cls/cls_chr4.parquet` | 23.4 MB | 1473930 | 6,072,452-7,546,381 | `5506c1169405` |
| `tier1/cls/cls_chr5.parquet` | 24.0 MB | 1506454 | 7,546,382-9,052,835 | `cf03de930a54` |
| `tier1/cls/cls_chr6.parquet` | 22.8 MB | 1475569 | 9,052,836-10,528,404 | `bc1ff1140f99` |
| `tier1/cls/cls_chr7.parquet` | 24.4 MB | 1568666 | 10,528,405-12,097,070 | `e1cceb1d4ca4` |
| `tier1/cls/cls_chr8.parquet` | 21.0 MB | 1309135 | 12,097,071-13,406,205 | `a7d99b0f8b96` |
| `tier1/cls/cls_chr9.parquet` | 19.0 MB | 1226821 | 13,406,206-14,633,026 | `a706eb7b414c` |
| `tier1/cls/cls_chrM.parquet` | 0.0 MB | 439 | 28,217,010-28,217,448 | `0bc0b326dd93` |
| `tier1/cls/cls_chrX.parquet` | 20.3 MB | 1246401 | 26,752,703-27,999,103 | `3aef3f5fa3d5` |
| `tier1/cls/cls_chrY.parquet` | 2.3 MB | 217906 | 27,999,104-28,217,009 | `757540cf9a0a` |
| `tier1/d1/d1_chr1.parquet` | 226.2 MB | 2284470 | 1-2,284,470 | `60e5b62e6a0f` |
| `tier1/d1/d1_chr10.parquet` | 136.6 MB | 1351291 | 14,633,027-15,984,317 | `930e43a1b0b7` |
| `tier1/d1/d1_chr11.parquet` | 131.2 MB | 1289987 | 15,984,318-17,274,304 | `dc172f576bc0` |
| `tier1/d1/d1_chr12.parquet` | 130.4 MB | 1277218 | 17,274,305-18,551,522 | `c04beb8be95e` |
| `tier1/d1/d1_chr13.parquet` | 84.2 MB | 803708 | 18,551,523-19,355,230 | `1c82ed12773c` |
| `tier1/d1/d1_chr14.parquet` | 88.1 MB | 859779 | 19,355,231-20,215,009 | `0d70a08b6400` |
| `tier1/d1/d1_chr15.parquet` | 86.1 MB | 873464 | 20,215,010-21,088,473 | `f6d9cd171c9a` |
| `tier1/d1/d1_chr16.parquet` | 107.7 MB | 1097776 | 21,088,474-22,186,249 | `685db1599c89` |
| `tier1/d1/d1_chr17.parquet` | 112.0 MB | 1155600 | 22,186,250-23,341,849 | `5c998a5fa0fb` |
| `tier1/d1/d1_chr18.parquet` | 70.2 MB | 677214 | 23,341,850-24,019,063 | `141df5716001` |
| `tier1/d1/d1_chr19.parquet` | 100.4 MB | 1057376 | 24,019,064-25,076,439 | `35aa3ba93146` |
| `tier1/d1/d1_chr2.parquet` | 219.3 MB | 2164335 | 2,284,471-4,448,805 | `2e0130244179` |
| `tier1/d1/d1_chr20.parquet` | 73.1 MB | 717722 | 25,076,440-25,794,161 | `366b142fef9b` |
| `tier1/d1/d1_chr21.parquet` | 40.2 MB | 380444 | 25,794,162-26,174,605 | `2d43de570c26` |
| `tier1/d1/d1_chr22.parquet` | 56.6 MB | 578097 | 26,174,606-26,752,702 | `74fd19b8b4b0` |
| `tier1/d1/d1_chr3.parquet` | 168.3 MB | 1623646 | 4,448,806-6,072,451 | `fb64d9a6ff65` |
| `tier1/d1/d1_chr4.parquet` | 151.5 MB | 1473930 | 6,072,452-7,546,381 | `a20980448e8e` |
| `tier1/d1/d1_chr5.parquet` | 153.6 MB | 1506454 | 7,546,382-9,052,835 | `8e2629e5aa58` |
| `tier1/d1/d1_chr6.parquet` | 146.8 MB | 1475569 | 9,052,836-10,528,404 | `536ab3f3713e` |
| `tier1/d1/d1_chr7.parquet` | 155.6 MB | 1568666 | 10,528,405-12,097,070 | `3d78eee58573` |
| `tier1/d1/d1_chr8.parquet` | 133.0 MB | 1309135 | 12,097,071-13,406,205 | `f571e72a9f85` |
| `tier1/d1/d1_chr9.parquet` | 117.5 MB | 1226821 | 13,406,206-14,633,026 | `2b635898bc84` |
| `tier1/d1/d1_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `005f5166666b` |
| `tier1/d1/d1_chrX.parquet` | 109.9 MB | 1246401 | 26,752,703-27,999,103 | `45ca6bdaf8b8` |
| `tier1/d1/d1_chrY.parquet` | 4.8 MB | 217906 | 27,999,104-28,217,009 | `d5c3f7e82e4d` |
| `tier1/d2/d2_chr1.parquet` | 265.7 MB | 2284470 | 1-2,284,470 | `95f3a13741a2` |
| `tier1/d2/d2_chr10.parquet` | 160.3 MB | 1351291 | 14,633,027-15,984,317 | `87a600f57411` |
| `tier1/d2/d2_chr11.parquet` | 153.7 MB | 1289987 | 15,984,318-17,274,304 | `f7b779395aaf` |
| `tier1/d2/d2_chr12.parquet` | 151.6 MB | 1277218 | 17,274,305-18,551,522 | `6347c09b7562` |
| `tier1/d2/d2_chr13.parquet` | 97.9 MB | 803708 | 18,551,523-19,355,230 | `4545fbfa3c38` |
| `tier1/d2/d2_chr14.parquet` | 103.5 MB | 859779 | 19,355,231-20,215,009 | `8cde34ae5825` |
| `tier1/d2/d2_chr15.parquet` | 102.0 MB | 873464 | 20,215,010-21,088,473 | `d0d1b4df19b9` |
| `tier1/d2/d2_chr16.parquet` | 128.1 MB | 1097776 | 21,088,474-22,186,249 | `e40d8d77a6c5` |
| `tier1/d2/d2_chr17.parquet` | 132.3 MB | 1155600 | 22,186,250-23,341,849 | `6a08bb5dc125` |
| `tier1/d2/d2_chr18.parquet` | 82.2 MB | 677214 | 23,341,850-24,019,063 | `1dd528eddede` |
| `tier1/d2/d2_chr19.parquet` | 120.5 MB | 1057376 | 24,019,064-25,076,439 | `31794e63e96b` |
| `tier1/d2/d2_chr2.parquet` | 256.0 MB | 2164335 | 2,284,471-4,448,805 | `98f1aa805df8` |
| `tier1/d2/d2_chr20.parquet` | 86.3 MB | 717722 | 25,076,440-25,794,161 | `cddc7bf35417` |
| `tier1/d2/d2_chr21.parquet` | 48.1 MB | 380444 | 25,794,162-26,174,605 | `672fb997852e` |
| `tier1/d2/d2_chr22.parquet` | 67.7 MB | 578097 | 26,174,606-26,752,702 | `151938f999e2` |
| `tier1/d2/d2_chr3.parquet` | 195.1 MB | 1623646 | 4,448,806-6,072,451 | `b89b4acd304d` |
| `tier1/d2/d2_chr4.parquet` | 176.8 MB | 1473930 | 6,072,452-7,546,381 | `5c74d728cd79` |
| `tier1/d2/d2_chr5.parquet` | 179.3 MB | 1506454 | 7,546,382-9,052,835 | `64a1c3cba2fd` |
| `tier1/d2/d2_chr6.parquet` | 173.3 MB | 1475569 | 9,052,836-10,528,404 | `ac67177df756` |
| `tier1/d2/d2_chr7.parquet` | 183.6 MB | 1568666 | 10,528,405-12,097,070 | `7c0b05b6afb7` |
| `tier1/d2/d2_chr8.parquet` | 155.7 MB | 1309135 | 12,097,071-13,406,205 | `b7ecf3c2f72e` |
| `tier1/d2/d2_chr9.parquet` | 140.3 MB | 1226821 | 13,406,206-14,633,026 | `a30583aa4ff4` |
| `tier1/d2/d2_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `31cf1103295e` |
| `tier1/d2/d2_chrX.parquet` | 135.2 MB | 1246401 | 26,752,703-27,999,103 | `d6f12b88a1db` |
| `tier1/d2/d2_chrY.parquet` | 8.5 MB | 217906 | 27,999,104-28,217,009 | `82344f93d2a0` |
| `tier1/identifiers/identifiers_chr1.parquet` | 9.4 MB | 216374 | 188-2,284,354 | `c7000b268700` |
| `tier1/identifiers/identifiers_chr10.parquet` | 5.9 MB | 127834 | 14,633,097-15,984,295 | `d1697a15c735` |
| `tier1/identifiers/identifiers_chr11.parquet` | 5.2 MB | 112179 | 15,984,677-17,274,239 | `6955a9aaf934` |
| `tier1/identifiers/identifiers_chr12.parquet` | 5.9 MB | 128040 | 17,275,138-18,551,445 | `d62f23ddfe06` |
| `tier1/identifiers/identifiers_chr13.parquet` | 3.4 MB | 71206 | 18,551,579-19,355,224 | `191eaa18bf5d` |
| `tier1/identifiers/identifiers_chr14.parquet` | 3.8 MB | 80844 | 19,355,260-20,214,989 | `8bf58a722247` |
| `tier1/identifiers/identifiers_chr15.parquet` | 4.0 MB | 84859 | 20,215,037-21,088,445 | `04c98271472e` |
| `tier1/identifiers/identifiers_chr16.parquet` | 4.3 MB | 91372 | 21,088,770-22,186,234 | `aebea279a40b` |
| `tier1/identifiers/identifiers_chr17.parquet` | 5.2 MB | 112326 | 22,186,263-23,341,705 | `0adbf82d9826` |
| `tier1/identifiers/identifiers_chr18.parquet` | 2.8 MB | 58567 | 23,341,879-24,019,048 | `31f895cf638d` |
| `tier1/identifiers/identifiers_chr19.parquet` | 4.2 MB | 92577 | 24,019,545-25,076,122 | `38e7bc91ea19` |
| `tier1/identifiers/identifiers_chr2.parquet` | 9.0 MB | 205579 | 2,284,498-4,448,771 | `88c02fd7d572` |
| `tier1/identifiers/identifiers_chr20.parquet` | 2.9 MB | 61536 | 25,076,444-25,794,141 | `82286c5e1afa` |
| `tier1/identifiers/identifiers_chr21.parquet` | 1.6 MB | 33283 | 25,794,162-26,174,377 | `a049dd3cbab2` |
| `tier1/identifiers/identifiers_chr22.parquet` | 2.4 MB | 50986 | 26,174,653-26,752,642 | `675d23eea64d` |
| `tier1/identifiers/identifiers_chr3.parquet` | 7.4 MB | 163346 | 4,448,849-6,072,054 | `ea31676c0204` |
| `tier1/identifiers/identifiers_chr4.parquet` | 6.0 MB | 128879 | 6,072,733-7,546,375 | `0f05c244e581` |
| `tier1/identifiers/identifiers_chr5.parquet` | 6.1 MB | 131307 | 7,546,589-9,052,808 | `ad92a76e9f13` |
| `tier1/identifiers/identifiers_chr6.parquet` | 6.8 MB | 147345 | 9,053,464-10,527,711 | `12cefe9ef524` |
| `tier1/identifiers/identifiers_chr7.parquet` | 6.5 MB | 139895 | 10,528,788-12,097,067 | `f4f48759ce88` |
| `tier1/identifiers/identifiers_chr8.parquet` | 5.3 MB | 112922 | 12,098,641-13,406,145 | `e67224c0f6a0` |
| `tier1/identifiers/identifiers_chr9.parquet` | 5.2 MB | 110690 | 13,406,298-14,632,509 | `c0132030f22e` |
| `tier1/identifiers/identifiers_chrM.parquet` | 0.0 MB | 11 | 28,217,076-28,217,417 | `fd1061eb429b` |
| `tier1/identifiers/identifiers_chrX.parquet` | 0.7 MB | 14940 | 26,804,523-27,996,016 | `cdfebb7a31db` |
| `tier1/identifiers/identifiers_chrY.parquet` | 0.0 MB | 82 | 28,054,015-28,214,177 | `fa4529661e53` |
| `tier1/law_level/law_level_chr1.parquet` | 134.9 MB | 2284470 | 1-2,284,470 | `f01a000a4c8d` |
| `tier1/law_level/law_level_chr10.parquet` | 82.5 MB | 1351291 | 14,633,027-15,984,317 | `61bca102c0fe` |
| `tier1/law_level/law_level_chr11.parquet` | 81.0 MB | 1289987 | 15,984,318-17,274,304 | `7642254d8f8a` |
| `tier1/law_level/law_level_chr12.parquet` | 76.8 MB | 1277218 | 17,274,305-18,551,522 | `469223c56ec7` |
| `tier1/law_level/law_level_chr13.parquet` | 51.1 MB | 803708 | 18,551,523-19,355,230 | `435af2a6b01a` |
| `tier1/law_level/law_level_chr14.parquet` | 53.3 MB | 859779 | 19,355,231-20,215,009 | `e0cdc847b734` |
| `tier1/law_level/law_level_chr15.parquet` | 51.5 MB | 873464 | 20,215,010-21,088,473 | `e8fa8aa2ca61` |
| `tier1/law_level/law_level_chr16.parquet` | 66.5 MB | 1097776 | 21,088,474-22,186,249 | `d62dfd097569` |
| `tier1/law_level/law_level_chr17.parquet` | 63.8 MB | 1155600 | 22,186,250-23,341,849 | `7502dcd0d777` |
| `tier1/law_level/law_level_chr18.parquet` | 43.0 MB | 677214 | 23,341,850-24,019,063 | `1dfac4e26ae3` |
| `tier1/law_level/law_level_chr19.parquet` | 59.0 MB | 1057376 | 24,019,064-25,076,439 | `43a5cd455fa1` |
| `tier1/law_level/law_level_chr2.parquet` | 130.7 MB | 2164335 | 2,284,471-4,448,805 | `d2cb5e909320` |
| `tier1/law_level/law_level_chr20.parquet` | 44.9 MB | 717722 | 25,076,440-25,794,161 | `c8953d619281` |
| `tier1/law_level/law_level_chr21.parquet` | 24.9 MB | 380444 | 25,794,162-26,174,605 | `7b96338f0c8f` |
| `tier1/law_level/law_level_chr22.parquet` | 34.0 MB | 578097 | 26,174,606-26,752,702 | `eb58690b6248` |
| `tier1/law_level/law_level_chr3.parquet` | 98.4 MB | 1623646 | 4,448,806-6,072,451 | `a8aec069f58b` |
| `tier1/law_level/law_level_chr4.parquet` | 94.6 MB | 1473930 | 6,072,452-7,546,381 | `56c19db77997` |
| `tier1/law_level/law_level_chr5.parquet` | 95.6 MB | 1506454 | 7,546,382-9,052,835 | `78ab6e2a5e5d` |
| `tier1/law_level/law_level_chr6.parquet` | 88.1 MB | 1475569 | 9,052,836-10,528,404 | `7eb1ffd4a974` |
| `tier1/law_level/law_level_chr7.parquet` | 94.9 MB | 1568666 | 10,528,405-12,097,070 | `f6893e4347a7` |
| `tier1/law_level/law_level_chr8.parquet` | 83.7 MB | 1309135 | 12,097,071-13,406,205 | `bb14b4b88bde` |
| `tier1/law_level/law_level_chr9.parquet` | 73.3 MB | 1226821 | 13,406,206-14,633,026 | `cfefdeb69546` |
| `tier1/law_level/law_level_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `30a85f742b76` |
| `tier1/law_level/law_level_chrX.parquet` | 92.8 MB | 1246401 | 26,752,703-27,999,103 | `b4f9ddcb9aff` |
| `tier1/law_level/law_level_chrY.parquet` | 7.8 MB | 217906 | 27,999,104-28,217,009 | `4dbb3922ada1` |
| `tier1/m/m_chr1.parquet` | 151.6 MB | 2284470 | 1-2,284,470 | `9d1839d5a2ee` |
| `tier1/m/m_chr10.parquet` | 89.0 MB | 1351291 | 14,633,027-15,984,317 | `a4060ab9f653` |
| `tier1/m/m_chr11.parquet` | 84.2 MB | 1289987 | 15,984,318-17,274,304 | `b62da16e5f92` |
| `tier1/m/m_chr12.parquet` | 82.6 MB | 1277218 | 17,274,305-18,551,522 | `5bdfd1229478` |
| `tier1/m/m_chr13.parquet` | 52.7 MB | 803708 | 18,551,523-19,355,230 | `6af9f160f45b` |
| `tier1/m/m_chr14.parquet` | 58.0 MB | 859779 | 19,355,231-20,215,009 | `5e52937e0b8f` |
| `tier1/m/m_chr15.parquet` | 57.7 MB | 873464 | 20,215,010-21,088,473 | `ecb12c0b155d` |
| `tier1/m/m_chr16.parquet` | 73.9 MB | 1097776 | 21,088,474-22,186,249 | `d9c34d9d7148` |
| `tier1/m/m_chr17.parquet` | 75.2 MB | 1155600 | 22,186,250-23,341,849 | `63c837df701a` |
| `tier1/m/m_chr18.parquet` | 45.7 MB | 677214 | 23,341,850-24,019,063 | `9a829f249e27` |
| `tier1/m/m_chr19.parquet` | 68.8 MB | 1057376 | 24,019,064-25,076,439 | `5e3aed8e8efe` |
| `tier1/m/m_chr2.parquet` | 142.3 MB | 2164335 | 2,284,471-4,448,805 | `876abbe92dc0` |
| `tier1/m/m_chr20.parquet` | 46.3 MB | 717722 | 25,076,440-25,794,161 | `e3f1d36eb5ef` |
| `tier1/m/m_chr21.parquet` | 28.4 MB | 380444 | 25,794,162-26,174,605 | `f49e7cbcc450` |
| `tier1/m/m_chr22.parquet` | 38.6 MB | 578097 | 26,174,606-26,752,702 | `daabf2aef1b2` |
| `tier1/m/m_chr3.parquet` | 106.4 MB | 1623646 | 4,448,806-6,072,451 | `64148c33a24b` |
| `tier1/m/m_chr4.parquet` | 102.2 MB | 1473930 | 6,072,452-7,546,381 | `5d3b7f4472e1` |
| `tier1/m/m_chr5.parquet` | 102.1 MB | 1506454 | 7,546,382-9,052,835 | `cb1de0eb836b` |
| `tier1/m/m_chr6.parquet` | 97.1 MB | 1475569 | 9,052,836-10,528,404 | `2e6ee5df53be` |
| `tier1/m/m_chr7.parquet` | 103.5 MB | 1568666 | 10,528,405-12,097,070 | `62082d332be2` |
| `tier1/m/m_chr8.parquet` | 91.8 MB | 1309135 | 12,097,071-13,406,205 | `cb0fb780c37e` |
| `tier1/m/m_chr9.parquet` | 79.1 MB | 1226821 | 13,406,206-14,633,026 | `d3a71e6eeab7` |
| `tier1/m/m_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `d1b6ff6009d5` |
| `tier1/m/m_chrX.parquet` | 75.0 MB | 1246401 | 26,752,703-27,999,103 | `cd89f27e5055` |
| `tier1/m/m_chrY.parquet` | 6.7 MB | 217906 | 27,999,104-28,217,009 | `839217deb740` |
| `tier1/n/n_chr1.parquet` | 158.2 MB | 2284470 | 1-2,284,470 | `3f0d05c66724` |
| `tier1/n/n_chr10.parquet` | 91.2 MB | 1351291 | 14,633,027-15,984,317 | `5772f3b27298` |
| `tier1/n/n_chr11.parquet` | 88.4 MB | 1289987 | 15,984,318-17,274,304 | `729abd599296` |
| `tier1/n/n_chr12.parquet` | 84.3 MB | 1277218 | 17,274,305-18,551,522 | `8b0a42368cca` |
| `tier1/n/n_chr13.parquet` | 53.1 MB | 803708 | 18,551,523-19,355,230 | `282ec215dd02` |
| `tier1/n/n_chr14.parquet` | 60.1 MB | 859779 | 19,355,231-20,215,009 | `e7055e07d681` |
| `tier1/n/n_chr15.parquet` | 60.2 MB | 873464 | 20,215,010-21,088,473 | `69c2facc684c` |
| `tier1/n/n_chr16.parquet` | 77.1 MB | 1097776 | 21,088,474-22,186,249 | `e74340df69d1` |
| `tier1/n/n_chr17.parquet` | 79.1 MB | 1155600 | 22,186,250-23,341,849 | `17189a782f3e` |
| `tier1/n/n_chr18.parquet` | 47.1 MB | 677214 | 23,341,850-24,019,063 | `87f4c065f31f` |
| `tier1/n/n_chr19.parquet` | 73.8 MB | 1057376 | 24,019,064-25,076,439 | `45ab89fea795` |
| `tier1/n/n_chr2.parquet` | 145.5 MB | 2164335 | 2,284,471-4,448,805 | `2f749aff23e2` |
| `tier1/n/n_chr20.parquet` | 48.4 MB | 717722 | 25,076,440-25,794,161 | `c57ee44f8393` |
| `tier1/n/n_chr21.parquet` | 29.3 MB | 380444 | 25,794,162-26,174,605 | `0be52a90ad18` |
| `tier1/n/n_chr22.parquet` | 40.2 MB | 578097 | 26,174,606-26,752,702 | `d53206741dfd` |
| `tier1/n/n_chr3.parquet` | 108.6 MB | 1623646 | 4,448,806-6,072,451 | `cb3b470935dd` |
| `tier1/n/n_chr4.parquet` | 104.7 MB | 1473930 | 6,072,452-7,546,381 | `39dd02a7d579` |
| `tier1/n/n_chr5.parquet` | 103.7 MB | 1506454 | 7,546,382-9,052,835 | `6563c7a74966` |
| `tier1/n/n_chr6.parquet` | 100.3 MB | 1475569 | 9,052,836-10,528,404 | `ae7a3d0db920` |
| `tier1/n/n_chr7.parquet` | 108.2 MB | 1568666 | 10,528,405-12,097,070 | `f0b446096619` |
| `tier1/n/n_chr8.parquet` | 92.7 MB | 1309135 | 12,097,071-13,406,205 | `4c73f0854a55` |
| `tier1/n/n_chr9.parquet` | 82.7 MB | 1226821 | 13,406,206-14,633,026 | `62d4fedca582` |
| `tier1/n/n_chrM.parquet` | 0.1 MB | 439 | 28,217,010-28,217,448 | `176892a0991d` |
| `tier1/n/n_chrX.parquet` | 76.4 MB | 1246401 | 26,752,703-27,999,103 | `d55605fadf86` |
| `tier1/n/n_chrY.parquet` | 7.1 MB | 217906 | 27,999,104-28,217,009 | `4573bfd72b73` |
| `tier1/sigma2/sigma2_chr1.parquet` | 265.0 MB | 2284470 | 1-2,284,470 | `bed9d29ddfe6` |
| `tier1/sigma2/sigma2_chr10.parquet` | 158.4 MB | 1351291 | 14,633,027-15,984,317 | `ec06bbb081e5` |
| `tier1/sigma2/sigma2_chr11.parquet` | 152.6 MB | 1289987 | 15,984,318-17,274,304 | `7617b60d9ccd` |
| `tier1/sigma2/sigma2_chr12.parquet` | 152.0 MB | 1277218 | 17,274,305-18,551,522 | `c11c39292a53` |
| `tier1/sigma2/sigma2_chr13.parquet` | 96.0 MB | 803708 | 18,551,523-19,355,230 | `e2dadfd4bc43` |
| `tier1/sigma2/sigma2_chr14.parquet` | 101.7 MB | 859779 | 19,355,231-20,215,009 | `50bce683d63e` |
| `tier1/sigma2/sigma2_chr15.parquet` | 100.8 MB | 873464 | 20,215,010-21,088,473 | `0959c599160a` |
| `tier1/sigma2/sigma2_chr16.parquet` | 127.4 MB | 1097776 | 21,088,474-22,186,249 | `04dfe04bd35f` |
| `tier1/sigma2/sigma2_chr17.parquet` | 133.8 MB | 1155600 | 22,186,250-23,341,849 | `cf396d98f87f` |
| `tier1/sigma2/sigma2_chr18.parquet` | 81.3 MB | 677214 | 23,341,850-24,019,063 | `90f2483fcaee` |
| `tier1/sigma2/sigma2_chr19.parquet` | 119.6 MB | 1057376 | 24,019,064-25,076,439 | `ca7d4e6c3bff` |
| `tier1/sigma2/sigma2_chr2.parquet` | 255.4 MB | 2164335 | 2,284,471-4,448,805 | `925324ce7602` |
| `tier1/sigma2/sigma2_chr20.parquet` | 85.4 MB | 717722 | 25,076,440-25,794,161 | `fd70b4ccabc1` |
| `tier1/sigma2/sigma2_chr21.parquet` | 45.3 MB | 380444 | 25,794,162-26,174,605 | `96c017f0ed2a` |
| `tier1/sigma2/sigma2_chr22.parquet` | 67.5 MB | 578097 | 26,174,606-26,752,702 | `cafba9ccb9b8` |
| `tier1/sigma2/sigma2_chr3.parquet` | 193.2 MB | 1623646 | 4,448,806-6,072,451 | `095cd18b8ff4` |
| `tier1/sigma2/sigma2_chr4.parquet` | 174.5 MB | 1473930 | 6,072,452-7,546,381 | `12959123a59f` |
| `tier1/sigma2/sigma2_chr5.parquet` | 176.7 MB | 1506454 | 7,546,382-9,052,835 | `74f521252db7` |
| `tier1/sigma2/sigma2_chr6.parquet` | 170.3 MB | 1475569 | 9,052,836-10,528,404 | `059423932b7c` |
| `tier1/sigma2/sigma2_chr7.parquet` | 181.6 MB | 1568666 | 10,528,405-12,097,070 | `cf0c5d4c61d9` |
| `tier1/sigma2/sigma2_chr8.parquet` | 154.8 MB | 1309135 | 12,097,071-13,406,205 | `86a8a5fea2c0` |
| `tier1/sigma2/sigma2_chr9.parquet` | 138.2 MB | 1226821 | 13,406,206-14,633,026 | `480be6db8376` |
| `tier1/sigma2/sigma2_chrM.parquet` | 0.0 MB | 439 | 28,217,010-28,217,448 | `c5dd4c62d007` |
| `tier1/sigma2/sigma2_chrX.parquet` | 132.4 MB | 1246401 | 26,752,703-27,999,103 | `a3ce1e0c8c83` |
| `tier1/sigma2/sigma2_chrY.parquet` | 1.2 MB | 217906 | 27,999,104-28,217,009 | `5f3921525de8` |
| `tier1/sites/sites_chr1.parquet` | 16.9 MB | 2284470 | 1-2,284,470 | `68bbf8d6aff0` |
| `tier1/sites/sites_chr10.parquet` | 10.1 MB | 1351291 | 14,633,027-15,984,317 | `b066f53a2b52` |
| `tier1/sites/sites_chr11.parquet` | 9.7 MB | 1289987 | 15,984,318-17,274,304 | `684d3e308506` |
| `tier1/sites/sites_chr12.parquet` | 9.5 MB | 1277218 | 17,274,305-18,551,522 | `8ea2de05cf8c` |
| `tier1/sites/sites_chr13.parquet` | 6.0 MB | 803708 | 18,551,523-19,355,230 | `ae009ecbedf4` |
| `tier1/sites/sites_chr14.parquet` | 6.6 MB | 859779 | 19,355,231-20,215,009 | `65f54013f440` |
| `tier1/sites/sites_chr15.parquet` | 6.6 MB | 873464 | 20,215,010-21,088,473 | `2101ee69a7d2` |
| `tier1/sites/sites_chr16.parquet` | 8.3 MB | 1097776 | 21,088,474-22,186,249 | `5516a9e0c8eb` |
| `tier1/sites/sites_chr17.parquet` | 8.7 MB | 1155600 | 22,186,250-23,341,849 | `d18e36520a91` |
| `tier1/sites/sites_chr18.parquet` | 5.2 MB | 677214 | 23,341,850-24,019,063 | `0cc716b2415d` |
| `tier1/sites/sites_chr19.parquet` | 7.8 MB | 1057376 | 24,019,064-25,076,439 | `4dae41bc0f28` |
| `tier1/sites/sites_chr2.parquet` | 16.1 MB | 2164335 | 2,284,471-4,448,805 | `04346bd13b8c` |
| `tier1/sites/sites_chr20.parquet` | 5.4 MB | 717722 | 25,076,440-25,794,161 | `5a56bed37382` |
| `tier1/sites/sites_chr21.parquet` | 3.1 MB | 380444 | 25,794,162-26,174,605 | `695f61517c48` |
| `tier1/sites/sites_chr22.parquet` | 4.4 MB | 578097 | 26,174,606-26,752,702 | `5563da19bcc3` |
| `tier1/sites/sites_chr3.parquet` | 12.1 MB | 1623646 | 4,448,806-6,072,451 | `45d7bc24e65f` |
| `tier1/sites/sites_chr4.parquet` | 10.9 MB | 1473930 | 6,072,452-7,546,381 | `807dd8644c35` |
| `tier1/sites/sites_chr5.parquet` | 11.1 MB | 1506454 | 7,546,382-9,052,835 | `75be36a663e6` |
| `tier1/sites/sites_chr6.parquet` | 10.8 MB | 1475569 | 9,052,836-10,528,404 | `1003fdd0b1cc` |
| `tier1/sites/sites_chr7.parquet` | 11.6 MB | 1568666 | 10,528,405-12,097,070 | `4ed4b42597ba` |
| `tier1/sites/sites_chr8.parquet` | 9.8 MB | 1309135 | 12,097,071-13,406,205 | `cfe84199c4eb` |
| `tier1/sites/sites_chr9.parquet` | 9.0 MB | 1226821 | 13,406,206-14,633,026 | `737a2ba935d3` |
| `tier1/sites/sites_chrM.parquet` | 0.0 MB | 439 | 28,217,010-28,217,448 | `9c0cb3c16efe` |
| `tier1/sites/sites_chrX.parquet` | 9.0 MB | 1246401 | 26,752,703-27,999,103 | `a663ecf5dfbb` |
| `tier1/sites/sites_chrY.parquet` | 1.6 MB | 217906 | 27,999,104-28,217,009 | `6ae08134c99e` |
| `tier1/x250/x250_chr1.parquet` | 26.0 MB | 2284470 | 1-2,284,470 | `e344290450aa` |
| `tier1/x250/x250_chr10.parquet` | 15.7 MB | 1351291 | 14,633,027-15,984,317 | `f840727213ff` |
| `tier1/x250/x250_chr11.parquet` | 15.3 MB | 1289987 | 15,984,318-17,274,304 | `8e9c91057b3e` |
| `tier1/x250/x250_chr12.parquet` | 14.8 MB | 1277218 | 17,274,305-18,551,522 | `c5a2f70a7033` |
| `tier1/x250/x250_chr13.parquet` | 10.2 MB | 803708 | 18,551,523-19,355,230 | `55e2a654b459` |
| `tier1/x250/x250_chr14.parquet` | 10.2 MB | 859779 | 19,355,231-20,215,009 | `5b58096fcd5d` |
| `tier1/x250/x250_chr15.parquet` | 9.9 MB | 873464 | 20,215,010-21,088,473 | `a12ee0c62988` |
| `tier1/x250/x250_chr16.parquet` | 11.2 MB | 1097776 | 21,088,474-22,186,249 | `713f58aca076` |
| `tier1/x250/x250_chr17.parquet` | 11.0 MB | 1155600 | 22,186,250-23,341,849 | `1b214e8db603` |
| `tier1/x250/x250_chr18.parquet` | 8.5 MB | 677214 | 23,341,850-24,019,063 | `72db9fb0fd9e` |
| `tier1/x250/x250_chr19.parquet` | 9.3 MB | 1057376 | 24,019,064-25,076,439 | `9833dd9eb011` |
| `tier1/x250/x250_chr2.parquet` | 26.1 MB | 2164335 | 2,284,471-4,448,805 | `7d686341366b` |
| `tier1/x250/x250_chr20.parquet` | 7.9 MB | 717722 | 25,076,440-25,794,161 | `1cbb8810dbd4` |
| `tier1/x250/x250_chr21.parquet` | 4.4 MB | 380444 | 25,794,162-26,174,605 | `ec030a813dfb` |
| `tier1/x250/x250_chr22.parquet` | 5.5 MB | 578097 | 26,174,606-26,752,702 | `74bf783d96c6` |
| `tier1/x250/x250_chr3.parquet` | 20.5 MB | 1623646 | 4,448,806-6,072,451 | `f8bfd2e49511` |
| `tier1/x250/x250_chr4.parquet` | 19.3 MB | 1473930 | 6,072,452-7,546,381 | `1c606d1f75d5` |
| `tier1/x250/x250_chr5.parquet` | 18.9 MB | 1506454 | 7,546,382-9,052,835 | `d53030dead28` |
| `tier1/x250/x250_chr6.parquet` | 18.1 MB | 1475569 | 9,052,836-10,528,404 | `e9e4da379b4a` |
| `tier1/x250/x250_chr7.parquet` | 18.1 MB | 1568666 | 10,528,405-12,097,070 | `0d8ee65dbcec` |
| `tier1/x250/x250_chr8.parquet` | 16.1 MB | 1309135 | 12,097,071-13,406,205 | `e452cc1ceb6b` |
| `tier1/x250/x250_chr9.parquet` | 14.0 MB | 1226821 | 13,406,206-14,633,026 | `52d4a1b9cbf7` |
| `tier1/x250/x250_chrM.parquet` | 0.0 MB | 439 | 28,217,010-28,217,448 | `4d9d3c06be20` |
| `tier1/x250/x250_chrX.parquet` | 17.3 MB | 1246401 | 26,752,703-27,999,103 | `e6af8fde4bec` |
| `tier1/x250/x250_chrY.parquet` | 2.3 MB | 217906 | 27,999,104-28,217,009 | `5d67f9ab8519` |


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="sec-lib"></a>
## 3.3 Reference libraries (every reference file the chain carries)

One tracking row per file: 174 rows, 1.08 GB in the chain, plus the external references. Status: IN USE 68; REPLACED 66; RETIRED 40. 'In use' is confirmed by tracing which files a full run opens; a retired file leaves the chain when the instrument release is packaged (its history stays in git). The build refuses a file with no row and a row with no file. Which function reads each file, and for which instruments, comes from the chain's own traced runs (every specimen route on arrays and the .pat sequencing route).

| Id | File | What it holds | Read by (traced) | Instruments | Status | sha256 |
|---|---|---|---|---|---|---|
| `L001` | `Runtime Matrices/Atlas_Law_Calibration/README.md` (0.0 MB) | the folder's description (each library's law calibration (laboratory terms)) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `b88a220b3a7f` |
| `L002` | `Runtime Matrices/Atlas_Law_Calibration/atlas_law_calibration_v1.json` (0.0 MB) | each library's law calibration (laboratory terms); holds JSON, keys: laboratory_terms, columns, version | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `19e4ba91351a` |
| `L172` | `Runtime Matrices/Atlas_Law_Calibration/atlas_law_calibration_v3.json` (0.0 MB) | 56 cell-type columns: median reading, its uncertainty and the on-the-law flag (k = 2), from 143 atlas libraries | stage_atlas_layers.py::column_calibration | [K17](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17) | IN USE: each atlas cell type's maintenance reading on the law over the atlas laboratory's measured term (0.927): the column calibration the one button attaches | `24399731bfa4` |
| `L003` | `Runtime Matrices/Atlas_V21/sequencing_term_v1.json` (0.0 MB) | the array atlas v2.1; holds JSON, keys: source, rule, a, b, basis, status, used_for | stage_metaa_atlas.py::<module> | [AV08](#row-av08), [E01](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01) | IN USE | `8413e6a5d5e1` |
| `L004` | `Runtime Matrices/Atlas_V21/sex_chromosome_sites_v21.json` (0.5 MB) | the array atlas v2.1; holds JSON, keys: about, atlas_sites, x_sites, y_sites, sites_without_chromosome, manifests_sha256, array_probes, X_array, Y_array, source, X, Y | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `7cbb4a517fe4` |
| `L005` | `Runtime Matrices/Atlas_V21/sky_order_v21.npz` (2.5 MB) | the array atlas v2.1; holds arrays: order (813950,), unplaced (), nside (), sites_sha256 (), epic_manifest_sha256 (), hm450_manifest_sha256 () | stage_array_law.py::sky_rank | [AV06](#row-av06) | IN USE | `c61c2f7efd8e` |
| `L006` | `Runtime Matrices/Atlas_V21/territories_seq_band_v1.json` (0.0 MB) | the array atlas v2.1; holds JSON, keys: islands, domains, rule | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `b75d17db5751` |
| `L007` | `Runtime Matrices/Bare_Side/README.md` (0.0 MB) | the folder's description (per-type measured D and spread (healthy_bare_side_v1)) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `9a405001b466` |
| `L008` | `Runtime Matrices/Bare_Side/healthy_bare_side_v1.json` (0.0 MB) | per-type measured D and spread (healthy_bare_side_v1); holds JSON, keys: within_type_sd_lnD, between_type_sd_lnD, central_D0, types, slope_lnD_per_L | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `a399da6b692e` |
| `L011` | `Runtime Matrices/Celltype_Marker/README.md` (0.0 MB) | the folder's description (marker panels (older tools)) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `8dbbd47e614a` |
| `L012` | `Runtime Matrices/Celltype_Marker/detection_panel_v3.json` (0.6 MB) | marker panels (older tools); holds JSON, keys: markers, blood_ref, foreign_ref, blood_columns, noise_floor, not_detectable. version v3; built | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `30b3f774a286` |
| `L013` | `Runtime Matrices/Celltype_Marker/iamatlas_celltype_markers_v0_2.json` (0.2 MB) | marker panels (older tools); holds JSON, keys: artifact_id, source_atlas, source_sha256, selection_method, selection_criterion, algorithm_provenance, n_top_per_celltype, n_celltypes, celltype_to_class, H_min_by_class, build_date, build_session ... | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `e63d518f7cb0` |
| `L014` | `Runtime Matrices/Celltype_Marker/iamatlas_celltype_markers_v0_3_TRIAL.json` (0.4 MB) | marker panels (older tools); holds JSON, keys: markers_by_celltype, report. version v0_3_TRIAL; built | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `76b8f82a2b3d` |
| `L015` | `Runtime Matrices/Celltype_Marker/percell_exclusivity_v0.json` (0.0 MB) | marker panels (older tools); holds JSON, keys: entries | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `bdbd8c3431f7` |
| `L016` | `Runtime Matrices/Celltype_Marker/twin_family_thresholds_v1.json` (0.0 MB) | marker panels (older tools); holds JSON, keys: twin_r, cross_source_r, cross_source_low_coverage, cross_source_high_coverage, min_separating_loci, sep_delta, min_celltype_coverage, n_celltype_markers_per_celltype. version v1; built | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `ac7163ee1aad` |
| `L017` | `Runtime Matrices/Clock_Sites/epitoc2_sites.csv` (0.0 MB) | age-clock sites; holds text table, 166 lines; header: # The 163 epiTOC2 mitotic-clock CpGs (Illumina probe IDs) with each site's per-round de novo methylation probability delta and fetal level beta0. | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `2839b1f6c163` |
| `L018` | `Runtime Matrices/Clock_Sites/epitoc2_sites_v3.csv` (0.0 MB) | age-clock sites; holds text table, 166 lines; header: # The 163 epiTOC2 mitotic-clock CpGs (Teschendorff 2020, Genome Medicine 12:56) keyed by CpG number: the hg19 CpG index shared by the | stage_entropy_law.py::clock_cpgs | [C16](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16) | IN USE | `7e7eddd052e3` |
| `L019` | `Runtime Matrices/Coupling/coupling_reference_v1.json` (0.0 MB) | coupling reference; holds JSON, keys: rule, reference, band, n_read, n_listed, source | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `d80da242578a` |
| `L020` | `Runtime Matrices/Deconv_Tools/README.md` (0.0 MB) | the folder's description (Deconvolver reference: class maps, levels, lineage groups, plasma ranges) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `8990e3c2edd6` |
| `L034` | `Runtime Matrices/Gauge/cell_gauge_marks_v1.json` (0.0 MB) | the gauge marks; holds JSON, keys: book, floor, normal, breach, full_surface, left_region, right_region, direction_entry, normal_by_instrument, reading, misreading, forbidden ... | report_v4.py::_marks | [H10](HB_5_validation.md#row-h10) | IN USE: the gauge marks the report draws (floor, reference point, ceiling) | `f7071161476c` |
| `L035` | `Runtime Matrices/IAMCell_v3/deconv_reference_v3.json` (0.0 MB) | holds JSON, keys: cells, markers, per_class, per_cell_kept, sd_floor, min_calls, thin_cell_cpg_pairs_from_law_level, rule, atlas_files_sha256, output_sha256 | stage_fragments.py::deconv_ref_constants | [B12](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12), [B01](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01) | IN USE | `d9aa62f167ba` |
| `L036` | `Runtime Matrices/IAMCell_v3/deconv_reference_v3.parquet` (2.7 MB) | holds table: 6,646 rows x 149 columns (probe, adipocytes/mu, aorta endothelium/mu, b cells/mu, bladder epithelium/mu, breast basal epithelium/mu, breast luminal epithelium/mu, cardiomyocyte/mu ...) | stage_seq_atlas.py::deconv_reference_of | [A01](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01), [A02](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02), [A04](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04), [A05](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05) | IN USE | `4400367f787b` |
| `L037` | `Runtime Matrices/IAMRCell/readings_v1.json` (0.1 MB) | IAMCell section readings list; holds JSON, keys: version, families, readings, sha256_12 | stage_iamrcell.py::assemble | [A04](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04), [H10](HB_5_validation.md#row-h10) | IN USE | `13914c9213bf` |
| `L038` | `Runtime Matrices/IAM_A_Positions/hg19_cpg_chrom_ranges.json` (0.0 MB) | each type's position on the derived line; holds JSON, keys: version, date, source, use, ranges | stage_q0_intake.py::_ranges | [A01](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01), [A03](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03) | IN USE | `fb08d2fbfd15` |
| `L039` | `Runtime Matrices/IAM_A_Positions/iama_positions_v1.json` (0.0 MB) | each type's position on the derived line; holds JSON, keys: version, date, status, eps0, rule, cells, pipeline_note, evidence | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `0bfaefa27273` |
| `L040` | `Runtime Matrices/IAM_A_Positions/iama_positions_v2.json` (0.0 MB) | each type's position on the derived line; holds JSON, keys: version, date, status, eps0, rule, cells, pipeline_note, supersedes, evidence | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `1bf9bf49b38c` |
| `L048` | `Runtime Matrices/Info_Sphere/layout_v5.npz` (2.7 MB) | the Information Sphere's pixel map; holds arrays: ids (191458,), X (191458, 3), cell (191458,), sgn (191458,), size (191458,), margin (191458,), cells (79,), cell_family (79,) ... | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `4ac216bdaed1` |
| `L049` | `Runtime Matrices/Intake/intake_thresholds_v1.json` (0.0 MB) | intake rules; holds JSON, keys: call_rate, detection, bead, bisulfite_conversion. version v1; built | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `58f7e6073e8f` |
| `L050` | `Runtime Matrices/Intake/intake_thresholds_v2.json` (0.0 MB) | intake rules; holds JSON, keys: call_rate, detection, bead, bisulfite_conversion, hybridization, extension. version v2; built | stage_0_intake.py::_intake_thresholds | [R01](HB_4_7_the_array_route_450k_and_epic.md#row-r01) | IN USE | `c0941e5a58d2` |
| `L051` | `Runtime Matrices/Lab_Correction/conversion_ref_v1.json` (0.0 MB) | conversion correction; holds JSON, keys: q_ref, libraries, skipped, q_p05, q_p95, q_mean, q_sd, basis, by_library | stage_conv_corr.py::load_ref | [B07](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [K04](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04) | IN USE | `47f42efae906` |
| `L069` | `Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_blood_v1.npz` (0.0 MB) | Repli-seq timing (ENCODE); holds arrays: starts (2821,), labels (2821,), cuts (2,), n_cpg (1,), tracks (6,) | stage_q2_selfref.py::timing_runs | [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) | IN USE | `84a6abdbf582` |
| `L070` | `Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_endothelial_v1.npz` (0.0 MB) | Repli-seq timing (ENCODE); holds arrays: starts (4252,), labels (4252,), cuts (2,), n_cpg (1,), tracks (1,) | stage_q2_selfref.py::timing_runs | [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) | IN USE | `13372eebfa63` |
| `L071` | `Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_epithelial_v1.npz` (0.0 MB) | Repli-seq timing (ENCODE); holds arrays: starts (3111,), labels (3111,), cuts (2,), n_cpg (1,), tracks (4,) | stage_q2_selfref.py::timing_runs | [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) | IN USE | `2454f24260d0` |
| `L072` | `Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_v1.npz` (0.0 MB) | Repli-seq timing (ENCODE); holds arrays: starts (2855,), labels (2855,), cuts (2,), n_cpg (1,), tracks (15,) | stage_q2_selfref.py::timing_runs | [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17) | IN USE | `f4a4835c8ff2` |
| `L073` | `Runtime Matrices/Report/report_text.json` (0.1 MB) | report settings; holds JSON, keys: intro, sections, sequencing | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `5b23a921f67a` |
| `L141` | `Runtime Matrices/Stage_T/selftare_typeII_EPIC_v1.json` (10.0 MB) | self-tare references; holds JSON, keys: version, label, date, rule, n, n_typeII_new, ref_arrays, ref_anchors, sets, ref_value, design, source_arrays ... | stage_t_selftare.py::_json |  | IN USE: Stage T step 1, the array self-tare, on every array reading (row R13) | `652906dff10a` |
| `L142` | `Runtime Matrices/Variant_Mask/README.md` (0.0 MB) | the folder's description (variant mask) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `4871c91bc95b` |
| `L173` | `Runtime Matrices/Mappability_Blacklist/hg19-blacklist.v2.bed.gz` (0.0 MB) | 834 hg19 regions (275 Mb), BED: chromosome, start, end, kind (High Signal Region, Low Mappability) | stage_atlas_layers.py::blacklist (read by the set-aside step on every sequencing run; the traces predate it) | [AT29](#row-at29) | IN USE: The regions where reads pile up or cannot be placed uniquely, whatever the assay; every atlas CpG inside leaves the law readings (set-aside bit 64). | `1a4ba636f791` |
| `L174` | `Runtime Matrices/Mappability_Blacklist/README.md` (0.0 MB) | text | documentation of L173, not read by a run | [AT29](#row-at29) | IN USE: What the blacklist file is, its source and checksum, and what reads it. | `daccdcbaac51` |
| `L143` | `Runtime Matrices/Variant_Mask/variant_cpg_mask_v1.npz` (3.1 MB) | variant mask; holds arrays: cpg_index (2139228,) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `d433cada07d6` |
| `L144` | `Runtime Matrices/Where/README.md` (0.0 MB) | the folder's description (the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py)) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `17ee8fa6081d` |
| `L145` | `Runtime Matrices/Where/where_groups_null_v5.json` (0.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: kind, libraries, bins_edges, sets, note | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `0c0027949d93` |
| `L146` | `Runtime Matrices/Where/where_null_v1.json` (0.3 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: kind, libraries, types, units, bins, rule | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `1059ff2fbed7` |
| `L147` | `Runtime Matrices/Where/where_null_v2.json` (0.3 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: kind, libraries, types, units, bins, rule | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `aa3cd14cd4f8` |
| `L148` | `Runtime Matrices/Where/where_rates_v1_part1.npz` (19.5 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `c0bd371ea48e` |
| `L149` | `Runtime Matrices/Where/where_rates_v1_part2.npz` (19.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `c17c72f08103` |
| `L150` | `Runtime Matrices/Where/where_rates_v1_part3.npz` (20.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (237850,), types (19,), loss (19, 237850), gain (19, 237850) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `1157d17af0b1` |
| `L151` | `Runtime Matrices/Where/where_rates_v2_part1.npz` (19.7 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `3680c4af1845` |
| `L152` | `Runtime Matrices/Where/where_rates_v2_part2.npz` (18.5 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `ffb207f41aba` |
| `L153` | `Runtime Matrices/Where/where_rates_v2_part3.npz` (21.1 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `19dd679a88c3` |
| `L154` | `Runtime Matrices/Where/where_rates_v2_part4.npz` (20.1 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `b280b903c311` |
| `L155` | `Runtime Matrices/Where/where_rates_v2_part5.npz` (17.1 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `0c9eb45e1c75` |
| `L156` | `Runtime Matrices/Where/where_rates_v2_part6.npz` (20.3 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `06cec52d4aae` |
| `L157` | `Runtime Matrices/Where/where_rates_v2_part7.npz` (19.8 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (8,), loss (8, 592067), gain (8, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `208a88e42350` |
| `L158` | `Runtime Matrices/Where/where_rates_v2_part8.npz` (3.4 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: unit (592067,), types (1,), loss (1, 592067), gain (1, 592067) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `6bccfa7d3520` |
| `L159` | `Runtime Matrices/Where/where_ref_v1.json` (0.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: kind, build, cpgs, units, regions, key_check, sources, array_blind_islands | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `e87a1d36f951` |
| `L160` | `Runtime Matrices/Where/where_ref_v2.json` (0.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: kind, build, definitions, sources, stats | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `1bb3d98d0824` |
| `L161` | `Runtime Matrices/Where/where_regions_v1.parquet` (1.4 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds table: 28,218 rows x 9 columns (region, chr, start, end, cpgs, array_probes, island, gene ...) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `554c67824241` |
| `L162` | `Runtime Matrices/Where/where_regions_v2.parquet` (3.3 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds table: 28,218 rows x 20 columns (region, chr, start, end, cpgs, array_probes, island, gene ...) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `cdb13b5b85c9` |
| `L163` | `Runtime Matrices/Where/where_rules_v1.json` (0.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds JSON, keys: version, source, rule, pooled, types | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `59571d9faeb9` |
| `L164` | `Runtime Matrices/Where/where_sets_v3.npz` (3.4 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds arrays: blood/copy_timing_early/units (190943,), blood/copy_timing_early/off (687,), blood/copy_timing_early/side (), blood/copy | stage_where_groups.py::load_sets | [G12](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12), [G13](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13) | IN USE | `25472a12c15d` |
| `L165` | `Runtime Matrices/Where/where_shape_ref_v1.part1` (0.1 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `a92fedfe23f7` |
| `L166` | `Runtime Matrices/Where/where_shape_ref_v1.part2` (0.0 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `e28253f73aa3` |
| `L167` | `Runtime Matrices/Where/where_units_v1.parquet` (13.7 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds table: 592,067 rows x 10 columns (unit, chr, start, end, cpgs, array_probes, island, gene ...) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `c16ab272d8e6` |
| `L168` | `Runtime Matrices/Where/where_units_v2.parquet` (23.4 MB) | the Locator: per-place rates, nulls, gene relation (promoter genes within 2 kb, CpG-island context; build_where_genes_v2.py); holds table: 592,067 rows x 21 columns (unit, chr, start, end, cpgs, array_probes, island, gene ...) | stage_where.py::name | [A01](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01), [B15](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15), [C04](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04), [C16](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16), [C17](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17), [C20](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20) | IN USE | `ad9eec4d15df` |
| `L169` | `Runtime Matrices/trace_detection_panel_v1.json` (2.7 MB) | trace detection panel; holds JSON, keys: thresholds, addresses, class_means, class_sds | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `c660883f2e07` |
| `L170` | `ref/hg19_cpg_positions.npz` (published with the chain release) | every CpG's genome position (hg19), read by the molecule counter (IAM_Q2_POSITIONS) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `` |
| `L171` | `Atlas_IAMCell_v3 tier 0 and tier 1 (Zenodo 10.5281/zenodo.25001829)` | the atlas layers the chain reads through IAMCELL_ATLAS (checked by the atlas door) | not opened by a traced run |  | IN USE (not opened by the traced sequencing (.pat) and array runs; the BAM and FASTQ traces decide) | `` |


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="sec-external"></a>
## 3.4 References outside the repository

Files and software the chain reads that are not carried in the repository: where each comes from and how the chain finds it.

| Reference | Kind | What it is for | Read by | How a researcher gets it |
|---|---|---|---|---|
| hg19_cpg_positions.npz | CpG positions | Every hg19 CpG's position in the atlas numbering; turns a molecule file's coordinates into CpG numbers. | stage_q2_selfref (density tallies), stage_v4 | IAM_Q2_POSITIONS=<file> or --q2-positions |
| mm10-bwameth-index-v1 (GitHub release) | aligner index (mouse) | The mouse genome index, for mouse libraries. | alignment of mouse libraries (test material only) | as hg19 (INDEX_TAG_MM10) |
| hg19-bwameth-index-v1 (GitHub release of the repository) | aligner index and CpG dictionary | The hg19 aligner index for raw reads (FASTQ route): reads are aligned to the same genome numbering the atlas uses. | alignment (bwa-meth on hg19 + lambda + pUC19), wgbstools' CpG.bed.gz for stage_seq_atlas.table_to_lbeta (--coverage, --cpg-bed / IAM_CPG_BED) | streamed in parts listed in its SHA256SUMS by the alignment jobs (erase_gh.sh) and the coverage workflow (cov_read.yml) |
| R + Bioconductor sesame and sesameData (EPICv2 annotation) | array calibrator (software and data) | Calibrates EPIC v2 arrays (option --sesame-rscript). | EPIC v2 IDAT pairs (dev_stages.epicv2_calibrate) | installed with R; sesameDataCache() once; the one button finds Rscript on the PATH, or METHYLPHYS_SESAME_RSCRIPT / --sesame-rscript |
| methylprep 1.7.1 | array calibrator (software) | Reads raw IDAT pairs and applies noob background and dye-bias correction (K22). | Stage 1 (EPIC v1 and 450K IDAT pairs) | requirements.txt |
| Illumina manifests: HumanMethylation450k_15017482_v3.csv.gz, MethylationEPIC_v-1-0_B4.CoreColumns.csv.gz, HumanMethylationEPIC_manifest_v2.csv.gz | array manifests | The array platforms' probe manifests (450K, EPIC v1, EPIC v2): each probe's CpG, design and color channel. | Stage 0 intake (array type), Stage 1 calibration (EPIC v1, 450K) | methylprep downloads on first use (IAM_MANIFEST / --manifest-dir to point at a copy) |
| UCSC hg38ToHg19 chain | coordinate lift | Lifts hg38 coordinates onto hg19 for files aligned to hg38. | stage_seq_atlas.lift_to_hg19 (--coverage --genome hg38) | pyliftover downloads on first use |
| UCSC hg19 annotation (cpgIslandExt, refGene, rmsk and others for the Locator's place tables) | genome annotation | Gene names, islands, shores and repeats for the places table (G08). | stage_where (the Locator) | tools/build_where_tables.py (builds where_units_v2, where_regions_v2, where_ref_v2 into Runtime Matrices/Where) |
| Atlas_IAMCell_v3 (14 archives: tier0 and tier1 layers) | sequencing reference atlas | The sequencing atlas: 74 cell types at every one of 28.2 million hg19 CpGs, with the law's level, the counts, the noise maps, the covariance, the masks and the background (Part 3.2). | stage_iamcell_atlas, stage_seq_atlas (Deconvolver reference v3), stage_law_sphere, stage_atlas_layers, stage_percell_law, stage_where | tools/fetch_atlas_v3.py (resumable; each archive against SHA256SUMS.txt), then IAMCELL_ATLAS=<folder> |


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
