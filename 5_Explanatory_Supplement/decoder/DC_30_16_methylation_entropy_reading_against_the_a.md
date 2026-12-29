[Contents](README.md) · [Previous](DC_29_15_the_development_readings.md) · [Next](DC_31_17_the_whole_genome_globe_development.md)

## 16. Methylation entropy reading against the array atlas v2.1 (development): `stage_metaa_atlas.py`

**What it is for.** Reading an isolated cell of any type the atlas holds by Methylation entropy reading, against that cell in the array atlas v2.1 instead of against
purified arrays. Run by the one command with `--metaa-atlas CELL`, and on its own when intake accepts an isolated, sorted or purified atlas
cell (Section 1, `stage_0_intake.atlas_cell_of`). Development, not commissioned: written under `development.metaa_atlas`.

**Label: from IAM's physics.** The same reading as Methylation entropy reading: mean entropy H(β) at the cell's identity sites over the entropy the reference
predicts there. A maintained methylated site sits near 0 or 1; a loss moves it toward 0.5, where H is largest, so a loss raises the reading.

**Label: standard.** The identity sites follow Methylation entropy reading's own site rule, applied to the atlas: healthy width at most 0.05 (the person-to-person
spread combined with the atlas's own uncertainty, half its 95 % range over 1.96), and a best value from 0.75 to 0.95 (methylated side) or 0.05
to 0.25 (unmethylated side); where more than 3,000 qualify on a side, the 3,000 of smallest width. A reading needs at least 90 % of them
measured. The tare (a median of at least 3 same-run healthy references, as Stage T step 2; never the sample itself) is retired and runs only to rebuild earlier records; each reading is divided by its own healthy prediction instead.

**The regions, read on every run.** Besides each cell's identity sites, this stage reads two fixed site sets the identity readings do not
reach (`territory_sets`, `territory_reading`): the islands, sites every healthy cell type keeps unmarked, and the domains, marked sites some
healthy cell types hold loosely, each on the A gauge (a reading over its healthy reference) against the array atlas v2.1 at each site's own read count. In development: read and
flagged on arrays and sequencing (INSTRUMENTS.md, In development).

**The physics, step by step.** The same steps as Methylation entropy reading on arrays (Section 5), with the array atlas v2.1 as the reference and two additions.

1. **The reference is the atlas's measured level (M4).** Each cell's identity sites by Methylation entropy reading's own rule applied to the atlas; each reading divided
   by its own healthy prediction (the atlas in this sample's mix, passed through the array's own measured line and noise).
2. **On sequencing, one scale (calibrated).** The atlas column is put in sequencing units first, sequencing = −0.0902 + 1.1026 × atlas level
   (`sequencing_term_v1.json`), because arrays read unmarked sites near 0.055 where sequencing reads 0 (M3).
3. **The islands (measured, T1).** Sites every healthy cell type keeps unmarked carry only the meter: islands error = {{canon:islands_meter_slope:.2f}}
   × meter + {{canon:islands_meter_intercept:.4f}}; the writer leaves essentially no stray marks there.
4. **The domains (a lead, T2).** Marked sites some healthy types hold loosely: derivable as Maintenance reading's steady-state maintenance error at the site's own loose share
   (intercept from M, A6; slope A7). Today read against the atlas (measured).
5. **What is open.** Each type's own level (A8); the per-site loose share the domains' derivation needs (T2).

### report_v4.py::_fam_of
Each atlas cell type's family (stage_info_sphere.FAMILIES), for the report's unexpected-cell note.

### report_v4.py::detail_tables
Changed. Three updates:
- The maintenance table has the columns value, standard error, operating range and state.
- The cells-found table's maintenance column reads `maintenance_error_rate`.
- The fourth clustering row is named by what it clusters (steady-state maintenance errors).

### report_v4.py::_f
Prints a number to a fixed number of decimals, or the value as text.

### report_v4.py::report_text
Loads the report's explanations from Runtime Matrices/Report/report_text.json, which CANON/report_text.py generates from CANON/catalog.json (the one source); read once per run.

### report_v4.py::explain
The explanation of one report section as (label, text) pairs, in a fixed order: what it measures, where it comes from, what it is compared to, the physics, why it matters, the link to the sky where there is one, and its status.

### report_v4.py::_is_seq

True when the sample was read from sequenced molecules (Maintenance reading counted reads, or sequencing values). Sets which explanation the report prints.

### report_v4.py::_ikey

Sorts the sequencing instruments in chain order.

### report_v4.py::_seq_block

