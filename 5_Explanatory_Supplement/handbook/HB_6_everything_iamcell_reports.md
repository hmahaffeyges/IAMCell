[Contents](../IAMCell_Instrument_Handbook.md#contents)



<a id="part-6"></a>
# 6. Everything IAMCell reports

<a id="gauge"></a>
## 6.1 The gauge: how every reading on IAM's Law is placed

Every reading on the law is a ratio: what the sample shows over what the law expects for the same cell type, at the same CpGs, at the sample's own depth. The law fixes three marks.

- **The floor** (left end): 8.05e-10 on the maintenance error, the least error one ATP can buy ([FLOOR](../IAMCell_Instrument_Handbook.md#law-floor)). It is the least writing a cell can run on and still keep its identity; nothing reads below it.
- **1, the reference point**: the law's expected state for that cell type, a maintenance error of 0.04454 at the reference looseness, each CpG at its own value ([EPS_LAW](../IAMCell_Instrument_Handbook.md#law-eps-law), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain)).
- **The ceiling** (right end): every identity CpG at equal odds, the full writing surface ([CEILING_EPS](../IAMCell_Instrument_Handbook.md#law-ceiling-eps)). On the entropy reading it sits at 3.03; on the maintenance error rate at 0.5 / eps_pred(L), between 6.68 and 12.42 depending on the sample's looseness.

**Direction.** Right of 1 is less fidelity than the reference point, moving toward the full surface. A tumor reads right of 1 and keeps its identity: it writes more; it does not lose who it is. Left of 1 is more fidelity, toward the floor.


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="refpoint"></a>
## 6.2 How the reference point 1 is set, step by step

No control sample sets the 1. **Where the 1 comes from.** A methylated CpG is a paid hold: each restore is pushed by one ATP, M = ΔG_ATP / k_BT = 20.94 thermal kicks at the cell's temperature, applied as the slow-write rule at x = 2M. The hold's restore-to-loss odds are g/f = 21.45, so the energy held per mark is E_hold = k_BT ln(g/f) = 3.066 k_BT and the error it allows is ε = 1 / (1 + g/f) = 0.04454: about one maintained methylated site in 22.5 lost at any moment, the share of each ATP delivered as hold φ = E_hold / M = 0.1464. This is derived from M alone, nothing fitted to methylation data (long form 1e.6). Measured beside it, before the derivation existed: 3.08 k_BT and φ = 0.147 across 56 purified cell types (153 libraries). Read blind on a laboratory never read before (54 libraries of sorted blood, each type's bar written first by the GUM at k = 2), the type readings sit at a median 0.997 of it. On the atlas laboratory's own held-only molecules, read through the counter's exact expectation, the laboratory's term is 1 (0.992, 95 % 0.975 to 1.013). The same 1 then applies to every CpG of every cell type: the atlas gives each type's identity (which CpGs it holds, keeps unmethylated or keeps loose, measured on purified cells), and the law gives each CpG's reference level at that type's own layout (long form 1e.19).

For every reading on IAM's Law the chain then computes what the law expects for this sample, at its own CpGs, from its own molecules, in its own cell shares, and divides what the sample shows by that expectation. A sample that writes exactly as the law gives reads 1 by construction. Five steps, run in this order by the one button:

1. **Identify first.** The Deconvolver calls which cells are present and in what share, after the masks, the calibration line, the noise weighting and the confirmation of every called cell (each must be needed: its share at its own unmethylated runs). Only confirmed cells are scored; the sample's shares s_c enter every expectation below.
2. **The law's level at every CpG.** For each cell type c, Atlas_IAMCell v3 carries the law's level at every one of its 28.2 million CpGs, derived from one ATP (M = ΔG_ATP / k_BT = 20.94) and the cell's own layout: a held CpG at 1 − ε(x, L), with ε(x, L) = 1 / (1 + exp(E_hold − Q_cell (1 − L) ln(x / l*))), E_hold = 3.066 kT, Q_cell = 0.3489, l* = 1/e, x the CpG's domain looseness and L the cell's loose share; an unmethylated CpG at the writer's selection error 1 / (1 + D). At l* the steady-state maintenance error is the law's 0.04454 per site. The sample's expected level is e_i = Σ_c s_c level_c,i.
3. **Through the same counter.** The expectation is passed through exactly the rule that counts the sample (the counter's exact expectation, stage_law_sphere.expect_v3): for each of the sample's own qualifying molecules, at its own CpGs, length and neighbors, the law's expected number of isolated losses. The laboratory's term T enters here, on held calls only (q = T ε); for the atlas laboratory T = 1. Nothing is fitted.
4. **The reading is counted over expected.** Maintenance error rate (hold against the law) = counted isolated losses / the law's expected isolated losses, on the same molecules. Each reading on the law is built the same way (table below). If the sample writes at the law's level, numerator and denominator are the same quantity and the reading is 1.
5. **Its uncertainty from its own counts.** The standard error comes from the sample's own counts: for the maintenance error, se(ln ε) = 1 / √(N_opp ε), N_opp the sample's own held-error opportunities (a lower bound, since losses on one molecule are not independent), widened by the copy overdispersion read from its two random read halves. At an atlas library's full depth (55 million opportunities) it is 0.0006; at the intake floor (100,000 opportunities) 0.015.

| Reading | What the sample gives | What the law gives (the 1) | The marks: floor · full surface |
|---|---|---|---|
| Maintenance error rate, whole sample (hold against the law) | isolated losses counted on held molecules | the same molecules' expected isolated losses, T ε(x, L) on held calls, in the sample's shares | FLOOR / (T ε) · 0.5 / (T ε) (6.68 to 12.42 with the sample's looseness) |
| Each cell's maintenance error rate | that cell's steady-state maintenance error at runs held only by it, its molecules' origin share fitted | the law's ε at those runs | as above |
| De novo writing (unmethylated side) | the sample's writer selection step D, from its own unmethylated line read at l* = 1/e | the law's D at this sample: ln D_law = LND_LAW(NB_BARE(κ, L), L, L_ref) | read on the odds scale through FLOOR and equal odds |
| Each cell's unmethylated side | its stray rate q at runs only it keeps unmethylated | the law's mean 1 / (1 + D_i) at those runs | as above |
| Methylation entropy at identity CpGs | Σ H_i, each CpG's read entropy | Σ E_i, the exact binomial expected entropy at the law's level and the CpG's own calls | the same sum at the floor · at equal odds at every identity CpG (3.03 for neutrophils; each cell type its own) |
| Restore balance Q | (1 + lost/held) / 3 counted | Q_cell = (1 + 1/(g/f)) / 3 = 0.3489 | printed beside the law's value |
| Angle to the law (the Sphere) | the Fisher–Rao angle between the sample's state and the law's expected state | 0 (on the law); the counting floor at this depth is printed beside | an angle, not a ratio |

**The band around 1** is then set as an operating limit, at coverage k = 2 (the Guide to the Expression of Uncertainty in Measurement): half-width in ln = 2 √(u² + W²), u = SE / reading, the sample's own relative uncertainty from step 5, and W the person-to-person width, measured once by role on the atlas's purified libraries: 0.040 in ln on the methylated side (49 purity-cleaned libraries in 14 cell types, one number for every type) and 0.080 in ln of D on the unmethylated side (purified libraries at purity 0.85 or more). W is the only measured input of the band; the 1 itself is derived. W is how far one person's library of a cell type sits from its type's middle (per type 0.013 to 0.079, one number for every type at this depth of data). It was checked against every other cause and each was closed: it is not counting noise, not the library's own meter (conversion, held and unmethylated calls), not the type's loose share, coupling or steady-state maintenance error, not age or sex, and not a shared ATP per person. It is measured once, as an engineer measures a fleet's normal operating variation around its design point: a property of the people the scale is used on, not a gap in the law (long form 1e.15).

**The person's sixth.** One sixth of the person-to-person variance (PERSON_SHARE = 1/6) is the person's own offset, the same in all of their cell types; it is derived from the dyad's three states (no tag, one tag, two tags: variance 1/6), fixed before any data were read, and it met its bars on the deep atlas (31 persons, 93 libraries): methylated side +0.178 (+0.044 to +0.338), unmethylated side +0.184 (+0.025 to +0.354), both consistent with 1/6; on a second laboratory (12 persons) its methylated side is consistent too. Its uses:

- one sample against the law: the full W (across people, all of it applies);
- one cell against K of the person's own other cells, or a later sample against an earlier one (K = 1): the sixth is shared and cancels, 2 √(u² + (5/6) W² (1 + 1/K)). For two samples (K = 1) this band is wider than against the law, because both samples carry their own five sixths; it is narrower only when one cell is compared with six or more of the person's own cells;
- all cells of one sample moving together: 2 √(u² + W²/6 + (5/6) W² / K); beyond it the cause is the laboratory, the handling or the whole person rather than one organ.

A reading outside its band is an exceedance: re-checked and monitored, never a diagnosis. **Which way is right.** Right of 1 is the direction of rising entropy on the cell's surface: maintained marks lost and stray marks written at sites the cell keeps unmethylated each move a site toward equal odds, and the surface toward the full surface, where every identity site carries one full bit. Left of 1 is a tighter record than the law, toward the floor. Gain and loss say which way a methylation level moved; left and right say where that places the cell, so lost marks and gained marks both read right. Per-site entropy is largest at equal odds, so a site that has flipped all the way (a maintained site fully lost, or an unmethylated site fully written) is a departure that per-site entropy does not show; it is read by the readings that count departures from the law's state, among them runs of lost marks at sites every cell holds and stray writing at CpG islands no cell marks. A cell to the right keeps its identity: it is still recognized by its address.


**Terms** (long form 1h.112, 1h.114): the 1 is the reference point; the floor 1/(1 + e^M) is the lower fixed point and the full surface (equal odds at every identity CpG) the upper fixed point; the law's expected value at a CpG is its reference level; around 1, the normal operating range with its operating limits; a reading beyond a limit is an exceedance. The derivation in full: long form 1e.6 (the reference point), 1e.15 (the operating range), 1e.16 (the person's sixth), 1e.19 (the law at every CpG).

**An analogy from electronics** (for orientation only; nothing in IAMCell's readings depends on it). A transistor switches by pushing charge over a barrier against thermal kicks at its own temperature. That sets the textbook limit of about 60 mV per decade at room temperature, and it is why supply voltages stopped falling: the end of Dennard scaling. Progress since has come from new mechanisms and new architecture, not from pushing one switch harder. The methylome meets the same kind of limit. One ATP pushes one methyl mark with M = 20.94 thermal kicks, and the lower fixed point 1/(1 + e^M) is the least error that one ATP can buy. The cell does not run at that limit. It runs each site at a cheap working error, the law's steady-state maintenance error 0.04454, and builds its reliability from architecture: a paid restore that puts back about 21 marks for each one lost; a partner strand that carries the template for every restore; three states per CpG pair (both strands marked, one, or neither) rather than on or off, which is also where the person's one-sixth share of the operating width comes from; and identity carried by domains of many sites rather than by any single site. Every IAMCell reading is a per-site rate, so no reading falls below the lower fixed point; the reliability the architecture adds belongs to the cell as a whole, not to any one site.


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="band"></a>
## 6.3 The operating range: how the middle band is set

The band around 1 is the normal operating range, set by calculation as an engineer sets an operating limit. It has two parts, combined at coverage k = 2 as the Guide to the Expression of Uncertainty in Measurement combines uncertainties ([OPERATING_HALFWIDTH](../IAMCell_Instrument_Handbook.md#law-operating-halfwidth)):

1. **The sample's own metering uncertainty, SE**, derived from its own counts and its own scatter (the copy overdispersion read from its two random read halves). A deeper sample has a smaller SE.
2. **The person-to-person width, W**, measured once: 0.04 in ln on the maintenance side, 0.08028 on the unmethylated side ([SD_PERSON_LN_HELD](../IAMCell_Instrument_Handbook.md#law-sd-person-ln-held), [SD_PERSON_LND_BARE](../IAMCell_Instrument_Handbook.md#law-sd-person-lnd-bare)).

Half-width = 2 sqrt(SE^2 + W^2) in ln. For a well-read sample (SE 0.011) on the maintenance side it is 0.083, about +/- 9 % around 1. A reading beyond it is an exceedance: re-checked and monitored, never a diagnosis.

**The person's sixth.** One sixth of the person-to-person variation is a person's own offset, carried across all of their cell types ([PERSON_SHARE](../IAMCell_Instrument_Handbook.md#law-person-share)). It comes from the double helix: a CpG's record has three states (no tag, one tag, two tags), and a quantity spread evenly over them has variance 1/6. A single reading against 1 uses the full width, because across people all of it applies. When a person is compared with themself, the sixth is shared and cancels; the band is then:

- one cell against K of the person's own other cells, or a later sample against an earlier one (K = 1): 2 sqrt(SE^2 + (5/6) W^2 (1 + 1/K)) ([WITHIN_PERSON_HALFWIDTH](../IAMCell_Instrument_Handbook.md#law-within-person-halfwidth)). For two samples (K = 1) it is wider than the band against the law, since both samples carry their own five sixths; it is narrower only when one cell is compared with six or more of the person's own cells;
- all cells of one sample moving together: 2 sqrt(SE^2 + W^2/6 + (5/6) W^2 / K); beyond it the cause is the laboratory, the handling or the whole person rather than one organ ([SHARED_OFFSET_HALFWIDTH](../IAMCell_Instrument_Handbook.md#law-shared-offset-halfwidth)).

**Readings not on the law** (the run's own meters, shares, places) are reported with their own uncertainty and limits; each entry below says which kind it is.


[Back to contents](../IAMCell_Instrument_Handbook.md#contents)

<a id="results"></a>
## 6.4 Everything IAMCell reports

Every result the chain writes for a sample: 406 results, each with its key in the run's bundle, the routes that produce it, and the instrument that computes it. Readings on IAM's Law are placed on the gauge (above); the others are reported with their own uncertainty and limits. Values each result records about how it was computed are listed under it. Every result is drawn from the chain's own output on sequencing and array runs and from its code for the BAM-only fragment readings; a check refuses the Handbook when a result the chain writes is missing here.


<a id="res-kind-identification"></a>
### Identification: which cells are present

**The two Deconvolvers side by side.** Each stage of identification on sequencing and on arrays, with the instruments that carry it.

| Stage | Sequencing (Atlas_IAMCell v3) | Arrays (IAM-Atlas v2.1) |
|---|---|---|
| **Reference** | Atlas_IAMCell v3: 74 cell types at 28.2 million CpGs, with the law's level at every CpG ([The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Per-CpG methylation level, atlas layout (74 cell types)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at01)) | IAM-Atlas v2.1: 79 cell types at 813,951 array sites, posterior levels with their range and donor spread ([The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04); [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av01)) |
| **Masks before the call** | chrX, chrY, chrM and allelic-candidate CpGs set aside ([Identification preparation (masks, calibration line and read-half noise before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [Genome build and sex chromosomes](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11)) | chrX, chrY and unplaced probes set aside ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41); [IAM-Atlas v2.1: sex-chromosome sites](HB_3_the_reference_the_atlas_and_everything_t.md#row-av07)) |
| **Calibration line (offset and gain)** | Read on the atlas's all-held and all-bare CpGs; removes the plasma background and the false-mark offset ([Identification preparation (masks, calibration line and read-half noise before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [Platform calibration line (offset and gain of methylation levels)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07)) | Not applied: arrays read on the measured array atlas, whose levels already carry the platform; the forward array transfer (the array level predicted from the law's level) is the route that will give arrays the line ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41); [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](HB_4_7_the_array_route_450k_and_epic.md#row-r11)) |
| **Noise weighting** | Each marker weighted by its effective calls and the run's read-half overdispersion ([Identification preparation (masks, calibration line and read-half noise before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31); [Copy overdispersion (read-half phi)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24)) | Each probe weighted by the reference spread and donor spread; no reads on an array ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41); [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av03)) |
| **The call** | Non-negative fit with the unknown-cell column; cells called at Benjamini-Hochberg 5 % and share at least 2 SE; the called cells refitted ([The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02); [Unknown cell type (reference-free deconvolution catch-all column)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21)) | The same call on IAM-Atlas v2.1, with its own unknown-cell column ([The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Intervals** | Bootstrap of the whole procedure by genome blocks; the small-share bounded interval ([Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03); [Jackknife errors](HB_5_validation.md#row-t18)) | The same, with probes ordered by their CpG number ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Lineages** | Shares of lineages the markers cannot split ([Lineage-level fraction (cell types the reference cannot separate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04)) | The same on arrays ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Matched filter and stacked signal** | One cell's signal nulling its relatives; birthmarks stacked with brilliance weights ([Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19)) | Matched combination on arrays (option); the birthmark stack at probes that carry an identifier ([Array composition (constrained internal linear combination)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Goodness of fit and confidence map** | Reduced chi-square, residual null test; markers the named cells cannot explain ([Deconvolution goodness of fit (residual, unexplained signal)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06); [Marker confidence map (where the named cells cannot explain the sample)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33)) | The same on probes ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Family 1: same markers, different method** | Second method (inverse-variance), the banana interval, the law channel ([Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32); [Methylation-level deconvolution with physics-based reference channels](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13)) | Second method on probes; the signed-off array solver's shares beside ([Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Family 2: different CpGs** | Marker halves (alternating genome blocks); the birthmark stack genome-wide; valleys; sibling markers ([Marker halves: the call on two disjoint halves of the identifying CpGs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19); [Sibling-pair markers](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14)) | Marker halves on probes numbered by their CpG; the birthmark stack at keyed probes ([Marker halves: the call on two disjoint halves of the identifying CpGs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Family 3: different physics** | The Sphere's with-and-without angle; the restore balance on the cell's own molecules; molecules by origin; the nucleosome footprint (BAM) ([The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [The nucleosome footprint as a witness of a called cell's presence](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42)) | The Sphere's with-and-without angle on probe levels; no molecule witnesses on arrays ([The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Confirmation rule** | Family 1 holds and family 2 or 3 backs the cell, with no more independent witnesses against than for ([Evidence families: the confirmation rule for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38)) | The same rule over the witnesses an array has ([Evidence families: the confirmation rule for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)) |
| **Scoring each called cell on the law** | Each cell's maintenance and de novo readings inside the mixture; withheld when the cell is not confirmed ([Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Per-cell de novo methylation rate in a mixture (bare score per cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17)) | Array readings on the law in the sample's shares (entropy, angle to the law, derived physics) where the platform's verdict allows ([Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06); [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](HB_4_7_the_array_route_450k_and_epic.md#row-r11); [Derived physics in the array readings (law levels through the array transfer, pooled sites)](HB_4_7_the_array_route_450k_and_epic.md#row-r12)) |
| **Side-by-side tables** | Every tool's finding per cell; every flagged place with its genes ([Identification side by side: every tool's finding for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39); [Every flagged place side by side, named with its genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40)) | The same tables on arrays ([Identification side by side: every tool's finding for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39); [Every flagged place side by side, named with its genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40)) |


<a id="res-array-identifier-stack"></a>
#### Birthmark stack on array probes

`array_identifier_stack` · arrays

Each called cell's identifier sites from Atlas_IAMCell v3 that an array probe carries, stacked into one signal per cell; an evidence-family-2 witness on arrays.

**Computed by.** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-array-needed"></a>
#### Is each called cell needed? (arrays)

`array_needed` · arrays

Each called cell's share at the probes where only it is unmethylated, on the array's own fixed-probe line (B44, B41).

**Computed by.** [Is each called cell needed? Its share at its own unmethylated runs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44).


<a id="res-array-sphere"></a>
#### Sphere with-and-without witness (arrays)

`array_sphere` · arrays

For each called cell, the rise of the angle to the expected state on probes outside the call's markers when the cell is removed; family 3 on arrays.

**Computed by.** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).

**Also records.** `blocks`, `effective_calls_per_probe`, `pixels`.


<a id="res-array-sphere-cells"></a>
##### Sphere witness per cell (arrays)

`array_sphere.cells` · arrays

For each called cell: the rise of the angle to the expected state when the cell is removed, over its error; supports when z >= 2.

**Computed by.** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-candidate-witnesses"></a>
#### Confirmation across evidence families

`candidate_witnesses` · sequencing and arrays

Each called cell's witnesses by family (same markers, different CpGs, different physics) and the family rule's verdict; an unconfirmed cell's scores are withheld (B32-B38).

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37); [Evidence families: the confirmation rule for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41); [The nucleosome footprint as a witness of a called cell's presence](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42).

**Also records.** `family_rule`, `not_on_arrays`.


<a id="res-candidate-witnesses-cells"></a>
##### Each called cell's witnesses and verdict

`candidate_witnesses.cells` · sequencing and arrays

Every witness by evidence family and the family rule's verdict, with the reason when a cell is not confirmed.

**Computed by.** [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05).

**Equation (Cell-type-specific matched filter (signal of one cell, nulling its close relatives)).** `w = C^-1 a / (a^T C^-1 a): a matched filter for one type, blind to its siblings and the instrument offset (constrained ILC)`


<a id="res-candidate-witnesses-footprint"></a>
##### Nucleosome footprint witness (each called cell)

`candidate_witnesses.footprint` · sequencing, BAM inputs · every BAM run

Each called cell's coverage dip at its own unmethylated runs against the dip its share predicts (the full dip calibrated on the brightest confirmed cell); a family-3 witness.

**Computed by.** [The nucleosome footprint as a witness of a called cell's presence](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42).

**Equation (Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)).** `footprint_X = mean coverage dip over X's bare runs; shares by least squares`


<a id="res-candidate-witnesses-laboratory-split"></a>
##### Laboratory split witness

`candidate_witnesses.laboratory_split` · sequencing

Whether the cell holds up when the atlas's laboratories are split.

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-candidate-witnesses-needed"></a>
##### Is each called cell needed? (sequencing)

`candidate_witnesses.needed` · sequencing

Each called cell's share at its own unmethylated runs against its called share, z and the verdict (B44).

**Computed by.** [Is each called cell needed? Its share at its own unmethylated runs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44).


<a id="res-candidate-witnesses-not-confirmed"></a>
##### Cells not confirmed

`candidate_witnesses.not_confirmed` · sequencing and arrays

Called cells the family rule does not confirm, with the reason.

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-candidate-witnesses-reliability-by-injection"></a>
##### Reliability by injection

`candidate_witnesses.reliability_by_injection` · sequencing

Each called cell planted into the sample at its share and recovered: how often it is found.

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-candidate-witnesses-restore-balance"></a>
##### Restore-balance witness

`candidate_witnesses.restore_balance` · sequencing

The restore balance on the cell's own molecules against the law's (B37).

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-candidate-witnesses-siblings"></a>
##### Sibling-marker witness

`candidate_witnesses.siblings` · sequencing

Molecules classed between a cell and its closest sibling at the markers that separate them.

**Computed by.** [Sibling-pair markers](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14).

**Equation (Differentially methylated markers between closely related cell types, read per fragment).** `per sibling pair (g, h): markers where mu_g and mu_h differ most; each molecule's class read at those markers`


<a id="res-candidate-witnesses-sphere"></a>
##### Sphere with-and-without witness

`candidate_witnesses.sphere` · sequencing and arrays

The rise of the angle to the law's expected point outside the call's markers when the cell is removed, with a genome-block jackknife error (B36).

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-candidate-witnesses-valleys"></a>
##### Valley witness

`candidate_witnesses.valleys` · sequencing

Whether the cell's own valleys (its unmethylated runs) show in the sample.

**Computed by.** [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34); [The Information Sphere's with-and-without test for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36); [The restore balance on a candidate cell's own molecules](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37).


<a id="res-cell-shares"></a>
#### Cell-type composition (the Deconvolver's shares)

`cell_shares` · sequencing and arrays

Which cell types the sample holds and in what share, each with its 95 % interval, by the signed-off call (B01). Every share-dependent reading reads this block and no other.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Dominant cell type and its share](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32); [Marker confidence map (where the named cells cannot explain the sample)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33); [Marker halves: the call on two disjoint halves of the identifying CpGs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Dominant cell type and its share).** `top cell = argmax_g f_g, with its 5-95 % interval`

**Also records.** `commissioning`, `error_bars`, `marker_ids`, `markers`, `markers_measured`, `noise_weighting`, `panel`, `raw_sum`, `reference`, `reference_levels`, `sites_used`, `solver`, `tool`.


<a id="res-cell-shares-all-cell-fit"></a>
##### Fit with every atlas cell

`cell_shares.all_cell_fit` · sequencing and arrays

The fit before the call: every atlas cell's share, kept beside the called fit.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-array-identification"></a>
##### Array identification record

`cell_shares.array_identification` · arrays

The array route's identification in Planck's order: masks, the call, the confirmation and the confidence map (B41).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-background"></a>
##### Plasma background share

`cell_shares.background` · sequencing

The share of DNA from the all-unmethylated background of plasma, when the calibration line measures it.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-cells"></a>
##### Each cell's share

`cell_shares.cells` · sequencing and arrays

Every cell type with its share and standard error. The interval is the wider of the whole-procedure block bootstrap and the bounded posterior.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Dominant cell type and its share](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Dominant cell type and its share).** `top cell = argmax_g f_g, with its 5-95 % interval`


<a id="res-cell-shares-cells-called"></a>
##### Cells called present

`cell_shares.cells_called` · sequencing and arrays

Cells called present (Benjamini-Hochberg 5 %, share at least 2 SE) and confirmed by their own stacked evidence.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confidence-map"></a>
##### Confidence map

`cell_shares.confidence_map` · sequencing and arrays

Markers whose level the called cells, the unknown cell and the noise cannot explain: leads to an unnamed writer or the person's own departure (B33).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation"></a>
##### Confirmation of each called cell

`cell_shares.confirmation` · sequencing and arrays

Each called cell's own stacked evidence, the marker halves, the second method, injection reliability and the banana interval (B32, B35).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Aggregated per-cell signal across many marker sites).** `z_X = sum_i w_i (y_i - p_others,i) / sqrt(sum_i w_i^2 var_i), w_i = brilliance`


<a id="res-cell-shares-confirmation-banana"></a>
##### Banana interval of each small share

`cell_shares.confirmation.banana` · sequencing

The bounded posterior of a small share and its trade-off with the unknown column.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-halves"></a>
##### Marker halves

`cell_shares.confirmation.halves` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Marker halves: the call on two disjoint halves of the identifying CpGs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-lineages"></a>
##### Lineages in the confirmation

`cell_shares.confirmation.lineages` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Lineage-level fraction (cell types the reference cannot separate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-rejected"></a>
##### Cells rejected by their own evidence

`cell_shares.confirmation.rejected` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-reliability-by-injection"></a>
##### Reliability by injection

`cell_shares.confirmation.reliability_by_injection` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-second-method"></a>
##### Second method

`cell_shares.confirmation.second_method` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-confirmation-z"></a>
##### Each called cell's own stacked evidence (z)

`cell_shares.confirmation.z` · sequencing



**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19); [Candidate confirmation by its own evidence (reliability by injection, second method)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Aggregated per-cell signal across many marker sites).** `z_X = sum_i w_i (y_i - p_others,i) / sqrt(sum_i w_i^2 var_i), w_i = brilliance`


<a id="res-cell-shares-main-solver-beside"></a>
##### Signed-off array solver's shares

`cell_shares.main_solver_beside` · arrays

The signed-off array solver's shares on the same sample, printed beside the call for comparison.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-needed-check"></a>
##### Cells the needed test would have removed

`cell_shares.needed_check` · sequencing · every sequencing run

The cells the needed test against the sample's own stand-in would have dropped from the call, recorded beside the call; the signed-off call keeps every cell (B01).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-reading"></a>
##### Reading name

`cell_shares.reading` · sequencing and arrays

The reading's name in the bundle.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`


<a id="res-cell-shares-refit"></a>
##### Refit without cells not needed

`cell_shares.refit` · sequencing and arrays

The cells dropped, the rule and the first call; the shares after the refit (B44).

**Computed by.** [Is each called cell needed? Its share at its own unmethylated runs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44).


<a id="res-cell-shares-unknown-cell"></a>
##### Unknown-cell share

`cell_shares.unknown_cell` · sequencing and arrays

The share the unknown-cell column takes (the law's levels in the majority state at each marker).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Unknown cell type (reference-free deconvolution catch-all column)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Unknown cell type (reference-free column built from the law's states)).** `level_i = held law level, bare law level or 1/2 per the layout solved in the sample`


<a id="res-cell-shares-blood6"></a>
#### Composition on arrays (the array Deconvolver)

`cell_shares_blood6` · arrays

Which cells the array sample holds and in what share, called and confirmed in Planck's order on IAM-Atlas v2.1, with the six blood cells' shares from the signed-off solver beside (R04, B41).

**Computed by.** [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41); [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04); [Array composition (constrained internal linear combination)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`

**Also records.** `commissioning`, `error_bars`, `explained`, `marker_ids`, `markers`, `markers_measured`, `panel`, `raw_sum`, `reading`, `reference`, `sites_used`, `solver`, `tool`.


<a id="res-cell-shares-blood6-all-cell-fit"></a>
##### Fit with every atlas cell (arrays)

`cell_shares_blood6.all_cell_fit` · arrays

Every atlas cell's share before the call.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-array-identification"></a>
##### Array identification record

`cell_shares_blood6.array_identification` · arrays

Masks, the call, the confirmation and the confidence map on the array route (B41).

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-cells"></a>
##### Six blood cells' shares (arrays)

`cell_shares_blood6.cells` · arrays

Shares of the six blood cells the signed-off array Deconvolver is built on, beside the full panel.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-cells-called"></a>
##### Cells called present (arrays)

`cell_shares_blood6.cells_called` · arrays

Cells called present (Benjamini-Hochberg 5 %, share at least 2 SE) and confirmed by their own stacked contrast.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-confidence-map"></a>
##### Confidence map (arrays)

`cell_shares_blood6.confidence_map` · arrays

The markers the named cells cannot explain: an unnamed writer, or the person's own departure.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-confirmation"></a>
##### Confirmation (arrays)

`cell_shares_blood6.confirmation` · arrays

Each called cell's confirmation on the array route.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-main-solver-beside"></a>
##### Signed-off solver's shares (arrays)

`cell_shares_blood6.main_solver_beside` · arrays

The six blood cells' shares from the signed-off array solver.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-unknown-cell"></a>
##### Unknown-cell share (arrays)

`cell_shares_blood6.unknown_cell` · arrays

The share the unknown-cell column takes (the atlas's majority state at each marker).

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-blood6-withheld"></a>
##### Cells withheld (arrays)

`cell_shares_blood6.withheld` · arrays

Called cells whose scores are withheld, with the reason.

**Computed by.** [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04).

**Equation (Cell-type composition from arrays).** `beta_i = sum f_g mu_g,i + e_i on IAM-Atlas v2.1 markers`


<a id="res-cell-shares-v3"></a>
#### The comparison call on the sequencing atlas v3

`cell_shares_v3` · sequencing · every sequencing run

The same sample identified on the sequencing atlas v3 reference (B47), printed beside the signed-off call for comparison; it feeds no reading.

**Computed by.** [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47).


<a id="res-cells-found"></a>
#### Cells found, each read on its own reference

`cells_found` · sequencing and arrays

Each cell the Deconvolver found, with each instrument read against that cell's own atlas reference.

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09); [Dominant cell type and its share](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27).

**Also records.** `flag`.


<a id="res-cells-found-cells"></a>
##### Cells found and their instruments

`cells_found.cells` · sequencing and arrays

Each cell the Deconvolver found, with each instrument's reading against that cell's own atlas reference.

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09); [Dominant cell type and its share](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27).


<a id="res-deconv-tools"></a>
#### The Deconvolver's tools

`deconv_tools` · sequencing

Each identification tool's reading for this sample: lineages, the matched filter, stacked signals, the second method, reliability, the banana interval, the shares above background (B03-B21).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03); [Lineage-level fraction (cell types the reference cannot separate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04); [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Deconvolution goodness of fit (residual, unexplained signal)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Cell-type detection call with false-discovery control (Benjamini-Hochberg q)).** `present if f_g / se_g >= 2 after Benjamini-Hochberg over all types (q <= 0.05): the look-elsewhere correction`

**Equation (Credible interval for small cell fractions (Bayesian posterior near zero)).** `posterior of f_g on the simplex (Dirichlet prior, MCMC); 5-95 % interval bounded at 0`

**Also records.** `detection_rule`, `layout`, `lineage_rule`, `markers`, `markers_read`, `peak_memory_mb`, `raw_sum`, `reference`, `reference_levels`, `secs`.


<a id="res-deconv-tools-cells"></a>
##### Per-cell tool readings

`deconv_tools.cells` · sequencing

Each candidate cell's readings from every tool.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03); [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19).

**Equation (Cell-type composition (deconvolution, cell-type proportions)).** `levels at marker units: beta_i = sum_g f_g mu_{g,i} + e_i, f_g >= 0, sum f_g = 1 (non-negative least squares, jackknife errors); mu_{g,i} = the type's layout x the law (held 1 - eps, bare 1/(1 + D)) once the dictionary is built`

**Equation (Cell-type detection call with false-discovery control (Benjamini-Hochberg q)).** `present if f_g / se_g >= 2 after Benjamini-Hochberg over all types (q <= 0.05): the look-elsewhere correction`

**Equation (Credible interval for small cell fractions (Bayesian posterior near zero)).** `posterior of f_g on the simplex (Dirichlet prior, MCMC); 5-95 % interval bounded at 0`


<a id="res-deconv-tools-goodness-of-fit"></a>
##### Goodness of fit

`deconv_tools.goodness_of_fit` · sequencing

Reduced chi-square of the fit and the residual null test.

**Computed by.** [Deconvolution goodness of fit (residual, unexplained signal)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06).

**Equation (Deconvolution goodness of fit (residual, unexplained signal)).** `chi2/dof of the fitted mixture over marker units; r = P_span r + (I - P_span) r`


<a id="res-deconv-tools-instrument"></a>
##### Calibration line inside the Deconvolver (offset a, gain b)

`deconv_tools.instrument` · sequencing

The laboratory's level scale a + b x level, fitted with the shares at units every reference cell holds alike.

**Computed by.** [Platform calibration line (offset and gain of methylation levels)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07).

**Equation (Platform calibration line (offset and gain of methylation levels)).** `level_read = a + b level_true, a and b fitted on identity-blind units (the balance null channel)`


<a id="res-deconv-tools-laboratory-correction"></a>
##### Laboratory correction in the tools

`deconv_tools.laboratory_correction` · sequencing

The laboratory's term as applied inside the tools' expected levels.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03).


<a id="res-deconv-tools-law-channel"></a>
##### Shares on the law's channels

`deconv_tools.law_channel` · sequencing

Deconvolution with the law's reference levels as channels, beside the atlas's.

**Computed by.** [Methylation-level deconvolution with physics-based reference channels](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13).

**Equation (Methylation-level deconvolution with physics-based reference channels).** `fit channels per cell g: its two molecule tallies (fully held, fully bare molecules per unit) from the MEASURED class maps Q and levels P, solved jointly with the levels; WIRING EDIT (W12): the held and bare channel levels come from the law's level per CpG (AT03: held 1 - T eps(x, L), bare 1/(1 + D_i)) at each cell's classed CpGs, the layout measured`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-deconv-tools-lineages"></a>
##### Lineage shares

`deconv_tools.lineages` · sequencing

Shares of whole lineages (cells that the markers cannot fully separate), each with its error; a lineage can be called when its members cannot.

**Computed by.** [Lineage-level fraction (cell types the reference cannot separate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04).

**Equation (Lineage-level fraction (cell types the reference cannot separate)).** `f_lineage = sum of f_g over types the reference cannot separate (correlated columns)`


<a id="res-deconv-tools-overdispersion"></a>
##### Copy overdispersion phi

`deconv_tools.overdispersion` · sequencing

The run's extra scatter measured from its two random read halves, used in every interval (K24).

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03).


<a id="res-deconv-tools-present"></a>
##### Cells present by the tools

`deconv_tools.present` · sequencing

The cells the tools call present.

**Computed by.** [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02).

**Equation (Cell-type detection call with false-discovery control (Benjamini-Hochberg q)).** `present if f_g / se_g >= 2 after Benjamini-Hochberg over all types (q <= 0.05): the look-elsewhere correction`


<a id="res-deconv-tools-read-origin"></a>
##### Read origin summary

`deconv_tools.read_origin` · sequencing

Molecules confidently assigned (posterior at least 0.95, at least 3 marker CpGs) and molecules unlike any atlas cell.

**Computed by.** [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01); [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02); [Small-share credible interval](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03).


<a id="res-deconv-tools-unknown-cell"></a>
##### Unknown cell (tools)

`deconv_tools.unknown_cell` · sequencing

The reference-free catch-all column in the tools.

**Computed by.** [Unknown cell type (reference-free deconvolution catch-all column)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21).

**Equation (Unknown cell type (reference-free column built from the law's states)).** `level_i = held law level, bare law level or 1/2 per the layout solved in the sample`


<a id="res-direction"></a>
#### Direction of departure toward another cell type

`direction` · arrays · option (extras runner)

Whether the sample's departure points toward another cell type's pattern (extras runner option --dev-direction).


<a id="res-each-cell-standin-null"></a>
#### Stand-in null (in-sample)

`each_cell.standin_null` · sequencing

What a cell that is not there reads at its own unmethylated runs in this sample: the median and spread of the molecule-share fit at up to 24 uncalled cells.

**Computed by.** [Is each called cell needed? Its share at its own unmethylated runs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44).


<a id="res-foreign"></a>
#### Foreign DNA template fit (extras)

`foreign` · sequencing and arrays · option (extras runner)

Whether the sample carries DNA that no atlas cell explains, fitted as a template (J03); an option of the extras runner.

**Computed by.** [Foreign DNA template fit, arrays](HB_4_7_the_array_route_450k_and_epic.md#row-j03).

**Equation (Foreign DNA template fit).** `a non-atlas template's share`

**Also records.** `line`, `n_sites`, `template`.


<a id="res-foreign-called"></a>
##### Foreign DNA called

`foreign.called` · sequencing and arrays · option (extras runner)

True when the template's share is at least 2 SE.

**Computed by.** [Foreign DNA template fit, arrays](HB_4_7_the_array_route_450k_and_epic.md#row-j03).

**Equation (Foreign DNA template fit).** `a non-atlas template's share`


<a id="res-foreign-f"></a>
##### Foreign DNA share

`foreign.f` · sequencing and arrays · option (extras runner)

The template's share.

**Computed by.** [Foreign DNA template fit, arrays](HB_4_7_the_array_route_450k_and_epic.md#row-j03).

**Equation (Foreign DNA template fit).** `a non-atlas template's share`


<a id="res-foreign-se"></a>
##### Its standard error

`foreign.se` · sequencing and arrays · option (extras runner)

Standard error of the share.

**Computed by.** [Foreign DNA template fit, arrays](HB_4_7_the_array_route_450k_and_epic.md#row-j03).

**Equation (Foreign DNA template fit).** `a non-atlas template's share`


<a id="res-identification-compare"></a>
#### Identification side by side

`identification_compare` · sequencing and arrays

Every identification tool's finding for each candidate cell, grouped by evidence family (B39).

**Computed by.** [Identification side by side: every tool's finding for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-identification-compare-cells"></a>
##### Identification side by side

`identification_compare.cells` · sequencing and arrays

Every identification tool's finding for each candidate cell, grouped by evidence family (B39).

**Computed by.** [Identification side by side: every tool's finding for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-identification-prep"></a>
#### Identification preparation (Planck's order, stages 1-3)

`identification_prep` · sequencing

The masks applied to the markers, the calibration line (offset a, gain b) read on the axis CpGs, and the read-half noise, before the call (B31).

**Computed by.** [Identification preparation (masks, calibration line and read-half noise before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31).

**Also records.** `marker_ids`, `markers_used`.


<a id="res-label-check"></a>
#### Label check

`label_check` · sequencing and arrays

The specimen as stated, compared with the cells found in the sample's own data (B09). The label never chooses a route, a tool, a reference or a reader; it is recorded and compared only.

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09).

**Equation (Sample identity / purity check (declared cell type vs measured)).** `the declared cell word against the Deconvolver's top type and family`

**Also records.** `chain_cell`, `specimen`.


<a id="res-label-check-agrees"></a>
##### Label agrees with the cells found

`label_check.agrees` · sequencing and arrays

Whether the stated specimen matches the cells the Deconvolver found (B09).

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09).

**Equation (Sample identity / purity check (declared cell type vs measured)).** `the declared cell word against the Deconvolver's top type and family`


<a id="res-label-check-claimed-cell"></a>
##### Cell named in the label

`label_check.claimed_cell` · sequencing and arrays

The cell the record names.

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09).

**Equation (Sample identity / purity check (declared cell type vs measured)).** `the declared cell word against the Deconvolver's top type and family`


<a id="res-label-check-found"></a>
##### Cells found against the label

`label_check.found` · sequencing and arrays

The cells found, for the label check.

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09).

**Equation (Sample identity / purity check (declared cell type vs measured)).** `the declared cell word against the Deconvolver's top type and family`


<a id="res-mixture-check"></a>
#### Mixture check

`mixture_check` · sequencing

Whether a sample is a mixture of lineage groups, and the readings a mixture cannot support.

**Computed by.** [Mixture check (second lineage above its limit)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26).

**Equation (Mixture check (sorted sample or mixture: second lineage above its limit)).** `mixed if a second lineage group (blood by lineage, others by tissue family) holds more than 0.12 (the sorted maximum 0.112)`

**Also records.** `floor`.


<a id="res-mixture-check-groups"></a>
##### Lineage groups

`mixture_check.groups` · sequencing

Shares by lineage group (blood by lineage, other cells by tissue family).

**Computed by.** [Mixture check (second lineage above its limit)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26).

**Equation (Mixture check (sorted sample or mixture: second lineage above its limit)).** `mixed if a second lineage group (blood by lineage, others by tissue family) holds more than 0.12 (the sorted maximum 0.112)`


<a id="res-mixture-check-mixed"></a>
##### Mixture called

`mixture_check.mixed` · sequencing

True when a second lineage group holds enough share.

**Computed by.** [Mixture check (second lineage above its limit)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26).

**Equation (Mixture check (sorted sample or mixture: second lineage above its limit)).** `mixed if a second lineage group (blood by lineage, others by tissue family) holds more than 0.12 (the sorted maximum 0.112)`


<a id="res-mixture-check-refusal"></a>
##### Mixture refusal

`mixture_check.refusal` · sequencing

The reading a mixture cannot support, with its reason.

**Computed by.** [Mixture check (second lineage above its limit)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26).

**Equation (Mixture check (sorted sample or mixture: second lineage above its limit)).** `mixed if a second lineage group (blood by lineage, others by tissue family) holds more than 0.12 (the sorted maximum 0.112)`


<a id="res-nilc"></a>
#### Array composition by matched combination (extras)

`nilc` · arrays · option (extras runner)

Composition by the constrained internal linear combination (T33); an option of the extras runner on arrays.

**Computed by.** [Array composition (constrained internal linear combination)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33).


<a id="res-trace"></a>
#### Trace blood-cell candidates

`trace` · arrays · option (extras runner)

Blood cells present at trace shares (extras runner option --dev-trace).


<a id="res-kind-reading"></a>
### Readings on IAM's Law


<a id="res-array-clustering"></a>
#### Clustering of departures on the array map

`array_clustering` · arrays

Whether the sample's departures from its expected state gather into patches along the genome more than the reference spread allows, read on the array's sky (R07).

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`

**Also records.** `cells_used`, `expected_state`, `law_value`, `null`.


<a id="res-array-clustering-c"></a>
##### Clustering ratio

`array_clustering.C` · arrays

Variance of the departure averaged over runs of 10 neighboring sites, over what independent sites would give; 1 when departures are scattered.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-c-wide"></a>
##### Clustering ratio, wide runs

`array_clustering.C_wide` · arrays

The same ratio over runs of 100 neighboring sites.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-limit"></a>
##### Clustering limit

`array_clustering.limit` · arrays

The derived upper limit of the ratio for independent sites at this sample's site count; above it, departures cluster.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-limit-wide"></a>
##### Clustering limit, wide runs

`array_clustering.limit_wide` · arrays

The limit for runs of 100 sites.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-neighbor-corr"></a>
##### Neighbor correlation

`array_clustering.neighbor_corr` · arrays

Correlation of the departure between sites 1, 2, 3 and more places apart on the map.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-pixels"></a>
##### Pixels read

`array_clustering.pixels` · arrays

Map pixels the clustering was read on (pile-up pixels left out).

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-run"></a>
##### Run length

`array_clustering.run` · arrays

Sites per run in the clustering ratio.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-run-wide"></a>
##### Wide run length

`array_clustering.run_wide` · arrays

Sites per run in the wide ratio.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-within"></a>
##### Within the limit

`array_clustering.within` · arrays

True when the clustering ratio is at or below its limit.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-clustering-within-wide"></a>
##### Within the wide limit

`array_clustering.within_wide` · arrays

True when the wide ratio is at or below its limit.

**Computed by.** [Spatial clustering of departures (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r07).

**Equation (Spatial clustering of departures (arrays)).** `the departure score (as G01) on array departures`


<a id="res-array-derived"></a>
#### Derived physics in the array readings

`array_derived` · arrays

The law's quantities read from an array sample: its levels carried to the sequencing scale at sites wholly on the law, read as maintenance error and de novo level (R12).

**Computed by.** [Derived physics in the array readings (law levels through the array transfer, pooled sites)](HB_4_7_the_array_route_450k_and_epic.md#row-r12).

**Equation (Derived physics in the array readings (law levels through the array transfer, pooled sites)).** `all derived law values in the array readings via pooled sites and the islands meter`

**Also records.** `expected_state`.


<a id="res-array-distance"></a>
#### Distance from the expected state (arrays)

`array_distance` · arrays

The Fisher-Rao angle between the sample's array levels and its expected state (IAM-Atlas v2.1 in the sample's own shares), against the angle the reference spread alone gives (R10).

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`

**Also records.** `cells_used`, `expected_state`, `sites_read`.


<a id="res-array-distance-angle"></a>
##### Angle to the expected state

`array_distance.angle` · arrays

Root-mean-square Fisher-Rao angle over the sites read.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-distance-held-side"></a>
##### Angle, methylated side

`array_distance.held_side` · arrays

The angle at sites the expected state holds methylated.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-distance-reference-angle"></a>
##### Reference angle

`array_distance.reference_angle` · arrays

The angle the reference spread alone would give (exact mean of the squared angle over the spread); the reading is the angle over it.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-distance-site-groups"></a>
##### Site groups past their limit

`array_distance.site_groups` · arrays

Groups of 10 neighboring sites whose summed squared angle over the reference exceeds chi-square(10), Benjamini-Hochberg 5 %.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-distance-unmethylated-side"></a>
##### Angle, unmethylated side

`array_distance.unmethylated_side` · arrays

The angle at sites the expected state keeps unmethylated.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-distance-whole"></a>
##### Angle over its reference, whole sample

`array_distance.whole` · arrays

The sample's angle over the reference angle; 1 when the sample sits where its expected state and the reference spread put it.

**Computed by.** [Fisher-Rao distance from the expected reference state (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r10).

**Equation (Fisher-Rao distance from the expected reference state (arrays)).** `Fisher-Rao distance (as F01) on arrays`


<a id="res-array-entropy"></a>
#### Entropy on the array

`array_entropy` · arrays

Mean entropy of the sample's array levels over that of its expected state, in bits, with its error (R06).

**Computed by.** [Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06).

**Equation (Normalized methylation entropy at identity CpGs (arrays)).** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: transfer(1 - eps0) ~ 0.9545`

**Also records.** `cells_used`, `expected_state`, `law_value`, `sites`.


<a id="res-array-entropy-mean-h-expected-bits"></a>
##### mean H expected bits

`array_entropy.mean_H_expected_bits` · arrays

mean H(beta) / mean H(e), H in bits; uncertainty over blocks of 10 sites in genome order

**Computed by.** [Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06).

**Equation (Normalized methylation entropy at identity CpGs (arrays)).** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: transfer(1 - eps0) ~ 0.9545`


<a id="res-array-entropy-mean-h-sample-bits"></a>
##### mean H sample bits

`array_entropy.mean_H_sample_bits` · arrays

mean H(beta) / mean H(e), H in bits; uncertainty over blocks of 10 sites in genome order

**Computed by.** [Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06).

**Equation (Normalized methylation entropy at identity CpGs (arrays)).** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: transfer(1 - eps0) ~ 0.9545`


<a id="res-array-entropy-ratio"></a>
##### Entropy ratio on the array

`array_entropy.ratio` · arrays

Mean entropy of the sample's array levels over the mean entropy of its expected state, in bits, with its error over blocks of 10 sites (R06).

**Computed by.** [Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06).

**Equation (Normalized methylation entropy at identity CpGs (arrays)).** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: transfer(1 - eps0) ~ 0.9545`


<a id="res-array-entropy-ratio-se"></a>
##### Entropy ratio's error

`array_entropy.ratio_se` · arrays

Standard error over blocks of 10 sites in genome order.

**Computed by.** [Normalized methylation entropy at identity CpGs (arrays)](HB_4_7_the_array_route_450k_and_epic.md#row-r06).

**Equation (Normalized methylation entropy at identity CpGs (arrays)).** `the entropy ratio on arrays (as E01), reference level from the law through the array transfer: transfer(1 - eps0) ~ 0.9545`


<a id="res-array-law-projection"></a>
#### Angle to the law's predicted state (arrays)

`array_law_projection` · arrays

The Fisher-Rao angle from the sample's array levels to the law's predicted state on the array scale, at sites where the platform's array-law verdict allows (R11).

**Computed by.** [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](HB_4_7_the_array_route_450k_and_epic.md#row-r11).

**Equation (Array readings against IAM's Law (held-site level 1 - eps0, islands, angle to the law)).** `held-site level 1 - eps through each array's line and noise; bare-site level 1/(1 + D(L)) likewise`

**Also records.** `expected_state`.


<a id="res-atlas-e"></a>
#### Methylation entropy against the atlas (extras)

`atlas_e` · arrays · option (extras runner)

The entropy reading of the array route read against IAM-Atlas v2.1 rather than the purified panel; an option of the extras runner.

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).


<a id="res-bare-side"></a>
#### IAM's Law on the unmethylated side

`bare_side` · sequencing

The writer's selection at unmethylated CpGs read on the law: the de novo selectivity D, its drive with looseness, active demethylation (TET)'s share and the held-side amount (D01-D06).

**Computed by.** [Push lost per e-fold of domain looseness (drive slope)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07); [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Writer selectivity (odds against writing an unmethylated site)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02); [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03); [Response of the unmethylated side to domain looseness (kappa)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04); [Active demethylation share (TET share of losses, e)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05).

**Equation (Drive slope against domain looseness).** `d(ATP equivalents per restore)/d ln l_dom = -Q_cell / (M dE/dw at w = 2M) = -0.715`

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Writer selectivity (odds against writing a unmethylated site)).** `ln D(L) = E_law + 1 + n_b + ln((1 - L_ref)/(1 - L)); read per sample through l* = 1/e: ln D = a_b + n_b`

**IAM's Law used.** [LND_AT_LSTAR](../IAMCell_Instrument_Handbook.md#law-lnd-at-lstar). Placed on [the gauge](#gauge) with its [operating range](#band).

**Also records.** `law`, `meter`.


<a id="res-bare-side-d"></a>
##### De novo selectivity D

`bare_side.D` · sequencing

The sample's selectivity of the writer, measured at unmethylated CpGs, against the law's value.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Writer selectivity (odds against writing an unmethylated site)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Writer selectivity (odds against writing a unmethylated site)).** `ln D(L) = E_law + 1 + n_b + ln((1 - L_ref)/(1 - L)); read per sample through l* = 1/e: ln D = a_b + n_b`

**IAM's Law used.** [LND_AT_LSTAR](../IAMCell_Instrument_Handbook.md#law-lnd-at-lstar). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-l"></a>
##### Loose share used

`bare_side.L` · sequencing

The sample's loose share L the unmethylated side reads at.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-bare-bins"></a>
##### Unmethylated-side bins

`bare_side.bare_bins` · sequencing

The selectivity read in bins of domain looseness.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-bare-line"></a>
##### Unmethylated-side line

`bare_side.bare_line` · sequencing

ln D against ln looseness: its slope and intercept, against the law's.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-dilution"></a>
##### Depth dilution of the counted looseness

`bare_side.dilution` · sequencing

The counted looseness calibrated for depth on each side.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-drive-law"></a>
##### The law's drive

`bare_side.drive_law` · sequencing

The drive slope the law gives at this sample's loose share.

**Computed by.** [Push lost per e-fold of domain looseness (drive slope)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07); [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (Drive slope against domain looseness).** `d(ATP equivalents per restore)/d ln l_dom = -Q_cell / (M dE/dw at w = 2M) = -0.715`

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-drive-slope"></a>
##### Drive slope

`bare_side.drive_slope` · sequencing

Push lost per e-fold of looseness, read from the sample.

**Computed by.** [Push lost per e-fold of domain looseness (drive slope)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07); [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (Drive slope against domain looseness).** `d(ATP equivalents per restore)/d ln l_dom = -Q_cell / (M dE/dw at w = 2M) = -0.715`

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-eraser-share"></a>
##### Eraser's share

`bare_side.eraser_share` · sequencing

The share of losses active demethylation (TET) (TET) carries, against the measured 0.864.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Active demethylation share (TET share of losses, e)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Active demethylation (TET) share).** `e = share of bare removal done by the eraser (read backwards from kappa and t)`


<a id="res-bare-side-held-amount-on-law"></a>
##### Held-side amount on the law

`bare_side.held_amount_on_law` · sequencing

The held line's amount, observed over the law's expected losses.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-held-bins"></a>
##### Held-side bins

`bare_side.held_bins` · sequencing

The steady-state maintenance error in bins of domain looseness.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-kappa"></a>
##### Response of the unmethylated side

`bare_side.kappa` · sequencing

The response kappa used for this sample.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Response of the unmethylated side to domain looseness (kappa)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Bare-site response to domain looseness).** `kappa = (1 - e) + t`


<a id="res-bare-side-lnd"></a>
##### ln D

`bare_side.lnD` · sequencing

The selectivity on the log scale, with its error.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-lnd-counting-se"></a>
##### lnD counting se

`bare_side.lnD_counting_se` · sequencing

IAM's Law on the unmethylated side (links 2-3, the writer's selection step through l* = 1/e)

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-lnd-less-nb"></a>
##### lnD less nb

`bare_side.lnD_less_nb` · sequencing

IAM's Law on the unmethylated side (links 2-3, the writer's selection step through l* = 1/e)

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-lnd-less-nb-law"></a>
##### lnD less nb law

`bare_side.lnD_less_nb_law` · sequencing

IAM's Law on the unmethylated side (links 2-3, the writer's selection step through l* = 1/e)

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-n-b"></a>
##### Unmethylated-side amount n_b

`bare_side.n_b` · sequencing

The amount the writer's selection carries at unmethylated CpGs.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-n-h"></a>
##### Held-side amount n_h

`bare_side.n_h` · sequencing

The amount on the methylated side.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-score"></a>
##### De novo reading (unmethylated side)

`bare_side.score` · sequencing

The sample's stray writing at unmethylated CpGs over the law's for this sample; 1 on the law, right of 1 less fidelity (D01).

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (De novo score vs the cell type's reference D (sigma)).** `score = LND_LAW(n_b, L, L_ref) - ln D_sample (positive = more stray writing than the law gives); operating range sqrt(counting se^2 + SD_PERSON_LND_BARE^2)`

**IAM's Law used.** [LND_LAW](../IAMCell_Instrument_Handbook.md#law-lnd-law), [LND_LEVEL](../IAMCell_Instrument_Handbook.md#law-lnd-level), [LND_SHIFT](../IAMCell_Instrument_Handbook.md#law-lnd-shift), [SD_PERSON_LND_BARE](../IAMCell_Instrument_Handbook.md#law-sd-person-lnd-bare). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-bare-side-t"></a>
##### Stray power t

`bare_side.t` · sequencing

How the stray traffic scales with the domain.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Stray-traffic power (t)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Stray-traffic power).** `t: exponent of strays on nearby held losses at fixed looseness`


<a id="res-candidate-witnesses-cells-confirmed"></a>
#### Each cell confirmed

`candidate_witnesses.cells.confirmed` · sequencing

Whether each called cell is confirmed across the evidence families (family 1 holds, an independent family backs it, and it is needed against the sample's own stand-in null).

**Computed by.** [Evidence families: the confirmation rule for each candidate cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38).


<a id="res-each-cell"></a>
#### Each cell scored on IAM's Law

`each_cell` · sequencing

Every called cell's own maintenance and de novo readings inside the mixture, against the law at that cell's own loose share, with its operating range (B16, B17).

**Computed by.** [Law fingerprint per library](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20); [Each cell against the person's own other cells (organ-specific departure)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29); [Shared offset of all cells of one sample (sample-level check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30); [Candidate witnesses (independent evidence for each called cell before its scores are reported)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Also records.** `law_fingerprint_reference`, `meter`, `reference`, `score_first`, `scored_only`, `unmatched_cells`.


<a id="res-each-cell-cells"></a>
##### Per-cell scores

`each_cell.cells` · sequencing

Each cell's readings, ranges and flags.

**Computed by.** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Per-cell de novo methylation rate in a mixture (bare score per cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17); [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20).

**Equation (Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)).** `EM per cell X over molecules at X's unique held runs: P(y) = pi_X prod Bern(y; 1 - eps_X) + (1 - pi_X) sum_o w_o prod Bern(y; level_o,i law); A_X = eps_X / mean_i T_lab eps(x_i, L_X)  (the laboratory's term inside the expectation, on held calls)`

**IAM's Law used.** [A_CONTROL_FREE](../IAMCell_Instrument_Handbook.md#law-a-control-free), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Per-cell de novo methylation rate in a mixture).** `same mixture likelihood at X's unique bare runs with X's rate q_X; B_X = q_X / mean_i 1/(1 + D_i), ln D_i = LND_LEVEL + n_b - n_b ln(x_i / l*)`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Cell-type consistency check (measured cell vs its type's expected profile)).** `d_X = distance of (A_X, B_X) from the type's point in units of its spread`


<a id="res-each-cell-cells-bare"></a>
##### Each cell's stray writing rate

`each_cell.cells.bare` · sequencing



**Computed by.** [Per-cell de novo methylation rate in a mixture (bare score per cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17).

**Equation (Per-cell de novo methylation rate in a mixture).** `same mixture likelihood at X's unique bare runs with X's rate q_X; B_X = q_X / mean_i 1/(1 + D_i), ln D_i = LND_LEVEL + n_b - n_b ln(x_i / l*)`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-each-cell-cells-held"></a>
##### Each cell's maintenance error rate

`each_cell.cells.held` · sequencing



**Computed by.** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16).

**Equation (Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)).** `EM per cell X over molecules at X's unique held runs: P(y) = pi_X prod Bern(y; 1 - eps_X) + (1 - pi_X) sum_o w_o prod Bern(y; level_o,i law); A_X = eps_X / mean_i T_lab eps(x_i, L_X)  (the laboratory's term inside the expectation, on held calls)`

**IAM's Law used.** [A_CONTROL_FREE](../IAMCell_Instrument_Handbook.md#law-a-control-free), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-each-cell-cells-law-fingerprint"></a>
##### Each cell's law fingerprint

`each_cell.cells.law_fingerprint` · sequencing



**Computed by.** [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20).

**Equation (Cell-type consistency check (measured cell vs its type's expected profile)).** `d_X = distance of (A_X, B_X) from the type's point in units of its spread`


<a id="res-each-cell-island-excess"></a>
##### Island excess per cell

`each_cell.island_excess` · sequencing

The sample's mark rate at CpGs every called cell keeps unmethylated, less the expected.

**Computed by.** [Law fingerprint per library](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20).


<a id="res-each-cell-not-detected"></a>
##### Cells not detected for scoring

`each_cell.not_detected` · sequencing

Called cells whose own molecules were too few to score.

**Computed by.** [Law fingerprint per library](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20).


<a id="res-each-cell-separated"></a>
##### Cells separated on the law

`each_cell.separated` · sequencing

Each cell's share of the held losses fitted jointly at all-held CpGs (weighted least squares), giving each cell's own maintenance reading.

**Computed by.** [Law fingerprint per library](HB_3_the_reference_the_atlas_and_everything_t.md#row-at26); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [Cell-type consistency check (law fingerprint check)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20).


<a id="res-each-cell-within-person"></a>
##### Each cell against the person's other cells

`each_cell.within_person` · sequencing

Each cell against the mean of the person's other cells in this sample; the person's sixth cancels (B29).

**Computed by.** [Within-person change between two samples](HB_5_validation.md#row-i01).

**Equation (Within-person change between two samples).** `Delta = later reading - earlier reading of the same person, with both counting bands`


<a id="res-iamrcell"></a>
#### The readings gathered for the report

`iamrcell` · sequencing and arrays

Every reading of the run gathered by family with its value, units and reference, and the gauge's marks.

**Computed by.** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).

**Equation (Gauge uncertainty from the ATP band).** `every law value at DG_ATP = 53.5 and 61.7 kJ/mol`

**Also records.** `platform`, `readings_sha256_12`, `readings_version`.


<a id="res-iamrcell-families"></a>
##### Readings by family

`iamrcell.families` · sequencing and arrays

The gathered readings, grouped by family.

**Computed by.** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).


<a id="res-iamrcell-gathered"></a>
##### Readings gathered

`iamrcell.gathered` · sequencing and arrays

How many readings the run produced.

**Computed by.** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).


<a id="res-iamrcell-gauge"></a>
##### The gauge's marks for this run

`iamrcell.gauge` · sequencing and arrays

M, the floor, the reference hold, the law's steady-state maintenance error, the restore balance, l* and the ATP band.

**Computed by.** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).

**Equation (Work per restore).** `W = 2M (one SAM = two ATP equivalents)`

**Equation (reference maintenance error from M (before eraser)).** `eps_law = 1 / (1 + g/f)`

**IAM's Law used.** [EPS_LAW](../IAMCell_Instrument_Handbook.md#law-eps-law). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Restore-to-loss odds).** `g/f = (W/2) / (1 - (1 - e^-W)/W)`

**IAM's Law used.** [G_OVER_F](../IAMCell_Instrument_Handbook.md#law-g-over-f). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-iamrcell-not-gathered"></a>
##### Readings not gathered

`iamrcell.not_gathered` · sequencing and arrays

Readings the run could not produce, with the reason.

**Computed by.** [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).


<a id="res-law-sphere"></a>
#### The Information Sphere

`law_sphere` · sequencing

The sample read on IAM's Law at every unit of the genome: angle to the law, fidelity, power factor, held-versus-lost balance, hold against the law, kicks held, the efficiency phi and ATP equivalents per restore, whole and by tissue family (F01-F08).

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04); [Split-half reproducibility (noise-corrected)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Per-cell de novo methylation rate in a mixture (bare score per cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17); [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18); [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19); [PMD fraction (loose share L)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14); [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`

**Equation (Split-half reproducibility (noise-corrected)).** `halves = (mean square difference of the two read halves) / (its counting floor)`

**Equation (Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)).** `EM per cell X over molecules at X's unique held runs: P(y) = pi_X prod Bern(y; 1 - eps_X) + (1 - pi_X) sum_o w_o prod Bern(y; level_o,i law); A_X = eps_X / mean_i T_lab eps(x_i, L_X)  (the laboratory's term inside the expectation, on held calls)`

**IAM's Law used.** [A_CONTROL_FREE](../IAMCell_Instrument_Handbook.md#law-a-control-free), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Also records.** `atlas`, `conversion_used`, `counts_file`, `each_cell_status`, `exact_cells`, `html`, `layers_file`, `shares_source`, `shares_used`, `unmatched_cells`, `whole.lab_term`, `writes_conversion`.


<a id="res-law-sphere-bare-side"></a>
##### Sphere on the unmethylated side

`law_sphere.bare_side` · sequencing

The Sphere's readings at unmethylated units.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-chromosomes"></a>
##### Chromosomes read

`law_sphere.chromosomes` · sequencing

Chromosomes the Sphere read.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04); [Split-half reproducibility (noise-corrected)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16).


<a id="res-law-sphere-control-free"></a>
##### Maintenance error rate on the law (control-free)

`law_sphere.control_free` · sequencing

Counted held losses over the law's expected losses in the sample's shares, the laboratory's term on held calls inside the expectation; 1 on the law (C01).

**Equation (Maintenance error rate at methylated CpGs (observed / law)).** `A = sum_u k_u / sum_u o_u T_lab eps(x_u, L)  (the laboratory's term inside the expectation, on held calls),  eps(x, L) = 1 / (1 + exp(E_hold - Q_cell (1 - L) ln(x / l*))), over firm units with x in 0.05-0.30`

**IAM's Law used.** [A_CONTROL_FREE](../IAMCell_Instrument_Handbook.md#law-a-control-free), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Domain intercept).** `l* = 1/e: stationary point of n kT l ln l`

**IAM's Law used.** [E_DOMAIN](../IAMCell_Instrument_Handbook.md#law-e-domain), [N_HELD](../IAMCell_Instrument_Handbook.md#law-n-held), [L_STAR](../IAMCell_Instrument_Handbook.md#law-l-star). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-jobs"></a>
##### Readings by tissue family

`law_sphere.jobs` · sequencing

The Sphere's readings for each family of units (regions, domains), as for the whole (F08).

**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07); [Information Sphere readings per tissue family (Jobs)](HB_4_5_the_information_sphere.md#row-f08).

**Equation (Restore balance of held versus lost (per unit, per tissue job, whole)).** `Q = (1 + lost/held)/3 per unit, per job, whole`

**IAM's Law used.** [Q_CELL](../IAMCell_Instrument_Handbook.md#law-q-cell). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (All Information Sphere readings per tissue family (jobs)).** `every Information Sphere reading repeated for 14 tissue families`


<a id="res-law-sphere-law"></a>
##### The law's values used

`law_sphere.law` · sequencing

M, the law's steady-state maintenance error, E_hold and the floor this run read against.

**Equation (De novo methylation rate at unmethylated CpGs (stray writing)).** `u = 1 / (1 + D(L)) + meter`

**IAM's Law used.** [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Energy budget per write (ATP free energy in kT)).** `M = DG_ATP / (N_A k_B T) = 54,000 / (8.3145 x 310.15)`

**Equation (Error floor (least error one ATP buys)).** `eps_floor = 1 / (1 + e^M)`

**IAM's Law used.** [FLOOR](../IAMCell_Instrument_Handbook.md#law-floor). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-law-e-hold"></a>
##### E_hold

`law_sphere.law.E_hold` · sequencing



**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04); [Split-half reproducibility (noise-corrected)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16).


<a id="res-law-sphere-law-m"></a>
##### M, one ATP in kT

`law_sphere.law.M` · sequencing



**Equation (Energy budget per write (ATP free energy in kT)).** `M = DG_ATP / (N_A k_B T) = 54,000 / (8.3145 x 310.15)`


<a id="res-law-sphere-law-eps-law"></a>
##### The law's steady-state maintenance error

`law_sphere.law.eps_law` · sequencing



**Equation (reference maintenance error from M (before eraser)).** `eps_law = 1 / (1 + g/f)`

**IAM's Law used.** [EPS_LAW](../IAMCell_Instrument_Handbook.md#law-eps-law). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-law-floor"></a>
##### The floor

`law_sphere.law.floor` · sequencing



**Equation (Error floor (least error one ATP buys)).** `eps_floor = 1 / (1 + e^M)`

**IAM's Law used.** [FLOOR](../IAMCell_Instrument_Handbook.md#law-floor). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-layers"></a>
##### Per-unit layers

`law_sphere.layers` · sequencing

The Sphere's per-unit layers, stored in the run's sphere file.

**Computed by.** [Hold alarm (steady-state maintenance error vs reference, in sigma)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08); [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).

**Equation (Hold alarm (steady-state maintenance error vs reference, in sigma)).** `z = (ln eps_read - ln eps_ref) / its jackknife se`

**Equation (Restore balance of held versus lost (per unit, per tissue job, whole)).** `Q = (1 + lost/held)/3 per unit, per job, whole`

**IAM's Law used.** [Q_CELL](../IAMCell_Instrument_Handbook.md#law-q-cell). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-layers-alarm-law"></a>
##### Alarm over the counting floor (per unit)

`law_sphere.layers.alarm_law` · sequencing

The angle to the law over the angle counting noise alone gives; about 1 on the law (F03).

**Computed by.** [Hold alarm (steady-state maintenance error vs reference, in sigma)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08); [Angle to the law's predicted state, and its alarm over the counting floor](HB_4_5_the_information_sphere.md#row-f03).

**Equation (Hold alarm (steady-state maintenance error vs reference, in sigma)).** `z = (ln eps_read - ln eps_ref) / its jackknife se`


<a id="res-law-sphere-layers-angle-atlas"></a>
##### Angle to the atlas (per unit)

`law_sphere.layers.angle_atlas` · sequencing

Fisher-Rao angle from the sample to the atlas's level (F06).

**Computed by.** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](HB_4_5_the_information_sphere.md#row-f06); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere.md#row-f01).


<a id="res-law-sphere-layers-angle-law"></a>
##### Angle to the law (per unit)

`law_sphere.layers.angle_law` · sequencing

Fisher-Rao angle from the sample to the law's predicted level (F03).

**Computed by.** [Angle to the law's predicted state, and its alarm over the counting floor](HB_4_5_the_information_sphere.md#row-f03).


<a id="res-law-sphere-layers-angle-law-atlas"></a>
##### Angle between law and atlas (per unit)

`law_sphere.layers.angle_law_atlas` · sequencing

How far the atlas's level sits from the law's (F06).

**Computed by.** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](HB_4_5_the_information_sphere.md#row-f06).


<a id="res-law-sphere-layers-coins-per-restore"></a>
##### ATP equivalents per restore (per unit)

`law_sphere.layers.coins_per_restore` · sequencing

ATP equivalents the sample's hold implies per restore.

**Computed by.** [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04); [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-layers-fidelity-law"></a>
##### State fidelity to the law (per unit)

`law_sphere.layers.fidelity_law` · sequencing

cos^2 of the angle: 1 on the law (F04).

**Computed by.** [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04).


<a id="res-law-sphere-layers-held-lost-balance"></a>
##### Held-versus-lost balance (per unit)

`law_sphere.layers.held_lost_balance` · sequencing

The restore balance (1 + lost/held)/3 the sample shows (F07).

**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).

**Equation (Restore balance of held versus lost (per unit, per tissue job, whole)).** `Q = (1 + lost/held)/3 per unit, per job, whole`

**IAM's Law used.** [Q_CELL](../IAMCell_Instrument_Handbook.md#law-q-cell). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-layers-held-lost-balance-law"></a>
##### The law's balance (per unit)

`law_sphere.layers.held_lost_balance_law` · sequencing

The balance the law expects at that unit (F07).

**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).


<a id="res-law-sphere-layers-hold-vs-law"></a>
##### Hold against the law (per unit)

`law_sphere.layers.hold_vs_law` · sequencing

The unit's maintenance error over the law's expectation, the laboratory's term inside the expectation; 1 on the law (C01).

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Information Sphere readings per tissue family (Jobs)](HB_4_5_the_information_sphere.md#row-f08).


<a id="res-law-sphere-layers-hold-vs-law-raw"></a>
##### Hold against the law before the term (per unit)

`law_sphere.layers.hold_vs_law_raw` · sequencing

The same ratio without the laboratory's term.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-layers-kicks-held"></a>
##### Kicks held (per unit)

`law_sphere.layers.kicks_held` · sequencing

Retention energy the sample's steady-state maintenance error implies, in k_BT (E_hold at the law).

**Computed by.** [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04).


<a id="res-law-sphere-layers-phi"></a>
##### Efficiency phi (per unit)

`law_sphere.layers.phi` · sequencing

The share of each ATP kept as hold, E/M (0.146 on the law).

**Computed by.** [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04); [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-layers-power-factor"></a>
##### Power factor (per unit)

`law_sphere.layers.power_factor` · sequencing

Overlap with the law's predicted state, the Bhattacharyya coefficient; 1 on the law (F05).

**Computed by.** [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](HB_4_5_the_information_sphere.md#row-f05).


<a id="res-law-sphere-retention-energy"></a>
##### Retention energy per pixel

`law_sphere.retention_energy` · sequencing

Retention energy per methylated CpG, pixel by pixel, in k_BT (E_hold on the law).

**Computed by.** [Retention energy per CpG (map, kT)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20).

**Equation (Retention energy per CpG (map, kT)).** `E_u = kT ln((1 - eps_u)/eps_u) at every unit u, with its counting band`


<a id="res-law-sphere-whole"></a>
##### Whole-sample Sphere readings

`law_sphere.whole` · sequencing

Every Sphere reading over all units together.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04); [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Thermodynamic efficiency of the methylation hold (phi)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05); [ATP cost per restore (ATP equivalents paid per mark restored)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06); [Hold alarm (steady-state maintenance error vs reference, in sigma)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08); [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere.md#row-f01); [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04); [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](HB_4_5_the_information_sphere.md#row-f05); [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](HB_4_5_the_information_sphere.md#row-f06); [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`

**Equation (Split-half reproducibility (noise-corrected)).** `halves = (mean square difference of the two read halves) / (its counting floor)`

**Equation (Retention energy per methylated CpG).** `E_hold,read = kT ln((1 - eps)/eps)`

**IAM's Law used.** [E_OF_EPS](../IAMCell_Instrument_Handbook.md#law-e-of-eps). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-alarm-law"></a>
##### Alarm over the counting floor

`law_sphere.whole.alarm_law` · sequencing

The angle to the law over the counting floor's angle; the hold alarm.

**Computed by.** [Hold alarm (steady-state maintenance error vs reference, in sigma)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08); [Angle to the law's predicted state, and its alarm over the counting floor](HB_4_5_the_information_sphere.md#row-f03); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Hold alarm (steady-state maintenance error vs reference, in sigma)).** `z = (ln eps_read - ln eps_ref) / its jackknife se`


<a id="res-law-sphere-whole-angle-atlas-rms"></a>
##### Angle to the atlas (rms)

`law_sphere.whole.angle_atlas_rms` · sequencing



**Computed by.** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere.md#row-f01); [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](HB_4_5_the_information_sphere.md#row-f06); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Fisher-Rao distance from the expected reference state (vs depth-matched expectation)).** `theta = arccos sum_i sqrt(p_i q_i) (Fisher-Rao), rms over units, over its expected value at this depth`

**Equation (Angle to the reference atlas; angle between law and atlas).** `theta to the reference atlas; theta between the law's state and the atlas's`


<a id="res-law-sphere-whole-angle-law-atlas-rms"></a>
##### Angle between law and atlas (rms)

`law_sphere.whole.angle_law_atlas_rms` · sequencing



**Computed by.** [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](HB_4_5_the_information_sphere.md#row-f06); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Angle to the reference atlas; angle between law and atlas).** `theta to the reference atlas; theta between the law's state and the atlas's`


<a id="res-law-sphere-whole-angle-law-rms"></a>
##### Angle to the law (rms)

`law_sphere.whole.angle_law_rms` · sequencing



**Computed by.** [Angle to the law's predicted state, and its alarm over the counting floor](HB_4_5_the_information_sphere.md#row-f03); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).


<a id="res-law-sphere-whole-coins-per-restore"></a>
##### ATP equivalents per restore

`law_sphere.whole.coins_per_restore` · sequencing



**Computed by.** [ATP cost per restore (ATP equivalents paid per mark restored)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (ATP cost per restore (energy per error correction)).** `c such that eps(c M) = eps_read (inverse of the slow-write rule)`

**IAM's Law used.** [COINS_OF_PUSH](../IAMCell_Instrument_Handbook.md#law-coins-of-push), [ODDS_OF_PUSH](../IAMCell_Instrument_Handbook.md#law-odds-of-push). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-fidelity-law"></a>
##### State fidelity to the law

`law_sphere.whole.fidelity_law` · sequencing



**Computed by.** [State fidelity to the law (cos^2)](HB_4_5_the_information_sphere.md#row-f04); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (State fidelity to the law (cos^2)).** `F = cos^2 theta_law`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-floor-rms"></a>
##### Counting floor angle (rms)

`law_sphere.whole.floor_rms` · sequencing



**Computed by.** [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere.md#row-f01); [Angle to the law's predicted state, and its alarm over the counting floor](HB_4_5_the_information_sphere.md#row-f03).

**Equation (Fisher-Rao distance from the expected reference state (vs depth-matched expectation)).** `theta = arccos sum_i sqrt(p_i q_i) (Fisher-Rao), rms over units, over its expected value at this depth`


<a id="res-law-sphere-whole-halves"></a>
##### Read halves agreement

`law_sphere.whole.halves` · sequencing

Overdispersion from the two random read halves.

**Computed by.** [Split-half reproducibility (noise-corrected)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Copy overdispersion (read-half phi)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).


<a id="res-law-sphere-whole-held-err"></a>
##### Steady-state maintenance error (Sphere)

`law_sphere.whole.held_err` · sequencing



**Computed by.** [Maintenance error rate (raw), interior lone losses on held reads](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).


<a id="res-law-sphere-whole-held-losses-counted"></a>
##### Held losses counted

`law_sphere.whole.held_losses_counted` · sequencing



**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-whole-held-losses-expected"></a>
##### Held losses expected by the law

`law_sphere.whole.held_losses_expected` · sequencing



**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-whole-held-lost-balance"></a>
##### Restore balance (held against lost)

`law_sphere.whole.held_lost_balance` · sequencing

The sample's balance (1 + lost/held)/3, whole sample.

**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).

**Equation (Restore balance of held versus lost (per unit, per tissue job, whole)).** `Q = (1 + lost/held)/3 per unit, per job, whole`

**IAM's Law used.** [Q_CELL](../IAMCell_Instrument_Handbook.md#law-q-cell). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-held-lost-balance-law"></a>
##### The law's restore balance

`law_sphere.whole.held_lost_balance_law` · sequencing



**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).

**Equation (Restore-to-loss odds).** `g/f = (W/2) / (1 - (1 - e^-W)/W)`

**IAM's Law used.** [G_OVER_F](../IAMCell_Instrument_Handbook.md#law-g-over-f). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (The cell's restore balance).** `Q_cell = (1 + f/g) / 3`

**IAM's Law used.** [Q_CELL](../IAMCell_Instrument_Handbook.md#law-q-cell). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-held-lost-balance-se"></a>
##### Its standard error

`law_sphere.whole.held_lost_balance_se` · sequencing



**Computed by.** [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](HB_4_5_the_information_sphere.md#row-f07).


<a id="res-law-sphere-whole-hold-vs-law"></a>
##### Hold against the law, whole sample

`law_sphere.whole.hold_vs_law` · sequencing

Counted over expected held losses, laboratory term on held calls: the source of the maintenance error rate.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Information Sphere readings per tissue family (Jobs)](HB_4_5_the_information_sphere.md#row-f08).


<a id="res-law-sphere-whole-hold-vs-law-all-molecules"></a>
##### Hold against the law, all molecules

`law_sphere.whole.hold_vs_law_all_molecules` · sequencing

The same on every molecule, beside the held-only reading.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-whole-hold-vs-law-raw"></a>
##### Hold against the law before the term

`law_sphere.whole.hold_vs_law_raw` · sequencing



**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).


<a id="res-law-sphere-whole-hold-vs-law-se"></a>
##### Its standard error

`law_sphere.whole.hold_vs_law_se` · sequencing



**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-law-sphere-whole-kicks-held"></a>
##### Retention energy (kicks held), kT

`law_sphere.whole.kicks_held` · sequencing



**Computed by.** [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Retention energy per methylated CpG).** `E_hold,read = kT ln((1 - eps)/eps)`

**IAM's Law used.** [E_OF_EPS](../IAMCell_Instrument_Handbook.md#law-e-of-eps). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (reference retention energy).** `E_hold = ln(g/f)`

**IAM's Law used.** [E_HOLD](../IAMCell_Instrument_Handbook.md#law-e-hold). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-phi"></a>
##### Efficiency phi

`law_sphere.whole.phi` · sequencing

The share of each ATP kept as hold.

**Computed by.** [Thermodynamic efficiency of the methylation hold (phi)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Thermodynamic efficiency (share of ATP kept as hold)).** `phi = E_hold / M`

**IAM's Law used.** [PHI_OF_ODDS](../IAMCell_Instrument_Handbook.md#law-phi-of-odds). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-law-sphere-whole-power-factor"></a>
##### Power factor

`law_sphere.whole.power_factor` · sequencing



**Computed by.** [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](HB_4_5_the_information_sphere.md#row-f05); [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25).

**Equation (Bhattacharyya coefficient (power-factor reading)).** `PF = cos theta_law (Bhattacharyya coefficient)`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-maintenance"></a>
#### Maintenance error rate (whole sample)

`maintenance` · sequencing

Steady-state maintenance errors over the law's expectation for this mixture, each cell at its own layout; 1 on the law, right of 1 less fidelity (C01).

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [M-bias / read-end damage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08); [Maintenance error rate (raw), interior lone losses on held reads](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02); [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04).

**Equation (Bisulfite non-conversion rate (CpH, lambda spike-in)).** `conv_fail = methylated calls at CpH / CpH calls (or at the lambda spike-in)`

**Equation (Sequencing T>C error rate).** `tc_err = T>C base-call error per read position`

**Equation (Library false-call floor at CpG islands no reference cell methylates (in-sample conversion control)).** `u_islands = methylated calls / calls at islands no reference type methylates; slope 1.01 on the meter, intercept 0.0001 (PHY-093)`

**Also records.** `ceiling`, `cell`, `count.coupling_pairs`, `count.gain_opp`, `count.held_opp`, `count.loss_dispersion_molecules`, `count.mol_n`, `count.tiles`, `count_note`, `dropped`, `firm_units`, `floor`, `held_chances_counted`, `input`, `laboratory_term`, `law_calibration`, `loose_share`, `person_width_ln`, `reading`, `refusal_code`, `scope`, `state`.


<a id="res-maintenance-count"></a>
##### Molecule counts behind the maintenance reading

`maintenance.count` · sequencing

1 = IAM's Law for this mixture of cells, each at its own layout; right of 1 = more steady-state maintenance errors than the law gives; a reading beyond the operating range is an exceedance to monitor and re-check maintenance error rate

**Computed by.** [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [M-bias / read-end damage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08); [Maintenance error rate (raw), interior lone losses on held reads](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02); [Loss over-dispersion across molecules](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10); [Co-methylation loss between neighboring CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11).

**Equation (Bisulfite non-conversion rate (CpH, lambda spike-in)).** `conv_fail = methylated calls at CpH / CpH calls (or at the lambda spike-in)`

**Equation (Sequencing T>C error rate).** `tc_err = T>C base-call error per read position`

**Equation (M-bias / read-end damage).** `end_damage = lone-loss rate 1-2 calls from a molecule end minus that 4-6 calls in`


<a id="res-maintenance-count-conv-fail"></a>
##### Non-conversion rate (CpH)

`maintenance.count.conv_fail` · sequencing

Methylated calls at genomic CHH/CHG cytosines.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05).


<a id="res-maintenance-count-conv-fail-lambda"></a>
##### Non-conversion on the lambda spike-in

`maintenance.count.conv_fail_lambda` · sequencing

Where present.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05).


<a id="res-maintenance-count-coupling"></a>
##### Coupling of neighboring losses

`maintenance.count.coupling` · sequencing

Pairs of neighboring CpGs lost together over independence; 1 independent.

**Computed by.** [Co-methylation loss between neighboring CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11).

**Equation (Co-methylation loss between neighboring CpGs).** `coupling = P(both neighbors lost) / P(lost)^2 on held molecules`


<a id="res-maintenance-count-coupling-err-share"></a>
##### Coupled share of losses

`maintenance.count.coupling_err_share` · sequencing

The share of losses that sit in coupled pairs.

**Computed by.** [Co-methylation loss between neighboring CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11).


<a id="res-maintenance-count-coupling-pair-share"></a>
##### Coupled pair share

`maintenance.count.coupling_pair_share` · sequencing

Coupled pairs over all neighboring pairs read.

**Computed by.** [Co-methylation loss between neighboring CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11).


<a id="res-maintenance-count-end-damage"></a>
##### Molecule-end damage

`maintenance.count.end_damage` · sequencing

Lone-loss rate near molecule ends less the rate inside; above 0.002 a noisy meter.

**Computed by.** [M-bias / read-end damage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08).

**Equation (M-bias / read-end damage).** `end_damage = lone-loss rate 1-2 calls from a molecule end minus that 4-6 calls in`


<a id="res-maintenance-count-gain-err"></a>
##### Gains at unmethylated sites (measured)

`maintenance.count.gain_err` · sequencing

Lone gains on unmethylated molecules over their chances.

**Computed by.** [Stray writing rate at unmethylated CpGs (1/(1+D))](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01).


<a id="res-maintenance-count-held-by-distance"></a>
##### Steady-state maintenance error by CpG distance

`maintenance.count.held_by_distance` · sequencing

Steady-state maintenance error by distance to the neighboring CpG.

**Computed by.** [Steady-state maintenance error by molecule length and by CpG distance](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09).


<a id="res-maintenance-count-held-by-length"></a>
##### Steady-state maintenance error by molecule length

`maintenance.count.held_by_length` · sequencing

Steady-state maintenance error in molecule-length classes (molecule readers).

**Computed by.** [Steady-state maintenance error by molecule length and by CpG distance](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09).


<a id="res-maintenance-count-held-e-call"></a>
##### Steady-state maintenance error per call

`maintenance.count.held_e_call` · sequencing

Losses per held call, all calls.

**Computed by.** [Maintenance error rate (raw), interior lone losses on held reads](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02).


<a id="res-maintenance-count-held-err"></a>
##### Steady-state maintenance error per site (measured)

`maintenance.count.held_err` · sequencing

Interior lone losses on held molecules over held chances.

**Computed by.** [Maintenance error rate (raw), interior lone losses on held reads](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02).

**Equation (Maintenance error rate (raw), interior lone losses on held reads).** `eps = sum isolated losses / sum opportunities on held molecules (>= 80 % methylated, both neighbors marked)`


<a id="res-maintenance-count-held-err-by-tile-call"></a>
##### Steady-state maintenance error by tile call

`maintenance.count.held_err_by_tile_call` · sequencing

Steady-state maintenance error in each tile class.

**Computed by.** [Error in firm vs loose (intermediate) tiles](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13).


<a id="res-maintenance-count-held-err-firm-tiles"></a>
##### Steady-state maintenance error, firm tiles

`maintenance.count.held_err_firm_tiles` · sequencing

Steady-state maintenance error in tiles below l* (firm).

**Computed by.** [Error in firm vs loose (intermediate) tiles](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13).


<a id="res-maintenance-count-held-err-length"></a>
##### Steady-state maintenance error, length bias removed

`maintenance.count.held_err_length` · sequencing

Steady-state maintenance error with the length composition held fixed.

**Computed by.** [Steady-state maintenance error by molecule length and by CpG distance](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09).


<a id="res-maintenance-count-held-err-loose-tiles"></a>
##### Steady-state maintenance error, loose tiles

`maintenance.count.held_err_loose_tiles` · sequencing

Steady-state maintenance error in tiles above l* (loose).

**Computed by.** [Error in firm vs loose (intermediate) tiles](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13).


<a id="res-maintenance-count-loose-share"></a>
##### Loose share L (counted)

`maintenance.count.loose_share` · sequencing

The share of the sample's region in loose domains, counted from its own molecules.

**Computed by.** [PMD fraction (loose share L)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14).


<a id="res-maintenance-count-loss-dispersion"></a>
##### Loss overdispersion across molecules

`maintenance.count.loss_dispersion` · sequencing

Variance of losses per molecule over the binomial's; 1 when losses fall independently.

**Computed by.** [Loss over-dispersion across molecules](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10).

**Equation (Loss over-dispersion across molecules).** `D = var(losses per molecule) / binomial var`


<a id="res-maintenance-count-loss-run-excess-2"></a>
##### Excess of runs of 2

`maintenance.count.loss_run_excess_2` · sequencing



**Computed by.** [Run lengths of consecutive losses (processive vs distributive)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12).


<a id="res-maintenance-count-loss-run-excess-3"></a>
##### Excess of runs of 3 or more

`maintenance.count.loss_run_excess_3` · sequencing



**Computed by.** [Run lengths of consecutive losses (processive vs distributive)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12).


<a id="res-maintenance-count-loss-run-ratio"></a>
##### Loss-run ratio

`maintenance.count.loss_run_ratio` · sequencing

Runs of two or more over independence: processive (above 1) or distributive loss.

**Computed by.** [Run lengths of consecutive losses (processive vs distributive)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12).


<a id="res-maintenance-count-loss-runs"></a>
##### Loss runs counted

`maintenance.count.loss_runs` · sequencing

Runs of consecutive losses on one molecule, by length.

**Computed by.** [Run lengths of consecutive losses (processive vs distributive)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12).


<a id="res-maintenance-count-meter"></a>
##### The run's false-call meter

`maintenance.count.meter` · sequencing

Conversion failure plus miscalls: the false marks the counter removes.

**Computed by.** [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-count-tc-err"></a>
##### Sequencer T>C miscall rate

`maintenance.count.tc_err` · sequencing

At reference A/T bases.

**Computed by.** [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06).

**Equation (Sequencing T>C error rate).** `tc_err = T>C base-call error per read position`


<a id="res-maintenance-count-tile-line-n"></a>
##### Held slope n_h (tiles)

`maintenance.count.tile_line_n` · sequencing

How strongly domain looseness costs the cell its hold: firm and loose tile counts behind the held slope.

**Computed by.** [Error in firm vs loose (intermediate) tiles](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13); [Push lost per e-fold of domain looseness (drive slope)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07).


<a id="res-maintenance-count-tile-p10"></a>
##### Tile held-error 10th percentile

`maintenance.count.tile_p10` · sequencing

The 10th percentile of steady-state maintenance error across tiles (the shape check's input, recorded).

**Computed by.** [Error in firm vs loose (intermediate) tiles](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13).


<a id="res-maintenance-held-err"></a>
##### Steady-state maintenance error

`maintenance.held_err` · sequencing

The measured steady-state maintenance error per site.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).

**Equation (Maintenance error rate (raw), interior lone losses on held reads).** `eps = sum isolated losses / sum opportunities on held molecules (>= 80 % methylated, both neighbors marked)`


<a id="res-maintenance-held-errors-counted"></a>
##### Steady-state maintenance errors counted

`maintenance.held_errors_counted` · sequencing

Isolated losses counted at held CpGs.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-law-expected-held-error"></a>
##### The law's expected steady-state maintenance error

`maintenance.law_expected_held_error` · sequencing

The steady-state maintenance error the law expects at this sample's layout.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-maintenance-error-rate"></a>
##### Maintenance error rate on IAM's Law

`maintenance.maintenance_error_rate` · sequencing

Counted held losses over the law's expected losses in the counter's exact expectation; 1 on the law, right of 1 less fidelity.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).

**Equation (Maintenance error rate at methylated CpGs (observed / law)).** `A = sum_u k_u / sum_u o_u T_lab eps(x_u, L)  (the laboratory's term inside the expectation, on held calls),  eps(x, L) = 1 / (1 + exp(E_hold - Q_cell (1 - L) ln(x / l*))), over firm units with x in 0.05-0.30`

**IAM's Law used.** [A_CONTROL_FREE](../IAMCell_Instrument_Handbook.md#law-a-control-free), [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-maintenance-maintenance-error-rate-se"></a>
##### Its standard error

`maintenance.maintenance_error_rate_se` · sequencing

Counting error of the reading, with the run's overdispersion.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01).


<a id="res-maintenance-measured-held-error"></a>
##### Measured steady-state maintenance error

`maintenance.measured_held_error` · sequencing

Held losses over held chances.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-mixture"></a>
##### Mixture check for maintenance

`maintenance.mixture` · sequencing

Whether the sample holds a second lineage group large enough to need the mixture reading.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-operating-halfwidth-ln"></a>
##### Operating range half-width

`maintenance.operating_halfwidth_ln` · sequencing

2 sqrt(SE^2 + W^2) in ln around 1.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-operating-range"></a>
##### Operating range

`maintenance.operating_range` · sequencing

The range around 1 within which the reading is in normal operation.

**Computed by.** [Maintenance error rate at methylated CpGs (observed over the law)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01); [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](HB_5_validation.md#row-h10).


<a id="res-maintenance-per-cell"></a>
##### Per cell

`maintenance.per_cell` · sequencing

The reading for each cell's own layout.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-se-ln"></a>
##### Error on the log scale

`maintenance.se_ln` · sequencing

The reading's standard error in ln.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-single-layout-reading"></a>
##### Single-layout reading

`maintenance.single_layout_reading` · sequencing

The same reading at one layout for the whole sample, beside the mixture form.

**Computed by.** [Bisulfite non-conversion rate (CpH, lambda spike-in)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).


<a id="res-maintenance-sites"></a>
##### Sites behind the maintenance reading

`maintenance.sites` · sequencing

1 = IAM's Law for this mixture of cells, each at its own layout; right of 1 = more steady-state maintenance errors than the law gives; a reading beyond the operating range is an exceedance to monitor and re-check maintenance error rate

**Computed by.** [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Mitotic clock (epiTOC2) gain and loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16).

**Equation (Library false-call floor at CpG islands no reference cell methylates (in-sample conversion control)).** `u_islands = methylated calls / calls at islands no reference type methylates; slope 1.01 on the meter, intercept 0.0001 (PHY-093)`

**Equation (Mitotic clock (epiTOC2) gain and loss).** `held and gain errors at the 163 epiTOC2 CpGs +/- 25`

**Equation (Late- vs early-replication hypomethylation).** `eps_late / eps_early by Repli-seq timing (and by family)`


<a id="res-maintenance-sites-epitoc2"></a>
##### Mitotic clock sites (epiTOC2): gains and losses

`maintenance.sites.epitoc2` · sequencing

Gains at the clock's islands (on the atlas scale) and losses: the writer's errors made heritable, counted where the mitotic clock ticks.

**Computed by.** [Mitotic clock (epiTOC2) gain and loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16).

**Equation (Mitotic clock (epiTOC2) gain and loss).** `held and gain errors at the 163 epiTOC2 CpGs +/- 25`


<a id="res-maintenance-sites-islands"></a>
##### Islands steady-state maintenance error and gain (islands meter)

`maintenance.sites.islands` · sequencing

False marks at islands every cell keeps unmethylated: the library's false-call floor.

**Computed by.** [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07).

**Equation (Library false-call floor at CpG islands no reference cell methylates (in-sample conversion control)).** `u_islands = methylated calls / calls at islands no reference type methylates; slope 1.01 on the meter, intercept 0.0001 (PHY-093)`


<a id="res-maintenance-sites-timing"></a>
##### Copy timing: early against late replicating

`maintenance.sites.timing` · sequencing

Steady-state maintenance error and gains in early and late replicating domains.

**Computed by.** [Late- vs early-replication hypomethylation](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17).


<a id="res-maintenance-sites-timing-by-family"></a>
##### Copy timing by tissue family

`maintenance.sites.timing_by_family` · sequencing

The same per tissue family; a summary line, the plasma answer is per cell.

**Computed by.** [Late- vs early-replication hypomethylation](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17).


<a id="res-maintenance-in-mixture"></a>
#### Whole-sample maintenance in a mixture

`maintenance_in_mixture` · sequencing

Observed steady-state maintenance error over the law in the sample's shares, every cell at its own loose share (C18).

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`

**Also records.** `ceiling`, `floor`, `held_chances`, `laboratory_term`, `person_width_ln`, `reading`, `scope`, `state`.


<a id="res-maintenance-in-mixture-beside"></a>
##### Whole-sample maintenance in a mixture

`maintenance_in_mixture.beside` · sequencing

The mixture's observed maintenance error over the law in the sample's shares (C18).

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-each-cell"></a>
##### Each cell's part

`maintenance_in_mixture.each_cell` · sequencing

Each cell's contribution to the expected steady-state maintenance error.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-held-error"></a>
##### Steady-state maintenance error (mixture)

`maintenance_in_mixture.held_error` · sequencing

Measured steady-state maintenance error in the mixture.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-law-held-error"></a>
##### The law's steady-state maintenance error (mixture)

`maintenance_in_mixture.law_held_error` · sequencing

The steady-state maintenance error the law expects for this mixture.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-maintenance-error-rate"></a>
##### Maintenance error rate (mixture)

`maintenance_in_mixture.maintenance_error_rate` · sequencing

Measured over the law's expectation.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-maintenance-error-rate-se"></a>
##### Its standard error

`maintenance_in_mixture.maintenance_error_rate_se` · sequencing

Counting error of the mixture reading.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-operating-halfwidth-ln"></a>
##### Operating range half-width (mixture)

`maintenance_in_mixture.operating_halfwidth_ln` · sequencing

2 sqrt(SE^2 + W^2) in ln.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-maintenance-in-mixture-operating-range"></a>
##### Operating range (mixture)

`maintenance_in_mixture.operating_range` · sequencing

The range around 1.

**Computed by.** [Whole-sample maintenance error in a mixture](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18).

**Equation (Whole-sample maintenance error in a mixture).** `A_mix = eps_sample / sum_g f_g eps_g(law)`


<a id="res-metaa-atlas"></a>
#### Methylation entropy against the atlas (arrays)

`metaa_atlas` · arrays · option (extras runner)

The entropy reading A at the cell's identity sites, read against IAM-Atlas v2.1 with the same-run tare (E01, E04).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).

**Also records.** `cell`, `flag`, `law_calibration`, `n_identity_sites`, `n_sites`, `reading`, `specimen`, `state`.


<a id="res-metaa-atlas-a"></a>
##### Methylation entropy against the atlas

`metaa_atlas.A` · arrays · option (extras runner)

The entropy reading A against IAM-Atlas v2.1 (array route).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).


<a id="res-metaa-atlas-h-ref-atlas"></a>
##### H ref atlas

`metaa_atlas.H_ref_atlas` · arrays · option (extras runner)

Methylation entropy reading against IAM-Atlas v2.1

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).


<a id="res-metaa-atlas-levels-at-identity"></a>
##### Levels at identity sites

`metaa_atlas.levels_at_identity` · arrays · option (extras runner)

The sample's levels at the cell's identity sites.

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).


<a id="res-metaa-atlas-selftare"></a>
##### Methylation entropy self-tare

`metaa_atlas.selftare` · arrays · option (extras runner)

The same-run tare applied to Methylation entropy reading.

**Computed by.** [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](HB_4_7_the_array_route_450k_and_epic.md#row-r13).


<a id="res-metaa-atlas-shift-per-1pct-loss"></a>
##### Sensitivity per 1 % loss

`metaa_atlas.shift_per_1pct_loss` · arrays · option (extras runner)

How far A moves per 1 % methylation loss (E04).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).


<a id="res-metaa-atlas-values"></a>
##### Methylation entropy values

`metaa_atlas.values` · arrays · option (extras runner)

The entropy values behind A.

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).


<a id="res-methylation-entropy"></a>
#### Methylation entropy on the law

`methylation_entropy` · sequencing and arrays

The sample's entropy over the law's reference entropy, CpG by CpG at the sample's layout; 1 on the law, the full surface at the ceiling (E01-E05).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Methylation entropy ratio by genomic compartment](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02); [Distance to maximum entropy (headroom)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04); [Island and PMD regions (entropy, level change)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Equation (Entropy by genomic compartment (identity, islands, domains, rest)).** `the entropy ratio by compartment: identity, islands, domains, rest`

**Equation (Distance to maximum entropy (headroom)).** `headroom = (H_max - H_read) / (H_max - H_ref), H_max = 1 bit per site`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Also records.** `atlas`, `field_names`, `gauge`, `law`, `reading`, `replaced`, `retired_from_bundle`, `rules`, `shares_used`, `unmatched_cells`.


<a id="res-methylation-entropy-beside"></a>
##### Entropy readings beside

`methylation_entropy.beside` · sequencing

The other entropy readings of the run (compartments, headroom, sensitivity) (E02-E04).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Methylation entropy ratio by genomic compartment](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02); [Distance to maximum entropy (headroom)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03).


<a id="res-methylation-entropy-by-compartment"></a>
##### Entropy by compartment

`methylation_entropy.by_compartment` · sequencing

The entropy ratio by genomic compartment (E02).

**Computed by.** [Methylation entropy ratio by genomic compartment](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02); [Island and PMD regions (entropy, level change)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05).

**Equation (Entropy by genomic compartment (identity, islands, domains, rest)).** `the entropy ratio by compartment: identity, islands, domains, rest`

**Equation (Island and PMD regions (entropy, level change)).** `entropy and level change at islands and at partially methylated domains`


<a id="res-methylation-entropy-each-cell"></a>
##### Entropy per cell

`methylation_entropy.each_cell` · sequencing

The entropy ratio for each called cell.

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`


<a id="res-methylation-entropy-identity"></a>
##### Entropy at identity CpGs

`methylation_entropy.identity` · sequencing

The sample's entropy over the law's reference entropy at the cells' identity CpGs (E01).

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Distance to maximum entropy (headroom)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Equation (Distance to maximum entropy (headroom)).** `headroom = (H_max - H_read) / (H_max - H_ref), H_max = 1 bit per site`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).

**Equation (Sensitivity: entropy shift per 1 % methylation loss).** `d(entropy ratio) / d(1 % loss)`


<a id="res-methylation-entropy-identity-headroom"></a>
##### Headroom to the full surface

`methylation_entropy.identity.headroom` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Distance to maximum entropy (headroom)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Equation (Distance to maximum entropy (headroom)).** `headroom = (H_max - H_read) / (H_max - H_ref), H_max = 1 bit per site`

**IAM's Law used.** [EPS_DOMAIN](../IAMCell_Instrument_Handbook.md#law-eps-domain), [STRAY_DOMAIN](../IAMCell_Instrument_Handbook.md#law-stray-domain). Placed on [the gauge](#gauge) with its [operating range](#band).


<a id="res-methylation-entropy-identity-level-change"></a>
##### Level change at identity CpGs

`methylation_entropy.identity.level_change` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`


<a id="res-methylation-entropy-identity-ratio"></a>
##### Entropy ratio on the law

`methylation_entropy.identity.ratio` · sequencing

The sample's entropy over the law's at identity CpGs; 1 on the law, the full surface at its ceiling.

**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`


<a id="res-methylation-entropy-identity-ratio-at-floor"></a>
##### Ratio at the floor

`methylation_entropy.identity.ratio_at_floor` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`


<a id="res-methylation-entropy-identity-ratio-at-full-surface"></a>
##### Ratio at the full surface (the ceiling)

`methylation_entropy.identity.ratio_at_full_surface` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Equation (Ceiling (equal odds at every identity site)).** `every identity site at equal odds: eps = 1/2, H = 1 bit`


<a id="res-methylation-entropy-identity-ratio-se"></a>
##### Its standard error

`methylation_entropy.identity.ratio_se` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`


<a id="res-methylation-entropy-identity-sensitivity-per-1pct-loss"></a>
##### Shift per 1 % loss

`methylation_entropy.identity.sensitivity_per_1pct_loss` · sequencing



**Computed by.** [Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01); [Sensitivity: entropy shift per 1 % methylation loss](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04).

**Equation (Normalized methylation entropy at cell-identity CpGs).** `the entropy ratio = mean_i H(beta_i) / mean_i H(e_i), identity sites i; H(b) = -b log2 b - (1 - b) log2(1 - b); e_i = sum_g f_g mu_g,i (mu from the law x layout once the dictionary is built)`

**Equation (Sensitivity: entropy shift per 1 % methylation loss).** `d(entropy ratio) / d(1 % loss)`


<a id="res-never-marked-islands"></a>
#### Stray writing at never-marked islands

`never_marked_islands` · sequencing

Written calls at CpG islands no atlas cell marks, over the law's stray level, with the islands meter beside (D07).

**Computed by.** [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Writer selectivity (odds against writing an unmethylated site)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02); [Stray hypermethylation at never-marked CpG islands (array and off-array)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07).

**Also records.** `reading`, `set`.


<a id="res-never-marked-islands-all"></a>
##### Stray writing at never-marked islands

`never_marked_islands.all` · sequencing

Written calls at CpG islands no atlas cell ever marks, over the law's stray level (D07).

**Computed by.** [Stray hypermethylation at never-marked CpG islands (array and off-array)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07).

**Equation (CpG island hypermethylation at islands unmethylated in all reference cells (incl. array-blind)).** `u at islands unmethylated in every reference type (all, off-array) against the law's bare level`


<a id="res-never-marked-islands-meter-beside"></a>
##### Islands meter beside

`never_marked_islands.meter_beside` · sequencing

The library false-call floor counted on the same islands, reported beside.

**Computed by.** [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Writer selectivity (odds against writing an unmethylated site)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02); [Stray hypermethylation at never-marked CpG islands (array and off-array)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07).


<a id="res-never-marked-islands-off-array"></a>
##### Never-marked islands off the array

`never_marked_islands.off_array` · sequencing

The same at islands arrays do not reach.

**Computed by.** [Stray hypermethylation at never-marked CpG islands (array and off-array)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07).

**Equation (CpG island hypermethylation at islands unmethylated in all reference cells (incl. array-blind)).** `u at islands unmethylated in every reference type (all, off-array) against the law's bare level`


<a id="res-percell-b"></a>
#### Second per-cell score (extras)

`percell_b` · sequencing and arrays · option (extras runner)

A second per-cell maintenance score from molecules; an option of the extras runner.

**Computed by.** [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16); [Per-cell de novo methylation rate in a mixture (bare score per cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17).


<a id="res-sphere-inputs"></a>
#### Inputs to the Information Sphere

`sphere_inputs` · sequencing and arrays

The per-type and per-region inputs the Sphere can take: the dyad triple, the copy lag, ATP free energy by cell type, the donor pressure and the loose share (V01-V05, C14).

**Computed by.** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](HB_4_5_the_information_sphere.md#row-v01); [Methyl-donor pressure (SAM/SAH) by tissue](HB_4_5_the_information_sphere.md#row-v05); [PMD fraction (loose share L)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14).


<a id="res-sphere-inputs-coin-by-type"></a>
##### ATP free energy by cell type

`sphere_inputs.coin_by_type` · sequencing and arrays

In-cell ATP free energy per cell type (V04).

**Computed by.** [ATP free energy by cell type (ATP free energy per type)](HB_4_5_the_information_sphere.md#row-v04).


<a id="res-sphere-inputs-copy-lag"></a>
##### Copy-timing lag

`sphere_inputs.copy_lag` · sequencing and arrays

The extra loss while a new strand waits for its marks; needs a nascent-strand time course (V03).

**Computed by.** [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](HB_4_5_the_information_sphere.md#row-v03).


<a id="res-sphere-inputs-donor-pressure"></a>
##### Methyl-donor pressure

`sphere_inputs.donor_pressure` · sequencing and arrays

SAM/SAH by tissue (V05).

**Computed by.** [Methyl-donor pressure (SAM/SAH) by tissue](HB_4_5_the_information_sphere.md#row-v05).


<a id="res-sphere-inputs-dyad-triple"></a>
##### Dyad triple

`sphere_inputs.dyad_triple` · sequencing and arrays

Per CpG pair: unmethylated, half-methylated, methylated (needs strand-resolved reads) (V01).

**Computed by.** [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](HB_4_5_the_information_sphere.md#row-v01).


<a id="res-sphere-inputs-loose-share"></a>
##### Loose share L

`sphere_inputs.loose_share` · sequencing and arrays

The sample's PMD fraction, the loose share of its genome (C14).

**Computed by.** [PMD fraction (loose share L)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14).


<a id="res-kind-location"></a>
### Location: where on the genome


<a id="res-array-globe"></a>
#### Array Globe: where on the genome the sample departs

`array_globe` · arrays

Each site's departure from its expected state in reference widths, oriented as the gauge reads (positive = less fidelity), laid on the array sky; blocks whose departure exceeds the false-discovery cut are called, with their genes (R09).

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).

**Also records.** `block_sites`, `cells_used`, `chromosomes`, `expected_state`, `layout`, `map_file`, `orientation`, `p_cut`, `sites_placed`, `sites_read`, `sky_pixels_read`, `what_it_is`.


<a id="res-array-globe-blocks"></a>
##### Array blocks called

`array_globe.blocks` · arrays

Blocks of 10 neighboring sites whose summed departure passes the false-discovery cut.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-blocks-changed"></a>
##### Array blocks changed

`array_globe.blocks_changed` · arrays

Blocks of 10 neighboring sites whose departure passes the false-discovery cut (z_block = sum z / sqrt(10), Benjamini-Hochberg 5 % over both directions).

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-blocks-changed-by"></a>
##### Array blocks changed, by direction

`array_globe.blocks_changed_by` · arrays

Changed blocks split right of the expected state (less fidelity) and left.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-clustering"></a>
##### Clustering on the array map

`array_globe.clustering` · arrays

Whether the array departures gather into patches (ratio and limit).

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-held-sites"></a>
##### Maintained methylated sites read

`array_globe.held_sites` · arrays

Array sites the expected state holds, read on the map.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-morphology"></a>
##### Shape of departing regions on the array map

`array_globe.morphology` · arrays

Minkowski functionals of the regions above each threshold against their null.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-site-z"></a>
##### Per-site departure

`array_globe.site_z` · arrays

Each site's departure from its expected state in reference widths, oriented as the gauge reads.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-spectrum"></a>
##### Angular spectrum of the array map

`array_globe.spectrum` · arrays

The departure map's power at each angular scale (pseudo-C_l on the cut sky), over its null.

**Computed by.** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04).

**Equation (Angular power spectrum of the departure map (scale of change)).** `pseudo-C_l of the departure map against a block-shuffle null`


<a id="res-array-globe-tilt"></a>
##### Tilt of the array map

`array_globe.tilt` · arrays

Monopole and dipole of the departure map against their nulls.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-array-globe-unmethylated-sites"></a>
##### Unmethylated sites read

`array_globe.unmethylated_sites` · arrays

Array sites the expected state keeps unmethylated, read on the map.

**Computed by.** [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](HB_3_the_reference_the_atlas_and_everything_t.md#row-av06).


<a id="res-fragment-channel-f1-places"></a>
#### Fragment-size places

`fragment_channel.F1.places` · sequencing, BAM inputs · every BAM run

5 Mb bins whose short-to-long fragment ratio departs from the genome's other bins, named with their genes, in the table of flagged places.

**Computed by.** [Fragment places: footprint blocks and size bins, named with their genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43); [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22).

**Equation (cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)).** `R = short / long per bin; split by the law's domains (x > 1/e vs < 1/e)`


<a id="res-fragment-channel-f2-places"></a>
#### Footprint places

`fragment_channel.F2.places` · sequencing, BAM inputs · every BAM run

1 Mb blocks of any cell's own unmethylated runs with a coverage dip, named with their genes; a dip at the runs of a cell the call did not name points to an unnamed tissue.

**Computed by.** [Fragment places: footprint blocks and size bins, named with their genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43); [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23).

**Equation (Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)).** `footprint_X = mean coverage dip over X's bare runs; shares by least squares`


<a id="res-globe"></a>
#### The Globe: where on the genome the sample departs from the law

`globe` · sequencing and arrays

The sample's maintenance and de novo state at every unit of the genome against the law, on an equal-area sphere, with called blocks, their genes, clustering, morphology, entropy and the map's tilt (G01-G05).

**Computed by.** [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](HB_4_5_the_information_sphere.md#row-f01); [Regions changed on the information sphere](HB_4_5_the_information_sphere.md#row-f02); [Spatial clustering of departures (entropy side, whole genome, own cell)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01); [Epimutation load (stochastic epigenetic mutations, SEM load)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02); [Overdispersion of maintenance error between regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Spatial clustering of departures (entropy side, whole genome and own cell)).** `c = var(sqrt(10) mean z_block) / var(z), C = c / 1.0103; z_i = (H(beta_i) - H(ref_i)) / s_i`

**Equation (Epimutation load (share of units beyond extreme)).** `share of units with |z| > 3`

**Equation (Overdispersion of maintenance error between regions).** `C = sum_b (k_b - eps_b o_b)^2 / sum_b eps_b (1 - eps_b) o_b, eps_b = eps(x_b, L)`

**Also records.** `atlas`, `drawn`, `layout`, `map_file`, `orientation`, `overdispersion`, `pixels_read`, `places_rule`, `reference`, `shares_used`, `unmatched_cells`.


<a id="res-globe-blocks"></a>
##### Blocks read

`globe.blocks` · sequencing

Genome blocks read on the Globe.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Differentially methylated blocks (genome globe; on X/Y separately)).** `blocks (and 1,000-CpG regions) whose held error or level departs beyond the family-wise line; X/Y separately`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-blocks-changed"></a>
##### Blocks changed

`globe.blocks_changed` · sequencing

Blocks whose departure from the law exceeds the false-discovery cut and the operating limit.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Differentially methylated blocks (genome globe; on X/Y separately)).** `blocks (and 1,000-CpG regions) whose held error or level departs beyond the family-wise line; X/Y separately`

**Equation (Regions where maintenance error departs (whole-genome globe)).** `(merged into G05)`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-blocks-changed-by"></a>
##### Blocks changed, by direction

`globe.blocks_changed_by` · sequencing

Changed blocks split right of the law (less fidelity) and left (more fidelity), by chromosome.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-blocks-changed-on-xy"></a>
##### Blocks changed on X and Y

`globe.blocks_changed_on_XY` · sequencing

Changed blocks on the sex chromosomes, kept apart.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Differentially methylated blocks (genome globe; on X/Y separately)).** `blocks (and 1,000-CpG regions) whose held error or level departs beyond the family-wise line; X/Y separately`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-cell-blocks-changed"></a>
##### Blocks changed per cell

`globe.cell_blocks_changed` · sequencing

Changed blocks attributed to each cell's own region.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Differentially methylated blocks (genome globe; on X/Y separately)).** `blocks (and 1,000-CpG regions) whose held error or level departs beyond the family-wise line; X/Y separately`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-clustering"></a>
##### Clustering of departures

`globe.clustering` · sequencing

Whether departures gather into patches more than independent units allow (ratio, limit, wide runs, neighbor correlation).

**Computed by.** [Spatial clustering of departures (entropy side, whole genome, own cell)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Spatial clustering of departures (entropy side, whole genome and own cell)).** `c = var(sqrt(10) mean z_block) / var(z), C = c / 1.0103; z_i = (H(beta_i) - H(ref_i)) / s_i`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-entropy"></a>
##### Entropy of the Globe against the law

`globe.entropy` · sequencing

Mean entropy of the sample's unit levels in bits over the law's expected entropy; 1 on the law, the full surface at 1 bit.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-epimutation-load"></a>
##### Epimutation load

`globe.epimutation_load` · sequencing

Share of pixels whose exact tail probability under the law's null (counting and the person's width) is past the cut.

**Computed by.** [Epimutation load (stochastic epigenetic mutations, SEM load)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Epimutation load (share of units beyond extreme)).** `share of units with |z| > 3`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-morphology"></a>
##### Shape of departing regions

`globe.morphology` · sequencing

Minkowski functionals (area, boundary, Euler number) of the regions above each threshold, against their null and the law's point (T06).

**Computed by.** [Morphology of methylation-departure regions (Minkowski functionals)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Morphology of departure regions (Minkowski functionals)).** `Minkowski functionals (area, boundary length, Euler characteristic) of the region where |z| > threshold`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-overdispersion-between-pixels"></a>
##### Overdispersion between pixels

`globe.overdispersion_between_pixels` · sequencing

Whether steady-state maintenance errors vary between pixels more than counting allows (index above 1, rho above 0) (G03).

**Computed by.** [Overdispersion of maintenance error between regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (PCR duplicate / copy structure).** `copies: mean copies per molecule; two-molecule share; false-call rate on floor sites`

**Equation (Overdispersion of maintenance error between regions).** `C = sum_b (k_b - eps_b o_b)^2 / sum_b eps_b (1 - eps_b) o_b, eps_b = eps(x_b, L)`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-places"></a>
##### Places called, with genes

`globe.places` · sequencing

The called blocks named by their genes.

**Computed by.** [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-spectrum"></a>
##### Angular spectrum of the Globe

`globe.spectrum` · sequencing

The departure map's power at each angular scale (pseudo-C_l on the cut sky) over its null.

**Computed by.** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Angular power spectrum of the departure map (scale of change)).** `pseudo-C_l of the departure map against a block-shuffle null`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-territories"></a>
##### Maintenance by region

`globe.territories` · sequencing

Maintenance error on the law per region, flagged when beyond the operating limit.

**Computed by.** [Regions changed on the information sphere](HB_4_5_the_information_sphere.md#row-f02); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Regions changed on the information sphere).** `territories whose departure exceeds the counting floor`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-territories-territories"></a>
##### Each region's angle over its floor

`globe.territories.territories` · sequencing



**Computed by.** [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Regions changed on the information sphere](HB_4_5_the_information_sphere.md#row-f02); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-territories-territories-changed"></a>
##### Regions changed

`globe.territories.territories_changed` · sequencing



**Computed by.** [Regions changed on the information sphere](HB_4_5_the_information_sphere.md#row-f02); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Regions changed on the information sphere).** `territories whose departure exceeds the counting floor`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-globe-tilt"></a>
##### Tilt of the map (monopole and dipole)

`globe.tilt` · sequencing

The map's overall offset (monopole) and its largest-scale gradient (dipole) against their nulls: a whole-sample offset or a large-scale gradient across the genome.

**Computed by.** [Large-scale tilt of the departure map (monopole, dipole)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16); [Array globe of per-CpG departure from atlas](HB_4_7_the_array_route_450k_and_epic.md#row-r09).

**Equation (Large-scale tilt of the departure map (monopole, dipole)).** `a_00 (monopole) and a_1m (dipole) of the departure map`

**Equation (Where the array departs (genome globe of differences)).** `array globe of differences`


<a id="res-sky"></a>
#### Sky in the mixture

`sky` · arrays · option (extras runner)

The departure map read inside the mixture's shares (extras runner option --dev-sky).

**Computed by.** [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04).


<a id="res-where"></a>
#### The Locator: places that depart, at full resolution

`where` · sequencing

Each pixel of the genome tested against the law; places past the false-discovery cut and the operating limit, with their genes (G05, G07).

**Computed by.** [Per-chromosome CpG coverage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Laboratory-term calibration of the held-CpG methylation level](HB_3_the_reference_the_atlas_and_everything_t.md#row-at04); [Sibling-pair markers](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14); [Retention energy per methylated CpG](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04); [Thermodynamic efficiency of the methylation hold (phi)](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05).

**Equation (Differentially methylated places, FDR-controlled, with direction (loss/gain)).** `per place: counts against the reference expectation at the sample's depth and mix; Benjamini-Hochberg q; direction loss/gain`

**Equation (Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)).** `nearest gene, promoter (TSS +/- 2 kb) / body / intergenic; island / shore / shelf / open sea`

**Equation (Places invisible to 450K/EPIC arrays).** `places with no 450K/EPIC probe`

**Also records.** `fdr`, `overdispersion`, `places_file`, `reference`, `shares_used`, `unmatched_cells`.


<a id="res-where-gain"></a>
##### Places gaining marks

`where.gain` · sequencing

Unmethylated pixels with more methylated calls than the law's expected point: stray marks written.

**Computed by.** [Array-blind regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09); [Per-CpG detection limit at sequencing depth](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10).

**Equation (Differentially methylated places, FDR-controlled, with direction (loss/gain)).** `per place: counts against the reference expectation at the sample's depth and mix; Benjamini-Hochberg q; direction loss/gain`

**Equation (Places invisible to 450K/EPIC arrays).** `places with no 450K/EPIC probe`

**Equation (Per-place detection limit at this depth).** `count needed for a call at this depth, and times expected`


<a id="res-where-loss"></a>
##### Places losing marks

`where.loss` · sequencing

Held pixels with more unmethylated calls than the law's expected point: held marks lost.

**Computed by.** [Array-blind regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09); [Per-CpG detection limit at sequencing depth](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10).

**Equation (Differentially methylated places, FDR-controlled, with direction (loss/gain)).** `per place: counts against the reference expectation at the sample's depth and mix; Benjamini-Hochberg q; direction loss/gain`

**Equation (Places invisible to 450K/EPIC arrays).** `places with no 450K/EPIC probe`

**Equation (Per-place detection limit at this depth).** `count needed for a call at this depth, and times expected`


<a id="res-where-pixels"></a>
##### Pixels tested

`where.pixels` · sequencing

Pixels the Locator tested.

**Computed by.** [Per-chromosome CpG coverage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Laboratory-term calibration of the held-CpG methylation level](HB_3_the_reference_the_atlas_and_everything_t.md#row-at04).


<a id="res-where-variant-check"></a>
##### Variant check of each place

`where.variant_check` · sequencing

Places where one or two CpGs carry 60 % or more of the changed calls: a likely genetic variant, flagged.

**Computed by.** [Per-chromosome CpG coverage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Laboratory-term calibration of the held-CpG methylation level](HB_3_the_reference_the_atlas_and_everything_t.md#row-at04).


<a id="res-where-compare"></a>
#### Every flagged place, side by side

`where_compare` · sequencing and arrays

Every place any reading flags, named with its genes, with the readings that flagged it (B40).

**Computed by.** [Every flagged place side by side, named with its genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).

**Also records.** `readings`, `set_readings`.


<a id="res-where-compare-places"></a>
##### Every flagged place, side by side

`where_compare.places` · sequencing

Every place any reading flags, named with its genes, with the readings that flagged it (B40, B43).

**Computed by.** [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08).

**Equation (Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)).** `nearest gene, promoter (TSS +/- 2 kb) / body / intergenic; island / shore / shelf / open sea`


<a id="res-where-compare-places-flagged-by-two-or-more"></a>
##### Places flagged by two or more readings

`where_compare.places_flagged_by_two_or_more` · sequencing

Places independent readings flag together: the strongest leads.

**Computed by.** [Every flagged place side by side, named with its genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-where-compare-unplaced"></a>
##### Readings without places

`where_compare.unplaced` · sequencing

Readings over whole sets, listed beside the table.

**Computed by.** [Every flagged place side by side, named with its genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-where-judged"></a>
#### Places judged per reader

`where_judged` · sequencing

Each reader's places under its own false-discovery control.

**Computed by.** [Changed places vs reference chance-call allowance](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14).

**Equation (Changed places vs reference chance-call allowance).** `'changed places found' only above the type's reference chance-call allowance`

**Also records.** `law_calibration`, `readers`.


<a id="res-where-judged-cell"></a>
##### Places judged per cell

`where_judged.cell` · sequencing

The places attributed to each cell's region.

**Computed by.** [Changed places vs reference chance-call allowance](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14).

**Equation (Changed places vs reference chance-call allowance).** `'changed places found' only above the type's reference chance-call allowance`


<a id="res-where-judged-changed"></a>
##### Places judged changed

`where_judged.changed` · sequencing

Places past each reader's false-discovery cut.

**Computed by.** [Changed places vs reference chance-call allowance](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14).

**Equation (Changed places vs reference chance-call allowance).** `'changed places found' only above the type's reference chance-call allowance`


<a id="res-where-regions"></a>
#### Departures by region family

`where_regions` · sequencing

Each family of regions (copy timing, islands, domains, gene bodies and more) tested for a departure on the loss and the gain side (G08).

**Computed by.** [Region families (copy timing, clock, islands, domains runs)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12).

**Equation (Region families (copy timing, clock, islands, domains runs)).** `places per region family (copy timing, clock, islands, domain runs), per cell family`

**Also records.** `fdr`, `null`, `overdispersion`.


<a id="res-where-regions-families"></a>
##### Region families

`where_regions.families` · sequencing

Each family's groups tested and called, with its detection limit.

**Computed by.** [Region families (copy timing, clock, islands, domains runs)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12).

**Equation (Region families (copy timing, clock, islands, domains runs)).** `places per region family (copy timing, clock, islands, domain runs), per cell family`


<a id="res-where-shape"></a>
#### Shape of losses on single molecules

`where_shape` · sequencing

Whether losses on one molecule come together more than the law's independence at each CpG predicts: clustered or sporadic writing (B18, G10).

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18); [Per-CpG detection limit at sequencing depth](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`

**Equation (Per-place detection limit at this depth).** `count needed for a call at this depth, and times expected`

**Equation (Windows of changed co-methylation and run lengths (2 kb and 10 kb)).** `2 kb and 10 kb windows with outlying coupling or run lengths`

**Also records.** `fdr`, `overdispersion`, `person_width`.


<a id="res-where-shape-expected"></a>
##### Expected under the law

`where_shape.expected` · sequencing

The law's independence at each CpG's own steady-state maintenance error.

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`


<a id="res-where-shape-molecules"></a>
##### Molecules read

`where_shape.molecules` · sequencing

Molecules with two or more losses, sites filled from molecules, molecules without a law point.

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`


<a id="res-where-shape-sites"></a>
##### Sites read

`where_shape.sites` · sequencing

Sites in the molecule test.

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`


<a id="res-where-shape-whole"></a>
##### Whole-sample shape reading

`where_shape.whole` · sequencing

Clustering of losses on molecules over the law's expectation, whole sample.

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`


<a id="res-where-shape-windows"></a>
##### By window size

`where_shape.windows` · sequencing

The same at windows of 2,000 units and wider.

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18); [Per-CpG detection limit at sequencing depth](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10); [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`

**Equation (Per-place detection limit at this depth).** `count needed for a call at this depth, and times expected`

**Equation (Windows of changed co-methylation and run lengths (2 kb and 10 kb)).** `2 kb and 10 kb windows with outlying coupling or run lengths`


<a id="res-kind-fragments"></a>
### Fragments


<a id="res-fragment-channel"></a>
#### The fragment channel

`fragment_channel` · sequencing

Readings from the fragments themselves: read-level assignment, siblings, the loss runs, the U/X/M classes, the all-bare background, and on BAM inputs the size profile, the nucleosome footprint, positioning sharpness and the discordance with methylation.

**Computed by.** [Fragment-length windows](HB_3_the_reference_the_atlas_and_everything_t.md#row-at15); [Plasma background](HB_3_the_reference_the_atlas_and_everything_t.md#row-at17); [Fragment channel: size, footprint, fuzziness](HB_3_the_reference_the_atlas_and_everything_t.md#row-at28); [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12); [Sibling-pair markers](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14); [Anomalous read detection, then tissue of origin (score first, identify after)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15).

**Equation (cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)).** `R = short / long per bin; split by the law's domains (x > 1/e vs < 1/e)`

**Equation (Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)).** `footprint_X = mean coverage dip over X's bare runs; shares by least squares`

**Equation (Nucleosome positioning sharpness by domain (fuzziness)).** `fuzz(x) = sd of end positions about the 10.4 bp phase, binned by domain looseness x`

**Also records.** `fragment_source`, `removed_from_count`.


<a id="res-fragment-channel-f1"></a>
##### Fragment size profile (short/long)

`fragment_channel.F1` · sequencing, BAM inputs · every BAM run

Short-to-long fragment ratio genome-wide, per 5 Mb bin and by the law's domains (BAM inputs) (B22).

**Computed by.** [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22); [Fragment places: footprint blocks and size bins, named with their genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43).

**Equation (cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)).** `R = short / long per bin; split by the law's domains (x > 1/e vs < 1/e)`


<a id="res-fragment-channel-f2"></a>
##### Nucleosome footprint

`fragment_channel.F2` · sequencing, BAM inputs · every BAM run

The coverage dip at each cell's unmethylated runs, the sign of its open chromatin (BAM inputs) (B23); also a family-3 witness (B42).

**Computed by.** [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23); [The nucleosome footprint as a witness of a called cell's presence](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42); [Fragment places: footprint blocks and size bins, named with their genes](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43).

**Equation (Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)).** `footprint_X = mean coverage dip over X's bare runs; shares by least squares`


<a id="res-fragment-channel-f3"></a>
##### Nucleosome positioning sharpness

`fragment_channel.F3` · sequencing, BAM inputs · every BAM run

How sharply nucleosomes are phased, by domain looseness (BAM inputs) (B24).

**Computed by.** [Nucleosome positioning sharpness by domain (fuzziness)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24).

**Equation (Nucleosome positioning sharpness by domain (fuzziness)).** `fuzz(x) = sd of end positions about the 10.4 bp phase, binned by domain looseness x`


<a id="res-fragment-channel-f4"></a>
##### Fragments versus methylation

`fragment_channel.F4` · sequencing, BAM inputs · every BAM run

Fragment-based shares against the Deconvolver's, per cell (B25).

**Computed by.** [Fragmentomics versus methylation discordance per cell](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25).

**Equation (Fragmentomics versus methylation discordance per cell).** `Delta_X = footprint share - Deconvolver share`


<a id="res-fragment-channel-anomalous"></a>
##### Anomalous molecules, scored first

`fragment_channel.anomalous` · sequencing

Molecules flagged as blocks against the law in either direction, then named by cell (B15).

**Computed by.** [Anomalous read detection, then tissue of origin (score first, identify after)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15).

**Equation (Anomalous read detection, then tissue of origin (score first, identify after)).** `stage 1: molecules whose held error or strays depart from the law beyond the counting band; stage 2: their tissue of origin by layout`


<a id="res-fragment-channel-assignment"></a>
##### Read-level cell of origin

`fragment_channel.assignment` · sequencing

Each molecule's posterior over the cells present (B12).

**Computed by.** [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12).

**Equation (Read-level cell-of-origin assignment (each cfDNA fragment's cell)).** `each molecule's posterior over present types, P(g | pattern) ~ f_g prod_units p_g(calls); each cell's errors summed with these weights`


<a id="res-fragment-channel-background"></a>
##### All-bare-site background

`fragment_channel.background` · sequencing

Written calls and fully written molecules at CpGs every atlas cell keeps unmethylated, beside the law's stray level (K21).

**Computed by.** [Fragment-length windows](HB_3_the_reference_the_atlas_and_everything_t.md#row-at15); [Plasma background](HB_3_the_reference_the_atlas_and_everything_t.md#row-at17); [Fragment channel: size, footprint, fuzziness](HB_3_the_reference_the_atlas_and_everything_t.md#row-at28).


<a id="res-fragment-channel-blocks"></a>
##### Sporadic versus coordinated writing

`fragment_channel.blocks` · sequencing

Written blocks at all-bare CpGs and unwritten blocks at all-held CpGs on one molecule, against the law's independence (B18).

**Computed by.** [Sporadic de novo errors versus coordinated methylation blocks on one read](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18).

**Equation (Sporadic de novo errors versus coordinated methylation blocks on one read).** `P(j marks of k) = Binom(j; k, 1/(1 + D)); block = molecule with j beyond the 1e-3 tail`


<a id="res-fragment-channel-loss-runs"></a>
##### Loss runs on molecules

`fragment_channel.loss_runs` · sequencing

Runs of 3 or more unwritten calls at CpGs every atlas cell holds, per million fragments, against the law's expectation (B28).

**Computed by.** [Unmethylated runs where every cell type is methylated (loss side of score first)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28).

**Equation (Unmethylated runs where every cell type is methylated (loss side of score first)).** `per fragment at CpGs every atlas cell holds: runs of >= 3 consecutive unwritten calls; per million fragments, beside the law's expectation from eps_law (each call unwritten with probability T eps)`


<a id="res-fragment-channel-siblings"></a>
##### Sibling-pair molecule classes

`fragment_channel.siblings` · sequencing

Each molecule classed between two lineage siblings at the markers that separate them most.

**Computed by.** [Sibling-pair markers](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14).

**Equation (Differentially methylated markers between closely related cell types, read per fragment).** `per sibling pair (g, h): markers where mu_g and mu_h differ most; each molecule's class read at those markers`


<a id="res-fragment-channel-uxm"></a>
##### U/X/M molecule fractions on the law

`fragment_channel.uxm` · sequencing

Each molecule's most likely law state: bare, held, or equal odds of the full surface.

**Computed by.** [U/X/M read fractions](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15).

**Equation (U/X/M read fractions).** `shares of mostly unmethylated / mixed / mostly methylated molecules`


<a id="res-fragment-channel-windows"></a>
##### Fragment-length windows

`fragment_channel.windows` · sequencing

The CpGs one 167 bp cell-free fragment can carry together.

**Computed by.** [Fragment-length windows](HB_3_the_reference_the_atlas_and_everything_t.md#row-at15); [Plasma background](HB_3_the_reference_the_atlas_and_everything_t.md#row-at17); [Fragment channel: size, footprint, fuzziness](HB_3_the_reference_the_atlas_and_everything_t.md#row-at28).


<a id="res-kind-the"></a>
### The run's own meters, intake and calibration


<a id="res-array-needed-line"></a>
#### Array's own fixed-probe line

`array_needed.line` · arrays

The array's level scale on its own fixed probes (offset a and gain g), so the platform's offset is not read as a cell.

**Computed by.** [Is each called cell needed? Its share at its own unmethylated runs](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-array-visibility-n-cpgs"></a>
#### CpGs this array can report

`array_visibility.n_cpgs` · arrays

How many CpGs the sample's own probes with a value can report (the array's view of the genome).

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Array-blind regions](HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09).


<a id="res-array-visibility-probes-keyed"></a>
#### Probes placed on a CpG

`array_visibility.probes_keyed` · arrays

Probes the atlas's key places on a CpG number.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14).


<a id="res-array-visibility-probes-with-value"></a>
#### Probes with a value

`array_visibility.probes_with_value` · arrays

Probes that carry a level in this sample after intake.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).


<a id="res-atlas-cell"></a>
#### Atlas cell named for the sample

`atlas_cell` · arrays · option (extras runner)

The atlas cell type the sample's declared cell maps to (isolated-cell route).

**Computed by.** [Sample identity / purity check (declared cell type vs measured)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09).


<a id="res-atlas-layers"></a>
#### Atlas layers applied to this sample

`atlas_layers` · sequencing and arrays

What the atlas's layers contributed to this run: the loose and highly methylated domains, the unmethylated runs, the purity rule, the noise source, the person covariance, the laboratory split, the identifier stack and the constitutive background.

**Computed by.** [Borrowed noise for thin cells](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Covariance of person differences along the genome](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08); [Marker informativeness per CpG (brilliance)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16); [Laboratory-split map](HB_3_the_reference_the_atlas_and_everything_t.md#row-at20); [Constitutively methylated background](HB_3_the_reference_the_atlas_and_everything_t.md#row-at24).

**Also records.** `atlas`, `constitutive_background`, `identifier_stack`, `lab_split`, `noise_source`, `person_covariance`, `published_tables`, `set_aside`.


<a id="res-atlas-layers-bare-runs"></a>
##### Unmethylated runs of the present cells

`atlas_layers.bare_runs` · sequencing and arrays

Runs of 3 or more CpGs every present cell keeps unmethylated (the loss runs' and footprints' sites).

**Computed by.** [Unmethylated regions and DNA methylation valleys (unmethylated runs)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at12); [Borrowed noise for thin cells](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Covariance of person differences along the genome](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08); [Marker informativeness per CpG (brilliance)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09).


<a id="res-atlas-layers-loose-firm-domains"></a>
##### Loose and highly methylated domains

`atlas_layers.loose_firm_domains` · sequencing and arrays

Each cell's own looseness x_c: loose above l*, firm below; the domains each reading uses.

**Computed by.** [PMDs and HMDs (loose and highly methylated domains)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at11); [Borrowed noise for thin cells](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Covariance of person differences along the genome](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08); [Marker informativeness per CpG (brilliance)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09).


<a id="res-atlas-layers-purity-rule"></a>
##### Library purity rule

`atlas_layers.purity_rule` · sequencing and arrays

Atlas coefficients use only libraries at purity 0.85 or more (K18).

**Computed by.** [Borrowed noise for thin cells](HB_3_the_reference_the_atlas_and_everything_t.md#row-at07); [Covariance of person differences along the genome](HB_3_the_reference_the_atlas_and_everything_t.md#row-at08); [Marker informativeness per CpG (brilliance)](HB_3_the_reference_the_atlas_and_everything_t.md#row-at09).


<a id="res-brightness"></a>
#### Brightness (level-scale interval)

`brightness` · arrays · option (extras runner)

The interval of the level scale the sample uses (extras runner option --dev-brightness).

**Equation (Brightness (level scale interval)).** `the sample's level scale with interval`


<a id="res-cell-shares-array-identification-calibration-line"></a>
#### Array's own calibration line

`cell_shares.array_identification.calibration_line` · arrays

The array's offset a and gain g read on its own fixed probes, with both probe counts; the call reads a + g x beta.

**Computed by.** [The array's own calibration line (offset and gain before the call)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45); [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41).


<a id="res-epic-v2"></a>
#### EPIC v2 through SeSAMe

`epic_v2` · arrays · option (extras runner)

EPIC v2 betas calibrated by SeSAMe and read against the EPIC v1 floor at shared sites (extras runner option --dev-epic-v2 with --sesame-rscript).

**Computed by.** [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01); [Array dye bias, background and probe-type normalization](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22).


<a id="res-hard-failures"></a>
#### Hard failures at intake

`hard_failures` · arrays

Intake checks that stop the run, with their reasons.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).


<a id="res-identification-prep-line"></a>
#### Calibration line and certificate

`identification_prep.line` · sequencing

The calibration line level_read = a + b level_law on CpGs every cell holds alike or keeps unmethylated alike: a (false marks), b (gain, or 1 minus the unmethylated admixture), the held-axis loss ratio; the laboratory's certificate for this sample.

**Computed by.** [Platform calibration line (offset and gain of methylation levels)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07).

**Equation (Platform calibration line (offset and gain of methylation levels)).** `level_read = a + b level_true, a and b fitted on identity-blind units (the balance null channel)`


<a id="res-identification-prep-mask"></a>
#### Masks before the call

`identification_prep.mask` · sequencing

Markers set aside before the call (chrX, chrY, chrM, allelic).

**Computed by.** [Platform calibration line (offset and gain of methylation levels)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07).


<a id="res-identification-prep-noise"></a>
#### Read-half noise and its null test

`identification_prep.noise` · sequencing

The copy overdispersion phi from the sample's two read halves at the markers, with its null test: the half-difference reads counting alone when phi is within 1 + 2 sqrt(2/units).

**Computed by.** [Platform calibration line (offset and gain of methylation levels)](HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07).

**Equation (Platform calibration line (offset and gain of methylation levels)).** `level_read = a + b level_true, a and b fitted on identity-blind units (the balance null channel)`


<a id="res-intake"></a>
#### Intake (arrays)

`intake` · sequencing and arrays

The array intake record: platform, integrity, control probes, detection p-values, bead counts, call rate, platform coverage, sex check and the verdict (R01).

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`

**Also records.** `advance`, `controls`, `covariates`, `declared_chronological_age`, `declared_sex`, `flags`, `grn_sha256`, `intake_timestamp`, `patient_id`, `platform_tag`, `red_sha256`, `sample_run_id`, `sentrix_id`, `stage0_deferred_qc`, `stage0_explained`, `substrate`.


<a id="res-intake-array-type"></a>
##### Array platform

`intake.array_type` · arrays

The platform read from the IDAT header (450K, EPIC v1, EPIC v2).

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-bead-qc"></a>
##### Bead-count check

`intake.bead_qc` · arrays

Share of probes with at least 3 beads, against its gate.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-call-rate"></a>
##### Call rate

`intake.call_rate` · arrays

Share of probes with a usable value.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-call-rate-status"></a>
##### Call-rate status

`intake.call_rate_status` · arrays

Pass, borderline or stop.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-ctrl-qc"></a>
##### Control-probe check

`intake.ctrl_qc` · arrays

The control-probe gate's result.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-ctrl-qc-metrics"></a>
##### Control-probe measurements

`intake.ctrl_qc_metrics` · arrays

Bisulfite conversion efficiency per control pair, hybridization, staining, extension and negative-control medians.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-detection-qc"></a>
##### Detection-p check

`intake.detection_qc` · arrays

Share of probes detected at p 0.01, against its gate.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-epic-identity-site-coverage"></a>
##### EPIC identity-site coverage

`intake.epic_identity_site_coverage` · arrays

Share of the identity sites the EPIC sample covers.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-hm450-coverage-gate"></a>
##### 450K coverage gate

`intake.hm450_coverage_gate` · arrays

Whether a 450K sample covers enough of the reference sites.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-hm450-reference-coverage"></a>
##### 450K reference coverage

`intake.hm450_reference_coverage` · arrays

Share of the reference sites a 450K sample covers.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-integrity-status"></a>
##### File integrity

`intake.integrity_status` · arrays

Whether both IDAT files are present, paired and readable, with their checksums.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-pct-probes-bead-count-ge-3"></a>
##### Probes with 3 or more beads

`intake.pct_probes_bead_count_ge_3` · arrays

Share of probes with at least 3 beads.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-pct-probes-detected-p-le-01"></a>
##### Probes detected

`intake.pct_probes_detected_p_le_01` · arrays

Share of probes with detection p at most 0.01.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-predicted-sex"></a>
##### Sex predicted from the array

`intake.predicted_sex` · arrays

Sex read from the X and Y probes.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-sex-check"></a>
##### Sex check

`intake.sex_check` · arrays

Predicted sex against the declared sex.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-stage0-borderline"></a>
##### Borderline checks

`intake.stage0_borderline` · arrays

Checks between pass and stop, carried as flags.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-stage0-hard-fail"></a>
##### Stopping checks

`intake.stage0_hard_fail` · arrays

Checks that stop the run.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-stage0-verdict"></a>
##### Intake verdict

`intake.stage0_verdict` · arrays

Pass, pass with flags, or stop.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-intake-stage1-qc"></a>
##### Stage 1 record

`intake.stage1_qc` · arrays

Control medians and detection recorded after intake.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Array intake QC (control probes, detection p, bead counts, call rate, sex)](HB_4_7_the_array_route_450k_and_epic.md#row-r01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Equation (Array intake QC (control probes, detection p, bead counts, call rate, sex)).** `accepted inputs, arrays: an IDAT pair (green and red channel) from Illumina HM450K, EPIC v1 (850K) or EPIC v2 (935K; through SeSAMe, given --sesame-rscript); platform read from the IDAT header (nSNPsRead) and checked against the declared type; or a beta table already calibrated by Stage 1; checks: SHA-256 integrity, file size, control probes (bisulfite conversion, hybridization, extension), detection p, bead counts, HM450 reference-CpG coverage >= 80 %, specimen word`


<a id="res-lab-correction"></a>
#### Laboratory false-call correction

`lab_correction` · sequencing

The sample's own false-call rate at the islands every cell keeps unmethylated, against the atlas laboratory's, and the shift that puts the sample's levels on the atlas's floor (A07, K04).

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`

**Also records.** `applied`, `applied_as`, `corrected`, `formula`, `q_atlas_libraries`, `q_sample_opportunities`, `reference_file`.


<a id="res-lab-correction-q-atlas"></a>
##### Atlas laboratory's floor

`lab_correction.q_atlas` · sequencing

The atlas laboratory's false-call rate at the islands meter.

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`


<a id="res-lab-correction-q-sample"></a>
##### This sample's floor

`lab_correction.q_sample` · sequencing

The sample's own false-call rate at the islands meter.

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`


<a id="res-lab-correction-q-sample-se"></a>
##### Its standard error

`lab_correction.q_sample_se` · sequencing

Counting error of the sample's floor.

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`


<a id="res-lab-correction-shift"></a>
##### Shift applied

`lab_correction.shift` · sequencing

The shift of the levels from the sample's floor to the atlas's.

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`


<a id="res-law-sphere-layers-depth"></a>
#### Depth (per unit)

`law_sphere.layers.depth` · sequencing

Calls at each unit.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).


<a id="res-law-sphere-layers-halves"></a>
#### Read halves (per unit)

`law_sphere.layers.halves` · sequencing

The unit's two random read halves, for its own scatter.

**Computed by.** [Split-half reproducibility (noise-corrected)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10); [Copy overdispersion (read-half phi)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24).


<a id="res-reference"></a>
#### The reference used

`reference` · sequencing and arrays

The atlases this run read against, the reference files checked by checksum and the calibration terms; no reading is tared with other samples.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01); [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04); [Sequencing T>C error rate](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06); [Islands meter (library false-call floor)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07); [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`

**Also records.** `checked`, `reference_atlases`, `tares`.


<a id="res-reference-atlas-v3"></a>
##### Sequencing atlas used

`reference.atlas_v3` · sequencing and arrays

Atlas_IAMCell v3, its version and checksum.

**Computed by.** [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`


<a id="res-reference-calibrated-terms"></a>
##### Calibration terms used

`reference.calibrated_terms` · sequencing and arrays

The laboratory terms applied.

**Computed by.** [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`


<a id="res-reference-files-checked"></a>
##### Reference files checked

`reference.files_checked` · sequencing and arrays

Every reference file read, with its checksum checked.

**Computed by.** [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`


<a id="res-reference-law-calibration"></a>
##### Atlas columns on the law

`reference.law_calibration` · sequencing and arrays

Atlas columns whose median maintenance reading over their libraries is off the law, flagged (K17).

**Computed by.** [Laboratory term (instrument calibration to the law)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11); [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Laboratory term (instrument calibration to the law)).** `T_lab = median reference reading of a laboratory on the law's scale; atlas: 1 through the counter's exact expectation with the per-site error (earlier 1.109, 1.128 and 1.046 were read against the per-CpG form)`

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`


<a id="res-reference-refused"></a>
##### References refused

`reference.refused` · sequencing and arrays

Reference files that failed their checksum.

**Computed by.** [Reference integrity and provenance](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13); [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](HB_4_7_the_array_route_450k_and_epic.md#row-r05).

**Equation (Reference integrity and provenance).** `every reference file checked by SHA-256 against the manifest; missing or changed refuses`

**Equation (reference methylome for arrays (79 types)).** `per-CpG reference levels, 79 types, 21 sources`


<a id="res-report-safeguards"></a>
#### Report safeguards

`report_safeguards` · sequencing and arrays

Every rendered claim scanned against the allowed wording, the scope stated and red flags raised (S02).

**Computed by.** [Report safeguards: claim scan, scope, red flags](HB_5_validation.md#row-s02).

**Also records.** `development_unlabelled`, `scope`.


<a id="res-report-safeguards-claim-scan"></a>
##### Claim scan

`report_safeguards.claim_scan` · sequencing and arrays

Each claim in the report checked against the allowed wording.

**Computed by.** [Report safeguards: claim scan, scope, red flags](HB_5_validation.md#row-s02).


<a id="res-report-safeguards-red-flags"></a>
##### Red flags

`report_safeguards.red_flags` · sequencing and arrays

Conditions the report must state before any reading (a stopped check, a refused reference, a quarantined input).

**Computed by.** [Report safeguards: claim scan, scope, red flags](HB_5_validation.md#row-s02).


<a id="res-sample-sex"></a>
#### Genetic sex from the molecules

`sample_sex` · sequencing and arrays

Sex read from X and Y calls, against the sex given in the record (A02).

**Computed by.** [Genetic sex from the molecules](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02); [Genome build and sex chromosomes](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11).

**Equation (Genetic sex from the molecules).** `ratio_X = calls on X / autosomal calls (per CpG), ratio_Y likewise; sex = the band the ratios fall in`

**Also records.** `given_in_record`, `read_from`, `then`.


<a id="res-sample-sex-agreement"></a>
##### Agreement with the record

`sample_sex.agreement` · sequencing and arrays

Whether the read sex matches the given one.

**Computed by.** [Genetic sex from the molecules](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02).

**Equation (Genetic sex from the molecules).** `ratio_X = calls on X / autosomal calls (per CpG), ratio_Y likewise; sex = the band the ratios fall in`


<a id="res-sample-sex-read"></a>
##### Sex read

`sample_sex.read` · sequencing and arrays

Female or male, from the X and Y ratios.

**Computed by.** [Genetic sex from the molecules](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02).

**Equation (Genetic sex from the molecules).** `ratio_X = calls on X / autosomal calls (per CpG), ratio_Y likewise; sex = the band the ratios fall in`


<a id="res-selftare-ii"></a>
#### Self-tare II (alias)

`selftare_ii` · arrays · option (extras runner)

Repeats the same-run tare already applied (Stage T step 1); nothing is recomputed (extras runner option --dev-selftare-ii).

**Computed by.** [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](HB_4_7_the_array_route_450k_and_epic.md#row-r13).


<a id="res-sequencing-intake"></a>
#### Intake (sequencing)

`sequencing_intake` · sequencing

The sequencing intake: file checks, genome build, format, depth, and the refusal reason when a file cannot be read (A01).

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`

**Also records.** `checks`, `measured`, `refusal`, `refusal_code`.


<a id="res-sequencing-intake-file-checks-failed"></a>
##### File checks failed

`sequencing_intake.file_checks_failed` · sequencing

The file checks that failed.

**Computed by.** [Sample intake checks (file, genome build, conversion, coverage, duplicates)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01).

**Equation (Sample intake checks (file, genome build, conversion, coverage, duplicates)).** `accepted inputs, sequencing: a .pat(.gz) file (wgbstools; or fetched from GEO by GSM, hg19 picked), an aligned BAM (bwa-meth or Bismark, with the reference FASTA), a per-site table with its pipeline named, or raw reads through the alignment step (erase_gh.sh, bwa-meth, fixed batch size); checks: readable to the end, build hg19, conversion >= 0.98, coverage per chromosome, specimen word known; else refused with the reason`


<a id="res-sequencing-values"></a>
#### Depth and coverage of the run

`sequencing_values` · sequencing

How many atlas CpGs the run reaches and with how many calls (A03, A04).

**Computed by.** [Per-chromosome CpG coverage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03); [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Per-chromosome CpG coverage).** `coverage_c = CpGs with >= 1 call on chromosome c / CpGs on c`

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`

**Also records.** `flag`, `lines_counted`, `min_calls`.


<a id="res-sequencing-values-atlas-sites"></a>
##### Atlas CpGs

`sequencing_values.atlas_sites` · sequencing

CpGs in the atlas.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-sequencing-values-calls-per-site-median"></a>
##### Median calls per CpG

`sequencing_values.calls_per_site_median` · sequencing

Median calls at CpGs with a call.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-sequencing-values-calls-per-site-p10"></a>
##### 10th percentile of calls per CpG

`sequencing_values.calls_per_site_p10` · sequencing

The tenth percentile of calls per CpG.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-sequencing-values-genome-coverage"></a>
##### Genome coverage

`sequencing_values.genome_coverage` · sequencing

Share of the atlas's CpGs with at least one call.

**Computed by.** [Per-chromosome CpG coverage](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03); [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Per-chromosome CpG coverage).** `coverage_c = CpGs with >= 1 call on chromosome c / CpGs on c`

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-sequencing-values-sites-with-any-call"></a>
##### CpGs with a call

`sequencing_values.sites_with_any_call` · sequencing

CpGs with at least one call.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-sequencing-values-sites-with-value"></a>
##### CpGs with a value

`sequencing_values.sites_with_value` · sequencing

CpGs with enough calls for a level.

**Computed by.** [Read depth (calls per CpG, per unit)](HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04).

**Equation (Read depth (calls per CpG, per unit)).** `depth = calls / CpG (and calls / Information Sphere unit)`


<a id="res-set-aside"></a>
#### CpGs set aside before any reading

`set_aside` · sequencing

CpGs left out of every reading, by reason: chrX, chrY, chrM, allelic candidates and the plasma's all-unmethylated sites, with their calls (K11, AT26).

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).

**Also records.** `applied`.


<a id="res-set-aside--aside"></a>
##### Set-aside mask

`set_aside._aside` · sequencing

The per-CpG mask.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).


<a id="res-set-aside-by-bit"></a>
##### Set aside, by reason

`set_aside.by_bit` · sequencing

CpGs and calls set aside for each reason.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).


<a id="res-set-aside-calls-total"></a>
##### Calls set aside

`set_aside.calls_total` · sequencing

Calls left out in total.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).


<a id="res-set-aside-cpgs-left-out"></a>
##### CpGs left out

`set_aside.cpgs_left_out` · sequencing

CpGs left out in total.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).


<a id="res-set-aside-set-aside-from-readings"></a>
##### Reasons applied

`set_aside.set_aside_from_readings` · sequencing

The reasons that applied to this sample.

**Computed by.** [Array probe coverage](HB_3_the_reference_the_atlas_and_everything_t.md#row-at14); [Masks](HB_3_the_reference_the_atlas_and_everything_t.md#row-at16).


<a id="res-stage1-detection"></a>
#### Probes detected (Stage 1)

`stage1.detection` · arrays · option (extras runner)

Probes detected and masked after intake.

**Computed by.** [noob background and dye-bias calibration; SNP-probe array noise read](HB_4_7_the_array_route_450k_and_epic.md#row-r02).

**Equation (Normal-exponential background and dye-bias calibration (noob); array noise from SNP probes).** `noob background and dye-bias; beta = M / (M + U + 100); self-tare II`


<a id="res-stage1-n-cpgs"></a>
#### Probes carried forward

`stage1.n_cpgs` · arrays · option (extras runner)

Probes carried into the readings.

**Computed by.** [noob background and dye-bias calibration; SNP-probe array noise read](HB_4_7_the_array_route_450k_and_epic.md#row-r02).

**Equation (Normal-exponential background and dye-bias calibration (noob); array noise from SNP probes).** `noob background and dye-bias; beta = M / (M + U + 100); self-tare II`


<a id="res-kind-run"></a>
### The run record

<a id="res-run-record"></a>
#### What every run records about itself

The run's own record, kept in every bundle: `array_type`, `banner`, `build`, `command`, `covariates`, `exit_code`, `full_chain.not_run`, `full_chain.on`, `intake_skipped`, `pipeline`, `pipeline_prefetch`, `pipeline_prefetch.free_gb`, `pipeline_prefetch.passes`, `pipeline_prefetch.pat`, `pipeline_prefetch.region_cpgs`, `pipeline_prefetch.used`, `reasons`, `run_id`, `sample_id`, `sample_id_hashed`, `scope`, `specimen`, `status`, `stopped_by`, `verdict`, `versions.chain_commit`, `versions.chain_dirty`, `versions.inputs`, `versions.methylprep`, `versions.python`, `versions.run_timestamp_utc`. It identifies the sample (hashed), the chain commit, the time, the command, the stage that stopped the run if one did, and why.



[Back to contents](../IAMCell_Instrument_Handbook.md#contents)
