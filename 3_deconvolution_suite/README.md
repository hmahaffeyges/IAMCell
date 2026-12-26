# IAMCell Deconvolution Suite

**IAMCell Deconvolution Suite: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit**

*Record:* DOI reserved; the record is published when the release is complete.

Reference-based cell-type deconvolution, in the field's terms; component separation, in the physicist's: a mixed sample such as plasma cell-free DNA is split into the share of DNA from each cell type. One model runs on both platforms; only the reference builder differs (Atlas_IAMCell v3 for sequencing, IAM-Atlas v2.x for arrays).

**What makes it physically referenced.** Each cell type's reference levels at its methylated and unmethylated marker CpGs come from IAM's Law; only the layout (which CpGs each cell keeps) is measured. The fit therefore uses what each class of CpG should read under the law, not the average of a control set, and every share carries an uncertainty. **How shares are solved.** The fit is weighted non-negative least squares on every cell type (no share below zero, shares summing to 1); the cell types clearly present (Benjamini-Hochberg, q = 0.05, and at least twice their uncertainty) are then refitted alone, so absent types do not each take a small sliver from the present ones. Each share's 95 % interval comes from bootstrapping the whole procedure, the calling of present cells included. On 114 planted samples: every pure cell type recovered (lowest share 0.993), absent types' intervals contain zero in 100 % of cases, planted shares fall inside their intervals in 94.7 %.

**The toolkit.**
- **Composition**: the shares, by bounded least squares at the marker CpGs, each with its interval (block jackknife and the joint model; the larger is reported), and a dedicated interval for small shares near zero.
- **Detection**: which cell types are present, with false-discovery control across all 74 types; lineage-level shares where sibling types cannot be separated; sibling-pair markers.
- **Matched filter** for one cell type, nulling its siblings and the sample offset; **stacking** of marker evidence weighted by each marker's informativeness; **goodness of fit** with correlated residuals.
- **Unknown cell types**: a catch-all column on the law's states, and a reference-free component solved jointly across many samples.
- **Read-level origin**: each fragment's probability of coming from each cell type, and each cell type's pool of molecules for scoring.
- **Each cell on the law**: the maintenance error rate and the de novo writing rate of every detected cell, read inside the mixture against its own reference levels; each cell against the person's own other cells; the shift shared by all cells of a sample; the law fingerprint as a consistency check of the cell's identity.
- **Fragments**: the short-to-long size profile, the nucleosome footprint at open chromatin, the sharpness of nucleosome positioning, split by PMD and HMD, and their agreement with the methylation reading.
- **Platform calibration** between sequencing and arrays.

**What is new.** Existing deconvolvers (meth_atlas, UXM, CelFiE, CelFEER, cfNOMe, MetDecode, EpiDISH, methylCC, MethylResolver) separate a mixture against measured references and stop at the shares. This one uses a physically derived reference, and after identifying the cells it reads each one's maintenance and de novo writing on the law, which is what plasma-based detection of a single organ needs.

**Methods from cosmology.** Every cosmic-microwave-background analysis step that runs in IAMCell, with what it is here and when it runs, is listed in the Instrument Handbook, annex A.4, Methods carried over from cosmic-microwave-background analysis.

![One program, many machines](../5_Explanatory_Supplement/figures/iam_ill_samegenome.png)

<sub>**One program, many machines:** the same genome, many cell types, and the mixture the Deconvolver unmixes.</sub>

*Terms used here are defined in the glossary on the main README.*

## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at equal odds); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |

*Current practice as described in:* Moss et al. 2018 (meth_atlas); Loyfer et al. 2023 (UXM).

> ### New to the field
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **Balanced-ratio null channel (symmetrical components)**: splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares.
> - **constrained internal linear combination (cILC)** *(from cosmic-microwave-background analysis)*: a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **stacking** *(from cosmic-microwave-background analysis)*: aggregate profiles exist; the difference: weighted stacking for detection is the CMB form.
> - **residual null tests and jackknife** *(from cosmic-microwave-background analysis)*: jackknife errors are standard statistics; the difference: null tests of a fit's residual are the CMB form.
> - **cross-check of independent experiments** *(from cosmic-microwave-background analysis)*: the field compares methods on the same samples; the difference: a per-cell discordance reading is the CMB form.
> - **end-to-end simulations** *(from cosmic-microwave-background analysis)*: the field uses in silico mixtures; the difference: full end-to-end simulation of the instrument is the CMB form.
> - **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** *(from cosmic-microwave-background analysis)*: Bayesian deconvolvers exist (e.g. decemedip, 2025); the difference: the bounded near-zero interval read from the full posterior is the CosmoMC form.
> - **Fisher-matrix identifiability (Fisher forecasting)** *(from cosmic-microwave-background analysis)*: the field notes collinear references; the difference: the Fisher-forecast form is cosmology's.


