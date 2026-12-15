[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


<a id="sec-globe"></a>
## 4.6 The Globe and the Locator: where along the genome

Where change sits: clustering, scale, regions, genes, with false-discovery control: address.

| Row | Question | Basis |
|---|---|---|
| [Spatial clustering of departures (entropy side, whole genome, own cell)](#row-g01) | Do the cell's methylation-entropy departures from the reference level clump together along the genome, or are they scattered independently CpG by CpG? | DERIVED |
| [Epimutation load (stochastic epigenetic mutations, SEM load)](#row-g02) | What share of CpG sites or windows carry a methylation departure so extreme (beyond three standard deviations from the reference) that it counts as a stochastic epigenetic mutation rather than ordinary sample spread? | DERIVED |
| [Overdispersion of maintenance error between regions](#row-g03) | Across 1,000-CpG regions, does the held (maintenance-methylated) error cluster more than binomial sampling around the law's own expected hold-error would predict? | DERIVED |
| [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](#row-g04) | At which genomic scales — fine CpG-to-CpG patches versus broad domains such as PMDs — does the departure from the derived reference level show real spatial structure rather than scatter consistent with chance? | DERIVED |
| [Differentially methylated blocks (genome globe; on X/Y separately)](#row-g05) | Of the blocks (and their underlying 1,000-CpG regions) on the genome globe, how many have a held methylation error or level that departs beyond the family-wise significance line, counted separately for the X and Y chromosomes? | DERIVED |
| [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](#row-g07) | At each genomic place, does the observed methylation count depart from the expectation set by the sample's sequencing depth and cell-type mixture, and after controlling the false discovery rate across all places tested, is that departure a loss or a gain? | DERIVED |
| [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](#row-g08) | For a given CpG site, which gene is it nearest to, is it in a promoter or gene body, and what kind of CpG-density neighborhood (island, shore, shelf, open sea) does it sit in? | ESTABLISHED |
| [Array-blind regions](#row-g09) | Which CpG positions in the genome carry no 450K or EPIC array probe at all, so methylation there can only be read by sequencing? | ESTABLISHED |
| [Per-CpG detection limit at sequencing depth](#row-g10) | At a given per-site sequencing coverage, how many methylated (or unmethylated) read counts at a CpG are needed before a loss or gain of methylation can be called with confidence, and how many such calls are expected to occur by chance across the windows surveyed? | DERIVED |
| [Region families (copy timing, clock, islands, domains runs)](#row-g12) | How many genomic places fall into each region family — copy-timing domains, clock CpGs, CpG islands, domain runs — within each cell family's layout? | DERIVED |
| [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](#row-g13) | Which 2 kb and 10 kb genomic windows show co-methylation coupling or run lengths of consecutive methylation calls that fall outside the bulk distribution, flagging epivariation? | DERIVED |
| [Changed places vs reference chance-call allowance](#row-g14) | At a CpG site, does the count of switched methylation calls (methylated-to-unmethylated or the reverse, relative to the reference) exceed the chance-call allowance set for that cell type, so the switch can be trusted as a real change rather than noise? | MEASURED BY ROLE |
| [Morphology of methylation-departure regions (Minkowski functionals)](#row-g15) | Beyond how much of the genome departs from its reference methylation level, what shape do the departure regions take — how much area do they cover, how long is their boundary, and how many separate patches are there? | DERIVED |
| [Large-scale tilt of the departure map (monopole, dipole)](#row-g16) | Across the genome mapped onto the globe, what is the overall mean departure from the reference level (the monopole) and is there a large-scale directional tilt in that departure (the dipole), with chrX showing the sex difference? | DERIVED |
| [Equal-area genome map (HEALPix pixelization)](#row-t02) | Is change clustered along the genome or scattered? | STATISTICS |
| [Null tests (shuffled and sign-flipped)](#row-t04) | Would this reading appear with no real signal? | STATISTICS |
| [Scale of departures along the genome (angular power spectrum, MASTER)](#row-t05) | Do departures have a characteristic genomic scale? | DERIVED |
| [Shape of departing regions (Minkowski functionals)](#row-t06) | Do departing regions form patches unlike noise? | DERIVED |
| [Mean and large-scale tilt of the departure map (monopole, dipole)](#row-t11) | Is there a genome-wide offset or a chromosome-wide tilt? | DERIVED |
| [False discovery rate (Benjamini-Hochberg)](#row-t20) | Which of many called places are real? | STATISTICS |
| [Mitotic clock CpGs (epiTOC2)](#row-t21) | How many divisions has the tissue's DNA recorded? | DERIVED |
| [Replication timing (Repli-seq)](#row-t22) | Is methylation loss concentrated in late-replicating DNA? | ESTABLISHED |
| [Block-shuffle null](#row-t32) | Is clustering real once neighboring CpGs' correlation is kept? | STATISTICS |
| [Index of dispersion](#row-t34) | Are counts more variable than counting alone allows? | STATISTICS |
| [Within-person comparison of two samples (difference imaging)](#row-t35) | What changed between two samples of one person? | STATISTICS |

<a id="row-g01"></a>
### Spatial clustering of departures (entropy side, whole genome, own cell)

**Basis:** DERIVED

**Read against.** DERIVED: clustering of departures from the law's level

**Question.** Do the cell's methylation-entropy departures from the reference level clump together along the genome, or are they scattered independently CpG by CpG?

**Purpose.** Asks whether a cell's methylation-entropy departures from the reference level cluster along the genome in runs, as domain-wide change would, or land independently CpG by CpG.

**Equation.** `c = var(sqrt(10) mean z_block) / var(z), C = c / 1.0103; z_i = (H(beta_i) - H(ref_i)) / s_i`  
*Symbols:* {'beta_i': 'measured methylation fraction at CpG i (bisulfite sequencing)', 'H(beta_i)': 'methylation entropy at CpG i computed from beta_i', 'H(ref_i)': "the reference entropy level for CpG i (the cell type's derived reference, supplied from elsewhere in the chain)", 's_i': 'per-CpG scale used to standardize the departure into a z-score', 'z_i': 'standardized entropy departure at CpG i, own cell vs its own reference', 'block': 'a window of adjacent CpGs along the genome; the sqrt(10) factor reflects 10-CpG blocks', 'mean_z_block': 'average z across each block', 'var(.)': 'variance taken across blocks (numerator) or across all CpGs genome-wide (denominator)', 'c': 'raw spatial-clustering ratio: block-averaged variance over single-CpG variance', '1.0103': 'normalization constant fixing the ratio at 1 for a random (non-clustered) arrangement at this block size', 'C': 'reported clustering score; C = 1 means departures are spatially random, C > 1 means departures clump along the genome'}

**What it does.** This takes the per-CpG methylation-entropy departures from reference across the whole genome in one cell and asks whether they fall in runs along the chromosome - as would be expected if loss of maintenance fidelity or PMD-like entropy spread moves domain by domain - rather than landing independently at scattered CpGs. A C near 1 says the departures are positioned no differently than chance; C above 1 says neighboring CpGs tend to depart together, pointing to local, correlated departure rather than isolated single-site noise.

**IAM's Law used.** none: this row runs on the statistics side (a block-variance / spatial autocorrelation test) and does not itself call the law module. H(ref_i) inside z_i is fed in from the law's derived reference entropy level per CpG/cell type, computed elsewhere in the chain, but the clustering ratio c, the final score C, and the 1.0103 normalization are pure statistics, not law outputs.

**How it works.** Asks whether the sample's departures from the law sit in runs along the genome or are scattered. stage_globe_v3.departures gives each Law Sphere pixel read (at least 20 calls) a counting z on its own side of the coin flip: at held pixels x = unmethylated calls with expected share 1 - e, at unmethylated pixels x = methylated calls with expected share e, z = (x - n s)/sqrt(phi n s (1 - s)), positive = more writing. The read pixels are put in genome order and clustering computes c = var(sqrt(L) x mean z over runs of L consecutive pixels)/var(z) for L = 10, divided by its mean over 20 free shuffles (C), and for L = 100 divided by its mean over 20 within-chromosome shuffles of runs of 10 pixels (C_wide); each has a k = 2 limit from its null spread; neighbor correlations at lags 1-9 are printed. Output: globe.clustering. Resolution: pixel, whole sample (a per-cell clustering belongs to the per-cell stage).

**Why it is built this way.** Under the law each pixel departs independently around its own expected point, so the variance of run means scaled by sqrt(L) equals the pixel variance: C = 1 is the law's value. Normalizing by shuffles of the sample's own z, instead of a typed constant, makes the null exact for the sample's own one-point distribution. The wide reading against the block-shuffled null keeps short-range correlation and asks whether runs of 100 pixels cluster beyond it, so domain-scale change is not confused with local correlation. Using the sample's own overdispersion phi keeps copy noise out of the departures.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py) checks that a sample drawn on the law reads C and C_wide within their limits, and that a sample with departures planted on a run of chr1 pixels reads C_wide beyond its limit. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2, the threshold used. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** RUN, RUN_WIDE, LAGS and N_NULL are constants in stage_globe_v3.py; the expected point comes from expect_v3 (atlas v3, law module); phi from stage_deconv_tools.measure_phi. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Spatial correlation of methylation along the genome is well studied: co-methylation decays with distance, and block-like changes are called between groups by smoothing methods. New: clustering of one sample's departures from the law's expected point, measured against the sample's own shuffle and block-shuffle nulls, with the law's value 1 as the reference. No prior use of this variance-ratio form on methylation departures from a physical reference has been found.

**In power-system terms.** *No grid counterpart named for the block size itself. The instrument it serves (the per-site maintenance reading-side the departure-clustering reading) corresponds to the state estimator chi-square bad-data test (normalized residuals).; state estimator chi-square bad-data test (normalized residuals); State estimator chi-square bad-data test (normalized residuals).* (no counterpart; analogy). The block size sets how the departure map is grouped in genome order before the clustering test; that test asks whether departures cluster beyond what counting noise gives, the same question the bad-data test asks of measurement residuals. The the per-site maintenance reading-side the departure-clustering reading as a whole is compared (in its instrument record) to the state estimator's chi-square bad-data test. The per-site maintenance reading's the departure-clustering reading asks whether the departures cluster beyond what counting noise gives, the same question the bad-data test asks of measurement residuals; the limit of 1.0078 is the line on that test above which the pattern reads as clumped rather than merely noisy.

**Other inputs.** H(beta_i) from bisulfite-sequencing beta values per CpG; H(ref_i) the derived reference entropy level per CpG/cell type (supplied from the law pipeline upstream); s_i the per-CpG standardizing scale; block size set by the sqrt(10) factor (10-CpG blocks); 1.0103 calibration constant for the random-arrangement baseline at this block size; whole-genome CpG set, own cell's own methylation calls.

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Clustering of departures](HB_6_everything_iamcell_reports.md#res-globe-clustering).

**Credit.** spatial autocorrelation test (statistics), applied here to genome-wide CpG methylation-entropy departures

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** Low-coverage regions break runs and pull clustering toward chance; the random-arrangement baseline is set for 10-CpG blocks, so other block sizes need their own baseline.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g02"></a>
### Epimutation load (stochastic epigenetic mutations, SEM load)

**Basis:** DERIVED

**Read against.** DERIVED: departures counted against the law's level with counting statistics

**Question.** What share of CpG sites or windows carry a methylation departure so extreme (beyond three standard deviations from the reference) that it counts as a stochastic epigenetic mutation rather than ordinary sample spread?

**Purpose.** Counts the share of CpGs or windows with a departure beyond three standard deviations, the stochastic epigenetic mutations, separating isolated extreme departures from a broad shift.

**Equation.** `share of units with |z| > 3`

**What it does.** This tallies, across all scored CpGs or windows, how many show a methylation departure so large it sits past three standard deviations from the comparison distribution for that site -- the field's stochastic epigenetic mutations (SEM), distinct from the smoother, genome-wide spread captured by methylation entropy or epipolymorphism. The per-site departures are laid out as a map across the genome the way a cosmologist lays fluctuations out across the sky (the 'sky' framing and the clustering/outlier statistics behind it are borrowed from cosmological sky-map analysis of fluctuation fields); here the 'sky' is the methylome and the outliers are candidate epimutations. A high share flags a sample with unusually many extreme, isolated CpG departures, which is read in the field as elevated sporadic de novo/maintenance error rather than a shift in the overall reference level.

**IAM's Law used.** none: this is a statistical outlier-clustering count (a three-sigma threshold applied to per-unit z-scores against the sample's own comparison distribution), not a quantity IAM's Law generates -- M, FLOOR, EPS_LAW, the domain functions, etc. are never invoked here.

**How it works.** Counts the share of Law Sphere pixels whose departure is extreme. For each pixel read, stage_globe_v3.departures gives two tail probabilities against the law's null: right (more departing calls than the law's expected point allows, stage_where.null_p) and left (fewer, null_p_left). The null is counting with the sample's own copy overdispersion phi (beta-binomial), mixed over the person-to-person width (SD_PERSON_LN_HELD on held pixels, SD_PERSON_LND_BARE on unmethylated pixels) by 9-node Gauss-Hermite quadrature, evaluated exactly where the normal screen gives |z| of at least 0.5. stage_globe_v3.read reports the share of pixels whose tail probability is below the one-sided three-sigma tail (0.00135) on the right, on the left and in total, beside the share the law's null allows. Output: globe.epimutation_load. Resolution: pixel, whole sample.

**Why it is built this way.** The field's three-sigma rule is kept so the reading is recognizable, but sigma is replaced by an exact tail under the law's own null, so a pixel's extremity is judged against what counting and ordinary person variation can produce at its own depth, not against the spread of a cohort. Splitting right and left reads the gauge's direction: extreme pixels with more writing (toward the full surface) and with less. Because the null states the share it allows, the load has a reference value for one sample.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): a sample drawn under the law must show right and left tail shares within the tail probability plus two binomial standard errors; a planted sample must show the right share above that bound. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** SEM_K (the sigma threshold) is in stage_globe_v3.py; the null's widths are the law module inputs SD_PERSON_LN_HELD and SD_PERSON_LND_BARE; GH_NODES and SCREEN_Z are in stage_where.py. W_GLOBE and W_LOCATOR are rerun. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Stochastic epigenetic mutations and the epigenetic mutation load are established (usually a value beyond a fixed spread of a cohort's distribution at that CpG). The field's definition needs a cohort. New: the load of one sample against the law's expected point and an exact counting-and-person null, split into more and less writing. The field compares, so its answer moves with the controls it chooses; here the reference is fixed by the law, so one sample gets a distance with its uncertainty and no control group is needed.

**In power-system terms.** *state estimator chi-square bad-data test (normalized residuals)* (analogy). the per-site maintenance reading's the departure-clustering reading asks whether the departures cluster beyond what counting noise gives, the same question the bad-data test asks of measurement residuals.

**Other inputs.** per-CpG or per-window z-scores (already computed upstream from each unit's reference mean and SD), the fixed threshold of 3 (the conventional three-sigma outlier cutoff), and N from the sequencing counts/platform; all are statistical-pipeline inputs, not law outputs.

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Epimutation load](HB_6_everything_iamcell_reports.md#res-globe-epimutation-load).

**Beware.** The share depends on the per-site spread used for the z-scores, and low depth inflates extreme values at thinly covered sites.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g03"></a>
### Overdispersion of maintenance error between regions

**Basis:** DERIVED

**Read against.** DERIVED: between-region spread against the law's steady-state maintenance error

**Question.** Across 1,000-CpG regions, does the held (maintenance-methylated) error cluster more than binomial sampling around the law's own expected hold-error would predict?

**Purpose.** Tests whether maintenance error across 1,000-CpG regions clusters more than binomial sampling around the law's own expected error for each region would allow, separating domain-level clustering from sampling noise.

**Equation.** `C = sum_b (k_b - eps_b o_b)^2 / sum_b eps_b (1 - eps_b) o_b, eps_b = eps(x_b, L)`

**What it does.** This instrument asks whether maintenance methylation error — the held-but-wrong CpG calls left behind by DNMT1 maintenance copying — is spread evenly across the genome the way independent coin-flip (binomial) noise would predict, or whether it clusters into particular 1,000-CpG regions, as seen in partially methylated domains. It compares each region's observed held count k_b against the error level the law assigns that region (eps_b), and sums the squared mismatches scaled by the binomial variance each region should have. A value near 1 says the region-to-region spread matches sampling noise around the law's own hold-error expectation; a value well above 1 flags true biological clustering of maintenance error, relevant to epipolymorphism and entropy readings taken from bisulfite sequencing data.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`).

**How it works.** Asks whether steady-state maintenance errors vary between pixels more than counting at the law's point allows. stage_globe_v3.overdispersion takes every held pixel with at least 200 held-error opportunities, not a depth pile-up, and a defined law steady-state maintenance error. For each, the expected count is E = opp x EPS_LAB(eps_b), where eps_b is the law's steady-state maintenance error at that pixel in the sample's own shares and EPS_LAB applies the laboratory term. It reports the index of dispersion against the law, sum (k - E)^2/(E (1 - p))/pixels, with a standard error from the binomial fourth moment; the index around the sample's own level (scaled by A = sum k/sum E); the between-pixel squared coefficient of variation rho (Williams 1982) and rho beyond the copy overdispersion phi; and the level against the law. Output: globe.overdispersion_between_pixels. Law values: index 1, rho 0. Resolution: Law Sphere pixel (an island or 50 CpGs).

**Why it is built this way.** If every held CpG is restored by its own paid restore at its own steady-state maintenance error, the counts of steady-state maintenance errors per pixel scatter binomially around the law's expectation: index 1. An index above 1 says some pixels lose more than others beyond counting, which is clustering of maintenance error by region. Comparing with the law's point and with the sample's own level separates a uniform shift (more writing everywhere) from uneven writing; subtracting the copy overdispersion keeps PCR copies from being read as biology.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on a sample drawn on the law the index must lie within two standard errors of 1; with steady-state maintenance error planted at three times the law on a run of pixels, the index must exceed 1 by more than two standard errors. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the stage function on it, and judges the result by its own counting uncertainty at k = 2. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** MIN_OPP and the pile-up rule are in stage_law_sphere.py; the laboratory term is ATLAS_TERM_LAW, computed through EPS_LAB; the law's steady-state maintenance error per pixel comes from the atlas v3 layers via expect_v3. Code: stage_globe_v3.overdispersion. The W_GLOBE check is rerun after changes. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Overdispersion of methylation counts is standard (beta-binomial models estimated empirically from replicates). New: the dispersion of one sample's steady-state maintenance errors measured against the law's own steady-state maintenance error at each pixel, so the reference is physical and index 1 has a meaning without replicates. The index around the sample's own level is the standard overdispersion statistic; the new part is the second index against the law's point and the separation of copy overdispersion from biological dispersion in one sample.

**In power-system terms.** *The state estimator's predicted value (state estimate) that a bad-data residual is checked against; state estimator chi-square bad-data test (normalized residuals)* (no counterpart; analogy). The the departure-clustering reading instrument as a whole is compared (in its own record) to the state estimator's chi-square bad-data test; this setting only fixes the regions (1,000 CpGs) that test is summed over. The primer gives a grid analogy for the the departure-clustering reading instrument as a whole (the state estimator's chi-square bad-data test), but it gives no grid counterpart for this specific minimum-opportunities cutoff. This is the predicted-losses term inside the state estimator's chi-square bad-data test: the squared departure of each region's steady-state maintenance errors from its own predicted losses, taken over the counting variance. It plays the role of the expected reading a residual is measured against, though the the departure-clustering reading's ratio-of-sums form is not identical to the estimator's sum-of-ratios form. the maintenance error rate's the departure-clustering reading sums each region's squared departure from its predicted losses over the counting variance; the state estimator's bad-data test sums squared measurement residuals over their variances. The form is the same kind of statistic (the the departure-clustering reading uses the ratio of sums, the estimator the sum of ratios); 1 means consistent with the model.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Overdispersion between pixels](HB_6_everything_iamcell_reports.md#res-globe-overdispersion-between-pixels).

**Beware.** Regions with few held opportunities add noise to the sum; conversion artifacts concentrated in some regions can mimic clustering.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g04"></a>
### Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)

**Basis:** DERIVED

**Read against.** DERIVED: spectrum of the map of departures from the law (ratio to the law's white level)

**Question.** At which genomic scales — fine CpG-to-CpG patches versus broad domains such as PMDs — does the departure from the derived reference level show real spatial structure rather than scatter consistent with chance?

**Purpose.** Gives the scale spectrum of the departure map from the derived reference level, telling at which genomic scales (fine CpG patches or broad domains such as PMDs) departures have real spatial structure.

**Equation.** `pseudo-C_l of the departure map against a block-shuffle null`  
*Symbols:* D: departure map, the observed methylation level at each CpG/window minus the law's derived reference level, laid out across the genome's 'sky'; M_obs: observed methylation level from bisulfite sequencing at that position; M_ref: the derived reference level at that position; l: scale index (low l = broad domain-scale structure such as PMDs, high l = fine CpG-scale structure); a_lm: projection coefficients of the departure map at scale l; pseudo-C_l: bandpower at scale l, corrected for coverage mask; block-shuffle null: surrogate departure maps built by shuffling genomic blocks, which keeps short-range local correlation intact but destroys genuine long-range spatial pattern; p: empirical p-value, the fraction of shuffled-null bandpowers at or above the observed one

**What it does.** 

**IAM's Law used.** none: this instrument tests whether the spatial pattern of the departure map has real scale structure, using a shuffled-block null distribution; the departure map it operates on is expressed relative to the law's derived reference level, but the power-spectrum decomposition and the null itself are a statistical test, not a reading of the law

**How it works.** Measures at which genomic scales departures carry structure. The counting z of every Law Sphere pixel read (positive = more writing) is placed on an equal-area HEALPix map (NSIDE 128) in genome order and summed per sky pixel with a 1/sqrt(count) weight (stage_globe_v3.paint). sky_statistics computes the pseudo angular power spectrum of the cut sky (unread sky pixels masked, hard mask) up to l = 255 and averages it in six bands (2-8, 9-24, 25-64, 65-128, 129-191, 192-255). Each band is divided by the law's white level, 4 pi/Npix x f_sky (unit variance per sky pixel under the law), by its mean over 20 shuffles of the sky pixels, and by its mean over 20 maps made from within-chromosome block shuffles (runs of 10 pixels). Output: globe.spectrum, with the bands above the block-shuffled maximum. The MASTER coupling-matrix inversion is not applied; ratios to the nulls cancel the mask.

**Why it is built this way.** Under the law each pixel's departure is independent unit noise, so the spectrum is white at a level the law fixes: every band reads 1. Power above 1 at low l means large domains depart together; at high l, focal change. The shuffle null keeps the one-point distribution and destroys arrangement; the block-shuffle null also keeps short-range correlation, so a band above it reflects structure larger than neighboring pixels. The layout is genome order, so angular scale maps to genomic span.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on a sample drawn from the law, every band's ratio to the law's white level must lie within 2 sqrt(2/m) + 0.05 of 1, where m is the band's mode count times f_sky. No planted check yet requires a band to rise for a planted domain-scale change. No automated check yet covers this step: a change to its code would not cause any check to fail, so the step's output depends on code review and on the upstream checks named here, until a planted check with a known answer is added.

**How to change or replicate it.** NSIDE and N_NULL are in stage_globe_v3.py; BANDS, LMAX and the mask choice in sky_statistics.py; the layout in genome_rank. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Pseudo-C_l power spectra of masked maps (Hivon et al. 2002) are standard in cosmology. No prior use in DNA methylation has been reported. New here: the scale spectrum of one sample's departures from the law, with a white level set by the law's constants (stage_law_constants.py, computed from the law's measured inputs), and shuffle and block-shuffle nulls. The bands' ratios to shuffled and block-shuffled nulls of the same map follow the CMB practice of testing a spectrum against its own noise realizations; here the noise is the law's counting and person spread.

**In power-system terms.** *one-line diagram with alarms by substation* (analogy; no counterpart). Where the problem is. The packet and primer give no grid-language entry for this specific cross-spectrum step; own grid wording does not cover it.

**Other inputs.** the departure map supplied by an upstream chain stage (per-CpG or per-window observed methylation minus the law's derived reference level); the genome-to-sky coordinate mapping used by the decoder; the coverage mask (low-coverage or blacklisted regions excluded); block size and number of shuffles used to build the null; these are pipeline/data-format choices, not law quantities

**What it produces.** [Angular spectrum of the array map](HB_6_everything_iamcell_reports.md#res-array-globe-spectrum); [Angular spectrum of the Globe](HB_6_everything_iamcell_reports.md#res-globe-spectrum); [Sky in the mixture](HB_6_everything_iamcell_reports.md#res-sky).

**Credit.** pseudo-C_l / MASTER algorithm: Hivon, E., Gorski, K.M., Netterfield, C.B., Crill, B.P., Prunet, S., Hansen, F. 2002, ApJ, 567, 2, 'MASTER of the Cosmic Microwave Background Anisotropy Power Spectrum: A Fast Method for Statistical Analysis of Large and Complex Cosmic Microwave Background Data Sets'

**Beware.** The coverage mask (low-coverage and blacklisted regions) couples scales and must be corrected; sparse array coverage leaves large masked areas.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g05"></a>
### Differentially methylated blocks (genome globe; on X/Y separately)

**Basis:** DERIVED

**Read against.** DERIVED: blocks' departures from the law's level; significance by multiple-testing control

**Question.** Of the blocks (and their underlying 1,000-CpG regions) on the genome globe, how many have a held methylation error or level that departs beyond the family-wise significance line, counted separately for the X and Y chromosomes?

**Purpose.** Counts the blocks on the genome globe, and the 1,000-CpG regions beneath them, whose steady-state maintenance error or level departs past the family-wise significance line, with X and Y counted separately.

**Equation.** `blocks (and 1,000-CpG regions) whose steady-state maintenance error or level departs beyond the family-wise line; X/Y separately`

**What it does.** This is the globe's blocks-changed count: how many methylation blocks, and the 1,000-CpG regions beneath them, have moved past the family-wise significance line in steady-state maintenance error or in level, read out separately on X and Y because those chromosomes carry their own dosage and domain behavior. It is the globe-side analog of differentially methylated region/block calling (DMR/DMB calling), reporting how many addressable blocks were flagged as departed rather than how far any single block moved.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`).

**How it works.** Counts the Law Sphere pixels whose departure from the law is called, by direction and by chromosome group. For each pixel read, stage_globe_v3.departures gives a right tail probability (more departing calls than the law's expected point, the Locator's null) and a left one (fewer). stage_globe_v3.read calls pixels by Benjamini-Hochberg at 5 % separately for each direction and each side (held pixels, unmethylated pixels), marks those whose ln reading also lies beyond the operating half-width (OPERATING_HALFWIDTH of the counting error and the person width, k = 2), and counts them on the autosomes, chrX and chrY. Output: globe.blocks (pixels read), blocks_changed, blocks_changed_on_XY, blocks_changed_by (right and left: called, beyond operating limit, p cut, by chromosome). The pixel map can be written to a file. Resolution: pixel (an island or 50 CpGs).

**Why it is built this way.** Counting calls in both directions reads the whole gauge: right is more writing toward the full surface, left is less writing toward the floor. False discoveries are controlled per direction and side because held and unmethylated pixels have different nulls (person width in ln of the unmethylated share, or in ln D). X and Y are counted apart because their dosage differs between sexes, so a sex chromosome count is never mixed into the autosomal one. The right calls reproduce the Locator's own calls on the same input, so the Globe and the Locator never disagree on where.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): a sample drawn on the law gives at most 2 calls; planted right and left departures are found at 80% or more with false calls within 5% plus two standard errors; at least 80% of planted chrX pixels are counted on chrX; the right calls equal the Locator's; the map file matches the count. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the stage function on it, and judges the result against its own counting uncertainty at k = 2, the threshold used. It is listed in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** FDR and K_COVER are in stage_globe_v3.py; the null and its widths are in stage_where.py and the law module (SD_PERSON_LN_HELD, SD_PERSON_LND_BARE). The pixel layout is in stage_law_sphere.unit_map. Rerun W_GLOBE and W_LOCATOR. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Differentially methylated blocks are called in the field between groups. New: one sample's pixels called against the law's expected point, in both gauge directions, with an operating-range flag and X and Y kept apart. The field compares, so its answer moves with the controls it chooses; here the reference is fixed by the law, so one sample gets a distance with its uncertainty and no control group is needed. The direction of each call is read on the gauge: right of the reference point is more writing, left is less writing.

**In power-system terms.** *alarm: losses above expected plus meter tolerance; one-line diagram with alarms by substation; The count of sections out of their expected state on the one-line.; A rating borrowed from a sister unit when a unit has no history of its own.* (no counterpart; analogy). The Sequencing Globe as a whole is the one-line diagram with alarms by substation: where the problem is. A grid counterpart for the region size itself: open: not in the records yet. A region flagged. Where the problem is. Like counting how many sections of the system sit off their expected state against a limit: a few is normal; here the limit comes from a catalog. Like using a sister unit's normal operating range for a unit with no history yet, and writing down that it was borrowed.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Beware.** X and Y must be read separately because of dosage and X inactivation, which differ between female and male samples; thin coverage leaves blocks unable to clear the line.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g07"></a>
### Differentially methylated places (DMRs), FDR-controlled with loss/gain direction

**Basis:** DERIVED

**Read against.** DERIVED: places' departures from the law's level in the sample's shares; BH 5 %

**Question.** At each genomic place, does the observed methylation count depart from the expectation set by the sample's sequencing depth and cell-type mixture, and after controlling the false discovery rate across all places tested, is that departure a loss or a gain?

**Purpose.** Locates the places whose methylation counts depart from what the sample's depth and cell mixture give, with false discovery rate control and a loss or gain direction, the address-finding step before any place is scored on the law.

**Equation.** `per place: counts against the reference expectation at the sample's depth and mix; Benjamini-Hochberg q; direction loss/gain`  
*Symbols:* place = CpG site or region tested; counts = observed methylated/unmethylated read counts at that place; depth = sequencing depth at that place in the sample; mix = the sample's cell-type mixture; reference_expectation = predicted count at that place given depth and mix; q = Benjamini-Hochberg false-discovery-rate-adjusted p-value; direction = loss (hypomethylation) or gain (hypermethylation) relative to the reference expectation

**What it does.** This step locates which CpG places have methylation counts that depart from what the sample's sequencing depth and cell-type mixture predict, testing each place and then controlling the false discovery rate (Benjamini-Hochberg q) across all places tested at once. Each called place also carries a direction, loss or gain, relative to its reference expectation. It is an address-finding step for the atlas (Globe side): it finds and flags the differentially methylated places in bisulfite sequencing data, upstream of and separate from scoring any one CpG's performance against IAM's Law.

**IAM's Law used.** none: this is per-place count testing against a depth-and-mixture reference expectation, resolved by Benjamini-Hochberg false discovery rate control (credit: Benjamini & Hochberg, 1995), not a reading of IAM's Law; it is the locator/address function (identify by address, score by performance), so no law piece is called here.

**How it works.** The Locator's place reading (stage_where.read). On each Law Sphere pixel read (at least 20 calls, finite expected point, not a depth pile-up), the side is set by the law's expected level e in the sample's own cell shares: e above the coin flip (with a defined steady-state maintenance error) is a held pixel, read on the loss side (x = unmethylated calls, expected share 1 - e); e below is an unmethylated pixel, read on the gain side (x = methylated calls, expected share e). Both are departures toward the full surface. Each pixel's upper-tail p comes from counting with the sample's own overdispersion (beta-binomial), mixed over the person width by 9-node Gauss-Hermite quadrature, exact where the normal screen exceeds 0.5. Places are called by Benjamini-Hochberg at 5 % per side; each carries observed, expected, times expected, ln reading, operating half-width (k = 2), exceedance, z, p and q. The top 300 per side stay in the bundle; the full list goes to a file. A variant guard marks places where one or two CpGs carry the change.

**Why it is built this way.** Reading against the law's expected point in the sample's own shares removes the need for controls. Two sides are needed because more writing shows differently at the two kinds of CpG: lost marks at held CpGs and stray marks at unmethylated ones. The person width (SD_PERSON_LN_HELD, SD_PERSON_LND_BARE, measured once) keeps ordinary person variation from being called; the sample's own phi keeps copy noise out. The variant guard exists because a genetic variant at a CpG reads, through bisulfite, as a lost mark on every molecule carrying it.

**How it was tested.** W_LOCATOR (wire_checks.py): unplanted copies must carry a false place in at most 5 % plus two standard errors of side-copies, with the null not too narrow in its body; in the planted copy, held and unmethylated pixels raised past the stage's own detection limit (to 1 + 1.5 x (limit - 1) times the expected share) must be named at 80 % or more, with false places within 5 % plus two standard errors. W_GLOBE checks that the Globe's right calls equal the Locator's on the same input.

**How to change or replicate it.** FDR, GH_NODES, SCREEN_Z, TOP_IN_BUNDLE and the variant thresholds are in stage_where.py; widths are in the law module; the expected point is in stage_law_sphere.expect_v3. Run W_LOCATOR and W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the keys named in the row carry the new values.

**What is new against the field.** The field calls differentially methylated regions between groups or a single sample against a cohort. New: one sample against the law's point for its own cell mix, with no cohort, every place carrying its operating range and its detection limit. Every place carries its operating range, so an exceedance is a stated distance, and the variant guard keeps genetic variants out of the list.

**In power-system terms.** *alarm list with the nuisance-alarm rate controlled* (same job). Alarm management keeps the share of false alarms in the list low, so each alarm is worth acting on. Places whose counts depart from the sample's expected state are listed with false-discovery control and a loss or gain direction, the address step before scoring.

**Other inputs.** sequencing depth per place and per sample (from the sequencing run); cell-type mixture estimate (from deconvolution, upstream of this step); reference expectation per place (an atlas/laboratory calibration, not a law output); Benjamini-Hochberg FDR threshold (alpha) set by the analysis.

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**Credit.** Benjamini, Y. & Hochberg, Y. (1995), Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing, Journal of the Royal Statistical Society Series B

**Beware.** The expectation depends on the deconvolved mixture, so a cell type missing from the atlas produces false calls; low depth limits which places can be called.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g08"></a>
### Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)

**Basis:** ESTABLISHED

**Read against.** NONE: genome annotation

**Question.** For a given CpG site, which gene is it nearest to, is it in a promoter or gene body, and what kind of CpG-density neighborhood (island, shore, shelf, open sea) does it sit in?

**Purpose.** Labels each CpG with its nearest gene, promoter or gene-body position and CpG-density context (island, shore, shelf, open sea), the address layer that sits beside the performance score.

**Equation.** `nearest gene, promoter (TSS +/- 2 kb) / body / intergenic; island / shore / shelf / open sea`  
*Symbols:* pos(CpG) = genomic coordinate of the site; TSS(g) = transcription start site of gene g; 2kb = promoter window used; island/shore/shelf/open sea = standard CpG-density annotation bands relative to a CpG island

**What it does.** This is the address label for a CpG site: which gene it sits near, whether it falls in a promoter or gene body, and what CpG-density neighborhood it occupies. Reviewers use this to read methylation biology correctly — promoter CpG islands behave differently from gene-body CpGs or open-sea CpGs under maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, and TET demethylation, and PMDs are defined relative to this same domain context. It is the locator layer that sits beside, not inside, the performance score — identify by the address, score by the performance.

**IAM's Law used.** none: this is address/location annotation (nearest gene, promoter versus body, CpG island/shore/shelf/open sea), a fact of the genome and its annotation, not a performance read off IAM's Law

**How it works.** Names every place the Locator calls (stage_where.name). It reads, only for the called pixels, the positions reference v2 (Runtime Matrices/Where/where_units_v2.parquet): chromosome, hg19 start and end, kind (island or block), CpG count, array probes, the CpG island, the nearest RefSeq gene with its relation (promoter, gene body or intergenic) and signed distance from its transcription start, the promoter and body gene lists, and the CpG context. The builder (build_where_genes_v2.py) defines a promoter as a transcription start within 2 kb of the place (a 4 kb window), a gene body as the transcript span outside the gene's promoter windows, and the CpG context as island, shore (within 2 kb of an island), shelf (2-4 kb) or open sea, from public UCSC hg19 tables (refGene, knownGene with kgXref, cpgIslandExt). Resolution: place (pixel).

**Why it is built this way.** Identify by the address, score by the performance: the name is an address that lets a reader find the place and compare it with other studies; it is not part of the reading and not a claim that the place regulates that gene. The promoter and context definitions are those of Koldobskiy et al. 2021, so gene lists compare with theirs directly. Reading only the called rows keeps the step light.

**How it was tested.** The positions reference was checked when built: every array probe's recorded CpG index must land on the same chromosome and position as its key row (build_where_ref.py stops otherwise). No planted check in the chain yet covers the naming step itself.

**How to change or replicate it.** Gene tables and window widths (PROM, SHORE, SHELF) are in build_where_genes_v2.py; rebuilding produces a new where_units file, named in stage_where.POSITIONS; the columns read are NAME_COLS in stage_where.py. Re-run the builder, then W_LOCATOR. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** The field annotates places in the same way (genome annotation packages, island/shore/shelf conventions); this row adds nothing new in method and claims nothing new. It is the address book of the Locator's law-based calls. The relation and context definitions follow Koldobskiy et al. 2021 so that gene lists from the law's calls can be set directly beside theirs. Both gene tables (RefSeq and UCSC known genes) are kept in the reference so a reader can match either convention.

**In power-system terms.** *asset register (each point mapped to its substation and feeder)* (same job). Each point is tied to its station, feeder and equipment class. Each CpG is labeled with its nearest gene, promoter or body position, and its island, shore, shelf or open sea context.

**Other inputs.** gene models and transcription start site coordinates from a genome annotation set; CpG island coordinates from a standard genomic track; the fixed 2 kb promoter window and the shore/shelf flanking widths used to band island/shore/shelf/open sea

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**What it produces.** [Every flagged place, side by side](HB_6_everything_iamcell_reports.md#res-where-compare-places).

**Beware.** Labels depend on the genome build and annotation set used, which must match the sample's alignment.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g09"></a>
### Array-blind regions

**Basis:** ESTABLISHED

**Read against.** NONE: reason: plain measurement location defined by absence of array probe coverage, no law/calibration reference given.

**Question.** Which CpG positions in the genome carry no 450K or EPIC array probe at all, so methylation there can only be read by sequencing?

**Purpose.** Flags CpGs with no 450K or EPIC probe, many in PMDs and repeats, so that absence of an array call there is not read as absence of change.

**Equation.** `places with no 450K/EPIC probe`  
*Symbols:* position = a genomic CpG locus; 450K = Illumina Infinium HumanMethylation450 array probe design; EPIC = Illumina Infinium MethylationEPIC array probe design; array_blind = binary coverage flag, 1 means no probe reaches that locus

**What it does.** This flags the CpG positions - many of them inside partially methylated domains, repeats, and other array-poor stretches of the genome - that sit outside the fixed probe sets of the 450K and EPIC arrays, so loss or gain of methylation there is simply invisible unless the sample is read by bisulfite sequencing. Without this flag, array-based studies would silently drop these places from both the loss and the gain calls and a reader could mistake absence of signal for absence of change.

**IAM's Law used.** none: this is a platform-coverage/annotation fact (which loci the array manifests touch), not a physical hold or push the law describes

**How it works.** Marks each called place that no methylation array probe reads. The positions reference (built by build_where_ref.py) counts, for every Law Sphere pixel, how many array probes of the chain's probe key fall in it (the column array_probes); the builder checks every one of the key's 813,951 probes against its CpG index. When the Locator names its called places (stage_where.name), each place gets array_visible = (array_probes > 0), and each side counts its array-blind places (where.loss.array_blind_called, where.gain.array_blind_called). Resolution: place.

**Why it is built this way.** Sequencing reads every CpG; arrays read a fixed probe set. A place the law calls changed but no array probes cannot be seen on an array however deep the study, so the count tells the reader how much of the sample's departure an array study would miss, and lets an array and a sequencing reading of the same person be compared honestly. It is an address property, not a score.

**How it was tested.** The probe-to-CpG mapping was checked when the reference was built (all probes must land on their key position, or processing stops). No planted check yet covers array-blind regions and counts them. This means no automated check currently guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here, until a planted check with a known answer is written for it.

**How to change or replicate it.** The probe key and its build are in build_where_ref.py (rebuild where_units_v1, then build_where_genes_v2.py for v2); the count is read in stage_where.name. Re-run the builders and W_LOCATOR. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Sequencing studies routinely report that many changes lie outside array coverage. New: each place called against the law in one sample carries its array visibility, so the share of law-called change invisible to arrays is a per-sample number. Because every called place is named with its array probe count, a researcher can state, for each sample, how much of what the law finds an array study of the same person would have missed; this is an address count, not a reading.

**In power-system terms.** *unmonitored sections (no telemetry, so no alarm does not mean normal)* (same job). Sections without telemetry are marked unobservable, so a missing alarm there is not read as normal operation. CpGs without an array probe are flagged, so no array call there is not read as no change.

**Other inputs.** Illumina 450K and EPIC probe manifest annotations; genome build coordinates; stage_where.py decoder (8 entries); chain keys where.loss.array_blind_called and where.gain.array_blind_called

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**What it produces.** [CpGs this array can report](HB_6_everything_iamcell_reports.md#res-array-visibility-n-cpgs); [Places gaining marks](HB_6_everything_iamcell_reports.md#res-where-gain); [Places losing marks](HB_6_everything_iamcell_reports.md#res-where-loss).

**Credit.** Illumina Infinium HumanMethylation450 (450K) and Infinium MethylationEPIC array platforms, per the manifest annotations named in the input

**Beware.** On array data these places are invisible; only bisulfite sequencing reads them.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g10"></a>
### Per-CpG detection limit at sequencing depth

**Basis:** DERIVED

**Read against.** DERIVED: the smallest change detectable at this depth around the law's level

**Question.** At a given per-site sequencing coverage, how many methylated (or unmethylated) read counts at a CpG are needed before a loss or gain of methylation can be called with confidence, and how many such calls are expected to occur by chance across the windows surveyed?

**Purpose.** Sets, for each CpG or window, the depth-dependent count needed before a loss or gain of methylation can be told apart from read-count noise, and how many chance calls to expect across the windows surveyed.

**Equation.** `count needed for a call at this depth, and times expected`  
*Symbols:* depth = reads covering the CpG from bisulfite sequencing; count_needed = minimum methylated (or unmethylated) read count out of depth that registers as a loss/gain call; p_window = background methylation fraction assumed for a given window; times_expected = number of windows/positions expected to cross count_needed by chance alone at that depth

**What it does.** This sets the coverage-dependent floor below which a loss or gain of DNA methylation at a CpG or window cannot be told apart from ordinary bisulfite sequencing read-count noise. It is used on both the loss and gain routes to decide, window by window, whether an apparent change at that depth is a real call or just an expected statistical fluctuation, which matters directly for how reliably partially methylated domains and other window-level calls can be trusted.

**IAM's Law used.** none: statistical read-count/coverage calculation, explicitly tagged in source as 'not the law: statistics' - no law_pieces, no law module reading

**How it works.** States, for each reader, the smallest change it can call at the sample's own depth. For the Locator (stage_where.detection_limit), at the median calls and median expected share of the pixels tested on a side, it finds the smallest departing count whose p under the Locator's null (counting with the sample's phi, mixed over the person width) passes that sample's Benjamini-Hochberg cut, and reports the count and its ratio to the expected count (times expected). The region-family reader does the same at the median group (stage_where_groups.read). The window reader (stage_where_shape.read_window) reports the times-expected needed at the median expected count of its windows, with a negative binomial null. Resolution: the median pixel, group or window of the sample; one number per side or kind.

**Why it is built this way.** A reading without a detection limit cannot say whether 'nothing called' means 'nothing changed' or 'not deep enough to see'. Computing the limit from the sample's own depth, overdispersion and cut, with the same null the calls use, makes it the honest companion of every call list: it falls with depth and rises with copy noise. Expressing it as times expected puts it on the gauge's ratio scale.

**How it was tested.** W_LOCATOR (wire_checks.py) takes the stage's own detection limit from an unplanted copy, plants departures at 1 + 1.5 x (limit - 1) times the expected share, and requires them named at 80% or more, which tests that the stated limit is not optimistic. No planted check yet covers the window or region-group limits. This means no automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer exists for it. The law's constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** detection_limit in stage_where.py (and read_window in stage_where_shape.py) take the null and the cut; the widths are law module inputs; phi comes from stage_deconv_tools.measure_phi. Checks W_LOCATOR and W_WINDOW are rerun. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Power and minimum detectable difference are computed in the field for group designs (for example DMR power calculators). New: every single-sample reading prints its own detection limit against the law, at its own depth and overdispersion, beside its calls. A single-sample detection limit is what turns a list of calls into a measurement: it says how small a change the sample could have shown, at its own depth, against the law.

**In power-system terms.** *relay minimum pickup (smallest change the setting can detect)* (same job). Each relay has a minimum pickup below which it cannot tell a fault from load noise. Each CpG or window has the count needed before a loss or gain can be told apart from counting noise at this depth, with the number of chance calls expected.

**Other inputs.** platform = sequencing; route = both (loss and gain); chain_key = where.loss.detection_limit, where.gain.detection_limit, where_shape.windows; decoder = stage_where.py (8 entries); units = count

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**What it produces.** [Places gaining marks](HB_6_everything_iamcell_reports.md#res-where-gain); [Places losing marks](HB_6_everything_iamcell_reports.md#res-where-loss); [Shape of losses on single molecules](HB_6_everything_iamcell_reports.md#res-where-shape); [By window size](HB_6_everything_iamcell_reports.md#res-where-shape-windows).

**Beware.** At low depth few places can be called at all, and bisulfite non-conversion raises the background against which gains are called.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g12"></a>
### Region families (copy timing, clock, islands, domains runs)

**Basis:** DERIVED

**Read against.** DERIVED: region families' departures from the law's level, counted by family

**Question.** How many genomic places fall into each region family — copy-timing domains, clock CpGs, CpG islands, domain runs — within each cell family's layout?

**Purpose.** Sorts places into region families (replication-timing domains, clock CpGs, CpG islands, PMD runs) within each cell family's layout, so the law reading applies the right layout to each place.

**Equation.** `places per region family (copy timing, clock, islands, domain runs), per cell family`  
*Symbols:* r = region family (copy-timing domain, clock-like CpG set, CpG island, domain run such as a PMD); c = cell family from the atlas; N(r,c) = number of places counted in that family for that cell family

**What it does.** This is the addressing step of the Globe: before any CpG is scored against the reference, it has to be located and sorted into its region family (its replication-timing domain, whether it sits in a clock panel, a CpG island, or a run inside a partially methylated domain) and tied to the cell family it comes from. Cell families differ only in their loose share and domain looseness, so sorting places into region family by cell family is what lets the downstream law reading apply the right layout-specific reference rather than mixing domains together.

**IAM's Law used.** none: this is a statistical tally of genomic addresses (region family x cell family) on the Globe/atlas side, not a reading of reference level, hold cost, or stray rate from the law module; identification by address happens here, scoring against the law happens afterward on a separate row

**How it works.** The Locator's reading by region family (stage_where_groups.read_all). Each region set groups Law Sphere pixels (Runtime Matrices/Where/where_sets_v3.npz, built by build_where_groups.py from frozen files): copy-timing domains, runs of consecutive pixels in one replication-timing third on one chromosome, late and early, for the default thirds and for blood, endothelial and epithelial families (loss side); clock sites, one group per epiTOC2 CpG with the pixels holding it and 25 CpGs either side (gain side); CpG islands, one group per island pixel (gain side); and the islands meter's islands in runs of 100 (gain side). Per group: observed departing calls summed over its tested pixels, expected = sum of calls times the law's share, a null of counting with the sample's phi mixed over the person width as one shift for the whole group, Benjamini-Hochberg 5 % per set and side, ln reading, operating half-width, detection limit at the median group. The top 200 groups per set are kept.

**Why it is built this way.** A change too weak at one pixel can be clear across a region. A person's own shift moves every pixel of a group together, so it is modeled as one shift per group, not independent per pixel; otherwise group calls would be too many. The families follow known biology: late-copied domains lose marks with division, clock sites gain stray marks with division, islands are where stray writing is most visible. Copy timing is family-specific because domains differ by cell family.

**How it was tested.** No planted check yet covers stage_where_groups. It shares its null, reading and detection limit with the locator (stage_where), which W_LOCATOR tests, and the clock-site keys are checked by W_CLOCK_V3 (wire_checks_decisions.py). This means no automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** Region sets: build_where_groups.py and the frozen timing, clock and island files, producing where_sets_v3.npz (SETS_FILE); families: FAMILIES in stage_where_groups.py; widths are defined in the chain. Changes require rerunning the builder, W_CLOCK_V3, W_LOCATOR and a new group check. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py, not in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Region-set analyses are common in the field (late-replicating domain loss, mitotic-clock sites, island gain), read against controls or as averages. New: each region group of one sample read against the law's expected point with the person's shift as one group shift, false discovery control and a detection limit. The modeling of the person's shift as one shift per group is what allows a region to be called from a single sample without an empirical null from reference libraries.

**In power-system terms.** *assets grouped by class, each class on its own ratings* (same job). Feeders, lines and transformers are grouped by class so each is judged on its own class's ratings. Places are sorted into region families (copy timing, clock CpGs, islands, domain runs) within each cell family's layout, so the law reading applies the right layout.

**Other inputs.** cell family assignment from the atlas; region family calls (copy-timing domains, clock CpG panel, CpG island annotation, domain run/PMD calls) from genome annotation and the sequencing platform's calling, read through stage_where.py's 8 entries under chain_key where_regions.families

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**What it produces.** [Departures by region family](HB_6_everything_iamcell_reports.md#res-where-regions); [Region families](HB_6_everything_iamcell_reports.md#res-where-regions-families).

**Beware.** Region-family calls depend on external annotation tracks and on PMD calling, which needs depth; a cell family missing from the atlas cannot be sorted.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g13"></a>
### Windows of changed co-methylation and run lengths (2 kb and 10 kb)

**Basis:** DERIVED

**Read against.** DERIVED: windows against independence at each CpG's own steady-state maintenance error (law); BH 5 % over windows

**Question.** Which 2 kb and 10 kb genomic windows show co-methylation coupling or run lengths of consecutive methylation calls that fall outside the bulk distribution, flagging epivariation?

**Purpose.** Calls 2 kb and 10 kb windows whose co-methylation coupling or run lengths fall outside the bulk of windows, flagging local epivariation at a fine and a domain scale.

**Equation.** `2 kb and 10 kb windows with outlying coupling or run lengths`

**What it does.** This step calls epivariation windows: local blocks where co-methylation coupling between CpGs or the run length of consecutive methylation states departs from what the bulk of windows show. Running it at both 2 kb and 10 kb gives a fine local scale and a broader domain scale, letting mixed patches or boundary effects near partially methylated domains show up at the scale where they actually occur.

**IAM's Law used.** none: this is a window-based statistical outlier call over coupling and run-length distributions, not a quantity read off IAM's Law (no M, EPS_LAW, E_HOLD, or Q_CELL term is used here)

**How it works.** The Locator by window along single molecules (stage_where_shape.read_all; runs only with the sample's molecule file). One pass counts held molecules (enough calls, mostly methylated) per Law Sphere pixel of their first CpG and keeps every held molecule with at least two losses. For each called CpG, the per-call loss q comes from the atlas v3 in the sample's own shares (q = EPS_LAB(eps)). Given a molecule's own loss count k, the losses fall independently with probability proportional to the product of the odds of the lost sites and the held flanking sites; the expected adjacent loss pairs and maximal runs of 2, 3 and 4 or more are exact elementary symmetric sums. Pixels are grouped into windows of 2,000 and 10,000 consecutive pixels along one chromosome. Per window and kind: observed over expected, a negative binomial null with the sample's phi mixed over SD_PERSON_LN_HELD, Benjamini-Hochberg 5 %, ln reading, half-width, exceedance, detection limit; plus a whole-sample reading per kind.

**Why it is built this way.** The law holds each methylated CpG by its own paid restore at its own steady-state maintenance error; nothing in the derivation couples neighbors, so the law's expectation is independence at each site's own error. Losses that cluster on the same molecule beyond that are a different signature from scattered loss. Conditioning on each molecule's own loss count removes the counter's selection, and exact sums avoid a random-placement approximation where steady-state maintenance errors vary along the molecule.

**How it was tested.** W_WINDOW (wire_checks.py): the stage's per-site q equals the law's value solved independently, matching to 1e-6. Unplanted copies read each kind within two standard errors of 1. Windows with planted clustering (a loss after a loss at 1.5 times q) are flagged as coupled at 80% or more, with false windows within 5% plus two standard errors. Each planted check builds a synthetic input with a known answer, runs the stage function on it, and compares the result with the answer using its own counting uncertainty, with a threshold of k = 2. wire_checks.py exits 0 only when every planted check passes.

**How to change or replicate it.** WINDOWS, KINDS, and TOP are in stage_where_shape.py; the window layout is in unit_windows; the per-site loss is in site_q_v3 (atlas v3). To rerun W_WINDOW: every law number and law function the stage uses is read by name from stage_law_constants.py, which is computed from the law's measured inputs. The derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py, and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with run_sample.py, and the bundle keys named in the row carry the new values. No planted check yet covers the law's expected point and person-to-person width for co-methylation coupling and run lengths by 2 kb / 10 kb window.

**What is new against the field.** Read-level co-methylation measures exist in the field. New: clustering of losses on single molecules read against the law's independence at each CpG's own steady-state maintenance error, per window, with false discovery control and a detection limit. The law supplies the expectation (independence at each site's own steady-state maintenance error), so clustering on molecules has a zero without a reference set of molecules.

**In power-system terms.** *corridors with excess common-mode or cascading trips* (same job). Corridors where elements trip together, or in runs, more than their separate rates predict are flagged. Windows of 2 kb and 10 kb whose coupling or run lengths sit outside the bulk of windows are flagged at a fine and a domain scale.

**Other inputs.** bisulfite-sequencing CpG calls; 2 kb and 10 kb window tiling of the genome; outlier threshold for the coupling/run-length distributions (a calibration of the calling pipeline, not a law output)

**In the chain.** [stage_where_shape.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where_shape.py)

**What it produces.** [Shape of losses on single molecules](HB_6_everything_iamcell_reports.md#res-where-shape); [By window size](HB_6_everything_iamcell_reports.md#res-where-shape-windows).

**Beware.** Needs reads with several CpGs, so short cfDNA fragments and low depth thin the windows; partially converted reads create artificial runs.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g14"></a>
### Changed places vs reference chance-call allowance

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Chance-call allowance is a per-cell-type sequencing/assay error calibration, not IAM's Law.

**Question.** At a CpG site, does the count of switched methylation calls (methylated-to-unmethylated or the reverse, relative to the reference) exceed the chance-call allowance set for that cell type, so the switch can be trusted as a real change rather than noise?

**Purpose.** Keeps only CpGs whose switched-call count clears the cell type's chance-call allowance, so a switch in methylation state is counted only when it stands above the assay's background.

**Equation.** `'changed places found' only above the type's reference chance-call allowance`

**What it does.** This is a filtering step for calling genuine switched CpG sites — places where maintenance methylation by DNMT1 was lost, or de novo methylation by DNMT3A/B or TET demethylation produced a real state change — out of the noisy background of bisulfite sequencing. Only sites whose switched-call count clears the cell type's reference chance-call allowance are kept as real findings, so the allowance acts as the noise floor below which a switch cannot be told apart from conversion or sequencing error. This protects downstream work (entropy, epipolymorphism, deconvolution) from being populated by artifacts of the assay rather than true changes in methylation state.

**IAM's Law used.** none: this is a chance-call allowance set from sequencing/conversion error behavior, not a reading of M, G_OVER_F, EPS_LAW or any other law-module quantity; the row's own law_link marks it 'not the law: measured allowance'

**How it works.** Labels every 'where' reader's result from its own false discovery control (stage_where_judge.judge). It reads the called count already in the bundle from the Locator's places (both sides summed), each region family and region set, and each window size and kind of the window reader, and writes for each: the reader, the count called, its false discovery rate q, the number of false places expected at most (q times called), the number beyond the operating limit, and the label 'changed places found' when at least one place is called, otherwise 'no place departs from the law beyond the null'. The places themselves are unchanged and listed either way. Output: where_judged, with the list of readers that found changes.

**Why it is built this way.** Every reader already calls against the law with Benjamini-Hochberg control, so the called count carries its own bound: among the places called, at most q times called are expected to be false. A separate allowance would add a second, measured threshold on top of the law's null; the bound from the reader's own control is sufficient and needs no file of reference libraries. Printing the expected false count beside each call keeps the reader honest about small call lists.

**How it was tested.** No planted check yet covers this step as a direct check of the labeling step. The false discovery control it relies on is tested in W_LOCATOR and W_WINDOW (false places within 5% plus two standard errors on unplanted copies). No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** The labeling rule is judge in stage_where_judge.py; the rate q is each reader's FDR constant (stage_where.py, stage_where_groups via stage_where, stage_where_shape.py). Re-run W_LOCATOR and W_WINDOW after changing q. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Reporting the expected number of false discoveries among calls is standard under Benjamini-Hochberg control. Nothing new is claimed for the method; what differs is that every reader it labels calls against the law, so 'changed' means changed from the law's point, not from controls. Earlier versions used an allowance file measured on reference libraries; the reader's own false discovery bound replaced it, so the label needs no reference libraries.

**In power-system terms.** *alarm deadband (an alarm only when a change clears the noise allowance)* (same job (link weak: for review)). A point alarms only when its change clears a deadband set by its normal noise. A place counts as changed only when its switched calls clear the cell type's chance-call allowance.

**Other inputs.** switched CpG call counts from bisulfite sequencing reads (platform output, route: both); per-cell-type reference chance-call allowance (calibration value, source not given in this row); chain_key where_judged; decoder stage_where.py (8 entries)

**Why it is measured, not derived.** the chance-call allowance is a calibration of the sequencing platform/assay's error and non-conversion behavior, set per cell type (role); it is a property of the laboratory's instrument and protocol, not a quantity IAM's Law produces from M or G_over_F

**In the chain.** [stage_where.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_where.py)

**What it produces.** [Places judged per reader](HB_6_everything_iamcell_reports.md#res-where-judged); [Places judged per cell](HB_6_everything_iamcell_reports.md#res-where-judged-cell); [Places judged changed](HB_6_everything_iamcell_reports.md#res-where-judged-changed).

**Beware.** Low depth leaves many sites unable to clear the allowance.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g15"></a>
### Morphology of methylation-departure regions (Minkowski functionals)

**Basis:** DERIVED

**Read against.** DERIVED: shapes of regions departing from the law

**Question.** Beyond how much of the genome departs from its reference methylation level, what shape do the departure regions take — how much area do they cover, how long is their boundary, and how many separate patches are there?

**Purpose.** Describes the shape of departure regions (area, boundary length, number of patches), separating domain-level departures such as PMD-like excursions from scattered CpG-level departures with the same area.

**Equation.** `Minkowski functionals (area, boundary length, Euler characteristic) of the region where |z| > threshold`  
*Symbols:* z = per-CpG or per-domain deviation of observed methylation from the reference level; threshold = cutoff applied to |z| to define an excursion set; Area = fraction of the mapped region inside the excursion set; Boundary length = total perimeter separating excursion from non-excursion sequence; Euler characteristic = connectivity count (patches minus holes) of the excursion set, i.e. the 'number of regions'

**What it does.** This treats the methylation-departure map the way a partially methylated domain (PMD) boundary map is read: not just how much of the genome has moved from its reference level, but whether that departure forms a few large contiguous domains, many scattered small patches, or something with holes — a topology on top of the usual methylation entropy or epipolymorphism counts. That shape distinguishes genuine domain-level departure (e.g. PMD-like excursions) from scattered CpG-level noise with the same total area, which single summary statistics (mean deviation, fraction exceeding threshold) cannot tell apart.

**IAM's Law used.** none: a statistical morphology method borrowed from cosmology (characterizing CMB temperature-fluctuation excursion-set shape) and repurposed here to describe the geometry of methylation-departure excursion sets; it is not a law computation and calls no law_module function

**How it works.** Describes the shape of the departing regions on the Globe map (stage_globe_v3.morphology). The pixel departures z (counting standard units, positive = more writing) are painted on the HEALPix map in genome order (NSIDE 128) and converted to ring order. At five thresholds on the law's scale (-2, -1, 0, 1, 2; 0 = the law's point), minkowski computes V0, the share of read sky pixels above the threshold; V1, the share of neighboring pixel pairs that cross it; and V2, the number of connected patches above minus patches below (HEALPix 8-neighbor connectivity). V0 is printed beside its Gaussian value; V1 and V2 beside their mean and spread over 20 shuffles of the read sky pixels, flagged when outside by more than k = 2 of the spread. Output: globe.morphology.rows. Resolution: sky pixel of the genome-order map.

**Why it is built this way.** The same area of departure can be many scattered small spots or a few large connected blocks; the three functionals (area, boundary, connectivity) separate the two, which a count or a mean cannot. Thresholds sit on the law's scale with no re-centering, so the reading starts from the law's point. Shuffling the sample's own sky values keeps their distribution and destroys only the arrangement, so a functional outside the shuffle range is arrangement, not amplitude.

**How it was tested.** No automated check yet covers this step. W_GLOBE runs the morphology on its on-law and planted samples but does not test its values. A check would require V1 and V2 inside the shuffle range on the law and outside it for a planted connected block. A change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written. Constants used by the law are defined in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** MINK_NU and N_NULL_MINK are in stage_globe_v3.py; the layout is in genome_rank and paint. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Minkowski functionals are standard for excursion sets of cosmological maps (Mecke, Buchert and Wagner 1994; Schmalzing and Gorski 1998) and in imaging texture analysis. No prior use in DNA methylation analysis has been identified. New here: the morphology of one sample's departures from the law on a genome-order equal-area map, assessed against its own null from 20 shuffles. The thresholds sit on the law's scale, so a region "above 1" means more writing than the law's point by one standard unit, not more than the sample's mean.

**In power-system terms.** *none* (none). No grid counterpart: outage maps are drawn, but the grid does not measure the area, boundary length and patch count of a region of departure.

**Other inputs.** the methylation-departure (z) map itself, produced upstream by another instrument in the chain; the excursion threshold, a lab-chosen cutoff; genome/domain coordinate annotation needed to compute boundary length and connectivity

**What it produces.** [Shape of departing regions](HB_6_everything_iamcell_reports.md#res-globe-morphology).

**Credit.** Minkowski functionals for excursion-set morphology, developed for CMB map analysis (Mecke, Buchert & Wagner 1994; Schmalzing & Gorski 1998), used in WMAP/Planck non-Gaussianity studies

**Beware.** The result depends on the excursion threshold and on masked low-coverage regions breaking patches apart.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-g16"></a>
### Large-scale tilt of the departure map (monopole, dipole)

**Basis:** DERIVED

**Read against.** DERIVED: tilt of the map of departures from the law

**Question.** Across the genome mapped onto the globe, what is the overall mean departure from the reference level (the monopole) and is there a large-scale directional tilt in that departure (the dipole), with chrX showing the sex difference?

**Purpose.** Removes the genome-wide mean departure (monopole) and the largest-scale tilt (dipole) of the departure map before finer structure is read, with chrX carrying the sex difference.

**Equation.** `a_00 (monopole) and a_1m (dipole) of the departure map`

**What it does.** This decomposes the departure map built on the reference globe into its coarsest spatial components: the monopole is just the mean departure over all mapped CpG domains, and the dipole is the single largest-scale gradient in that departure across the genome-globe. In practice the dipole axis tends to line up with chrX, reflecting the sex difference in X-chromosome methylation (one active, one largely silenced copy in females versus the single male copy), so this term is a diagnostic for sex-driven large-scale structure in the departure field rather than a locus-specific signal.

**IAM's Law used.** none: statistics (spherical harmonic decomposition of the departure map, as used for monopole/dipole analysis of cosmic microwave background maps). The departure values entered into Delta(theta,phi) are produced upstream by the law (EPS_DOMAIN, LND_DOMAIN, STRAY_DOMAIN per domain), but the monopole/dipole fit itself is a map-summary statistic, not a law computation.

**How it works.** Measures the overall offset and the largest-scale tilt of the Globe map (stage_globe_v3.tilt). Over the read sky pixels of the genome-order HEALPix map (pixel departures in counting standard units, positive = more writing), it fits by least squares the constant and the three direction cosines (x, y, z of each pixel's center): the constant is the monopole, the length of the three-vector the dipole amplitude, its direction the dipole direction in degrees. Nulls: the monopole against 50 random sign flips of the sky values (beyond k = 2 of their spread), the dipole amplitude against 20 shuffles of the sky values (beyond their maximum). The law's value is 0 for both. Output: globe.tilt. Resolution: whole map.

**Why it is built this way.** A shift of the whole sample (more writing everywhere, or a laboratory offset) shows as a monopole; a gradient along the genome order shows as a dipole. Reading both beside the finer readings (the spectrum's bands start at l = 2) lets a reader see whether many regional departures are one global shift. The map is not re-centered before the morphology, so the law's point stays the zero: a monopole of 0 means the sample writes on average as the law predicts. Sign flips test the mean against a symmetric null; shuffles test arrangement.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): a sample drawn from the law must show neither monopole nor dipole beyond its null; a sample with planted departures (added signal on a run of chr1 and on chrX, reduced signal on held pixels) must show at least one beyond its null. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** N_FLIP, N_NULL and K_COVER are in stage_globe_v3.py; the layout (genome order) in genome_rank. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, which is computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Monopole and dipole measurement and removal are standard in CMB analysis (Bennett et al. 2003). No prior use in DNA methylation has been documented. This introduces measurement of the global offset (monopole) and largest-scale gradient (dipole) of one sample's departures from the law, each assessed against its own null (including sign-flip and shuffle nulls). A link between the dipole and chrX is not established by the code. Because the map's zero point is the law's value (law value 0), the monopole is the sample's average distance from the law, read with its null, in one number.

**In power-system terms.** *system-wide component and area-wide gradient removed before local deviations are read* (same job). System-wide frequency and the broad gradient across an interconnection are taken out before local deviations are judged. The departure map's mean (monopole) and largest tilt (dipole) are removed before finer structure is read, with chrX carrying the sex difference.

**Other inputs.** the departure map placed on globe coordinates (theta,phi) by the atlas decoder reference_globes.py (15 entries); chrX annotation taken from the genome assembly to interpret where the dipole axis falls

**What it produces.** [Tilt of the map (monopole and dipole)](HB_6_everything_iamcell_reports.md#res-globe-tilt).

**Beware.** The dipole follows chrX, so female and male samples differ by X inactivation alone; read sex-chromosome structure separately.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t02"></a>
### Equal-area genome map (HEALPix pixelization)

**Basis:** STATISTICS

**Read against.** STATISTICS: Clustering vs speckle assessed via pixel-ordering statistic, no IAM law pieces referenced.

**Question.** Is change clustered along the genome or scattered?

**Purpose.** Lays the genome on an equal-area sphere so clustered change shows as patches and scattered noise as speckle; the Globe and Law Sphere pages are drawn on it.

**What it does.** The genome laid on an equal-area sphere so clustered change shows as patches and scattered noise as speckle; the Globe and the Law Sphere pages are drawn on it.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Lays the genome on an equal-area sphere. Each Law Sphere pixel (a CpG island, or 50 consecutive CpGs outside islands) gets a rank in genome order by its first CpG (stage_globe_v3.genome_rank; pixels with no CpG go last). The pixel of rank k goes to HEALPix sky pixel k x Npix/pixels in NESTED order at NSIDE 128 (196,608 equal-area sky pixels), and each sky pixel carries the sum of its pixels' departures divided by the square root of their count (stage_globe_v3.paint), so it has unit variance under the law. The layout is the same for every sample (address only); the map is written with the sample's bundle (globe.map_file) and drawn by the Globe and Law Sphere pages.

**Why it is built this way.** Equal area means every sky pixel weighs the same in a map and in its statistics, so spectra, tilt and shape are not biased by uneven pixel sizes. NESTED ordering keeps consecutive ranks in neighboring sky pixels, so genomic neighbors stay neighbors on the sphere and clustered change shows as patches while scattered noise shows as speckle. Scaling by 1/sqrt(count) keeps the law's white level at one per sky pixel whatever the number of genome pixels per sky pixel.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py) runs every map statistic on 30,000 synthetic pixels and checks the on-law spectrum at the law's white level; the written map file must match the called count. The release check V3 (release_check_v4.py) showed, for the earlier array sky, that the NESTED layout keeps neighbors together (median distance between consecutive sites under a tenth of that between random sites); no planted check yet covers the v3 counterpart.

**How to change or replicate it.** NSIDE is set in stage_globe_v3.py; the ranking rule is in genome_rank; the pixel definition is in stage_law_sphere.unit_map (Runtime Matrices/Seq_Atlas/law_sphere/units.npz). Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, which is computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** HEALPix (Gorski et al. 2005; healpy, Zonca et al. 2019) is standard in astronomy. Genome browsers and circular plots display methylation linearly or on circles. No equal-area sphere mapping of a methylome has been identified. New: one sample's departures from the law as one equal-area map, comparable pixel for pixel with the law or another sample.

**In power-system terms.** *geographic system map (GIS display)* (same job (link weak: for review)). Alarms are drawn on a geographic map so clustered trouble shows as a patch. The genome is laid on an equal-area sphere so clustered change shows as patches and scattered noise as speckle; the equal-area property itself has no grid counterpart.

**Credit.** Gorski K.M. et al. (2005) ApJ 622:759 (HEALPix); Zonca A. et al. (2019) J. Open Source Softw. 4(35):1298, doi 10.21105/joss.01298 (healpy). HEALPix asks publications to state: 'Some of the results in this paper have been derived using the healpy and HEALPix package', with a footnote to the HEALPix website

**Beware.** Low-coverage and array-blind regions leave holes in the map that must be masked.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t04"></a>
### Null tests (shuffled and sign-flipped)

**Basis:** STATISTICS

**Read against.** STATISTICS: Reading is a noise/significance convention comparing signal to shuffled/sign-flipped null, not law-derived reference.

**Question.** Would this reading appear with no real signal?

**Purpose.** Runs each statistic where the answer must be nothing (shuffled sites, sign-flipped read halves), so a reading is believed only when it beats its own null.

**What it does.** Each statistic is also run where the answer must be nothing (shuffled sites, sign-flipped read halves) so a reading is believed only when it beats its own null.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Runs the Globe's statistics where the answer must be nothing. In stage_globe_v3: the clustering ratio is normalized by 20 free shuffles of the read pixels' departures and its wide form by 20 within-chromosome block shuffles (runs of 10 pixels); the spectrum is divided by 20 shuffles of the sky pixels and 20 block-shuffled maps; the dipole amplitude is compared with 20 shuffles of the sky values; the monopole with 50 random sign flips of the sky values; the Minkowski functionals V1 and V2 with 20 shuffles of the read sky pixels. Each statistic prints its null mean, spread or maximum beside its value, and a reading is believed only when it lies beyond its null (k = 2 of the spread, or the null maximum). The random generator is seeded, so nulls repeat.

**Why it is built this way.** A shuffle keeps the map's own values, mask and pixel count and destroys only the arrangement, so a difference from the shuffle is arrangement. A sign flip keeps the magnitudes and destroys any common sign, so a monopole beyond the flip null is a shift of the whole sample. Building each null from the sample itself means the test needs no other samples and adapts to the sample's own depth and noise.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on a sample drawn from the law, clustering, tilt, and spectrum fall within their null ranges; on a planted sample, the wide clustering and the tilt exceed them. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** N_NULL, N_FLIP, N_NULL_MINK, RUN and SEED are in stage_globe_v3.py; shuffled_null is in sky_statistics.py. More shuffles narrow the null's own noise at more run time. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with run_sample.py (MethylPhys_Interface), and the bundle keys named in the row carry the new values.

**What is new against the field.** Null tests by shuffling and sign flipping are standard in CMB analysis (Planck Collaboration 2020) and permutation tests are standard statistics. New in use: every Globe statistic of one methylation sample carries a null built from that sample, beside the law's own value. A methylation sample's map statistics thereby carry the same kind of null a CMB map does, so a structure is reported only when the sample's own shuffles cannot produce it. The nulls are seeded, so a replication gets the same null.

**In power-system terms.** *relay security testing (no-fault injection: the relay must not operate)* (same job). A relay is tested under conditions where the right answer is not to operate. Each statistic is run on shuffled sites and sign-flipped read halves, where the answer must be nothing, and a reading is believed only when it beats its own null.

**Credit.** Planck Collaboration (2020) Planck 2018 results III, A&A 641:A3

**Beware.** Simple shuffling ignores correlation between neighboring CpGs; use the block-shuffle null where clustering is tested.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t05"></a>
### Scale of departures along the genome (angular power spectrum, MASTER)

**Basis:** DERIVED

**Read against.** DERIVED: power spectrum of departures from the law

**Question.** Do departures have a characteristic genomic scale?

**Purpose.** Gives the spectrum of the departure map with the mask's coupling corrected, separating broad domain-level change from focal change.

**What it does.** The spectrum of the departure map with the mask's coupling corrected: tells broad domain-level change from focal change.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** The method behind the Globe's scale spectrum. The genome-order HEALPix map of pixel departures (NSIDE 128, unit variance per sky pixel under the law) is converted to ring order; sky_statistics.masked_spectrum computes the pseudo-C_l of the cut sky (unread sky pixels set to zero, hard mask) up to l = 255 and bandpowers averages it over six bands (2-8, 9-24, 25-64, 65-128, 129-191, 192-255). stage_globe_v3.spectrum divides each band by the law's white level 4 pi/Npix x f_sky and by its shuffled and block-shuffled nulls, and lists the bands above the block-shuffled maximum. Output: globe.spectrum. The MASTER coupling-matrix inversion is not applied: the ratios to the nulls cancel the mask, which is the reason given in the code.

**Why it is built this way.** The spectrum tells broad domain-level change (power at low l) from focal change (high l). Under the law the map is white noise with a level the law fixes, so the law's value of every band is 1. Masking couples neighboring multipoles; MASTER corrects that coupling to recover the true spectrum, but a ratio to a null built on the same mask cancels the mask's effect, so the coupling inversion is not needed for the question asked (is there more power than the null at this scale).

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on a sample drawn on the law, each band's ratio to the law's white level lies within 2 sqrt(2/m) + 0.05 of 1 (m being the band's modes times f_sky). No planted check yet covers reading back a planted scale-specific departure in its band. This means a change to the code at this step would not cause any check to fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written. The law's constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** BANDS, LMAX and the mask option (hard or apodised) are in sky_statistics.py; NSIDE and N_NULL in stage_globe_v3.py. Applying a coupling inversion would be a new function in sky_statistics.py. Checks are rerun including W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Pseudo-C_l estimation with MASTER (Hivon et al. 2002) is standard in cosmology. No prior application to DNA methylation is established. New here: a methylome departure map's spectrum is compared against a white level fixed by the law, with mode coupling handled by null ratios rather than by MASTER's coupling-matrix inversion. Reading this scale lets a researcher distinguish domain-level departure from focal departure in one sample, using the law's white level as the zero point, rather than by smoothing at a chosen window. Constants used here come from stage_law_constants.py, computed from the law's measured inputs.

**In power-system terms.** *harmonic spectrum (power by order)* (same job (link weak: for review)). Harmonic analysis splits a waveform into components by order and gives the power in each, separating the fundamental from fine distortion. The angular power spectrum splits the departure map by scale, with the mask's coupling corrected, separating broad domain change from focal change.

**Credit.** Hivon E. et al. (2002) ApJ 567:2, doi 10.1086/338126 (MASTER)

**Beware.** Sparse coverage leaves large masked areas that limit the scales that can be read.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t06"></a>
### Shape of departing regions (Minkowski functionals)

**Basis:** DERIVED

**Read against.** DERIVED: shapes of regions departing from the law

**Question.** Do departing regions form patches unlike noise?

**Purpose.** Measures area, boundary length and number of patches of departing regions against those of noise, to say whether departures form patches.

**What it does.** Area, boundary length and number of patches of the departing regions, against those of noise.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** The method behind the Globe's morphology (the same tool as the shape row). On the genome-order HEALPix map of departures from the law (ring order, NSIDE 128), stage_globe_v3.minkowski thresholds the read sky pixels at -2, -1, 0, 1 and 2 standard units from the law's point and computes for each: V0, the share above; V1, the share of neighboring pixel pairs crossing the threshold (a boundary length); V2, connected patches above minus patches below with HEALPix 8-neighbor connectivity (an Euler characteristic). morphology compares V0 with the Gaussian share above the threshold and V1, V2 with 20 shuffles of the read pixels, flagging values outside k = 2 of the shuffle spread. Output: globe.morphology.

**Why it is built this way.** Area, boundary and connectivity are the three additive shape measures of a two-dimensional region; together they separate a few large connected regions from many scattered spots of the same total area. The law's point is the zero of the thresholds, so the shape is read from the law, not from the sample's own mean. Shuffling the sample's own values gives a noise reference at the sample's own amplitude.

**How it was tested.** No planted check yet covers this step. W_GLOBE runs the morphology but asserts nothing about it. A planted connected block must move V1 and V2 outside the shuffle range while an on-law sample stays inside. Because no automated check yet guards this step, a change to its code would not make any check fail, so the step's output rests on the code review and on the upstream checks named here until a planted check with a known answer is written.

**How to change or replicate it.** MINK_NU and N_NULL_MINK in stage_globe_v3.py; connectivity rule in minkowski. No planted check yet covers this; W_GLOBE needs to be rerun once one is added. Every law number and law function the stage uses is read by name from stage_law_constants.py, which holds the law's constants computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then reprocessed with MethylPhys_Interface/run_sample.py, and the bundle keys carry the new values.

**What is new against the field.** Minkowski functionals (Mecke, Buchert and Wagner 1994; Schmalzing and Gorski 1998 for CMB maps) are standard in cosmology and used in image texture analysis. No prior use in DNA methylation is documented. This adds the shape of one sample's departures from the law on an equal-area genome map. The functionals add shape to the count and the scale: two samples with the same number of called pixels can differ in whether those pixels form a few connected regions or many scattered spots.

**In power-system terms.** *none* (none). No grid counterpart: the grid does not measure the area, boundary length and patch count of a region of departure.

**Credit.** Mecke K.R., Buchert T. & Wagner H. (1994) A&A 288:697-704, arXiv astro-ph/9312028 (into cosmology); Schmalzing J. & Gorski K.M. (1998) MNRAS 297:355 (CMB maps)

**Beware.** Depends on the excursion threshold and on the coverage mask.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t11"></a>
### Mean and large-scale tilt of the departure map (monopole, dipole)

**Basis:** DERIVED

**Read against.** DERIVED: mean and tilt of departures from the law

**Question.** Is there a genome-wide offset or a chromosome-wide tilt?

**Purpose.** Gives the mean and largest-scale pattern of the departure map, removed before finer structure is read; sex shows as an X patch.

**What it does.** The mean and largest-scale pattern removed before finer structure is read (sex shows as an X patch).

**IAM's Law used.** none: a statistical or geometric method

**How it works.** The method behind the Globe's tilt reading (the same tool as the large-scale tilt row). Over the read sky pixels of the genome-order HEALPix map of departures from the law (NSIDE 128), stage_globe_v3.tilt fits by least squares a constant plus the three Cartesian coordinates of each pixel center (the l = 0 and l = 1 harmonics over the measured sky). The constant is the monopole (the sample's mean departure in standard units), the coefficient vector the dipole (amplitude and direction in degrees). Each is compared with a null built from the sample: 50 random sign flips for the monopole (beyond k = 2 of their spread) and 20 shuffles of the sky values for the dipole amplitude (beyond their maximum). Output: globe.tilt; the law's value is 0 for both.

**Why it is built this way.** A fit over the measured pixels only, rather than a full-sky transform, handles the unread sky without a correction. The monopole states whether the whole sample writes more or less than the law predicts on average; the dipole whether the departure grows along the genome order. Both are read before anyone interprets regional structure, so a single genome-wide offset is not mistaken for many regional changes. Sex chromosomes sit at the end of the genome order, so a sex-related difference can appear as a patch; the code makes no claim about it.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on the law, neither monopole nor dipole beyond its null; with planted departures, at least one beyond its null. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2, the standard threshold. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** N_FLIP, N_NULL, and K_COVER in stage_globe_v3.py; the genome order in genome_rank. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** No planted check yet covers a monopole and dipole of a methylome map. Monopole and dipole estimation is standard in CMB work (Bennett et al. 2003). Global methylation level is reported in the field as a mean against controls. New: the global offset and gradient of one sample from the law's point, each with its own null.

**In power-system terms.** *system-wide component and area-wide gradient removed before local deviations are read* (same job). System-wide frequency and the broad gradient across an interconnection are taken out before local deviations are judged. The mean and largest-scale tilt of the departure map are removed before finer structure is read; sex shows as an X patch.

**Credit.** Monopole and dipole of a full-sky map, measured and removed before the finer structure is read: Bennett C.L. et al. (2003) First-year WMAP observations: preliminary maps and basic results, ApJS 148:1-27, doi 10.1086/377253 (a standard reference; dipole and quadrupole reported, the dipole subtracted in processing)

**Beware.** Female and male samples differ on X through X inactivation; read X and Y separately.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t20"></a>
### False discovery rate (Benjamini-Hochberg)

**Basis:** STATISTICS

**Read against.** STATISTICS: reason: FDR is a counting/noise convention per basis field, no law pieces listed.

**Question.** Which of many called places are real?

**Purpose.** Controls the share of false calls among the differentially methylated places reported (Benjamini-Hochberg).

**What it does.** Controls the share of false calls among the differentially methylated places reported.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Every 'where' reader calls places with the Benjamini-Hochberg step-up procedure (stage_where.bh). Given the p-values of the n places tested on one side, it sorts them, finds the largest rank k with p_(k) <= q k/n, keeps the k smallest, and returns the keep mask, each place's q-value (the running minimum of p n/rank from the top) and the p cut q k/n. q = 0.05 throughout. The Locator applies it per sample and per side (loss, gain); the Globe per direction (right, left) and per side; the region-family reader per set and side; the window reader per window size and kind; the within-person pair per side. The where-judge prints q times called as the number of false places expected at most.

**Why it is built this way.** One sample tests hundreds of thousands of places; a per-place 5 % cut would call thousands by chance. Benjamini-Hochberg controls the expected share of false places among those called, which is the quantity a reader of a place list cares about, and keeps power where a family-wise correction would lose it. Applying it separately per side and direction matches the nulls, which differ between held and unmethylated pixels.

**How it was tested.** W_LOCATOR and W_WINDOW (wire_checks.py) and W_GLOBE (wire_checks_sphere_globe.py): on unplanted copies the share with any false place stays within q plus two standard errors; among planted calls, false places stay within q plus two standard errors. W_IDENT_SHARES (wire_checks_ident.py) checks the Deconvolver's own false-discovery share at or below 5%. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2, the agreed bar. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** FDR constants are in stage_where.py, stage_globe_v3.py and stage_where_shape.py; the procedure is in stage_where.bh. Rerun W_LOCATOR, W_WINDOW and W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Benjamini and Hochberg (1995) is the field's standard multiple-testing control. Nothing new is claimed for the procedure; what differs is the null it controls, which is the law's expected point, not a control group. Each reader applies it per side and direction, so a sample's place list states how many of its places may be false, and the label written by the where-judge prints that number beside every call count. The rate is 5 % in every reader.

**In power-system terms.** *alarm management (false-alarm share controlled)* (same job). Alarm management keeps the share of nuisance alarms low. The Benjamini-Hochberg rule controls the share of false calls among the differentially methylated places reported.

**Credit.** Benjamini Y. & Hochberg Y. (1995) Controlling the false discovery rate: a practical and powerful approach to multiple testing, J. R. Stat. Soc. B 57:289-300

**Beware.** Neighboring CpGs are correlated, so called places cluster and a count of places overstates the number of independent changes; low depth limits which places can be called.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t21"></a>
### Mitotic clock CpGs (epiTOC2)

**Basis:** DERIVED

**Read against.** DERIVED: Survival share references EPS_LAW/stray-survival expectation per division, a law-module derived quantity, not calibration/statistics.

**Question.** How many divisions has the tissue's DNA recorded?

**Purpose.** The published mitotic-clock CpGs (epiTOC2, 163 promoter CpGs that every cell keeps unmethylated), read for the de novo strays that survive each division: the gain at the clock sites and the steady-state maintenance error there, and the clock as a region family in the Locator. The tissue's cumulative division history shows as gain at these sites.

**What it does.** The published clock CpGs read as the share of de novo strays surviving each division.

**IAM's Law used.** read against the law's stray level

**How it works.** The epiTOC2 mitotic-clock CpGs (Teschendorff 2020) enter the chain as a region set of the Locator. build_where_groups.py keys each clock CpG by its CpG number and forms one group per clock CpG: the Law Sphere pixels holding it and the CpGs 25 either side. stage_where_groups reads each group on the gain side: methylated calls summed over its pixels whose law level is below the coin flip, against calls times the law's expected share in the sample's own cells, with the sample's overdispersion and one person shift per group, Benjamini-Hochberg 5 %, ln reading, operating half-width and detection limit. Output: where_regions.families.default.clock_sites. The cell simulator separately uses a clock gain per write-erase round measured at epiTOC2 sites.

**Why it is built this way.** Clock CpGs are unmethylated island CpGs that gain stray marks as cells divide; under the law they sit at the stray level (1/(1 + D) less active demethylation (TET)'s cleaning). Reading them on the gain side against the law's level says whether stray writing there exceeds what the law allows for this cell mix, without a reference cohort or an age model. Taking 25 CpGs either side gives each clock site enough calls to be read.

**How it was tested.** W_CLOCK_V3 (wire_checks_decisions.py): the shipped clock file reads back exactly by CpG number, and the builder keys a planted probe list exactly. No planted check yet covers the group reading step; it shares the same null used by W_LOCATOR, which is tested by W_LOCATOR. No automated check yet guards this step: a change to its code would not cause any check to fail, so the step's output depends on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** The clock list and window (25 CpGs) are defined in build_where_groups.py; rebuilding produces where_sets_v3.npz, read by stage_where_groups.read. W_CLOCK_V3 and W_LOCATOR are then rerun. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; changes are made there, not in the stage file, and the chain's checks are rerun. Checks run with python3 wire_checks.py and exit 0 only when every check passes. The sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** epiTOC2 (Teschendorff 2020) estimates cumulative stem-cell divisions from these CpGs against a model trained on reference data. New: the same sites read in one sample against the law's stray level for its own cell mix, as departures with false discovery control. The division estimate itself is not reproduced. A reader therefore sees whether the clock sites carry more stray writing than the law allows for this cell mix, place by place; how that relates to the number of divisions is left to the clock's own model.

**In power-system terms.** *operation counter on a breaker* (same job). A breaker's counter records how many times it has operated. The mitotic-clock CpGs record the strays surviving each division, giving how many divisions the tissue's DNA has recorded.

**Credit.** Teschendorff A.E. (2020) Genome Medicine 12:56, doi 10.1186/s13073-020-00752-3

**Beware.** Not every sample covers all clock CpGs after filtering, and array versions differ in which clock CpGs they carry.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t22"></a>
### Replication timing (Repli-seq)

**Basis:** ESTABLISHED

**Read against.** NONE: published replication timing annotation

**Question.** Is methylation loss concentrated in late-replicating DNA?

**Purpose.** Uses replication-timing domains to split methylation loss into early- and late-replicating DNA.

**What it does.** ENCODE replication-timing domains used to split loss by early and late replication.

**IAM's Law used.** none: genome annotation

**How it works.** Replication-timing domains enter the chain as region sets of the Locator. From frozen Repli-seq timing-thirds files (Runtime Matrices/Replication_Timing: a default file and one each for blood, endothelial and epithelial families), each Law Sphere pixel takes the majority timing third of its CpGs, and build_where_groups.py forms copy-timing domains: runs of consecutive pixels of one third on one chromosome, late and early. stage_where_groups reads each domain on the loss side: unmethylated calls at its held pixels against calls times the law's expected unmethylated share in the sample's own cells, with the sample's overdispersion and one person shift per domain, Benjamini-Hochberg 5 %, ln reading, half-width and detection limit. Output: where_regions.families.<family>.copy_timing_late / copy_timing_early.

**Why it is built this way.** Late-copied DNA has less time to restore before the next division, so loss of held marks concentrates there in dividing cells. Splitting the loss by timing tells a uniform loss from a timing-linked one. Timing differs between cell families, so the family's own thirds are used. The expectation is the law's held level, so a late domain that loses more than the law allows is read as more writing; the copy-timing lag itself is not part of the expectation.

**How it was tested.** No planted check yet covers the copy-timing groups. They share the Locator's null and reading, tested by W_LOCATOR. This means no automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** Timing files in Runtime Matrices/Replication_Timing and region_sets in build_where_groups.py; FAMILIES in stage_where_groups.py. Rebuild where_sets_v3.npz, re-run W_LOCATOR and a new group check. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** The timing data are Repli-seq (Hansen et al. 2010, ENCODE); the concentration of methylation loss in late-replicating domains is established in the field. New: domain-level loss of one sample read against the law's held level, per family's own timing, with false discovery control and a detection limit. A reader sees, domain by domain and with the family's own timing, where held marks are lost beyond the law's held level, and the copy-timing lag that would move the expectation itself is kept as a separate open row.

**In power-system terms.** *restoration order (last energized, least time to settle)* (same job). Load picked up last in a restoration has the least time to settle before the next event. Replication timing splits loss into early and late copied DNA; late DNA has the least time to restore its marks.

**Credit.** Hansen R.S. et al. (2010) PNAS 107:139-144, doi 10.1073/pnas.0912402107 (ENCODE, University of Washington)

**Beware.** The timing domains come from reference cell lines and may not match every cell type read.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t32"></a>
### Block-shuffle null

**Basis:** STATISTICS

**Read against.** STATISTICS: Block-shuffle null preserves local correlation; reference is a resampling/noise convention, not law module.

**Question.** Is clustering real once neighboring CpGs' correlation is kept?

**Purpose.** Resamples blocks of neighboring sites so the null keeps the genome's local correlation, testing whether clustering is real once that correlation is kept.

**What it does.** Resamples blocks of neighboring sites so the null keeps the genome's local correlation.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** A null that keeps neighboring sites' correlation. stage_globe_v3.block_shuffle takes the read pixels in genome order with their chromosomes and, within each chromosome, cuts the positions into runs of 10 consecutive pixels and permutes the runs, keeping each run intact. Two readings use it: the wide clustering ratio (runs of 100 pixels) is divided by its mean over 20 block shuffles and judged against a k = 2 limit from their spread (globe.clustering.C_wide, limit_wide); and the spectrum is divided by the mean band powers of 20 maps painted from block-shuffled departures, listing bands above their maximum (globe.spectrum.ratio_to_block_shuffled, bands_above_block_null).

**Why it is built this way.** A free shuffle destroys all arrangement, including the short-range correlation that neighboring pixels share for ordinary reasons (molecules spanning two pixels, local chromatin). Against a free shuffle, that correlation alone would read as clustering. Moving whole runs of 10 keeps it, so a reading beyond the block-shuffled null is structure at scales larger than a run. Shuffling within chromosomes keeps each chromosome's own level.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): a sample on the law reads C_wide within its block-shuffle limit; a run of 400 consecutive pixels planted with departures reads C_wide beyond it. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2, the agreed bar. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** Change RUN (the block length), RUN_WIDE and N_NULL in stage_globe_v3.py, then rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, which is computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Moving-block resampling is established statistics (Kunsch 1989). New in use: a block-shuffled null for clustering and scale spectra of one methylation sample's departures from the law. Without it, the ordinary correlation of neighboring pixels in one sample would read as clustering against a free shuffle. Using runs of 10 pixels within each chromosome keeps that correlation and each chromosome's own level, so only structure larger than a run remains.

**In power-system terms.** *none* (none). No grid counterpart: resampling blocks of neighboring sites to keep local correlation in a null is a statistical method with no grid equivalent.

**Credit.** Kunsch H.R. (1989) The jackknife and the bootstrap for general stationary observations. Ann. Statist. 17:1217-1241, doi 10.1214/aos/1176347265 (moving-block resampling)

**Beware.** The answer depends on the block size, which must exceed the correlation length.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t34"></a>
### Index of dispersion

**Basis:** STATISTICS

**Read against.** STATISTICS: Index of dispersion compares observed variance to Poisson/binomial expected variance, a counting-noise convention, per basis field.

**Question.** Are counts more variable than counting alone allows?

**Purpose.** Gives variance over the variance counting alone allows, equal to 1 for independent counts, to test whether counts are more variable than counting permits.

**What it does.** Variance over expected variance; 1 for independent counts.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Variance over the variance counting allows. In the Globe (stage_globe_v3.overdispersion), for held pixels with at least 200 opportunities, the index against the law is the mean over pixels of (k - E)^2/(E (1 - p)), with E = opportunities times the law's steady-state maintenance error with the laboratory term (EPS_LAB) and p that error; its standard error uses the binomial fourth moment, Var[(x - np)^2/npq] = 2 + 1/(npq) - 6/n. The index around the sample's own level is the chi-square over (pixels - 1) after scaling E by the sample's overall level. Outputs: index_of_dispersion_law, index_of_dispersion_own, index_of_dispersion_se; law value 1. The sample's own copy overdispersion phi (from its two read halves, stage_deconv_tools.measure_phi) is the same idea applied to read halves.

**Why it is built this way.** For independent counts at a known probability the index is 1. Against the law's own probability it asks two things at once (level and spread); around the sample's own level it asks only about spread, so the two together separate 'more writing everywhere' from 'uneven writing'. The fourth-moment standard error gives the index its own uncertainty, so 'above 1' is a stated distance, not a judgment.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on the law, |index - 1| within two standard errors; with a planted threefold steady-state maintenance error on a run of pixels, above 1 by more than two standard errors. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2. It is listed in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** MIN_OPP in stage_law_sphere.py; the ATLAS_TERM_LAW term; code in stage_globe_v3.overdispersion. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** The index of dispersion (Fisher 1950) and extra-binomial variation (Williams 1982) are standard. New in use: the index of one sample's steady-state maintenance errors against the law's own steady-state maintenance error at each pixel. Comparing against the law's point and around the sample's own level in one sample separates a uniform shift of maintenance error from uneven maintenance error, which an index against the sample's own mean alone cannot do. The copy overdispersion from the two read halves is reported beside it.

**In power-system terms.** *normalized chi-square of the state estimator (residuals over their expected variance)* (same job). The estimator's bad-data test compares the scatter of residuals with what measurement variance allows; a ratio near 1 means consistent. The index of dispersion is the observed variance over the variance counting alone allows, 1 for independent counts.

**Credit.** Fisher R.A. (1950) The significance of deviations from expectation in a Poisson series. Biometrics 6:17-24

**Beware.** In cfDNA or bulk mixtures, cell-type composition alone raises dispersion; read after deconvolution.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t35"></a>
### Within-person comparison of two samples (difference imaging)

**Basis:** STATISTICS

**Read against.** STATISTICS: pixel counting test between two samples of one person (no person term); the 1/6 concerns per-sample readings ([Within-person change between two samples](HB_5_validation.md#row-i01), [Each cell against the person's own other cells (organ-specific departure)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29), [Shared offset of all cells of one sample (sample-level check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30)), not pixels; whether the pixel test needs a library term is open

**Question.** What changed between two samples of one person?

**Purpose.** Subtracts a matched earlier sample of the same person at shared CpGs, so the person's own constant pattern cancels and only what changed between the two samples remains.

**What it does.** Subtracts a matched earlier sample at shared CpGs, so the person's own constant pattern cancels.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Two samples of one person, read pixel by pixel on the same Law Sphere pixels (stage_globe_v3.pair; run_sample with --prior-pat). Both samples' counts are summed into pixels and placed on the same side of the law's expected point (held pixels: departing = unmethylated calls; unmethylated pixels: departing = methylated calls); pixels need the minimum calls in both. For each pixel, the departing shares d = xa/na - xb/nb are compared with a two-sided counting test at the pooled share, with the larger of the two samples' overdispersions and no person width (one person). Benjamini-Hochberg 5 % per side. Output: globe.pair.sides.<loss|gain>: compared, called, more writing in this sample, less writing in this sample, p cut.

**Why it is built this way.** Subtracting a matched earlier sample cancels everything constant in the person: their own layout, genotype and the person's share of the person-to-person width. What remains is change. No person width enters because both samples come from one person; counting and copy noise are the only nulls. Placing both on the law's side keeps the direction readable on the gauge (more or less writing).

**How it was tested.** W_GLOBE part (c) (wire_checks_sphere_globe.py): at 150 calls per pixel, planted pixels that differ between two samples of one synthetic person are found at 80% or more as more writing, with false calls within the false discovery bound; two draws of the same state call at most 2 pixels. An earlier array difference was checked by E5. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2, the agreed bar. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** FDR in stage_globe_v3.py; MIN_CALLS in stage_law_sphere.py; the pair test in pair. Rerun W_GLOBE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Image subtraction (Alard and Lupton 1998) is standard in astronomy; longitudinal methylation and serial cell-free DNA comparisons exist in the field, mostly as differences of summary scores or at known markers. New: a genome-wide pixel-by-pixel subtraction of two samples of one person, each placed on the law's side, with false discovery control. Depth and conversion differences between runs read as change, as the code notes.

**In power-system terms.** *fingerprint comparison against the unit's own baseline trace* (same job). A transformer's frequency-response trace is compared with its own baseline, so its constant features cancel and only change remains. A matched earlier sample of the same person is subtracted at shared CpGs, so the person's own constant pattern cancels.

**Credit.** Alard C. & Lupton R.H. (1998) A method for optimal image subtraction. ApJ 503:325-331, doi 10.1086/305984

**Beware.** Only CpGs covered in both samples can be compared, and differences in depth or bisulfite conversion between the two runs appear as change.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
