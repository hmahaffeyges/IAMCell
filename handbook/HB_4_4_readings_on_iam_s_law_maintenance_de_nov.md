[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


<a id="sec-law_readings"></a>
## 4.4 Readings on IAM's Law: maintenance, de novo writing and entropy

Each sample's methylated side (maintenance, DNMT1), unmethylated side (de novo strays, DNMT3A/B; TET erasure) and methylation entropy, read against the law's reference point.

| Row | Question | Basis |
|---|---|---|
| [Maintenance error rate at methylated CpGs (observed over the law)](#row-c01) | At firmly methylated CpGs, how does the sample's maintenance error (isolated unmethylated calls on methylated molecules) compare with the error IAM's Law gives for the sample's own PMD fraction and each CpG's domain looseness? | DERIVED |
| [Stray writing rate at unmethylated CpGs (1/(1+D))](#row-d01) | At CpGs the cell keeps bare, what fraction nonetheless carry a de novo methylation mark, and how does that stray rate sit against the writer's one-step selection curve predicted at this sample's domain looseness? | DERIVED |
| [Normalized methylation entropy at cell-identity CpGs](#row-e01) | At the CpGs that mark a cell's identity, how much does the measured methylation entropy exceed or fall short of the entropy expected at the reference level, given the sample's deconvolved cell-type mixture? | DERIVED |
| [Maintenance error rate (raw), interior lone losses on held reads](#row-c02) | On reads that are predominantly methylated (maintenance-methylated, held reads), what fraction of interior CpGs flanked by two methylated calls are themselves unmethylated — i.e., what is the observed rate of isolated lost-methylation calls? | MEASURED |
| [Writer selectivity (odds against writing a unmethylated site)](#row-d02) | Read at the law's reference held share l* = 1/e, what are the odds D that the methylation writer selects against placing a mark on a bare, unmethylated CpG rather than a held one? | DERIVED |
| [Methylation entropy ratio by genomic compartment](#row-e02) | How does the methylation entropy ratio compare to its own reference level separately within identity-defining CpGs, CpG islands, domains (PMDs), and the rest of the genome? | DERIVED |
| [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](#row-d03) | How far is a sample's de novo (stray) methylation from the level IAM's Law gives for its cell type's loose share, as a ratio with its operating range? | DERIVED |
| [Distance to maximum entropy (headroom)](#row-e03) | How much of the distance to the maximum possible methylation entropy — every CpG site at a coin flip — still separates a site's (or domain's, or deconvolved cell type's) measured entropy from the law-given reference level? | DERIVED |
| [Retention energy per methylated CpG](#row-c04) | How much energy, in kT, holds one methylated CpG in its methylated state against thermal kicks? | DERIVED |
| [Response of the unmethylated side to domain looseness (kappa)](#row-d04) | How strongly does a cell's de novo selectivity at unmethylated CpGs answer the looseness of their domains? | DERIVED |
| [Sensitivity: entropy shift per 1 % methylation loss](#row-e04) | For a 1 percentage-point loss of methylation, how much does the methylation entropy ratio move? | DERIVED |
| [Thermodynamic efficiency of the methylation hold (phi)](#row-c05) | What share of each ATP coin does the sample deliver as hold? | DERIVED |
| [Active demethylation share (TET share of losses, e)](#row-d05) | Of the methylated CpGs a cell loses, what share is removed by TET rather than left for maintenance to restore? | MEASURED |
| [Island and PMD regions (entropy, level change)](#row-e05) | Where do the dense CpG islands and the large loosely held partially methylated domains (PMDs) sit in the genome, and how much does methylation entropy and methylation level shift across those regions relative to their flanking region? | DERIVED |
| [ATP cost per restore (coins paid per mark restored)](#row-c06) | How many ATP coins of push does the sample's maintenance error imply per restore? | DERIVED |
| [Stray-traffic power (t)](#row-d06) | How strongly do de novo strays at unmethylated CpGs cluster near nearby maintenance losses, at fixed domain looseness? | MEASURED |
| [Push lost per e-fold of domain looseness (drive slope)](#row-c07) | How many coins of maintenance push does a methylated CpG lose for each e-fold of looseness in its domain? | DERIVED |
| [Stray hypermethylation at never-marked CpG islands (array and off-array)](#row-d07) | How much stray methylation writing builds up at CpG islands that stay unmethylated across every reference cell type — whether or not the array even probes them — measured against the law's bare level? | DERIVED |
| [Hold alarm (steady-state maintenance error vs reference, in sigma)](#row-c08) | How many standard errors does the sample's held (maintenance methylation) error rate sit from the law's reference held-error level? | DERIVED |
| [Restore balance of the unmethylated record](#row-d08) | What is the restore balance of the sample's unmethylated record, from its D? | DERIVED |
| [Steady-state maintenance error by molecule length and by CpG distance](#row-c09) | Once the read-position (M-bias) artifact is corrected for, how does the held (maintained-methylation) CpG error rate vary with sequencing molecule length and with distance along the molecule or between CpGs? | DERIVED |
| [Loss over-dispersion across molecules](#row-c10) | Is the loss of methylation marks scattered more unevenly across individual DNA molecules than plain chance (independent, binomial loss) would produce? | DERIVED |
| [Co-methylation loss between neighboring CpGs](#row-c11) | When a CpG loses its hold (becomes unmethylated) on a sequenced molecule, is its neighboring CpG more or less likely to have lost its hold too than independence alone would predict? | DERIVED |
| [Run lengths of consecutive losses (processive vs distributive)](#row-c12) | When a CpG loses its methyl mark, does the loss tend to run together with losses at neighboring CpGs (processive loss, consistent with a maintenance-methylation enzyme failing to re-engage along a stretch), or does each CpG lose its mark independently of its neighbors (distributive loss)? | DERIVED |
| [Error in firm vs loose (intermediate) tiles](#row-c13) | In 2,000-CpG tiles, does the measured held-error rate differ between firmly held (compact) tiles and loosely held (intermediate) tiles, and does that difference track the domain-looseness shape predicted region by region? | DERIVED |
| [PMD fraction (loose share L)](#row-c14) | What fraction of the genome falls inside partially methylated domains (PMDs) — the loosely held share of the methylome, as opposed to the tightly maintained share? | DERIVED |
| [U/X/M read fractions](#row-c15) | At a given locus, what share of sequenced DNA fragments are mostly unmethylated (U), mixed (X), or mostly methylated (M) across their CpGs? | DERIVED |
| [Mitotic clock (epiTOC2) gain and loss](#row-c16) | At the 163 epiTOC2 clock CpGs, how much of the measured departure is held (maintenance-methylation) error versus gain (de novo-methylation) error, within a site-count tolerance of +/-25? | MEASURED |
| [Late- vs early-replication hypomethylation](#row-c17) | How does the held-error rate of CpG methylation differ between late-replicating and early-replicating genomic domains, and across cell families, as read from replication timing data? | DERIVED |
| [Whole-sample maintenance error in a mixture](#row-c18) | When a bulk or plasma cfDNA sample is a mixture of cell types, does its measured maintenance-methylation error rate match what the law predicts once you deconvolve the sample into cell-type shares and read each type's own maintenance-error line? | DERIVED |
| [Retention energy per CpG (map, kT)](#row-c20) | How much energy, in kT, holds each unit's methylated CpGs, along the genome? | DERIVED |

<a id="row-c01"></a>
### Maintenance error rate at methylated CpGs (observed over the law)

**Basis:** DERIVED

**Read against.** DERIVED: Compared to EPS_DOMAIN(x,L)-based eps law expectation scaled by lab term T_lab, per basis field.

**Question.** At firmly methylated CpGs, how does the sample's maintenance error (isolated unmethylated calls on methylated molecules) compare with the error IAM's Law gives for the sample's own PMD fraction and each CpG's domain looseness?

**Purpose.** The core held-side reading: it measures a sample's maintenance error at firmly methylated CpGs against the error IAM's Law sets for the sample's own PMD fraction and each CpG's domain looseness, so one sample, with no reference samples, gets a distance from the reference point of 1.

**Equation.** `A = sum_u k_u / sum_u o_u T_lab eps(x_u, L)  (the laboratory's term inside the expectation, on held calls),  eps(x, L) = 1 / (1 + exp(E_hold - Q_cell (1 - L) ln(x / l*))), over firm units with x in 0.05-0.30`

**What it does.** The core held-side reading. For each firm unit the chain counts isolated losses (an unmethylated CpG between two methylated ones on a methylated molecule) and divides by what the law expects there: the reference error EPS_DOMAIN(x, L) times the laboratory's term. 1 is the reference point. No reference samples enter; one sample is enough.

**IAM's Law used.** Calls **Maintenance error rate on the law (control-free)** (`A_CONTROL_FREE`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`).

**How it works.** stage_law_expect.read takes the Law Sphere's per-unit counts, its reference units, the sample's PMD fraction L (from the molecule count) and the sample's qualifying held molecules. It keeps firm units: reference units with at least 20 calls, a counted level of at least 0.85, held-error chances and no pile-up. Each firm unit's domain looseness x is the loose share of its neighbors within 60 units either side, corrected for depth dilution. Restricted to units with x from 0.05 to 0.30, each unit gets the law's steady-state maintenance error EPS_DOMAIN(x, L) = 1/(1 + exp(E_hold - Q_cell (1 - L) ln(x/l*))), from M alone. law_read converts it to a per-call loss and computes, molecule by molecule, the exact expected number of isolated losses on the qualifying molecules lying wholly in those units. The observed rate over the exact expected rate, divided by the atlas laboratory's calibration term (A_CONTROL_FREE), is the maintenance error rate; maintenance_block adds its counting standard error, the operating range OPERATING_HALFWIDTH(se, SD_PERSON_LN_HELD) at k = 2, a state, and the floor and ceiling on the same scale.

**Why it is built this way.** The law fixes the reference steady-state maintenance error at every firm CpG from M and the cell's layout: E_hold (3.066 kT), the restore balance Q_cell as the strength of the domain term, and l* = 1/e, so one sample is read against a derived point with no control samples; 1 is the reference point. Each unit is read at its own domain looseness and the sample's own L because looser domains hold less and looser cells feel it less; a flat reference would read layout as performance. The exact molecule-level expectation is used because the counter counts isolated losses only on molecules that qualify (at least six calls, at least 80 % methylated), which compresses a per-CpG expectation; the exact walk makes a sample on the law read 1. The laboratory term is a calibration of one laboratory's chemistry and caller, measured once by role, and enters as a pure divisor.

**How it was tested.** The planted check W6 in wire_checks.py draws molecules whole on the law in five blocks of fixed looseness (loose share 0.20) and requires the maintenance error rate to read 1 inside the operating range; a second sample at 1.3 times the law's steady-state maintenance error must read its known answer, the exact expectations' ratio (1.26 on 6-10-call molecules), with exceedance above; the block must keep the raw counts and carry no retired key. The planted check W_EXACT requires, over ten seeds, the mean control-free reading within two standard errors of 1, the old per-CpG form at least three standard errors above 1 on the same molecules, and the laboratory term to act as a pure divisor.

**How to change or replicate it.** E_HOLD, Q_CELL, L_STAR, EPS_DOMAIN, A_CONTROL_FREE, OPERATING_HALFWIDTH, ATLAS_TERM_LAW and SD_PERSON_LN_HELD are constants computed from the law's measured inputs; changes are made in stage_law_constants.py, never by hand, and the chain's checks are rerun. The measurement choices are in stage_law_expect.py: REACH, BINS, FIRM_LEVEL, X_RANGE, read and law_read; the block in maintenance_block; the call in run_sample.py. Re-run run_sample.py, wire_checks.py W6 and W_EXACT, and the release check. A new laboratory term is such a change: it is entered in stage_law_constants.py, and every reading that uses A_CONTROL_FREE or EPS_LAB is re-read. The decoder and SOP text for this reading are changed together.

**What is new against the field.** The field measures maintenance fidelity from hairpin-bisulfite data: about 0.96 per site per division at the FMR1 island (Laird et al. 2004), a mean failure of maintenance of 0.024 per site after conversion-error correction (Fu et al. 2010), and dyad-level efficiencies in embryonic stem cells (Arand et al. 2012). These are measured values. This row derives the reference steady-state maintenance error from the ATP free energy and the cell's temperature at each CpG's domain looseness and the sample's PMD fraction, and reads one ordinary bisulfite sample against it with an exact molecule-level expectation and a stated operating range, with no control samples.

**In power-system terms.** *the reference middle (steady-state deviation held, like ACE under normal control); Controlled vs uncontrolled close; No grid counterpart named for the counting uncertainty itself. The instrument (the maintenance error rate) corresponds to loss accounting at one bus against its own expected losses.; loss accounting at one bus against its own expected losses; Loss accounting at one bus against its own expected losses, with a state call.; A meter's own accuracy (its standard deviation).; losses against the theoretical design value* (analogy; same equation; no counterpart). In the primer the reference middle is the steady-state deviation actually held, like ACE under normal control; on the cell side it is the steady-state maintenance error 0.04454 from M alone. The globe judges each region against the sample's own prediction from the maintenance error rate's line, so it is self-referenced like the maintenance error rate. Uncontrolled close onto a big capacitor burns half in the transient; a slow ramp burns almost nothing. In the cell, the slow close at x = 2M keeps 21.45 restores per loss; that function gives this line's intercept (from M alone). The line's slope is measured, not part of that equation. Counts lost marks molecule by molecule and compares them with the sample's own prediction, then gives a status: Normal or not. The band comes from the physics, closer to a rating set by an engineering study than to a historical operating range. Like a meter's stated accuracy: it tells whether a 1.02 pu reading is a real move or inside the meter's own error. Small against the band means the alarm band, not the meter, decides. Steady-state maintenance error over physics alone.

**Other inputs.** the sample's observed maintenance error; x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); T_lab, the laboratory's calibration term (measured by role)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.14 (Each laboratory's term: measured by role, always). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_expect.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_expect.py)

**What it produces.** [Coins per restore (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-coins-per-restore); [Hold against the law (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law); [Hold against the law before the term (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law-raw); [Efficiency phi (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-phi); [Held losses counted](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-counted); [Held losses expected by the law](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-expected); [Hold against the law, whole sample](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law); [Hold against the law, all molecules](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-all-molecules); [Hold against the law before the term](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-raw); [Its standard error](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-se); [Maintenance error rate on IAM's Law](HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate); [Its standard error](HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate-se); [Operating range](HB_6_everything_iamcell_reports.md#res-maintenance-operating-range).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Low depth leaves few isolated-loss opportunities per firm unit and widens the band; incomplete bisulfite conversion adds false unmethylated calls that read as extra maintenance error; units missing the atlas's domain-looseness layer cannot be scored.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d01"></a>
### Stray writing rate at unmethylated CpGs (1/(1+D))

**Basis:** DERIVED

**Read against.** DERIVED: Measured de novo mark rate compared to law-predicted 1/(1+D(L)) curve (EPS_LAW/domain looseness), plus instrument meter noise.

**Question.** At CpGs the cell keeps bare, what fraction nonetheless carry a de novo methylation mark, and how does that stray rate sit against the writer's one-step selection curve predicted at this sample's domain looseness?

**Purpose.** Measures the stray de novo writing rate at CpGs the cell keeps unmethylated and sets it against the writer's one-step selection curve 1/(1+D) that IAM's Law gives at the sample's domain looseness, so the unmethylated side is read on the law as well as the methylated side.

**Equation.** `u = 1 / (1 + D(L)) + meter`

**What it does.** This is the writer's selection error showing up at CpGs the cell is trying to keep unmethylated: de novo methylation by DNMT3A/B occasionally lands where it shouldn't, and that stray-write rate is what bisulfite sequencing reads out at unmethylated sites. Comparing the measured rate to the level-and-slope curve the law predicts for 1/(1+D) at the sample's domain looseness tells a reviewer whether the unmethylated side is writing within the writer's expected one-step selection error or moving from it, which matters for reading epipolymorphism and methylation entropy at these loci.

**IAM's Law used.** Calls **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The bare-side reader takes the sample's per-unit counts from the Law Sphere counter (err, opp, gerr, gopp, meth/calls by unit) and the sample's own loose share L. It fits the sample's own bare line in log space, ln D = a_b − n_b·ln(x), across looseness bins, weighted by each bin's stray count, giving the sample's own bare amount n_b and response kappa. It compares this to the law's own writer's-selection step at this sample's looseness and loose share: NB_BARE(kappa, L) gives the law's bare amount from the cell's own kappa (read from the atlas v3 dictionary, or KAPPA_POOLED when the cell has none, flagged); LND_LAW combines the level at l* = 1/e (LND_LEVEL) with that bare amount and LND_SHIFT's layout correction for the sample's loose share against the cell's layout loose share. The score is D_law/D = exp(law − ln D): 1 means the law, right of 1 means more stray writing. Per bin, the same comparison runs through LND_DOMAIN at that bin's own x. A counting standard error from the fit's own covariance, combined with the person-to-person width SD_PERSON_LND_BARE through OPERATING_HALFWIDTH at k = 2, sets the operating range; outside it is reported as an exceedance, above or below. STRAY_DOMAIN gives this same comparison in probability units (1/(1+D)); the wired code works in ln D.

**Why it is built this way.** ln D = a_b − n_b ln(x) is a derived form: l* = 1/e is the stationary point of the looseness term, so the line's intercept there, LND_LEVEL, comes straight from the held energy plus one, with no fitted intercept. kappa = (1 − e) + t is a measurement choice forced by biology: active demethylation (TET)'s share of bare clean-up and the traffic power of strays near losses are properties of each cell type's own enzymes, not something the law can supply, so the code reads a cell's own value from the atlas dictionary and falls back to a pooled value, flagged, only when that cell has none — never silently. Working in log space lets the per-bin fit weight by stray counts without biasing the ratio the way averaging raw stray probabilities would. The operating half-width combines the fit's own counting uncertainty with the measured person-to-person width at k = 2 (the agreed bar), so a sample is not called an exceedance from counting noise alone, and that width is measured once across donors because no physical law fixes how people differ from one another. The reading is against the law, never against control samples.

**How it was tested.** The planted check W4 in wire_checks.py plants a record at the law's own D, built from a named cell's own kappa, and checks that stage_bare_side.score reads 0 in ln D and 1 as the bare score; lowering the planted ln D by 0.2 must read back a departure of +0.2; a layout given with no kappa must fall back to KAPPA_POOLED and carry the flag. The planted check W6 goes further: on a synthetic Law Sphere sample, bare units' stray calls are drawn directly from STRAY_DOMAIN(x, L, kappa) at a planted kappa of 0.60 from a synthetic atlas v3 dictionary, while firm units' steady-state maintenance errors are drawn from the law's steady-state maintenance error as the laboratory reads it; it checks that the bare score D_law/D reads 1 using the cell's own kappa, not the pooled value, that a second cell absent from the dictionary takes KAPPA_POOLED and is flagged, and that the block carries none of the retired keys. Both checks judge the result against the check's own counting standard error, k = 2.

**How to change or replicate it.** A law input that enters this reading — DG_ATP, KAPPA_POOLED, SD_PERSON_LND_BARE, or any input behind L_STAR, LND_LEVEL, NB_BARE or LND_LAW — is changed in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun. A change to how the unmethylated side itself is read — the looseness bins, the weighted line fit, the fallback to KAPPA_POOLED, the operating half-width, or which keys are reported — belongs in stage_bare_side.py's layout(), score() and read() functions. Either kind of change must be followed by rerunning wire_checks.py's W4 and W6, which plant known bare-side answers against this exact code path, and the applicable release check (release_check_v3.py or release_check_v4.py).

**What is new against the field.** The field already estimates maintenance and de novo rates directly from hairpin-bisulfite data against observation — Laird and colleagues' maintenance-efficiency estimate at one locus, and later per-site failure-of-maintenance rates with bisulfite-error correction (credited here, family de_novo, alongside Riggs- and Pfeifer-style models of de novo rates at unmethylated sites); these are measured against data, not against a derived physical prediction. This row's addition is the comparison itself: the writer's one-step selection curve 1/(1+D(L)) is derived from ATP's free energy and the cell's temperature with no fitted intercept, scaled by the sample's own domain looseness and PMD fraction, and read per sample against that curve rather than against a control group or another donor's measured rate — with the cell's own enzymatic response read from the atlas and flagged, never silently assumed, when it is missing.

**In power-system terms.** *mis-operations against the expected rate* (no counterpart; analogy)

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [De novo selectivity D](HB_6_everything_iamcell_reports.md#res-bare-side-d); [Loose share used](HB_6_everything_iamcell_reports.md#res-bare-side-l); [Unmethylated-side bins](HB_6_everything_iamcell_reports.md#res-bare-side-bare-bins); [Unmethylated-side line](HB_6_everything_iamcell_reports.md#res-bare-side-bare-line); [Depth dilution of the counted looseness](HB_6_everything_iamcell_reports.md#res-bare-side-dilution); [The law's drive](HB_6_everything_iamcell_reports.md#res-bare-side-drive-law); [Drive slope](HB_6_everything_iamcell_reports.md#res-bare-side-drive-slope); [Eraser's share](HB_6_everything_iamcell_reports.md#res-bare-side-eraser-share); [Held-side amount on the law](HB_6_everything_iamcell_reports.md#res-bare-side-held-amount-on-law); [Held-side bins](HB_6_everything_iamcell_reports.md#res-bare-side-held-bins); [Response of the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side-kappa); [ln D](HB_6_everything_iamcell_reports.md#res-bare-side-lnd); [lnD counting se](HB_6_everything_iamcell_reports.md#res-bare-side-lnd-counting-se); [lnD less nb](HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb); [lnD less nb law](HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb-law); [Unmethylated-side amount n_b](HB_6_everything_iamcell_reports.md#res-bare-side-n-b); [Held-side amount n_h](HB_6_everything_iamcell_reports.md#res-bare-side-n-h); [De novo reading (unmethylated side)](HB_6_everything_iamcell_reports.md#res-bare-side-score); [Stray power t](HB_6_everything_iamcell_reports.md#res-bare-side-t); [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere); [Sphere on the unmethylated side](HB_6_everything_iamcell_reports.md#res-law-sphere-bare-side); [Gains at unmethylated sites (measured)](HB_6_everything_iamcell_reports.md#res-maintenance-count-gain-err).

**Credit.** de novo efficiency E_d (Riggs/Laird)

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** Stray rates are small, so depth and bisulfite non-conversion (which reads as false methylation at bare CpGs) dominate the reading; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-e01"></a>
### Normalized methylation entropy at cell-identity CpGs

**Basis:** DERIVED

**Read against.** DERIVED: Expected entropy e_i derived from law's level weighted by Deconvolver shares, per explain/equation.

**Question.** At the CpGs that mark a cell's identity, how much does the measured methylation entropy exceed or fall short of the entropy expected at the reference level, given the sample's deconvolved cell-type mixture?

**Purpose.** Measures methylation entropy at a cell's identity CpGs over the entropy expected at the reference level for the sample's own deconvolved cell mixture, showing whether identity sites are being written toward a coin flip.

**Equation.** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**What it does.** Methylation entropy at the CpGs that mark cell identity, over the entropy expected at the reference point for the sample's own cell mixture. Low entropy means each identity CpG sits near fully methylated or unmethylated; writing toward a coin flip raises it. The expected entropy comes from the law's level at every CpG weighted by the Deconvolver's shares; on main the code still reads the older atlas levels, and the law's levels join with the wiring edit.

**IAM's Law used.** Calls **The coin in thermal kicks** (`M`); **Upper fixed point (the full surface)** (`CEILING_EPS`).

**How it works.** stage_entropy_law.read runs once per sample after the Deconvolver. Per chromosome it reads two atlas v3 layers for the cells the Deconvolver found: law_level, the law's level at every CpG for each cell (from M and the cell's layout), and cls, each cell's class (held, unmethylated or loose). Each CpG's expected level is e_i = sum_c s_c level_c,i at the sample's own shares; at CpGs a cell holds, the per-call level is 1 - q with q = EPS_LAB(1 - level), as the Law Sphere does. CpGs with at least two calls and no pile-up enter. The observed entropy is H_i = h2(k_i/n_i) in bits; the law's expected entropy E_i is the exact binomial expectation of h2(k/n_i) at e_i and the CpG's own depth n_i. Identity CpGs are those held in every found cell or unmethylated in every found cell. The reading is the ratio sum H / sum E over them; each found cell is also read on the CpGs where its class differs from every other found cell's. Standard errors come from ratio residuals summed per 50-CpG pixel.

**Why it is built this way.** The reference entropy is the law's, at the sample's own cells and depth, so one sample is read against a derived point rather than against control samples. Taking the exact binomial expectation at each CpG's own depth removes the counting bias of plug-in entropy (a few calls make even a fully held CpG look mixed), so 1 means the law at any depth. Identity CpGs are used because their reference level sits near a fixed point (held or unmethylated), where writing toward a coin flip shows most clearly; a CpG classed loose in some cell would mix layout with performance. Standard errors are summed per pixel because CpGs within a pixel share molecules. The gauge follows the law: 1 at the reference point, right of 1 more writing toward the full surface (every identity CpG at a coin flip, printed as ratio_at_full_surface), and the lower fixed point printed as ratio_at_floor.

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py, included with wire_checks.py) builds a synthetic atlas v3 of four cells on 40,000 CpGs and a sample drawn on the law (three cells at 0.2, 0.3 and 0.5, held CpGs at the per-call level 1 - q). Over eight independent plants it requires: identity ratio 1 and each cell's ratio 1 within their own standard errors (pooled bias and coverage at k = 2); the stage's law bits, full-surface bits and floor ratio equal to a direct enumeration with math.comb; identity CpGs planted at a coin flip read ratio_at_full_surface and headroom 0; 30% of held identity pixels at a coin flip read the enumerated ratio; retire_old removes every replaced key and no output carries a retired word.

**How to change or replicate it.** M, FLOOR, CEILING_EPS, EPS_LAB and the domain law are computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. The measurement choices are constants at the top of stage_entropy_law.py (MIN_CALLS = 2, the loose majority rule) and the set definitions inside read; the binomial expectation is expected_h. Re-run run_sample.py, wire_check_entropy.py and wire_checks.py, and the release check.

**What is new against the field.** Read-level disorder is established: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012) and the proportion of discordant reads (Landau et al. 2014), all known to depend on the methylation level itself; informME (Jenkinson et al. 2017) reports a normalized methylation entropy from an Ising model fitted to the data. This row reads per-CpG entropy against the entropy the law expects at each CpG, from M and the cell's layout mixed at the sample's own shares and depth, so the level dependence is removed by construction and the upper fixed point is derived. The result is one sample's distance from the reference point, per found cell, with no control samples.

**In power-system terms.** *Centering before taring; Per-unit readings; One observed normal operating range; Per-unit reading of each unit against its own base.* (no counterpart; analogy). This row corrects the per-site maintenance reading's expectation for a thin reference by reading both sides at a common depth. Whether it is the mix rule the primer credits with fixing the 6 % offset is not stated in this row. Every IAM score as a fraction of its cell type's reference base: reference reads 1.00 on every instrument. In the primer, one observed normal operating range is the historical (PI) range of a line or bus; on the cell side, one band per score where 95 % of reference controls are expected, with a reading outside flagged 'outside our observed normal operating range (limited reference controls)'. This row reads where the sample sits against that band. Like reading each unit in a station in per unit of its own base, so a 230 kV bus and a 13.8 kV feeder both read 1.00 pu at nominal; here every cell type reads 1.00 at its own reference base, and the meter value sits beside the per-unit value.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.3 (The upper fixed point: the full surface). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Met-A against the atlas (extras)](HB_6_everything_iamcell_reports.md#res-atlas-e); [Met-A against the atlas (arrays)](HB_6_everything_iamcell_reports.md#res-metaa-atlas); [Met-A against the atlas](HB_6_everything_iamcell_reports.md#res-metaa-atlas-a); [H ref atlas](HB_6_everything_iamcell_reports.md#res-metaa-atlas-h-ref-atlas); [Levels at identity sites](HB_6_everything_iamcell_reports.md#res-metaa-atlas-levels-at-identity); [Sensitivity per 1 % loss](HB_6_everything_iamcell_reports.md#res-metaa-atlas-shift-per-1pct-loss); [Met-A values](HB_6_everything_iamcell_reports.md#res-metaa-atlas-values); [Methylation entropy on the law](HB_6_everything_iamcell_reports.md#res-methylation-entropy); [Entropy readings beside](HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside); [Entropy per cell](HB_6_everything_iamcell_reports.md#res-methylation-entropy-each-cell); [Headroom to the full surface](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-headroom); [Level change at identity CpGs](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-level-change); [Entropy ratio on the law (the old Met-A)](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio); [Ratio at the floor](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-floor); [Ratio at the full surface (the ceiling)](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-full-surface); [Its standard error](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-se); [Shift per 1 % loss](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-sensitivity-per-1pct-loss).

**Credit.** methylation entropy (Xie et al. 2011); NME (informME)

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** The expected entropy depends on the deconvolution shares, so a cell type missing from the atlas distorts it; low depth inflates per-CpG entropy; few identity markers for a cell type make its contribution noisy.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c02"></a>
### Maintenance error rate (raw), interior lone losses on held reads

**Basis:** MEASURED

**Read against.** NONE: the counter's raw rate; [Maintenance error rate at methylated CpGs (observed over the law)](#row-c01) reads it against the law

**Question.** On reads that are predominantly methylated (maintenance-methylated, held reads), what fraction of interior CpGs flanked by two methylated calls are themselves unmethylated — i.e., what is the observed rate of isolated lost-methylation calls?

**Purpose.** The raw count behind the maintenance error reading: the observed rate of isolated unmethylated CpGs between two methylated neighbors on held molecules, which the law-based reading then divides by the law's reference error.

**Equation.** `eps = sum isolated losses / sum opportunities on held molecules (>= 80 % methylated, both neighbors marked)`

**What it does.** The raw count behind the maintenance error rate: single unmethylated CpGs between two methylated neighbors on molecules that are otherwise methylated, over the opportunities for such a loss. The law's reading divides this by the law's reference error.

**IAM's Law used.** none: this is a raw count read off sequencing data, not a computed law reading; IAM's Law (link 1d) instead supplies the predicted held-error level EPS_LAW = 0.0445379 that this measured eps is compared against

**How it works.** This row reports a raw count, not a law reading: the share of interior CpG calls that come back unmethylated on reads that are themselves overwhelmingly methylated. The counting lives in the stage that classes each sequenced molecule by line parity: a molecule with at least six called CpGs and at least 80% of them methylated is held; on a held molecule, every interior call (not at either end) is an opportunity, and an opportunity is an isolated loss when it reads unmethylated with a methylated call on each flanking CpG (a call at a CpG disrupted by a common variant is dropped as an opportunity but still counts as a neighbor). These two tallies accumulate, molecule by molecule, library-wide, into a running isolated-loss count and a running opportunity count; dividing the first by the second gives this row's number, carried in the sample record's maintenance-count entry. No law constant, no cell-type share and no domain-looseness term enters this step — it is pure counting at the single-CpG, whole-molecule, whole-sample resolution. The law's own reference point, the steady-state maintenance error IAM's Law predicts before any eraser activity (0.04454 per site in the law module, derived from the cell's coin and the slow-write rule), is a separate quantity this count is later set against.

**Why it is built this way.** Every choice here is a measurement choice, not a physical one: this row carries no derived constant. Six calls is the shortest molecule in which an isolated loss can sit with a flanking call on each side while still leaving enough calls to judge the molecule's overall methylation; fewer calls make "held" undecidable. The 80% methylation cut separates molecules that are predominantly maintained from those that are not, so an isolated loss is read against a background that is otherwise intact. Restricting the count to interior calls, not the read ends, removes the artifact class most likely to inflate it: incomplete bisulfite conversion and end-repair damage cluster at molecule termini rather than spreading evenly, so an end call would masquerade as a false isolated loss. Masking calls at common-variant CpGs keeps a polymorphism, not a true loss, out of the count while still letting it serve as a flanking neighbor. Without these rules the count would mix genuine isolated maintenance failures with conversion artifacts, end damage and genetic variation, none of which this row is meant to capture.

**How it was tested.** The planted check W6 in wire_checks.py builds its synthetic input by dividing a set of firm units' steady-state maintenance errors by their opportunities with exactly this row's own formula (sum of errors over sum of opportunities), then checks that the maintenance-error-rate reading built on top of that quantity returns 1 within two standard errors at the reference point, and its known ratio when the per-call loss is set to 1.3 times the law's steady-state maintenance error. That check exercises the same division this row performs, but as an already-given input to the downstream law comparison, not as the output of running the molecule-by-molecule counting itself — the read-once counter's molecule classification and isolated-loss rule — against a planted set of CpG call patterns with a known isolated-loss count. No planted check yet covers running that counting code directly on planted molecule lines and checking the recovered raw rate.

**How to change or replicate it.** The six-call minimum, the 80%/20% methylation cuts, and the definition of an isolated loss (an interior call, variant-masked CpGs dropped as opportunities but kept as neighbors) are measurement-definition parameters set in stage_q2_selfref.py's accumulator and its counting functions, not law inputs, so they are changed there directly and never in the generated law module stage_law_constants.py, which carries no measurement thresholds of this kind. After any such change, the self-reference stage must be re-run on its validated input, the wire checks (wire_checks.py, including the maintenance-block check that builds its synthetic counts with this row's own division) must pass again, and the release check for the chain version in force (release_check_v3.py or release_check_v4.py, whose grand-test and end-to-end checks read this same count) must be re-run before the change ships.

**What is new against the field.** The field already counts exactly this kind of event: hairpin-bisulfite studies (Laird et al. 2004; Genereux et al. 2005; Fu et al. 2010) estimate a per-site failure-of-maintenance rate from isolated unmethylated calls on otherwise-methylated reads, and the proportion-discordant-reads style of read-level counting, credited on this row, counts discordant calls on individual reads in the same spirit. This row's raw count — isolated losses over opportunities on held molecules — is the same measurement the field already makes; it adds nothing of its own at this step. Where this instrument differs is one level downstream, not here: instead of comparing the count to a baseline fitted from data, as the hairpin-bisulfite and discordant-read literature does, a separate reading divides it by a reference steady-state maintenance error derived from the cell's ATP coin and the slow-write rule, with nothing fitted to biology. This row itself carries no such addition; it is simply the input that reading is built from.

**In power-system terms.** *The reference middle: the steady-state deviation actually held, like ACE under normal control.* (no counterpart; analogy). The the maintenance error rate instrument as a whole is compared (in its record) to loss accounting at one bus against its own expected losses. The deviation actually held under normal control, counted lost mark by lost mark. The primer's controlled-close picture is the same equation for the hold: a slow ramp burns almost nothing, and the cell's slow close keeps 21.45 restores per loss.

**Other inputs.** per-CpG methylated/unmethylated calls from bisulfite sequencing; the >=80% methylation threshold defining a held molecule; the both-neighbors-marked rule defining an isolated-loss opportunity; decoder stage_q2_selfref.py (58 entries); chain key iam_a.count.held_err

**Why it is measured, not derived.** This is the sample's own count, the measurement itself; its reference comes from the law (the maintenance error rate row).

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Steady-state maintenance error (Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-err); [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [Steady-state maintenance error per call](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-e-call); [Steady-state maintenance error per site (measured)](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err).

**Credit.** PDR (Landau 2014) nearest — read-level discordant-call counting style borrowed from the proportion-discordant-reads approach

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Incomplete bisulfite conversion and read-end (M-bias) artifacts add false isolated losses; short reads or low depth give few interior CpGs with both neighbors called.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d02"></a>
### Writer selectivity (odds against writing a unmethylated site)

**Basis:** DERIVED

**Read against.** DERIVED: ln D set by law intercept E_law+1+n_b, read through sample at l*=1/e per equation.

**Question.** Read at the law's reference held share l* = 1/e, what are the odds D that the methylation writer selects against placing a mark on a bare, unmethylated CpG rather than a held one?

**Purpose.** Reads the de novo writer's selectivity D, the odds against placing a mark on a bare CpG, from the sample's own intercept at the law's reference held share, for comparison with the value IAM's Law fixes from the coin and the cell's unmethylated-side amount.

**Equation.** `ln D(L) = E_law + 1 + n_b + ln((1 - L_ref)/(1 - L)); read per sample through l* = 1/e: ln D = a_b + n_b`

**What it does.** D is the odds with which the de novo writer (DNMT3A/B) selects against putting a mark on a CpG the cell keeps unmethylated: one paid selection step and no second check, so every such CpG carries a stray level of 1/(1 + D). The law fixes ln D at the reference looseness (E_hold + 1 plus the cell's own unmethylated-side amount n_b); the reading takes the sample's own intercept there.

**IAM's Law used.** Calls **De novo selectivity at the reference looseness** (`LND_AT_LSTAR`).

**How it works.** The writer's selectivity D is read from the sample's own unmethylated side, unit by unit, in stage_bare_side.read. Units of the Law Sphere with at least 20 calls, a counted level at or below 0.15 and gain chances are the cell's own unmethylated units; island units that every atlas cell type keeps unmethylated are set apart as the library's meter. Each unit's domain looseness x is the loose share of its neighbors within 60 units either side, corrected for depth dilution. Units are pooled in ten looseness bins; in each bin the stray rate (lone methylated calls on unmethylated molecules, meter removed) is turned into an energy with Boltzmann's two-state odds, ln((1 - s)/s). A weighted line of that energy against ln x, weighted by stray counts, gives the intercept a_b and the amount n_b. The law's reading point is the derived looseness l* = 1/e, so the output is ln D = a_b - n_b ln(l*) = a_b + n_b (LND_AT_LSTAR), with D = exp(ln D) and its counting standard error.

**Why it is built this way.** An unmethylated CpG carries one paid selection step of the de novo writer and no second check, so its stray level is 1/(1 + D); D is therefore the natural reading of the unmethylated side, in the same energy units as the methylated side. The line is read at l* = 1/e because that is the derived stationary point of the looseness term, where the law's own level is fixed at E_hold + 1 (4.0659 in the law module) before the cell's own bare amount; reading at any other looseness would mix the layout into the level. Binning by looseness keeps the domain effect out of the intercept, and removing the island meter keeps the library's false-call floor (non-conversion and sequencing error) from being read as writing. Depth dilution correction stops thin units from flattening the slope n_b, which would bias ln D through the a_b + n_b form.

**How it was tested.** The planted check W4 in wire_checks.py builds a record at the law's own D (bare amount from the cell's own kappa) and requires the bare-side score to read 0 in ln D and 1 as a ratio, and +0.2 when ln D is lowered by 0.2. The planted check W6 draws stray writing at the law's stray level STRAY_DOMAIN(x, L, kappa) in five blocks of fixed looseness, runs stage_bare_side.read on the counts, and requires the bare score D_law / D to read 1 within two standard errors with the cell's own kappa. W_ENTROPY leg (i) recomputes ln D from the law's own dictionary when it checks the restore balance. No check plants a known D directly into the binning and line fit alone; the line fit is exercised only through W6.

**How to change or replicate it.** The constants (E_hold + 1) and l* are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun. The measurement choices live in stage_bare_side.py: the looseness bins BX, the reach REACH, the unit filters inside read (20 calls, level at most 0.15, at least 20 strays per bin, at least three bins), the weighting in _wfit and the counting error in _counting_se_lnD. The meter set comes from stage_entropy_law.never_marked_islands. After a change, run_sample.py is rerun for the bare-side stage, then wire_checks.py W4 and W6 and wire_check_entropy.py, and the release check.

**What is new against the field.** The field estimates de novo methylation rates at unmethylated CpGs from hairpin-bisulfite data: about 0.05 per site per generation in partially methylated islands (Riggs and colleagues, as cited by Laird et al. 2004) and a daughter-strand de novo rate near 0.07 after conversion correction (Fu et al. 2010); the row's credit also notes the field's measured range of DNMT1's preference for hemimethylated over unmethylated DNA. These are rates measured against data. This row reads the writer's selection odds from one ordinary whole-genome bisulfite sample, with no hairpin protocol, in energy units, at the law's derived reading point l* = 1/e and with the library's false-call floor removed, so the value can be set directly beside the law's own D for that sample.

**In power-system terms.** *relay security (odds against a false trip)* (same job). A relay's security is its ability not to operate when it should not. The writer's selectivity D is the odds against placing a mark on a site that should stay unmethylated, read from the sample and set beside the value the law fixes from the coin.

**Other inputs.** the sample's observed intercept; n_b, the unmethylated-side amount

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [De novo selectivity D](HB_6_everything_iamcell_reports.md#res-bare-side-d); [Stray writing at never-marked islands](HB_6_everything_iamcell_reports.md#res-never-marked-islands); [Islands meter beside](HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside).

**Credit.** DNMT1 hemi- vs unmethylated preference (field reference: 80-fold on average, 29 to >300 by flanking sequence; Adam et al., Nucleic Acids Res. 51, 6622 (2023))

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** The intercept rests on rare stray calls, so low depth and non-conversion move it; the unmethylated-side amount must be available for the cell type read.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-e02"></a>
### Methylation entropy ratio by genomic compartment

**Basis:** DERIVED

**Read against.** DERIVED: Ratio compared against each compartment's own baseline/reference entropy level, i.e. law-derived expectation, per chain description.

**Question.** How does the methylation entropy ratio compare to its own reference level separately within identity-defining CpGs, CpG islands, domains (PMDs), and the rest of the genome?

**Purpose.** Splits the methylation entropy ratio by compartment (identity CpGs, CpG islands, PMDs, the rest of the genome), so a reader can see where in the genome the writing toward a coin flip is concentrated.

**Equation.** `the entropy ratio by compartment: identity, islands, domains, rest`  
*Symbols:* H_observed(c) = measured methylation entropy (epipolymorphism of read-level CpG patterns) within compartment c; H_reference(c) = that compartment's own reference entropy level; c = genomic compartment class: identity CpGs, CpG islands, domains (PMDs), or the remaining genome

**What it does.** Methylation entropy measures how close the methylation states are to a coin flip across sequencing reads at a locus, capturing epipolymorphism rather than a single average level. Taking this ratio separately for identity sites, CpG islands, domains (PMDs), and the rest of the genome shows whether maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, and TET demethylation leave distinct entropy signatures by compartment, since each compartment carries its own baseline looseness.

**IAM's Law used.** none: the input marks this explicitly as 'not a law reading' - it is a measured per-compartment entropy ratio built from the atlas/genome annotation and bisulfite sequencing counts (stage_metaa_atlas.py), not a value computed from the law functions

**How it works.** The function reads, per chromosome, the atlas v3's precomputed law_level layer (each CpG's law level per cell, built upstream from M and the cell's layout) and its class layer (held, unmethylated, or loose per cell), with the sample's per-CpG counts and the Deconvolver's shares. At held CpGs the law level is converted to a per-call loss using the law's steady-state maintenance error as the atlas laboratory reads it (EPS_LAB); the per-cell levels are then mixed by the sample's own shares into one expected level e per CpG. Observed entropy H = h2(k/n) is read from that CpG's calls; the law's expected entropy E is the exact binomial sum of h2(k/n) over every possible count at e and the CpG's own depth, and likewise at the upper fixed point (CEILING_EPS, the full surface) and, for identity CpGs, the lower fixed point (FLOOR). CpGs with fewer than two calls or in a pile-up are dropped, then sorted into five compartments: held and unmethylated identity CpGs, CpG islands, partially methylated domains (loose, by share-weighted majority class), and the rest. Each compartment sums H, E, the full-surface entropy and the expected entropy after a 1 % loss at held CpGs, and reports ratio = sum H / sum E, headroom, sensitivity, and level change, each with a standard error built from residuals grouped by pixel.

**Why it is built this way.** Normalizing to the exact binomial expectation at each CpG's own call depth, rather than to a plug-in or pooled compartment mean, is a measurement choice forced by binomial counting: entropy computed from few calls is biased toward the extremes (0 or 1), so shallow-depth compartments would otherwise read falsely low or high relative to well-covered ones for reasons of coverage alone, not biology. Splitting the ratio by compartment is a measurement choice too: maintenance methylation, de novo writing and erasure act with different strength in different genomic contexts, so a single genome-wide ratio can average an excess in one compartment against a deficit in another and show nothing; reading identity CpGs, islands, partially methylated domains and the rest separately lets a change too weak to show genome-wide appear where it occurs. The upper fixed point used for headroom (CEILING_EPS, every identity site at a coin flip) is set by the law, not fitted; grouping ratio-estimator residuals by pixel rather than by CpG is required because CpGs on one pixel share molecules, so their counting errors are correlated and an ungrouped standard error would understate the true uncertainty.

**How it was tested.** The planted check is W_ENTROPY in wire_check_entropy.py. It plants a synthetic atlas v3 sample with islands, 50-CpG pixels at five fixed domain-looseness blocks, and loose/held/unmethylated classes per cell, read at the law's own levels with known departures. Bar (a) checks that, planted directly on the law, every entry of by_compartment reads status OK with ratio 1 and level_change 0 within its own standard error (read at wire_check_entropy.py line 103, iterating comp = R0['by_compartment']). Bar (f) plants loose domains 0.1 below the law and checks that the 'partially methylated domains (loose)' entry's level_change reads -0.1 (wire_check_entropy.py line 127). Both bars are judged statistically, pooled over independent plants, with pooled mean z within 2/sqrt(count) of 0 and coverage |z| <= 2 at or above 95.45% - 2 SE. The check exercises every key of by_compartment through bar (a)'s null plant, but only the loose/PMD compartment carries its own distinct planted departure. No planted check yet covers a distinct departure for the islands or rest compartments individually. The law's constants are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** The law constants used here (CEILING_EPS, FLOOR, and ATLAS_TERM_LAW's effect via EPS_LAB) live in stage_law_constants.py, computed from the law's measured inputs. Changes are made there and the chain's checks are rerun; the module is not hand-edited directly. The per-CpG expected level this row reads (law_level) is built upstream of this file from the law at each CpG's domain looseness and the cell's layout; a change to that build must be re-run before this stage sees it. Changes to which CpGs count as identity, island, PMD, or rest, to the minimum-call floor (MIN_CALLS), the loss step used for sensitivity (LOSS_STEP), or the loose-domain majority threshold (MAJORITY) are made in stage_entropy_law.py, inside the read function and the _Set class. After any such change, wire_check_entropy.py (W_ENTROPY) and the full wire_checks.py suite are rerun, then the relevant release check (release_check_v3.py or release_check_v4.py) is run, since this row is released as an instrument reading.

**What is new against the field.** Methylation entropy and read-level epipolymorphism by locus are established (Xie et al. 2011; Landan et al. 2012), as is reading an entropy or energy landscape from whole-genome bisulfite data with region-level structure (informME, Jenkinson et al. 2017), whose energies are fitted Ising parameters rather than derived from a physical coin. This row's difference is narrower than the row's own text claims: contrary to its 'not a law reading' description, the reference level it divides by is the atlas v3's law_level, itself built from the physically derived law (M, the ATP coin) at each CpG's own domain looseness and the cell's layout, not a fitted or empirical compartment mean. What is genuinely added is comparing observed entropy to the exact binomial expectation of entropy at that same level and the CpG's own call depth (removing a depth-driven bias before comparing compartments), reported separately for held and unmethylated identity CpGs, islands, partially methylated domains and the rest in one consistent read, each with a pixel-grouped standard error.

**In power-system terms.** *a per-unit reading broken out by zone* (same job). One per-unit reading is reported separately for each zone of the system, so the operator sees where the departure is concentrated. The entropy ratio is reported for identity CpGs, islands, domains and the rest of the genome, showing where writing toward the coin flip sits.

**Other inputs.** genomic compartment annotation (identity sites, CpG islands, domains/PMDs, rest) from the atlas; read-level bisulfite sequencing CpG calls; entropy formula eq:meanH (p6_03)

**What it produces.** [Methylation entropy on the law](HB_6_everything_iamcell_reports.md#res-methylation-entropy); [Entropy readings beside](HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside); [Entropy by compartment](HB_6_everything_iamcell_reports.md#res-methylation-entropy-by-compartment).

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** Compartment annotation comes from the atlas, so compartments with few covered CpGs at low depth give unstable ratios; array data cover islands far better than PMDs.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d03"></a>
### De novo methylation rate on IAM's Law (D_law / D, with its operating range)

**Basis:** DERIVED

**Read against.** DERIVED: Compared to law-predicted LND_LAW reference ln D for cell type's loose share, scaled by combined noise.

**Question.** How far is a sample's de novo (stray) methylation from the level IAM's Law gives for its cell type's loose share, as a ratio with its operating range?

**Purpose.** Scores how many standard deviations a sample's de novo selectivity (ln D) sits from the law's reference ln D for its cell type's loose share; positive means more stray writing than the reference point, and an exceedance is a flag to re-check.

**Equation.** `score = D_law / D_sample = exp(LND_LAW(n_b, L, L_ref) - ln D_sample) (1 = the law; above 1 = more stray writing); exceedance when |ln score| > OPERATING_HALFWIDTH(counting se, SD_PERSON_LND_BARE) = 2 sqrt(se^2 + SD^2) (k = 2)`

**What it does.** This reading scores a sample's de novo methylation — the stray CpG writing the law attributes to the writer's one-step selection error rather than to maintenance hold — against the ln D the law predicts for that cell type's own loose share. A positive score means the sample carries more stray writing (more de novo activity, e.g. DNMT3A/B-driven) than the reference level set by layout alone; the sigma denominator folds in both sequencing counting noise and the measured person-to-person spread so an exceedance can be told apart from ordinary biological variation. It matters because it separates true excess de novo writing from the spread that any population of samples shows around the law's reference.

**IAM's Law used.** Calls **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`); **The law's de novo selectivity for a sample** (`LND_LAW`); **Shift of selectivity with PMD fraction** (`LND_SHIFT`).

**How it works.** stage_bare_side.score takes the sample's ln D (its bare line read at l* = 1/e, from stage_bare_side.read) and builds the law's ln D for the same sample: LND_LAW(n_b_law, L, L_ref) = LND_LEVEL + n_b_law + ln((1 - L_ref)/(1 - L)), with n_b_law = NB_BARE(kappa, L) = kappa Q_cell (1 - L). Here L is the sample's PMD fraction, L_ref the cell type's layout loose share and kappa the cell's own response, both read from the atlas v3 dictionary (KAPPA_POOLED only when the cell has none, flagged). The difference d = ln D_law - ln D is the reading in ln units; the score is D_law / D = exp(d): 1 at the law, right of 1 more stray writing. The operating half-width is OPERATING_HALFWIDTH(counting se, SD_PERSON_LND_BARE) at k = 2, and the state is inside, exceedance above or exceedance below. Each looseness bin is also listed against LND_DOMAIN at its own looseness.

**Why it is built this way.** The law fixes D for this sample from M and the cell's layout: the level E_hold + 1 at l*, the bare amount kappa Q_cell (1 - L) and the layout shift ln((1 - L_ref)/(1 - L)), whose coefficient 1 is derived from one coin budget over the held share. Using the sample's own L and the cell's own kappa means a looser sample or a cell with a different eraser balance is not mistaken for extra writing. The ratio D_law / D puts the reading on the gauge: 1 is the law's reference point and right of 1 is more writing toward the full surface. The operating range has two parts: counting error, derived from the sample's own stray counts, and the person-to-person width of ln D, measured once across purified donors; without both, a sampling fluctuation or ordinary person-to-person variation would be read as an exceedance.

**How it was tested.** The planted check W4 in wire_checks.py plants a record at the law's own D (bare amount from the cell's own kappa) and requires 0 in ln D and a score of 1, then lowers ln D by 0.2 and requires +0.2; a layout given without kappa must take KAPPA_POOLED and be flagged. The planted check W6 plants strays at STRAY_DOMAIN(x, L, kappa) with a synthetic dictionary kappa and requires D_law / D to read 1 within two standard errors with the cell's own kappa, and a cell without kappa to take the pooled value with its flag.

**How to change or replicate it.** LND_LEVEL, NB_BARE, LND_LAW, LND_SHIFT and OPERATING_HALFWIDTH are law constants, and KAPPA_POOLED and SD_PERSON_LND_BARE are measured inputs; these are computed in stage_law_constants.py, and changes are made there, after which the chain's checks are rerun. The layout (L_ref, kappa) comes from the atlas v3 dictionary through stage_bare_side.layout; a new atlas release changes it. The score's assembly, flags and states are in stage_bare_side.score. Re-run the bare-side stage through run_sample.py, wire_checks.py W4 and W6, wire_check_entropy.py (the restore balance reads this score) and the release check.

**What is new against the field.** The field measures de novo methylation rates from hairpin data (Laird et al. 2004, citing Riggs and colleagues; Fu et al. 2010) and finds island hypermethylation in cancer by comparing tumors with control samples (CpG island methylator phenotype, Toyota et al. 1999). In both, the reference is data. This row computes the expected de novo selectivity for this sample from the law, at its own PMD fraction and its cell type's layout, and reports one sample's distance from that reference point with a stated operating range, without any control group. A reading right of 1 is more writing than the law gives; the cell keeps its identity.

**In power-system terms.** *mis-operation exceedance alarm, in standard deviations* (same job). A relay class whose false-operation rate runs above expectation by more than its uncertainty is flagged for review. The de novo score gives how many standard deviations the sample's selectivity sits from the law's value at its loose share; positive means more stray writing, and an exceedance is a flag to re-check, not a diagnosis.

**Other inputs.** n_b, the unmethylated-side amount; L, the sample's PMD fraction (loose share); L_ref, the cell type's own layout PMD fraction (atlas dictionary)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.11 (D rises with the cell's loose share: one coin budget). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [De novo reading (unmethylated side)](HB_6_everything_iamcell_reports.md#res-bare-side-score).

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** Counting noise from rare stray calls dominates at low depth; bisulfite non-conversion inflates stray writing and pushes the score positive.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-e03"></a>
### Distance to maximum entropy (headroom)

**Basis:** DERIVED

**Read against.** DERIVED: Headroom scales measured entropy against law-given ceiling and reference entropy level (H_ref) from IAM's Law.

**Question.** How much of the distance to the maximum possible methylation entropy — every CpG site at a coin flip — still separates a site's (or domain's, or deconvolved cell type's) measured entropy from the law-given reference level?

**Purpose.** Measures headroom: how much of the distance from the law-given reference entropy to the coin-flip ceiling (1 bit per CpG) is still left for a site, a domain, or a deconvolved cell component.

**Equation.** `headroom = (H_max - H_read) / (H_max - H_ref), H_max = 1 bit per site`

**What it does.** Methylation entropy reports how mixed a CpG site's methylation pattern is across sequencing reads — this is the field's borrowed use of information theory's measure of uncertainty (Shannon entropy, Claude Shannon, 1948) — reaching its peak of 1 bit per site only when methylated and unmethylated reads are equally likely, the coin-flip condition IAM's Law marks as the full surface, the system-collapse boundary. Headroom tells a reviewer how far a site, a domain, or a deconvolved plasma cell-type component still sits below that ceiling, scaled against the law's own reference level rather than a control-sample average, so distance-to-collapse is read off the law instead of inferred by comparison.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The row reads, at each CpG the atlas v3 classes as an identity site (held in every found cell, or unmethylated in every found cell), both the sample's own observed entropy and the law's expected entropy, and reports the gap to the coin-flip ceiling as headroom. Per CpG, the atlas's law_level layer supplies each found cell's law level (built upstream from the law's held and stray levels at each CpG's domain looseness) blended by the Deconvolver's shares (e_i = sum_c s_c * level_c,i), with held CpGs' per-call level corrected by the atlas laboratory's term the same way the Law Sphere's expected point is. Shannon's binary entropy h2(p) is read at the sample's own calls and methylated counts (H_i); its law-given expectation (E_i) is the exact binomial sum over every possible call count at e_i, together with the same expectation at the full surface (CEILING_EPS, every identity site at a coin flip) and, for identity CpGs, at the lower fixed point (FLOOR). Summed per set — whole sample, each region compartment (CpG islands, loose domains, the rest), and each found cell — ratio = sum H / sum E and headroom = (sum Emax - sum H) / (sum Emax - sum E), with standard errors from residuals summed per pixel, since CpGs sharing a pixel share molecules.

**Why it is built this way.** The ceiling at 1 bit per site is not fitted: it is the entropy of a coin flip, which the law identifies with CEILING_EPS = 1/2, the full surface where every identity site has lost its distinguishing hold or bareness — the physics sets where maximum disorder sits, not a chosen cutoff. The reference entropy E is computed by exact binomial enumeration over the sample's own call count, not a smooth approximation, because the plug-in entropy estimator h2(k/n) is a nonlinear, biased function of a binomial count at low depth; enumerating every k at the CpG's own n keeps that depth-dependent bias inside the reference rather than letting it leak into headroom as a spurious shift. Standard errors are built from residuals summed per pixel, not per CpG, because CpGs on the same pixel share molecules (the same reads), so treating their counting noise as independent would understate the true uncertainty — a ratio-estimator (delta-method) form on pixel sums carries that structure correctly. Headroom is scaled against the law's own reference entropy rather than a cross-sample control average, so a reviewer reads distance-to-collapse off a derived level, not an empirical cohort mean; without that anchor the same entropy value could not be told apart from ordinary person-to-person spread.

**How it was tested.** The planted check W_ENTROPY in wire_check_entropy.py exercises this row's output directly: plant (a) draws a synthetic sample exactly on the law's own mixed level at identity CpGs and requires the identity block's headroom to read 1 within 2 standard errors (together with ratio 1); plant (c) sets every identity CpG to a coin flip (CEILING_EPS) and requires headroom to read 0 within 2 standard errors, with ratio equal to the set's own ratio_at_full_surface. A further deterministic part of the same check compares bits_law, bits_full_surface and the floor and sensitivity readings against a direct enumeration computed independently of the stage's grouped binomial tables, to a stated tolerance. These are pooled over independent seeded plants and judged by z-scores recorded for 'headroom' and 'ceiling_headroom' in the check's own pooled bias and coverage bars. The by_compartment headroom values are not separately asserted beyond their constituent ratio and level_change checks in plant (a); that part is exercised only indirectly.

**How to change or replicate it.** Any change to the law constants this row depends on (M, EPS_LAW, CEILING_EPS, FLOOR, and the atlas laboratory term) is made at the law's measured inputs in stage_law_constants.py, never by hand-editing that file directly; afterward, the stage, the wire checks and the release check must all be rerun so the refused-module guard sees a module that matches the constants. A change to how a CpG's per-call level is built from domain looseness and loose share (EPS_DOMAIN, STRAY_DOMAIN) belongs in the builder that writes the law_level layer upstream of this stage, not in stage_entropy_law.py, since this stage only reads that layer. A change to the entropy mechanics themselves — which calls qualify (MIN_CALLS), the loss step used for sensitivity (LOSS_STEP), which CpGs count as loose (MAJORITY), or the headroom formula — belongs in stage_entropy_law.py's read and _Set.result. After any such change, rerun stage_entropy_law.py's call site in run_sample.py, wire_check_entropy.py (W_ENTROPY) and its host wire_checks.py, and the applicable release check (release_check_v3.py or v4), since the methylation_entropy block feeds the report.

**What is new against the field.** The field already reports methylation entropy per CpG (Xie et al. 2011) and read-level disorder measures such as epipolymorphism (Landan et al. 2012); informME (Jenkinson et al. 2017) already reads an energy landscape and entropy from WGBS, but its energies are fitted one-dimensional Ising parameters estimated from the data, not derived from a physical coin and temperature. This row keeps Shannon's 1 bit per site as the ceiling (credited to Shannon 1948) but replaces the reference a sample's entropy is read against: instead of a fitted landscape or a control cohort's mean, the reference entropy comes from IAM's Law's own steady-state maintenance error and stray level at each CpG's domain looseness, computed by exact enumeration at the sample's own depth, and headroom reports the fraction of the law-to-ceiling distance that remains — for a single site, a region family, or one deconvolved cell-type component, rather than for a difference between two groups of samples.

**In power-system terms.** *Margin to the limit in per unit of the reference margin.* (analogy). Like the remaining margin to a limit, in per unit of the normal margin: 1.00 at reference and falling toward zero as the limit is reached. A meter offset shows up in the margin too, so the meter is centered first rather than the band widened. Like the remaining margin to a limit, in per unit of the normal margin: 1.00 at reference and falling as the limit is approached; here the islands read 1.00945.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Methylation entropy on the law](HB_6_everything_iamcell_reports.md#res-methylation-entropy); [Entropy readings beside](HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside); [Headroom to the full surface](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-headroom).

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** Low depth inflates measured entropy and shrinks apparent headroom; for a deconvolved component, a cell type missing from the atlas or weak deconvolution misassigns entropy; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c04"></a>
### Retention energy per methylated CpG

**Basis:** DERIVED

**Read against.** DERIVED: Reference 3.066 kT comes from M, a law-sphere derived constant, not calibration/control.

**Question.** How much energy, in kT, holds one methylated CpG in its methylated state against thermal kicks?

**Purpose.** Expresses the sample's maintenance error as the energy, in kT, holding each methylated CpG, for direct comparison with the maintained hold IAM's Law derives from one ATP coin.

**Equation.** `E_hold,read = kT ln((1 - eps)/eps)`

**What it does.** The sample's maintenance error read as energy: E = kT ln((1 - eps)/eps). The law's reference is the maintained hold, 3.066 kT, derived from M; the reading shows how much the sample's methylated CpGs actually hold. This is the cell's form of Landauer's question, how much a kept bit costs.

**IAM's Law used.** Calls **Retention energy from an observed error** (`E_OF_EPS`).

**How it works.** It reads the sample's own steady-state maintenance error — the share of interior calls on qualifying held molecules that come back unmethylated (err over opp, from the molecule counter or the atlas v3 pixel counts in reading_v3), at CpG, unit (island or 50-CpG block), region or whole-sample resolution, in the sample's own cell shares. From that steady-state maintenance error h it forms the odds held over lost, (1 - h)/h, and takes the natural log: kicks_held = ln((1 - h)/h), in kT — the same equation as the law module's function for energy from an observed error, ln((1 - eps)/eps), though the stage code writes it inline rather than calling that function by name. The per-unit or per-pixel value is carried as the layer kicks_held; the whole-sample and per-region values sit under the record's whole and jobs blocks, pooling err and opp across the set before the ratio and the log, with pile-up units masked out first. Beside it the stage prints the law's own reference energy, the maintained hold, derived as ln(G_OVER_F) from one ATP's drive M, so the sample's reading and the law's reference are reported on the same kT scale.

**Why it is built this way.** Energy, not a bare error rate, is the quantity the law derives (the maintained hold, from M alone through the slow-write rule), so a sample's reading must land on the same footing to be compared against it directly. This follows from physics, not from a free measurement choice: under a two-state picture, a held mark's retention is set by held-to-lost odds, and the same logarithmic relation that turns those odds into an energy is used both to derive the reference and to read the sample. Reading a bare rate instead would hide this: two samples at the same error rate but a different coin size or temperature in the card would not land on a shared kT scale, and the comparison to how much a kept bit costs would not hold. Where the steady-state maintenance error is counted from is a measurement choice: only interior calls on qualifying held molecules, with depth pile-up units excluded first, so a depth artifact does not masquerade as an energy loss. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How it was tested.** The planted check W_ENTROPY in wire_check_entropy.py exercises this directly: its bar (h), retention energy, plants steady-state maintenance errors at the law's steady-state maintenance error as measured and at the law's stray level, across five blocks of fixed domain looseness, pools them through reading_v3's whole output (the call site in the entropy check's mixing helper), and checks that the resulting whole-sample retention energy equals the law's own reference energy, with the law's energy also required inside at least 95.4% minus 2 standard errors of the pixel-level bands, pooled over independent plants at k = 2. The checks W3, W6 and the sphere-globe check W_SPHERE exercise the same reading_v3 call path and check the held-error ratio itself against brute-force and exact-expectation answers, which this energy reading is built from, but none of them checks the energy value by name. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** A change to the reference energy itself (the maintained hold, M, or the odds it is built from) is a change to a law input—the ATP free energy, the cell temperature, or the Boltzmann or Avogadro constants—made where the law's constants are computed from the law's measured inputs, in stage_law_constants.py, not by hand there directly; the chain's physics audit rejects that file if it differs from the computed values. A change to how the sample's own reading is formed, for instance calling the law module's energy-from-error function explicitly instead of the inline logarithm of the odds in reading() and reading_v3(), is a change in stage_law_sphere.py, in those two functions. Either kind of change must be followed by rerunning wire_checks.py (which plants steady-state maintenance errors for the law and exact-expectation check), the sphere-globe wiring check, and wire_check_entropy.py's retention-energy bar, since all of them read reading() or reading_v3() on planted inputs with a known steady-state maintenance error, and then the checks that carry the Law Sphere section through a full run.

**What is new against the field.** The field already reads methylation in energetic terms: Landauer's bound (Landauer 1961) gives the generic cost of a held bit, and Sanchez and Mackenzie (2016 PLoS One; 2023 Scientific Reports) apply the k_B T ln2 Landauer bound directly to cytosine methylation changes — credit both. informME (Jenkinson et al. 2017, Nature Genetics) already reports an energy landscape and entropy from whole-genome bisulfite data, but its energies are Ising parameters fitted to each dataset, not derived from a physical coin. This row's reading instead reports the energy of an observed error with exactly the same logarithmic form used to derive the law's own reference energy — applied once to one ATP's drive through the slow-write rule, giving the reference with nothing fitted, and again to the sample's own steady-state maintenance error — so sample and reference sit on one derived kT scale rather than a fitted landscape or a generic bound, reported per CpG, per unit, per region and whole-sample.

**In power-system terms.** *ELI the ICE man: C (capacitor)* (analogy). Capacitor: current leads voltage. In the cell, the held record stores the potential, and the restore flow arrives before the mark is held again; kicks held is the energy holding each mark (law 3.07 kT).

**Other inputs.** the sample's observed maintenance error

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Each region's angle over its floor](HB_6_everything_iamcell_reports.md#res-globe-regions-regions); [Retention energy (kicks held), kT](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-kicks-held); [Maintenance error rate (whole sample)](HB_6_everything_iamcell_reports.md#res-maintenance); [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where).

**Credit.** Landauer's bound (energy per bit), Landauer 1961

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Because the reading is a logarithm of the error, any false isolated losses from incomplete conversion or read-end artifacts lower the apparent hold energy.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d04"></a>
### Response of the unmethylated side to domain looseness (kappa)

**Basis:** DERIVED

**Read against.** DERIVED: kappa=(1-e)+t combines law-derived shares e,t from EPS_DOMAIN/STRAY_DOMAIN law pieces.

**Question.** How strongly does a cell's de novo selectivity at unmethylated CpGs answer the looseness of their domains?

**Purpose.** Gives kappa, how strongly de novo selectivity at unmethylated CpGs responds to domain looseness, the term through which the law's stray level changes along the domain architecture.

**Equation.** `kappa = (1 - e) + t`  
*Symbols:* e: the TET share of maintenance losses; t: the strays' traffic power (how strongly de novo strays cluster near losses)

**What it does.** kappa sets how the law's stray level changes with domain looseness at the unmethylated side: n_b = kappa Q_cell (1 - L). Its form is derived (one coin budget shared between losses erased by TET and strays written near them); the two shares e and t are read in each sample.

**IAM's Law used.** Calls **Response of the unmethylated side** (`KAPPA_OF`); **Unmethylated-side amount** (`NB_BARE`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** This row reads kappa, the response of a cell's unmethylated side to the looseness of the domains around it, and carries it through three law pieces. Per named cell, stage_bare_side.layout opens the atlas v3 dictionary and takes that cell's own kappa; a cell with none in the dictionary takes the law module's pooled value and is flagged kappa_pooled. stage_bare_side.score then feeds kappa, together with the sample's loose share L, into NB_BARE (kappa times the restore balance times (1 - L)) to get the law's bare-side amount, and into LND_LAW/LND_SHIFT to get the law's writer's selection step ln D at the sample's own layout; the ratio of this law value to the sample's own measured ln D (from its bare line fit) is the bare score, read against an operating half-width built from the sample's counting error and the law module's person-to-person width in ln D. STRAY_DOMAIN(x, L, kappa) uses the same kappa to give the reference stray level at one CpG of domain looseness x, used both in stage_percell_law's per-cell scoring at unique runs and in stage_lawprint's type-level comparison (LND_DOMAIN). Output: kappa, its source and pooled flag, the bare score, and per-bin comparisons.

**Why it is built this way.** kappa's form, (1 - e) + t, is set by the law's link 3: one coin budget at a bare CpG is shared between losses erased by TET (share e) and strays written near those losses (traffic t), so the two terms must sum against a fixed budget rather than be fitted freely - a physics constraint from the law's chain, not a free choice. Which value of e and t a given cell type carries, though, is a measurement: it is read from that cell's own bare-side counts. Falling back to the pooled value when a cell type has no kappa of its own is a measurement choice to keep a sample readable rather than refuse it outright, but it is always flagged, because a pooled stand-in can hide a real difference in TET activity or stray traffic between cell types; using it silently, or using one global kappa for every cell type, would make the bare score mistake a cell-type difference in writing behavior for a property of the sample itself. Reading against an operating half-width built from the law module's own measured person-to-person width, rather than a fixed tolerance, keeps the exceedance call tied to a measured range of between-person variation.

**How it was tested.** Check W4 in wire_checks.py targets stage_bare_side.score directly: it plants a record at the law's own D with the cell's own kappa and checks the score reads 1, that lowering ln D by 0.2 moves the score to the matching ratio, and that a layout given with no kappa falls back to the pooled value in stage_law_constants.py and is flagged. Check W6 in wire_checks.py plants firm and bare units with a cell's own kappa (0.60, not pooled) and checks the bare score reads 1 within its own counting error, and separately checks a cell absent from the dictionary takes the pooled value, flagged. W2 in wire_checks.py exercises the same STRAY_DOMAIN/EPS_DOMAIN calls with two cells' own kappa values (0.70, 0.90) feeding stage_percell_law's per-cell scoring. W_LAWPRINT in wire_checks.py exercises kappa inside stage_lawprint's type-point comparison. No check calls the KAPPA_OF function in stage_law_constants.py itself; no planted check yet covers that use.

**How to change or replicate it.** The pooled stand-in value, used when a cell type has no kappa of its own, is a measured input computed into stage_law_constants.py; to change it, update the measured input and recompute stage_law_constants.py, then rerun the chain's checks — the physics audit will reject a module that differs from the recomputed values.

A given cell type's own kappa lives in the atlas v3 dictionary (tier0/dictionary.json), which is atlas data, not code; updating a cell type's own kappa means editing that dictionary entry and rebuilding the atlas, after which stage_bare_side.layout, stage_bare_side.score, stage_percell_law.cell_params and stage_lawprint.type_points/cell_numbers all pick it up automatically.

If the estimation recipe for kappa itself (the bare-line fit, active demethylation (TET)-share back-solve) changes, edit stage_bare_side.py's read and score functions, then rerun wire_checks.py (W4, W6, W2) and the applicable release check (release_check_v3.py or release_check_v4.py) before shipping.

**What is new against the field.** The field already estimates per-site maintenance and de novo methylation rates from data - hairpin-bisulfite work (Laird et al. 2004; Genereux et al. 2005; Fu et al. 2010) measures maintenance efficiency and de novo failure rates directly against observed strand pairs, with no derived physical reference to compare to. This row's kappa is instead a response coefficient in a form set by the law's link 3 (one coin budget shared between TET erasure and nearby stray traffic), used to build a predicted stray level, STRAY_DOMAIN, that changes with a CpG's own domain looseness and the cell's loose share. A sample's own measured de novo line is then read as a ratio to that predicted level, at the sample's own layout, rather than reported as a bare rate on its own; and where a cell type's own kappa is thin or missing, the chain substitutes a flagged pooled value rather than silently dropping the reading.

**In power-system terms.** *sensitivity factor (how the false-operation rate moves with loading)* (same job). A sensitivity factor says how much one quantity moves for a unit change in another. Kappa says how strongly selectivity at unmethylated CpGs responds to domain looseness, the term through which the law's stray level changes along the domain architecture.

**Other inputs.** e, the TET share of losses (read in the sample); t, the strays' traffic (read in the sample); x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.12 (Link 3: how the unwritten side answers its domain); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [Response of the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side-kappa).

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** kappa is assembled from the TET share and stray traffic, both read in the sample, so thin stray counts at low depth make it noisy; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-e04"></a>
### Sensitivity: entropy shift per 1 % methylation loss

**Basis:** DERIVED

**Read against.** DERIVED: the law's entropy at the law levels, and with 1 % loss: dE/deps of the law

**Question.** For a 1 percentage-point loss of methylation, how much does the methylation entropy ratio move?

**Purpose.** A conversion factor that translates a movement of the entropy ratio into percentage points of methylation loss, linking the entropy axis to the methylation-level axis used elsewhere.

**Equation.** `d(entropy ratio) / d(1 % loss)`  
*Symbols:* entropy ratio = measured methylation entropy (how mixed the CpG methylation states are, epipolymorphism) expressed as a ratio to its reference level; %loss = percentage-point drop in methylation level across the sample set; shift_per_1pct_loss = local slope relating the two

**What it does.** This tells the reviewer how reactive the methylation entropy reading is to methylation loss: a given movement in entropy ratio can be translated back into how many percentage points of methylation (maintenance by DNMT1, loss toward PMDs) were lost. It is a conversion factor between the entropy axis and the %-methylation axis used elsewhere in the instrument, not a biological rate constant.

**IAM's Law used.** none: the row is explicitly marked 'not a law reading' and 'not the law: sensitivity' - it is a slope read directly off the atlas table (stage_metaa_atlas.py, 77 entries), not a quantity produced by the law module's inputs, derived constants, or functions

**How it works.** The sensitivity is computed inside stage_entropy_law.read, on the same CpGs and calls as the entropy ratio. For every CpG on the methylated side (held in every found cell, or held in cells carrying more than half the sample's share) the law's expected level e_i is lowered by LOSS_STEP = 0.01 (one percentage point of methylation), and the exact binomial expectation of the entropy is recomputed at the CpG's own depth; unmethylated-side CpGs keep their level. The output, per set (identity CpGs, each compartment, each found cell), is (sum E_loss - sum E)/sum E: the change in the entropy ratio that a uniform 1 % loss at held CpGs would produce, at this sample's cells and depth. It is a conversion factor printed beside the ratio, not a rate.

**Why it is built this way.** The entropy ratio and the methylation level are two axes of the same record; a reader needs to know how far the ratio moves for a given loss of held methylation in this sample, because that depends on the sample's own depth and cell mixture (the binomial entropy is steep near a fully held level and flat near a coin flip). Computing it from the law's expected entropy, rather than from a table built on reference libraries, keeps it tied to the derived reference point and makes it available for any sample. One percentage point is the step because the chain quotes level changes in percentage points elsewhere (a definition, not a law value).

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py) leg (b) requires the stage's 1% loss sensitivity to equal a direct enumeration with math.comb, independent of the stage's grouped binomial tables, within an absolute 2e-5. It also requires, on a sample based on the law, that the reading itself is computed on exactly the set's CpGs. No check plants a known loss and requires the ratio to move by the printed sensitivity on real depth. No planted check yet covers this; it would plant a 1% loss at held CpGs and read the shift at k = 2.

**How to change or replicate it.** LOSS_STEP and the held-side rule (cells holding more than half the share, MAJORITY) are constants in stage_entropy_law.py; the expectation is expected_h. The levels come from the atlas v3 law_level layer and the law module (EPS_LAB, the domain law); law changes are made in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun, including run_sample.py and wire_check_entropy.py. Because the sensitivity uses the same expected entropy as the ratio, any change to the expectation (expected_h, MIN_CALLS, pile-up rule) changes both together; the Decoder and SOP entries for the entropy family change at the same time.

**What is new against the field.** The field's disorder measures (Xie et al. 2011; Landan et al. 2012; Landau et al. 2014) are known to depend on the methylation level, and that dependence is usually handled by stratifying or modeling across samples. This row gives, for one sample, the exact change in its entropy reading per 1 % loss at held CpGs, computed from the law's expected entropy at that sample's own depth and cells. It is a calibration aid that lets an entropy reading be translated into percentage points of held methylation without reference libraries.

**In power-system terms.** *A sensitivity (shift) factor: how far the meter moves for a set change.* (analogy). Like a shift factor that says how many MW a line moves for each MW injected: here, how far the per-site maintenance reading moves for each 1 % of marks lost, so a move on the meter can be translated back into the size of loss behind it.

**Other inputs.** the 77-entry methylation-entropy-vs-%-loss table from stage_metaa_atlas.py (bundle key met_a_whole.shift_per_1pct_loss); no IAM law constants are used

**What it produces.** [Met-A against the atlas (arrays)](HB_6_everything_iamcell_reports.md#res-metaa-atlas); [Met-A against the atlas](HB_6_everything_iamcell_reports.md#res-metaa-atlas-a); [H ref atlas](HB_6_everything_iamcell_reports.md#res-metaa-atlas-h-ref-atlas); [Levels at identity sites](HB_6_everything_iamcell_reports.md#res-metaa-atlas-levels-at-identity); [Sensitivity per 1 % loss](HB_6_everything_iamcell_reports.md#res-metaa-atlas-shift-per-1pct-loss); [Met-A values](HB_6_everything_iamcell_reports.md#res-metaa-atlas-values); [Methylation entropy on the law](HB_6_everything_iamcell_reports.md#res-methylation-entropy); [Shift per 1 % loss](HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-sensitivity-per-1pct-loss).

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** The slope is read off one atlas table built from sequencing counts, so it applies to the cell types and depths that table covers.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c05"></a>
### Thermodynamic efficiency of the methylation hold (phi)

**Basis:** DERIVED

**Read against.** DERIVED: reason: law-module constants set reference value and paid-pump ceiling.

**Question.** What share of each ATP coin does the sample deliver as hold?

**Purpose.** Expresses the sample's restore-to-loss odds as thermodynamic efficiency, the share of each ATP coin delivered as hold, against the law's derived reference and the one-third limit for a paid pump.

**Equation.** `phi = E_hold / M`

**What it does.** The sample's maintenance odds read as efficiency: phi = ln(odds) / M. The law's reference is 0.146 (measured 0.147 on reference libraries); a paid pump cannot exceed 1/3.

**IAM's Law used.** Calls **Efficiency from observed odds** (`PHI_OF_ODDS`).

**How it works.** The efficiency is read in stage_law_sphere.reading_v3 (and in the older reading), per Law Sphere pixel and for the whole sample. For each pixel with at least the minimum held-error chances, the observed steady-state maintenance error h is isolated losses over chances on qualifying held molecules; its odds are (1 - h)/h and the energy held per mark is ln((1 - h)/h) in kT. The efficiency is PHI_OF_ODDS(odds) = ln(odds)/M: the share of one ATP coin (M = 20.94 thermal kicks at 310.15 K) that the sample keeps as hold. In the whole-sample summary the steady-state maintenance errors and chances of all pixels except pile-ups are pooled first and the same function applied. The output sits beside the law's value PHI = E_hold/M (0.1464 in the law module) and the paid-pump ceiling of 1/3.

**Why it is built this way.** The law treats a methylated CpG as a paid hold: one coin of M kicks buys restore-to-loss odds g/f through the slow-write rule, and the hold actually kept is E_hold = ln(g/f). Their ratio is the efficiency, which the law fixes at 0.1464 from M alone; a paid pump cannot keep more than 1/3 of what it pays, so the scale has a derived upper limit. Reading the sample's efficiency from its own observed odds puts maintenance on an energy scale that needs no control samples. Pooling before taking the logarithm keeps sparse pixels from dominating the whole-sample value. Because the efficiency is a monotone function of the steady-state maintenance error, it carries the same information as the maintenance error rate, expressed as a share of the coin.

**How it was tested.** The planted check W3 in wire_checks.py checks the Law Sphere's pixels, expected point, steady-state maintenance error and maintenance error rate on a synthetic atlas v3, but no check plants a known efficiency and requires the phi output to recover it. The law's value is checked against the measured 0.1473 band in IAMCell_equations.py. A suitable check would plant steady-state maintenance errors at the law's own steady-state maintenance error and at a known multiple, through the counter, and require the efficiency to read PHI_OF_ODDS of the planted odds within its counting band at k = 2, with the bar written before the run.

**How to change or replicate it.** M, PHI and PHI_OF_ODDS are constants computed from the law's measured inputs in stage_law_constants.py. Changes to them, or to the ATP and temperature inputs, are made there, and the chain's checks are rerun. The pixel filter (MIN_OPP, pileup_mask) and the pooling are in stage_law_sphere.reading_v3 (summ). Checks run_sample.py, wire_checks.py W3 and W_EXACT apply. No planted check yet covers the efficiency. The efficiency is computed from the raw steady-state maintenance error; if it should be read on the law's scale, the change is in reading_v3, where the laboratory term and the exact expectation would be applied before PHI_OF_ODDS. The Decoder and SOP change with it.

**What is new against the field.** The field measures maintenance fidelity as a per-site probability (Laird et al. 2004; Fu et al. 2010; Arand et al. 2012) and has applied Landauer's bound to methylation changes (Sanchez and Mackenzie 2016, 2023). This row expresses one sample's maintenance as the share of each ATP coin delivered as hold, against a reference share derived from the ATP free energy and the cell's temperature (0.1464) and a derived ceiling (1/3).

**In power-system terms.** *phi = 0.147; No grid counterpart named for this check. The instrument it belongs to (IAM's Law Sphere) corresponds to a state estimator with bad-data detection.* (analogy; no counterpart). About one-seventh of each packet's worth ends up as held position.

**Other inputs.** the sample's observed restore-to-loss odds

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Efficiency phi](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-phi); [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** False isolated losses from incomplete conversion or read-end artifacts lower the odds and with them the efficiency.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d05"></a>
### Active demethylation share (TET share of losses, e)

**Basis:** MEASURED

**Read against.** CALIBRATION: e is measured per cell type (stem ~14%, B cells ~0), entering kappa via fixed law relation, not law-derived itself.

**Question.** Of the methylated CpGs a cell loses, what share is removed by TET rather than left for maintenance to restore?

**Purpose.** Measures the share of maintenance losses removed by TET demethylation, which enters the law through kappa and separates the law's error before erasure from what the sample shows after it.

**Equation.** `e = (1 + t) - kappa`  
*Symbols:* kappa: the cell's unmethylated-side response; t: the strays' traffic power

**What it does.** Active demethylation (TET)'s share of maintenance losses. It enters the law only through kappa = (1 - e) + t and through the maintenance error after erasure (the law's error is before TET).

**IAM's Law used.** Calls **Response of the unmethylated side** (`KAPPA_OF`).

**How it works.** Active demethylation (TET)'s share e is read backwards from link 3 of the law, kappa = (1 - e) + t (KAPPA_OF), at the end of stage_bare_side.read: e = 1 + t - kappa. Both inputs are this sample's own readings from the same pass. kappa is the ratio of the bare amount to the held amount, n_b / n_h, where n_h is the slope of the held-side energy line (steady-state maintenance error per looseness bin through ln((1 - eps)/eps), against ln x) over firm units with level at least 0.85, and n_b the same slope on the unmethylated side restricted to the methylated side's looseness range. t is the traffic power (see the traffic row). The output is one number per sample, written beside kappa and t; it is read only when t and kappa are both finite.

**Why it is built this way.** The law sets the form through which TET erasure enters, not its size: a mark removed by active demethylation (TET) is not restored by maintenance, so the unmethylated side's response to looseness is the methylated side's amount scaled by (1 - e), plus any traffic of strays toward losses. Reading kappa as a ratio of two slopes from the same sample cancels the laboratory's scale and the depth, which affect both sides alike. How much TET a cell runs is its own regulation, so e is measured in the sample, never fixed by the law; reading it backwards from two measured slopes avoids a separate oxidative bisulfite or TET-specific assay. Without t, the traffic of strays toward losses would be read as extra erasure.

**How it was tested.** The planted check W6 in wire_checks.py runs stage_bare_side.read on planted counts and records the sample's own kappa beside the score, but no check plants a known eraser share and requires e to be recovered. The algebra of link 3 read backwards is checked in IAMCell_equations.py ('kappa read backwards returns e'). A suitable check would plant a sample whose unmethylated side responds to looseness with a known (1 - e) and a known traffic power, read it through stage_bare_side.read, and require e = 1 + t - kappa to recover the planted share within its bootstrap or counting band at k = 2.

**How to change or replicate it.** The form kappa = (1 - e) + t is defined by the constant KAPPA_OF, computed from the law's measured inputs in stage_law_constants.py. Changes are made there and the chain's checks are rerun. The measurement lives in stage_bare_side.read: the firm-unit filter (level at least 0.85), the bins BX, REACH, the requirement of at least three held and three bare bins, the restriction of n_b to the held range, and the final line computing eraser_share. The bare-side stage is run through run_sample.py and wire_checks.py W6. No planted check yet covers e before the reading is relied on.

**What is new against the field.** The field measures TET activity directly, with 5-hydroxymethylcytosine assays (oxidative bisulfite sequencing, TAB-seq) that separate oxidized from unmodified cytosines, and estimates maintenance and de novo rates from hairpin data (Laird et al. 2004; Fu et al. 2010). This row instead infers active demethylation (TET)'s share of losses from an ordinary bisulfite sample, as the part of the methylated side's domain response that does not reappear on the unmethylated side, through the law's link 3. It does not replace a 5hmC assay; it gives one sample a TET share read on the same law-based scale as its other readings.

**In power-system terms.** *planned share of outages (scheduled removals against forced outages)* (same job). Some outages are deliberate, planned removals, and they are separated from forced outages before reliability is judged. Active demethylation (TET)'s share is the part of maintenance losses removed on purpose by TET; it separates the law's error before erasure from what the sample shows after it.

**Other inputs.** kappa (pooled lab performance ratio, a calibration from the stage_bare_side decoder, 9 entries) and T, both read from the sample's bisulfite sequencing data at the bare-side decoding stage; E taken from the law module as the fixed reference term used in the inversion

**Derivation.** Derived in the long form: 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** A property of each cell type's TET activity, read in the sample: the law fixes how e enters kappa, but how much TET a cell runs is the cell's own regulation (stem cells about 14 %, mature B cells about 0).

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [Eraser's share](HB_6_everything_iamcell_reports.md#res-bare-side-eraser-share).

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** Read from the bare-side decoding of rare events, so it is noisy at low depth; non-conversion strays add to the counts it is inverted from.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-e05"></a>
### Island and PMD regions (entropy, level change)

**Basis:** DERIVED

**Read against.** DERIVED: island and loose-domain regions cut at the law's l* = 1/e; entropy against the law's entropy

**Question.** Where do the dense CpG islands and the large loosely held partially methylated domains (PMDs) sit in the genome, and how much does methylation entropy and methylation level shift across those regions relative to their flanking region?

**Purpose.** Locates CpG islands and PMDs by genomic address and reports how much methylation entropy and level shift across them relative to flanking sequence, the atlas step that precedes scoring any site on the law.

**Equation.** `entropy and level change at islands and at partially methylated domains`  
*Symbols:* H_territory = methylation entropy computed within the island/PMD region; p_i = fraction of reads or alleles in state i (methylated/unmethylated) at CpGs inside the region; L_territory = mean methylation level inside the island or PMD; L_flank = mean methylation level in the flanking/reference region; delta_L = level change between region and flank

**What it does.** This reading locates CpG islands and partially methylated domains by their address in the genome and reports how mixed (entropy) and how shifted (level change) their methylation is compared with flanking sequence. Islands are the dense, normally protected clusters implicated in CIMP (CpG island methylator phenotype), while PMDs are large loosely held domains that show characteristic hypomethylation. Knowing where these regions are is the atlas step that has to happen before any site is scored on the law.

**IAM's Law used.** none: this is region/address identification (atlas, per rule 7) from sequencing counts and genome annotation, not a law-scored reading — no law_pieces are called

**How it works.** Two compartments are read inside stage_entropy_law.read beside the identity reading. CpG islands are the CpGs whose Law Sphere unit is an island pixel (the unit map places islands first). Partially methylated domains are CpGs that cells carrying more than half the sample's share class as loose in the atlas v3. For each compartment the chain sums, over CpGs with at least two calls, the observed entropy, the law's expected entropy at the sample's shares and depth, and the calls: it returns the entropy ratio (observed over the law's) with its standard error, the headroom and the 1 % loss sensitivity, and the level change, the calls-weighted level read minus the law's expected level, with a standard error from residuals summed per pixel. The other compartments (held identity, unmethylated identity, the rest) are returned the same way.

**Why it is built this way.** Islands and loose domains are where the two characteristic departures of cancer methylomes show: writing at islands the cell keeps unmethylated, and loss in loose domains. Reading each against the law's own expected entropy and level, at the sample's own cells and depth, gives a distance from the reference point in each compartment without a flanking or control region; both a level change and an entropy change are given because a compartment can lose level while keeping its entropy, or the reverse. The loose class comes from the atlas's layout (looseness against the law's x = 1/e split), so a cell type's own layout looseness is part of its reference and not read as a change.

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py) leg (a) plants a sample on the law and requires every compartment's ratio to read 1 and its level change 0 within their standard errors; leg (f) plants loose domains 0.1 below the law and requires a level change of -0.1 within its standard error. Both legs run on synthetic atlas v3 folders through the same stage function the one command uses, pooled over independent plants with the agreed bar (pooled mean z within 2/sqrt(count) of 0, coverage of |z| at most 2 at the stated rate).

**How to change or replicate it.** The compartment rules are in stage_entropy_law.read (island pixels from the unit map, the loose majority rule MAJORITY); the island list comes from the reference units and the classes from the atlas v3 cls layer, so a new atlas or reference changes them. Law constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun, including run_sample.py and wire_check_entropy.py. A change to the compartment rules changes the readings' sets, so the Decoder and SOP descriptions of the compartments change at the same time, and the identity and each-cell readings must be checked again because they share the pass.

**What is new against the field.** PMDs were described by Lister et al. (2009) and their hypomethylation used as a mitotic clock (Zhou et al. 2018); island hypermethylation in cancer is the CpG island methylator phenotype (Toyota et al. 1999); read-level entropy is established (Xie et al. 2011). The field finds these changes by comparison with control samples or flanking regions. This row reads the level change and the entropy at islands and loose domains against the law's expected values at the sample's own cells and depth, so one sample has a distance from the reference point in each compartment.

**In power-system terms.** *One observed normal operating range (the historical PI range).* (no counterpart; analogy). Outside is flagged 'outside our observed normal operating range (limited reference controls)'; it is not a rating from an engineering study.

**Other inputs.** bisulfite sequencing read counts (platform: sequencing, route: counts); run_sample.py decoder, 24 entries; chain key regions.sets.islands, domains; entropy formula from book eq:jensen (p6_03)

**What it produces.** [Methylation entropy on the law](HB_6_everything_iamcell_reports.md#res-methylation-entropy); [Entropy by compartment](HB_6_everything_iamcell_reports.md#res-methylation-entropy-by-compartment).

**Credit.** eq:jensen (p6_03)

**Prior art.** Partially methylated domains first described in IMR90 fibroblasts (Lister et al. 2009); PMD hypomethylation at solo-WCGW CpGs accumulates with cell division and age and is used as a mitotic clock (Zhou et al. 2018). [what this adds](HB_A_annexes.md#prior-pmd)

**Beware.** PMD calls need adequate depth over large domains; array data cover PMDs sparsely, so region calls from arrays are incomplete.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c06"></a>
### ATP cost per restore (coins paid per mark restored)

**Basis:** DERIVED

**Read against.** DERIVED: Inverts EPS_LAW/COINS_OF_PUSH against reference two-coin restore via M, FLOOR.

**Question.** How many ATP coins of push does the sample's maintenance error imply per restore?

**Purpose.** Runs the slow-write rule backwards to give how many ATP coins of push per restore the sample's maintenance error implies, against the law's reference of two coins per restore.

**Equation.** `c such that eps(c M) = eps_read (inverse of the slow-write rule)`

**What it does.** Runs the slow-write rule backwards: the push that would give the observed error, in coins. The law's reference is two coins per restore (one SAM costs two ATP equivalents); fewer coins means the restores are underpaid, more coins means they are paid more than the reference.

**IAM's Law used.** Calls **Coins per restore from the push** (`COINS_OF_PUSH`); **Maintenance odds from a push** (`ODDS_OF_PUSH`).

**How it works.** The cost per restore is read in stage_law_sphere.reading_v3 per pixel and for the whole sample. From the observed steady-state maintenance error h (isolated losses over chances on qualifying held molecules) the chain forms the restore-to-loss odds (1 - h)/h and inverts the slow-write rule: push_for_odds interpolates, on a fixed logarithmic grid of pushes from 0.001 to 100,000 kicks, the push x at which ODDS_OF_PUSH(x) = (x/2)/(1 - (1 - e^-x)/x) equals the observed odds. COINS_OF_PUSH divides by M to express it in ATP coins. The whole-sample value pools steady-state maintenance errors and chances over all pixels except pile-ups before the inversion. It is printed beside the law's value, two coins per restore.

**Why it is built this way.** The law fixes the work of one restore at W = 2M kicks: one methyl transfer uses one SAM, which costs two ATP equivalents. The slow-write rule turns that push into restore-to-loss odds (21.45 in the law module), so running it backwards turns the sample's observed odds into the push it implies. Fewer than two coins means restores are paid less than the reference point, more than two that they are paid more. Using the same rule in both directions keeps sample and law on one scale with no fitted parameter. Interpolation on a log grid is a numerical choice that covers the range of observable steady-state maintenance errors.

**How it was tested.** The planted check W3 in wire_checks.py checks the Law Sphere's steady-state maintenance error and maintenance error rate, but no check plants a known push and requires coins_per_restore to recover it; the law's own value of 2 is a definition (W = 2M). Such a check would plant steady-state maintenance errors that correspond to known pushes (for example the law's own push of 2M kicks and a push of one coin), read them through reading_v3, and require coins_per_restore to recover the planted coins within the counting band at k = 2.

**How to change or replicate it.** W, M, ODDS_OF_PUSH, and COINS_OF_PUSH are constants computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. The inversion grid (_XG) and push_for_odds, the pixel filter, and the pooling are in stage_law_sphere.py. Re-run run_sample.py and wire_checks.py W3. No planted check yet covers the inversion. If coins per restore should be read on the law's scale (laboratory term and exact expectation applied first), that change is made in reading_v3 before the inversion. The Decoder and SOP change together with this.

**What is new against the field.** The field measures maintenance fidelity as probabilities (Laird et al. 2004; Fu et al. 2010) and DNMT1's processivity in vitro (Vilkaitis et al. 2005; Goyal et al. 2006), but does not convert an observed error into an energy paid per restore. This row reads, for one sample, how many ATP coins each restore implies, by inverting a derived first-passage rule, and sets it beside the reference of two coins per restore fixed by the SAM cost.

**In power-system terms.** *pseudo-measurement (replace a lost CT leg with its scheduled value); One ATP* (analogy). When a meter is missing, put in the scheduled value so the state estimator can still solve and its residuals show whether the value is right. One dispatched correction packet; in the cell, the coin. This reading is the number of coins per restore that would give the steady-state maintenance error read (law: 2).

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer)

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone); 1e.5 (The slow-write rule: how much a paid restore holds). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Coins per restore](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-coins-per-restore).

**Credit.** Landauer (1961) for the price of an irreversible record, k_BT ln 2 per bit; the in-cell free energy of ATP (measured input)

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** False isolated losses from conversion or read-end artifacts read as an underpaid restore; units without the atlas's domain-looseness value cannot be read.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d06"></a>
### Stray-traffic power (t)

**Basis:** MEASURED

**Read against.** CALIBRATION: the law gives the form of the stray traffic (kappa); its size t is measured by role on the sample

**Question.** How strongly do de novo strays at unmethylated CpGs cluster near nearby maintenance losses, at fixed domain looseness?

**Purpose.** Measures stray traffic: how strongly de novo strays at unmethylated CpGs cluster near nearby maintenance losses at fixed domain looseness, a term that enters the law through kappa.

**Equation.** `t = slope of ln(stray rate) on ln(nearby held losses), at fixed domain looseness x`

**What it does.** Measures whether de novo marks land where maintenance has recently lost marks: the traffic between the two sides. It enters the law through kappa = (1 - e) + t.

**IAM's Law used.** Calls **Response of the unmethylated side** (`KAPPA_OF`).

**How it works.** The traffic power t is read in stage_bare_side.read. For each of the cell's own unmethylated units (at least 20 calls, level at most 0.15), the chain reads the domain looseness at two reaches, 60 and 10 units, and the steady-state maintenance error of firm units (level at least 0.85) within 60 units either side, h. Units are grouped by the pair of looseness bins, so looseness is held fixed; groups with fewer than 30 units are dropped. Within each group, units are split into thirds of h, and for each third the stray rate is counted with the island meter removed (thirds with fewer than 20 strays are dropped). A weighted least-squares fit of ln(stray rate) on ln(mean h), with one intercept per looseness group and weights the square root of the corrected stray count, gives the common slope t. The output is one number per sample.

**Why it is built this way.** The law's link 3 says the unmethylated side responds to looseness as (1 - e) + t times the methylated side, so the traffic of strays toward recent losses must be measured to separate it from erasure. Holding looseness fixed at two scales, with one intercept per group, is what makes t a traffic term: without it, the common dependence of both strays and losses on looseness would show up as a spurious slope. Splitting into thirds within each group uses the sample's own spread of nearby losses rather than any external reference. The meter is removed so that the library's false-call floor, which does not depend on nearby losses, does not flatten the slope. t is a property of each cell's de novo enzymes and chromatin; the law gives only the form through which it acts.

**How it was tested.** The planted checks W4 and W6 in wire_checks.py exercise the bare-side stage but neither plants strays that follow nearby losses with a known power and requires t to be recovered. A suitable check would plant unmethylated units whose stray rate rises with nearby held losses as a known power at fixed looseness, plus units without traffic, read them through stage_bare_side.read, and require t to recover the planted power within its standard error at k = 2, and 0 where none was planted.

**How to change or replicate it.** The form (KAPPA_OF) is a law constant computed from the law's measured inputs in stage_law_constants.py. The measurement is in stage_bare_side.read, in the block marked as the traffic power: the two reaches (60 and 10 units), the firm and unmethylated unit filters, the minimum group size of 30, the tertile split, the 20-stray minimum and the fixed-effects weighted fit. To change it, edit stage_law_constants.py and rerun the bare-side stage through run_sample.py and wire_checks.py W6. No planted check yet covers t.

**What is new against the field.** The field documents that neighboring CpG states are correlated and that the correlation decays with distance (Bell et al. 2011; Busto-Moner et al. 2022, who attribute part of it to DNMT1 processivity), and that de novo methylation can be elevated at unmethylated sites inside hypermethylated islands (Laird et al. 2004). This row asks a narrower question: whether stray writing at unmethylated CpGs follows nearby maintenance losses at fixed domain looseness, as a power law, read in one sample, and it feeds that power into the law's unmethylated-side response.

**In power-system terms.** *sympathetic tripping (false operations that rise near a real fault)* (same job). Relays near a fault on another circuit can trip without a fault of their own, and their rate rises with nearby fault activity. Stray traffic is how strongly strays at unmethylated CpGs rise with nearby maintenance losses at fixed looseness, a term that enters the law's response.

**Other inputs.** the sample's stray counts and nearby held-loss counts at fixed domain looseness x (stage_bare_side.py)

**Derivation.** Derived in the long form: 1e.12 (Link 3: how the unwritten side answers its domain). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** A property of each cell's de novo enzymes and chromatin, read in the sample: the law gives the form through which t acts (kappa), not its size in a given cell.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [Stray power t](HB_6_everything_iamcell_reports.md#res-bare-side-t).

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** Built from coincidences of two rare event types, so it needs depth; non-conversion strays scatter at random and dilute the traffic.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c07"></a>
### Push lost per e-fold of domain looseness (drive slope)

**Basis:** DERIVED

**Read against.** DERIVED: Slope -0.715 comes from Q_cell/(M·dE/dw) at w=2M, IAM's Law module.

**Question.** How many coins of maintenance push does a methylated CpG lose for each e-fold of looseness in its domain?

**Purpose.** States the law's link between domain architecture and maintenance: coins of push lost per e-fold of domain looseness, which is why CpGs in looser domains toward PMDs carry more maintenance error.

**Equation.** `d(coins per restore)/d ln l_dom = -Q_cell / (M dE/dw at w = 2M) = -0.715`

**What it does.** The law's link between domain architecture and maintenance: each e-fold of looseness costs Q_cell / (dE/dcoin) = 0.715 coins per restore, per unit of (1 - L). It is why CpGs in looser domains (toward PMDs) carry more maintenance error.

**IAM's Law used.** Calls **The coin in thermal kicks** (`M`); **Restore balance (held plus lost)** (`Q_CELL`); **Hold gained per extra kick of push** (`DEDW_2M`); **Hold gained per extra coin** (`DE_DC`); **Coins lost per e-fold of domain looseness** (`DRIVE_COEF`); **Push lost per e-fold of looseness at a sample's L** (`DRIVE_SLOPE`).

**How it works.** The drive slope is read in stage_bare_side.read on the methylated side. Firm units (at least 20 calls, level at least 0.85, held-error chances, no pile-up) are binned by their domain looseness x (reach 60 units, depth-corrected). In each bin the steady-state maintenance error eps is converted to the push the slow-write rule needs to give it: _coins finds by bisection the push w (in thermal kicks) at which ln ODDS_OF_PUSH(w) equals ln((1 - eps)/eps), and COINS_OF_PUSH divides by M to express it in ATP coins. A weighted line of coins per restore against ln x (weights the steady-state maintenance errors per bin) gives the sample's drive_slope. Beside it the chain prints the law's slope at the sample's own loose share, DRIVE_SLOPE(L) = -DRIVE_COEF (1 - L), with DRIVE_COEF = Q_cell / (M dE/dw at w = 2M), 0.7152 coins per e-fold in the law module.

**Why it is built this way.** The law links domain architecture to maintenance through energy: looser domains hold less energy by Q_cell (1 - L) per e-fold of looseness (the domain term), and the slow-write rule converts held energy into the push paid per restore; at the maintained hold one more coin buys DE_DC kT (0.4878 in the law module). Their ratio is the derived coefficient, so the expected slope needs no fit. Converting each bin's error through the same slow-write rule the law uses keeps the sample and the law on one scale (coins of one ATP at 310.15 K). The factor (1 - L) is used because a cell with a larger loose share feels the domain term less. A within-sample fit avoids comparing across samples, where person and laboratory differ.

**How it was tested.** The planted checks W4 and W6 in wire_checks.py run stage_bare_side.read, but neither judges drive_slope against DRIVE_SLOPE(L). The derived coefficient itself is checked against the law module in IAMCell_equations.py. A suitable check would plant firm units in blocks of fixed looseness with steady-state maintenance errors drawn at EPS_DOMAIN(x, L), as W6 already does, and add one requirement: drive_slope within its standard error of DRIVE_SLOPE(L) at k = 2, with a second plant whose domain term is doubled reading the doubled slope.

**How to change or replicate it.** DRIVE_COEF, DE_DC, DEDW_2M, Q_CELL, and ODDS_OF_PUSH are constants computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun. The measurement is in stage_bare_side.read (firm-unit filters, bins BX, REACH, the weighted fit) and stage_bare_side._coins (the bisection bounds). Re-run the bare-side stage through run_sample.py and wire_checks.py W6. No planted check yet covers planting steady-state maintenance errors along the law's domain term and requiring drive_slope to read DRIVE_SLOPE(L).

**What is new against the field.** The field reports that partially methylated domains lose methylation (Lister et al. 2009) and that loss there accumulates with cell division (Zhou et al. 2018), and it measures maintenance fidelity from hairpin data (Laird et al. 2004; Fu et al. 2010). It does not express the domain effect as an energy cost. This row reads, inside one sample, how many ATP coins per restore are lost per e-fold of domain looseness, and sets it beside a slope derived from M, the slow-write rule and the restore balance, with no fitted parameter on the law's side.

**In power-system terms.** *derating factor (capacity lost per unit of ambient stress)* (same job). A rating falls by a set amount for each step of ambient stress, such as ampacity lost per degree. The law gives the push lost per e-fold of domain looseness, so CpGs in looser domains carry more maintenance error; the slope is derived, not fitted.

**Other inputs.** L, the sample's PMD fraction (loose share)

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.7 (the restore balance of one restore, and the pump's ceiling); 1e.9 (Link 2: the drive the domain costs). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_bare_side.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_bare_side.py)

**What it produces.** [IAM's Law on the unmethylated side](HB_6_everything_iamcell_reports.md#res-bare-side); [The law's drive](HB_6_everything_iamcell_reports.md#res-bare-side-drive-law); [Drive slope](HB_6_everything_iamcell_reports.md#res-bare-side-drive-slope); [Held slope n_h (tiles)](HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-line-n).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d07"></a>
### Stray hypermethylation at never-marked CpG islands (array and off-array)

**Basis:** DERIVED

**Read against.** DERIVED: Compared to law's stray level (bare EPS_LAW level), per chain and basis fields.

**Question.** How much stray methylation writing builds up at CpG islands that stay unmethylated across every reference cell type — whether or not the array even probes them — measured against the law's bare level?

**Purpose.** Reads stray de novo writing at CpG islands that every reference cell type keeps unmethylated, including islands no array probes, against the law's bare level; a reading right of 1 is more writing than the reference point at CpGs no reference cell writes.

**Equation.** `u at islands unmethylated in every reference type (all, off-array) against the law's bare level`

**What it does.** At CpG islands every reference cell type keeps unmethylated, including islands the arrays cannot see, the expected de novo methylation is the law's stray level. A reading right of 1 here is more writing than the reference point at CpGs no reference cell writes.

**IAM's Law used.** Calls **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The set is built by stage_entropy_law.never_marked_islands: island CpGs whose atlas v3 class is unmethylated in every one of the atlas cell types (an island pixel qualifies when all its CpGs do); only the atlas's classes are read, no level. Inside stage_entropy_law.read, at these CpGs with at least two calls and no pile-up, the chain sums the methylated calls k, the calls n and the law's expected methylated calls n e, where e is the law's level at the sample's shares (the law's stray level at unmethylated CpGs). It returns the level read (k/n), the law's level, their ratio (observed over the law's, with a standard error from residuals per pixel), for all such CpGs and for the subset the arrays do not probe (the atlas sites layer's array column equals 0). The islands meter is printed beside it, not removed.

**Why it is built this way.** An island that no reference cell type methylates is where any written mark is stray writing by the de novo writer; the law gives its expected level, 1/(1 + D), from M and the layout, so the reading is the sample's stray writing over the law's. A reading right of 1 is more writing than the reference point, at sites no reference cell writes, which is where island writing in tumors shows. Defining the set by all atlas cell types, not only the found ones, keeps a cell that legitimately methylates an island from being counted. The off-array subset is read separately because most of these CpGs are invisible to arrays. The meter is printed beside it because the library's false-call floor is measured on the same islands.

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py) leg (e) requires the set to be exactly the islands unmethylated in all four synthetic cells (islands 0-29 always, islands 30-44 never, because the absent cell holds them), the stray level to read 1 times the law when planted on the law and 2 when planted at twice the law, and the off-array subset to read the CpGs whose array flag is 0.

**How to change or replicate it.** The set rule is in stage_entropy_law.never_marked_islands and depends on the atlas v3 cls layer and the island bounds of the Law Sphere reference (units.npz). The expected stray level comes from the atlas's law_level layer (the law's STRAY_DOMAIN) and the constants in stage_law_constants.py, computed from the law's measured inputs. Changes are made there and the chain's checks are rerun, including run_sample.py and wire_check_entropy.py; the islands meter (stage_entropy_law.meter_units) shares this set, so checks W4 and W6 are rerun too.

**What is new against the field.** Island hypermethylation in cancer is established (CpG island methylator phenotype, Toyota et al. 1999), found on arrays or bisulfite data by comparison with controls. This row reads, in one sample, the stray methylation at every island no atlas cell type methylates, against the law's derived stray level, and reports separately the islands the arrays cannot see. Reading array-invisible islands is a property of whole-genome sequencing, not new in itself; the new step is the derived reference for every such site.

**In power-system terms.** *one-line diagram with alarms by substation; state estimator with bad-data detection; State estimator with bad-data detection* (analogy; no counterpart). Where the problem is. The draft's grid text was the tumor as the cell's new writing surface's title (a cosmology comparison), not a grid entry. Its bus-fed versus single-feeder entry is about CpG-dense tiles versus isolated CpGs, a different quantity. Its 'floor' entry is 1/(1 + e^M) for one coin, not the stray-write term 1/(1 + D). How the system is performing against the physics model, with each reading judged against its own noise — the island's power-factor reading is the angle between the sample's state and the law's state, and the balance split reads how much of a departure is the whole island record moving together versus one job acting alone. How the system is performing against the physics model, each reading judged against its own noise.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Stray writing at never-marked islands](HB_6_everything_iamcell_reports.md#res-never-marked-islands); [Stray writing at never-marked islands](HB_6_everything_iamcell_reports.md#res-never-marked-islands-all); [Islands meter beside](HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside); [Never-marked islands off the array](HB_6_everything_iamcell_reports.md#res-never-marked-islands-off-array).

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** Off-array islands can only be read by bisulfite sequencing; island CpGs at low depth give few calls, and non-conversion reads as stray methylation.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c08"></a>
### Hold alarm (steady-state maintenance error vs reference, in sigma)

**Basis:** DERIVED

**Read against.** DERIVED: reason: scale from STATISTICS jackknife SE, reference level from law's eps_ref.

**Question.** How many standard errors does the sample's held (maintenance methylation) error rate sit from the law's reference held-error level?

**Purpose.** The hold alarm: converts the sample's steady-state maintenance error into a sigma distance from the law's reference held-error level, with the spread estimated by leave-one-out resampling of the sample's own sites.

**Equation.** `z = (ln eps_read - ln eps_ref) / its jackknife se`

**What it does.** The hold alarm converts the measured maintenance-methylation error at held (methylated, DNMT1-maintained) CpGs into a sigma score against the law's reference held-error level, so a reviewer can see whether a sample's holding fidelity sits on the reference or has moved toward more writing. The spread behind that sigma is estimated by resampling the sample's own sites, leaving one out at a time (the jackknife, credited to Quenouille and Tukey), rather than assumed from a textbook error model. Because eps_ref comes from IAM's Law rather than a cohort average, the alarm reports distance from a measured first-principles prediction, not from a control group.

**IAM's Law used.** Calls **Reference maintenance error per methylated CpG** (`EPS_LAW`).

**How it works.** stage_law_sphere.hold_alarm reads the sample's steady-state maintenance error over all reference units of the Law Sphere: isolated losses and chances summed over units, with pile-up units set to zero. It needs at least 10,000 chances. The steady-state maintenance error p = losses/chances is compared with up to three references: the law's steady-state maintenance error EPS_LAW (0.04454 in the law module, before active demethylation (TET)), the sample's own derived line (one cell type only), and the line times the cell type's measured position (one cell type only). For each, z = ln(p/reference)/sqrt(se^2 + u^2), where se is a block jackknife over 100 blocks of units in genome order and u is the band uncertainty of the type's measured position (0 for the law). Each reference returns its ratio, z and a state: within (|z| at most 2), above or below. A mixture is read only against the law.

**Why it is built this way.** An alarm needs a reference that does not move with the choice of controls, so the law's steady-state maintenance error, derived from M, is the first reference and the only one used for a mixture. The jackknife over blocks in genome order accounts for the fact that losses at neighboring units share molecules and chromatin, so counting statistics alone would understate the spread; blocks capture that correlation. The logarithmic form makes a ratio above and below 1 symmetric. The threshold of two standard errors is the measurement standard (k = 2). Pile-ups are removed so a depth artifact cannot raise the error. The law's constants are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How it was tested.** No planted check in wire_checks.py or the release checks calls hold_alarm; the planted check W3 requires the Law Sphere's angle alarm to sit at its counting floor, which is a different alarm. A suitable check would plant steady-state maintenance errors at the law's steady-state maintenance error and at a known multiple, with losses correlated within genome blocks, and require the block jackknife to give z within two of 0 for the first and the expected z for the second, at the agreed bar, with the bar written before the run.

**How to change or replicate it.** EPS_LAW is a constant computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. The minimum chances, the 100 jackknife blocks, the k = 2 threshold and the references are in stage_law_sphere.hold_alarm; the type positions come from type_positions (a measured file). Run run_sample.py. No planted check yet covers a steady-state maintenance error at a known multiple of the law requiring the stated z.

**What is new against the field.** The field flags samples by comparison with control distributions (z-scores against matched controls). This row computes a z for one sample's steady-state maintenance error against the law's derived steady-state maintenance error, with an uncertainty from the sample's own block jackknife, so no control group is needed. The block jackknife itself is established statistics. Two choices make the reading specific: the reference is the law's EPS_LAW, which does not move with any choice of controls, and the spread is the sample's own, by blocks in genome order, so correlated losses are not mistaken for independent ones.

**In power-system terms.** *state estimator with bad-data detection* (analogy). How the system is performing against the physics model, each reading judged against its own noise.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Per-unit layers](HB_6_everything_iamcell_reports.md#res-law-sphere-layers); [Alarm over the counting floor (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-alarm-law); [Alarm over the counting floor](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Jackknife spread is only as good as the number of independent sites resampled, so thin coverage widens it; conversion and read-end artifacts shift the steady-state maintenance error itself.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-d08"></a>
### Restore balance of the unmethylated record

**Basis:** DERIVED

**Read against.** DERIVED: Computed from sample's D via Q_bare=(1+1/D)/3, a law-module formula tied to PUMP_CEILING/E-law statistics.

**Question.** What is the restore balance of the sample's unmethylated record, from its D?

**Purpose.** Reads the restore balance (1 + lost/held)/3 on the unmethylated side from the sample's D, a consistency check that the unmethylated record sits just above one third as the law requires.

**Equation.** `Q_bare = (1 + 1/D) / 3`

**What it does.** The same balance (1 + lost/held)/3 read on the unmethylated side, from the sample's D. It sits just above 1/3 because strays are rare; it follows from D, nothing added.

**IAM's Law used.** Calls **Restore balance (held plus lost)** (`Q_CELL`); **Reference de novo selectivity (before the cell's own amount)** (`LND_LEVEL`); **Unmethylated-side amount** (`NB_BARE`); **Methylated-side amount** (`N_HELD`); **Restore balance of the unmethylated side** (`Q_BARE`).

**How it works.** stage_entropy_law.restore_balance reads the bare-side score from stage_bare_side.score and returns two values of the restore balance of the unmethylated record at l* = 1/e: Q_BARE at the sample's own bare amount n_b (from its bare line) and Q_BARE at the law's bare amount n_b_law = NB_BARE(kappa, L) for this sample. Q_BARE(n_b) = (1 + exp(-LND_LEVEL - n_b))/3, which is (1 + 1/D)/3 with D the writer's selectivity at l*: the unwritten site is what is kept, a stray write is what is lost, and lost over kept is 1/D. The paid-pump ceiling, PUMP_CEILING = 1/3, is printed beside them. It runs per sample, from the bare-side score; nothing is typed.

**Why it is built this way.** The restore balance (1 + lost/held)/3 is the same balance the law uses on the methylated side for one restore (Q_cell, 0.3489 in the law module). Reading it on the unmethylated side, with lost/kept = 1/D, puts both sides of the methylome on one dimensionless scale with fixed points at 1/3 (no loss) and 2/3 (a sudden write, one restore per loss). Because strays are rare, the unmethylated balance sits just above 1/3, and its distance from 1/3 is 1/(3D). The law's value is computed at the sample's own loose share and the cell's own kappa, so the comparison is the sample against the law at its own layout; it follows from D and adds no new input.

**How it was tested.** A check named W_ENTROPY (wire_check_entropy.py) covers leg (i): it requires the restore balance to equal (1 + 1/D) x PUMP_CEILING, with ln D = ln(g/f) + 1 + n_b, computed from the constants in stage_law_constants.py, at both the sample's and the law's bare amount. The check runs on synthetic atlas v3 for W_ENTROPY, pooled over independent plants, using the same restore_balance function, so a change to Q_BARE or to the bare-side score would cause it to fail (wire_checks.py).

**How to change or replicate it.** Q_BARE, LND_LEVEL, NB_BARE and PUMP_CEILING are constants computed from the law's measured inputs and live in stage_law_constants.py; changes are made there and the chain's checks are rerun. The reading is assembled in stage_entropy_law.restore_balance from the output of stage_bare_side.score; changes to the bare amount upstream (stage_bare_side.read) flow through. Rerun run_sample.py, wire_check_entropy.py and wire_checks.py W4 and W6. The documentation describes the restore balance in plain terms (the balance of kept against lost, its fixed points 1/3 and 2/3); it is updated together with the code.

**What is new against the field.** The field has de novo rates and island hypermethylation measures (Laird et al. 2004; Fu et al. 2010) but no dimensionless balance of kept against lost on the unmethylated side. This row puts the unmethylated record on the same restore-balance scale the law uses for maintained methylated sites, with derived fixed points, so the two sides of one sample can be read on one gauge. It adds no new measurement: it is a derived view of D.

**In power-system terms.** *zero-sequence versus balanced split* (same equation). The balance (1 + lost/kept)/3 is the same algebra as the split of a three-part quantity into its zero-sequence and balanced parts. Read from the sample's selectivity on the unmethylated side, it must sit just above one third, as the law requires.

**Other inputs.** kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged); L, the sample's PMD fraction (loose share); n_b, the unmethylated-side amount

**Derivation.** Derived in the long form: 1e.7 (the restore balance of one restore, and the pump's ceiling); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.12 (Link 3: how the unwritten side answers its domain); 1e.8 (The domain law: why each cell type sits where it does); 1e.13 (the restore balance at unwritten sites). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Prior art.** De novo methylation efficiency at unmethylated CpGs estimated from hairpin data (about 0.05 per site per generation in partially methylated islands, Riggs and colleagues as cited by Laird et al. 2004; daughter de novo rate about 0.07 after conversion correction, Fu et al. 2010). [what this adds](HB_A_annexes.md#prior-de_novo)

**Beware.** A cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c09"></a>
### Steady-state maintenance error by molecule length and by CpG distance

**Basis:** DERIVED

**Read against.** DERIVED: Steady-state maintenance error by length, checked against the exact expected count.

**Question.** Once the read-position (M-bias) artifact is corrected for, how does the held (maintained-methylation) CpG error rate vary with sequencing molecule length and with distance along the molecule or between CpGs?

**Purpose.** A check that the steady-state maintenance error reflects a genuine methylation error rather than an artifact of read position (M-bias), molecule length, or CpG spacing. A flat profile indicates the steady-state maintenance error feeding the law readings is clean.

**Equation.** `eps by molecule length and by CpG distance (M-bias and distance resolved)`

**What it does.** This is an instrument check, not a law reading: it confirms that the held (maintenance methylation by DNMT1) error estimate used elsewhere is a genuine biological error rather than an artifact of read position (M-bias, typically from incomplete bisulfite conversion or mapping bias near read ends) or of molecule length and CpG spacing. A flat profile across length and distance bins (stage_q2_selfref.py, 58 entries; maintenance.count.held_by_length, held_by_distance) indicates the held-error number feeding downstream scoring is clean.

**IAM's Law used.** none: this is a bisulfite-sequencing QC pass over raw molecule-length and CpG-distance bins after M-bias correction; it does not call EPS_LAW, E_HOLD, or any other law function, it only validates the inputs that later law-based readings (e.g. steady-state maintenance error at the reference level) consume

**How it works.** The counts come from the one pass of Q2Counter over the sample's molecule lines (stage_q2_selfref.py). Molecules alternate: even lines feed the loose share, odd lines the steady-state maintenance error. A held molecule has at least six CpG calls and at least 80 % methylated calls; on it each interior call is a chance, and an unmethylated call between two methylated ones is an isolated loss (held_counts). By length: each held molecule adds to held_by_length[L], with L its number of calls, the molecules, losses and chances. By distance: each interior call adds to held_by_distance[d], d = its distance in calls from the nearer molecule end (capped at 6), counting chances and isolated losses. From held_by_length, held_err_length solves for the per-call loss e at which the exact expected isolated losses of the counted molecules (qual_iso_expect) equal the losses counted, and returns e(1 - e)^2. From held_by_distance, meter_end_damage gives the end-damage meter.

**Why it is built this way.** The qualifying rule (six calls, 80 % methylated) is length dependent: a short molecule that carries a second loss fails to qualify, so the isolated losses per chance fall with molecule length even at a constant per-call loss. Tallying by length lets the chain remove that bias exactly with qual_iso_expect, a walk over every pattern with no fitted parameter; this matters for plasma, whose molecules are short. Tallying by distance from the molecule end separates damage that a library preparation adds at ends (end repair, over-conversion) from losses in the chromatin, which have no reason to depend on the end. Both tallies are recorded beside the maintenance error rate and change no reading.

**How it was tested.** The exact expectation qual_iso_expect is the same function used by check W6 in wire_checks.py for its known answer (1.26 on 6-10-call molecules at 1.3 times the law's steady-state maintenance error). No planted check yet covers held_err_length recovering a planted per-call loss, or held_by_distance recovering planted end damage. Suitable checks would plant molecules of mixed lengths at a known per-call loss and require held_err_length to recover e(1 - e)^2 within its standard error, and plant extra losses at molecule ends and require the end-damage meter to read the planted excess, both at k = 2. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** The qualifying thresholds QUAL_MIN_CALLS and QUAL_MIN_METH are constants in stage_q2_selfref.py; changing them changes every held-error reading and needs the maintenance error rate's checks re-run. The tallies are in Q2Counter.add and finish, the correction in held_err_length and qual_iso_expect, the distance cap (6) in add. Re-run run_sample.py and wire_checks.py W6 and W_EXACT. The tallies are part of the stored count state (Q2Counter.state and from_state), so a change to their format needs that state's version raised and stored count files re-read.

**What is new against the field.** M-bias by read position is established (Hansen et al. 2012; Bismark's M-bias report) and the dependence of cfDNA methylation on fragment length has been reported. This row tallies the maintenance error itself, on held molecules, by molecule length and by distance from the molecule's end, and removes the qualifying rule's length bias with an exact expectation. The by-position view is the field's M-bias idea applied to isolated losses; the exact length correction is the addition.

**In power-system terms.** *Loss accounting at one bus against its own expected losses; Outage rate against spacing along a corridor (part of the cascading-trips check).* (analogy; no counterpart). Counts lost marks molecule by molecule, here split out by how long the molecule is and how far each loss sits from its end, and compares them with the sample's own prediction. Flat means each element trips at its own rate whatever the spacing, the independent case the run-length check compares against.

**Other inputs.** Bisulfite-sequencing read molecule-length distribution and CpG-to-read-end / CpG-to-CpG distance bins, drawn from stage_q2_selfref.py (58 entries); M-bias correction is the standard bisulfite-sequencing positional-bias trim; chain key iam_a.count.held_by_length, held_by_distance

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Steady-state maintenance error by CpG distance](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-distance); [Steady-state maintenance error by molecule length](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-length); [Steady-state maintenance error, length bias removed](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-length).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Incomplete bisulfite conversion and mapping bias near read ends show up here first; short cfDNA fragments limit the length range that can be checked.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c10"></a>
### Loss over-dispersion across molecules

**Basis:** DERIVED

**Read against.** DERIVED: spread of losses against the law's steady-state maintenance error per molecule

**Question.** Is the loss of methylation marks scattered more unevenly across individual DNA molecules than plain chance (independent, binomial loss) would produce?

**Purpose.** Tests whether methylation losses are spread across molecules more unevenly than independent binomial loss would give, which separates uniform per-site error from heterogeneous molecules or mixed cell populations.

**Equation.** `D = var(losses per molecule) / binomial var`

**What it does.** This row asks whether demethylation/loss events are clumped onto some molecules and spared on others, beyond what independent per-site dropout would give. A D near 1 says losses look like ordinary binomial noise; D well above 1 says molecules differ systematically, consistent with mixed subpopulations or heterogeneous erasure rather than uniform per-site error, which matters for reading epipolymorphism and mixed-ancestry signals from bisulfite sequencing reads.

**IAM's Law used.** This is a variance-to-expected-variance ratio computed directly from molecule-level loss counts. It does not call M, EPS_LAW, Q_CELL, or any LND/E_DOMAIN function. No law handle has been assigned to this value yet.

**How it works.** In the same pass of Q2Counter, every held molecule (at least six calls, at least 80 % methylated, on the odd lines) adds its number of calls L and its number of unmethylated calls t to six running sums: molecules, t, t^2, L, L t and L^2. _dispersion pools the loss share p = sum t / sum L and returns the index sum (t - L p)^2 over the binomial expectation sum L p (1 - p), with the number of molecules. An even per-site rate gives an index near 1 (a little below, because the 80 % rule removes molecules with many losses); a minority of molecules with many losses raises it. It is computed per sample and recorded beside the maintenance error rate; it changes no reading.

**Why it is built this way.** The maintenance error rate is a pooled rate; it does not say whether losses are spread evenly over molecules or concentrated in a subset of cells. The binomial is the natural null for independent losses at one per-call rate, so the ratio of observed to binomial variance is a dispersion index with no fitted parameter. Using each molecule's own length in the expectation keeps short and long molecules comparable. A concentrated pattern would point to a damaged subpopulation of cells rather than a uniform change in maintenance, which matters for reading the error rate.

**How it was tested.** No planted check in wire_checks.py or the release checks plants overdispersed losses and requires loss_dispersion to recover them. A suitable check would draw held molecules at one per-call loss and require the index near the value the 80 % rule implies under independence (computed by enumeration, a little below 1), then draw a known share of molecules at a higher loss and require the index to rise to the enumerated value, both at k = 2.

**How to change or replicate it.** The sums are accumulated in Q2Counter.add (the DV list) and the index in stage_q2_selfref._dispersion; the held-molecule rule comes from QUAL_MIN_CALLS and QUAL_MIN_METH. Re-run run_sample.py; add a planted check (losses drawn from a two-population mixture at known shares) before relying on the index. Because the index is recorded beside the maintenance error rate and changes no reading, changing it does not require the law readings' checks to be re-run, but the stored count format (Q2Counter.state) must keep its version.

**What is new against the field.** Overdispersion of methylation counts is routinely modeled with beta-binomial models (DSS, Feng et al. 2014; methylKit, Akalin et al. 2012), and molecule-level heterogeneity is measured by discordant-read measures (Landau et al. 2014). This row applies a binomial dispersion index to the isolated losses on held molecules of one sample, to ask whether maintenance losses are uniform or concentrated in some molecules. It is an established statistic applied to the maintenance count; it is not a law reading.

**In power-system terms.** *Cold load pickup* (analogy). Restoring a section that has been out a long time produces a big angle and a surge on close; on the cell side, a stretch that lost many marks at once gets restored in a burst — the grid counterpart to losses piling onto a minority of molecules rather than spreading evenly across all of them.

**Other inputs.** Per-molecule loss counts from bisulfite sequencing reads, aggregated along the 'molecules' route on the sequencing platform; no law-module constants are used.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Loss overdispersion across molecules](HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-dispersion).

**Credit.** Index-of-dispersion / Fano-factor style variance-to-mean(binomial) comparison (Fano, U., 1947, 'Ionization Yield of Radiations. II')

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** In cfDNA or bulk samples a mixture of cell types raises the dispersion by itself, so read it after deconvolution; few CpGs per short read limit the test.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c11"></a>
### Co-methylation loss between neighboring CpGs

**Basis:** DERIVED

**Read against.** DERIVED: neighbor coupling against independence at each CpG's own steady-state maintenance error

**Question.** When a CpG loses its hold (becomes unmethylated) on a sequenced molecule, is its neighboring CpG more or less likely to have lost its hold too than independence alone would predict?

**Purpose.** Measures whether neighboring CpGs on one molecule lose their methylation together more often than independence predicts, separating spreading loss along a stretch of DNA from scattered single-site loss.

**Equation.** `coupling = P(both neighbors lost) / P(lost)^2 on held molecules`  
*Symbols:* {'P(both_neighbours_lost)': 'fraction of held (reference-methylated) molecules on which both CpGs of a neighboring pair are read as lost', 'P(single_CpG_lost)': 'marginal fraction of held molecules on which a given single CpG is read as lost', 'coupling': 'ratio of the joint loss fraction to the squared marginal; 1.0 means the two neighboring losses behave as independent events, >1 means losses co-occur (linked loss, consistent with read-level co-methylation / epipolymorphism), <1 means losses are anti-correlated'}

**What it does.** This reading asks whether adjacent CpGs lose their methylation hold together on the same molecule more often than chance, the read-level co-methylation question behind methylation haplotype blocks and epipolymorphism. A coupling above 1 points to spreading loss along a stretch of DNA rather than independent single-site failures, which matters for reading methylation haplotype load in bisulfite data and for telling processive loss apart from scattered stochastic loss. It is a direct read-count ratio on held molecules, not a per-site average.

**IAM's Law used.** No law reading is used here: it is a plain co-occurrence ratio from read counts, with no law constant or function consumed. Constants for the law are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun. No planted check yet covers this coupling.

**How it works.** In the same pass of Q2Counter, each held molecule (at least six calls, at least 80 % methylated) adds its count of unmethylated calls t, its length L, the number of adjacent pairs of unmethylated calls, and the number random placement would give it, t(t - 1)/L. _coupling returns coupling = observed adjacent pairs over that expectation, summed over molecules: 1 when losses fall independently along the molecule, above 1 when they cluster. It also returns the loss share, the pair share, the pair count and the maximum attainable ratio. It is a per-sample number recorded beside the maintenance error rate and changes no reading.

**Why it is built this way.** Taking the expectation from each molecule's own length and own number of losses removes the held rule's selection, which otherwise pulls a pair-over-square ratio below 1 under independence; the expectation is exact for random placement and nothing is fitted. Clustering of losses along a molecule would indicate a mechanism acting on stretches (for example a processive loss or a local chromatin event) rather than independent per-site losses, which is what the maintenance error rate assumes. Restricting to held molecules keeps the reading on the maintained record.

**How it was tested.** No planted check in wire_checks.py or the release checks plants clustered losses and requires coupling to exceed 1 by a known amount. A suitable check would draw held molecules with losses placed at random and require coupling within its standard error of 1, then plant losses in adjacent pairs at a known excess and require the enumerated coupling, both at the agreed bar (k = 2) with bars written before the run.

**How to change or replicate it.** The tallies are in Q2Counter.add (the K list) and the ratio in stage_q2_selfref._coupling. Re-run run_sample.py; add a planted check before relying on it. The ratio is recorded beside the maintenance error rate and changes no reading. Its tallies are part of the stored count state (Q2Counter.state, with its density variant in KDEN), so a change to them needs that state's version raised and stored count files re-read; the Decoder and SOP change in the same edit.

**What is new against the field.** Correlation of methylation states between neighboring CpGs, decaying with distance, is well documented (Bell et al. 2011; Affinito et al. 2020), and read-level disorder measures exist (Landau et al. 2014). This row narrows the question to losses on maintained (held) molecules and compares adjacent loss pairs with the exact count random placement gives each molecule. It is a counting statistic applied to the maintenance record; it is not a law reading.

**In power-system terms.** *the independent-outage expectation; Per-unit readings; Common-mode outages against the independent-outage expectation; common-mode outages against the independent-outage expectation* (analogy). As an operator compares observed common-mode trips to what separate, independent outage rates would predict, this expectation is the independent-outage baseline against which neighboring CpG co-loss is measured — a reading of 1 means the losses behave like independent outages. Every quantity as a fraction of its base: a 230 kV bus and a 13.8 kV feeder both read 1.00 pu at nominal. In the same way, every IAM score is read as a fraction of its cell type's reference base, so reference reads 1.00 on every instrument, and this reference value is the base that Coupling-A's reading is taken against. Coupling-A asks whether neighboring marks are lost together more often than independent losses would give, as an operator asks whether two lines trip together more than their separate outage rates predict (common-mode or dependent outages).

**Other inputs.** P(both_neighbours_lost) and P(single_CpG_lost) are tallied directly from held-molecule sequencing reads by stage_q2_selfref.py (58 entries); chain key iam_a.count.coupling, coupling-A. No law-module inputs are used.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Coupling of neighboring losses](HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling); [Coupled share of losses](HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-err-share); [Coupled pair share](HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-pair-share).

**Credit.** Field reference given in the input: methylation linkage / MHL (methylation haplotype load); no specific publication is cited in the input itself.

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Needs reads carrying several adjacent CpGs, so short fragments and low depth thin it; partially converted reads create correlated false losses.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c12"></a>
### Run lengths of consecutive losses (processive vs distributive)

**Basis:** DERIVED

**Read against.** DERIVED: run lengths against independent sites at each CpG's own steady-state maintenance error (the window reader on the law); significance by counting statistics

**Question.** When a CpG loses its methyl mark, does the loss tend to run together with losses at neighboring CpGs (processive loss, consistent with a maintenance-methylation enzyme failing to re-engage along a stretch), or does each CpG lose its mark independently of its neighbors (distributive loss)?

**Purpose.** Separates losses that come in runs of adjacent CpGs (processive) from independent single losses (distributive) by comparing observed with expected run lengths.

**Equation.** `observed / expected runs of 1, 2, 3, 4, 5+ consecutive losses`

**What it does.** Separates losses that come in runs of adjacent CpGs on one molecule from single, independent losses: observed over expected runs of 1, 2, 3, 4 and 5 or more. An excess of long runs means losses are correlated along the molecule.

**IAM's Law used.** none: this is a run-length enrichment statistic (observed vs. expected under an independence null, i.e. a runs test) comparing neighboring-CpG correlation, not a reading of IAM's Law. IAM's Law (FLOOR, EPS_LAW, N_HELD) gives the single-CpG hold and stray probabilities from one ATP coin, but it does not specify how losses at adjacent CpGs correlate with each other along the molecule - that correlation is set by enzyme processivity and local CpG spacing, outside the law module.

**How it works.** In the same pass of Q2Counter, on each held molecule (at least six calls, at least 80 % methylated) the chain counts maximal runs of consecutive unmethylated calls of length 1, 2, 3, 4 and 5 or more. For each molecule with t losses among L calls, _runs_expected gives the exact expected number of runs of each length if those t losses fell at random among the L calls (a combinatorial count with molecule ends treated separately). _loss_runs returns the observed and expected spectra, the ratio of all runs observed to expected (1 when losses fall independently, below 1 when they come in stretches) and the excess of runs of length 2 or more and 3 or more. It is recorded per sample beside the maintenance error rate. The fragment channel reads a related quantity, unwritten runs at all-held CpGs against the law, as its own row.

**Why it is built this way.** If losses arise one site at a time, independently, their run lengths follow the random-placement count exactly, so any departure is evidence of stretches lost together (a processive or double-loss mechanism). Conditioning on each molecule's own number of losses makes the expectation exact for the counted molecules and removes the held rule's selection, so nothing is fitted. Separating the excess by run length keeps the many single losses from hiding a small excess of long runs.

**How it was tested.** The planted check W_FRAG_PAT in wire_checks_fragments.py checks the fragment channel's runs at all-held CpGs (planted at the law's per-call loss reads 1; at 1.6 times exceeds), which is a different reading; no check plants run structure for _loss_runs. A suitable check would draw held molecules with losses placed at random and require loss_run_ratio within its standard error of 1, then plant runs of two and three losses at a known excess and require loss_run_excess_2 and loss_run_excess_3 to read it, at k = 2.

**How to change or replicate it.** The run tallies are in Q2Counter.add (RL, RE), the expectation in stage_q2_selfref._runs_expected and the summary in _loss_runs. Re-run run_sample.py; add a planted check with runs drawn at a known processivity before relying on it. The spectrum is recorded beside the maintenance error rate and changes no reading; its tallies are part of the stored count state (Q2Counter.state), so a change needs that state's version raised. The Decoder and SOP change in the same edit.

**What is new against the field.** DNMT1 acts processively on hemimethylated DNA in vitro (Vilkaitis et al. 2005; Goyal et al. 2006), and post-replication remethylation rates are correlated over about 36 bp (Busto-Moner et al. 2022). This row asks, in one sample's ordinary bisulfite reads, whether maintenance losses come in runs beyond what random placement gives, using an exact per-molecule expectation. The expectation is exact for each counted molecule, so the run spectrum can be read on short plasma molecules as well as on tissue.

**In power-system terms.** *independent-outage expectation (what each element's own outage rate predicts); cascading trips: runs of consecutive outages beyond independent* (analogy). The run-length instrument compares runs of consecutive losses with independent placement, like consecutive trips along one corridor against what each element's own outage rate predicts; this input is that independent expectation. Run lengths count runs of 2 and 3 losses in a row against independent placement, like consecutive trips along one corridor beyond what each element's own outage rate predicts.

**Other inputs.** per-CpG loss rate p estimated per sample/region from the bisulfite sequencing calls; observed run-length counts N_obs(k) from calling consecutive lost CpGs along reads or sites; expected run-length counts N_exp(k) from a standard independence-null runs-test calculation (not a law constant); decoder stage_q2_selfref.py (58 entries)

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Excess of runs of 2](HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-2); [Excess of runs of 3 or more](HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-3); [Loss-run ratio](HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-ratio); [Loss runs counted](HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-runs).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Long runs need long reads with many CpGs, so short cfDNA fragments under-count them; partially converted reads produce artificial runs.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c13"></a>
### Error in firm vs loose (intermediate) tiles

**Basis:** DERIVED

**Read against.** DERIVED: Compares measured error against domain-looseness shape (EPS_DOMAIN) predicted per region.

**Question.** In 2,000-CpG tiles, does the measured held-error rate differ between firmly held (compact) tiles and loosely held (intermediate) tiles, and does that difference track the domain-looseness shape predicted region by region?

**Purpose.** Supplies the firm-versus-loose contrast for the domain law: steady-state maintenance error measured separately in firm and loose 2,000-CpG tiles, so the law's domain-looseness shape can be checked region by region.

**Equation.** `eps in firm tiles and in loose tiles, with opportunities`

**What it does.** This reads the held (maintenance-methylation) error rate separately in tiles of 2,000 CpGs classed as firm (compact, low domain looseness) and loose (intermediate domain looseness), each as errors over opportunities from bisulfite-sequencing counts. It is the region-by-region tile-line companion to the domain law: firm and loose tiles should show different held-error levels if domain looseness is really shaping the CpG error surface, so this reading supplies the firm-vs-loose contrast the law is checked against.

**IAM's Law used.** none for the value itself (it is a direct count ratio from sequencing); the resulting eps_firm/eps_loose pair is checked region by region against EPS_DOMAIN(X, LS) per IAM's Law link 1d, where LS is the domain looseness assigned to firm vs loose tiles and X is tile position/size

**How it works.** The genome is cut into tiles of 2,000 consecutive CpGs. In the same pass of Q2Counter, each tile's mean call is read from the even molecule lines (all molecules in the tile) and its isolated losses and chances from the odd lines (held molecules only). _tile_line keeps tiles with at least 200 calls, calls a tile firm when its mean call is at least 0.70 and loose otherwise, and returns the steady-state maintenance error pooled over firm tiles and over loose tiles, with the numbers of tiles and chances, and the steady-state maintenance error in four bands of tile mean call (below 0.5, 0.5-0.7, 0.7-0.85, at least 0.85). It is recorded per sample beside the maintenance error rate.

**Why it is built this way.** The law's domain term says looser domains hold less energy, so the steady-state maintenance error should be higher in loose tiles than in firm ones within one sample. Judging each tile's looseness from one half of the molecules and its steady-state maintenance error from the other half keeps a tile from judging itself (a tile with many losses would otherwise look loose because of those same losses). The 0.70 cut and 2,000-CpG tile are the same as the loose share's, so the split matches the sample's PMD fraction. The four bands show the shape of the dependence rather than one contrast.

**How it was tested.** No planted check in wire_checks.py or the release checks plants different steady-state maintenance errors in firm and loose tiles and requires _tile_line to recover them. A suitable check would plant tiles in two groups, firm and loose, with steady-state maintenance errors at EPS_DOMAIN at each group's looseness, and require the firm and loose steady-state maintenance errors to recover the planted values within their standard errors at k = 2, with tiles judged on one half and counted on the other.

**How to change or replicate it.** CUT, TILE and MIN_TILE_CALLS are constants in stage_q2_selfref.py shared with the loose share; changing them changes the PMD fraction too. The split and bands are in _tile_line; the tallies in Q2Counter.add (TE). Re-run run_sample.py and add a planted check. If the tile errors read against the law, the comparison with EPS_DOMAIN at each tile's looseness would be added in _tile_line, with its own planted check. The Decoder and SOP change in the same edit.

**What is new against the field.** Lower methylation and higher disorder in partially methylated domains are established (Lister et al. 2009; Zhou et al. 2018). This row measures the maintenance error itself in firm and loose tiles of one sample, with the two halves of the molecules kept apart, giving a within-sample test of the law's domain term without control samples. Because both halves come from the same sample, the person, the laboratory and the depth cancel in the comparison between firm and loose tiles.

**In power-system terms.** *loss accounting split by loading class* (same job). Losses are reported separately for heavily and lightly loaded sections, so the loading dependence can be checked. Steady-state maintenance error is read separately in firm and loose tiles, so the law's dependence on domain looseness can be checked region by region.

**Other inputs.** held_err_firm_tiles, held_err_loose_tiles, tile_line_n (opportunities) from decoder stage_q2_selfref.py (58 entries); domain looseness LS per tile class and tile size/position X used only on the law side (EPS_DOMAIN) for comparison, not in computing this reading

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Steady-state maintenance error by tile call](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-by-tile-call); [Steady-state maintenance error, firm tiles](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-firm-tiles); [Steady-state maintenance error, loose tiles](HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-loose-tiles); [Held slope n_h (tiles)](HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-line-n); [Tile held-error 10th percentile](HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-p10).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Loose tiles sit largely in PMDs, which arrays cover poorly and which need depth; tiles with few opportunities give unstable error rates.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c14"></a>
### PMD fraction (loose share L)

**Basis:** DERIVED

**Read against.** DERIVED: the loose share L with the boundary at the law's l* = 1/e (the field cuts PMDs by fitted segmentation)

**Question.** What fraction of the genome falls inside partially methylated domains (PMDs) — the loosely held share of the methylome, as opposed to the tightly maintained share?

**Purpose.** Reads the share of the sample's genome held loosely (in PMDs), the layout term that enters every reference the law gives for maintenance error and stray writing.

**Equation.** `L = share of 2,000-CpG tiles with mean methylation below 0.70`

**What it does.** The PMD fraction L is the share of the genome a cell keeps loosely held. IAM's Law reads it through the domain term: the reference maintenance error and the reference stray level at every CpG depend on L and the CpG's domain looseness x. L is the sample's own layout, read from its molecules, and enters every reference on the law.

**IAM's Law used.** Calls **Restore balance (held plus lost)** (`Q_CELL`); **De novo selectivity at one CpG** (`LND_DOMAIN`); **Unmethylated-side amount** (`NB_BARE`); **Methylated-side amount** (`N_HELD`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The PMD fraction L is read from the sample's own molecules in the one pass of Q2Counter (stage_q2_selfref.py). The genome is cut into tiles of 2,000 consecutive CpGs. Molecules on even lines feed the tiles: each adds its methylated calls and calls to the tile that holds its first CpG. Tiles with at least 200 calls are kept, and L is the share of kept tiles whose mean call is below 0.70 (CUT). Odd lines feed the steady-state maintenance error, so no molecule is used twice. L is the loose share every law reading takes: the domain law EPS_DOMAIN(x, L) and the amount Q_cell (1 - L) in the maintenance error rate (stage_law_expect.read), the unmethylated side's law D (stage_bare_side.score), the U/X/M law states (stage_fragments.uxm_on_law) and the Law Sphere. Beside it the counter records molecule-level shares (below 0.70, and between 0.2 and 0.8), used by no reading.

**Why it is built this way.** The law's domain term scales with (1 - L): a cell with a larger loose share feels each e-fold of looseness less, and the unmethylated side's D shifts by ln((1 - L_ref)/(1 - L)). L must therefore be the sample's own, read from its own molecules; taking it from a reference would remove exactly the change a sample may carry. Reading L and the steady-state maintenance error from alternate molecules keeps the two independent. Tiles of 2,000 CpGs average enough molecules for a stable mean; the 0.70 cut is the chain's PMD rule, kept fixed so L is comparable across samples. The minimum of 200 calls keeps thin tiles out.

**How it was tested.** The planted check W6 in wire_checks.py plants samples at a stated loose share and reads the maintenance error rate and bare score through it, so an error in passing L through would fail W6; no planted check requires Q2Counter's tile pass to recover a planted loose share directly. No planted check yet covers this. A suitable check would draw molecules over tiles of which a known share sits below the 0.70 cut, through Q2Counter, and require the loose share to recover the planted share within its binomial standard error at k = 2, at plasma-like and tissue-like depths.

**How to change or replicate it.** CUT, TILE and MIN_TILE_CALLS are constants in stage_q2_selfref.py (the tiles from hg19_tiles); they are measurement rules, not law values. Changing them changes every law reading that takes L; re-run run_sample.py, wire_checks.py W6 and W_EXACT, wire_check_entropy.py, wire_checks_fragments.py and the release check. The Decoder and SOP state the loose-share rule and change in the same edit; the atlas's own loose shares (L_ref in the dictionary) were read by the same rule, so a change here needs the atlas layout re-read for like-for-like comparison.

**What is new against the field.** PMDs were described by Lister et al. (2009), detected by segmentation tools such as MethylSeekR (Burger et al. 2013), and their hypomethylation at solo-WCGW CpGs is used as a mitotic clock (Zhou et al. 2018). The PMD fraction itself is a field quantity. What this row adds is its use: the sample's own fraction enters every reference level through the law's domain term, so a cell type's reference follows from its layout and a sample's change in L is read, not absorbed into a control group.

**In power-system terms.** *The bus's own loading that sets its expected losses.; The section's own loading that sets its expected losses.* (analogy). the maintenance error rate is loss accounting at one bus against its own expected losses. The loose share is that bus's loading: it says how much loss is expected before the actual losses are compared. The Law Sphere is the state estimator with bad-data detection. The loose share is like a section's loading: more loading, more expected losses, so the estimator first works out what this section should lose at its own loading before judging what it did lose.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.7 (the restore balance of one restore, and the pump's ceiling); 1e.10 (The unwritten side: the writer's selection step D, from M); 1e.12 (Link 3: how the unwritten side answers its domain); 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere); [Loose share L (counted)](HB_6_everything_iamcell_reports.md#res-maintenance-count-loose-share); [Inputs to the Information Sphere](HB_6_everything_iamcell_reports.md#res-sphere-inputs); [Loose share L](HB_6_everything_iamcell_reports.md#res-sphere-inputs-loose-share).

**Prior art.** Partially methylated domains first described in IMR90 fibroblasts (Lister et al. 2009); PMD hypomethylation at solo-WCGW CpGs accumulates with cell division and age and is used as a mitotic clock (Zhou et al. 2018). [what this adds](HB_A_annexes.md#prior-pmd)

**Beware.** PMD calls need enough depth across large domains to be read from the molecules.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c15"></a>
### U/X/M read fractions

**Basis:** DERIVED

**Read against.** DERIVED: each molecule's most likely law state (unmethylated, held, or the coin flip), stage_fragments.uxm_on_law; the 0.2/0.8 and 0.70 cut-offs are removed

**Question.** At a given locus, what share of sequenced DNA fragments are mostly unmethylated (U), mixed (X), or mostly methylated (M) across their CpGs?

**Purpose.** Classes each fragment at a locus as mostly unmethylated, mixed or mostly methylated, the molecule-level composition that feeds deconvolution of cfDNA and separates clean calls from mixed or partially converted fragments.

**Equation.** `shares of mostly unmethylated / mixed / mostly methylated molecules`  
*Symbols:* n_U = number of mostly-unmethylated reads at the locus; n_X = number of mixed (heterogeneous) reads; n_M = number of mostly-methylated reads; n_total = all classifiable reads covering the locus; U/X/M here are read-level fragment classes, not the law's hold number M

**What it does.** This reads out the molecule-level composition of a CpG locus from bisulfite sequencing: instead of a single average methylation level, each fragment is classed as mostly unmethylated, mixed, or mostly methylated by its own run of CpGs, which is the epiallele/epipolymorphism view of the locus. These loose shares are the raw material for deconvolving cfDNA into contributing cell types and for distinguishing clean maintenance-methylation calls from mixed, partially-converted fragments.

**IAM's Law used.** none: this is a direct read-level tally from sequencing (molecule loose shares/layout input), not a computation on IAM's Law; the law_link marks it explicitly as layout, not a law reading

**How it works.** stage_fragments.uxm_on_law reads the sample's molecules from the fragment pass (stage_fragments.pat_pass), tallied as counts of (calls, written calls). For the sample's PMD fraction L, _law_states gives the law's three per-call written probabilities at the reference looseness l* = 1/e: held, 1 - q with q = EPS_LAB(EPS_DOMAIN(l*, L)); unmethylated, STRAY_DOMAIN(l*, L, KAPPA_POOLED); and the coin flip, CEILING_EPS = 1/2, the full surface. Each molecule with at least the minimum calls (six) is assigned the state with the highest binomial likelihood k ln p + (n - k) ln(1 - p). The output is the shares U (unmethylated), X (coin flip) and M (held), with counting standard errors, the law's three levels used, and the loose share. The older cut-off shares leave the bundle.

**Why it is built this way.** The field's U/X/M classes use fixed cut-offs on a molecule's methylated fraction. The law supplies the three natural states instead: a held mark at the law's per-call level, an unmethylated site at the law's stray level, and the coin flip that marks the full surface. Assigning each molecule by likelihood among those three uses its length properly (a short molecule is less certain) and needs no cut-off. The X share is then writing toward the full surface, right of the reference point. KAPPA_POOLED is used for the unmethylated level because the pass has no single cell's own kappa; it is flagged in the rule text.

**How it was tested.** The planted check W_FRAG_PAT in wire_checks_fragments.py plants molecules from three cells in known states on a tiny atlas v3 and requires the law U/X/M shares to recover the planted state shares, and requires the old cut-off U/X/M keys to have left the bundle. The plant uses the same law states the reading uses, so the check confirms the assignment and the bookkeeping; a plant with a known share of coin-flip molecules among short molecules would further show how the shares behave at plasma lengths.

**How to change or replicate it.** EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN, CEILING_EPS, L_STAR and KAPPA_POOLED are computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. The assignment is in stage_fragments.uxm_on_law and _law_states; the minimum calls come from stage_q2_selfref.QUAL_MIN_CALLS. Re-run run_sample.py and wire_checks_fragments.py (W_FRAG_PAT). The documentation names the three classes in the field's words (unmethylated, mixed, methylated) and states how each is assigned; they change together. A change to the minimum calls changes which molecules are classified and must be re-checked at plasma depth.

**What is new against the field.** U/X/M fragment classes were introduced with the human methylation atlas (Loyfer et al. 2023, wgbstools), with cut-offs on each fragment's methylated fraction. This row keeps the field's three classes and names but assigns each molecule by likelihood among the law's three derived states at the sample's own PMD fraction, so the classes are set by physics rather than by cut-offs, and X is read as writing toward the full surface.

**In power-system terms.** *pole-discordance status (all poles closed, poles disagree, all poles open)* (same job (link weak: for review)). A breaker's poles should all be closed or all open; a pole-discordance check reports when they disagree. Each fragment at a locus is classed as mostly unmethylated, mixed or mostly methylated across its CpGs, giving the molecule-level state composition of that locus.

**Other inputs.** bisulfite-converted sequencing reads at the locus; per-read CpG count and per-CpG methylation calls; the U/X/M classification threshold on fraction of methylated CpGs per read; locus definition from the genome annotation; produced by decoder stage_q2_selfref.py (58 entries)

**What it produces.** [U/X/M molecule fractions on the law](HB_6_everything_iamcell_reports.md#res-fragment-channel-uxm).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Short fragments with few CpGs are hard to classify; partially converted fragments fall into the mixed class; low depth gives few molecules per locus.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c16"></a>
### Mitotic clock (epiTOC2) gain and loss

**Basis:** MEASURED

**Read against.** MEASURED LAYOUT: published clock sites (epiTOC2) placed on atlas v3; their readings use the law's levels

**Question.** At the 163 epiTOC2 clock CpGs, how much of the measured departure is held (maintenance-methylation) error versus gain (de novo-methylation) error, within a site-count tolerance of +/-25?

**Purpose.** Splits the departure at the 163 published mitotic-clock CpGs into held (maintenance) error and gain (de novo) error, reading the tissue's cumulative division history.

**Equation.** `held and gain errors at the 163 epiTOC2 CpGs +/- 25`  
*Symbols:* error_held(site_i) = departure at CpG i attributable to maintenance methylation by DNMT1 carried forward each division; error_gain(site_i) = departure at CpG i attributable to de novo methylation by DNMT3A/B gained over divisions; N = count of epiTOC2 clock CpGs scored, nominal 163, with a working tolerance of +/-25 sites depending on panel coverage

**What it does.** epiTOC2 is a mitotic-clock panel of CpGs chosen because their methylation moves in a division-dependent way, so the held versus gain split at these 163 sites is read out as a proxy for cumulative stem-cell division history. Separating held (maintenance) error from gain (de novo) error at this fixed panel is what lets the clock be used downstream for mitotic-rate. The +/-25 reflects that not every sample retains full coverage of all 163 designated CpGs after quality filtering.

**IAM's Law used.** none: this is a direct measured readout at a fixed, literature-defined CpG panel, not a law computation; the input itself marks it 'not a law reading'

**How it works.** run_sample._site_counts counts, in every sequencing reading, the held and gain sides at the published mitotic-clock CpGs. The clock CpGs come from stage_entropy_law.clock_cpgs, keyed by CpG number in the shipped file (Runtime Matrices/Clock_Sites, epiTOC2 sites for atlas v3); each is widened to the 25 CpGs on either side, which covers the islands these clock sites sit in. stage_q2_selfref.count_pat_sites then reads the molecule file once at those CpGs, by the counter's own rules: on held molecules (at least six calls, at least 80 % methylated) isolated losses over interior chances, and on unmethylated molecules (at most 20 % methylated) isolated gains over chances. _lab_sites puts the gain rate also on the atlas's conversion scale with stage_conv_corr.to_ref. The counts are recorded beside the maintenance error rate and change no reading.

**Why it is built this way.** The mitotic-clock CpGs are islands that gain methylation with cell division, so writing at them is a direct, published marker of division history; counting both sides there, with the same isolated-call rules used genome-wide, puts the clock on the same footing as the law's held and unmethylated sides. Using the counter's own rules, not array beta values, lets one sequencing sample be read at the clock sites. Keying the sites by CpG number removes the dependence on an older array-to-sequencing key. The gain rate is put on the atlas's conversion scale because a library's non-conversion adds false gains, which would otherwise read as writing.

**How it was tested.** The check W_CLOCK_V3 in wire_checks_decisions.py requires the shipped clock file to read back exactly as sorted CpG numbers and the builder to key a specified probe list exactly. W_RETIRED requires _site_counts to read no older atlas key and to use clock_cpgs. No check yet covers whether the held and gain counts at the clock sites recover the expected values.

**How to change or replicate it.** The site list is the file read by stage_entropy_law.clock_cpgs (built with build_clock_key from the published probe list and the atlas sites layer); the widening (25 CpGs) is in run_sample._site_counts; the counting rules are in stage_q2_selfref.count_pat_sites; the conversion step in stage_conv_corr. Re-run run_sample.py and wire_checks_decisions.py (W_CLOCK_V3, W_RETIRED). A new clock file is a new versioned input with its manifest entry. The Decoder and SOP name the clock sites and the counting rules and change in the same edit.

**What is new against the field.** epiTOC2 (Teschendorff 2020) estimates cumulative stem-cell divisions from methylation gain at 163 clock CpGs on arrays. This row reads the same CpGs, with their neighborhoods, on whole-genome bisulfite molecules, counting isolated gains and losses by the same rules the chain uses for the law's two sides. It does not compute the epiTOC2 score; it gives one sequencing sample's writing and loss at the clock sites on the counter's scale.

**In power-system terms.** *operation counter on a breaker; operation counter* (analogy; no counterpart). The clock counts how many times the cell has copied itself, from marks that drift with each division, like a breaker's operation counter. Clock gain per division.

**Other inputs.** the 163-CpG epiTOC2 site list and its held/gain error definitions, from epiTOC2 (Teschendorff 2020); bisulfite-sequencing-derived methylation calls per site from the sequencing platform; site-count tolerance of +/-25 from panel coverage in the data

**Why it is measured, not derived.** the identity and count of the 163 epiTOC2 CpGs, and the held/gain split at each, is a fact of the published clock's genomic annotation (epiTOC2, Teschendorff 2020) and of which sites the sequencing run actually covers (+/-25) — IAM's Law supplies reference levels and hold/stray behavior generically, it does not pick out which 163 specific CpGs define this clock or how many of them a given sample covers

**What it produces.** [Mitotic clock sites (epiTOC2): gains and losses](HB_6_everything_iamcell_reports.md#res-maintenance-sites-epitoc2).

**Credit.** epiTOC2 (Teschendorff 2020)

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Not every sample covers all 163 clock CpGs after quality filtering (the tolerance is plus or minus 25 sites), so the split rests on fewer sites in thin samples.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c17"></a>
### Late- vs early-replication hypomethylation

**Basis:** DERIVED

**Read against.** DERIVED: late vs early replication departures from the law's level

**Question.** How does the held-error rate of CpG methylation differ between late-replicating and early-replicating genomic domains, and across cell families, as read from replication timing data?

**Purpose.** Compares maintenance error in late-replicating with early-replicating DNA, overall and by cell family, a summary line on where steady-state maintenance error concentrates; in a mixture the answer is each cell scored on the law.

**Equation.** `eps_late / eps_early by Repli-seq timing (and by family)`

**What it does.** The ratio of maintenance error in late-replicating to early-replicating DNA (Repli-seq timing domains), overall and by cell family. A summary line only: in a mixture the answer is each cell scored on the law.

**IAM's Law used.** none: replication timing bins (early vs late S-phase) are a genomic/structural annotation from Repli-seq, and the eps_late/eps_early ratio is a direct measurement on that annotation, not a per-cell held/unmethylated state; the law's EPS_LAW, E_DOMAIN and STRAY_DOMAIN pieces score a cell's own domain looseness and loose share after deconvolution, they do not take replication-timing coordinates as input

**How it works.** run_sample._site_counts reads, in every sequencing reading, the held and gain errors by replication timing. stage_q2_selfref.timing_runs loads the frozen replication-timing thirds (Runtime Matrices/Replication_Timing, built from 15 ENCODE UW Repli-seq tracks): run starts on the CpG index and a label per run (early, mid, late, or none). count_pat_timing reads the odd molecule lines, places each molecule by the timing third of its first CpG, and on molecules with at least six calls counts, by the counter's rules, isolated losses on held molecules (at least 80 % methylated) and isolated gains on unmethylated molecules (at most 20 %), with chances. It returns per third the steady-state maintenance error, gain error, counts and molecules. count_pat_timing_sets does the same in one pass for the blood, endothelial and epithelial timing references. The counts are recorded beside the maintenance error rate.

**Why it is built this way.** Late-replicating DNA has less time for maintenance after replication, so maintenance loss is expected to concentrate there; reading the steady-state maintenance error by timing third, within one sample, tests that without any control samples. Using each family's own timing reference matters because replication timing differs between blood, endothelial and epithelial cells. Placing whole molecules by their first CpG keeps each molecule in one third, and the same isolated-call rules as the genome-wide counter keep the thirds comparable with the maintenance error rate. The gain side is counted too, because writing and loss can move differently with timing.

**How it was tested.** No planted check in wire_checks.py or the release checks plants steady-state maintenance errors that differ by timing third and requires count_pat_timing to recover them. A suitable check would plant steady-state maintenance errors at a known excess in late-replicating thirds, through count_pat_timing on synthetic molecule lines with a synthetic timing reference, and require the late, mid and early steady-state maintenance errors to recover the planted values within their binomial standard errors at k = 2.

**How to change or replicate it.** The timing references are the frozen .npz files under Runtime Matrices/Replication_Timing (a new reference is a new file and version); the counting rules are in stage_q2_selfref.count_pat_timing and count_pat_timing_sets (QUAL_MIN_CALLS, QUAL_MIN_METH, QUAL_MAX_METH); the wiring is in run_sample._site_counts. Re-run run_sample.py and add a planted check. The Decoder and SOP name the timing references and change in the same edit; a family timing reference added later needs its own file and an entry in count_pat_timing_sets.

**What is new against the field.** Hypomethylation of late-replicating DNA and partially methylated domains is established (Berman et al. 2012; Zhou et al. 2018), shown by comparing levels across samples. This row measures the maintenance error itself, as isolated losses on held molecules, by replication-timing third within one sample, and with cell-family-specific timing references. Using the counter's isolated-loss rule keeps this reading on the same footing as the maintenance error rate, so the two can be read together for one sample.

**In power-system terms.** *restoration order: last energized, least time to settle* (analogy; no counterpart). Late-replicating DNA is copied last before the next division, so its marks have the least time to be restored, like the last load picked up in a restoration having the least time to settle before the next event.

**Other inputs.** Repli-seq early/late timing tracks, cell-family labels from the atlas, solo-WCGW probe set (field_ref: solo-WCGW / late-replication loss), stage_q2_selfref.py decoder producing 58 entries, chain_key iam_a.sites.timing and timing_by_family

**In the chain.** [stage_q2_selfref.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_q2_selfref.py)

**What it produces.** [Copy timing: early against late replicating](HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing); [Copy timing by tissue family](HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing-by-family).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** In a mixture the whole-sample ratio blends cell families, so read the per-family lines; replication-timing domains come from external tracks and may not match every cell type.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c18"></a>
### Whole-sample maintenance error in a mixture

**Basis:** DERIVED

**Read against.** DERIVED: Compares bulk eps_sample to recombined per-cell-type law expectations eps_g(law) weighted by deconvolved shares f_g.

**Question.** When a bulk or plasma cfDNA sample is a mixture of cell types, does its measured maintenance-methylation error rate match what the law predicts once you deconvolve the sample into cell-type shares and read each type's own maintenance-error line?

**Purpose.** Checks that the whole-sample maintenance error of a cfDNA or bulk mixture equals the recombination of each deconvolved cell type's law reading by its share, a consistency line on top of the per-cell answer.

**Equation.** `A_mix = eps_sample / sum_g f_g eps_g(law)`  
*Symbols:* {'A_mix': 'whole-sample maintenance-error consistency ratio; 1 means the bulk read matches the share-weighted recomposition of the per-cell-type law reads', 'eps_sample': 'measured whole-sample (bulk/plasma cfDNA) maintenance methylation error rate, read from bisulfite sequencing of the mixture', 'g': 'index running over the cell types present in the mixture', 'f_g': 'deconvolved fraction (share) of cell type g in the sample, from the atlas/deconvolution step', 'eps_g(law)': "the law's maintenance-error reading for cell type g, i.e. EPS_DOMAIN evaluated at that cell type's domain looseness (the per-cell-type reading carried in [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16))"}

**What it does.** Plasma and other bulk cfDNA samples are mixtures of several cell types, so the field's own order of operations is deconvolve first, then score each cell type on the law; this row checks that the whole-sample maintenance-methylation error you actually measure is consistent with simply recombining those per-cell-type law reads using each type's deconvolved share. It is a summary/consistency line sitting on top of the real per-cell answer, not a replacement for scoring individual cell types, and matters for catching cases where the bulk CpG error looks off only because of mixture composition rather than any single cell type's writing.

**IAM's Law used.** Calls EPS_DOMAIN per cell type (the per-cell-type maintenance-error reading held in [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16)) and combines those values with the deconvolved cell-type shares f_g to build the share-weighted denominator; the numerator eps_sample is the directly measured whole-sample value, not a law output.

**How it works.** stage_entropy_law.mixture_maintenance reads the whole-sample summary of the Law Sphere on the atlas v3 (stage_law_sphere.reading_v3, 'whole'). There, isolated losses are counted on qualifying held molecules over all pixels except pile-ups, and set against the counter's exact expectation under the law in the sample's own cells: each pixel's law steady-state maintenance error mixed at the Deconvolver's shares, converted to a per-call loss and walked molecule by molecule. The ratio is put on the atlas laboratory's term with A_CONTROL_FREE. mixture_maintenance takes that ratio and its standard error, forms the operating half-width OPERATING_HALFWIDTH(se/A, SD_PERSON_LN_HELD) at k = 2, states inside or exceedance, and prints the floor and ceiling on the same scale (A_CONTROL_FREE at FLOOR and at CEILING_EPS). Each found cell's own maintenance score on the law is listed beside it.

**Why it is built this way.** A plasma or blood sample is a mixture, so the law's expected steady-state maintenance error is the mixture of each found cell's law error at its share; a single cell type's line would not apply. The exact molecule-level expectation is used because the counter only counts isolated losses on molecules that qualify (at least six calls, at least 80 % methylated), which compresses a per-CpG expectation; the exact walk removes that bias, so a sample on the law reads 1. The laboratory term enters as a pure divisor because it is a calibration of the instrument, measured by role. The whole-sample number is a summary line: the law is scored cell by cell, and the cells say which organ sits right of 1.

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py) leg (g) builds a mixture on the law and requires mixture_maintenance to read 1 inside the operating range, and a mixture planted at 1.3 times the law to read 1.3 with exceedance above. The planted checks W3 and W_EXACT in wire_checks.py check the underlying whole-sample ratio against a brute-force exact expectation and require the laboratory term to act as a pure divisor.

**How to change or replicate it.** ATLAS_TERM_LAW, SD_PERSON_LN_HELD, FLOOR, CEILING_EPS, A_CONTROL_FREE, and OPERATING_HALFWIDTH are constants in stage_law_constants.py, computed from the law's measured inputs. Changes are made there and the chain's checks are rerun. The whole-sample ratio is built in stage_law_sphere.reading_v3 (summ, exact_ratio) and expect_v3; the summary is produced in stage_entropy_law.mixture_maintenance. Rerun run_sample.py, wire_checks.py W3 and W_EXACT, wire_check_entropy.py, and the release check. The Decoder and SOP describe the whole-sample number as a summary line beside the per-cell scores; that wording changes with the code.

**What is new against the field.** The field deconvolves mixtures (for example Loyfer et al. 2023) and measures maintenance fidelity in purified material (Laird et al. 2004; Fu et al. 2010), but has no expected maintenance error for a mixture. This row computes the law's expected steady-state maintenance error for the sample's own cell mixture and reads the whole sample against it, with an operating range, while keeping each cell's own score on the law as the answer. It is a consistency and summary line, not a diagnosis.

**In power-system terms.** *summation metering (station total against the share-weighted feeders)* (same equation). A station's loss rate equals the sum of each feeder's loss rate weighted by its share of the energy; a mismatch means a meter or an account is wrong. The whole-sample maintenance error is checked against each cell's law error weighted by its share, a consistency line beside the per-cell answer.

**Other inputs.** eps_sample (measured from bisulfite sequencing of the whole sample/plasma); f_g cell-type fractions (measured, from the atlas-based deconvolution step); eps_g(law) per cell type (law reading via EPS_DOMAIN, carried from [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16)'s per-cell-type output, itself keyed to each cell type's layout/domain looseness).

**What it produces.** [Whole-sample maintenance in a mixture](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture); [Whole-sample maintenance in a mixture](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-beside); [Each cell's part](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-each-cell); [Steady-state maintenance error (mixture)](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-held-error); [The law's steady-state maintenance error (mixture)](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-law-held-error); [Maintenance error rate (mixture)](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate); [Its standard error](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate-se); [Operating range half-width (mixture)](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-halfwidth-ln); [Operating range (mixture)](HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-range).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** A cell type missing from the atlas leaves part of the mixture unscored; deconvolution shares with wide uncertainty carry straight into the expectation.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-c20"></a>
### Retention energy per CpG (map, kT)

**Basis:** DERIVED

**Read against.** DERIVED: Reference is E_OF_EPS applied to law's domain eps, i.e. E_OF_EPS(EPS_LAB(law eps)), a law-module quantity.

**Question.** How much energy, in kT, holds each unit's methylated CpGs, along the genome?

**Purpose.** Will lay out the retention energy unit by unit along the genome, with its counting band beside the law's reference at each unit's domain looseness, as a map of where the hold is strong or weak.

**Equation.** `E_u = kT ln((1 - eps_u)/eps_u) at every unit u, with its counting band`

**What it does.** The retention energy reading laid out unit by unit: E_u = kT ln((1 - eps_u)/eps_u) from each unit's own maintenance error, with its counting band, beside the law's reference at that unit's domain looseness. A map of where the hold is strong and where it is weak.

**IAM's Law used.** Calls **Retention energy of a methylated CpG** (`E_HOLD`); **Restore balance (held plus lost)** (`Q_CELL`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference retention energy at one CpG** (`E_DOMAIN`); **Retention energy from an observed error** (`E_OF_EPS`).

**How it works.** stage_entropy_law.retention_map reads the sample's held-error counts per Law Sphere pixel (isolated losses over chances on qualifying held molecules) and the law's expected steady-state maintenance error per pixel from the expected point on the atlas v3. Pixels with at least the Law Sphere's minimum chances, a finite law error, no pile-up and 0 < losses < chances enter. For each pixel u it computes the steady-state maintenance error h_u, its binomial standard error, and the retention energy E_u = E_OF_EPS(h_u) = ln((1 - h_u)/h_u) in kT, with a counting band E_OF_EPS(h_u -/+ 2 se), and the law's energy at the same pixel, E_OF_EPS(EPS_LAB(law error)). It writes the map (unit, E, band, law E, chances) to a compressed table and returns a summary: the whole-sample energy and band, the law's whole energy, E_hold, the 10th, 50th and 90th percentiles of pixel energies, and the shares of pixels whose band contains, lies below or lies above the law's energy.

**Why it is built this way.** Boltzmann's two-state odds turn a steady-state maintenance error into the energy that holds the mark, so the record can be read as a map of hold strength in kT, the law's own unit; the law's reference is E_hold (3.066 kT in the law module) adjusted at each pixel for its domain looseness and the sample's cells. The law's value is passed through the laboratory's term (EPS_LAB) because the sample's counts are read on that laboratory's instrument. The band is per pixel and from counting alone, so a pixel outside it differs from the law by more than its own counting noise. The map form lets a reader see where along the genome the hold is weaker or stronger than the reference point.

**How it was tested.** The planted check W_ENTROPY (wire_check_entropy.py) leg (h) plants a sample on the law and requires the whole-sample energy to equal the law's energy and the law's energy to lie inside at least 95.4 % (minus two standard errors) of the pixel bands, pooled over plants. Leg (h) is pooled over independent plants as the other entropy-family legs are, through the same retention_map function the one command calls, so a change to E_OF_EPS or EPS_LAB in the law module would fail it.

**How to change or replicate it.** E_OF_EPS, EPS_LAB, E_HOLD, and the domain law are computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. The pixel filter (stage_law_sphere.MIN_OPP, pileup_mask), the band width (2 se), and the summary quantiles are in stage_entropy_law.retention_map; the expected point comes from stage_law_sphere.expect_v3. Re-run run_sample.py and wire_check_entropy.py. The map file NAME_retention_energy.csv.gz is produced by the run, with its name taken from the sample's output name. Its columns are described in the Decoder and SOP and change together with the code.

**What is new against the field.** informME (Jenkinson et al. 2017) computes methylation potential energy landscapes from whole-genome bisulfite data with an Ising model whose parameters are fitted to the data; Sanchez and Mackenzie (2016, 2023) apply Landauer's bound to methylation changes. This row reads the energy that holds each mark directly from the sample's own maintenance error, in kT, pixel by pixel with a counting band, and sets it beside the law's derived energy at the same pixel. The map is a measurement against a derived reference, not a fitted landscape.

**In power-system terms.** *voltage contour map (each bus against its own schedule)* (same job). Each bus's voltage is drawn against its own scheduled value, so weak areas show at a glance. The retention energy at each unit is drawn beside the law's reference at that unit's own looseness, with its counting band, as a map of where the hold is strong or weak (planned).

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); the sample's observed maintenance error

**Derivation.** Derived in the long form: 1e.6 (The reference point: the maintained hold, from M alone); 1e.7 (the restore balance of one restore, and the pump's ceiling); 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Retention energy per pixel](HB_6_everything_iamcell_reports.md#res-law-sphere-retention-energy).

**Prior art.** Maintenance (DNMT1) fidelity measured by hairpin-bisulfite sequencing: about 0.96 per site per cell division at the FMR1 CpG island (Laird et al. 2004); DNMT1 95-96 % on hemimethylated DNA in vitro; mean failure of maintenance 0.024 per site after correcting bisulfite conversion error (Fu et al. 2010); dyad-level DNMT efficiencies in mouse ES cells (Arand et al. 2012). [what this adds](HB_A_annexes.md#prior-maintenance)

**Beware.** Units with few opportunities give wide bands; conversion artifacts lower the energy locally.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