One sequencing instrument's explanation: the field's terms, how it is measured, IAM's Law (the steps it rests on, with their status), where the method comes from, and the credit for every method it borrows. Text from report_text.json's sequencing part, generated from the cell instruments database.

### report_v4.py::explain_seq

The sequencing instruments printed under one report section.

### report_v4.py::instruments_seq

Every sequencing instrument with its explanation, in chain order: the report's appendix 'How each instrument works'.

### report_v4.py::_instruments_seq_html

The appendix in the HTML report, printed only for a sequencing sample.

### report_v4.py::_explain_html
Draws one section's explanation as a shaded block under its table in the HTML report.

### report_v4.py::_intro_html
Draws the report's 'How to read this report' section (the law, the ratio to healthy, the person's own reference, the methods' origin in sky mapping, and what each status means) from the same source.

### report_pdf_v4.py::_explain
Draws one section's explanation in the researcher PDF, from the same source as the HTML report.

### report_pdf_v4.py::_cellp
This function takes a value and an optional style name defaulting to "cell". It converts the value to a string, escapes HTML special characters in it, and replaces newline characters with HTML line-break tags. It returns a Paragraph object built from the processed text using the named style looked up in a styles collection. It is used to safely render arbitrary text as a formatted table or document cell.

### report_pdf_v4.py::blocks_to_flowables
This function converts a list of block tuples (each tagged "h2", "p", "note", "flag", "table", or "img") plus an optional page width into a flat list of ReportLab flowables for PDF rendering. For text-like blocks it wraps the content in a styled paragraph (escaping HTML where needed) and appends a spacer; for "table" blocks it rescales the given column widths to fit the page width, builds header and body cell paragraphs, and emits a table flowable only if there is a header or at least one data row; for "img" blocks it builds an image flowable capped to the available width, skipping it if the image cannot be built. Its purpose is to serve as the single shared layout step that turns a report's abstract block structure into the concrete flowables used by both the one-button report and the researcher report.

### report_pdf_v4.py::build_law_pdfs
Takes a pair of block collections for a researcher-facing report and a plain-language report (K and KP), along with an output path base, a sample identifier, and a header string. It builds two multi-page PDF documents using a shared page layout, footer, and typographic styles, rendering each block collection into flowable content and wrapping it with titles, explanatory notes, and a disclaimer. It returns a dictionary mapping "researcher" and "plain" to the file paths of the two generated PDFs. Its purpose is to produce paired, non-diagnostic sample reports that present a methylation-based score relative to a defined reference scale, one version detailed for research readers and one simplified for general readers.

### report_pdf_v4.py::build_law_pdfs.foot
This function draws a page footer on a PDF canvas using the ReportLab API. It takes a canvas object and a document/page-state object as arguments, saves the current graphics state, sets a small font and subdued fill color, writes a left-aligned footer line that includes a sample identifier and a "research use only, not a diagnostic test" notice, writes a right-aligned page number drawn from the page-state object, then restores the prior graphics state. It returns nothing. It is used to stamp consistent footer text and pagination onto each page of a generated sample report document.

### report_pdf_v4.py::build_law_pdfs.doc
Inner helper of build_law_pdfs: makes one PDF document of the report's blocks with the shared page template and footer.

### report_v4.py::detail_tables._cl
Adds one row to the distance-to-the-ceiling table for a reading that carries its ceiling record: the reading, its saturation, its distance to the ceiling, its turnover share, and whether its methylated sites have passed 0.5.

### report_v4.py::_sections_v5
All the new sections in their order, after the cell shares.

### stage_t_selftare.py::ruler_map
The atlas ruler: the self-tare's straight line per probe design onto the array atlas v2.1's means at sites every cell type holds alike (islands and shores never anchors). Development; off unless run_sample.py is given --ruler.

### stage_metaa_atlas.py::_flag
The development flag on every atlas reading, naming the ruler used (the array atlas v2.1 or the sequencing atlas).

### stage_metaa_atlas.py::agree_rates

The library's two molecule-end error rates (a false T on marked molecules, a false C on unmarked ones), measured where every found cell agrees: the atlas sites at which the found cells with an the array atlas v2.1 value hold at least 98 percent of the sample's DNA (by its shares) and every one of them, in sequencing units, is at most 0.1 or at least 0.9, chosen on the atlas and never on the library. On each set the library's end calls minus its inner calls give one equation (end level minus inner level = unmarked rate x (1 - inner level) - marked rate x inner level); the two sets solve both rates exactly. Physics: the error is the chemistry of the library's molecule ends, the same at every CpG, so it is measured where the state of every molecule is known. Added after four synthetics failed most for a minority cell on the marked side: sides set by the read cell's own level at its identity sites hold mostly the other cells' opposite-state molecules. Development.