</details>

## Its instruments

48 instruments, in the Handbook's sections. Each section opens with a click; each instrument links to its row in the Handbook.


<details>
<summary><b>Intake, meters and calibration</b> (1 instruments) &#9654;</summary>

- [Calibrated uncertainty of each share](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20) — in use

</details>

<details>
<summary><b>Deconvolution toolkit</b> (46 instruments) &#9654;</summary>

- [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01) — in use
- [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47) — in use
- [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04) — in use
- [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) — in use
- [Array composition (constrained internal linear combination)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33) — in use
- [The array's own calibration line (offset and gain before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45) — in use
- [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02) — in use
- [Small-share credible interval](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) — in use
- [Lineage-level fraction (cell types the reference cannot separate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) — in use
- [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) — in use
- [Deconvolution goodness of fit (residual, unexplained signal)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) — in use
- [Platform calibration line (offset and gain of methylation levels)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07) — in use
- [Sample identity / purity check (declared cell type vs measured)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09) — in use
- [Joint unknown component (reference-free extra column in cfDNA deconvolution)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10) — in use
- [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) — in use
- [Methylation-level deconvolution with physics-based reference channels](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13) — in use
- [Sibling-pair markers](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) — in use
- [Anomalous read detection, then tissue of origin (score first, identify after)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15) — in use
- [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16) — in use
- [Per-cell de novo methylation rate in a mixture (bare score per cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17) — in use
- [Sporadic de novo errors versus coordinated methylation blocks on one read](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18) — in use
- [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19) — in use
- [Cell-type consistency check (law fingerprint check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) — in use
- [Unknown cell type (reference-free deconvolution catch-all column)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) — in use
- [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22) — in use
- [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23) — in use
- [Nucleosome positioning sharpness by domain (fuzziness)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24) — in use
- [Fragmentomics versus methylation discordance per cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25) — in use
- [Mixture check (second lineage above its limit)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26) — in use
- [Dominant cell type and its share](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27) — in use
- [Unmethylated runs where every cell type is methylated (loss side of score first)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28) — in use
- [Each cell against the person's own other cells (organ-specific departure)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29) — in use
- [Shared offset of all cells of one sample (sample-level check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30) — in use
- [Identification preparation (masks, calibration line and read-half noise before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) — in use
- [Candidate confirmation by its own evidence (reliability by injection, second method)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) — in use
- [Marker confidence map (where the named cells cannot explain the sample)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33) — in use
- [Candidate witnesses (independent evidence for each called cell before its scores are reported)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34) — in use
- [Marker halves: the call on two disjoint halves of the identifying CpGs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) — in use
- [The Information Sphere's with-and-without test for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) — in use
- [The restore balance on a candidate cell's own molecules](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) — in use
- [Evidence families: the confirmation rule for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) — in use
- [Is each called cell needed? Its share at its own unmethylated runs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44) — in use
- [Identification side by side: every tool's finding for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) — in use
- [Every flagged place side by side, named with its genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) — in use
- [The nucleosome footprint as a witness of a called cell's presence](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) — in use
- [Fragment places: footprint blocks and size bins, named with their genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) — in use

</details>

<details>
<summary><b>Methylation arrays</b> (1 instruments) &#9654;</summary>

- [Foreign DNA template fit, arrays](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03) — development option, not in the default run

</details>

## Methods brought from cosmic-microwave-background analysis

<details><summary><b>Show: Methods brought from cosmic-microwave-background analysis</b></summary>


22 instruments in this release take their method from CMB analysis. Each is named as cosmologists name it; where DNA methylation already has a counterpart it is credited in the instrument's Handbook row.

| Instrument | The CMB method | What it does here | In DNA methylation |
|---|---|---|---|
| [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) | the same component-separation and validation pipeline applied to a different instrument (Planck's LFI beside HFI; WMAP beside Planck) | Brings the array route to the same identification order and evidence-family confirmation as sequencing, so per-cell readings on arrays rest on confirmed cells. | Published array deconvolution reports shares from one fit; presence confirmed across independent evidence on arrays is new. |
| [The array's own calibration line (offset and gain before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45) | calibration on the orbital dipole, before component separation | Puts every array on the reference's own level scale before any cell is named, so the platform's offset and gain are removed as the instrument's and never taken up by a cell. | Within-array normalization against probes of known state is established (Noob background correction; BMIQ for the two probe designs). |
| [Small-share credible interval](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) | CosmoMC's bounded posteriors (the banana-shaped intervals) | Gives a 5-95 % credible interval, bounded at zero, for a cell type whose share sits near the edge of the simplex, so that rare contributors to cfDNA are called or excluded on an honest one-sided range rather than a mean plus or minus a ... | Posterior intervals for cell fractions exist: decemedip reports MCMC credible intervals for MeDIP-seq deconvolution and CelFiE fits a Bayesian model by EM. |
| [Lineage-level fraction (cell types the reference cannot separate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) | degenerate parameter directions and the Fisher matrix | Pools cell types whose reference signatures are too correlated to separate into one lineage and reports the lineage's combined share of cfDNA, so that downstream scoring rests on a share the data can actually resolve. | The field already pools cell types that a reference cannot separate, usually by fixed groups chosen in advance (for example group references built as the mean of inseparable cell types in marker-discovery work), and identifiability through ... |
| [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) | the internal linear combination (ILC) and its constrained form | Extracts one cell type's methylation signal from a cfDNA mixture with a filter built to have unit response to the target cell and null response to its named siblings and to the instrument's offset, using the full covariance of the mixture. | The constrained internal linear combination is a cosmic microwave background component-separation method (Remazeilles, Delabrouille and Cardoso 2011; Tegmark, de Oliveira-Costa and Hamilton 2003). |
| [Platform calibration line (offset and gain of methylation levels)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07) | calibration on the orbital dipole | Converts a sequencing run's reported methylation level into the true methylated fraction through an offset and a gain, pinned on a channel blind to CpG and cell identity, so that maintenance, de novo or TET activity cannot confound the ... | Normalizing methylation levels across platforms and laboratories is established; normalization methods are benchmarked together with deconvolution (Nature Communications, 2024). |
| [Joint unknown component (reference-free extra column in cfDNA deconvolution)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10) | a free component for emission the model does not name | Adds one reference-free column to cfDNA deconvolution, solved jointly across many plasmas, so that DNA from a cell type the atlas lacks is captured as its own share and profile instead of biasing the shares of known types. | Learning unknown components jointly across samples is published: CelFiE estimates the methylation patterns and proportions of one or more unknown cell types across individuals (Caggiano et al. 2021); MetDecode learns unknown contributors ... |
| [Methylation-level deconvolution with physics-based reference channels](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13) | Commander: components with physical models | Deconvolves a mixed or cfDNA sample using two physics channels beside the methylation levels: the law's maintenance error at each cell's methylated CpGs and the law's stray level at its unmethylated CpGs, so the fit uses what each molecule ... | Every published deconvolution reference (MethAtlas, UXM, CelFiE, cfSort, MetDecode) is measured on sorted cells or tissues, and CelFiE re-estimates its reference from the samples. |
| [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19) | stacking | Stacks weak evidence across all of a candidate cell type's marker CpGs, each weighted by its precision, into one combined detection score for whether that cell's signature is present in a plasma mixture. | Stacking many faint signals with fixed weights is a cosmology practice (stacked maps, as in Planck analyses), and methylation deconvolution already pools markers into regions (UXM, CelFiE). |
| [Identification preparation (masks, calibration line and read-half noise before the call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) | the Galactic mask, orbital-dipole calibration and half-ring noise (Planck's data processing) | Before any cell is named, which markers can be trusted, what is the sample's own gain and offset on the law's scale, and how noisy is each marker? |  |
| [Candidate confirmation by its own evidence (reliability by injection, second method)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) | matched filtering and Monte Carlo quality assessment (Planck's compact-source catalogs) | Is each cell the Deconvolver calls really present, or is it absorbing signal nothing else explains? |  |
| [Marker confidence map (where the named cells cannot explain the sample)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33) | Commander's chi-square confidence mask | At which markers does the fit of the named cells fail, where an unnamed cell would show? |  |
| [Candidate witnesses (independent evidence for each called cell before its scores are reported)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34) | independent confirmation of catalog entries | Do the chain's other readings agree that each called cell is present? |  |
| [Marker halves: the call on two disjoint halves of the identifying CpGs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) | half-mission and half-ring maps (Planck), and jackknife null tests | Evidence family 2 (different CpGs): shows that a called cell's presence is carried by both halves of its markers, not by chance in a few. | Published cfDNA deconvolution reports one fit on one marker set; a split-marker consistency test as a required witness of presence is new to the field. |
| [The Information Sphere's with-and-without test for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) | the change in chi-square when a component is removed from the sky model (Planck's tests of whether each foreground component is required) | Evidence family 3 (different physics and geometry): a genome-wide test of presence on a different metric, from data the call never read. | No published deconvolution checks a called cell against the whole genome outside its markers on an information-geometric metric. |
| [The restore balance on a candidate cell's own molecules](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) | a source confirmed by its physical signature rather than its position (e.g. a galaxy cluster confirmed by the thermal Sunyaev-Zel'dovich effect's own spectral shape) | Evidence family 3 (different physics): reads how the record is kept, not where its marks sit. | No published method confirms a cell's presence by the dynamics of its own record. |
| [Evidence families: the confirmation rule for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) | catalog validation and reliability classes (Planck's compact-source and cluster catalogs) | Turns many readings into one honest decision, counting agreement across independent families rather than within one. | Published deconvolution reports shares without a presence decision across independent evidence. |
| [Is each called cell needed? Its share at its own unmethylated runs](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44) | Planck's source-catalog reliability: a candidate is kept only if the flux it needs is found in an independent map at its own position | At a run that every other atlas cell keeps methylated, unmethylated molecules can only come from that cell or from a tissue the atlas does not hold. | A decisive per-cell test of necessity at the genome's cell-exclusive unmethylated runs, followed by a refit, before any cell is scored. |
| [Identification side by side: every tool's finding for each candidate cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) | the comparison of Planck's four component-separation methods (Commander, NILC, SEVEM, SMICA) | Lets a researcher see, cell by cell, which tools agree and whether the agreement is independent. | Side-by-side identification across independent evidence families is new to methylation deconvolution. |
| [Every flagged place side by side, named with its genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) | multi-frequency cross-identification of sources (Planck's catalogs matched across frequencies and with external catalogs by position) | Turns the readings' location information into one researcher-facing list of places and genes. | A single list of places flagged by many independent law-referenced readings, named with genes, is new. |
| [The nucleosome footprint as a witness of a called cell's presence](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) | calibration on the brightest source and confirmation at an independent band | Evidence family 3 (different physics): confirms or refutes a called cell from how its chromatin protects DNA, with no methylation involved. | Published fragmentomics estimates tissue shares from coverage; using the footprint to confirm or refute each methylation-called cell, calibrated in the sample, is new. |
| [Fragment places: footprint blocks and size bins, named with their genes](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) | maps from independent observables cross-matched by position (the thermal SZ map beside the CMB maps; source lists matched across bands) | Gives the fragment channel the same place-by-place, gene-named output as the other readings. | Footprint and size places sorted beside methylation places in one gene-named table is new. |


</details>

## Methods from other fields and from this work

<details><summary><b>Show: Methods from other fields and from this work</b></summary>


Methods that do not come from cosmology: the methods of this work first, then every other instrument of this release with the field its method comes from, as credited in its Handbook row.

| Method of this work | From | What it does here | In DNA methylation | Source |
|---|---|---|---|---|
| **Balanced-ratio null channel (symmetrical components)** | electrical power engineering; gravitational-wave interferometry | splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares | no use in DNA methylation found | Fortescue 1918 Trans. AIEE 37:1027; the LISA T (null) channel, Tinto, Estabrook & Armstrong 2002 Phys. Rev. D 65:082003 |

26 instruments:

| Instrument | Where its method comes from | What it does here |
|---|---|---|
| [Calibrated uncertainty of each share](../5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20) | Block resampling for dependent data: Künsch, Annals of Statistics 17, 1217-1241 (1989); Efron and Tibshirani, An Introduction to the Bootstrap (1993). | Makes each cell type's share, its error and its 90% interval in a Deconvolver read come from the same called-cell refit, by block resampling over CpG blocks and posterior draws, so the interval stated for a plasma cell share is calibrated ... |
| [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01) | Reference-based deconvolution: MethAtlas/UXM/CelFiE. | Splits a mixed sample, such as plasma cfDNA, into the share of DNA from each cell type with an error on every share, so that a change in mixture is never read as a change in a cell's operating point. |
| [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47) | Reference-based deconvolution: MethAtlas/UXM/CelFiE. | Splits a mixed sample, such as plasma cfDNA, into the share of DNA from each cell type with an error on every share, so that a change in mixture is never read as a change in a cell's operating point. |
| [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04) | Houseman / EpiDISH NNLS. | Deconvolves a bulk array sample into the shares of each blood or atlas cell type at the atlas marker CpGs (non-negative least squares against reference profiles), answering which cells are present before each one is scored on IAM's Law. |
| [Array composition (constrained internal linear combination)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33) | Delabrouille J., Cardoso J.-F., Le Jeune M., Betoule M., Fay G. & Guilloux F. | Separates an array sample into its component cell types by weighting probes to isolate each type (needlet internal linear combination), answering which cells are present before each is scored. |
| [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02) | Gross E. & Vitells O. | Decides which of the atlas's 74 searched cell types can be called present in a deconvolved sample, using a two-error bar per type and Benjamini-Hochberg false-discovery control so that types are not reported present by chance across a ... |
| [Deconvolution goodness of fit (residual, unexplained signal)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) | Residual null-test and jackknife practice adapted from CMB analysis methods (reference: 'residual null test, CMB jackknife practice'). | Checks, unit by unit, whether the fitted cell-type mixture explains the observed methylated and unmethylated counts, splitting the residual into the part inside the atlas span and the part outside it, so that a sample carrying a cell type, ... |
| [Sample identity / purity check (declared cell type vs measured)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09) | IAM (this work). | Compares the cell type declared on the sample sheet with the dominant type and family the Deconvolver finds, catching a mislabeled, swapped or contaminated sample before its readings are compared with any reference level. |
| [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) | UXM fragment-level deconvolution method (field_ref: UXM fragment-level). | Assigns each cfDNA fragment a probability of having come from each candidate cell type, combining the type's prior share with how well the fragment's own CpG calls match the type's reference pattern, so that each cell type's pool of ... |
| [Sibling-pair markers](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) | Credited to this work; methods documented within the chain. | Finds the CpG markers that best separate two closely related sibling cell types and reads each sequenced fragment at those markers, so that a molecule can be assigned to the right sibling before any per-cell scoring. |
| [Anomalous read detection, then tissue of origin (score first, identify after)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15) | Read-level anomaly ideas are part of the SCOREFIRST plan. | Reads cfDNA score-first: it flags fragments whose run of methylation states departs from what the law predicts at held and unmethylated CpGs, then hands only flagged fragments to tissue-of-origin assignment, so that a rare clone's ... |
| [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16) | This work; methods as credited in the applicable sections. | Scores each cell type identified in a mixture by dividing its own maintenance error by the law's reference error at its PMD fraction and domain looseness, giving a reading on the law's scale (1 the reference point, right of 1 less ... |
| [Per-cell de novo methylation rate in a mixture (bare score per cell)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17) | IAM (this work). | Scores each cell type called in a plasma mixture on its de novo methylation at its own distinguishing CpG sites against the rate the law predicts for that cell's domain looseness, the unmethylated-side half of scoring each cell on its ... |
| [Sporadic de novo errors versus coordinated methylation blocks on one read](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18) | References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. | Tests whether the methylated CpGs on one molecule look like independent stray writing (the writer's one-step selection error) or like a coordinated block written together, and searches for such blocks in both directions before assigning ... |
| [Cell-type consistency check (law fingerprint check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) | References: Lister et al., Nature 462, 315-322 (2009), doi:10.1038/nature08514. | Checks whether a found cell's own law fingerprint (its hold and stray readings) sits near the expected operating point of the cell type it was assigned, in units of that type's spread, catching misassignment or an atypical contributor in a ... |
| [Unknown cell type (reference-free deconvolution catch-all column)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) | References: Caggiano et al., Nature Communications 12, 2717 (2021), doi:10.1038/s41467-021-22901-x; Moss et al., Nature Communications 9, 5068 (2018), doi:10.1038/s41467-018-07466-6; Sun et al., Proceedings of the National Academy of Sciences 112, (2015), doi:10.1073/pnas.1508736112. | Adds a reference column for a cell type the atlas does not contain, with levels taken from the law (methylated, unmethylated or one half) on a layout solved in the sample, so that DNA from a missing cell type is absorbed there instead of ... |
| [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22) | Cristiano et al. 2019 (credited). | Measures the short-to-long cfDNA fragment ratio in domains the law sorts as loose or firm, as a fragmentomic companion to methylation for domain looseness in plasma deconvolution. |
| [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23) | Snyder et al. 2016; Doebley et al. 2022 (Griffin). | Reads the cfDNA coverage dip at each cell type's unmethylated runs (open chromatin) as a nucleosome footprint and fits plasma coverage as a mixture of these footprints, giving cell-of-origin shares independent of methylation calls. |
| [Nucleosome positioning sharpness by domain (fuzziness)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24) | Schep AN et al. 2015, NucleoATAC (credited). | Reads how tightly nucleosomes stay in phase within a domain of given looseness from the spread of fragment end positions, as an independent chromatin observable against which domain looseness can be checked. |
| [Fragmentomics versus methylation discordance per cell](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25) | Cross-checking two independent measurement instruments on the same target is standard practice in cosmology (e.g. comparing independent CMB experiments) and is borrowed here as the 'two-meter check' between fragmentomics and methylation deconvolution. | Compares the cell-type shares read from nucleosome footprints with those from methylation deconvolution on the same plasma sample, flagging a sample whose shares should not be trusted for per-cell scoring until the two instruments agree. |
| [Mixture check (second lineage above its limit)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26) | References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. | Flags a sample as mixed rather than single-lineage when a second lineage's share exceeds the mixture threshold, protecting per-cell scoring of sorted samples from a misidentified mixture. |
| [Dominant cell type and its share](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27) | References: Xie et al., Nucleic Acids Research 39, 4099-4108 (2011), doi:10.1093/nar/gkr017; Shannon et al., Bell System Technical Journal 27, 379-423 (1948), doi:10.1002/j.1538-7305.1948.tb01338.x. | Reports which cell type contributes the largest share of a sample's methylation mixture and the uncertainty on that share, so that downstream readings are attributed to the right layout. |
| [Unmethylated runs where every cell type is methylated (loss side of score first)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28) | References: Loyfer et al., Nature 613, 355-364 (2023), doi:10.1038/s41586-022-05580-6. | Counts runs of three or more unmethylated calls on fragments at CpGs that every atlas cell type holds methylated, per million fragments, and sets the law's expectation from the steady-state maintenance error beside them, the held-side ... |
| [Each cell against the person's own other cells (organ-specific departure)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29) | IAM (this work) | Does this cell depart from the person's own other cells in the same sample, by more than its own part of the person-to-person width? |
| [Shared offset of all cells of one sample (sample-level check)](../5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30) | IAM (this work) | Have all of this sample's cells moved together by more than the person's own sixth allows (a laboratory, handling or whole-person effect rather than one organ)? |
| [Foreign DNA template fit, arrays](../5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03) | References: Caggiano et al., Nature Communications 12, 2717 (2021), doi:10.1038/s41467-021-22901-x; Moss et al., Nature Communications 9, 5068 (2018), doi:10.1038/s41467-018-07466-6; Sun et al., Proceedings of the National Academy of Sciences 112, (2015), doi:10.1073/pnas.1508736112. | Tests a named outside template (for example a donor or a tumor line) as an extra column. |


</details>

## How each kind of sample is read

Every path a sample can take (plasma cell-free DNA, whole blood and tissue, purified cells, single molecules, arrays), with each instrument in the order it runs and linked to its Handbook row: [How each kind of sample is read](../5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md).

## Methods and data credited

Reference-based deconvolution: Moss J. et al. (2018) Nat. Commun. 9:5068 (meth_atlas); Loyfer N. et al. (2023) Nature 613:355 (UXM, fragment-level); Caggiano C. et al. (2021) Nat. Commun. 12:2717 (CelFiE, unknown components). Bounded least squares: Lawson & Hanson (1974). False discovery rate: Benjamini & Hochberg (1995). Methods from cosmic-microwave-background analysis: **constrained internal linear combination** (Remazeilles, Delabrouille & Cardoso 2011, MNRAS 410:2481), the matched filter that keeps one component and nulls named others; **needlet internal linear combination** (Delabrouille et al. 2009, A&A 493:835) for array composition; **stacking**; **blind component separation** for the reference-free column; **Markov chain Monte Carlo** for bounded small shares (Lewis & Bridle 2002); **null tests**. Fragmentomics, named as published: DELFI (Cristiano S. et al. 2019, Nature 570:385), windowed protection score (Snyder M.W. et al. 2016, Cell 164:57), Griffin (Doebley A.-L. et al. 2022, Nat. Commun. 13:7475), NucleoATAC (Schep A.N. et al. 2015, Genome Res. 25:1757).

