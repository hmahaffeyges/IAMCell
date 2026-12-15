[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


<a id="sec-deconvolver"></a>
## 4.3 Identification: the Deconvolver and its tools

Which cells are present and in what share. Two Deconvolvers share one order (mask, calibrate, weigh, call, confirm, map) and one confirmation rule: the sequencing Deconvolver on Atlas_IAMCell v3 and the array Deconvolver on IAM-Atlas v2.1, listed first, side by side; then the tools they use, each cell confirmed across independent families of evidence, and each cell scored on IAM's Law inside the mixture.

| Row | Question | Basis |
|---|---|---|
| [The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)](#row-b01) | What share of this sample's DNA (for example cfDNA in plasma) comes from each cell type, and how much error attaches to that share? | DERIVED |
| [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](#row-r04) | What share of each blood or atlas cell type contributes to a given array sample's methylation signal at the IAM-Atlas v2.1 marker CpGs? | MEASURED BY ROLE |
| [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](#row-b41) | On an array sample, which cells are present, confirmed by the evidence an array can give? | STATISTICS (on the atlas's measured levels) |
| [Array composition (constrained internal linear combination)](#row-t33) | Which cell types make up an array sample? | STATISTICS |
| [The array's own calibration line (offset and gain before the call)](#row-b45) | Before any cell is named on an array, what offset and gain does this array's level scale carry, so that a platform shift is not read as a cell? | MEASURED BY ROLE |
| [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](#row-b02) | After deconvolving a mixed methylation sample into its candidate cell-type fractions, which of the atlas's 74 searched cell types can be called genuinely present once the risk of false calls from testing so many types at once is controlled for? | DERIVED |
| [Small-share credible interval](#row-b03) | When a deconvolved cell type's fractional contribution to cfDNA is small and sits near the zero edge of the simplex, what is the 5-95% credible interval for that fraction? | DERIVED |
| [Lineage-level fraction (cell types the reference cannot separate)](#row-b04) | When the reference panel's methylation signatures for several cell types are too correlated to resolve, what is the combined share of plasma cfDNA that belongs to that whole group (lineage), reported as one number instead of several unreliable ones? | DERIVED |
| [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](#row-b05) | How do we pull out one cell type's methylation signal from a mixed cfDNA sample while deliberately zeroing out the contribution of its closely related sibling cell types and the instrument's own offset? | DERIVED |
| [Deconvolution goodness of fit (residual, unexplained signal)](#row-b06) | After fitting the cell-type mixture to a cfDNA or bulk methylation profile, does the fitted mixture actually explain the observed methylated/unmethylated counts at the marker CpGs, unit by unit, or is there a cell type the atlas does not contain? | DERIVED |
| [Platform calibration line (offset and gain of methylation levels)](#row-b07) | What offset and gain convert a sequencing platform's reported methylation level into the true fraction of methylated CpGs, as pinned by a channel blind to sample identity? | MEASURED BY ROLE |
| [Sample identity / purity check (declared cell type vs measured)](#row-b09) | Does the cell type declared for this sample on the sample sheet agree with the cell type the Deconvolver actually finds in the methylation mixture? | RULE |
| [Joint unknown component (reference-free extra column in cfDNA deconvolution)](#row-b10) | When deconvolving a plasma cfDNA methylation profile into known cell types, is there a share of the signal that belongs to a cell type the atlas does not contain, and how large is that share across the sample set? | STATISTICS |
| [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](#row-b12) | Given the string of methylation calls carried on one cfDNA fragment, what is the probability that the fragment came from each candidate cell type? | DERIVED |
| [Methylation-level deconvolution with physics-based reference channels](#row-b13) | In a mixed-cell-type or cfDNA bisulfite-sequencing sample, what held (methylated) and bare (unmethylated) reference tally should each cell type contribute at its classed CpGs so the mixture's methylation level can be deconvolved into cell-type fractions? | DERIVED |
| [Sibling-pair markers](#row-b14) | Between two closely related cell types, which CpG sites carry the methylation difference large enough to tell them apart, and how does each individual sequenced DNA fragment read at those sites? | STATISTICS |
| [Anomalous read detection, then tissue of origin (score first, identify after)](#row-b15) | Which cfDNA fragments carry a block of methylation states that departs from the operating range on held or bare CpGs, and once such a fragment is flagged, which cell type's layout does its remaining pattern match? | DERIVED |
| [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](#row-b16) | Inside a mixture, how far does each identified cell type's own maintenance error sit from the law's reference error at that cell's layout? | DERIVED |
| [Per-cell de novo methylation rate in a mixture (bare score per cell)](#row-b17) | Once a plasma mixture has been deconvolved into its component cell types, how does each called cell type's de novo methylation rate at its own distinguishing CpG sites compare with the rate IAM's Law predicts for that cell type's layout? | DERIVED |
| [Sporadic de novo errors versus coordinated methylation blocks on one read](#row-b18) | On a single sequenced molecule, does the pattern of methylated CpGs look like independent stray writing error, or does it look like a coordinated block of methylation (maintenance or de novo activity acting together)? | DERIVED |
| [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](#row-b19) | After the reads for a plasma sample have been sorted to candidate cell types, how strong is the combined evidence, pooled across all of that cell type's marker CpG sites, that this cell's signature is actually present in the mixture? | DERIVED |
| [Cell-type consistency check (law fingerprint check)](#row-b20) | After a found cell in a plasma mixture has been assigned to a cell type by the deconvolver, how far does its own methylation-derived law fingerprint sit from that type's expected operating point, measured in units of the type's own spread? | MEASURED BY ROLE |
| [Unknown cell type (reference-free deconvolution catch-all column)](#row-b21) | When a plasma cfDNA mixture is deconvolved without matching every component to an atlas cell type, what methylation-state share should the law assign to the left-over, unidentified component? | DERIVED |
| [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](#row-b22) | In plasma cfDNA, does the short-to-long fragment ratio differ between loose and highly methylated domains, and can that split be used as a fragmentomic proxy for domain looseness in deconvolution? | DERIVED |
| [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](#row-b23) | In a plasma cfDNA mixture, what share of the coverage dip at each cell type's unmethylated runs (open chromatin) comes from that cell type? | MEASURED |
| [Nucleosome positioning sharpness by domain (fuzziness)](#row-b24) | How tightly are nucleosomes kept in phase within a domain of a given domain looseness x, as read from the spread of fragment end positions? | DERIVED |
| [Fragmentomics versus methylation discordance per cell](#row-b25) | In the same plasma cfDNA sample, do the cell-type shares read from nucleosome footprint patterns agree with the cell-type shares read from the Deconvolver's methylation-based unmixing? | MEASURED |
| [Mixture check (second lineage above its limit)](#row-b26) | After deconvolution (or for a sorted sample), does a second lineage/tissue group's fraction exceed the mixture threshold, marking the sample as mixed rather than single-lineage? | DERIVED |
| [Dominant cell type and its share](#row-b27) | In this sample's methylation mixture, which cell type contributes the largest share, and what is the uncertainty on that share? | MEASURED |
| [Unmethylated runs where every cell type is methylated (loss side of score first)](#row-b28) | On fragments covering CpGs that the atlas says every cell type holds methylated, how often does a run of three or more consecutive unmethylated calls occur, per million fragments, and how does that observed rate compare with the law's expectation built from eps_law? | DERIVED |
| [Each cell against the person's own other cells (organ-specific departure)](#row-b29) | Does this cell depart from the person's own other cells in the same sample, by more than its own part of the person-to-person width? | DERIVED |
| [Shared offset of all cells of one sample (sample-level check)](#row-b30) | Have all of this sample's cells moved together by more than the person's own sixth allows (a laboratory, handling or whole-person effect rather than one organ)? | DERIVED |
| [Identification preparation (masks, calibration line and read-half noise before the call)](#row-b31) | Before any cell is named, which markers can be trusted, what is the sample's own gain and offset on the law's scale, and how noisy is each marker? | IAM's Law plus measured layout |
| [Candidate confirmation by its own evidence (reliability by injection, second method)](#row-b32) | Is each cell the Deconvolver calls really present, or is it absorbing signal nothing else explains? | statistics on the law's reference |
| [Marker confidence map (where the named cells cannot explain the sample)](#row-b33) | At which markers does the fit of the named cells fail, where an unnamed cell would show? | statistics |
| [Candidate witnesses (independent evidence for each called cell before its scores are reported)](#row-b34) | Do the chain's other readings agree that each called cell is present? | statistics |
| [Marker halves: the call on two disjoint halves of the identifying CpGs](#row-b35) | Does each called cell show in both halves of the identifying CpGs, with shares that agree, so its presence does not rest on chance in one set of markers? | STATISTICS (on the law's levels) |
| [The Information Sphere's with-and-without test for each candidate cell](#row-b36) | Does the whole genome, outside the call's own markers, sit closer to the law's expected state with this cell present than without it? | IAM'S DERIVED LAW (expected levels) with statistics (jackknife error) |
| [The restore balance on a candidate cell's own molecules](#row-b37) | At the cell's own unique held runs, do the molecules read as this cell keep the law's maintained balance of restores to losses, and are they there? | IAM'S DERIVED LAW |
| [Evidence families: the confirmation rule for each candidate cell](#row-b38) | Is the cell's presence backed by evidence independent of the call, rather than by several methods reading the same markers? | STATISTICS (decision rule) |
| [Is each called cell needed? Its share at its own unmethylated runs](#row-b44) | Does a called cell actually carry its share where only it can leave a trace, or is it standing in for a tissue the atlas does not hold, or for a relative? | None |
| [Identification side by side: every tool's finding for each candidate cell](#row-b39) | For each candidate cell, what did every identification tool find, and where do they agree? | STATISTICS (comparison) |
| [Every flagged place side by side, named with its genes](#row-b40) | Where in the genome do the readings depart from the law, which readings flag each place, and which genes sit there? | IAM'S DERIVED LAW (each flag) with statistics (calls) |
| [The nucleosome footprint as a witness of a called cell's presence](#row-b42) | Does the plasma's fragment coverage dip at a called cell's own open chromatin as deeply as its share predicts? | STATISTICS (on measured runs) |
| [Fragment places: footprint blocks and size bins, named with their genes](#row-b43) | Where along the genome do the plasma's fragments show open chromatin of a particular cell, or a shift toward shorter or longer fragments? | STATISTICS (on measured runs and bins) |

<a id="row-b01"></a>
### The sequencing Deconvolver: cell-type composition from sequencing (Atlas_IAMCell v3)

**Basis:** DERIVED

**Read against.** DERIVED: Shares are fitted against the reference computed in stage_law_constants.py from the law's measured inputs.

**Question.** What share of this sample's DNA (for example cfDNA in plasma) comes from each cell type, and how much error attaches to that share?

**Purpose.** Splits a mixed sample, such as plasma cfDNA, into the share of DNA from each cell type with an error on every share, so that a change in mixture is never read as a change in a cell's operating point. It runs before any cell type is scored on the law: identify by address first, then score by performance.

**Equation.** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**What it does.** Deconvolution splits a mixed sample's overall methylation signal into the proportional contributions of its constituent cell types using marker CpGs whose reference methylation levels are known, so that a change in mixture is never read as a change in a cell's operating point. The shares are fit by non-negative least squares (so no cell type can carry a negative share) and the errors are propagated by a block jackknife that carries the person-to-person mismatch and its correlation between neighboring marker units. This step has to run before any cell type is scored on the law: the field identifies cell types by their methylation address first, and only then scores the identified cell on the law's performance.

**IAM's Law used.** none: this row solves the sample mixture (non-negative least squares fit of cell shares, block-jackknife errors) rather than reading the law directly; the dictionary entries mu_{g,i} it fits against are assembled upstream from each cell type's layout combined with the law (held level 1 - EPS_LAW, bare level 1/(1+D) built from M), but the deconvolution equation itself calls no IAM's Law function (per rule 7: identify by address first, then score by performance)

**How it works.** Splits one sample into the share of DNA from each cell type, at the Deconvolver's marker CpGs (Atlas_IAMCell_v3: 74 cell types, 6,646 marker CpGs). The chain's per-CpG counter gives each marker's level y_i and calls n_i; the chain's laboratory correction puts the levels on the atlas's scale first. Each cell's reference level at a marker is IAM's Law's level where the atlas layout classes that cell held (1 - q, with q = T x EPS_DOMAIN(x, L)) or unmethylated (STRAY_DOMAIN(x, L, kappa)), and the measured atlas level where it is loose or unclassed. The main stage (stage_seq_atlas.deconvolve_v3, called by stage_v4.stage_d21) solves y = A f + noise by weighted least squares with weights fixed before the data are read (counting variance p(1 - p)/n plus the person spread sum f^2 S^2, at equal shares), one condition sum f = 1, unconstrained in sign. Each share's u comes from the sandwich covariance at the fitted shares; interval share +/- 2u; detected when it excludes 0; raw_sum printed. Output: cell_shares, per cell, per sample.

**Why it is built this way.** Identify by address first, then score by performance: a change in the mixture must never be read as a change in a cell's writing. Weights fixed at equal shares keep the shares linear in the levels and unbiased; weights refitted from the fitted shares pulled every planted share low. The fit is not clipped at zero, because a clip gives absent cells a positive share taken from present ones; a cell whose interval holds 0 is reported as not detected with its upper limit. raw_sum away from 1 says a cell is missing from the atlas. The held and unmethylated reference levels come from M and each cell's own layout, so the reference carries no one laboratory's counting noise; loose levels stay measured because the layout classes them loose (measured by role).

**How it was tested.** W_IDENT_SHARES: planted mixtures on the v3 reference read back unbiased, and share +/- 2u covers at its stated rate. W_LAWREF (wire_checks_lawref.py) runs stage_seq_atlas.deconvolve_v3 on the same planted mixtures with the law-level and the measured-level reference: coverage of the planted shares must be no worse and zero shares no more often detected; this establishes the law-level reference as the main one. W_LAWREF_MAIN: every held and unmethylated reference level equals the law channel's, loose levels are measured, and the main stage reads a planted sample on it. Arrays: release check V1.

**How to change or replicate it.** Law levels: eq:EPS_DOMAIN, eq:EPS_LAB and eq:STRAY_DOMAIN, inputs ATLAS_TERM_LAW and KAPPA_POOLED; these constants are computed from the law's measured inputs in stage_law_constants.py. Changes are made there and the chain's checks are rerun.

Reference build: stage_deconv_tools.law_reference and law_reference_v3; LAW_REFERENCE_MAIN switches the main reference. Solver and interval: stage_seq_atlas.deconvolve_v3 and DECONV_K. Atlas inputs: Runtime Matrices/IAMCell_v3/deconv_reference_v3.parquet and the atlas layout (cls, x250, dictionary L and kappa). Rerun W_IDENT_SHARES, W_LAWREF and W_LAWREF_MAIN, then run_sample.py on the known mixtures.

**What is new against the field.** Reference-based methylation deconvolution is established: MethAtlas (Moss et al. 2018, non-negative least squares on a measured atlas), UXM (Loyfer et al. 2023, fragment level), CelFiE (Caggiano et al. 2021, EM with unknown components), cfSort, MetDecode, and the Houseman and EpiDISH methods on arrays. All of them fit against reference levels measured on sorted cells or tissues. The mixture equation is kept, with a reference derived from theory: at markers a cell holds or keeps unmethylated, its level comes from IAM's Law at that cell's own layout. The fit is unclipped, with fixed weights and a k = 2 interval. No planted check yet covers a theory-derived methylation reference.

**In power-system terms.** *weighted least-squares state estimation* (same equation; no counterpart). Same mathematics, different quantities: the Deconvolver solves the cell shares by weighted least squares, each site weighted by its expected spread, exactly as a state estimator solves bus states from measurements weighted by their accuracy; the Deconvolver adds the constraint that no share is negative. The instrument's own grid_term and grid_plain for this input are not given, and no entry in the primer addresses a deconvolution mixture or cell-share quantity, so no grid counterpart can be honestly assigned here.

**Other inputs.** reference dictionary mu_{g,i} (cell-type atlas/layout crossed with law held/bare levels, built upstream of this step); block-jackknife partition structure for error propagation; the sample's measured beta_i values from bisulfite sequencing

**In the chain.** [stage_deconv_tools.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_deconv_tools.py)

**What it produces.** [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares); [Fit with every atlas cell](HB_6_everything_iamcell_reports.md#res-cell-shares-all-cell-fit); [Array identification record](HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification); [Plasma background share](HB_6_everything_iamcell_reports.md#res-cell-shares-background); [Each cell's share](HB_6_everything_iamcell_reports.md#res-cell-shares-cells); [Cells called present](HB_6_everything_iamcell_reports.md#res-cell-shares-cells-called); [Confidence map](HB_6_everything_iamcell_reports.md#res-cell-shares-confidence-map); [Banana interval of each small share](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana); [Marker halves](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-halves); [Lineages in the confirmation](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-lineages); [Cells rejected by their own evidence](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-rejected); [Reliability by injection](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-reliability-by-injection); [Second method](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-second-method); [Each called cell's own stacked evidence (z)](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z); [Signed-off array solver's shares](HB_6_everything_iamcell_reports.md#res-cell-shares-main-solver-beside); [Reading name](HB_6_everything_iamcell_reports.md#res-cell-shares-reading); [Unknown-cell share](HB_6_everything_iamcell_reports.md#res-cell-shares-unknown-cell); [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Per-cell tool readings](HB_6_everything_iamcell_reports.md#res-deconv-tools-cells); [Laboratory correction in the tools](HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction); [Copy overdispersion phi](HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion); [Read origin summary](HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin).

**Credit.** Reference-based deconvolution: MethAtlas/UXM/CelFiE. Non-negative least squares: Lawson C.L. & Hanson R.J. (1974) Solving Least Squares Problems, Prentice-Hall, chapter 23 (reprinted SIAM 1995). Component separation (internal linear combination): Tegmark M., de Oliveira-Costa A. & Hamilton A.J.S. (2003) Phys. Rev. D 68:123523, doi 10.1103/PhysRevD.68.123523; general reference: Planck Collaboration (2020) Planck 2018 results. IV. Diffuse component separation, A&A 641:A4, doi 10.1051/0004-6361/201833881. Block-jackknife error propagation (patch-jackknife style): IAM (this work).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** At the cell level, cell types absent from the mixture are called present in 10-15% of fits, flat with depth, almost all sibling blood types of the background (T-cell subsets, macrophages, erythroid cells); close sibling types should be read with care. A cell type missing from the atlas is spread over its nearest neighbors. Low depth and few marker units widen the jackknife errors.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-r04"></a>
### The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: 

**Question.** What share of each blood or atlas cell type contributes to a given array sample's methylation signal at the IAM-Atlas v2.1 marker CpGs?

**Purpose.** Deconvolves a bulk array sample into the shares of each blood or atlas cell type at the atlas marker CpGs (non-negative least squares against reference profiles), answering which cells are present before each one is scored on IAM's Law.

**Equation.** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`  
*Symbols:* {'beta_i': 'measured array methylation level (beta value) at marker CpG i', 'f_g': 'estimated fraction of cell type g in the mixed sample (solved for, non-negative)', 'mu_g,i': 'reference methylation level of cell type g at CpG i, from the IAM-Atlas v2.1 marker matrix', 'e_i': 'residual at CpG i not explained by the mixture fit', 'g': 'index over cell types/lineages in IAM-Atlas v2.1', 'i': "index over the atlas's chosen marker CpGs"}

**What it does.** This step answers the address question, not the performance question: which blood or atlas cell types, and in what shares, make up the bulk array signal, read off marker CpGs where reference cell types are known to differ in methylation state. It has to run before any cell is scored on the law, per the rule that composition is identified by the atlas (Globe) first and performance is scored on the Law Sphere afterward. The fit is a non-negative least-squares regression of the bulk profile against a reference panel of cell-type-specific methylation profiles (Houseman method, implemented e.g. in EpiDISH), a technique borrowed from statistics rather than epigenetics itself.

**IAM's Law used.** none: this is an atlas/identity (address) reading - cell-type fraction deconvolution against reference marker profiles - not a reading of the entropy law; the law is only applied afterward to score each identified cell type's methylation performance.

**How it works.** Arrays: stage_deconv_v21.deconvolve on the array atlas (IAM-Atlas v2.1), called by stage_v4.stage_d21. Reference: each cell's best value per site and the spread a new person's cell has around it (uncertainty of the average, the fit's donor spread, the laboratory spread). Markers: for each cell, the sites that separate it most from its nearest other cell, in both directions, 50 per direction. Solver: weighted non-negative least squares on those markers, each site weighted 1/(sum f_k^2 sd_k^2 + 0.02^2), refined over three passes from equal shares; shares normalized to sum 1 with the raw sum reported. Error bars: a 95 % interval from 200 refits on resampled marker sites and on cell profiles redrawn from the atlas's spread. Output: cell_shares on arrays. Resolution: one sample, per cell.

**Why it is built this way.** Arrays measure only part of the marker CpGs; markers against each cell's nearest neighbor, in both directions, keep it separable from its closest relative. The constant 0.02 adds the spread the atlas's own range lacked. Redrawing profiles reflects that a new person's cells are not the average cell. Measured on arrays for the shares of neutrophils, monocytes, CD4 T and CD8 T cells; no planted check yet covers the other cell types. Constants are computed from measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun.

**How it was tested.** A planted six-blood mixture is run through run_sample.py --betas, verified by release_check_v4.py. Each modeled cell type's share must fall within 0.03 of the planted value; no planted check yet covers the remaining cell types. The mixture uses the atlas's own six blood profiles at shares 0.55, 0.10, 0.07, 0.14, 0.10 and 0.04, so the expected answer is exact; the error bars are informational, not calibrated. The report must also include the shares section.

**How to change or replicate it.** stage_deconv_v21.py: LAB_SD, PER_CELL, BOOT, markers, _solve, deconvolve; the panel choice in run_sample.py. Re-run release check V1 and the stage's own planted test (python stage_deconv_v21.py planted). The validation record names the four cells the solver was validated on; any change to the solver or markers needs that validation repeated before the shares are read again. Sequenced samples are not read on this atlas; they use the v3 Deconvolver.

**What is new against the field.** Array composition by weighted non-negative least squares is the Houseman and EpiDISH tradition, credited. This row is that method on the chain's array atlas with nearest-neighbor markers and resampled profiles; it claims no new method. Its error bars come from refits on resampled sites and redrawn cell profiles, so a new person's cells are not treated as the average cell.

**In power-system terms.** *weighted least-squares state estimation* (same equation). The estimator fits bus states to measurements weighted by their accuracy. The array composition fits cell shares to the marker CpGs by the same weighted least squares, shares never negative, before each cell is scored on the law.

**Other inputs.** IAM-Atlas v2.1 marker CpG set and its reference methylation matrix mu_g,i (atlas calibration); measured array beta values beta_i (platform output); NNLS solver constraints (no free law parameters involved).

**Why it is measured, not derived.** The reference cell-type methylation profiles and the marker CpGs that distinguish lineages are a property of the sample's tissue composition and a calibration of the atlas/reference panel used to build the instrument, not something IAM's Law can generate - the law scores methylation performance once cell identity is established, it cannot supply which cell types exist or which CpGs mark them.

**What it produces.** [Composition on arrays (the array Deconvolver)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6); [Fit with every atlas cell (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-all-cell-fit); [Array identification record](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-array-identification); [Six blood cells' shares (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells); [Cells called present (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells-called); [Confidence map (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confidence-map); [Confirmation (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confirmation); [Signed-off solver's shares (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-main-solver-beside); [Unknown-cell share (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-unknown-cell); [Cells withheld (arrays)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-withheld).

**Credit.** Houseman / EpiDISH NNLS

**Beware.** A cell type missing from the atlas cannot be found and its signal is spread over the others; arrays cover only part of the marker CpGs, so cell types with few markers on the array are estimated less precisely.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b41"></a>
### Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)

**Basis:** STATISTICS (on the atlas's measured levels)

**Read against.** IAM-Atlas v2.1 (measured on purified cells): arrays are read against the levels IAM-Atlas v2.1 measured on purified cells, on each array's own calibration line ([The array's own calibration line (offset and gain before the call)](#row-b45)); the law's levels reach an array only through a platform transfer, a separate calibration

**Question.** On an array sample, which cells are present, confirmed by the evidence an array can give?

**Purpose.** Brings the array route to the same identification order and evidence-family confirmation as sequencing, so per-cell readings on arrays rest on confirmed cells.

**Equation.** `the call (B31-B34) on IAM-Atlas v2.1, on the array's own calibration line (B45), with probes on chrX, chrY and unplaced set aside and the unknown-cell column; witnesses: marker halves (B35) and birthmarks at probes (family 2), the Sphere's with-and-without angle on probes outside the call (B36, family 3); the family rule (B38); each probe 100 effective calls where a count is needed`  
*Symbols:* probe: one array site with one level; effective calls: 100 per probe (SD 0.05 at one half)

**What it does.** An array measures one level per probe, with no reads and no molecules. Identification follows the same order as on sequencing with what an array supports: masks, noise weights, the call with every confirmation tool, then the independent witnesses from other CpGs and from the Sphere. The array's own calibration line ([The array's own calibration line (offset and gain before the call)](#row-b45)) runs before the call, as on sequencing. Molecule witnesses and the law fingerprint are not available on arrays, and the record says so.

**IAM's Law used.** The Sphere's expected state from the atlas's levels in the sample's shares.

**How it works.** Probes are set aside by chromosome through the atlas's key; the array's own calibration line ([The array's own calibration line (offset and gain before the call)](#row-b45)) puts its levels on the atlas's scale; the signed-off weighted fit runs on the rest with the unknown column; confirmation, posterior, lineages, second method, reliability, confidence map and halves follow; the stack reads identifiers at keyed probes; the Sphere test reads probes outside the call's markers.

**Why it is built this way.** The same order and rule on both platforms make array and sequencing results comparable cell by cell.

**How it was tested.** W_ARRAY_ID: on a planted array atlas the chrX probes are set aside, exactly the three planted cells are called with every share inside its interval (0.6002, 0.3005, 0.0993 against 0.6, 0.3, 0.1), each shows in both halves, all three are confirmed and a false cell is not.

**How to change or replicate it.** ARRAY_PLANCK_ORDER in stage_v4.py; ARRAY_NEFF and MASKED_CHROMS in stage_array_identify.py.

**What is new against the field.** Published array deconvolution reports shares from one fit; presence confirmed across independent evidence on arrays is new.

**In cosmology.** *the same component-separation and validation pipeline applied to a different instrument (Planck's LFI beside HFI; WMAP beside Planck)*.

**Why cosmologists invented it.** Different instruments see the same sky with different noise and systematics; cosmologists ran the same validated pipeline on each so their results could be compared and combined, and each instrument's limits were stated.

**How IAMCell adapts it.** The instrument is the array platform: one level per probe, no reads; the pipeline keeps every stage the array supports and records the stages it cannot run.

**In power-system terms.** *the same protection scheme on an older substation* (analogy). The same relay logic, with the meters that substation has.

**Other inputs.** the array's levels; IAM-Atlas v2.1 (levels, spreads); the probe-to-CpG key; atlas v3 stable identifiers

**Derivation.** No new law.

**What it produces.** [Birthmark stack on array probes](HB_6_everything_iamcell_reports.md#res-array-identifier-stack); [Array's own fixed-probe line](HB_6_everything_iamcell_reports.md#res-array-needed-line); [Sphere with-and-without witness (arrays)](HB_6_everything_iamcell_reports.md#res-array-sphere); [Sphere witness per cell (arrays)](HB_6_everything_iamcell_reports.md#res-array-sphere-cells); [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares); [Array's own calibration line](HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification-calibration-line); [Composition on arrays (the array Deconvolver)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6); [Identification side by side](HB_6_everything_iamcell_reports.md#res-identification-compare); [Identification side by side](HB_6_everything_iamcell_reports.md#res-identification-compare-cells); [Every flagged place, side by side](HB_6_everything_iamcell_reports.md#res-where-compare); [Places flagged by two or more readings](HB_6_everything_iamcell_reports.md#res-where-compare-places-flagged-by-two-or-more); [Readings without places](HB_6_everything_iamcell_reports.md#res-where-compare-unplaced).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The calibration line is a straight offset and gain on IAM-Atlas v2.1's levels ([The array's own calibration line (offset and gain before the call)](#row-b45)); no molecule witnesses; 100 effective calls per probe is an operational choice for the witnesses' counting errors (the jackknife errors carry the real spread).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t33"></a>
### Array composition (constrained internal linear combination)

**Basis:** STATISTICS

**Read against.** STATISTICS: Needlet-style weighting of probes is a statistical/counting convention, no law module reference listed.

**Question.** Which cell types make up an array sample?

**Purpose.** Separates an array sample into its component cell types by weighting probes to isolate each type (needlet internal linear combination), answering which cells are present before each is scored.

**What it does.** The array chain's component separation, weighting probes to isolate each cell type.

**IAM's Law used.** none: a statistical or geometric method

**How it works.** Array route only, run on every array sample. stage_toolkit.nilc_e uses stage_comp_methods.NILC on 12 array-measured circulating atlas cells: templates are the atlas means, template variance = posterior sd^2 + between-person sd^2; sites kept where every value exists and the level range across cells is at least 0.2, outside the neutrophil identity sites. Weights W = C^-1 A (A^T C^-1 A)^-1 with C diagonal (sum of template variance x f^2 plus 0.02^2), two passes from equal shares; fractions are summed into eight blood groups with a noise sd per fraction. No needlet (scale) decomposition is performed: the combination is made in site space only.

**Why it is built this way.** Rewrite:

An internal linear combination gives each cell unit a response of one to itself and zero to the others with minimum variance, a second method beside non-negative least squares on arrays. The diagonal covariance is the atlas's own variance plus a technical floor. It is kept as a secondary reading beside the main array composition method, so the two methods can be compared on the same arrays before either is changed.

**How it was tested.** Planted check W_NILC: planted whole-blood-like mixtures of the 12 atlas templates with template, donor and technical spread; each fraction unbiased within 2 SE over 40 replicates and inside its own 2-sigma interval in at least 0.90 of cell-replicates. Observed coverage was 0.958 against a target of 0.954 for k = 2.

**How to change or replicate it.** stage_comp_methods.py: NILC (cov, sigma, offset, passes); stage_toolkit.py: _atlas_e and nilc_e (cell set, site filter). Rerun check E10. No planted check yet covers array mixture combination. A needlet version would add a scale decomposition before the combination; nothing in the current code does that. After checks pass, re-read the stored samples with run_sample.py so every bundle carries the updated reading.

**What is new against the field.** The needlet internal linear combination is a cosmic microwave background method (Delabrouille et al. 2009). No prior use of an ILC for methylation composition is known. This row is an array version implemented in site space. The name carries the cosmology credit; the method as coded is a constrained ILC with a diagonal covariance.

**In power-system terms.** *relay sequence filter (unit response to the wanted component, nulls on the others)* (same job). A relay filter passes the component it protects on and nulls the ones it must ignore. The array composition method, implemented in stage_toolkit.py::nilc_e (bundle section nilc), is a constrained linear combination in site space that passes one cell type and suppresses the others. It runs on every array sample. No planted check yet covers sequencing samples.

**In the chain.** [stage_toolkit.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_toolkit.py)

**What it produces.** [Composition on arrays (the array Deconvolver)](HB_6_everything_iamcell_reports.md#res-cell-shares-blood6); [Array composition by matched combination (extras)](HB_6_everything_iamcell_reports.md#res-nilc).

**Credit.** Delabrouille J., Cardoso J.-F., Le Jeune M., Betoule M., Fay G. & Guilloux F. (2009) A full sky, low foreground, high resolution CMB map from WMAP. A&A 493:835-857, doi 10.1051/0004-6361:200810514

**Beware.** Used on arrays only, not on sequencing; a cell type absent from the array atlas cannot be isolated.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b45"></a>
### The array's own calibration line (offset and gain before the call)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: a and g are read on each array's own fixed probes against IAM-Atlas v2.1's measured levels; a calibration, not a law reading

**Question.** Before any cell is named on an array, what offset and gain does this array's level scale carry, so that a platform shift is not read as a cell?

**Purpose.** Puts every array on the reference's own level scale before any cell is named, so the platform's offset and gain are removed as the instrument's and never taken up by a cell.

**Equation.** `beta_called = a + g x beta, clipped to 0-1; a and g fitted so the array's fixed probes read the atlas's levels: probes every atlas cell holds (all >= 0.85) and probes every atlas cell keeps unmethylated (all <= 0.10); applied when each set has at least 50 probes`  
*Symbols:* {'beta': "the array's level at a probe (signal ratio)", 'a': "the platform's offset on this array", 'g': "the platform's gain on this array", 'fixed probes': "probes whose atlas level is the same in every one of the atlas's cell types: all held (all at least 0.85) or all unmethylated (all at most 0.10)"}

**What it does.** An array reports one level per probe, and each array carries a small offset and gain of its own (scanner, staining, batch) before that level matches the atlas's scale. At a fixed probe every atlas cell reads the same, so whatever mixture of cells the sample holds, the level there is fixed; an offset or gain seen there belongs to the platform, not to any cell. The chain reads that line on each array's own fixed probes and calls the cells on the corrected levels. Left in, a platform offset is absorbed by cells whose levels sit mid-range: on the first real arrays read without it, the bone-marrow progenitor columns took 3-17 % of almost every sample. This line places the array on IAM-Atlas v2.1's measured levels; it does not place the law's levels on an array (that is the forward transfer, a separate calibration of the array route).

**IAM's Law used.** none: an instrument calibration (offset and gain) on the reference's measured levels; arrays are read against IAM-Atlas v2.1, measured on purified cells.

**How it works.** For each probe with a level, the atlas levels of every cell are gathered; probes where all cells are at least 0.85 form the held set and probes where all cells are at most 0.10 form the unmethylated set. The array's level is regressed on the atlas's mean level at those probes (own_probe_line), giving a and g; when both sets hold at least 50 probes the call reads a + g x beta, clipped to 0-1, and the record cell_shares.array_identification.calibration_line keeps a, g and both probe counts. The needed-share test ([Is each called cell needed? Its share at its own unmethylated runs](#row-b44)) reads each called cell on the same corrected levels. With fewer than 50 probes in either set the line is not applied and the record says why.

**Why it is built this way.** Probes that every cell treats alike are the only ones whose level does not depend on which cells are present, so they calibrate the platform without assuming the answer. Two numbers (offset and gain) are all the fixed probes can pin; more would start to fit the sample.

**How it was tested.** Planted check W_ARRAY_LINE: an array atlas with a planted offset 0.06 and gain 0.85; the line read g = 1.168 against 1.176 for the inverse gain, and exactly the planted cells were called. On 34 real purified and mixed arrays (450K and EPIC v1) the line applied on every one, with at least 37,491 unmethylated and 12,977 held fixed probes: a median -0.0027 (range -0.017 to 0.008), g median 1.010 (0.985 to 1.044).

**How to change or replicate it.** the 0.85 and 0.10 cut-offs and the 50-probe minimum in stage_array_identify.identify; the fit in stage_array_identify.own_probe_line

**What is new against the field.** Within-array normalization against probes of known state is established (Noob background correction; BMIQ for the two probe designs). This row reads the offset and gain against the reference atlas's own fixed probes on each sample, records them with the call, and applies them before identification, in the order Planck calibrates before separating components.

**In cosmology.** *calibration on the orbital dipole, before component separation*.

**Why cosmologists invented it.** The orbital dipole's size is set by the spacecraft's known velocity, the same whatever the sky holds, so each detector's gain could be set on it without assuming anything about the sky being measured. Cosmologists calibrated first because every later component would otherwise absorb a gain error.

**How IAMCell adapts it.** The known signal is the array's fixed probes: every atlas cell reads the same there, so their level is the same whatever cells the sample holds. The array's offset and gain are set on them before any cell is named, as Planck set each detector's gain on the dipole before separating components.

**In power-system terms.** *transducer zero-and-span calibration* (same equation). A meter's reading is mapped to the true value by an offset and a gain set against reference points that do not depend on the load. The array's offset and gain are set on probes whose level does not depend on which cells are present.

**Other inputs.** the array's levels; IAM-Atlas v2.1 levels (mu) for every atlas cell at each probe

**Derivation.** No new law.

**Why it is measured, not derived.** The offset and gain belong to the platform and the run (scanner, staining, batch), not to the cell, so the law has nothing to say about them; they are read on each array's own fixed probes, as a meter's zero and span are set on reference points.

**What it produces.** [Array's own calibration line](HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification-calibration-line).

**Credit.** Planck 2018 results (calibration before component separation); Triche et al. 2013 (Noob); Teschendorff et al. 2013 (BMIQ)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Two numbers per array: a platform response that bends (different across the level range, or between Infinium I and II designs) is not removed by a straight line. The fixed probes sit at the two ends of the scale, so the line is pinned at the ends and assumed straight between them.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b02"></a>
### Cell-type detection call with false-discovery control (Benjamini-Hochberg q)

**Basis:** DERIVED

**Read against.** DERIVED: Cell type detection is tested against the constants in stage_law_constants.py, computed from the law's measured inputs. A cell is called present when its share minus 2u is greater than 0 and the Benjamini-Hochberg q-value is at most 0.05, evaluated across all 74 cell types. Check W_IDENT_SHARES covers a false-discovery share of 3/189.

**Question.** After deconvolving a mixed methylation sample into its candidate cell-type fractions, which of the atlas's 74 searched cell types can be called genuinely present once the risk of false calls from testing so many types at once is controlled for?

**Purpose.** Decides which of the atlas's 74 searched cell types can be called present in a deconvolved sample, using a two-error bar per type and Benjamini-Hochberg false-discovery control so that types are not reported present by chance across a many-type search.

**Equation.** `present if f_g / se_g >= 2 after Benjamini-Hochberg over all types (q <= 0.05): the look-elsewhere correction`  
*Symbols:* f_g = deconvolved fraction (estimated proportion) of cell type g in the sample; se_g = standard error of that fraction estimate; f_g/se_g = number of errors the signal sits above zero (signal-to-noise ratio); p_g = p-value for cell type g from that ratio; q_g = Benjamini-Hochberg false-discovery-rate-adjusted p-value; 74 = number of cell types in atlas v3 searched at once.

**What it does.** In the deconvolver, each candidate cell type's fraction is estimated with an error bar, and a type only earns a presence call if its signal clears 2 errors. Because 74 types are tested in the same search, some will clear that bar by chance alone (the look-elsewhere effect), so the calls are passed through a Benjamini-Hochberg false-discovery correction (q <= 0.05) before anything is reported present. This keeps the deconvolver from reporting cell types that are not actually contributing to the cfDNA or mixed-sample methylation signal.

**IAM's Law used.** none: this is a statistical multiple-testing correction (Benjamini-Hochberg false-discovery rate) applied to the deconvolution fractions and their errors; it is not a reading of IAM's Law. The Law gives reference levels, hold/stray probabilities and domain entropy (section 4b); it does not supply detection thresholds or false-discovery rates for a multi-type search.

**How it works.** After the all-cell fit, each of the 74 atlas cells has a share f and its standard uncertainty u (the larger of the block jackknife and the joint model). look_elsewhere in stage_deconv_tools.py turns z = f/u into a one-sided normal p-value and applies Benjamini-Hochberg across all 74 cells searched, giving each cell a q-value. A cell is written present only when both hold: share - 2u > 0, and q <= 0.05. Outputs: cells[].q, cells[].called_after_look_elsewhere, cells[].present, the list 'present' and the rule text 'detection_rule'. Resolution: one sample, per cell. No law piece enters this step; the shares it judges were fitted on the law-level reference.

**Why it is built this way.** Searching 74 cells at once means some will clear 2u by chance. Controlling the false-discovery rate across every cell searched keeps the share of false presence calls at or below 5 %, the same rate the chain's Locator uses. The 2u bar is the chain's agreed coverage factor (k = 2, GUM). Both are measurement conventions, not law values. The test is one-sided because only a positive share is evidence of presence. Without the correction, close blood relatives of the background (T-cell subsets, macrophages, erythroid cells) are called present in a steady fraction of fits.

**How it was tested.** W_IDENT_SHARES (wire_checks_ident.py): on 50 planted mixtures, the false-discovery share among presence calls must be at most 0.05 plus 2 standard errors; the recorded result is 3 false calls of 189. W_IDENT_READ: on one planted three-cell sample, the 'present' list equals the planted cells exactly. The plant draws 2 to 6 present cells per mixture at 12 calls per marker, every other cell exactly zero, so a call on a zero cell is a false discovery by construction. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs by itself with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. Constants used by the law are computed in stage_law_constants.py from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** stage_deconv_tools.py: BH_Q (0.05) and K_COVER (2) at the top of the file; look_elsewhere; the 'present' rule in read(). A change to how u is formed (share_u, jackknife_v3, the overdispersion from measure_phi) changes the calls. Re-run W_IDENT_SHARES and W_IDENT_READ, then re-read the stored samples. Lowering BH_Q makes calls rarer and the false-discovery share smaller; raising K_COVER does the same for the interval bar. Every downstream reading that scores only detected cells (the per-cell law scores, the fingerprint check, the within-person readings) follows the present list, so they change with it.

**What is new against the field.** Benjamini-Hochberg control (Benjamini and Hochberg 1995) is standard in methylation work for CpGs and differential methylation, and the look-elsewhere correction comes from particle physics (Gross and Vitells 2010). In deconvolution the field usually reports every fitted fraction, and benchmarks report absent cell types receiving fractions of a few percent. This row adds a presence call for every atlas cell in one sample, made on the cell's own share and uncertainty with false-discovery control across all cells searched. No prior use of this per-sample call is established.

Detection uses stage_deconv_tools.look_elsewhere together with deconv_tools.cells[].q, .called_after_look_elsewhere, and .present, and deconv_tools.present. The detection rule is: present if share minus 2u is greater than 0 and the Benjamini-Hochberg q is less than or equal to 0.05, applied over all 74 cells. A planted check, W_IDENT_SHARES, covers a false-discovery share of 3/189. The law's constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**In power-system terms.** *No grid counterpart named for the floor itself. The Deconvolver fit it acts on corresponds to weighted least-squares state estimation.* (no counterpart). The Deconvolver solves the cell shares by weighted least squares, each site weighted by its expected spread, as a state estimator solves bus states from measurements weighted by their accuracy (the records call that 'same mathematics, different quantities'). The family share floor is a rule applied afterwards to those shares; no grid counterpart is named for that rule.

**Other inputs.** f_g and se_g per cell type come from the deconvolution fit itself (not the law module); 74 = the number of cell types in atlas v3; the z >= 2 threshold and q <= 0.05 cutoff are analysis conventions carried over from the statistics/physics literature, not law-derived constants.

**What it produces.** [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Laboratory correction in the tools](HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction); [Copy overdispersion phi](HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion); [Cells present by the tools](HB_6_everything_iamcell_reports.md#res-deconv-tools-present); [Read origin summary](HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin).

**Credit.** Gross E. & Vitells O. (2010) Trial factors for the look elsewhere effect in high energy physics. Eur. Phys. J. C 70:525-530, doi 10.1140/epjc/s10052-010-1470-8 (look-elsewhere / trial-factor correction, borrowed from particle physics); multiple-testing correction across cell types applied via Benjamini-Hochberg false discovery rate

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The z >= 2 and q <= 0.05 cutoffs are analysis conventions, not law-derived values. A cell type absent from the 74-type atlas cannot be called, and its DNA may lift a related type over the bar. Errors that are too small (low depth, few markers, correlated sibling columns) let false calls through.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b03"></a>
### Small-share credible interval

**Basis:** DERIVED

**Read against.** DERIVED: interval on shares fitted on the law-level reference

**Question.** When a deconvolved cell type's fractional contribution to cfDNA is small and sits near the zero edge of the simplex, what is the 5-95% credible interval for that fraction?

**Purpose.** Gives a 5-95 % credible interval, bounded at zero, for a cell type whose share sits near the edge of the simplex, so that rare contributors to cfDNA are called or excluded on an honest one-sided range rather than a mean plus or minus a standard deviation.

**Equation.** `posterior of f_g on the simplex (Dirichlet prior, MCMC); 5-95 % interval bounded at 0`  
*Symbols:* f_g = fractional contribution of cell type g to the cfDNA mixture; K = number of cell types in the simplex; Dirichlet prior = prior distribution over the simplex of shares; MCMC chain = sampled draws from the posterior; 5-95% interval = the reported credible range, truncated at the f_g=0 boundary

**What it does.** Near the zero boundary of the simplex, a small cell type's share has a one-sided, boundary-piled posterior (the 'banana') rather than a symmetric bump, so a plain mean +/- SD misreports it and can imply a negative share. Reporting a 5-95% interval bounded at zero gives an honest range for low-abundance cell types in cfDNA deconvolution, which matters for calling or excluding rare contributors before any methylation scoring is attempted on them.

**IAM's Law used.** none: this is a posterior interval estimate on the deconvolution simplex, a statistics step that identifies and bounds a cell type's share; it runs before and separately from scoring that cell type's methylation performance against IAM's Law (deconvolve first, then score)

**How it works.** Draws the posterior of the shares on the simplex (every share >= 0, sum 1) for one sample. The likelihood is Gaussian in the levels, with precision b^2 A^T W A and linear term b A^T W (y - a), W = 1/variance per marker from the fit; the prior is flat on the simplex. sample_simplex moves a pair of shares (i, j) at a time by an exact draw from that likelihood truncated so that both stay at or above zero, which keeps the sum fixed. Defaults: 400 sweeps, the first quarter discarded, every third sweep kept, fixed seed. The 5 %, median and 95 % points of the kept draws are written per cell as interval_05, interval_med and interval_95. For a called cell the sampler runs on the called cells alone. Resolution: one sample, per cell.

**Why it is built this way.** Near zero a small share's posterior is one-sided and piled at the boundary, so share +/- 2u can run below zero and misstate a small contributor. Quantiles of draws on the simplex respect the boundary and give an honest range for a rare cell. Pairwise exact moves keep the sum condition without tuning a proposal width. Interval sampling only reports a range: presence is determined on the unclipped fit with false-discovery control, so the boundary can never manufacture presence. This is a measurement choice; no law piece enters.

**How it was tested.** W_IDENT_READ (wire_checks_ident.py): the planted shares 0.55, 0.30 and 0.15 must each lie between interval_05 - 2u and interval_95 + 2u. No planted check yet covers coverage of the 5-95% interval at its stated rate for small planted shares. The plant is one sample of three cells drawn on the law-level reference with a synthetic atlas layout, read through the whole stage (read()) with 120 sweeps. What the check cannot show is coverage at shares near 1%, where the interval depends most on depth and on the plasma; that remains untested. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** stage_deconv_tools.sample_simplex (n_sweeps, burn, thin, seed) and its two calls in read() (the sweeps argument). A non-flat prior would be added inside sample_simplex. Re-run W_IDENT_READ and add the small-share coverage check before reading samples with the change. More sweeps lower the Monte Carlo noise of the 5 % and 95 % points at the cost of run time; the seed is fixed so a re-read gives the same interval. A prior other than flat would make the interval depend on that prior, and its choice would have to be written and tested before it is read on samples.

**What is new against the field.** Posterior intervals for cell fractions exist: decemedip reports MCMC credible intervals for MeDIP-seq deconvolution and CelFiE fits a Bayesian model by EM. The sampling of a parameter near a hard boundary follows cosmological parameter estimation (Lewis and Bridle 2002, CosmoMC). This row adds a zero-bounded 5-95 % interval per cell on the same fit and reference the Deconvolver uses, printed beside the k = 2 interval rather than replacing it.

**In cosmology.** *CosmoMC's bounded posteriors (the banana-shaped intervals)*.

**Why cosmologists invented it.** Parameters near a physical boundary (a share cannot be negative) need posteriors that respect the wall; a symmetric error bar crosses it. Cosmologists sample the posterior to report a detection or an honest upper limit.

**How IAMCell adapts it.** Each faint share read on the simplex posterior: detected when at least 2 posterior SD above zero, otherwise an upper limit.

**In power-system terms.** *confidence bound on an estimated quantity at its limit* (same job (link weak: for review)). A quantity that cannot go below zero, such as the output of a unit near minimum, is reported with a one-sided bound rather than a symmetric error bar. A cell share near zero is reported with an interval bounded at zero, so a rare contributor is called or excluded on an honest range.

**Other inputs.** Dirichlet prior parameters over the simplex of cell-type shares; sequencing read counts at cell-type-specific marker CpGs; MCMC sampler settings (chain length, burn-in, boundary handling) from stage_deconv_tools.py

**What it produces.** [Banana interval of each small share](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana); [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Per-cell tool readings](HB_6_everything_iamcell_reports.md#res-deconv-tools-cells); [Laboratory correction in the tools](HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction); [Copy overdispersion phi](HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion); [Read origin summary](HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin).

**Credit.** Markov chain Monte Carlo posterior sampling on a bounded/near-zero parameter, method and credit from cosmological parameter estimation: Lewis & Bridle, Phys. Rev. D 66, 103511, 2002 (CosmoMC)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Kidney glomerular epithelium is never called as a cell because its DNA goes to the tubular sibling; report it at lineage level. The interval depends on the prior and on sampler settings (chain length, burn-in, boundary handling). At 1% shares, the call depends on depth and on the plasma.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b04"></a>
### Lineage-level fraction (cell types the reference cannot separate)

**Basis:** DERIVED

**Read against.** DERIVED: lineages from shares fitted on the law-level reference; grouping by share-error correlation is a reporting convention

**Question.** When the reference panel's methylation signatures for several cell types are too correlated to resolve, what is the combined share of plasma cfDNA that belongs to that whole group (lineage), reported as one number instead of several unreliable ones?

**Purpose.** Pools cell types whose reference signatures are too correlated to separate into one lineage and reports the lineage's combined share of cfDNA, so that downstream scoring rests on a share the data can actually resolve.

**Equation.** `f_lineage = sum of f_g over types the reference cannot separate (correlated columns)`  
*Symbols:* f_lineage = summed lineage-level fraction reported for the group; f_g = the per-cell-type deconvolved fraction for type g; G = the set of cell types the reference cannot separate (correlated columns, weak directions); sum = addition over that group

**What it does.** This measures the share of cfDNA assigned to a block of cell types whose methylation reference signatures are too alike for the deconvolution to split apart reliably. Rather than report individually unidentifiable per-type fractions, the correlated types are pooled into one lineage and their fractions summed, giving a share that is actually resolvable from the data. This matters because downstream law-scoring of each lineage's methylation performance depends on first having trustworthy, deconvolved fractions per address (atlas, Globe) before any cell is scored on the law.

**IAM's Law used.** none: this is the deconvolve-first step (identify unresolved lineages from the reference's correlation structure), a statistics/identifiability check on the reference matrix, not a reading of the law. The law (Law Sphere) is only applied afterward, once each lineage's fraction has been resolved this way.

**How it works.** From the all-cell fit's model covariance of the shares, lineages_v3 forms the correlation between every pair of cells' share errors. Two cells are linked when that correlation is at or below -0.5: the reference lets them trade share at this sample's counts. Linked cells are joined into groups (a union of links); each group is a lineage. For each group the summed share and its error from the block-jackknife covariance (the sum over the group's block) are reported in lineages[] (members, share, se), and every cell carries lineage, lineage_share and lineage_se. Resolution: one sample, per group of cells. No law piece enters.

**Why it is built this way.** A strongly negative error correlation is the reference's weak direction: the fit can move share from one cell to the other at almost no cost. The sum of such cells is well measured even when the split is not, so it is reported instead of a falsely precise split. The grouping is computed on this sample's own counts, so a deep sample can separate what a shallow one cannot. The -0.5 cut is a reporting convention. The group error uses the jackknife because it carries person-to-person mismatch and correlation along the genome.

**How it was tested.** W_IDENT_SHARES runs lineages_v3 on every planted mixture (the matched filter uses its groups as siblings) but sets no bar on the lineage share. No planted check yet covers recovery of a planted sibling pair's summed share within its error. The planted mixtures already contain relatives on the v3 reference (T-cell subsets, macrophages), so the grouping is exercised on every run; what is missing is a bar on the summed share. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** LINEAGE_RHO in stage_law_constants.py; lineages_v3; the group-error lines in read(). Changes are made in stage_law_constants.py and the chain's checks are rerun, including W_IDENT_SHARES; no planted check yet covers the sibling-pair case. A cut closer to -1 links only the most interchangeable cells and leaves more cells reported alone; a cut closer to 0 forms larger lineages. The matched filter's sibling sets come from the same groups, so a change here also changes the filter's nulling. Rerun W_IDENT_SHARES and W_IDENT_READ, then the sibling-pair check once one exists. After the checks pass, reprocess the stored samples with run_sample.py so every bundle carries the changed reading.

**What is new against the field.** The field already pools cell types that a reference cannot separate, usually by fixed groups chosen in advance (for example group references built as the mean of inseparable cell types in marker-discovery work), and identifiability through Fisher information is classical (R. A. Fisher). This row adds a grouping read from each sample's own share covariance, so the lineages follow the sample's depth, with the group's share and error reported beside each cell's.

**In cosmology.** *degenerate parameter directions and the Fisher matrix*.

**Why cosmologists invented it.** Some parameter combinations are constrained while each alone is not; Fisher analysis finds those directions so results are reported for what the data can separate.

**How IAMCell adapts it.** Cells the data cannot tell apart are reported together as a lineage, with the combination that is measured.

**In power-system terms.** *observable islands (states the measurements cannot separate are merged)* (same job). Observability analysis finds where the meters cannot tell two states apart and reports the combination they can see. Cell types whose reference patterns are too alike to separate in this sample are joined into one lineage, and the lineage's combined share is reported.

**Other inputs.** laboratory's cell-type reference panel (methylation reference matrix) and the per-type fractions f_g from the deconvolution fit, both specific to the reference/platform used; grouping of correlated, unresolved columns comes from an identifiability diagnostic on that matrix (weak-direction/Fisher information analysis) rather than from any law constant.

**What it produces.** [Lineages in the confirmation](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-lineages); [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Lineage shares](HB_6_everything_iamcell_reports.md#res-deconv-tools-lineages).

**Credit.** Identification of indistinguishable cell-type groups uses a weak-direction identifiability analysis of the reference matrix (Fisher information matrix, R.A. Fisher).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Glomerular epithelium is resolvable only together with its tubular sibling. In plasma, blood types (granulocytes, colon macrophages, erythroid progenitors, lung interstitial macrophages) carry substantial background shares, so a small organ lineage sits beside a large blood background. The groupings depend on the reference panel and platform in use.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b05"></a>
### Cell-type-specific matched filter (signal of one cell, nulling its close relatives)

**Basis:** DERIVED

**Read against.** DERIVED: matched filter built on the law-level reference columns; covariance from the noise maps

**Question.** How do we pull out one cell type's methylation signal from a mixed cfDNA sample while deliberately zeroing out the contribution of its closely related sibling cell types and the instrument's own offset?

**Purpose.** Extracts one cell type's methylation signal from a cfDNA mixture with a filter built to have unit response to the target cell and null response to its named siblings and to the instrument's offset, using the full covariance of the mixture.

**Equation.** `w = C^-1 a / (a^T C^-1 a): a matched filter for one type, blind to its siblings and the instrument offset (constrained ILC)`

**What it does.** This is a per-cell filter built to answer one question cleanly: how much of this plasma cfDNA signal is really coming from this one cell type, not its close lineage relatives or the sequencing instrument's baseline offset. It matters because sibling cell types share much of their CpG layout and methylation pattern, so a naive read of methylation fraction would smear signal across related types; this filter is constructed to have unit response to the target cell and null response to named siblings and the offset term, using the full covariance structure of the mixture rather than a simple linear unmixing.

**IAM's Law used.** none: this is a deconvolution/statistics step that isolates one cell type's signal before any law scoring happens; identify by the address first (atlas, Globe), then score on the law afterward per rule 7. No E_DOMAIN, EPS_DOMAIN, LND_DOMAIN or other law function is called here.

**How it works.** For each cell k, ilc_v3 builds a linear filter on the sample's levels after every other cell is removed at its fitted share. The filter has unit response to k, zero response to k's lineage siblings (the groups from lineages_v3) and zero response to a constant offset. Weights per marker are 1/variance times k's brilliance at that marker (atlas brill10, scaled to mean 1, zero where the atlas gives none). Because the filter is linear in the levels, including the other cells' fitted shares, its error is propagated exactly. Outputs per cell: filter_share, filter_se and filter_weight. Resolution: marker CpGs in, one number per cell per sample. No law piece enters.

**Why it is built this way.** The joint fit shares a sibling pair's signal between them. A filter blind by construction to the siblings and to an instrument offset reads the part of the signal only k can make, a second reading beside the joint fit. Brilliance weights favor markers where k is bright in the atlas; any fixed weight keeps the filter unbiased. An earlier z against a control cohort was removed: the chain's scale comes from the law, not from controls.

**How it was tested.** W_IDENT_SHARES: the filter's bias for planted cells must lie within 2 standard errors of zero; recorded -0.00023 +/- 0.00109. W_IDENT_READ: the planted cells' filter weights use brilliance. The plant uses the real v3 reference (74 cells, 6,646 markers), so the siblings nulled are the reference's own close relatives; the bias is averaged over every planted cell of 50 mixtures. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** ilc_v3 and _brill_weights in stage_deconv_tools.py; the brilliance layer (tier1 brill10) read by marker_layout; the sibling groups come from lineages_v3 (LINEAGE_RHO). Rerun W_IDENT_SHARES and W_IDENT_READ. The sibling set comes from lineages_v3, so LINEAGE_RHO also changes which relatives are nulled; without the atlas layout the weights fall back to inverse variance alone, and this is noted. Changing the brilliance layer requires rebuilding that atlas layer and its manifest, since the atlas reader rejects a file that differs from its manifest. After the checks pass, re-read the stored samples with run_sample.py so every bundle carries the changed reading.

**What is new against the field.** The constrained internal linear combination is a cosmic microwave background component-separation method (Remazeilles, Delabrouille and Cardoso 2011; Tegmark, de Oliveira-Costa and Hamilton 2003). No prior application of a constrained ILC or matched filter to cell types in methylation deconvolution is known. This addition provides a per-cell share that nulls the cell's inseparable siblings and the offset, with an exact error, reported alongside the joint fit.

**In cosmology.** *the internal linear combination (ILC) and its constrained form*.

**Why cosmologists invented it.** ILC recovers a component with a known spectrum by the minimum-variance weighting of the channels, with no model of the others; the constrained form also nulls chosen contaminants.

**How IAMCell adapts it.** Each cell's matched filter over the identifying CpGs, a second method that needs no model of the other cells.

**In power-system terms.** *relay sequence filter (unit response to the wanted component, nulls on the others)* (same job). A digital relay's filter passes the component it protects on with unit gain and places zeros on the components it must ignore, such as the DC offset. The matched filter passes one cell type with unit response and nulls its close relatives and the instrument's offset, using the mixture's full covariance.

**Other inputs.** Reference covariance matrix C and response vectors a come from the atlas/reference panel of cell-type methylation signatures and the instrument model, not from the law module; constrained ILC weighting method borrowed from cosmic microwave background component separation.

**What it produces.** [Each called cell's witnesses and verdict](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells); [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Per-cell tool readings](HB_6_everything_iamcell_reports.md#res-deconv-tools-cells).

**Credit.** Constrained internal linear combination for CMB component separation: Remazeilles, Delabrouille & Cardoso, MNRAS 410, 2481 (2011); method originally applied to WMAP maps

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Only siblings that are named are nulled; an unnamed relative or a cell type missing from the atlas can leak into the signal. The covariance is estimated from the reference panel and becomes unstable with few markers or thin reference donors.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b06"></a>
### Deconvolution goodness of fit (residual, unexplained signal)

**Basis:** DERIVED

**Read against.** DERIVED: goodness of fit of the sample to the law-level reference mixture; correlated chi-square

**Question.** After fitting the cell-type mixture to a cfDNA or bulk methylation profile, does the fitted mixture actually explain the observed methylated/unmethylated counts at the marker CpGs, unit by unit, or is there a cell type the atlas does not contain?

**Purpose.** Checks, unit by unit, whether the fitted cell-type mixture explains the observed methylated and unmethylated counts, splitting the residual into the part inside the atlas span and the part outside it, so that a sample carrying a cell type, PMD pattern or epipolymorphism the atlas lacks is caught before its shares are scored.

**Equation.** `chi2/dof of the fitted mixture over marker units; r = P_span r + (I - P_span) r`

**What it does.** In cfDNA or bulk-tissue deconvolution, a mixture of reference cell-type methylation profiles is fitted to the observed marker-unit methylated/unmethylated counts; this field is the reduced chi-square check of that fit. Splitting the residual into the part that lies in the atlas span and the part orthogonal to it (P_span vs I - P_span) lets the tool tell a noisy-but-explained sample from one whose signal comes partly from a cell type, PMD pattern, or epipolymorphism the reference atlas simply does not carry. It matters because a deconvolution can return plausible-looking fractions even when the underlying mixture model is wrong, and this is the check that catches that case before the fractions are scored.

**IAM's Law used.** none: this is a statistics-based fit diagnostic (reduced chi-square over a projection-decomposed residual, the field's own version of the residual null test practiced as a jackknife check in CMB analysis), not a reading of IAM's Law. The underlying code's internal self-test compares reduced chi-square on synthetic non-overdispersed data against 1/PHI (PHI = E_HOLD/M from the law module) purely as a sanity baseline for validating the statistics code; that baseline is not part of the scoring equation and plays no role in how a sample's deconvolution fit is judged.

**How it works.** After the fit, gof_v3 standardizes each marker's residual, r_i = (y_i - p_i)/sqrt(v_i), sums r^2 and divides by N - K - 1 degrees of freedom (chi2_red). It splits the residual into the part some re-weighting of the atlas cells and an offset could explain (its projection on their span, chi2_span) and the part no atlas cell explains (chi2_orthogonal). The null width (k = 2) carries the genome covariance of person differences: markers closer than the atlas's largest measured lag share person variance, so var(chi^2) = 2 sum R_ij^2; without that atlas layer the markers are taken as independent (var = 2N) and the record says so. Also out4_share (markers beyond 4 sigma), null_halfwidth_k2 and null_state. Resolution: marker CpGs in, one sample out. The variances use the sample's own overdispersion, measured from its two read halves.

**Why it is built this way.** A reduced chi-square beyond its null says the atlas cells do not explain the sample. The orthogonal part points to a cell missing from the atlas or the person's own departure; the span part says the shares absorbed the misfit. Neighboring markers are correlated through the person, so treating them as independent would make the null too narrow and call misfit too often. Measuring overdispersion per sample keeps copy noise from being read as misfit.

**How it was tested.** W_GOF_COV (wire_checks_decisions.py): the chi-square variance under the genome covariance equals a brute-force double sum to 1e-9, equals N with no correlation, and a Monte Carlo of correlated residuals has the stated variance within 2 Monte Carlo standard errors; the null widens when correlated pairs exist. W_IDENT_READ: the law-level reference fits its own data at least as well as the measured one.

**How to change or replicate it.** gof_v3 in stage_deconv_tools.py; stage_atlas_layers.correlated_chi2_var; each cell's person_covariance_by_lag in the atlas dictionary; measure_phi for the variance. Rerun W_GOF_COV and W_IDENT_READ. Each cell's correlation by lag is a measured layer of the atlas dictionary; changing it changes only the null width, never the chi-square itself. The overdispersion is measured from the sample's own two read halves, falling back to a counting floor of 1 (flagged) when fewer than 200 units carry calls in both halves. After the checks pass, rerun run_sample.py so every sample reflects the changed reading. No planted check yet confirms this reading as final.

**What is new against the field.** Fit checks exist: MethylResolver reports goodness of fit, and residual factorization recovers missing cell types in expression deconvolution (Genome Biology 2025). Residual null tests and jackknife practice are borrowed from cosmic microwave background analysis. This row adds the split into explained-by-the-atlas and unexplained parts, and a null width that carries the genome covariance of person differences. The orthogonal part is the reading a researcher looks at for a cell the atlas lacks; the span part is read beside the shares.

**In power-system terms.** *weighted least-squares state estimation* (analogy). Same mathematics, different quantities: the Deconvolver solves the cell shares by weighted least squares, each site weighted by its expected spread, exactly as a state estimator solves bus states from measurements weighted by their accuracy; the Deconvolver adds the constraint that no share is negative, and the mixture check is the flag raised when that solved state shows no single family dominating.

**Other inputs.** per-marker methylated/unmethylated read counts from bisulfite sequencing at marker CpG units; reference atlas cell-type methylation profiles (the span basis for P_span); fitted mixture fractions from the deconvolver; degrees of freedom from marker count minus fitted components; per-marker noise term sigma_i. PHI = 0.146408 (law module, used only in the code's internal non-overdispersion sanity check, not in the scoring itself).

**What it produces.** [The Deconvolver's tools](HB_6_everything_iamcell_reports.md#res-deconv-tools); [Goodness of fit](HB_6_everything_iamcell_reports.md#res-deconv-tools-goodness-of-fit).

**Credit.** Residual null-test and jackknife practice adapted from CMB analysis methods (reference: 'residual null test, CMB jackknife practice').

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A per-marker noise term set too small inflates the reduced chi-square and mimics a missing cell type. Allelic and sex-chromosome sites can leave residual that is not a missing cell. Low depth lowers the power to see the orthogonal part.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b07"></a>
### Platform calibration line (offset and gain of methylation levels)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: a,b fitted on identity-blind channel per platform/run; measured-by-role calibration, not law-derived.

**Question.** What offset and gain convert a sequencing platform's reported methylation level into the true fraction of methylated CpGs, as pinned by a channel blind to sample identity?

**Purpose.** Converts a sequencing run's reported methylation level into the true methylated fraction through an offset and a gain, pinned on a channel blind to CpG and cell identity, so that maintenance, de novo or TET activity cannot confound the calibration and every downstream reading starts on true units.

**Equation.** `level_read = a + b level_true, a and b fitted on identity-blind units (identity-blind channel; none exists in the v3 marker set, so the line is read across all markers as a meter, never applied)`

**What it does.** Bisulfite sequencing counts must be turned into a methylation level at every CpG, and each sequencing run carries its own small offset and gain before that counted level matches the true methylated fraction. This calibration line is pinned on a channel blind to CpG and cell identity, so the pinning cannot be confounded by maintenance methylation by DNMT1, de novo methylation by DNMT3A/B, or TET demethylation moving the signal around. Getting a and b right matters directly for deconvolution of cfDNA or tissue mixtures and for reading methylation entropy or epipolymorphism correctly, since downstream reference-level and operating-range comparisons all assume the counted level is already on true units. The line that is applied is read before the call, on the CpGs every cell holds alike and every cell keeps unmethylated ([Identification preparation (masks, calibration line and read-half noise before the call)](#row-b31) on sequencing, [The array's own calibration line (offset and gain before the call)](#row-b45) on arrays); this row meters the line left after the fit, beside that correction, and is never applied a second time.

**IAM's Law used.** none: this is a per-platform/run calibration (offset a, gain b) of raw sequencing counts into methylation level. IAM's Law supplies reference levels and operating-range quantities (for example EPS_LAW, LND_LEVEL, the domain functions) for scoring methylation once levels are already on true units; it does not supply the instrument's own offset and gain.

**How it works.** With the shares fixed at the fit (made on laboratory-corrected levels), platform_meter regresses the sample's levels on the mixture's reference level, level = a + b x (A f), using the fit's fixed weights over all markers. The uncertainty of a and b is the larger of the joint model (sandwich) and a block jackknife over 50 contiguous marker blocks; on_the_atlas_scale is true when |a| <= 2 se_a and |b - 1| <= 2 se_b. By default (LINE_APPLIED False) the line is never applied: one correction acts on the levels, the chain's laboratory correction (stage_conv_corr.apply_levels), before the fit. Output: deconv_tools.instrument {a, b, a_se, b_se, on_the_atlas_scale, applied False}. Resolution: one sample. No law piece enters.

**Why it is built this way.** Two corrections on the same levels would remove one offset twice. The laboratory correction is made once; the line is read beside it as a meter. A departure from a = 0 and b = 1 says the correction left a residual line, which is recorded and never removed a second time. No marker in the v3 reference is identity-blind (the cells' levels spread by at least 0.2 at every marker), so the line cannot be fitted on blind units and is read across all markers.

**How it was tested.** W_PLATFORM_METER (wire_checks_decisions.py): a planted non-conversion (the sample's meter 0.03 against the atlas's 0.004) is removed before the fit; planted shares lie inside +/- 2u at the stated rate; the line is not applied in the fit and, metered beside it, reads a = 0 and b = 1; without the correction the meter sees the offset. W_IDENT_SHARES: planted offset and gain read back.

**How to change or replicate it.** LINE_APPLIED, platform_meter, and fit_v3 are in stage_deconv_tools.py; the laboratory correction is in stage_conv_corr.py, called from read() (site_counts, lab_ref). W_PLATFORM_METER and W_IDENT_SHARES are rerun after a change. Setting LINE_APPLIED to true applies the line inside the fit, so the shares and the line are then solved together, with the line's error carried into each share; this is the older behavior. The current approach keeps one correction and meters the line separately. The laboratory correction's reference is loaded by stage_conv_corr.load_ref. After the checks pass, rerun run_sample.py so every sample carries the changed reading. No planted check yet covers this reading until it is confirmed in use.

**What is new against the field.** Normalizing methylation levels across platforms and laboratories is established; normalization methods are benchmarked together with deconvolution (Nature Communications, 2024). The null-channel idea is credited to symmetrical components (Fortescue) and the LISA null channel. This row adds a per-sample reading of the offset and gain left after one correction, on the atlas's scale, with its uncertainty. A line that departs from a = 0, b = 1 is recorded as a residual of the correction, not used to rescale the sample.

**In cosmology.** *calibration on the orbital dipole*.

**Why cosmologists invented it.** The orbital dipole's amplitude is set by the spacecraft's known velocity, so it gives an absolute calibration independent of any astrophysical assumption. Cosmologists use it because a calibration on a signal known from physics cannot be biased by the sky being measured.

**How IAMCell adapts it.** The known signal is the law's level at CpGs every cell holds alike (and every cell keeps unmethylated); the line a + b times the law's level gives the laboratory's offset and gain, and the plasma background with it.

**In power-system terms.** *transducer zero-and-span (offset and gain) calibration* (same equation). A transducer's reading is mapped to the true value by an offset and a gain, set against reference points that do not depend on the quantity being measured. The platform line maps a run's reported level to the true methylated fraction by an offset and a gain, pinned on a channel blind to CpG and cell identity, so no writing activity can bend the calibration.

**Other inputs.** identity-blind axis readings from the balanced-ratio null channel (see credit) taken on the same sequencing runs; a synthetic known-answer calibration set used to fit a and b. No IAM's Law constants enter this fit.

**Why it is measured, not derived.** a and b are a calibration of the particular sequencing platform/run - its own read bias and scale - not a quantity IAM's Law generates; every laboratory's instrument needs its own offset and gain fit from its own identity-blind channel.

**What it produces.** [Calibration line inside the Deconvolver (offset a, gain b)](HB_6_everything_iamcell_reports.md#res-deconv-tools-instrument); [Calibration line and certificate](HB_6_everything_iamcell_reports.md#res-identification-prep-line); [Masks before the call](HB_6_everything_iamcell_reports.md#res-identification-prep-mask); [Read-half noise and its null test](HB_6_everything_iamcell_reports.md#res-identification-prep-noise).

**Credit.** balanced-ratio null channel; Fortescue (symmetrical/zero-sequence components, electrical engineering); LISA mission T channel (gravitational-wave interferometry null channel)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Incomplete bisulfite conversion shifts the offset; check conversion on every run. If the identity-blind channel carries few readings on a run, the offset and gain are poorly pinned. The fit is checked on a synthetic known-answer set, so confirm it on the run's own channel.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b09"></a>
### Sample identity / purity check (declared cell type vs measured)

**Basis:** RULE

**Read against.** NONE: Declared cell-type label checked against Deconvolver's identified dominant type/family, a plain comparison rule, not law/calibration/statistics-derived.

**Question.** Does the cell type declared for this sample on the sample sheet agree with the cell type the Deconvolver actually finds in the methylation mixture?

**Purpose.** Compares the cell type declared on the sample sheet with the dominant type and family the Deconvolver finds, catching a mislabeled, swapped or contaminated sample before its readings are compared with any reference level.

**Equation.** `the declared cell word against the Deconvolver's top type and family`  
*Symbols:* declared_cell_type = the cell/tissue label submitted with the sample; Deconvolver.top_type = the highest-weight cell type returned by the atlas-based deconvolution; Deconvolver.top_family = the broader lineage family of that top type; agree/disagree = the check's output flag

**What it does.** Before any methylation-entropy or epipolymorphism scoring is trusted, the pipeline has to know which cell it is actually looking at — deconvolution first, scoring second. This check catches a mislabeled, swapped, or contaminated sample by comparing what was declared against what the Deconvolver's CpG-methylation-based identification actually recovers as the dominant type and family, so a label error doesn't get carried forward into reference-level comparisons downstream.

**IAM's Law used.** none: this is a chain/identity rule, not a law reading - it only compares a declared label against the Deconvolver's inferred top type and family; it computes no IAM's Law, reference level, or operating-range quantity

**How it works.** Reads the specimen's words for a single named cell (stage_0_intake.atlas_cell_of) and sets it beside what the Deconvolver found: the cells at or above 1 % share, largest first (cells_found). label_check records the claimed cell, up to eight found cells with their shares, the top cell (chain_cell), the claimed cell's share, and agrees = (the top cell is the claimed cell), with a note naming both shares when they differ. Nothing is read from the label: the words choose the route only (array or sequencing; blood, plasma, tissue or a sorted cell), and which cells are scored comes only from the Deconvolver's measured shares. If the operator sets a cell, operator_cell records it, flagged as set by the operator and not a chain reading. Resolution: one sample.

**Why it is built this way.** A label is a claim about the sample, not a measurement of it. Before this rule, cross-laboratory tests scored samples by their labels; one sample labeled CD4 that the Deconvolver read as 64 % monocytes was scored as CD4, and outside 'sorted' samples held 24 to 80 % of the labeled cell. Making the measured shares the only source of the cell scored, and recording any disagreement, removes that error. The 1 % floor is the chain's presence gate.

**How it was tested.** What a check would plant: a sample whose label names one cell while its planted shares are led by another, with the known answer agrees = false and the shares unchanged by the label; and a sample whose label and shares agree. The recorded history (a CD4 label read as mostly monocytes) is the case such a check must reproduce. Until it exists, the rule is enforced by the chain's gate that refuses a stage reading a cell from the specimen's words.

**How to change or replicate it.** stage_0_intake.py: label_check, atlas_cell_of, cells_found and CELL_FLOOR, and the LABEL_RULE text; the call in run_sample.py right after the main Deconvolver stage. A family-level comparison, which the row's equation names, would compare lineage_group of the claimed cell and of the top cell. Re-run on the sorted atlas libraries and on labeled outside samples. The 1 % floor is shared with every reading that uses cells_found, so changing it changes those too.

**What is new against the field.** The field verifies the identity and purity of sorted cells by deconvolving the sorted sample itself ('DNA methylation purity', used to corroborate cell identity and residual contamination after flow cytometry; Salas et al. 2022). This row runs that comparison on every sample automatically and makes the measured shares, never the label, decide which cells the chain scores. The label is kept in the bundle as a recorded claim, so a disagreement is visible to the reader without being acted on.

**In power-system terms.** *A reported status point checked against the state estimator's solution.* (analogy). The Deconvolver solves the cell shares by weighted least squares, exactly as a state estimator solves bus states. The specimen label is like a reported status point: it is logged and compared with the estimator's answer, but the estimator, not the reported point, decides.

**Other inputs.** declared cell type (from sample sheet/LIMS metadata, as submitted with the sample); Deconvolver top type and top family (output of the atlas-based deconvolution step, decoder run_sample.py, 24 entries); no IAM law constants are called

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/run_sample.py)

**What it produces.** [Atlas cell named for the sample](HB_6_everything_iamcell_reports.md#res-atlas-cell); [Cells found, each read on its own reference](HB_6_everything_iamcell_reports.md#res-cells-found); [Cells found and their instruments](HB_6_everything_iamcell_reports.md#res-cells-found-cells); [Label check](HB_6_everything_iamcell_reports.md#res-label-check); [Label agrees with the cells found](HB_6_everything_iamcell_reports.md#res-label-check-agrees); [Cell named in the label](HB_6_everything_iamcell_reports.md#res-label-check-claimed-cell); [Cells found against the label](HB_6_everything_iamcell_reports.md#res-label-check-found).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A declared cell type missing from the atlas will always show as a mismatch. Close siblings can agree at the family level and disagree at the type level; read the family call as well as the type.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b10"></a>
### Joint unknown component (reference-free extra column in cfDNA deconvolution)

**Basis:** STATISTICS

**Read against.** STATISTICS: Joint blind-source separation across samples; a statistical construction, not derived from IAM's Law pieces.

**Question.** When deconvolving a plasma cfDNA methylation profile into known cell types, is there a share of the signal that belongs to a cell type the atlas does not contain, and how large is that share across the sample set?

**Purpose.** Adds one reference-free column to cfDNA deconvolution, solved jointly across many plasmas, so that DNA from a cell type the atlas lacks is captured as its own share and profile instead of biasing the shares of known types.

**Equation.** `one extra column u solved jointly across samples: beta_s = sum f_sg mu_g + f_su u`  
*Symbols:* beta_s = measured bulk CpG methylation profile of plasma sample s; f_sg = estimated fraction of atlas cell type g in sample s; mu_g = atlas reference methylation profile for cell type g; f_su = estimated fraction of the unknown (non-atlas) component in sample s; u = joint unknown methylation profile, solved once across all samples rather than fit separately per sample

**What it does.** Standard cfDNA deconvolution assigns every methylated/unmethylated CpG fraction in the mixture to a cell type already in the reference atlas, so a cell type the atlas lacks gets smeared across the nearest known profiles and biases their fractions. Adding one extra column u, solved jointly across many plasmas rather than per sample, lets the data itself propose a shared unmethylated/methylated profile for whatever is missing, and the recovered share tells the reviewer whether an unrepresented cell type is contributing to the mixture before any cell is scored. This is the identification (atlas) side of the workflow, done ahead of scoring any single cell's performance.

**IAM's Law used.** none: this is the atlas/deconvolution step, not the law-scoring step. The field's own tag for it is statistics, not the law; it borrows a blind source-separation idea used to pull out a component common to many maps without a template for it (blind component separation across maps, CMB practice), adapted here to pool evidence across 33 plasma samples rather than solving each sample alone.

**How it works.** Not implemented on the branch: no function in run_series.py or elsewhere in the chain solves an unknown column jointly across samples. The planned reading is one extra column u shared by many plasmas and solved together with each plasma's shares, beta_s = sum_g f_sg mu_g + f_su u, so that the profile of a cell missing from the atlas is learned from the series. What the chain reads today is the per-sample unknown column (the unknown cell type reading), whose levels are set by IAM's Law and need no learning.

**Why it is built this way.** A profile for a cell the atlas lacks cannot be learned from one sample; it needs many plasmas solved together, which a single-sample stage cannot do. On the stored reference plasmas the jointly solved unknown took about 3 % (1.0-7.4 % across arms) with a flat, blood-like profile and no single cell standing out, with or without the megakaryocyte column: a share of that size is the baseline, not evidence of a missing cell. The per-sample law-level column avoids the learning step altogether.

**How it was tested.** No planted check yet covers this component, since no code implements it. Simulated recovery from earlier code is recorded: a hidden 15% component recovered with profile correlation 0.80 and share 0.155; recovery was weaker at a 5% hidden share with only 12 samples. A check for a series tool would plant a hidden column in many synthetic plasmas and require its profile and share to be recovered within their errors, and its share to read zero within error when nothing is hidden.

**How to change or replicate it.** Either run_series.py is written to perform this on the v3 marker levels, with a planted recovery check added to wire_checks.py, or this row is retired in favor of the per-sample unknown cell (stage_deconv_tools.catch_all). If implemented, it would read every plasma's v3 marker levels and calls from the stored bundles, solve the shared column with each plasma's shares, and write the column's profile and each plasma's share back with errors. No planted check yet covers this path.

**What is new against the field.** Learning unknown components jointly across samples is published: CelFiE estimates the methylation patterns and proportions of one or more unknown cell types across individuals (Caggiano et al. 2021); MetDecode learns unknown contributors on the fly from cfDNA; CelFEER carries the idea to reads. If wired, this row would add nothing beyond them except running on the law-level v3 markers. The chain's own contribution here is the per-sample unknown column set by the law.

**In cosmology.** *a free component for emission the model does not name*.

**Why cosmologists invented it.** Component separation keeps a term for emission the named components do not describe, so unmodeled signal does not distort them.

**How IAMCell adapts it.** The unknown-cell column, always in the fit: unexplained writing goes there instead of into the named cells.

**In power-system terms.** *estimation of an unmetered load class from many feeder snapshots* (same job). Where one class of load has no meters, its profile is estimated jointly from many snapshots, each with its own share. One reference-free column, shared by many plasmas and solved with each plasma's shares, would capture a cell type the atlas lacks (planned, not wired).

**Other inputs.** 33 reference plasma samples (code-check cohort); simulated-recovery check: hidden 15% component recovered with profile correlation r=0.80 and estimated share 0.155; weaker recovery at a 5% hidden share with only 12 samples; runs performed with and without the megakaryocyte column in the atlas; on the 33 reference plasmas the solved unknown share is about 3% and its profile is blood-like (no missing cell type signal).

**In the chain.** [run_series.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/run_series.py)

**Credit.** IAM (this work); blind component separation across maps (CMB practice).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Across 33 reference plasmas the unknown component takes about 3% (1.0-7.4% across arms), with a flat, blood-like profile and no single cell type standing out, with or without the megakaryocyte column; a share of that size is the baseline, not evidence of a missing type. Recovery weakens at a 5% hidden share with only 12 samples; the tool needs many plasmas solved together.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b12"></a>
### Read-level cell-of-origin assignment (each cfDNA fragment's cell)

**Basis:** DERIVED

**Read against.** DERIVED: each fragment scored at the law's level in each candidate cell (atlas v3 law levels)

**Question.** Given the string of methylation calls carried on one cfDNA fragment, what is the probability that the fragment came from each candidate cell type?

**Purpose.** Assigns each cfDNA fragment a probability of having come from each candidate cell type, combining the type's prior share with how well the fragment's own CpG calls match the type's reference pattern, so that each cell type's pool of molecules can later be scored on its own.

**Equation.** `each molecule's posterior over present types, P(g | pattern) ~ f_g prod_units p_g(calls); each cell's errors summed with these weights`  
*Symbols:* P(g|pattern) = posterior probability fragment belongs to cell type g given its observed calls; g = candidate cell type (from the atlas); pattern = the fragment's observed run of methylated/unmethylated CpG calls; f_g = prior fraction (abundance) of cell type g in the mixture; p_g(call_i) = probability of the i-th CpG call under cell type g's reference methylation pattern; PRODUCT_over_units = multiply across the ~2 CpG calls a fragment carries

**What it does.** Each sequenced cfDNA fragment, after bisulfite conversion, carries a short run of CpG methylation calls rather than a single site. This posterior combines each cell type's prior abundance with how well the fragment's own calls match that type's reference pattern, giving a soft (probabilistic) assignment of the molecule to its cell of origin instead of a hard call. It is a naming step by address, done fragment-by-fragment before any cell is scored, so that each cell type's pool of assigned molecules can later be scored on its own methylation entropy and epipolymorphism.

**IAM's Law used.** none: this is address/naming, not a law reading. Per the deconvolve-first-then-score ordering, fragments are assigned to a cell type here by posterior probability over the atlas; the law (IAM's Law, hold/stray scoring) is only applied afterward to each cell type's pooled, assigned molecules.

**How it works.** Two wired readings, both at the v3 Deconvolver marker CpGs, molecule by molecule. (1) stage_fragments._identify, on the .pat route: each molecule covering marker CpGs gets a posterior over the present cells, P(g | calls) proportional to f_g prod mu_g^y (1 - mu_g)^(1 - y), with f_g the Deconvolver's shares and mu_g the v3 reference level kept between 0.01 and 0.99. Output fragment_channel.assignment: assigned molecules and share per cell, mean marker calls per molecule, and the 50th to 99.9th percentiles of each molecule's top posterior. (2) stage_deconv_tools.read_origin, on the law-level reference: identical molecules pooled, read shares re-estimated by EM with errors from the observed information, confident molecules (posterior >= 0.95 and >= 3 marker CpGs), and molecules every atlas cell explains worse than the coin flip at each CpG (the full surface). The per-cell stage then weights each molecule by these responsibilities when it scores a cell on the law.

**Why it is built this way.** The CpGs of one molecule were written together on one strand of one cell, so the whole pattern is evidence for one origin; averaging per CpG throws that away. The posteriors are used as weights, not calls: cfDNA fragments carry a median of 2 calls at a marker unit, so single fragments cannot be named one by one. The comparison with the coin flip uses the law's ceiling (CEILING_EPS = 1/2): a molecule unlike every atlas cell and nearer the full surface is counted, never assigned to a cell.

**How it was tested.** W_FRAG_PAT (wire_checks_fragments.py): planted molecules from three cells at known shares on a tiny atlas v3 folder; per-molecule assignment recovers the planted shares. W_IDENT_ORIGIN (wire_checks_ident.py): read shares within 2 standard errors of the planted shares; the number of molecules unlike every atlas cell equals its exact enumerated expectation, for atlas molecules and for planted coin-flip molecules, within 2 Poisson standard errors.

**How to change or replicate it.** stage_fragments.py: _identify and MU_FLOOR; stage_deconv_tools.py: read_origin, READ_MIN_CPG and READ_GUARD; the choice of reference (law-level or measured; the two readings currently use different ones). The law's coin flip is eq:CEILING_EPS, computed in stage_law_constants.py from the law's measured inputs. Rerun W_FRAG_PAT and W_IDENT_ORIGIN. The confident threshold (posterior 0.95) and the minimum of 3 marker CpGs for the coin-flip comparison are written in read_origin; changing the reference used by the molecule assignment also changes the per-cell stage's weights, so W2 should also be rerun. After the checks pass, reprocess the stored samples with run_sample.py so every bundle carries the changed reading.

**What is new against the field.** Read-level cell of origin is established: Lehmann-Werman et al. 2016 identified tissue-specific cell death from the methylation patterns of single cfDNA molecules; UXM (Loyfer et al. 2023) deconvolves at fragment level; CelFEER uses read averages; per-fragment Bayesian origin was used for radiation damage (JCI Insight). This row uses that approach and adds two things: the law-level reference in the per-molecule likelihood, and a count of molecules nearer the full surface than any atlas cell.

**In power-system terms.** *non-intrusive load monitoring (each event attributed to the appliance that produced it)* (same job). Load disaggregation assigns each event in an aggregate meter reading to the appliance whose signature and prior usage best explain it. Each plasma fragment gets a probability of coming from each present cell, from the cell's share and how well the fragment's own calls match that cell's reference pattern.

**Other inputs.** f_g: prior cell-type fractions, estimated from the reference atlas/Globe for the sample; p_g(calls): reference per-CpG methylation probabilities for each cell type, from the atlas; number of calls per fragment (~2): a fact of the sequencing read length and bisulfite data format, not a law quantity.

**What it produces.** [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell); [Island excess per cell](HB_6_everything_iamcell_reports.md#res-each-cell-island-excess); [Cells not detected for scoring](HB_6_everything_iamcell_reports.md#res-each-cell-not-detected); [Cells separated on the law](HB_6_everything_iamcell_reports.md#res-each-cell-separated); [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [Read-level cell of origin](HB_6_everything_iamcell_reports.md#res-fragment-channel-assignment).

**Credit.** UXM fragment-level deconvolution method (field_ref: UXM fragment-level)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** cfDNA fragments carry a median of 2 CpG calls in a unit, and the reference held shares of the types overlap at a typical unit, so the best per-fragment posterior reached only 0.43 at the 99.9th percentile; single fragments cannot be named one by one against unit layouts. The data also show granulocytes, the mixture's largest share, missing from the stored-count reference.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b13"></a>
### Methylation-level deconvolution with physics-based reference channels

**Basis:** DERIVED

**Read against.** DERIVED: Expected unmethylated/methylated fractions come from EPS_DOMAIN and STRAY_DOMAIN, law module functional forms.

**Question.** In a mixed-cell-type or cfDNA bisulfite-sequencing sample, what held (methylated) and bare (unmethylated) reference tally should each cell type contribute at its classed CpGs so the mixture's methylation level can be deconvolved into cell-type fractions?

**Purpose.** Deconvolves a mixed or cfDNA sample using two physics channels beside the methylation levels: the law's maintenance error at each cell's methylated CpGs and the law's stray level at its unmethylated CpGs, so the fit uses what each molecule class should look like under the law and not only average levels.

**Equation.** `share fit on levels plus two channels: held channel E[unmethylated calls] = EPS_DOMAIN(x, L) at each cell's methylated CpGs; unmethylated channel E[methylated calls] = STRAY_DOMAIN(x, L, kappa) at its unmethylated CpGs`

**What it does.** Deconvolution with two physics channels beside the methylation levels: at each cell's methylated CpGs the expected unmethylated fraction is the law's maintenance error, and at its unmethylated CpGs the expected methylated fraction is the law's stray level. The channels make the fit use what each molecule class should look like under IAM's Law, not only average levels.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** Builds the reference levels the Deconvolver fits, cell by cell and marker by marker (law_reference, law_reference_v3). For each atlas cell with its own loose share L (atlas dictionary, measured by role) and each marker the atlas layout classes: held gives 1 - q with q = T x EPS_DOMAIN(x, L), where EPS_LAB carries the laboratory's term T (1 for the atlas laboratory, on held calls, measured by role) and loss_of_eps turns the counter's steady-state maintenance error into a per-call loss; unmethylated gives STRAY_DOMAIN(x, L, kappa), kappa the cell's own (1 - e) + t or the pooled 0.806, flagged; loose or unclassed keeps the measured atlas level. x is the domain looseness at the marker (atlas x250 / 250). The person spread is unchanged. The same fit is also run on the measured-level reference, and law_channel prints both share sets, chi2_red_law beside chi2_red_measured, law_levels_used, cells_on_the_law and kappa_pooled_cells. Resolution: marker CpG, per cell; one sample.

**Why it is built this way.** Held and unmethylated levels are set by the law (M, the slow-write rule, the domain term around l* = 1/e) and by each cell's own layout, so the reference carries no one laboratory's counting noise and no donor set's quirks. The laboratory's term enters only on held molecules, where it is measured. Loose markers keep their measured level by role: the coin flip is the law's ceiling, not a cell's operating level. After the planted comparison showed the law-level reference identifies at least as well as the measured one, it became the main identification reference; the measured reference is read beside it on every sample.

**How it was tested.** W_LAWREF (wire_checks_lawref.py): on the same planted mixtures, the law-level reference's coverage of planted shares is at least the measured one's minus 2 se and zero shares are not detected more often. W_LAWREF_MAIN: every held and unmethylated level equals the law channel's, loose levels are measured. W_IDENT_READ: law-channel shares on the planted values, and the law fits its own data at least as well.

**How to change or replicate it.** Law constants EPS_DOMAIN, EPS_LAB and STRAY_DOMAIN, with inputs ATLAS_TERM_LAW and KAPPA_POOLED, are computed in stage_law_constants.py from the law's measured inputs. In stage_deconv_tools.py: law_reference, law_reference_v3, LAW_REFERENCE_MAIN; the atlas layout is read by marker_layout (cls, x250, dictionary L and kappa). Checks W_LAWREF, W_LAWREF_MAIN and W_IDENT_READ are then rerun. A cell without its own L keeps its measured levels; a cell without its own kappa takes the pooled value and is listed in kappa_pooled_cells. Setting LAW_REFERENCE_MAIN to false returns the main fit to the measured reference, with the law channel read alongside it. Law values are not typed directly into a stage: a change to a law constant is made in stage_law_constants.py, computed from the law's measured inputs, and the chain's checks are rerun.

**What is new against the field.** Every published deconvolution reference (MethAtlas, UXM, CelFiE, cfSort, MetDecode) is measured on sorted cells or tissues, and CelFiE re-estimates its reference from the samples. No published reference methylation levels derived from a physical law exist. This adds that reference, cell by cell at its own layout, with the measured-level reference read beside it on every sample.

**In cosmology.** *Commander: components with physical models*.

**Why cosmologists invented it.** Commander fits each sky component with a physical model of its spectrum, so the separation rests on physics rather than on the data's statistics alone.

**How IAMCell adapts it.** Each cell type's levels come from the law (its steady-state maintenance error and stray level at its own layout), so the Deconvolver separates components with physical reference levels.

**In power-system terms.** *weighted least-squares state estimation on the network model* (same equation). The estimator fits bus states to measurements weighted by their accuracy, with expected values computed from the network model rather than history. The share fit is the same weighted least squares (with shares never negative and summing to one), and its reference levels at held and unmethylated CpGs come from the law at each cell's own layout.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Shares on the law's channels](HB_6_everything_iamcell_reports.md#res-deconv-tools-law-channel).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A cell without its own value in the atlas dictionary uses the pooled value and is flagged; read those cells with care. Low depth at a cell's classed CpGs leaves the channels thin. A cell type missing from the atlas has no channel.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b14"></a>
### Sibling-pair markers

**Basis:** STATISTICS

**Read against.** MEASURED LAYOUT: markers separating sibling cell types, from the atlas layout

**Question.** Between two closely related cell types, which CpG sites carry the methylation difference large enough to tell them apart, and how does each individual sequenced DNA fragment read at those sites?

**Purpose.** Finds the CpG markers that best separate two closely related sibling cell types and reads each sequenced fragment at those markers, so that a molecule can be assigned to the right sibling before any per-cell scoring.

**Equation.** `per sibling pair (g, h): markers where mu_g and mu_h differ most; each molecule's class read at those markers`  
*Symbols:* g, h = two closely related (sibling) cell types in the atlas; mu_g, mu_h = mean methylation fraction at a CpG site in cell type g or h; marker = CpG chosen because mu_g and mu_h differ most; fragment class = single-molecule bisulfite-read call at the selected markers (fully methylated, fully unmethylated, or mixed)

**What it does.** This step finds the CpG markers that best separate two sibling cell types whose average methylation profiles are otherwise close, then reads every sequenced fragment's own methylation pattern at just those markers to assign it a class. It is an address-finding step in the deconvolution atlas, resolving which sibling a molecule most likely came from before any per-cell scoring is done, and its output (per-fragment sibling classes) feeds the instrument-level contribution fit.

**IAM's Law used.** none: this is address/identity work (choosing sibling-pair markers and classifying fragments against them, i.e. the atlas), not performance scoring on the reference-point/operating-range law; per IAM's Law, identification by address and scoring by law performance are kept separate

**How it works.** On the .pat route, stage_fragments._identify takes every pair of present cells in the same lineage group (blood cells by lineage, other atlas cells by tissue family, read from stage_0_intake's LINEAGE and FAMILY tables; a cell in neither has no pair). For each pair it picks the 50 v3 markers where the two reference levels differ most. Each molecule touching those markers is weighted by its posterior of belonging to the pair (from the molecule assignment) and classed to the first or second cell by the sign of its log-likelihood ratio at those markers. Output per pair in fragment_channel.siblings: markers, weighted molecules, first_fraction with its binomial error, and the Deconvolver's own first fraction f_a / (f_a + f_b) beside it. Resolution: molecule, summed per pair. No law piece enters.

**Why it is built this way.** Close relatives share most markers, so a level-based fit trades share between them. Reading molecules only at the markers that separate the pair, and only molecules likely to belong to the pair, gives an independent split to set beside the Deconvolver's. Weighting by pair membership keeps other cells' molecules out of the count. Fifty markers matches the Deconvolver reference's marker count per class.

**How it was tested.** W_FRAG_PAT (wire_checks_fragments.py): planted molecules from two T-cell relatives and monocytes at known shares; the sibling classes recover the planted split. The plant places 2,000 all-held, 1,000 all-bare, and 3,000 loose CpGs on a tiny atlas v3 folder with known shares 0.3, 0.2, and 0.5, and each cell's own L and kappa, so the true split of the two T-cell relatives is known exactly. The check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** stage_fragments.py: SIBLING_MARKERS, MU_FLOOR, and _identify; the lineage and family tables in stage_0_intake.py (read as literals by _lineage_groups). Rerun check W_FRAG_PAT. A cell with no lineage or family entry in those tables forms no pair, so adding the twenty v3 cells that still lack a group would add pairs. More markers per pair adds molecules but admits markers where the two cells differ less. After the checks pass, reprocess the stored samples with run_sample.py so every bundle carries the changed reading before it is used.

**What is new against the field.** Molecule-level classification against reference patterns is established (Lehmann-Werman et al. 2016; UXM, Loyfer et al. 2023; CelFEER). This row applies it pair by pair to close relatives the level fit cannot separate, at the markers that separate that pair, and prints the molecule split beside the Deconvolver's split as a second meter. Where the two splits agree, the level fit's split of the relatives is supported; where they differ beyond the errors, the pair is read at lineage level.

**In power-system terms.** *measurement selection that separates two closely coupled states* (same job (link weak: for review)). To tell two parallel circuits apart, engineers choose the measurements whose response differs most between them. For each pair of sibling cell types the markers where their reference levels differ most are chosen, and each fragment is read there before it is assigned.

**Other inputs.** mu_g, mu_h: per-CpG mean methylation reference profiles for each sibling cell type (atlas); per-fragment methylation read-outs from bisulfite sequencing stored counts (tool this row); marker selection and fragment-class tallies drawn from stage_deconv_tools.py

**What it produces.** [Sibling-marker witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-siblings); [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [Sibling-pair molecule classes](HB_6_everything_iamcell_reports.md#res-fragment-channel-siblings); [The Locator: places that depart, at full resolution](HB_6_everything_iamcell_reports.md#res-where).

**Credit.** Credited to this work; methods documented within the chain.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Close siblings may share only a few markers with a large difference, and short cfDNA fragments carry few calls at them. Reference profiles from thin donor sets make the marker choice unstable.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b15"></a>
### Anomalous read detection, then tissue of origin (score first, identify after)

**Basis:** DERIVED

**Read against.** DERIVED: Reads are scored against the law's level in each cell. No planted check yet covers this scoring step; the background used for comparison is now measured per sample at fragment_channel.background rather than assumed uniform.

**Question.** Which cfDNA fragments carry a block of methylation states that departs from the operating range on held or bare CpGs, and once such a fragment is flagged, which cell type's layout does its remaining pattern match?

**Purpose.** Reads cfDNA score-first: it flags fragments whose run of methylation states departs from what the law predicts at held and unmethylated CpGs, then hands only flagged fragments to tissue-of-origin assignment, so that a rare clone's fragments are not washed out by forcing deconvolution first.

**Equation.** `stage 1: molecules whose steady-state maintenance error or strays depart from the law beyond the counting band; stage 2: their tissue of origin by layout`

**What it does.** This is a score-first, identify-after read on cell-free DNA: it first finds fragments whose block of methylation states, read as steady-state maintenance error to the right of the operating range or extra stray writing to the left, departs from what the law predicts at bare and held CpGs, counting whole runs on a single fragment rather than single sites. Only a flagged fragment is then handed to tissue-of-origin assignment, matched to the atlas cell type whose layout its remaining CpG pattern fits. Doing the scoring before the deconvolution matters in plasma, because a rare clone's departing fragments can be washed out if cell-type assignment is forced first.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Shift of selectivity with PMD fraction** (`LND_SHIFT`).

**How it works.** Planned in two stages: first flag molecules whose held losses or strays depart from the law beyond their counting band, before any cell is named; then name the flagged molecules' tissue by layout. No planted check yet covers the stage-1 flagging rule. Related readings that run now: fragment_channel.background (calls at all-bare CpGs, written per million, against the law's stray level mixed by each cell type's shares; fully written molecules with >= 3 such calls against the law's expectation; the sample's excess carried as its own term), the per-cell stage's score_first (written calls and fully written molecules per million at all-bare CpGs, read before identification), and the count of molecules unlike every atlas cell and nearer the coin flip. Inputs named by the row: x, the sample's loose share L and each cell type's layout L_ref. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**Why it is built this way.** Score first, identify after keeps the law in charge: a molecule is judged by its writing against the law, not by its likeness to a tissue profile. The recorded test showed a written-fragment count alone does not separate them: a reference plasma carried 9,776 fully written fragments per million at atlas-wide unmethylated CpGs against 5,412-6,791 in the tumor sample, because the all-bare background differs between samples. That background is now measured per sample, so a stage-1 rule can be written against it.

**How it was tested.** W_FRAG_PAT: an all-bare background planted at a known rate is recovered over the law's stray level. No planted check yet covers the stage-1 flagging rule itself. Such a check would plant molecules with held losses and strays at the law's levels, along with a small set departing beyond the counting band, and would require the flagged set to recover the planted departures at its stated false-flag rate, with the all-bare background planted separately.

**How to change or replicate it.** A new stage-1 rule is needed. It would sit in stage_fragments.pat_pass beside the background reading, using EPS_DOMAIN and LND_SHIFT from stage_law_constants.py, with a planted check added to wire_checks_fragments.py. The rule must use the sample's own measured background term so that a laboratory's false marks are not flagged as departures. The tissue-naming stage would then use the same atlas layout as the Deconvolver. Once the checks pass, the stored samples are re-read with run_sample.py so every bundle carries the changed reading. No planted check yet covers this rule.

**What is new against the field.** Read-level summaries of disorder are established: the proportion of discordant reads (Landau et al. 2014), epipolymorphism (Landan et al. 2012) and methylation haplotype load; they summarize reads, or score them against measured profiles. This row, once its rule is written, would add a molecule flag judged against the law's steady-state maintenance error and stray level at each CpG's domain, before any tissue is named. It is not built yet.

**In power-system terms.** *disturbance detection first, then fault location* (same job). A relay or recorder triggers on a departure from the expected waveform, and only triggered records go on to fault location. Fragments whose held losses or strays depart from the law beyond their counting band would be flagged first, and only those would be assigned a tissue (planned; the flagging step is not wired).

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); L_ref, the cell type's own layout PMD fraction (atlas dictionary)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.11 (D rises with the cell's loose share: one coin budget). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [The fragment channel](HB_6_everything_iamcell_reports.md#res-fragment-channel); [Anomalous molecules, scored first](HB_6_everything_iamcell_reports.md#res-fragment-channel-anomalous).

**Credit.** Read-level anomaly ideas are part of the SCOREFIRST plan.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Reference plasma carries more fully written fragments at atlas-wide unmethylated CpGs (9,776 per million) than the tumor sample (5,412-6,791 per million), so a written-fragment count alone does not separate them; this check was not met. In one early-onset colorectal tumor compared with its adjacent tissue at full depth, blocks were seen but the cascade was not. Short fragments with few calls limit run detection.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b16"></a>
### Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)

**Basis:** DERIVED

**Read against.** DERIVED: Ratio A_X compares eps_X to law's reference error eps(x,L_X) via EPS_DOMAIN/STRAY_DOMAIN scaled by T_lab.

**Question.** Inside a mixture, how far does each identified cell type's own maintenance error sit from the law's reference error at that cell's layout?

**Purpose.** Scores each cell type identified in a mixture by dividing its own maintenance error by the law's reference error at its PMD fraction and domain looseness, giving a reading on the law's scale (1 the reference point, right of 1 more writing) for every cell in plasma without reference samples.

**Equation.** `EM per cell X over molecules at X's unique held runs: P(y) = pi_X prod Bern(y; 1 - eps_X) + (1 - pi_X) sum_o w_o prod Bern(y; level_o,i law); A_X = eps_X / mean_i T_lab eps(x_i, L_X)  (the laboratory's term inside the expectation, on held calls)`

**What it does.** After the Deconvolver identifies the cells present, the molecules at each cell's unique runs are separated by a mixture fit, and the cell's own maintenance error is divided by the law's reference error at its own PMD fraction and domain looseness (after the laboratory's term). 1 is the reference point; above 1 is more writing; far left is the floor, where identity can no longer be held. This is IAMCell's answer in plasma: each cell scored on the law, with no reference samples.

**IAM's Law used.** Calls **Maintenance error rate on the law (control-free)** (`A_CONTROL_FREE`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`).

**How it works.** Per present cell X that the Deconvolver detects, on the .pat route (stage_percell_law.read). It reads X's unique held runs from the atlas (tier0/percell_ref_v3: runs where only X holds). Every molecule overlapping a run enters a two-part mixture: with weight pi_X it came from X and each call is written with probability 1 - theta_X (theta_X the per-call loss, fitted); otherwise it came from another present cell, weighted by its share, at that cell's law level at each CpG (held 1 - q, unmethylated STRAY_DOMAIN, loose measured). EM fits (pi_X, theta_X); the error comes from the effective calls. Score A_X = theta_X / (T x the law's per-call loss averaged over the run CpGs), through A_CONTROL_FREE; the law's per-call loss comes from EPS_DOMAIN(x, L_X) through loss_of_eps. L_X is the cell's own (atlas dictionary, measured by role). Fewer than 30 molecules: not assessable. Output each_cell A_cell, A_se. Resolution: molecule in, one score per cell. The present route () reads every scored cell a second way: CpGs the cell holds while every other cell present is unmethylated, and CpGs it holds on molecules that also carry a call on the cell's own unmethylated run, which tags the molecule's origin; those tagging calls are read at the cell's law level, and only the calls at CpGs it holds fit its loss. The held score takes the unique runs when they give one and the present route otherwise. A fit whose rate stops at its lower bound (no loss on the cell's calls) is not a reading: the cell reports not assessable with the one-sided 95 % upper limit a zero count allows (3 events over its effective calls), never a score of 0.

**Why it is built this way.** Unique runs mean X's score does not come out of unmixing: only X holds there, so other cells' molecules are recognizable and are modeled at their own law levels. The fitted rate and the law's rate are both per call, so like is compared with like. 1 is the law's reference point; above 1 reads right of it, more writing toward the full surface. No control samples enter.

**How it was tested.** W2 (wire_checks.py): two cells at shares 1/2, molecules drawn whole on the law; X's held score reads 1 over 10 seeds within 2 standard errors. W_EXACT: molecules drawn whole on the law read 1 and the laboratory's term acts as a pure divisor. W_LAWPRINT reads a cell planted off the reference point. The planted molecules are drawn whole across unique runs, loose CpGs and all-bare CpGs, each from one cell at its per-call level everywhere, with a laboratory term of 1, so the known answer is exactly 1. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. The constants used here live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun. W_PRESENT_ROUTE: three cells, the scored one with no CpG of its own to hold, read only through tagged molecules: 0.998 +- 0.016 planted at 1 and 2.015 +- 0.021 planted at 2 over 10 seeds (k = 2). Planted check W_BOUNDARY_FIT: no loss on 7 calls reads not assessable with an upper limit of 14.3; 4,000 molecules at the law's rate read 0.985 +- 0.032.

**How to change or replicate it.** The constants come from eq:EPS_DOMAIN and eq:A_CONTROL_FREE, with input ATLAS_TERM_LAW, computed in stage_law_constants.py. stage_percell_law.py: em_cell, law_levels, read, MIN_MOLECULES; the atlas files tier0/percell_ref_v3.npz and dictionary.json. Rerun W2, W_EXACT and W_LAWPRINT. The per-cell scores feed the fingerprint check and the within-person readings, so those change with any change here. MIN_MOLECULES is a counting limit, not physics. Law values are never typed into a stage directly: a check refuses a law module that differs from the constants file, so a change to a law quantity is made in stage_law_constants.py and the chain's checks are rerun.

**What is new against the field.** Cell-type-specific methylation in bulk samples is estimated by TCA (Rahmani et al. 2019) and CellDMC (Zheng et al. 2018), which learn each cell's levels across many samples and compare groups. This row reads one cell in one sample against the law's derived steady-state maintenance error at that cell's own layout, on molecules at runs only that cell holds, with no cohort and no control samples.

**In power-system terms.** *loss accounting per feeder against its own expected losses at its own loading* (same job). On a shared bus, each feeder's measured losses are compared with what its own loading should lose. Each cell found in a mixture has its own maintenance error read at the runs only it holds and divided by the law's error at its own loose share and looseness: 1 is the reference point, right of 1 is more writing.

**Other inputs.** the sample's observed maintenance error; x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); T_lab, the laboratory's calibration term (measured by role)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.14 (Each laboratory's term: measured by role, always). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_percell_law.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_percell_law.py)

**What it produces.** [Each cell's maintenance error rate](HB_6_everything_iamcell_reports.md#res-each-cell-cells-held); [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere); [Chromosomes read](HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes); [E_hold](HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold); [Second per-cell score (extras)](HB_6_everything_iamcell_reports.md#res-percell-b).

**Credit.** This work; methods as credited in the applicable sections.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** At low cell-equivalent depth (share times depth below about 0.3x), unplanted cells read well off 1, with a median of 1.59 below 0.01x depth. At 0.3x or more, macrophage siblings read 0.52-0.62 and erythroid progenitors read 2.95, both with small errors; this reflects a bias rather than a counting error, so such readings should be treated as exceedances requiring re-check.

Scored against the atlas rate, every cell in an EM-seq plasma sample read 1.5-6 errors to the left of it, and no planted check yet covers this range. A planted gain became readable only at a 10% share.

Cells with no runs of their own. The score reads a cell only on runs that no other cell type in the atlas holds, so that every molecule's origin is read and nothing is shared out by the cells' shares (an earlier reading that shared the steady-state maintenance error out by the shares was 10 to 30 times noisier than counting allows in plasma). Blood cells are held wherever almost every tissue is held, so granulocytes and monocytes have no such held runs and read as not assessable, although many of the sample's molecules sit on their own unmethylated runs. This is a limit of the site rule, not of IAM's Law, which gives the expected level at every CpG for every cell.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b17"></a>
### Per-cell de novo methylation rate in a mixture (bare score per cell)

**Basis:** DERIVED

**Read against.** DERIVED: Rate compared to IAM's Law prediction (ln D_i via L*, domain looseness) for that cell's layout.

**Question.** Once a plasma mixture has been deconvolved into its component cell types, how does each called cell type's de novo methylation rate at its own distinguishing CpG sites compare with the rate IAM's Law predicts for that cell type's layout?

**Purpose.** Scores each cell type called in a plasma mixture on its de novo methylation at its own distinguishing CpG sites against the rate the law predicts for that cell's domain looseness, the unmethylated-side half of scoring each cell on its performance.

**Equation.** `same mixture likelihood at X's unique unmethylated runs with X's rate q_X; B_X = q_X / mean_i 1/(1 + D_i), ln D_i = LND_LEVEL + n_b - n_b ln(x_i / l*)`

**What it does.** This bare score takes each cell type already identified by address in a plasma mixture (deconvolution) and asks whether its de novo methylation at its own private CpG sites sits on the curve IAM's Law predicts for a cell of that domain looseness, or whether it is writing more or less than the law expects. A value near 1 means the called cell's stray methylation matches the reference performance for its layout; departures flag cells pushed toward more writing (right of the reference point) or toward lost identity (the floor). It is the performance half of the identify-by-address, score-by-performance workflow for mixtures.

**IAM's Law used.** Calls **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The same mixture model as the methylated side, at X's unique unmethylated runs (only X keeps them unmethylated), fitting X's stray rate q_X, the per-call chance that a CpG X keeps unmethylated is written. The meter is formed first (meter_excess): the sample's mark rate at the all-bare CpGs (every classed cell keeps them unmethylated) in excess of the law's own strays there (STRAY_DOMAIN at each present cell's x, L and kappa, mixed by the shares), floored at 0. Score B_X = (q_X - meter) / mean_i STRAY_DOMAIN(x_i, L_X, kappa_X), where ln D_i = LND_LEVEL + n_b (1 - ln(x_i / l*)) and n_b = kappa_X Q_CELL (1 - L_X). kappa_X is the cell's own (1 - e) + t from the atlas dictionary (measured by role) or KAPPA_POOLED 0.806, flagged. Output B_cell, B_se, q_cell, q_law, meter. Resolution: molecule in, one score per cell.

**Why it is built this way.** Strays at a cell's unmethylated CpGs are the writer's (DNMT3A/B) selection errors, and the law sets their rate through ln D at the domain's looseness. The meter removes the laboratory's false marks (incomplete conversion) without removing the law's own strays, so the score reads the cell and not the chemistry. 1 is the law's reference point; above 1 is more writing.

**How it was tested.** W2 (wire_checks.py): the bare score reads 1 on molecules drawn on the law, with the meter formed as the excess at the all-bare CpGs. W4 checks the same law level in the whole-sample bare score (stage_bare_side): planted at the law's own D it reads 1, and a layout without kappa takes KAPPA_POOLED, flagged. W_LAWPRINT: a cell planted with three times its type's stray writing reads right of the type's point.

**How to change or replicate it.** Constants eq:STRAY_DOMAIN, eq:LND_LEVEL, and eq:NB_BARE, with input KAPPA_POOLED, are computed in stage_law_constants.py from the law's measured inputs. stage_percell_law.py: meter_excess, reads a per-cell kappa dictionary. Checks W2, W4, and W_LAWPRINT are rerun. The meter needs the domain looseness at the all-bare CpGs; without it nothing is removed, and this is stated plainly. The scores feed the fingerprint check and the within-person readings. Law values are not entered directly in a stage: a check rejects a constants module that differs from stage_law_constants.py, so changes to a law value are made there and the chain's checks are rerun.

**What is new against the field.** Gains of methylation at unmethylated regions are studied in the field as differences between groups, and cell-specific levels are estimated across cohorts (TCA, CellDMC). This row reads one cell's stray rate in one sample against the law's level at that cell's layout, with the laboratory's false-mark rate removed as its excess over the law. The meter is the sample's own excess at sites every cell keeps unmethylated, so it needs no control sample.

**In power-system terms.** *mis-operation rate per relay against its expected rate* (same job). Each relay's false operations are counted and compared with the rate expected for its class and duty. Each cell's stray writing at the runs only it keeps unmethylated is compared with the rate the law gives at that cell's own looseness.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_percell_law.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_percell_law.py)

**What it produces.** [Each cell's stray writing rate](HB_6_everything_iamcell_reports.md#res-each-cell-cells-bare); [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere); [Second per-cell score (extras)](HB_6_everything_iamcell_reports.md#res-percell-b).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A cell without its own value in the atlas dictionary uses the pooled value and is flagged. At small shares and low depth a cell's private CpG sites carry few reads. Incomplete bisulfite conversion adds spurious marks at unmethylated sites and lifts the reading.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b18"></a>
### Sporadic de novo errors versus coordinated methylation blocks on one read

**Basis:** DERIVED

**Read against.** DERIVED: Binomial tail test (1/(1+D) error rate) against law-derived ceiling defines coordinated block vs stray.

**Question.** On a single sequenced molecule, does the pattern of methylated CpGs look like independent stray writing error, or does it look like a coordinated block of methylation (maintenance or de novo activity acting together)?

**Purpose.** Tests whether the methylated CpGs on one molecule look like independent stray writing (the writer's one-step selection error) or like a coordinated block written together, and searches for such blocks in both directions before assigning each to its cell.

**Equation.** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`

**What it does.** Each unmethylated CpG carries the writer's one-step selection error 1/(1 + D), so a molecule with a few scattered marks is what independent strays look like. A molecule with far more marks than this binomial allows is a coordinated block: methylation written together on one molecule. Score-first searches for these blocks in both directions (written blocks where every reference cell is unmethylated; unwritten runs where every cell is methylated) and then assigns each to its cell.

**IAM's Law used.** Calls **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The per-read test the row names (j marks of k against Binomial(k, 1/(1 + D)), block beyond the 1e-3 tail) is not in the code, and the output key it names does not exist. What is wired, on the .pat route: (1) in fragment_channel.background, molecules with >= 3 calls at all-bare CpGs that are written at every call, per million, against the law's expectation (the product of each CpG's stray level, mixed by the Deconvolver's shares); (2) the per-cell stage's score_first (written calls and fully written molecules per million at all-bare CpGs, read before identification); (3) uxm_on_law: each molecule's most likely state among the law's three levels at l* = 1/e and the sample's L (held; unmethylated stray level, kappa pooled and flagged; the coin flip), with shares U, M and X and their errors. Resolution: molecule.

**Why it is built this way.** Sporadic strays are independent per call at the law's stray level, so a molecule written at every all-bare CpG should be rare: the product of small levels. An excess over that expectation says coordinated writing on one molecule, a block. Comparing with the law's expectation, not a control, gives the zero. The coin-flip state is the full surface (CEILING_EPS = 1/2), so X counts molecules at the ceiling.

**How it was tested.** W_FRAG_PAT (wire_checks_fragments.py): the all-bare background planted at a known rate is recovered over the law's stray level; the law U/X/M shares recover planted states; the old cut-off U/X/M keys leave the bundle. No planted check yet covers a per-read binomial-tail block call. The plant draws molecules from three cells at known shares on a tiny atlas v3 folder with all-held, all-bare and loose CpGs, and adds written calls at all-bare CpGs at a known background rate of 0.003, so the excess over the law's stray level is known. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** stage_fragments.py: pat_pass (background), uxm_on_law, _law_states; stage_percell_law.gather (score_first). No planted check yet covers a per-read binomial tail in pat_pass. Law nodes eq:STRAY_DOMAIN, eq:CEILING_EPS, KAPPA_POOLED. The check W_FRAG_PAT is rerun. The minimum of 3 calls for a fully written molecule is a counting choice; molecules with fewer calls at all-bare CpGs carry too little evidence to separate a block from a stray. The three law states use the pooled kappa and l* = 1/e, both read from the law module. Law values are never typed into a stage: the physics audit refuses a law module that differs from the constants in stage_law_constants.py, computed from the law's measured inputs. A change to a law piece is made there, and the chain's checks are rerun.

**What is new against the field.** Coordinated methylation on single reads is summarized in the field by methylation haplotype load, the proportion of discordant reads (Landau et al. 2014) and epipolymorphism (Landan et al. 2012), and UXM (Loyfer et al. 2023) classes molecules as U, X or M by fixed cut-offs. This row replaces the cut-offs with the law's three levels and compares fully written molecules at all-bare CpGs with the law's exact expectation.

**In power-system terms.** *capacity outage probability table (independent units, binomial)* (same equation). For k identical units each out with probability p, the chance that j are out at once is binomial; more simultaneous outages than that table allows means a common cause. The same binomial gives how many stray marks j of k calls one molecule should carry from independent selection errors; a molecule beyond the tail is a block written together (planned per-read test).

**Other inputs.** k, the number of CpG sites scored per read, is set by the assay/platform (a fact of the sequencing read, not of the law); the 1e-3 tail cutoff is a chosen statistical significance threshold (a data-analysis convention); D/p enters as a value already produced by the law module elsewhere, not recomputed here

**Derivation.** Derived in the long form: 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_percell_law.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_percell_law.py)

**What it produces.** [Sporadic versus coordinated writing](HB_6_everything_iamcell_reports.md#res-fragment-channel-blocks); [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere); [Shape of losses on single molecules](HB_6_everything_iamcell_reports.md#res-where-shape); [Expected under the law](HB_6_everything_iamcell_reports.md#res-where-shape-expected); [Molecules read](HB_6_everything_iamcell_reports.md#res-where-shape-molecules); [Sites read](HB_6_everything_iamcell_reports.md#res-where-shape-sites); [Whole-sample shape reading](HB_6_everything_iamcell_reports.md#res-where-shape-whole); [By window size](HB_6_everything_iamcell_reports.md#res-where-shape-windows).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The number of CpGs per read is set by the assay, and short cfDNA fragments give few calls and little power. Incomplete bisulfite conversion produces spurious methylated marks that can mimic strays or blocks. Allelic (imprinted) and sex-chromosome sites can carry coordinated patterns that are not new writing.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b19"></a>
### Stacked per-cell signal across marker CpGs (brilliance-weighted z)

**Basis:** DERIVED

**Read against.** DERIVED: stacked evidence at marker CpGs against the law's level, weighted by brilliance

**Question.** After the reads for a plasma sample have been sorted to candidate cell types, how strong is the combined evidence, pooled across all of that cell type's marker CpG sites, that this cell's signature is actually present in the mixture?

**Purpose.** Stacks weak evidence across all of a candidate cell type's marker CpGs, each weighted by its precision, into one combined detection score for whether that cell's signature is present in a plasma mixture.

**Equation.** `z_X = sum_i w_i (y_i - p_others,i) / sqrt(sum_i w_i^2 var_i), w_i = brilliance`  
*Symbols:* {'z_X': 'stacked detection statistic for cell type X, pooled over marker CpG sites', 'i': "index running over the cell type's marker CpG sites", 'y_i': 'observed methylation signal at site i (e.g. methylated-read fraction from bisulfite sequencing of the cfDNA)', 'p_others,i': "expected signal at site i under the competing ('not X') cell-type model", 'w_i': "brilliance weight for site i — how much that site's evidence is trusted relative to its own noise", 'var_i': 'variance of the signal at site i across unique sequencing runs'}

**What it does.** Any single marker CpG is too noisy on its own to call a cell type present in a cfDNA mixture, so this stacks the weak evidence from many sites into one combined score, each site weighted by how reliable (brilliant) its own signal is. It is the pooling step that follows deconvolution's address-finding: once reads are assigned to a candidate cell type (the atlas step), this collects the methylation evidence across that cell type's marker sites into a single per-cell detection number before any scoring against the reference level is attempted. The weighting-and-stacking idea is carried over from cosmology's practice of stacking many individually sub-threshold signals to recover a collective detection (stacked maps), not from a methylation-specific method.

**IAM's Law used.** none: this is a detection/aggregation statistic over raw per-site methylation evidence (brilliance-weighted stacking, credited to cosmology's stacked-map practice), computed before any IAM's Law scoring is applied — it feeds the per-cell evidence pool that a later Law step reads, but calls no law constant or law function itself

**How it works.** For each cell k, stack_z refits the sample without k (shares and offset), so the other cells take whatever they can of k's signal; what remains, y - p_others, is stacked over every marker CpG. Weights: c_i = k's brilliance at the marker, signed by d_i = k's reference level minus the mean of the other cells' levels (or d_i times the fit's fixed weight when the atlas layout gives no brilliance). z_k = sum c_i (y_i - p_others,i) / sqrt(sum c_i^2 v_i), with v_i the fit's per-marker variance. Output deconv_tools.cells[].stack_z and stack_weight. Resolution: marker CpGs in, one z per cell per sample. No law piece enters.

**Why it is built this way.** A cell too faint at any one marker can show when every marker is added with its sign. The weights never depend on the sample's own levels, because a weight built from the data correlates with the residual it multiplies and biases z. Refitting without k is the conservative choice: only signal the other cells cannot take counts for k.

**How it was tested.** W_IDENT_SHARES (wire_checks_ident.py): the stacked signal of absent cells has mean 0, judged on one mean per mixture (null mean 0.023, standard deviation of the mixture means 0.33). W_IDENT_READ: the planted cells read z above 2 (about 5). The null is judged on one mean per mixture because the absent cells of one sample share its residual and are not independent of each other. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** stack_z and _brill_weights in stage_deconv_tools.py; the brilliance layer from the atlas. Rerun W_IDENT_SHARES and W_IDENT_READ. Without the atlas layout the weights fall back to the reference contrast times the fit's fixed weight, and stack_weight records which was used. Any change must keep the weights independent of the sample's levels, or the null mean will move off zero. After the checks pass, re-read the stored samples with run_sample.py so every bundle carries the changed reading. No planted check yet covers this.

**What is new against the field.** Stacking many faint signals with fixed weights is a cosmology practice (stacked maps, as in Planck analyses), and methylation deconvolution already pools markers into regions (UXM, CelFiE). This row adds a per-cell stacked residual taken after refitting the sample without that cell, with weights fixed by the atlas and not by the sample. It is read beside the share and the matched filter as a third look at the same cell.

**In cosmology.** *stacking*.

**Why cosmologists invented it.** Sources too faint to see one by one are detected by averaging the map at many known positions, weighted by their expected signal.

**How IAMCell adapts it.** Each cell's stable birthmarks stacked with brilliance weights, genome-wide, outside the call's markers.

**In power-system terms.** *detection of a small hidden injection from its residual signature* (same job (link weak: for review)). A small unmetered generator is found by projecting the estimator's residuals onto that generator's sensitivity pattern across many measurements. The other cells are fitted first, and what remains is summed over one cell's marker CpGs, each weighted by how well it sees that cell, to give one detection score.

**Other inputs.** y_i (observed per-site methylated-read fraction from bisulfite sequencing), p_others,i (expected signal under the alternative cell-type model), var_i (per-site variance across unique runs), w_i/brilliance (a precision weight per marker site) — all drawn from the per-marker evidence table (unique-run entries), none from the law module

**What it produces.** [Each called cell's own stacked evidence (z)](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z); [Per-cell tool readings](HB_6_everything_iamcell_reports.md#res-deconv-tools-cells); [The Information Sphere (Law Sphere)](HB_6_everything_iamcell_reports.md#res-law-sphere).

**Credit.** Weighted-stacking detection practice from cosmology (e.g. Planck stacked maps)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The weights rest on per-site variances estimated from unique runs; poorly estimated variances distort the stack. Neighboring marker CpGs are correlated and overstate the evidence if treated as independent. Few markers or low depth limit the combined score.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b20"></a>
### Cell-type consistency check (law fingerprint check)

**Basis:** MEASURED BY ROLE

**Read against.** CALIBRATION: Expected point derives from law, but spread sigma is empirical atlas reference calibration, not law output.

**Question.** After a found cell in a plasma mixture has been assigned to a cell type by the deconvolver, how far does its own methylation-derived law fingerprint sit from that type's expected operating point, measured in units of the type's own spread?

**Purpose.** Checks whether a found cell's own law fingerprint (its hold and stray readings) sits near the expected operating point of the cell type it was assigned, in units of that type's spread, catching misassignment or an atypical contributor in a mixture.

**Equation.** `d_X = distance of (A_X, B_X) from the type's point in units of its spread`

**What it does.** This is the scoring half of deconvolution: once a cfDNA-derived cell is placed at an address by the atlas (the Globe), this check asks whether its own law fingerprint -- its hold and stray readings from CpG methylation -- actually looks like that cell type's expected fingerprint, or is an outlier. A large d_X flags a found cell whose methylation profile (maintenance vs. de novo signature, PMD/stray behavior) is inconsistent with its assigned identity, which matters for catching deconvolution misassignment or an atypical contributor in a mixture.

**IAM's Law used.** none: the law itself only supplies each side of the comparison -- the per-cell A_X/B_X readings from upstream per-cell law scoring, and the type's expected point A_type/B_type from Q_CELL and the type's loose share/domain looseness (via N_HELD, EPS_DOMAIN, LND_DOMAIN). The distance d_X itself is a standardized distance (a z-score-style metric, from statistics), not a law reading, which is why the source marks it 'not a law reading'.

**How it works.** Right after the per-cell stage, stage_lawprint.attach turns each found cell's scores into law numbers: the steady-state maintenance error carried to l* = 1/e, eps* = A x EPS_DOMAIN(L_STAR, L); E_hold read = E_OF_EPS(eps*); phi read = PHI_OF_ODDS((1 - eps*)/eps*); l* read = LSTAR_OF_E0; ln D at l* from LND_DOMAIN plus the two-state odds of the cell's stray level. The type's point is the median over the atlas v3 libraries of that type that the atlas uses, each read on the law by the same functions (measured by role: identity). Per axis: held h = ln A_cell - ln A_type; bare b = ln D_type - ln D_cell; positive is right of the type's point, more writing. Half-width = OPERATING_HALFWIDTH(se, W), k = 2, with se the cell's metering error combined with the type point's counting error and W the law module's person width (0.04 held, 0.08028 bare). Output: each cell's law_fingerprint, distance per axis, and the types whose points hold the cell (named by the law, nearest five).

**Why it is built this way.** A cell named by its address should also sit where its type sits on the law's two independent axes. If it does not, the naming, a contamination or a real departure is flagged for re-check, never diagnosed. One person width from the law module, not a per-type spread from a cohort, keeps the gauge free of control samples. E_hold, phi and l* are one held number shown three ways, so the check uses only two axes: held and bare.

**How it was tested.** W_LAWPRINT (wire_checks.py): at A = 1 the held numbers return E_HOLD, PHI and L_STAR exactly; a planted cell lies inside its type's range on both axes, its own type is nearest, a far type is not inside, a library marked unused is not used; the same cell with three times its type's stray writing is an exceedance right of its point on the bare axis and stays inside on the held axis; one changed byte in the libraries table is refused.

**How to change or replicate it.** stage_lawprint.py: type_points, cell_numbers, compare, NEAREST; the call block in run_sample.py after the per-cell stage. Nodes eq:E_OF_EPS, eq:PHI_OF_ODDS, eq:LSTAR_OF_E0, eq:LND_DOMAIN, eq:OPERATING_HALFWIDTH, inputs SD_PERSON_LN_HELD and SD_PERSON_LND_BARE; the tables tier0/lawprint_libraries.csv and libraries.csv. Rerun W_LAWPRINT. The type points are measured by role from the libraries, so reading an updated version of the libraries moves them; the published table is checked against a manifest and rejected if it differs. NEAREST is a display length, not physics. Law values are not typed directly into a stage: a check rejects a law module that differs from the constants computed in stage_law_constants.py from the law's measured inputs, so a change to a law piece is made there and the chain's checks are rerun.

**What is new against the field.** The field checks a sample's identity by comparing its methylation profile with reference profiles. The consistency check of a separated component (Planck 2016) and template matching of a source's colors (Bolzonella, Miralles and Pello 2000) are the borrowed ideas. This row adds a second, independent naming channel: the cell's performance on the law, compared with its type's point, inside a k = 2 range set by the law module's person width.

**In power-system terms.** *unit performance against its class's design curve* (same job). A unit's measured operating point (heat rate, efficiency) is compared with the expected point for its class, in units of the class's spread. A found cell's own hold and stray readings are compared with its assigned type's point on the law, catching a misassignment or an atypical contributor.

**Other inputs.** Per-cell A_X, B_X from the prior per-cell law stage (law_sphere.percell_law.cells[]); the type's expected point A_type, B_type from the law given that type's layout; the type's reference spread sigma_A, sigma_B from the atlas reference cohort for that cell type.

**Why it is measured, not derived.** the type's expected point follows from the law once the type's loose share and domain looseness are supplied, but the spread (sigma) around that point is an empirical property of the atlas reference cohort for that cell type -- a calibration of the reference measurement, not a universal output of the law formula.

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/run_sample.py)

**What it produces.** [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell); [Each cell's law fingerprint](HB_6_everything_iamcell_reports.md#res-each-cell-cells-law-fingerprint); [Island excess per cell](HB_6_everything_iamcell_reports.md#res-each-cell-island-excess); [Cells not detected for scoring](HB_6_everything_iamcell_reports.md#res-each-cell-not-detected); [Cells separated on the law](HB_6_everything_iamcell_reports.md#res-each-cell-separated).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Spread estimates are less reliable for a cell type with few reference donors. A cell missing from the atlas will be assigned to a neighbor and may appear far from it. The law readings are set by the cell type and name the cell well above chance.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b21"></a>
### Unknown cell type (reference-free deconvolution catch-all column)

**Basis:** DERIVED

**Read against.** DERIVED: Level set to law's held/bare/1-2 state per sample layout, per EPS_LAW/L_STAR convention, not atlas reference.

**Question.** When a plasma cfDNA mixture is deconvolved without matching every component to an atlas cell type, what methylation-state share should the law assign to the left-over, unidentified component?

**Purpose.** Adds a reference column for a cell type the atlas does not contain, with levels taken from the law (methylated, unmethylated or one half) on a layout solved in the sample, so that DNA from a missing cell type is absorbed there instead of spread over the wrong cells.

**Equation.** `level_i = held law level, bare law level or 1/2 per the layout solved in the sample`

**What it does.** A reference column for a cell type the atlas does not contain: its levels are the law's own (methylated, unmethylated or 1/2) on a layout solved in the sample, so DNA from a missing cell type is absorbed there instead of being spread over the wrong cells.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** One extra column beside the 74 atlas cells (catch_all), solved in the same fixed-weight fit, all shares summing to 1. Its level at each marker is IAM's Law's level of the state most atlas cells are in there (unknown_column: the atlas layout's majority class; without the layout, held where most reference levels lie above 1/2): held 1 - q with q = T x EPS_DOMAIN(x, L); unmethylated STRAY_DOMAIN(x, L, KAPPA_POOLED), which carries n_b = kappa Q_CELL (1 - L); loose 1/2 (CEILING_EPS). x is the median looseness of the atlas cells at that marker; L is the sample's own loose share, or the median of the atlas cells' L when not given. Its person spread is the atlas cells' median. Output deconv_tools.unknown_cell: share, u (joint model), interval share +/- 2u, detected when the lower end is above 0, majority state counts, loose share used and its source.

**Why it is built this way.** The markers are the 74 cells' identity marks. A cell the atlas lacks carries none of them, so at every marker it sits in the state most cells are in, at the level the law gives that state at the marker's looseness and the sample's loose share. That gives a column with nothing learned, from one sample. kappa is pooled because an unknown cell has no dictionary value of its own.

**How it was tested.** W_IDENT_UNKNOWN (wire_checks_ident.py): with atlas cells only, the unknown's interval holds 0 at the stated rate; with an unknown planted at 15%, its interval holds 15% at the stated rate, the share is unbiased, and it is always detected. W_IDENT_READ reports the interval on a planted sample. The null arm draws 40 mixtures of atlas cells only; the planted arm adds the unknown column at 15% in 20 mixtures, at 15 calls per marker, with the column built at l* = 1/e and a loose share of 0.2. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone as python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** To change this field: edit stage_deconv_tools.py, specifically unknown_states, unknown_column, catch_all, and the block in read() that chooses the loose share and the looseness. The law constants EPS_DOMAIN, EPS_LAB, STRAY_DOMAIN, CEILING_EPS, and the input KAPPA_POOLED live in stage_law_constants.py, computed from the law's measured inputs. Changes to these are made there, and the chain's checks are rerun, including W_IDENT_UNKNOWN and W_IDENT_READ. Giving read() the sample's own loose share (from the molecule count) replaces the atlas median and is recorded as the source. Law values are never typed directly into a stage: a law module that differs from its measured inputs is rejected, so a change to a law constant is made in stage_law_constants.py and the module is recomputed from there.

**What is new against the field.** Unknown components in cfDNA deconvolution are published: CelFiE learns the patterns and proportions of unknown cell types across many samples (Caggiano et al. 2021); CelFEER sets the unknown reference to zero and tends to overestimate it; MetDecode learns unknown contributors from cfDNA. This row sets the unknown column's levels from the law in one sample, with nothing learned. No prior use of a law-derived unknown column has been documented.

**In power-system terms.** *pseudo-measurement for an unmonitored load, set from the engineering model* (same job). Where a load has no meter, a value from the engineering model is put in so the estimator can still solve, and the residuals show whether it fits. The unknown column takes the law's own levels at the layout solved in the sample, so DNA from a cell missing from the atlas is absorbed there instead of spread over the wrong cells.

**Other inputs.** kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged); L, the sample's PMD fraction (loose share); n_b, the unmethylated-side amount

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Unknown-cell share](HB_6_everything_iamcell_reports.md#res-cell-shares-unknown-cell); [Unknown cell (tools)](HB_6_everything_iamcell_reports.md#res-deconv-tools-unknown-cell).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The layout solved in the sample is poorly constrained at low depth. The pooled cell value is used when no cell-specific value exists and is flagged.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b22"></a>
### cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)

**Basis:** DERIVED

**Read against.** DERIVED: Bins split into loose/firm via L_STAR threshold (x>1/e vs <1/e), a law module quantity.

**Question.** In plasma cfDNA, does the short-to-long fragment ratio differ between loose and highly methylated domains, and can that split be used as a fragmentomic proxy for domain looseness in deconvolution?

**Purpose.** Measures the short-to-long cfDNA fragment ratio in domains the law sorts as loose or firm, as a fragmentomic companion to methylation for domain looseness in plasma deconvolution.

**Equation.** `R = short / long per bin; split by the law's domains (x > 1/e vs < 1/e)`

**What it does.** DELFI-style fragmentomics tracks how nuclease accessibility and nucleosome protection shape cfDNA fragment lengths; open, more accessible chromatin (often overlapping PMDs and de-novo/maintenance methylation loss) tends to shed shorter fragments, while compact, firmly held domains protect longer ones. Binning the short/long ratio by the law's loose-versus-highly methylated domain split gives a fragmentomic companion signal to the methylation read-out, useful for deconvolving cell-of-origin mixtures in plasma before scoring each contributing cell type on the law.

**IAM's Law used.** Calls **Reference domain looseness (1/e)** (`L_STAR`).

**How it works.** Needs an aligned paired-end BAM (hg19 for the domain split). Autosomal read pairs pass mapping quality 30, proper pairing and fragment length at most 1,000 bp. size_profile counts short (100-150 bp) and long (151-220 bp) fragments: the genome-wide ratio short/long with its counting error, the ratio in every 5 Mb bin, and the full length histogram. With the atlas v3 positions, each fragment's midpoint takes the domain looseness x of the nearest atlas CpG (weighted by the present cells' shares), and the ratio is split at the law's l* = 1/e into firm (x <= l*) and loose (x > l*) domains, with loose - firm and its error. Output fragment_channel.F1. On a .pat alone it returns not available, with the reason. Resolution: fragment, summed per bin, per domain class and per sample.

**Why it is built this way.** Fragment length is address, read with established nucleosome geometry and DELFI's class limits. The law enters only through L_STAR, which splits firm from loose domains: if looser chromatin is cut differently, loose - firm shows it with its error, without a control cohort. Paired ends are needed because a .pat file carries no fragment ends. Bins of 5 Mb and mapping quality 30 follow the published method so the ratio is comparable with it.

**How it was tested.** W_FRAG_BAM (wire_checks_fragments.py): a paired-end BAM through the reader (junk reads skipped and counted exactly) and a small atlas v3 folder; the size profile matches known values; .pat-only, single-end and hg38 inputs return not available with their reason and no number. The atlas folder carries x250 and per-cell runs so the domain split is exercised with known values. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. The law's constants used in this check live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** stage_fragments.py: SHORT_BP, LONG_BP, DELFI_BIN_BP, MAPQ_MIN, TLEN_MAX, size_profile, atlas_fragment_maps. The split point is eq:L_STAR, computed from the law's measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun, including W_FRAG_BAM. The BAM must be on hg19, matching the atlas's numbering; a BAM on another assembly is read without the domain split, which then reports not available with the reason. Changing the class limits departs from the published method and should be recorded as such. After the checks pass, re-read the stored samples with run_sample.py so every bundle carries the changed reading. No planted check yet covers this reading until it is confirmed.

**What is new against the field.** The short-to-long fragment ratio in 5 Mb bins is DELFI (Cristiano et al. 2019), used here as published. This row adds only the split of the same ratio at the law's l* = 1/e into firm and loose domains of the cells present. The rest of the reading, its classes, bins and filters, is the published method and is credited as such.

**In power-system terms.** *none* (none). No grid counterpart: the short-to-long fragment ratio reflects how DNA was cut after release from the cell, a physical channel with no single equivalent in the grid's measurement set.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Fragment size profile (short/long)](HB_6_everything_iamcell_reports.md#res-fragment-channel-f1); [Fragment-size places](HB_6_everything_iamcell_reports.md#res-fragment-channel-f1-places).

**Credit.** Cristiano et al. 2019 (credited)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Library preparation must retain true fragment ends; size selection or end trimming distorts the ratio. Pre-analytical handling of plasma changes the fragment length distribution.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b23"></a>
### Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)

**Basis:** MEASURED

**Read against.** NONE: reason: basis MEASURED, not derivable from IAM's Law pieces.

**Question.** In a plasma cfDNA mixture, what share of the coverage dip at each cell type's unmethylated runs (open chromatin) comes from that cell type?

**Purpose.** Reads the cfDNA coverage dip at each cell type's unmethylated runs (open chromatin) as a nucleosome footprint and fits plasma coverage as a mixture of these footprints, giving cell-of-origin shares independent of methylation calls.

**Equation.** `footprint_X = mean coverage dip over X's unmethylated runs; shares by least squares`

**What it does.** This measures how deeply protected or dipped the cfDNA coverage is across each cell type's open-chromatin unmethylated runs, giving a nucleosome-footprint signature per cell type. Fitting plasma coverage as a mixture of these signatures (least squares) recovers the cell-of-origin shares before anything about methylation entropy or epipolymorphism is scored. It is the address-finding step: deconvolve first, then score each cell on the law, per the instrument's own ordering of identity before performance.

**IAM's Law used.** none: this is an atlas/address (Globe) step, not a law-sphere score — identity is established from coverage-dip geometry at unmethylated runs, not from M, EPS_LAW, or any LND/E_DOMAIN function; law scoring is applied afterward, per cell, once shares are fixed

**How it works.** For each atlas cell, its unique unmethylated runs (open in that cell alone; the atlas's per-cell runs) give run centers. footprint counts fragment midpoints within +/-73 bp of a center (half a 147 bp nucleosome core) against midpoints in flanks 1,000-3,000 bp away on both sides, per bp: footprint = 1 - center density / flank density, with an error from the two Poisson counts. Because each cell's runs are open in that cell only, the least-squares design is the identity, so each cell's share is its non-negative footprint over the sum of footprints. Needs an hg19 paired-end BAM. Output fragment_channel.F2 per cell: runs, center and flank fragments, footprint and error, share. Resolution: fragment midpoints at run centers, per cell.

**Why it is built this way.** Where a cell's chromatin is open, fewer nucleosomes protect the DNA and fewer fragments are centered there; the coverage dip is a second address for the same cells the Deconvolver names, independent of methylation. Taking the runs from the same atlas keeps the two instruments on the same cells. The flanks of 1-3 kb give each run its own local baseline, so coverage differences along the genome cancel.

**How it was tested.** W_FRAG_BAM (wire_checks_fragments.py): the footprint and its shares are checked against known values using a small atlas v3 dataset. A synthetic BAM places fragments around each cell's run centers with a known depletion, processed through the same BAM reader and atlas loader the chain uses; inputs without fragment ends return not available with their reason. Each check builds a synthetic input with a known answer and judges it against its own counting uncertainty at k = 2; it runs with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** stage_fragments.py: CENTRE_BP, FLANK_BP, footprint, atlas_fragment_maps (the per-cell runs). Rerun W_FRAG_BAM. The center window is half a nucleosome core and the flanks are the footprint method's; both are established geometry, not law values. Changing them changes every cell's footprint and therefore the comparison with the Deconvolver. The per-cell runs come from the atlas file percell_ref_v3, read through its manifest. After the checks pass, re-read the stored samples with run_sample.py so every bundle carries the changed reading.

**What is new against the field.** Coverage dips at open sites in cfDNA are established: window protection (Snyder et al. 2016) and Griffin (Doebley et al. 2022). This row applies that method at each atlas cell's unique unmethylated runs taken from the methylation atlas, so its shares can be set beside the Deconvolver's. The shares are read only as a second meter; the Deconvolver's methylation shares remain the identification.

**In power-system terms.** *independent second state estimate from a separate measurement system* (same job). A synchrophasor-only estimator runs beside the SCADA estimator, on different meters, and the two estimates are compared. The nucleosome footprint fits cell shares from plasma coverage alone, independent of any methylation call.

**Other inputs.** cfDNA sequencing coverage tracks (platform: sequencing, route: plasma/mixtures); open-chromatin / bare-run coordinates from the atlas (at:[Unmethylated regions and DNA methylation valleys (unmethylated runs)](HB_3_the_reference_the_atlas_and_every_file_t.md#row-at12)); least-squares fit of observed plasma dip against per-cell footprint references

**Why it is measured, not derived.** Coverage depth, fragment protection, and dip shape at open-chromatin loci are properties of the sequencing instrument, library preparation, and fragment-length distribution of the plasma sample itself — IAM's Law gives reference levels and hold/stray behavior for methylation state, not fragmentomic coverage geometry, so this footprint and its least-squares mixture fit must be measured from the assay, not generated from M or EPS_LAW.

**What it produces.** [Nucleosome footprint](HB_6_everything_iamcell_reports.md#res-fragment-channel-f2); [Footprint places](HB_6_everything_iamcell_reports.md#res-fragment-channel-f2-places).

**Credit.** Snyder et al. 2016; Doebley et al. 2022 (Griffin)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Coverage depth must be high enough to resolve the dip at each cell's runs. Library preparation and the fragment length distribution change the dip shape. A cell type missing from the atlas has no footprint.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b24"></a>
### Nucleosome positioning sharpness by domain (fuzziness)

**Basis:** DERIVED

**Read against.** DERIVED: Domain looseness x (binning) comes from IAM's Law; the sharpness itself is measured chromatin/instrument fact.

**Question.** How tightly are nucleosomes kept in phase within a domain of a given domain looseness x, as read from the spread of fragment end positions?

**Purpose.** Reads how tightly nucleosomes stay in phase within a domain of given looseness from the spread of fragment end positions, as an independent chromatin observable against which domain looseness can be checked.

**Equation.** `fuzz(x) = sd of end positions about the 10.4 bp phase, binned by domain looseness x`

**What it does.** This measures, in chromatin terms, how sharply nucleosomes are positioned across a domain: tightly phased fragment ends indicate a well-held domain, while a wider spread (fuzzier phasing) indicates a structurally loosened one. It serves as a companion structural measure alongside the methylation-based signals of domain looseness (methylation entropy, epipolymorphism, PMDs). No planted check yet compares domain looseness x against this independent chromatin-accessibility observable rather than methylation calls alone.

**IAM's Law used.** none: this is a raw sequencing readout (fragment end spread) binned empirically against x; the row only carries a candidate tie to eq:EPS_DOMAIN noted in law_link, and the decoder has no entries yet (stage_fragments.py: NO Decoder entries), so no law function is actually called from this row

**How it works.** From a paired-end BAM, sub-nucleosomal fragments (100-146 bp): each fragment's length taken modulo the 10.4 bp helical repeat gives a phase. sharpness reports the circular standard deviation of that phase in bp (smaller = sharper positioning), a block-jackknife error over 20 blocks, and the phase concentration. Overall, and with the atlas positions split at the law's l* = 1/e into firm (x <= l*) and loose (x > l*) domains, with loose - firm and its error. Output fragment_channel.F3. No law function is called beyond L_STAR. Resolution: fragment, summed overall and per domain class.

**Why it is built this way.** Well-positioned nucleosomes leave fragment ends at a fixed helical phase; fuzzier positioning blurs it. Splitting at l* asks whether looser domains carry fuzzier positioning, the candidate tie to the law's looseness term; the difference is reported with its error, not assumed. Only sub-nucleosomal fragments are used because their two ends lie on one nucleosome's surface, where the helical phase is defined. A block jackknife gives the error without assuming a distribution.

**How it was tested.** W_FRAG_BAM (wire_checks_fragments.py): the sharpness matches planted values; inputs without fragment ends return not available. The planted BAM carries fragment lengths at a known phase spread, read through the same BAM reader; single-end and .pat-only inputs return not available. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. Constants used in this computation live in stage_law_constants.py, derived from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** stage_fragments.py: HELICAL_REPEAT_BP, NUCLEOSOME_CORE_BP, JACK_BLOCKS, sharpness, _sharp, _circ_sd. Rerun W_FRAG_BAM. The 10.4 bp repeat and the 147 bp core are established geometry, not law values. The split point is L_STAR, computed in stage_law_constants.py from the law's measured inputs; any other binning by looseness would be added in sharpness with the same jackknife. After the checks pass, reread the stored samples with run_sample.py so every bundle carries the changed reading. No planted check yet covers this reading until it is confirmed.

**What is new against the field.** Nucleosome positioning and its fuzziness from fragments are established (NucleoATAC, Schep et al. 2015; Snyder et al. 2016). This row uses that reading and adds only the firm/loose split at l* = 1/e. The positioning reading itself, phase and its circular spread, is established and credited; the split by the law's domain looseness is the only addition, and its sign is reported, not assumed.

**In power-system terms.** *none* (none). No grid counterpart: how tightly nucleosomes stay in phase is a property of chromatin packing with no grid equivalent; it serves only as an independent check on domain looseness.

**Other inputs.** domain looseness x per domain (assigned upstream from the atlas/deconvolution step); fragment end-position coordinates from sequencing; the 10.4 bp nucleosome helical phase, a standard chromatin periodicity reference, not a law constant

**What it produces.** [Nucleosome positioning sharpness](HB_6_everything_iamcell_reports.md#res-fragment-channel-f3).

**Credit.** Schep AN et al. 2015, NucleoATAC (credited)

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** The reading depends on the platform's fragment-end resolution and on enough fragments per domain. Library preparation that alters fragment ends blurs the phasing.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b25"></a>
### Fragmentomics versus methylation discordance per cell

**Basis:** MEASURED

**Read against.** CALIBRATION: Compares two measured-by-role pipelines (fragmentomics vs Deconvolver), a cross-instrument check, not law-derived.

**Question.** In the same plasma cfDNA sample, do the cell-type shares read from nucleosome footprint patterns agree with the cell-type shares read from the Deconvolver's methylation-based unmixing?

**Purpose.** Compares the cell-type shares read from nucleosome footprints with those from methylation deconvolution on the same plasma sample, flagging a sample whose shares should not be trusted for per-cell scoring until the two instruments agree.

**Equation.** `Delta_X = footprint share - Deconvolver share`  
*Symbols:* Delta_X = discordance between the two estimates; footprint_share = cell-type fraction estimated from cfDNA nucleosome footprint/fragmentomics patterns; deconvolver_share = cell-type fraction estimated from methylation deconvolution of the same sample

**What it does.** This is a cross-check, not a methylation reading: it asks whether an independent, fragment-based estimate of cell-type contributions to plasma cfDNA matches the methylation-deconvolution estimate for that same sample. It borrows the practice of comparing two independent instruments measuring the same signal to expose a systematic bias in either one (cosmic microwave background practice, cross-checking independent experiments). A large Delta_X flags that the Deconvolver's shares for that sample should not be trusted for downstream per-cell-type scoring until the discrepancy is resolved.

**IAM's Law used.** none: this compares two independent cell-type-fraction estimates (fragmentomics footprint shares and methylation Deconvolver shares) on the same sample; it is an instrument cross-check, not a reading of hold/stray probabilities, reference levels, or any IAM's Law function, so no law piece applies.

**How it works.** For every cell read by both instruments on the same library: discordance takes the footprint share (renormalised over the cells both read) minus the Deconvolver's share (the main stage's cell_shares, renormalised the same way). Error: the footprint's counting error over the sum, combined with the Deconvolver's error taken as its interval half-width divided by 2k (k = 2). Output fragment_channel.F4 per cell: footprint_share, deconvolver_share, delta, delta_se. Needs the .pat route for the Deconvolver and a paired-end BAM of the same library for the footprint. Resolution: per cell, per sample.

**Why it is built this way.** Two independent meters on one target: methylation reads each cell's writing at its markers; the footprint reads nucleosome protection at its open runs. Agreement within the combined error supports both. A difference beyond it says one instrument is biased for that cell, or the cell is missing from one reference, which is not a bias of either. Both shares are renormalised over the cells both instruments read, so a cell one reference lacks does not distort the others.

**How it was tested.** W_FRAG_BAM (wire_checks_fragments.py): the discordance matches planted values. The plant gives the footprint and the Deconvolver known shares for the same cells, so the expected difference and its error are known. Inputs where either instrument is missing return not available with the reason, never a number. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** stage_fragments.py computes discordance and K_COUNT from the Deconvolver's interval as written by the main stage. Rerun W_FRAG_BAM. The Deconvolver's error is taken from its printed interval, so a change in how that interval is formed changes the discordance error. Running both requires the .pat file and the paired-end BAM of the same library; with only one, the reading reports not available with the reason. After the checks pass, re-read the stored samples with run_sample.py so every bundle carries the changed reading.

**What is new against the field.** Comparing fragmentation-based and methylation-based tissue of origin on the same plasma is published: FinaleMe compared tissue-of-origin profiles from fragment-predicted and measured methylation in paired WGS and WGBS from the same blood tube, and FRAGMA compared placental contributions with bisulfite-based estimates. This row adds a per-cell difference with its error, both instruments read on one atlas's cells. A difference beyond the error is reported as a discordance to re-check, never as a correction to either share.

**In power-system terms.** *cross-check of two independent state estimates* (same job). When the synchrophasor and SCADA estimates disagree on a state beyond their combined uncertainty, the state is not trusted until the cause is found. A cell share read from footprints and from methylation on the same plasma is compared, and a sample whose two shares disagree is flagged before per-cell scoring.

**Other inputs.** footprint_share (fragmentomics/nucleosome-footprint pipeline, stage_fragments.py, fragment channel); deconvolver_share (methylation deconvolution against the atlas, node at:[Unmethylated regions and DNA methylation valleys (unmethylated runs)](HB_3_the_reference_the_atlas_and_every_file_t.md#row-at12)); both computed on the same plasma mixture sample

**Why it is measured, not derived.** Delta_X is the disagreement between two separate measurement pipelines (a fragmentomics assay and a methylation-deconvolution pipeline) applied to one sample; it reflects the sample's fragment/methylation data and the behavior of two distinct instruments, not a quantity IAM's Law generates — the law gives per-CpG hold and stray reference physics, not cross-platform agreement between independent technologies.

**What it produces.** [Fragments versus methylation](HB_6_everything_iamcell_reports.md#res-fragment-channel-f4).

**Credit.** Cross-checking two independent measurement instruments on the same target is standard practice in cosmology (e.g. comparing independent CMB experiments) and is borrowed here as the 'two-meter check' between fragmentomics and methylation deconvolution.

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Both pipelines must run on the same sample. A cell type present in one reference and missing from the other produces discordance that is not a bias of either instrument.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b26"></a>
### Mixture check (second lineage above its limit)

**Basis:** DERIVED

**Read against.** DERIVED: second lineage judged on the law-level fit

**Question.** After deconvolution (or for a sorted sample), does a second lineage/tissue group's fraction exceed the mixture threshold, marking the sample as mixed rather than single-lineage?

**Purpose.** Flags a sample as mixed rather than single-lineage when a second lineage's share exceeds the mixture threshold, protecting per-cell scoring of sorted samples from a misidentified mixture.

**Equation.** `mixed if a second lineage group (blood by lineage, others by tissue family) holds more than 0.12 (the sorted maximum 0.112)`

**What it does.** Deconvolution assigns each sample's methylation signal across lineage or tissue-family groups; a genuinely pure sorted sample should leave only trace signal elsewhere. This check flags contamination or mixed-lineage composition when a second group's share crosses a threshold set just above the ceiling seen in clean sorted samples, protecting downstream per-cell-type methylation entropy and epipolymorphism scoring from being run on a misidentified mixture.

**IAM's Law used.** none: a chain QC rule on deconvolution output composition, not a reading of IAM's Law; it checks the deconvolver's own sorted-sample calibration, not M, EPS_LAW, or any law function

**How it works.** Pools the Deconvolver's shares (cells at or above 1 %) into groups: blood cells by lineage (for example T cells, B cells, monocytes and macrophages), other atlas cells by tissue family (endothelial, epithelial, neural, stromal); a cell in neither table is its own group. The sample is a mixture when the second-largest group holds more than 0.12. Output mixture_check: the rule, the groups largest first (up to six), mixed, and a refusal text for single-cell readings when mixed. Resolution: one sample.

**Why it is built this way.** A sorted-cell sample must be one cell type to be read as one; relatives are pooled first because the purity check's largest second shares were relatives. The limit is measured: the largest second share in 154 sorted atlas libraries was 0.112, rounded up to 0.12. Twenty of the 74 v3 cells belong to no lineage or family and stand alone.

**How it was tested.** What a check would plant: a sorted sample with a relative at a share above the limit (pooled, so not mixed), a second lineage above 0.12 (mixed), and one just below (not mixed). The limit itself was measured on the 154 sorted atlas libraries.

**How to change or replicate it.** stage_0_intake.py: LINEAGE, FAMILY, lineage_group, MIX_FLOOR, mixture_check (the same tables are read by stage_fragments._lineage_groups). Re-run on the sorted atlas libraries to re-measure the limit. Changing the groups changes which second shares are pooled, so the limit should be re-measured on the sorted libraries with the new groups before it is used. The molecule-level sibling pairs read the same tables, so they change too.

**What is new against the field.** The field checks the purity of sorted samples by deconvolving them (DNA methylation purity, Salas et al. 2022). This row turns that check into an automatic gate with a measured limit and pooling of relatives. A sample read as mixed is refused for single-cell readings and read on the mixture route instead, with the reason in the bundle. The pooling of relatives before the test is what keeps a sorted sample with a close relative from being refused.

**In power-system terms.** *backfeed detection on a radial section* (same job). A section designed to be fed from one source raises an alarm when a second source is found feeding it above a set limit. A sample is called mixed when a second lineage holds more than the mixture limit, protecting the scoring of sorted samples.

**Other inputs.** threshold 0.12 and the observed sorted-sample maximum 0.112 come from the decoder/run_sample.py calibration (24 entries), not from the law module

**What it produces.** [Mixture check](HB_6_everything_iamcell_reports.md#res-mixture-check); [Lineage groups](HB_6_everything_iamcell_reports.md#res-mixture-check-groups); [Mixture called](HB_6_everything_iamcell_reports.md#res-mixture-check-mixed); [Mixture refusal](HB_6_everything_iamcell_reports.md#res-mixture-check-refusal).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The threshold of 0.12 sits just above the largest second-lineage share seen in clean sorted samples (0.112), leaving little margin. The result depends on how lineages are grouped in the atlas.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b27"></a>
### Dominant cell type and its share

**Basis:** MEASURED

**Read against.** NONE: Plain measured fraction from deconvolution, no IAM's Law reference or calibration involved.

**Question.** In this sample's methylation mixture, which cell type contributes the largest share, and what is the uncertainty on that share?

**Purpose.** Reports which cell type contributes the largest share of a sample's methylation mixture and the uncertainty on that share, so that downstream readings are attributed to the right layout.

**Equation.** `top cell = argmax_g f_g, with its 5-95 % interval`  
*Symbols:* f_g = estimated fractional contribution of cell type g in the deconvolution; argmax_g = the cell-type index with the largest f_g; top cell = the identified dominant cell type; 5-95% interval = the uncertainty band on f_top returned by the deconvolution

**What it does.** This tells the reviewer which cell type's methylation signature dominates the cfDNA (or tissue) mixture and how confidently, before any per-cell methylation reading is scored. It is the address step of the Globe: establish who is contributing the signal so that downstream methylation entropy, epipolymorphism, or maintenance/de novo methylation readings are attributed to the right layout.

**IAM's Law used.** none: this is the atlas identity step of the deconvolver, not a law reading - the row itself notes 'not the law: identity'; per the rule to identify by address (atlas) and only then score performance on the law

**How it works.** Takes the main Deconvolver's shares (cell_shares) and reports the cell with the largest share at or above 1% (stage_0_intake.chain_cell), with its share and its interval share +/- 2u (written interval_95). The chain file stage_law_constants.py orders its cells the same way (deconv_tools.cells[0]) with the 5%, median and 95% sampler points and the lineage share beside it. When the operator names no cell, the chain's single-cell readings take this cell. Resolution: one sample.

**Why it is built this way.** The cell type that a single-cell reading scores must come from measured shares, never from the label. The lineage share is read beside it because close relatives can split a dominant signal between them. The 1% floor is the chain's presence gate shared with the label check, so the dominant cell and the label comparison agree on which cells were found. No planted check yet covers the sampler interval together with the lineage share, which would show when the top cell is not separable from a relative.

**How it was tested.** Through the shares: W_IDENT_SHARES and W_LAWREF_MAIN; on arrays, release check V1. No planted check yet covers chain_cell itself. A known-answer check would plant samples led by one cell, and by two relatives at near-equal shares, and require the top cell, its interval and the lineage share to match the plant. Until then, the top cell is checked only through the shares it is taken from, which the checks named above cover on planted mixtures.

**How to change or replicate it.** stage_0_intake.py: chain_cell, cells_found, CELL_FLOOR, used in run_sample.py. Rerun the checks above and the sorted atlas libraries. The interval comes from the main stage (DECONV_K = 2 in stage_seq_atlas.py); the interval used for testing is read from the sampler. Changing the floor changes the label check and the mixture check as well. After the checks pass, rerun run_sample.py so every bundle carries the updated reading.

**What is new against the field.** Every deconvolution method yields a largest fraction; nothing is new in that. The chain's difference is a rule: its single-cell readings take their cell only from this measured top share. The label is recorded beside it and never used to choose the cell. On a mixture, the top cell is reported but the single-cell readings are refused by the mixture check, so the top cell is never scored as if the sample were pure.

**In power-system terms.** *dominant infeed to a bus, with its uncertainty* (same job). Operators note which source supplies most of a bus and how sure that estimate is. The dominant cell type and its share with interval say which layout the sample's readings are mainly attributed to.

**Other inputs.** cell-type-specific reference methylation profiles (atlas), per-CpG beta values from bisulfite sequencing read counts, the deconvolution routine's output table (cell_shares)

**Why it is measured, not derived.** which cell types are actually mixed in a given plasma or tissue sample, and in what proportion, is a fact about that particular sample's cellular origins (and the reference atlas used to decompose it) - IAM's Law scores methylation performance once a cell's identity is known, it does not predict or supply cell-of-origin fractions

**In the chain.** [stage_deconv_tools.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_deconv_tools.py)

**What it produces.** [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares); [Each cell's share](HB_6_everything_iamcell_reports.md#res-cell-shares-cells); [Cells found, each read on its own reference](HB_6_everything_iamcell_reports.md#res-cells-found); [Cells found and their instruments](HB_6_everything_iamcell_reports.md#res-cells-found-cells).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Close siblings can split the dominant signal between them; read the lineage share as well. A dominant cell type missing from the atlas will be reported as its nearest neighbor.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b28"></a>
### Unmethylated runs where every cell type is methylated (loss side of score first)

**Basis:** DERIVED

**Read against.** DERIVED: Compared against law's eps_law-based expectation from EPS_LAW/CEILING_EPS module pieces.

**Question.** On fragments covering CpGs that the atlas says every cell type holds methylated, how often does a run of three or more consecutive unmethylated calls occur, per million fragments, and how does that observed rate compare with the law's expectation built from eps_law?

**Purpose.** Counts runs of three or more unmethylated calls on fragments at CpGs that every atlas cell type holds methylated, per million fragments, and sets the law's expectation from the steady-state maintenance error beside them, the held-side companion of score-first reading.

**Equation.** `per fragment at CpGs every atlas cell holds: runs of >= 3 consecutive unwritten calls; per million fragments, beside the law's expectation from eps_law (each call unwritten with probability T eps)`

**What it does.** This is the loss side of scoring: at CpGs the atlas calls methylated in every cell type, a run of unwritten calls on one fragment is a departure toward more writing, not toward identity loss, so it sits left of the reference point in the score-first ordering. Counting these runs per million fragments and placing the law's eps_law-based expectation beside them lets a reviewer see whether a fragment's stray unmethylated runs at constitutively-maintained methylated sites exceed what the writer's baseline selection error alone would produce, which is the first flag for epipolymorphism or entropy above the operating range at these loci.

**IAM's Law used.** Calls **The coin in thermal kicks** (`M`); **Work per maintenance restore** (`W`); **Restores per loss (maintenance odds)** (`G_OVER_F`); **Reference maintenance error per methylated CpG** (`EPS_LAW`); **Reference maintenance error at one CpG** (`EPS_DOMAIN`).

**How it works.** On the .pat route, at autosomal CpGs that every atlas cell classes held (allelic and imprinted sites are never classed held). pat_pass finds, on each molecule, stretches of at least 3 consecutive called all-held CpGs; observed = molecules with three consecutive unwritten calls inside such a stretch. Expected = the sum over those molecules of P(at least one run of 3 unwritten calls), computed exactly by a run-length recursion with each CpG's per-call loss q for each present cell (q = T x EPS_DOMAIN(x, L), x and L that cell's own), mixed by the Deconvolver's shares. Output fragment_channel.loss_runs: observed and expected per million, ratio and error, and state: within counting (k = 2, Poisson on the expectation) or exceedance above or below. Resolution: molecule, summed per sample.

**Why it is built this way.** At sites every cell holds, an unwritten run on one molecule should occur only as often as independent per-call losses allow, and the law gives that loss from M at each domain's looseness (EPS_DOMAIN, through the slow-write rule). Runs beyond it mark molecules whose held record was lost together. An exceedance is a re-check, not a call. The expectation is exact, computed molecule by molecule from the calls each molecule actually carries, so short fragments with few calls are handled without approximation.

**How it was tested.** No planted check yet covers unwritten runs at all-held CpGs at the law's per-call loss read 1; a planted case at 1.6 times the loss threshold is covered by W_FRAG_PAT (wire_checks_fragments.py). The planted case places molecules from three cell types at known proportions, with each cell type's own L and kappa, from a small reference atlas, so the per-call loss at every all-held CpG is known. The law's constants are computed from its measured inputs in stage_law_constants.py; changes are made there and the chain's checks are rerun. Each check builds a synthetic input with a known answer and judges it against its own counting uncertainty at k = 2; it runs independently as python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** Constants eq:EPS_DOMAIN, eq:EPS_LAB, eq:G_OVER_F (through E_HOLD) live in stage_law_constants.py, computed from the law's measured inputs. stage_fragments.py: pat_pass, _no_run_prob, tables_from_arrays (the per-call loss table). Rerun W_FRAG_PAT. The run length of 3 is the reading's definition; a different length would change both the count and its exact expectation. The all-held set comes from the atlas classes; allelic and sex-chromosome sites are set aside before the reading. Law values are never typed into a stage: changes to a law constant are made in stage_law_constants.py and the chain's checks are rerun.

**What is new against the field.** Read-level summaries such as methylation haplotype load and the proportion of discordant reads (Landau et al. 2014) describe coordinated states on reads, without an expected value from first principles. This row compares runs of unwritten calls at all-held CpGs with an exact expectation from the law at each present cell's own layout. An excess is reported as an exceedance to re-check, beside its expectation, never as a call.

**In power-system terms.** *consecutive outages on always-in-service elements against the independent-outage expectation* (same job). On elements that should always be in service, runs of consecutive outages are counted and compared with what each element's own outage rate predicts. On fragments at CpGs every cell holds methylated, runs of three or more unwritten calls are counted per million fragments beside the number the law's steady-state maintenance error predicts.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share)

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.4 (The price of one restore: two coins); 1e.5 (The slow-write rule: how much a paid restore holds); 1e.6 (The reference point: the maintained hold, from M alone); 1e.8 (The domain law: why each cell type sits where it does). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Loss runs on molecules](HB_6_everything_iamcell_reports.md#res-fragment-channel-loss-runs).

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Allelic (imprinted) and sex-chromosome sites can carry unmethylated alleles at sites the atlas calls held; exclude them. Short cfDNA fragments carry few calls at maintained methylated sites, so runs of three are rare and depth-limited. A count beyond the expectation is an exceedance to re-check, not a call.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b29"></a>
### Each cell against the person's own other cells (organ-specific departure)

**Basis:** DERIVED

**Read against.** DERIVED: the person's own other cells, with the person's sixth canceled (DERIVED)

**Question.** Does this cell depart from the person's own other cells in the same sample, by more than its own part of the person-to-person width?

**Purpose.** Does this cell depart from the person's own other cells in the same sample, by more than its own part of the person-to-person width?

**Equation.** `d_X = ln A_X - mean_{Y != X} ln A_Y; |d_X| > WITHIN_PERSON_HALFWIDTH(se, W, K)`

**What it does.** The person carries one sixth of the person-to-person variance across all their cell types (PERSON_SHARE = 1/6, derived from the dyad). Against the person's own other cells that sixth cancels, so an organ's departure is read against only what is the cell's own; a single reading against 1 still uses the full width, because across people the whole W applies.

**How it works.** For each present cell with a per-cell score, stage_within_person.within_sample takes the reading in ln (held: ln A_cell; unmethylated side: ln B_cell) and its relative error. Each cell is compared with the mean of the person's other K cells in the same sample: d = ln x - mean. Half-width WITHIN_PERSON_HALFWIDTH(se, W, K) = 2 sqrt(se^2 + (5/6) W^2 (1 + 1/K)), with se the cell's error combined with the others' mean error and W the person width (0.04 held, 0.08028 unmethylated side). State: departs above, departs below, or with the person's own cells; the half-width without the person share is printed beside it. Needs at least two scored cells per side. Resolution: per cell, within one sample.

**Why it is built this way.** The law's person share 1/6 (derived: half a settled record times the pump's third) is the part of the person-to-person variance a person carries across all their cells. It cancels when a person is compared with themself, so an organ's cell is read against the same person's other cells with a narrower and correct range, without a cohort. A departure above is more writing than the person's own cells.

**How it was tested.** W_PERSON (wire_checks.py): 4,000 synthetic persons, an offset with variance W^2/6 shared by 4 cells; false "departs" calls between 0.02 and 0.08; a cell planted at twice its half-width called in at least 0.90; under a whole-sample shift the per-cell rate stays within the false-call bar; the half-width with the 1/6 is narrower than without it. Metering error is 0.011 on the methylated side with W = SD_PERSON_LN_HELD; the bars were fixed before the run. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Constants eq:PERSON_SHARE and eq:WITHIN_PERSON_HALFWIDTH, inputs SD_PERSON_LN_HELD and SD_PERSON_LND_BARE, are computed in stage_law_constants.py. Changes are made there and the chain's checks are rerun. Applies to stage_within_person.within_sample. Rerun W_PERSON. The same function with K = 1 compares a later sample of one person with an earlier one (stage_within_person.change). PERSON_SHARE is derived; SD_PERSON_LN_HELD and SD_PERSON_LND_BARE are measured once by role on purity-cleaned atlas libraries, one number for every cell type. Law values are never typed into a stage: a law module must match stage_law_constants.py, so a change to a law value is made there and the module is recomputed.

**What is new against the field.** This field tracks cfDNA cell shares within a person over time (fold change from baseline; within-person stability of contributions). No planted check yet covers reading one cell's methylation score against that same person's other cells within one sample using a derived person-shared variance. A departure is reported as a state to re-check, never a diagnosis.

**In power-system terms.** *differential comparison of one feeder against the others on the same bus* (same job). A feeder whose reading departs from the other feeders served by the same bus points to that feeder, not to the supply. Each cell's reading is compared with the mean of the same person's other cells in the same sample, against its own part of the person-to-person width, so one organ's departure stands out.

**Other inputs.** per-cell scores ([Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](#row-b16), D-side B_cell) and their errors; W

**Derivation.** long form 1e.16

**What it produces.** [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell).

**Credit.** IAM (this work)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b30"></a>
### Shared offset of all cells of one sample (sample-level check)

**Basis:** DERIVED

**Read against.** DERIVED: the reference point 1, with the person's sixth as the shared part (DERIVED)

**Question.** Have all of this sample's cells moved together by more than the person's own sixth allows (a laboratory, handling or whole-person effect rather than one organ)?

**Purpose.** Have all of this sample's cells moved together by more than the person's own sixth allows (a laboratory, handling or whole-person effect rather than one organ)?

**Equation.** `mean_X ln A_X against 1, |mean| > SHARED_OFFSET_HALFWIDTH(se, W, K)`

**What it does.** Each person carries one sixth of the person-to-person variance across all their cell types (PERSON_SHARE = 1/6, derived from the measured inputs in stage_law_constants.py). Against a person's own other cells that sixth cancels, so an organ's departure is read against only what is the cell's own; a single reading against 1 still uses the full width, because across people the whole W applies.

**How it works.** stage_within_person.within_sample takes the mean of the K scored cells' ln readings and compares it with 0 (the reference point 1). Half-width SHARED_OFFSET_HALFWIDTH(se, W, K) = 2 sqrt(se^2 + (1/6) W^2 + (5/6) W^2 / K), with se the mean's error and W the person width (0.04 held, 0.08028 unmethylated side). State: 'shared offset beyond the person's sixth' (the whole sample moved: laboratory, handling, or a whole-person state) or within what the person's sixth allows. Held and unmethylated sides are read separately. Resolution: one sample.

**Why it is built this way.** If all of a sample's cells move together, the cause is shared by the sample, not one organ. The person's sixth sets how far one person's cells may sit together off the reference point; beyond it the shift is more than a person's normal offset. This keeps a laboratory shift from being read as an organ, and the within-person comparison keeps a shift from hiding one.

**How it was tested.** W_PERSON (wire_checks.py): false shared-offset calls between 0.02 and 0.08 with nothing planted; all four cells shifted together by twice the shared half-width called in at least 0.90. The same synthetic persons as the within-person check are used (4,000 persons, 4 cells, metering error 0.011), so both checks share one synthetic plant. Each check builds a synthetic input with a known answer and judges it by its own counting uncertainty at k = 2; it runs alone with python3 wire_checks.py NAME, and the file exits 0 only when every check passes.

**How to change or replicate it.** Uses eq:SHARED_OFFSET_HALFWIDTH and eq:PERSON_SHARE, with inputs SD_PERSON_LN_HELD and SD_PERSON_LND_BARE, in stage_within_person.within_sample. PERSON_SHARE is derived; the two widths are measured once by role. The shared-offset state is read together with the within-person states: a whole-sample shift leaves the per-cell states inside their bar, which W_PERSON checks. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks, including W_PERSON, are rerun.

**What is new against the field.** Batch and handling effects are usually removed in the field by normalization against control or reference samples. This row reads a sample-wide shift against the law's reference point in one sample, with a derived person share, and separates it from an organ's own departure. Read together with each cell against the person's own cells, it tells a laboratory or whole-person shift apart from one organ's departure without a control sample.

**In power-system terms.** *zero-sequence (common-mode) component* (same equation). The zero-sequence current is the mean of the phase currents, the part all phases carry together. The mean of all of a sample's cell readings is the same common part; when it moves beyond the person's own sixth of the width, the cause is shared by every cell (laboratory, handling or the whole person) rather than one organ.

**Other inputs.** per-cell scores ([Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](#row-b16), D-side B_cell) and their errors; W

**Derivation.** long form 1e.16

**What it produces.** [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell).

**Credit.** IAM (this work)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b31"></a>
### Identification preparation (masks, calibration line and read-half noise before the call)

**Basis:** IAM's Law plus measured layout

**Read against.** IAM's Law plus measured layout: 

**Question.** Before any cell is named, which markers can be trusted, what is the sample's own gain and offset on the law's scale, and how noisy is each marker?

**Purpose.** Before any cell is named, which markers can be trusted, what is the sample's own gain and offset on the law's scale, and how noisy is each marker?

**Equation.** `y_call = (y - a)/b; n_eff = n b^2; markers on set-aside bits removed; phi from the read halves`

**What it does.** Planck masks the Galactic plane, calibrates on the orbital dipole and builds its noise model from data splits before separating components. The chain does the same in that order: markers on the sex chromosomes, chrM and allelic sites leave the call; the calibration line is read on CpGs every cell holds alike (all-held) and every cell keeps bare (all-bare), whose levels the law fixes; the sample's two read halves give each marker's noise. A fully unmethylated admixture (the plasma background) lowers every level the way a gain below 1 does, so the line removes it with the false-mark offset.

**IAM's Law used.** the calibration line is read against the law's levels at the axis CpGs (LND_LEVEL, EPS_LAW through STRAY_DOMAIN)

**How it works.** Planck masks the Galactic plane, calibrates on the orbital dipole and builds its noise model from data splits before separating components. The chain does the same in that order: markers on the sex chromosomes, chrM and allelic sites leave the call; the calibration line is read on CpGs every cell holds alike (all-held) and every cell keeps bare (all-bare), whose levels the law fixes; the sample's two read halves give each marker's noise. A fully unmethylated admixture (the plasma background) lowers every level the way a gain below 1 does, so the line removes it with the false-mark offset.

**How it was tested.** W_ID_ORDER (wire_checks.py): planted gain 0.8955 and offset 0.0063 read back 0.8950 and 0.0065; read-half null test passes

**In cosmology.** *the Galactic mask, orbital-dipole calibration and half-ring noise (Planck's data processing)*.

**Why cosmologists invented it.** Planck processed each detector's data before any sky component was separated: the bright Galactic plane masked, the gain set on the orbital dipole whose size is known from the spacecraft's velocity, and the noise measured from data splits. Every later step needed calibrated data with known noise.

**How IAMCell adapts it.** Masks (sex chromosomes, chrM, allelic sites), the platform calibration line on CpGs whose levels the law fixes, and the sample's read halves, all before any cell is named.

**In power-system terms.** *metering preparation before state estimation* (analogy). Before the state estimator runs, bad telemetry is screened out, each meter's calibration offset and gain are applied, and each measurement is weighted by its meter's accuracy.

**What it produces.** [Identification preparation (Planck's order, stages 1-3)](HB_6_everything_iamcell_reports.md#res-identification-prep).

**Credit.** Planck 2018 results II-IV (masking, orbital-dipole calibration, half-mission noise)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b32"></a>
### Candidate confirmation by its own evidence (reliability by injection, second method)

**Basis:** statistics on the law's reference

**Read against.** statistics on the law's reference: 

**Question.** Is each cell the Deconvolver calls really present, or is it absorbing signal nothing else explains?

**Purpose.** Is each cell the Deconvolver calls really present, or is it absorbing signal nothing else explains?

**Equation.** `z_k = stacked contrast of the sample against the fit without k; kept when z_k >= 2; reliability = share of 20 injections recovered`

**What it does.** A called cell is kept only if its own stacked marker contrast against what the other cells predict reaches z >= 2; a cell rejected here gives its share back and the fit is refit once. Each kept cell is injected into the sample at its share 20 times and the share recovered is its reliability, as Planck measures catalog reliability by injecting sources. An unconstrained inverse-variance solution (GLS, the ILC family) is run beside the constrained call, as NILC beside Commander, and its agreement is recorded.

**IAM's Law used.** the reference levels are the law's levels at each cell's address

**How it works.** A called cell is kept only if its own stacked marker contrast against what the other cells predict reaches z >= 2; a cell rejected here gives its share back and the fit is refit once. Each kept cell is injected into the sample at its share 20 times and the share recovered is its reliability, as Planck measures catalog reliability by injecting sources. An unconstrained inverse-variance solution (GLS, the ILC family) is run beside the constrained call, as NILC beside Commander, and its agreement is recorded.

**How it was tested.** W_ID_ORDER: true cells z 51, 17, 9, none rejected; reliability 1.0 each; second method agrees on all three

**In cosmology.** *matched filtering and Monte Carlo quality assessment (Planck's compact-source catalogs)*.

**Why cosmologists invented it.** Compact sources were found with a matched filter tuned to the beam, and the source list's completeness and reliability were measured by injecting artificial sources into the real maps. Cosmologists inject sources because the detection pipeline's real behavior on real noise can only be known by testing it there.

**How IAMCell adapts it.** Each called cell's own stacked contrast against what the other cells predict (z >= 2), its reliability by injection at the sample's own read depth, and the second method beside the call.

**In power-system terms.** *confirming a suspected outage by independent telemetry* (method). A breaker the estimator thinks opened is confirmed by other evidence (its own status point, the flows on neighboring lines, a second estimator) before an outage is declared.

**What it produces.** [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares); [Banana interval of each small share](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana); [Cells rejected by their own evidence](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-rejected); [Reliability by injection](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-reliability-by-injection); [Second method](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-second-method); [Each called cell's own stacked evidence (z)](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z).

**Credit.** Planck compact-source catalogs (PCCS2: injection reliability); Planck 2018 IV (several separation methods)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b33"></a>
### Marker confidence map (where the named cells cannot explain the sample)

**Basis:** statistics

**Read against.** statistics: 

**Question.** At which markers does the fit of the named cells fail, where an unnamed cell would show?

**Purpose.** At which markers does the fit of the named cells fail, where an unnamed cell would show?

**Equation.** `flag marker i when |y_i - fit_i| / sd_i > 3.89 (Bonferroni-style at the marker count)`

**What it does.** After the call, each marker's residual is read against its own noise; markers past the threshold are flagged and listed. On a clean sample almost none are; with an unnamed cell present they cluster on that cell's markers, which is where the unknown column picks it up. Planck drops pixels where its component model's chi-square breaks down; the chain keeps them, because in plasma they may be the tumor.

**IAM's Law used.** residuals against the law-level fit

**How it works.** After the call, each marker's residual is read against its own noise; markers past the threshold are flagged and listed. On a clean sample almost none are; with an unnamed cell present they cluster on that cell's markers, which is where the unknown column picks it up. Planck drops pixels where its component model's chi-square breaks down; the chain keeps them, because in plasma they may be the tumor.

**How it was tested.** W_ID_ORDER: 0 % flagged clean, 0.8 % with a 25 % unnamed cell

**In cosmology.** *Commander's chi-square confidence mask*.

**Why cosmologists invented it.** Where the sky model cannot explain the data (chi-square too large), Commander's maps are masked, because a component solution is only trustworthy where the model fits.

**How IAMCell adapts it.** Markers whose level the named cells, the unknown cell and the noise model cannot explain (|z| > 3.89) are flagged; in plasma they are where an unnamed writer shows, and the where table names them with their genes.

**In power-system terms.** *the state estimator's residual map* (method). Buses where the solved state cannot explain the measured flows are flagged as bad data or an unmodeled element, which points the operator to where to look.

**What it produces.** [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares).

**Credit.** Planck 2018 IV (confidence mask from the component fit's chi-square)

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b34"></a>
### Candidate witnesses (independent evidence for each called cell before its scores are reported)

**Basis:** statistics

**Read against.** statistics: 

**Question.** Do the chain's other readings agree that each called cell is present?

**Purpose.** Do the chain's other readings agree that each called cell is present?

**Equation.** `against = number of witnesses below their 2-SE line; confirmed when against < 2`

**What it does.** Each called cell is checked against every independent reading the chain already made: its birthmarks stacked with brilliance weights, the ILC matched filter, the tools' stack, its own unique runs (held and bare), its own valleys, molecules read by origin, each molecule's assignment over the present cells, the sibling markers that separate it from a cell of its own lineage, the second method and the law fingerprint naming its type. Not confirmed across the evidence families (the call holds, but no independent witness of another kind backs the cell, or more independent witnesses speak against it than for it): the cell's scores are withheld with that reason.

**IAM's Law used.** witnesses read against the law's levels where they are law readings (unique runs, valleys, fingerprint)

**How it works.** Each called cell is checked against every independent reading the chain already made: its birthmarks stacked with brilliance weights, the ILC matched filter, the tools' stack, its own unique runs (held and bare), its own valleys, molecules read by origin, each molecule's assignment over the present cells, the sibling markers that separate it from a cell of its own lineage, the second method and the law fingerprint naming its type. Not confirmed across the evidence families (the call holds, but no independent witness of another kind backs the cell, or more independent witnesses speak against it than for it): the cell's scores are withheld with that reason.

**How it was tested.** W_ID_WITNESSES: a planted false call with four witnesses against is withheld; a true cell with one witness against stays confirmed

**In cosmology.** *independent confirmation of catalog entries*.

**Why cosmologists invented it.** Catalog entries were validated against independent evidence so that false detections could be removed and each entry carried a reliability.

**How IAMCell adapts it.** Each candidate's witnesses grouped by evidence family (B38).

**In power-system terms.** *independent confirmation before an event is logged* (method). An event is logged only when independent sources agree: SCADA status, protective relay targets and the flows the event should cause.

**What it produces.** [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Laboratory split witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split); [Cells not confirmed](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed); [Reliability by injection](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection); [Restore-balance witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance); [Sphere with-and-without witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere); [Valley witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys); [Each cell scored on IAM's Law](HB_6_everything_iamcell_reports.md#res-each-cell).

**Credit.** Planck catalog validation by independent detections

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b35"></a>
### Marker halves: the call on two disjoint halves of the identifying CpGs

**Basis:** STATISTICS (on the law's levels)

**Read against.** the call on the full set of markers: the halves test the full call's consistency; they do not replace it

**Question.** Does each called cell show in both halves of the identifying CpGs, with shares that agree, so its presence does not rest on chance in one set of markers?

**Purpose.** Evidence family 2 (different CpGs): shows that a called cell's presence is carried by both halves of its markers, not by chance in a few.

**Equation.** `halves by alternating genome blocks of 10,000 CpG numbers; f_a, f_b = the signed-off fit on each half alone, se_a, se_b their inverse-variance errors; supports when f_a >= se_a and f_b >= se_b and |f_a - f_b| <= 2 sqrt(se_a^2 + se_b^2)`  
*Symbols:* f_a, f_b: the cell's share in each half; se_a, se_b: their standard errors at the fitted mixture (the cells' person spread, the laboratory term, counting)

**What it does.** The identifying CpGs are split into two halves that never share a genome block, so the halves do not share noise along the genome. Each half is fitted alone. Detection stays with the full call; the halves test consistency: a real cell shows in both halves with matching shares, while a cell that rests on a few noisy markers shows in one half only.

**IAM's Law used.** Reads the law's levels at each cell's address (the Deconvolver's reference); no law piece is computed here.

**How it works.** Marker numbers are grouped into blocks of 10,000 consecutive CpG numbers (about 1 Mb); even blocks form half A, odd blocks half B. The signed-off weighted non-negative fit runs on each half alone; each share's error comes from the inverse-variance matrix at the fitted mixture.

**Why it is built this way.** Alternating blocks keep neighboring CpGs, which share person-to-person departures along the genome, in the same half, so the halves are close to independent. Requiring detection in each half at the full threshold would discard real faint cells, because each half carries only half the information.

**How it was tested.** W_ID_ORDER leg (h): on the planted sky the three planted cells (0.667, 0.222, 0.111) show in both halves and the halves agree.

**How to change or replicate it.** HALF_BLOCK in stage_seq_atlas.py sets the block size; the rule is in deconvolve_called (halves) and stage_witnesses (marker_halves).

**What is new against the field.** Published cfDNA deconvolution reports one fit on one marker set; a split-marker consistency test as a required witness of presence is new to the field.

**In cosmology.** *half-mission and half-ring maps (Planck), and jackknife null tests*.

**Why cosmologists invented it.** Planck split its data in time (half-missions, half-rings) so each half carries independent noise. The halves' difference is pure noise if the sky signal is real and stable; any residual reveals a systematic or a chance fluctuation. Cosmologists invented these splits because a single map cannot tell signal from noise that happens to look like signal.

**How IAMCell adapts it.** The split is in the genome, not in time: alternating 1 Mb blocks of the identifying CpGs. The signal tested is one cell's share, not a sky map, and the test is the halves' agreement plus the cell showing in each.

**In power-system terms.** *redundant measurement sets* (analogy). A state estimate is trusted when two independent sets of meters give the same state.

**Other inputs.** the sample's calibrated levels and effective calls at the identifying CpGs (identification stages 1 to 3); the Deconvolver's reference levels and spreads

**Derivation.** No new law; a data split of the identifying CpGs.

**What it produces.** [Cell-type composition (the Deconvolver's shares)](HB_6_everything_iamcell_reports.md#res-cell-shares); [Marker halves](HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-halves).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Each half has about 1.4 times the error of the whole, so a faint cell can fail to show in one half by chance; that is why the rule asks for at least 1 SE in each half and leaves detection to the full call.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b36"></a>
### The Information Sphere's with-and-without test for each candidate cell

**Basis:** IAM'S DERIVED LAW (expected levels) with statistics (jackknife error)

**Read against.** IAM's Law expected state with and without the cell: the law fixes the expected level of every cell at every pixel, so with and without are both computed from physics

**Question.** Does the whole genome, outside the call's own markers, sit closer to the law's expected state with this cell present than without it?

**Purpose.** Evidence family 3 (different physics and geometry): a genome-wide test of presence on a different metric, from data the call never read.

**Equation.** `on pixels with >= 10 calls holding none of the call's markers: T(w) = sum 4 n theta^2(b, E w), theta the Fisher-Rao (Bhattacharyya) angle; delta_k = T(w without k, renormalized) - T(w); z = delta_k / SE_jackknife over 40 genome blocks; supports when z >= 2`  
*Symbols:* b: the sample's level at a pixel; n: its calls; E: each cell's expected level at that pixel from the law (expect_v3, e_cell); w: the cells' shares; theta: the angle on the Information Sphere

**What it does.** The Law Sphere places the sample and the law's expected state on the same sphere. If a cell is really in the sample, removing it from the expected state moves the expected point away from the sample at pixels across the whole genome; if it is not, removing it changes nothing or brings the point closer. The test reads the rise of the angle, in chi-square form, outside the markers the call used, and judges it against its own spread across genome blocks.

**IAM's Law used.** The law's expected level at every pixel, cell by cell (expect_v3 per-cell columns), and the Sphere's angle.

**How it works.** expect_v3 keeps each cell's call-weighted expected level per pixel. For each cell the shares without it are renormalized and the angle sum recomputed. The pixels are ordered by genome and cut into 40 contiguous blocks; the delete-one jackknife over blocks gives the error, so person-to-person departures and overdispersion are in it.

**Why it is built this way.** Pixels holding the call's markers are excluded, so the test reads data the call did not use. The jackknife over genome blocks makes the error honest without a noise model; renormalizing rather than refitting keeps the test a clean with-and-without comparison.

**How it was tested.** W_ID_FAMILIES leg (a): on 30,000 planted pixels, removing each of three present cells raises the angle (z 125, 111, 36) and removing a false cell does not (z -13).

**How to change or replicate it.** SPHERE_BLOCKS and SPHERE_MIN_CALLS in stage_id_families.py; ECELL_MAX in stage_law_sphere.py.

**What is new against the field.** No published deconvolution checks a called cell against the whole genome outside its markers on an information-geometric metric.

**In cosmology.** *the change in chi-square when a component is removed from the sky model (Planck's tests of whether each foreground component is required)*.

**Why cosmologists invented it.** Component separation can always add components; Planck asked whether each one was required by comparing the fit's chi-square with and without it, and kept a component only when the data demanded it. Cosmologists use this likelihood comparison because a better fit from an extra parameter is not by itself evidence of a real component.

**How IAMCell adapts it.** The fit statistic is the Law Sphere's angle (Fisher-Rao) to the law's expected state, read outside the call's markers, with its error from a jackknife over genome blocks instead of a simulation set.

**In power-system terms.** *removing a unit from the state estimate* (analogy). Take a generator out of the model and see whether the measured voltages everywhere fit worse; a real unit's absence shows across the network.

**Other inputs.** the sample's pixel counts (Law Sphere units); the law's expected point with each cell's own column (expect_v3, at most 40 cells); the call's marker list (excluded)

**Derivation.** The angle is the Law Sphere's Fisher-Rao angle (long form, the Information Sphere); for small departures 4 n theta^2 equals the chi-square of the level.

**What it produces.** [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Laboratory split witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split); [Cells not confirmed](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed); [Reliability by injection](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection); [Restore-balance witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance); [Sphere with-and-without witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere); [Valley witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A false cell that absorbs a real unnamed cell's genome-wide signal can raise the angle when removed; the family rule requires an independent second witness for that reason. Needs per-cell columns, so at most 40 cells in the expected point.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b37"></a>
### The restore balance on a candidate cell's own molecules

**Basis:** IAM'S DERIVED LAW

**Read against.** IAM's Law balance for the cell: the maintained balance is derived from M and the cell's looseness

**Question.** At the cell's own unique held runs, do the molecules read as this cell keep the law's maintained balance of restores to losses, and are they there?

**Purpose.** Evidence family 3 (different physics): reads how the record is kept, not where its marks sit.

**Equation.** `balance = BALANCE_OF_EPS(loss_cell) = (1 + loss/(1 - loss))/3 against BALANCE_OF_EPS(loss_law); supports when |ln(loss_cell/loss_law)| <= OPERATING_HALFWIDTH(se/loss_cell, SD_PERSON_LN_HELD) and the molecules' share pi >= 2 SE`  
*Symbols:* loss_cell: the held loss rate of the molecules read as the cell (each_cell.held); loss_law: the law's at the cell's looseness; pi: those molecules' share at the runs

**What it does.** A cell that is present maintains its record at its own held runs: its molecules there run at about 21 restores per loss, the law's balance for that cell. A cell that is absent has no maintained record there; the runs carry the other cells' unmethylated state. The witness asks whether the molecules are there and whether they run on the law.

**IAM's Law used.** BALANCE_OF_EPS (the held-versus-lost balance); the law's steady-state maintenance error at the cell's looseness; OPERATING_HALFWIDTH.

**How it works.** Takes the per-cell held reading (the molecules at the cell's unique held runs read by origin, with an unnamed-cell component): their loss rate and its error, and their share. Converts both the read and the law's loss to the balance; checks the read is within the operating range of the law's and the share is above zero.

**Why it is built this way.** Presence and maintenance are separate questions: the share says the molecules are there, the balance says they behave like a maintained record of that cell.

**How it was tested.** W_ID_FAMILIES leg (b): molecules on the law with share 0.2 support; at three times the law's loss, or with no share, they do not.

**How to change or replicate it.** stage_id_families.balance_witness; the law pieces in stage_law_constants.py.

**What is new against the field.** No published method confirms a cell's presence by the dynamics of its own record.

**In cosmology.** *a source confirmed by its physical signature rather than its position (e.g. a galaxy cluster confirmed by the thermal Sunyaev-Zel'dovich effect's own spectral shape)*.

**Why cosmologists invented it.** A peak in a map can be anything; cosmologists confirm what it is by a signature its physics alone produces. The thermal SZ effect lowers the CMB below about 217 GHz and raises it above, a shape no other source has, so Planck's cluster catalog used that shape to tell clusters from noise and other sources.

**How IAMCell adapts it.** The signature is dynamic, not spectral: the record's restore-to-loss balance, which the law fixes for each cell, read on the molecules at the cell's own runs.

**In power-system terms.** *a unit's governor response* (analogy). A generator that is really online answers frequency deviations with its governor; a unit only on paper does not.

**Other inputs.** each called cell's held reading at its unique runs (stage_percell_law: loss_cell, loss_law, se, pi, molecules)

**Derivation.** The balance is the law's identity Q = (1 + lost/held)/3 (long form, the restore balance); at the law's steady-state maintenance error it equals Q_CELL.

**What it produces.** [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Laboratory split witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split); [Cells not confirmed](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed); [Reliability by injection](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection); [Restore-balance witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance); [Sphere with-and-without witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere); [Valley witness](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** The balance is a one-to-one function of the loss rate, so it reads the same molecules as the cell's held score: it is a presence witness, not a second score. Needs at least 30 molecules at the cell's unique held runs. True dyads (both strands of one CpG) need hairpin or duplex bisulfite data; single-strand reads give the balance through the loss rate only.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b38"></a>
### Evidence families: the confirmation rule for each candidate cell

**Basis:** STATISTICS (decision rule)

**Read against.** none (a decision rule): 

**Question.** Is the cell's presence backed by evidence independent of the call, rather than by several methods reading the same markers?

**Purpose.** Turns many readings into one honest decision, counting agreement across independent families rather than within one.

**Equation.** `confirmed when family 1 holds (called, and the bounded posterior detects it) and at least one witness of family 2 or 3 supports it, with witnesses against in families 2 and 3 not outnumbering those for`  
*Symbols:* family 1: second method, matched filter, tools' stack (same markers, different method); family 2: marker halves, birthmarks stacked, own unique runs, own valleys, sibling markers (different CpGs); family 3: law fingerprint, restore balance, Sphere with-and-without, molecules by origin, molecules assigned (different physics)

**What it does.** Tools that read the same markers through the same model agree with each other even on false cells, so their agreement shows only that the answer does not hinge on one method. Independent evidence comes from other CpGs and from other physics. A cell is confirmed only when that independent evidence backs it; otherwise its scores are withheld with the reason.

**IAM's Law used.** None directly; the families' witnesses use the law's levels, balance and expected state.

**How it works.** Each witness is assigned to its family; family 1 is the call and the bounded posterior; the rule counts witnesses for and against in families 2 and 3.

**Why it is built this way.** Requiring independent backing stops a false cell called by one marker set from being confirmed by other methods on the same markers, the failure seen on the full-mix known answer (four false candidates agreed across five same-marker tools).

**How it was tested.** W_ID_FAMILIES leg (c): family 1 alone does not confirm; family 1 with one independent witness confirms; two independent witnesses against one does not; without family 1 nothing confirms.

**How to change or replicate it.** stage_id_families.FAMILY (which family each witness belongs to) and verdict (the rule).

**What is new against the field.** Published deconvolution reports shares without a presence decision across independent evidence.

**In cosmology.** *catalog validation and reliability classes (Planck's compact-source and cluster catalogs)*.

**Why cosmologists invented it.** A detection algorithm alone produces false sources. Planck validated its catalogs against independent evidence (other frequencies, external X-ray and optical data, internal consistency between methods) and gave each entry a reliability class, so users knew which detections were confirmed. Cosmologists built this because a catalog's value depends on knowing which entries to trust.

**How IAMCell adapts it.** The independent evidence is grouped by what it shares with the call: other CpGs (family 2) and other physics (family 3); a cell is confirmed when family 1 holds and family 2 or 3 backs it.

**In power-system terms.** *corroboration before a protection trip* (analogy). Protection trips on two independent relays, not on one relay seen through two displays.

**Other inputs.** every witness for the cell (candidate_witnesses), the bounded posterior's reading (confirmation.banana)

**Derivation.** No new law.

**What it produces.** [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Each cell confirmed](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells-confirmed).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Where a family has no witness on the input (no molecules on arrays, no BAM for fragments) it cannot back a cell; the table shows which families were available.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b44"></a>
### Is each called cell needed? Its share at its own unmethylated runs

**Basis:** None

**Question.** Does a called cell actually carry its share where only it can leave a trace, or is it standing in for a tissue the atlas does not hold, or for a relative?

**Equation.** `z = (pi_own - s) / sqrt(se_s^2 + se_pi^2), se_pi = sqrt(phi pi_own (1 - pi_own) / n); needed when z >= -2; the stand-in state reads the sample's own null: pi_own ~ N(null_m, sqrt(se_pi^2 + null_sd^2)), null_m and null_sd from the same fit at the own runs of up to 24 uncalled cells`  
*Symbols:* {'pi_own': "the cell's molecule share at its own unmethylated runs (runs every other atlas cell keeps methylated)", 's': 'its called share', 'se_s': "the share's SE, from its 95 % interval (width / 3.92)", 'n': 'molecules read there', 'phi': 'the copy overdispersion from the read halves'}

**What it does.** At a run that every other atlas cell keeps methylated, unmethylated molecules can only come from that cell or from a tissue the atlas does not hold. A cell that is truly present carries its share there; a lookalike called because it partly resembles an unnamed tissue, or a relative called beside the true cell, carries far less. A cell more than 2 combined standard errors short is not confirmed, the call is refitted once without it (the unknown-cell column takes its share), and every reading that uses the shares is read again. On arrays the same test reads the cell's share at the probes where only it is unmethylated, on the array's own fixed-probe line, so the platform's offset is not read as a cell.

**IAM's Law used.** none directly: it decides which cells are scored on the law

**How it works.** stage_witnesses.needed per cell after the witnesses; stage_seq_atlas.drop_cells and one refit in the one button; arrays: stage_array_identify.array_needed and own_probe_line before the array readings. The stand-in is the sample's own null: the same fit at the unmethylated runs of uncalled cells gives what a cell that is not there reads here (each_cell.standin_null).

**Why it is built this way.** The family vote counted witnesses that reuse the call's markers or atlas; this test uses the one place in the genome where the answer cannot come from another named cell, and it is decisive.

**How it was tested.** Planted check W_ID_NEEDED (two true cells pass, a lookalike at 0.03 fails at z = -3.1, fewer than 30 molecules is not assessable, the reference loses only the dropped column). On the full-atlas known answer it fails exactly the two absent cells (z -2.58, -2.62) and passes every planted cell. W_STANDIN_NULL: a residue of 0.004 fully unmethylated molecules no called cell owns; the null reads 0.0042; a stand-in called at 0.03 is refitted out against it (it passes against zero); present cells at readability 1 and 0.68 are kept. On the full-mix known answer the two absent cells (0.0052 and 0.0033 at their runs) pass against zero and fail against a null of 0.004.

**What is new against the field.** A decisive per-cell test of necessity at the genome's cell-exclusive unmethylated runs, followed by a refit, before any cell is scored.

**In cosmology.** *Planck's source-catalog reliability: a candidate is kept only if the flux it needs is found in an independent map at its own position*.

**Why cosmologists invented it.** A component-separation fit can assign signal to a template that only resembles the true source; checking the needed flux where only that source can contribute removes such false sources.

**How IAMCell adapts it.** The independent map is the cell's own unmethylated runs, read on molecules (sequencing) or probes (arrays).

**In power-system terms.** *load verification at a dedicated meter* (same job). A load named in a model must show its current on its own feeder meter; a load that appears only in the model fit is removed and the fit rerun.

**Other inputs.** each called cell's unmethylated-side reading at its own runs (each cell on the law), the call's shares and intervals; on arrays the probe levels and the atlas levels

**What it produces.** [Is each called cell needed? (arrays)](HB_6_everything_iamcell_reports.md#res-array-needed); [Array's own fixed-probe line](HB_6_everything_iamcell_reports.md#res-array-needed-line); [Is each called cell needed? (sequencing)](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-needed); [Refit without cells not needed](HB_6_everything_iamcell_reports.md#res-cell-shares-refit); [Stand-in null (in-sample)](HB_6_everything_iamcell_reports.md#res-each-cell-standin-null).

**Beware.** A true cell at a share near its error can fall 2 SE short by chance (about 2.5 % per cell); a cell with fewer than 30 molecules at its own runs is not tested.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b39"></a>
### Identification side by side: every tool's finding for each candidate cell

**Basis:** STATISTICS (comparison)

**Read against.** the Deconvolver's share: the call is the reference the other tools are compared with

**Question.** For each candidate cell, what did every identification tool find, and where do they agree?

**Purpose.** Lets a researcher see, cell by cell, which tools agree and whether the agreement is independent.

**Equation.** `one row per candidate; each share-type reading x against the Deconvolver's share d: agree when |x - d| <= 2 sqrt(se_x^2 + se_d^2); agreement counted within each evidence family`  
*Symbols:* d: the Deconvolver's called share; x, se_x: another tool's share and error

**What it does.** Lays every identification tool's reading beside the others for each candidate cell, grouped by evidence family, with the Sphere and balance witnesses and the family verdict. It changes no result; it shows the researcher what each tool found.

**IAM's Law used.** None directly.

**How it works.** Collects each tool's per-cell reading from its own section; adds a row for every cell any tool names; compares each share-type reading with the Deconvolver's.

**Why it is built this way.** Reading the tools side by side, not one at a time, is what showed that same-marker tools agree on false cells.

**How it was tested.** W_ID_COMPARE: a planted record with a cell all tools agree on, one whose birthmark stack disagrees, and one named only by its birthmarks.

**How to change or replicate it.** stage_compare.table and READ_FAMILY.

**What is new against the field.** Side-by-side identification across independent evidence families is new to methylation deconvolution.

**In cosmology.** *the comparison of Planck's four component-separation methods (Commander, NILC, SEVEM, SMICA)*.

**Why cosmologists invented it.** Each separation method makes different assumptions; Planck published all four and compared them map against map, so differences revealed where results depended on assumptions. Cosmologists did this because agreement across methods with different assumptions is the test of robustness.

**How IAMCell adapts it.** The comparison is per candidate cell rather than per pixel, and the methods are grouped by what data they share, so agreement between independent tools is told apart from agreement between tools reading the same markers.

**In power-system terms.** *the operator's comparison display* (analogy). Every meter on one bus shown together, so a disagreeing meter stands out.

**Other inputs.** cell_shares, deconv_tools, atlas_layers.identifier_stack, candidate_witnesses

**Derivation.** No new law.

**What it produces.** [Identification side by side](HB_6_everything_iamcell_reports.md#res-identification-compare); [Identification side by side](HB_6_everything_iamcell_reports.md#res-identification-compare-cells).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** A tool missing on an input leaves its column empty, with the reason.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b40"></a>
### Every flagged place side by side, named with its genes

**Basis:** IAM'S DERIVED LAW (each flag) with statistics (calls)

**Read against.** IAM's Law expected point at each place: every flag is a departure from the law

**Question.** Where in the genome do the readings depart from the law, which readings flag each place, and which genes sit there?

**Purpose.** Turns the readings' location information into one researcher-facing list of places and genes.

**Equation.** `one row per gene-library place; each reading that flags it (Locator loss and gain places, the Globe's called pixels, region families, unmethylated runs above the law's stray level, the confidence map's markers); places flagged by more readings first`  
*Symbols:* place: a gene-library unit (chromosome, hg19 span, nearest genes RefSeq and UCSC, promoter or body, island context)

**What it does.** Most readings are both a gauge and a locator: they score a departure from the law and say where it is. This table brings every place any reading flags into one list, names each with its genes, and puts places flagged independently by several readings first. In plasma those places are where an unnamed cell's writing would show, and the genes there are a lead to its tissue.

**IAM's Law used.** Each flag is a departure from the law's expected point at that place.

**How it works.** Collects each reading's places; names CpGs through the atlas's own CpG tables and the gene library, spans by overlap, pixel ids directly; merges by place and sorts by the number of readings.

**Why it is built this way.** A place flagged by several independent readings is a stronger lead than a place flagged by one; one table shows that at a glance.

**How it was tested.** W_WHERE_COMPARE: every place source on a planted record, the run caller on planted runs, and the real gene library naming chr17:42295862-42296000 as the UBTF promoter island.

**How to change or replicate it.** stage_compare.where_table; stage_where naming functions; GLOBE_PLACES in stage_globe_v3.py; run_places in stage_atlas_layers.py.

**What is new against the field.** A single list of places flagged by many independent law-referenced readings, named with genes, is new.

**In cosmology.** *multi-frequency cross-identification of sources (Planck's catalogs matched across frequencies and with external catalogs by position)*.

**Why cosmologists invented it.** A source seen at one frequency may be noise; the same position flagged at several frequencies, or matched to a known object in another survey, is far more likely real and tells what the object is. Cosmologists cross-matched by position because independent detections at one place are the strongest evidence and the matched catalog names the object.

**How IAMCell adapts it.** The independent detections are the chain's readings (Locator, Globe, region families, unmethylated runs, confidence map) and the external catalog is the gene library, which names each place with its genes.

**In power-system terms.** *the one-line diagram with every alarm* (analogy). All alarms from all relays drawn on one system map; substations with several alarms are looked at first.

**Other inputs.** where (Locator), globe.places, where_regions, atlas_layers.bare_runs.places, cell_shares.confidence_map; the gene library where_units_v2

**Derivation.** No new law.

**What it produces.** [Every flagged place, side by side](HB_6_everything_iamcell_reports.md#res-where-compare); [Places flagged by two or more readings](HB_6_everything_iamcell_reports.md#res-where-compare-places-flagged-by-two-or-more); [Readings without places](HB_6_everything_iamcell_reports.md#res-where-compare-unplaced).

**Credit.** This work; methods are credited within the relevant sections of this entry.

**Prior art.** Reference-atlas deconvolution of plasma cfDNA: the plasma methylation profile is modeled as a linear combination of cell-type profiles at cell-type-specific CpGs (Moss et al. 2018, 25 tissues and cell types); read-level methods (UXM, CelFiE, CelFEER, cfNOMe) benchmarked on in-silico cfDNA, with UXM sensitive to missing markers and cell types in the reference. [what this adds](HB_A_annexes.md#prior-deconvolution)

**Beware.** Readings over whole sets (never-marked islands, the Globe's totals, loose and highly methylated domains per cell, fragment runs and blocks) are listed beside the table with their totals until their place-by-place maps join it. The unmethylated runs' z is counting only.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b42"></a>
### The nucleosome footprint as a witness of a called cell's presence

**Basis:** STATISTICS (on measured runs)

**Read against.** the dip the cell's share predicts: a present cell's dip scales with its share

**Question.** Does the plasma's fragment coverage dip at a called cell's own open chromatin as deeply as its share predicts?

**Purpose.** Evidence family 3 (different physics): confirms or refutes a called cell from how its chromatin protects DNA, with no methylation involved.

**Equation.** `dip_k = 1 - center density / flank density at cell k's unique unmethylated runs; full = dip_ref / share_ref (the brightest confirmed cell); supports when dip_k >= 2 SE and dip_k >= share_k x full - 2 SE; against when dip_k < share_k x full - 2 SE`  
*Symbols:* dip_k: the coverage dip (fragment_channel.F2.cells[k].footprint) with its counting SE; share_k: the Deconvolver's share; full: the dip of a pure cell, calibrated in the sample

**What it does.** Where a cell type keeps its chromatin open, nucleosomes are absent and the DNA there is cut, so fewer plasma fragments cover it. Each cell's unique unmethylated runs are open in that cell alone. A cell really present at share f leaves a dip about f times the dip a pure cell leaves; a cell called by mistake leaves none. The full dip is read in the same sample on its brightest confirmed cell, so the witness needs no outside calibration.

**IAM's Law used.** None (nuclease protection, independent of the methylation call); the runs come from the atlas's unmethylated runs.

**How it works.** The fragment channel counts fragment midpoints in a 121 bp center and in flanks at every unique run of every cell; the witness reads each called cell's pooled dip, calibrates the full dip on the largest confirmed cell and compares.

**Why it is built this way.** Calibrating on the sample's own brightest cell removes the library's protection depth and size selection from the comparison.

**How it was tested.** W_FRAG_PLACES leg (c): at about 30x, A (0.7) calibrates, B (0.3) supports at 27 SE, and a false cell C called at 0.2 reads 16.6 SE below its prediction and is no longer confirmed.

**How to change or replicate it.** FOOTPRINT_Z in stage_witnesses.py; CENTRE_BP and FLANK_BP in stage_fragments.py.

**What is new against the field.** Published fragmentomics estimates tissue shares from coverage; using the footprint to confirm or refute each methylation-called cell, calibrated in the sample, is new.

**In cosmology.** *calibration on the brightest source and confirmation at an independent band*.

**Why cosmologists invented it.** Planck set relative gains on its brightest calibrators and confirmed sources at independent frequencies, because a detection in one band can be noise or a systematic while a second band with different physics cannot share it.

**How IAMCell adapts it.** The independent band is nuclease protection rather than methylation, and the calibrator is the sample's own brightest confirmed cell.

**In power-system terms.** *checking a unit by its load signature* (analogy). A generator on paper is checked by whether the current it should draw appears on its feeder.

**Other inputs.** a BAM (fragment ends); atlas v3 per-cell unique unmethylated runs (percell_ref_v3); the Deconvolver's shares; the confirmed cells

**Derivation.** No new law.

**What it produces.** [Confirmation across evidence families](HB_6_everything_iamcell_reports.md#res-candidate-witnesses); [Nucleosome footprint witness (each called cell)](HB_6_everything_iamcell_reports.md#res-candidate-witnesses-footprint); [Nucleosome footprint](HB_6_everything_iamcell_reports.md#res-fragment-channel-f2).

**Credit.** Snyder et al. 2016 (window protection score); Doebley et al. 2022 (Griffin); Cristiano et al. 2019 (DELFI); Benjamini and Hochberg 1995; this work for the law-free calibration and the family rule.

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Needs fragment ends (BAM); bisulfite shortens fragments, so enzymatic (EM-seq) libraries are preferred; a cell whose unique runs are few gives a wide SE.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-b43"></a>
### Fragment places: footprint blocks and size bins, named with their genes

**Basis:** STATISTICS (on measured runs and bins)

**Read against.** each block's flanks; the genome's other bins: the reference is the sample itself

**Question.** Where along the genome do the plasma's fragments show open chromatin of a particular cell, or a shift toward shorter or longer fragments?

**Purpose.** Gives the fragment channel the same place-by-place, gene-named output as the other readings.

**Equation.** `footprint blocks: each cell's runs pooled per 1 Mb, center count ~ Binomial(n, cw/(cw+fw)) under no dip, one-sided, BH 5 %; size bins: z = (short share - median of bins) / max(binomial sd, 1.4826 MAD), two-sided, BH 5 %`  
*Symbols:* cw, fw: center and flank widths; n: fragments near the block's runs; MAD: the bins' median absolute deviation

**What it does.** Two fragment readings become places. A block of a cell's runs whose coverage dips shows where that cell's chromatin is open in this plasma; a dip at the runs of a cell the call did not name is a lead to an unnamed tissue. A 5 Mb bin with more short fragments than the genome's other bins shows more open, more cut chromatin there. Both join the table of flagged places, named with their genes, beside the methylation readings.

**IAM's Law used.** None directly (nuclease protection); the size split by the law's l* stays in the size profile.

**How it works.** Per-run counts are kept by the footprint reading and pooled per cell in 1 Mb blocks; the size profile's 5 Mb bins are judged against the bins' own spread; both lists are named through the gene library.

**Why it is built this way.** Pooling gives the footprint power at plasma depth; the empirical null keeps the size bins from flagging the whole genome when counts are large.

**How it was tested.** W_FRAG_PLACES legs (a), (b), (d): at about 30x all 54 of A's blocks and 49 of B's are called and none of the absent cell's; exactly the three planted size bins are called; both sources appear in the where table.

**How to change or replicate it.** FOOTPRINT_BLOCK_BP, PLACES_FDR and PLACES_MAX in stage_fragments.py.

**What is new against the field.** Footprint and size places sorted beside methylation places in one gene-named table is new.

**In cosmology.** *maps from independent observables cross-matched by position (the thermal SZ map beside the CMB maps; source lists matched across bands)*.

**Why cosmologists invented it.** Different observables of one sky are mapped separately and compared place by place, because a place flagged by independent physics is far more likely real and the combination says what is there.

**How IAMCell adapts it.** The observables are nuclease protection (footprint blocks) and fragment length (size bins), cross-matched with the methylation readings in one gene-named table.

**In power-system terms.** *fault location on the one-line diagram* (analogy). Each relay's alarm is drawn at its substation so alarms from different relays at one place are seen together.

**Other inputs.** a BAM; atlas v3 unique runs; the gene library

**Derivation.** No new law.

**What it produces.** [Fragment size profile (short/long)](HB_6_everything_iamcell_reports.md#res-fragment-channel-f1); [Fragment-size places](HB_6_everything_iamcell_reports.md#res-fragment-channel-f1-places); [Nucleosome footprint](HB_6_everything_iamcell_reports.md#res-fragment-channel-f2); [Footprint places](HB_6_everything_iamcell_reports.md#res-fragment-channel-f2-places).

**Credit.** Snyder et al. 2016 (window protection score); Doebley et al. 2022 (Griffin); Cristiano et al. 2019 (DELFI); Benjamini and Hochberg 1995; this work for the law-free calibration and the family rule.

**Prior art.** cfDNA fragmentation: the window protection score maps nucleosome footprints and informs tissue of origin (Snyder et al. 2016); genome-wide fragment-size profiles in 5 Mb windows detect cancer (DELFI, Cristiano et al. 2019); Griffin and related nucleosome-profiling tools. [what this adds](HB_A_annexes.md#prior-fragmentomics)

**Beware.** Footprint blocks have limited power at low depth (about one block in ten for a 0.56 dip at 3x; every block at 30x); size bins read chromatin state, not identity.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