### stage_metaa_atlas.py::own_level_added

The disorder a library's molecule-end error adds at the read cell's identity sites, computed at the library's own level at each site (its inner calls), not at the atlas's. The end error is measured at the same sites as the library's end-call level minus its inner-call level, in ten bins of the mixed atlas inner level. Physics: biology is the same at a molecule's end and its middle, so within a bin the difference is the library's chemistry at exactly those sites and in their actual state mix; and the disorder an error adds is steep near 0 and 1, so it must be computed where the site truly sits. Counts only; nothing fitted, no constant chosen. Added after five forms: rates measured exactly at agreement sites still left the reading moved, and a library's end error differs between site sets. Development.

### stage_metaa_atlas.py::mix_forward

The self-calibration's fourth form, the Planck forward model on the whole mixed expectation: every cell found contributes its the sequencing atlas inner level (its donors without their own molecule-end calls), mixed in the sample's shares as Methylation entropy reading mixes the atlas; the library's measured end error then flips calls in proportion to each state's share at each site (a false T on the marked share, a false C on the unmarked share), on that site's share of end calls. An end error acts on every molecule in the mix and on each site in proportion to its level, which the first three forms did not model. Development.

### run_sample.py --seq-self-cal-dump

With --seq-self-cal, writes each read cell's per-site inputs to the self-calibration (reads, end reads, end and all marked calls, the measured level, and the sequencing atlas's inner and published levels mixed in the sample's shares) to PREFIX_<cell>.csv.gz. For diagnosis: it changes no reading. Added to put a real library's inputs, site by site, into the offline model of the calibration, after the sixth form overcorrected on one library. Development.

### run_sample.py --seq-self-cal-own

With --seq-self-cal, Methylation entropy reading is the observed disorder minus the disorder the library's end error adds (own_level_added), read against the atlas's inner level mixed in the sample's shares. Every read records A_own_level and the measured bin differences beside the earlier forms. Development.

### run_sample.py --seq-self-cal-agree

With --seq-self-cal, Methylation entropy reading's expectation is every found cell's inner level mixed in the sample's shares, with the library's two end-error rates from agree_rates flipping calls in proportion to each state's share at each site (mix_forward). Every read records A_agree and the agreement-site counts beside the earlier forms. Development.

### run_sample.py --seq-self-cal-mix

With --seq-self-cal, Methylation entropy reading's expectation is mix_forward's: every found cell's inner level mixed in the sample's shares, with this library's measured end error applied in proportion to each state's share. Every read records A_mix_forward beside the other forms. Development.

### run_sample.py --seq-self-cal-disorder

With --seq-self-cal, Methylation entropy reading is the observed disorder at the cell's identity sites minus the disorder this library's measured molecule-end error adds (the counting expectation at the atlas's inner level moved by the library's end error, minus the same expectation without it), read against the atlas's inner level. An error flips whole reads at a few sites, so it is taken out as disorder, in expectation, not as a shift of each site's level. Every read records A_without, A_expectation_side, A_data_side and A_disorder_side. Development.

### run_sample.py --plant-ends

TESTS ONLY (the self-calibration synthetics). On a .pat input, known errors are planted in a copy of the file (stage_seq_values.plant_ends):
END_CT and END_TC at the outermost CpG call at each end of every molecule, ALL_CT at every call. The plant is applied first, before
--seq-trim-ends, so a planted end error sits on the library's real outermost call and a trim of that call removes it. The
report carries a PLANTED banner.

### run_sample.py --seq-end-cal

DEVELOPMENT (the self-calibration's eighth form; with --seq-self-cal). Before the cell shares, a first Deconvolver pass finds the cells
(share at least 0.01); the library's two molecule-end error rates are measured where those cells agree on the atlas (agree_rates); every
site's level is corrected for them (end_corrected_levels); the shares and every reading then use the corrected levels. The bundle's end_cal
records the first-pass cells, the rates and the mean level change. **Where IAM's Law is:** the instrument, not the law.

### stage_metaa_atlas.py::end_corrected_levels

A library's molecule-end error is a bias on a site's level, linear in it: with f the share of the site's calls that are molecule-end calls,
the observed level is m_obs = m (1 - f e_m) + (1 - m) f e_u (e_m the false-T rate on marked molecules, e_u the false-C rate on unmarked
ones), so m = (m_obs - f e_u) / (1 - f (e_u + e_m)) exactly in expectation. Every site's level is corrected so and clipped to 0-1; sites
whose denominator would fall below 0.05 keep their observed level. Counts only; nothing fitted. Development.

### run_sample.py --seq-cell

The cell type Maintenance reading reads. For --pat and --bam, when not given, the cell the IAM-Deconvolver found most of among those Maintenance reading holds a reference for (never the specimen's words). A --site-table has no Deconvolver, so its cell must be named; with none, Stage Q refuses it ('no frozen Maintenance reading position'). The genome-coverage intake stop now prints and keeps the same five parts as every other stop (release check V11).

### run_sample.py --seq-self-cal-reach

With --seq-self-cal (the seventh form, development), Methylation entropy reading is read on the library's calls past each side's reach along the molecule: at sites
the read cell holds marked, past the last call at each end; at sites it holds unmarked, past the last N calls. The healthy level is the IAM
Sequencing Atlas's own level past the same reach (its donors counted with the same trims), every found cell mixed in the sample's shares. Nothing
is modeled or corrected: both sides of the comparison pass through the same cut, because the atlas's donors carry the same molecule-end fault as
the samples. In grid terms: a distance relay's zone reach, set per side from the library's own fault profile, with the reading taken only beyond
it. Every read records A_reach beside the other forms. Development.

### run_sample.py --seq-self-cal-data

With --seq-self-cal, Methylation entropy reading is read on the library's own calls with its measured molecule-end error taken out (each site moved back by the library's end share there times its measured excess on that site's side), against the sequencing atlas's inner level, which holds no end calls. Added after the first synthetic: a ratio of disorders moves unequally when the same error enters a library that departs from 1 and its expectation. Every read records A_without, A_expectation_side and A_data_side. Development.

### stage_metaa_atlas.py::self_calibrated

Each sequencing library calibrated on its own calls, as each CMB detector was calibrated on sources in its own maps. Biology does not depend on where a CpG sits on a molecule, so the difference between a library's molecule-end calls and its inner calls at the same cell's identity sites is its chemistry alone, measured per side (a false T where the cell holds a mark, a false C where it holds none). The healthy expectation is the atlas's inner level moved by that measured end error at each site's own share of end calls. Nothing is cut and nothing is borrowed from other samples. Development (run_sample.py --seq-self-cal).

### stage_metaa_atlas.py::floor_raise
The probability that raises a library's floor from f to F: (F - f) / (1 - f).

### stage_metaa_atlas.py::_Hj
The disorder of j methylated of m reads after each unmethylated read is turned methylated with probability u (a library's floor raised).

### stage_metaa_atlas.py::ceiling_counted
The distance to the entropy ceiling on sequencing: the reading the sample would give with every site at one half, read at its own reads by the reading's own expectation; distance, headroom used and the share of sites that crossed one half. The whole-sample Methylation entropy reading ceiling on sequencing now uses this counted form too (before, the plain entropy read 1.14 on the healthy test library); a healthy sample reads 1 at any depth.

### stage_metaa_atlas.py::_cs_cell_factor

The Clustering reading limit factor of one cell, from `Runtime Matrices/CScore_Limits/cell_factors_v1.json`: measured on the array atlas v2.1's own healthy donors (the cell found at 85 % or more), the one-sided 95 % prediction limit of C over the derived limit, for cells whose donors span five or more laboratories (neutrophils 1.0314, 57 donors, 7 laboratories; monocytes 1.0062, 40 donors, 6). Healthy neutrophils carry a little real clustering in every laboratory, so the derived limit, which assumes none, is slightly tight for them. None for every other cell: the derived limit stands.

### stage_metaa_atlas.py::cscore_limits
Adds each Clustering reading reading's limit, whether it sits within it, and the rule used. Each cell: the derived limit. The whole genome: the derived limit, times the 450K platform term on a 450K array (measured once on spent healthy 450K bloods and frozen, Runtime Matrices/CScore_Limits/platform_term_450k.json; calibrated).

Each cell's limit is the derived limit times `_cs_cell_factor` where the atlas's donors measure one (limit_rule says which).

### stage_metaa_atlas.py::cscore_limit
The Clustering reading's derived healthy upper limit (development): with departures independent from site to site, C over nb = n // 10 blocks follows a scaled Beta((nb - 1) / 2, (n - nb) / 2); the limit is its 95th percentile. Nothing is measured.

### stage_metaa_atlas.py::read_on_curve
Methylation entropy reading with the array atlas v2.1 as the ruler on the array's own response curve (plan 14.14, development): identity sites chosen on the atlas; the array's mean reading and its spread at each atlas level, measured at every other site it read; its healthy mark is the expected entropy at the identity sites of a reading on that curve with that spread; Methylation entropy reading is its own mean entropy there over the mark. No cohort and no same-run references; also returns how far the array reads above its own curve at the identity sites.

### stage_metaa_atlas.py::_he
The healthy expectation of disorder at each site: on sequencing, the expected entropy of k of n reads at that site's own read count (expected_H_counts), so a site read from one molecule, which can only read 0 or 1, is not taken as order; on arrays, the entropy of the expected level.

### stage_metaa_atlas.py::_ruler
Loads the atlas ruler's frozen file once: every site's probe design (I or II), the anchor sites per design (held below about 0.05 or above about 0.95 in every one of the 79 cell types) and the atlas's values there.

### stage_metaa_atlas.py::_line_censored

Development (`--line-censored`, off by default). An array reports values between 0 and 1, so a site whose true reading
lies below 0 or above 1 is reported at the bound. Taking plain means of the anchor sites then pulls the measured line inward, and the healthy
prediction built on it misses on arrays whose line runs past a bound (Methylation entropy reading synthetic test 3, the high tail). This measures the same line, x =
a + b e with noise s, from the same anchor sites, counting each reading at 0 or 1 as known only to be at or beyond the bound (a censored-normal
likelihood). When no anchor is at a bound it returns the plain estimate unchanged. It measures the instrument at sites where every healthy
cell agrees; nothing is fitted to any reading of the sample.

### stage_metaa_atlas.py::_line_censored.nll

The negative log-likelihood the line is measured by: anchors strictly between 0 and 1 count by their normal density around a + b e; an anchor at 0 counts by the chance of a reading at or below 0, one at 1 by the chance at or above 1.

### stage_metaa_atlas.py::array_blur
Measures the array's own blur, per probe design, at its anchor sites: the straight line x = a + b e through the means of its low and high anchors against the atlas's means there, and its noise, 1.4826 times the median absolute residual from that line. Nothing is fitted to any reading; these are measurements of the array where every healthy cell agrees.


With `--line-wide` (LINE_WIDE, development): the line is measured on every site this sample's own mix holds firmly, below 0.05 or above 0.95, with the identity sites of the cells found set aside (passed as exclude), about 110,000 sites instead of the ruler's 8,000 anchors. Added when the width diagnostic showed the anchors' line moving from person to person enough to move a cell's Methylation entropy reading by about 0.25 %.

### stage_metaa_atlas.py::predicted_healthy
Methylation entropy reading's healthy reference predicted from the array itself: at each site, the disorder this array would show if the sample were exactly the atlas in its own mix, E[H(clip(a + b e + noise, 0, 1))] over the array's measured noise by 20-point Gauss-Hermite quadrature; A_pred = sum w E[H] / sum w H(e) with the whole-sample reading's weights. A healthy sample should read A / A_pred = 1, with no healthy cohort and no reference arrays. Blind spot, stated: a loss spread evenly over every site, the anchors included, looks like a weaker array.

### stage_metaa_atlas.py::cell_prediction

Each cell's Methylation entropy reading divided by its own healthy prediction, as the whole-sample reading already is: the array's own line and noise per probe design, measured once on the whole array, applied to the atlas in this sample's mix at that cell's identity sites (predicted_healthy). The row keeps A_raw and A_pred beside the ratio; a healthy cell reads 1. Added when the width synthetic showed each cell's reading carrying the array's line and noise (center 0.89, spread up to ten times the true person spread). Arrays only; on sequencing the expectation already counts the reads.

### stage_metaa_atlas.py::width_state

The state of one cell's Methylation entropy reading against that cell's healthy width measured on the array atlas v2.1's own donors read by the one command (`Runtime Matrices/Met_A_Widths/donor_widths_v1.json`): Normal within 1 plus or minus k widths, k = t(0.975, n - 1) x sqrt(1 + 1/n) for its n donors (the prediction interval for one new reading), else above or below Normal, with the distance from 1 in widths. 1 is the middle; a cell whose donors read their middle more than 2 widths from 1 carries that note and is not commissioned. Given only at a share the cell held among its donors (share_min); below it the row says the width is not measured there. Arrays only. Its synthetic: the third new-people test, met.

### stage_metaa_atlas.py::_sorted_route
The commissioning gate's test for a sorted sample: one cell type by the sample's own evidence (stage_0_intake.mixture_check on the call's found cells), never by its label. It takes the bundle; a bare specimen string is not enough to decide and returns False.

### stage_metaa_atlas.py::metaa_status

Each row of cells_found carries met_a_status: 'commissioned (record)' only when the sample took the sorted route, the row is the top cell found, that (cell, platform) is in METAA_ATLAS_COMMISSIONED's scope (COMMISSION-METAA-SORTED-01: neutrophils on Infinium 450K, monocytes on Infinium EPIC v1, against the array atlas v2.1 alone), and a state was measured against the cell's width; otherwise 'development'. The report shows it per row.

### stage_metaa_atlas.py::cscore_status

Each cells_found row's `c_status`: 'commissioned (COMMISSION-MONO450-01 ...)' when the row is the top cell found in a sorted sample, its Clustering reading limit is scaled by the cell's factor measured on the atlas's own donors, and (cell, platform) is in CSCORE_ATLAS_COMMISSIONED's scope (sorted monocytes on Infinium 450K); otherwise 'development'. Methylation entropy reading's `met_a_status` names the record of its own scope (METAA_ATLAS_COMMISSIONED's records: monocytes on 450K by COMMISSION-MONO450-01). The report's per-cell table shows both.

### stage_metaa_atlas.py::cells_found
Changed. When the maintenance block names the same cell as a row, the row carries `maintenance_error_rate`, `maintenance_error_rate_se` and `maintenance_state` in place of the old A and its state.

### stage_metaa_atlas.py::read_whole
Methylation entropy reading for the whole sample over every atlas site: the atlas mixed in the sample's own shares is the expectation, each site counts by how firmly that mix holds it (|0.5 - e|), and the reading is weighted disorder over weighted expected disorder. Reported overall and split by place (identity sites of the cells found, islands, domains, the rest), with the shift a 1 % loss would make. The per-cell readings say which cell; this one says whether the sample has departed. Development, flagged, on by default.


With `--pred-raw` (PRED_RAW; development) the healthy prediction of an array, and the A it is compared with, are read on the array's own values even when the whole-sample A is read on the atlas ruler (which `--full-chain` turns on): the healthy prediction measures the array's own line, and measuring it again on ruler-mapped values handles the array's blur twice (found in a synthetic test).

### stage_metaa_atlas.py::read_whole.one
The weighted reading over one group of sites (all, or one place), with its standard error over sites; a group with fewer than 500 sites is not read.

### stage_metaa_atlas.py::tare_shares
(development, TARE_OWN): the cord blood B column is a different life stage of the B lineage, not a near-identical reference, so the tare keeps its share and adult B's as measured; on the column's three held-out donors the measured mix read whole-sample Methylation entropy reading 0.880 to 0.988, the pooled mix 1.041 to 1.226. The mixture test for Maintenance reading still counts them as one B lineage.

Methylation entropy reading's mix for its healthy expectation on a SORTED sequenced sample: shares in the main cell's tissue family count as the main cell (the Deconvolver's main cell; a disagreeing sorted label is flagged, never used), other families only at or above SPILL_FLOOR = 0.05, megakaryocytes left out. Whole blood, plasma and tissue keep the Deconvolver's shares. Full rule, numbers, method (GUM), known-answer test, limits and how to rebuild it: the section 'The Deconvolver and Methylation entropy reading's tare on sorted sequenced samples' above (stage_metaa_atlas.METAA_TARE_TEXT).

### stage_metaa_atlas.py::territory_sets
The two sets where early cancer is known to act, by fixed rules on the array atlas v2.1 over the sites measured in all 79 cell types: islands (every cell type below 0.2) and loosely held domains (mean at least 0.75, none below 0.2, at least one between 0.2 and 0.7). Read column by column so memory stays near one column.

### stage_metaa_atlas.py::ceiling_reading
Distance to the entropy ceiling (CAN-005), derived and unfitted: a reading's saturation A_sat = sum w / sum w H(e) (every site at 1 bit), the distance (A_sat - A) / (A_sat - 1) (1 at the healthy expectation, 0 at the ceiling), and the turnover share, the weighted share of sites whose level has crossed 0.5 to the far side of their healthy state, past which the reading falls as loss continues. Attached to Methylation entropy reading for the whole sample (and each place), each cell's Methylation entropy reading, and each region.

### stage_metaa_atlas.py::territory_prediction

Each region set's reading on arrays divided by the array's own healthy prediction, as the whole-sample and per-cell readings already are: the array's line and noise per probe design (measured once on the whole array) applied to the atlas in this sample's mix at the set's sites, on the array's own values. Adds A_raw, A_pred and ratio beside A; a healthy sample reads 1. Added when healthy arrays, a sorted neutrophil among them, read the islands at 0.84 without it (1.0005 with it). Arrays only.

### stage_metaa_atlas.py::territory_reading
The sample's disorder at each set against the atlas mixed in its own shares: mean H(beta) over mean H(e), the mean level change, the standard error over sites, and how much of the set the array measures. Development, flagged.

### stage_metaa_atlas.py::plant_territory
Tests only: a constructed gain at a seeded fraction of the islands, or loss at the domains, so a test of the region readings runs through the one command.

### stage_metaa_atlas.py::absent_cells

The cells among a sample's shares whose column holds no value at any site of the ruler in use (cached per ruler). On sequencing the provisional megakaryocyte column, built on the whole genome, has none at the array atlas v2.1's sites. Used by `_cover_den`.

### stage_metaa_atlas.py::_cover_den

The share a site's cover is measured against (MIX_COVER, 0.99): the sample's shares less those of cells with no column at any site (`absent_cells`). Gaps inside a column still count against the cover. Added when every sequenced library with megakaryocytes found at 1 % or more lost every site of every reading (27 of 49 trim-reading bundles). `read_whole` names the cells set aside and their share (`absent_from_ruler`); the per-cell row of such a cell says it is not a cell of the array atlas v2.1.

### stage_metaa_atlas.py::reach_read

The seventh self-calibration form's reading: the sample's calls past each side's reach (marked side past one call, unmarked side past N) at
each identity site, the atlas's inner levels past the same reach (metaa_inner_reference at one call and at N calls) mixed in the sample's shares,
and each site's remaining call count, for Methylation entropy reading as observed disorder over the counting expectation. Returns nothing, with the reason, when the
atlas reference at N calls has not been built. Counts only; nothing fitted. Development.

### stage_metaa_atlas.py::read_in_mix_allsites
Methylation entropy reading for each cell over every the array atlas v2.1 site (development; `run_sample.py --metaa-allsites`): each site counts by the shift a loss
of that cell would make there, share × |0.5 − μ| (the chain's own shift rule), so nothing is chosen. Records the reading, its shift per 1 %
loss, its standard error over sites and its effective number of sites. The standard error is within one sample; how much healthy people
differ is measured on many healthy samples, not here.

Not called by the one button: the option that called it was deleted (no job, workflow or check used it). Listed for removal in the release's dead-code sweep.

### stage_metaa_atlas.py::departure_in_mix
The per-site departure behind Methylation entropy reading for one cell of a mixed sample: at the cell's identity sites,
H(β) − H(e), e the atlas mixed in the sample's own shares by `read_in_mix`'s rule; by site id. Used by the globe's layer for each cell.

### stage_metaa_atlas.py::_H
The entropy of a beta value in bits, clipped to [10⁻⁶, 1 − 10⁻⁶].

### stage_metaa_atlas.py::_col
One cell's atlas column (best value, the ends of its 95 % range, or the person-to-person spread) over the atlas's sites, read once.

### stage_metaa_atlas.py::width
Each site's healthy width: the person-to-person spread and the atlas's uncertainty (half the 95 % range over 1.96), combined in quadrature.

### stage_metaa_atlas.py::identity_sites
IDENTITY_OF also reads the cord blood B cell column of the sequencing atlas (three open sorted CD19+ cord blood donors of GSE116229) at the array atlas v2.1's naive B cell identity sites, as the granulocyte column at the neutrophils': v2.1 has no cord blood column, and cord blood B cells are mostly naive (about 80 % naive, 3 % memory, PMC12354479).
The cell's identity sites by the rule above (up to 3,000 per side): methylated side, then unmethylated side.

### stage_metaa_atlas.py::expected_H_counts
**Label: from IAM's physics (counting).** On sequencing, a site's level is k of the n reads that cover it. With few reads the level is 0 or 1
far more often than the true level p, and the disorder of 0 or 1 is zero, so a healthy site's measured disorder at depth n is not H(p) but
E[H(k/n)] = Σₖ C(n,k) pᵏ(1−p)ⁿ⁻ᵏ H(k/n). Methylation entropy reading's healthy expectation on sequencing values is this sum at each site's own read count, with the
atlas value as p; nothing is fitted. Checked against a 200,000-draw simulation. Above 400 reads H(p) is used (the bias there is
negligible). It was added after a depth test found Methylation entropy reading on sequencing values reading lower as depth fell. With `run_sample.py --seq-copies` (development) and the sample's copy distribution measured (`COPIES`), the expectation is taken under that copy process instead (`stage_seq_copies.expected_H_copies`): a linear-amplification library's calls are copies of fewer molecules.

### stage_metaa_atlas.py::_expected_H_binom
The exact expected entropy of k of n reads at true level p, k binomial (the expectation `expected_H_counts` returns when no copy distribution is set; above N_EXACT reads, H(p)). Derived, nothing fitted.

### stage_metaa_atlas.py::read
Methylation entropy reading against the atlas cell, untared, on the values given (the one command passes the self-tared values), with the shift a 1 % loss would
make; refuses, with the reason, a cell with no qualifying site or a sample measuring under 90 % of them. On sequencing the healthy level is the pooled one (SEQ_LEVEL: methylated over all reads of the cell's donors), not the median of the donors' own levels, which sits at exactly 0 or 1 where a donor has few reads.

Each reading also records `levels_at_identity`: the sample's and the atlas column's median level at the column's methylated and
unmethylated identity sites (recorded only, never used in A), to measure whether the atlas's levels sit nearer the middle than sequencing.

On sequencing (read counts given), the atlas column is first put in sequencing units by the atlas's own measured source term for the
published sequencing atlas (`Runtime Matrices/Atlas_V21/sequencing_term_v1.json`: sequencing = -0.0902 + 1.1026 x atlas level, clipped to
0 to 1): the atlas is on the array scale, whose unmarked sites sit near 0.055 where sequencing reads 0. Arrays are read unchanged.

### stage_metaa_atlas.py::tare
A_rel = A over the median of at least 3 same-run healthy references (never the sample), the references' spread and the detection limit.

### stage_metaa_atlas.py::specific_sites
Development, not on the one button's path: Methylation entropy reading's site rule plus one condition, that the cell's atlas value differs by at least a stated amount from every other
cell of the panel, then the tightest 3,000 a side. The count is recorded and never padded: CD4 and CD8 T cells hold nearly the same sites (at a
difference of 0.2 they keep 66 and 25 of 6,000). `read_in_mix(..., specific=DELTA)` reads on these sites (`run_sample.py --metaa-specific`).

Not called by the one button: the option that called it was deleted (no job, workflow or check used it). Listed for removal in the release's dead-code sweep.

### stage_metaa_atlas.py::read_in_mix
Methylation entropy reading for each cell of a whole blood (development, flagged in the report as preliminary until commissioned): for each cell the IAM-Deconvolver
read, its identity sites by Methylation entropy reading's rule on the atlas; the healthy expectation at those sites, the array atlas v2.1's best values mixed in this
person's own cell shares; A = mean entropy of the sample over mean entropy of the expectation; and the shift a 1 % loss of that cell's pattern
would make at this person's share of it, so a cell present in small numbers shows a small shift. Read on the values Stage T step 1 maps, as
the commissioned Methylation entropy reading is; untared. Known from exploration (GRP-014): a loss at every one of a cell's sites is partly taken up by the
Deconvolver's share of that cell, so the reading sees less loss than was planted.

On a wide panel (`--cell-panel atlas`) the expectation at each site is mixed over the cells that have an atlas value there, renormalized, and a
site counts when those cells hold at least `MIX_COVER` (99 %) of the sample's shares: before this rule, one small cell without a
value dropped the site, and on the 79-cell panel most cells lost about half their identity sites.

### stage_metaa_atlas.py::plant_all
TESTS ONLY: a constructed loss of a cell's whole pattern, every atlas site the array measured where the cell has a value moved the given share of
the way to 0.5 (`run_sample.py --plant CELL:LOSS:all`). A real loss of hold reaches every maintained methylated site, not only the identity sites.

### stage_metaa_atlas.py::plant_runs
TESTS ONLY: a constructed clustered loss, 10 runs of 30 neighboring identity sites of a cell in genome order (the frozen sky order), chosen by
a seeded draw, each moved the given share of the way to 0.5 (`run_sample.py --plant CELL:LOSS:runs`). The shape the globe's block rule is
built to see.

### stage_metaa_atlas.py::plant
A constructed loss for tests: every identity site the array measured moved 1 % of the way to 0.5, the shift `read` predicts. Used by the
series runner's `--plant metaa_atlas` and, scaled by the neutrophil share found, `--plant neutrophil_atlas`; never by a reading.

[Contents](README.md) · [Previous](DC_29_15_the_development_readings.md) · [Next](DC_31_17_the_whole_genome_globe_development.md)
