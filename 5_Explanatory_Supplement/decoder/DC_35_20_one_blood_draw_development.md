[Contents](README.md) · [Previous](DC_34_19_the_reference_globes_and_the_series_runne.md) · [Next](DC_36_21_the_sequencing_atlas_development.md)

## 20. One blood draw: `run_draw.py` (development)

**What it is for.** One blood draw, split into its buffy coat (the person's own white cells) and its plasma (cell-free DNA), read end to end:
`run_draw.py` runs the one command, `run_sample.py`, on each half with `--cell-panel atlas` (and `--seq-values` for sequencing), so every
instrument with enough to read reads, then writes the draw's joint record from the two bundles alone. The GitHub workflow `one_draw.yml` runs
it from public GEO samples with one click. Nothing in it is commissioned; every reading keeps its own flag.

### run_draw.py::is_blood
Whether an atlas cell type is a blood or bone-marrow cell, by its name.

### run_draw.py::half_args
The one command's input flags for one half: an IDAT pair, a values file, a .pat file or a GEO sample (the last two with sequencing values).

### run_draw.py::read_half
Runs the one command on one half, on the full atlas panel, and returns its bundle, or the reason it was not read.

### run_draw.py::sources
A bundle's sources: each cell type's share with its 95 % interval, and its Methylation entropy reading for each cell where read.

### run_draw.py::main
Changed. A draw's summary prints each half's maintenance error rate with its standard error, state and operating range, or the reason it was not read.

### stage_metaa_atlas.py::_clustering
The commissioned Clustering reading's statistic, unchanged: the departures in genome order, the variance of the means of blocks of 10 neighboring sites (times the square root of 10) over the variance of the sites. Departures independent from site to site give 1; departures that run along the genome give more. Only the layout counts, not the size. *Derived* (the variance of a mean of independent values).

### stage_metaa_atlas.py::_genome_order
Sorts site ids into genome order, the order of the array atlas v2.1's site list, which the planted runs and the globe use.

### stage_metaa_atlas.py::cscore_in_mix
The Clustering reading for each cell found in a mixed sample and for the whole genome (development, flagged). For every cell the IAM-Deconvolver finds: its departure map at its identity sites (the map its globe layer draws), read by the commissioned statistic. The whole-genome version reads the same at every atlas site the sample measured. Untared: healthy samples of the same series are the comparison until a tare for these readings is built. Below 1 % of the sample the C is flagged, not withheld (*stated*): there a cell's departure map is mostly the other cells'. Which cells are there is the IAM-Deconvolver's answer. It also reports the whole-genome map's correlation between neighboring sites at lags 1 to 9 (neighbor_corr), in genome order: near zero where departures are independent, as the derived limit assumes.

### stage_provisional.py::pool_hg38
Pools per-CpG methylated and total read files (GEO, GRCh38) at the array atlas v2.1's sites, through the public EPIC hg38 annotation; a position listed twice is summed.

### stage_provisional.py::column
A provisional reference column from pooled reads: the level through the atlas's own inverse transfer (as the atlas converted its sequencing readings), the spread from counting (q = (m + 1/2)/(n + 1)), the median donor spread of the 79 atlas cells, and the atlas reference's laboratory and floor terms. Nothing fitted.

### stage_provisional.py::build
Builds and saves a provisional column with its provenance (samples, annotation and column checksums); run by run_sample.py --build provisional.

### stage_provisional.py::load
Loads a saved provisional column, if one was built.

### stage_provisional.py::with_provisional
The atlas reference with provisional columns added, as a copy; the array atlas v2.1 itself is never changed.

### stage_v4.py::stage_d21_provisional
A second deconvolution with provisional columns beside the array atlas v2.1, recorded as cell_shares_provisional and flagged; the atlas's own shares are unchanged (development, plan 40.18). If it fails (for example on a constructed file with almost no methylation profile), run_sample.py records it under cell_shares_provisional with its reason and the run goes on (synthetic); it is a development reading and never stops a count.

### stage_provisional.py::column_v2
Version 2 of a provisional column (after test 1): the level from the shrunk proportion (m + 1/2)/(n + 1), the counting spread carried through the atlas's inverse transfer by the two ends of its interval (no local slope, so thin sites at the ends are not made narrow), and only sites with at least 5 reads.

### stage_provisional.py::_name_version
Reads a column name with its version ('megakaryocytes@2'); a bare name is version 1. The version is recorded in the bundle, the cell keeps its plain name.

### stage_coupling.py::read
Nearest-neighbor coupling on the A gauge (a reading over its healthy reference) (in development, plan 49.5). coupling-A is the sample's coupling (Stage Q2) over the healthy
coupling of its cell type (`Runtime Matrices/Coupling/coupling_reference_v1.json`, built from the array atlas v2.1's healthy sequencing inputs).
The gauge runs from 0 (errors never neighbors) to the ceiling `coupling_max` over the same healthy coupling (every molecule's errors in one
run), both counted. Output `coupling_a`: A, healthy, floor, ceiling, band, state, flag; without a reference, the reason.

### report_v4.py::_coupling
The report's nearest-neighbor coupling section: coupling-A's state and Normal band beside the healthy coupling of the sample's cell,
flagged in development, with its gauge; without a reference, the coupling and the reason it has no gauge position.


### report_v4.py::_deconv_tools_sec
The tools' report section: reference and markers read, the platform calibration line with its errors, goodness of fit with its part no atlas cell explains, a table per cell (share, error, 5-95 % interval, matched filter, stacked signal, q, lineage share), the unknown cell, the law channel, read-level origin. No retired wording.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_v4.py::law_rows
**Shares.** The report never prints a negative share or an interval below zero. When the bundle carries the Deconvolver's posterior, the 5-95 % posterior is printed. Otherwise the fitted share is clipped at zero and marked 'bounded at zero'. The released chain fits by weighted non-negative least squares, whose shares are never negative and sum to one. A bundle made by a sign-unconstrained fit shows a bounded sum above 100 %, and the report flags it rather than renormalising.

Cell composition: the detected cells are the Deconvolver's called cells (cell_shares.cells_called), with their shares and whole-procedure bootstrap intervals from the refit on the called cells; the sentences about a sign-unconstrained fit are removed (the solver is main's weighted non-negative fit).

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_v4.py::lab_term
**Laboratory term.** Each maintenance reading was made with one laboratory term. The report prints the term the bundle used beside the law module's current term. When they differ, re-run the sample through the one button to read it on the current term; the report does not re-scale stored readings.

### report_v4.py::ends_held
The gauge's floor and ceiling marks for a maintenance reading, from the law functions GAUGE_LOW_HELD and GAUGE_HIGH_HELD at the laboratory term the reading used and the law's steady-state maintenance error.

### report_v4.py::ends_rate
The gauge's floor and ceiling marks for a rate reading, from GAUGE_LOW_RATE and GAUGE_HIGH_RATE at the law's rate.

### report_v4.py::ends_odds
The gauge's floor and ceiling marks for an odds reading, from GAUGE_LOW_ODDS and GAUGE_HIGH_ODDS at the law's D.

### report_v4.py::build_v4_retired
Decoder entry:

This function assembles a single-sample HTML report for a DNA methylation measurement chain ("v4", retired). It takes an options/results dictionary, an output file path, and a sample identifier, and it builds an intermediate "v3" record report via a prior-generation builder, extracts that record's body content, generates figures, and composes a combined front section (metadata, researcher view, and plain-language view) with a globe visualization inserted separately. Before writing output, it strips HTML and scans the composed front-matter prose and the globe's prose/script separately against a disallowed-claims pattern, raising an error if either contains forbidden wording. Its purpose is to produce a research-use-only methylation report that clearly labels which readings are within an instrument's commissioned (pre-validated) range versus extrapolated, while enforcing that no disallowed diagnostic or claim-like language appears in the rendered text.

### report_v4.py::words
This function accepts a single value, converting it to a string (or an empty string if it is `None`), and then applies an ordered list of regex pattern-replacement pairs from `_SWAP` to that string. It returns the resulting text after all substitutions have been performed. Its purpose is to normalize text destined for a report by rewriting terms, such as retired names and the label "healthy", into the naming conventions used by the instrument database.

### report_v4.py::bget
This function takes a bundle object (typically a nested dictionary) and a dotted path string as input. It walks the path segment by segment, descending into the bundle at each step as long as the current value is a dictionary containing the next segment as a key. It returns the value found at the end of the path, or None if any segment along the path is missing or the current value is not a dictionary. It serves as a safe lookup utility for retrieving nested configuration or data values from a bundle without raising errors on missing keys.

### report_v4.py::_n
This function formats a value for display, choosing the representation based on its type. It returns a placeholder constant for `None`, converts booleans to "yes"/"no" strings, formats integers with thousands separators, and renders floats either in scientific notation for very small or very large magnitudes or as a fixed-precision decimal otherwise, trimming trailing zeros. For any other type it delegates formatting to a separate word-conversion function. It serves as a shared numeric/text normalizer for presenting methylation-related values consistently in a report or table.

### report_v4.py::_u
This function takes a single numeric argument, u. It returns the string "0" when u is exactly zero; otherwise it formats u to two significant figures if its absolute value falls between 0.001 and 10,000, or in one-decimal scientific notation outside that range. It serves as a helper for rendering a numeric value (such as a measurement uncertainty) as a concise, readable string with precision scaled to its magnitude.

### report_v4.py::_pm
`_pm(v, u, d=4)` formats one value for the report: `v` to `d` decimal places (by `_n`), followed by ± and its uncertainty `u` (by `_u`) when one is given. When `v` is `None` it returns the report's mark for a reading that was not made (`NIB`). It formats only; it computes nothing.

### report_v4.py::_sci_t
**Decoder entry**

This function takes a single numeric value (or `None`) as input. If the value is `None`, it returns a fixed placeholder token; otherwise it returns a formatted string representation of the number, rendering it in scientific notation with three decimal places when the value is nonzero and smaller in magnitude than 0.001, and in general four-significant-figure notation otherwise. It returns a string suitable for display or reporting rather than a numeric type. Its purpose is to convert raw numeric results into consistently readable text, handling missing values and very small magnitudes gracefully within a measurement or reporting pipeline.

### report_v4.py::cname
This function takes a single value, converts it to a string, and uses that string as a key to look up a corresponding entry in a dictionary named CELLNAME. If the key is found, it returns the associated value from CELLNAME; otherwise, it falls back to returning the stringified input unchanged. It returns a string in either case. Its purpose is to translate a raw code or identifier into a human-readable cell name, while still producing a usable output when no mapping exists for that identifier.

### report_v4.py::band_of
This function takes a measured value, its uncertainty, and a width parameter, and returns a multiplicative operating band along with a half-width value. It first checks that the value and uncertainty are present and that the value is positive, returning a pair of None results if not. Otherwise it converts the uncertainty to a relative (coefficient-of-variation) form, passes that together with the width into a half-width calculation, and exponentiates the resulting half-width to produce a lower and upper bound centered on a ratio of one. It is used to define the normal operating range around a nominal reading based on its relative uncertainty and a specified width setting.

### report_v4.py::_rng
This function takes a `band` argument, expected to be a two-element sequence of lower and upper numeric bounds, or a falsy value such as `None` or an empty collection. If `band` is falsy, it returns a constant named `NIB`. Otherwise it formats each of the two bound values as a string, using three-decimal fixed-point notation for magnitudes between 0.001 and 1000 and scientific notation otherwise, and returns a single string of the form "lower to upper" joining the two formatted values. It serves as a small utility for rendering a numeric range into a human-readable text label within the measurement chain.

### report_v4.py::state_of
This function takes a numeric value and a band argument that is either None or a two-element sequence of lower and upper bounds. It returns a status string: a missing-value indicator when the value is absent, a message noting no operating range when the band is absent, and otherwise one of three labels describing whether the value falls above, below, or inside the given band. It is used to classify a single measurement against a reference range, distinguishing missing data and missing ranges from in-range and out-of-range results on either side.

### report_v4.py::position
This function takes a numeric value along with a floor and a ceiling bound and returns either a sentinel value, a flagged string, or a percentage string describing the value's log-scale position between those bounds. It handles edge cases by returning a sentinel for non-positive or missing input, a caution message when the value exceeds the ceiling, and a floor label when the value falls below the floor. For values within range, it computes a signed or unsigned percentage using logarithms relative to the ceiling or floor depending on whether the value is at least one. It serves to translate a raw measurement into a human-readable description of its relative position within a defined gauge range.

### report_v4.py::_gitrev
This function attempts to retrieve the short Git commit hash of the repository located at the path stored in `HERE` by invoking `git rev-parse --short HEAD` as a subprocess. It takes no arguments, relying entirely on the external `HERE` variable for the repository location. It returns the trimmed commit hash string if the command succeeds and produces output, or the string "not recorded" if the command fails, times out, returns empty output, or raises any exception. It serves to tag or log the exact code version in use at runtime, such as for provenance tracking in a measurement pipeline.

### report_v4.py::law_rows.bnd
This function takes a dictionary `c` describing a single cell type's estimated share (with keys such as `cell`, `share`, `standard_uncertainty`, and optionally `interval_95`), along with an external lookup `dtc` that may hold posterior interval data keyed by cell name. It returns a new dictionary giving the cell name, a point estimate (`share`), lower and upper bounds (`lo`, `hi`), the propagated uncertainty, and a text label (`basis`) describing which source and method produced the bounds. If posterior interval data is available for that cell, it uses the 5th/95th percentile values and median as the preferred estimate; otherwise it falls back to the fit value and its stated 95% interval. In all cases the returned share and bounds are clipped to be non-negative, so the function's purpose is to assemble a consistent, floor-at-zero confidence interval and basis annotation for each cell's estimated proportion.

### report_v4.py::law_rows._rd
It takes a single value, converts it to a string, and splits that string on the pipe character into separate tokens. It discards any token equal to the literal word "default," replaces underscores with spaces in the remaining tokens, and joins them back together with spaces. It passes this cleaned, space

### report_v4.py::law_text
This function takes K, a sequence of block tuples representing a document's content structure, where each block's first element labels its type (such as heading, paragraph, note, flag, or table) and the remaining elements hold its content. It extracts and concatenates all printed text from blocks of the recognized types, pulling headers and row cells from table blocks and raw text from the others, then joins everything into a single string with newline separators. Before returning, it strips out any HTML-style tags from the combined text. It is used to produce a plain-text version of the document's words so that later code can perform word-level scans or searches across the whole content.

### report_v4.py::word_scan
The function takes a text string and scans it against several pattern sources: a compiled regular expression for retired names, a claim-word pattern imported from another module, and a set of named "forbidden" rules loaded from an external JSON marks file. For each forbidden rule it checks the matched term's surrounding context window against a required "near" pattern, skips matches preceded by negation phrases such as "not," "never," or "retired," and also skips matches that satisfy an optional "unless_before" exception pattern. It returns a list of all matched substrings, with the JSON-rule matches labeled by their rule name, representing every disallowed term found in the

### report_v4.py::_html_blocks
This function takes a list of block tuples, each starting with a tag ("h2", "p", "note", "flag", "table", or "img") followed by content specific to that tag, such as text strings, a header list paired with row data, or an image reference. It returns a single string of HTML markup built by converting each block into its corresponding tag: headings, paragraphs with a class reflecting note or flag status, tables with header and data cells (escaping values and converting newlines to line breaks), and images resolved through a URI helper. Text content for paragraph-type blocks is escaped unless it already matches a restricted set of permitted inline tags, while other fields are always escaped before insertion. It serves as the rendering step that turns structured report content into a displayable HTML document fragment.

### report_v4.py::plain_rows
`plain_rows(o, sid=None)` builds the report's one-page plain summary from the bundle `o`, as a list of paragraphs and one table. It states the sample, its specimen and the chain commit that read it; the sex read from the DNA beside the sex declared in the record, or that none was declared; one sentence placing every reading on IAM's Law (1 the law's reference point, more fidelity to the left toward the floor, less fidelity to the right toward the ceiling, the green band the normal operating range); then one row per cell found, largest share first: the cell's name, its share, its maintenance reading (A_cell) and its de novo reading (B_cell), each with its place on the band (`band_of` and `state_of`, using the person-to-person spreads `SD_PERSON_LN_HELD` and `SD_PERSON_LND_BARE`). A side with too few molecules reads 'not assessable'. It computes no reading of its own; every number is the bundle's.

### report_v4.py::plain_rows.one
This function takes a numeric value, a band specification, and a side dictionary, and returns a descriptive string for reporting a single metric. When the value is missing, it returns a fallback message noting insufficient molecules if the side dictionary carries a status flag, or a generic "not in bounds" placeholder otherwise. When a value is present, it returns the value rounded to three significant figures paired with a qualitative state label derived from comparing the value against the given band. It serves to render one line of a methylation measurement result, combining a numeric readout with its categorical interpretation.

### stage_coupling.py::reference
Loads the healthy coupling reference (`Runtime Matrices/Coupling/coupling_reference_v1.json`): each cell type's healthy coupling and the
Normal band of coupling-A. Returns nothing until the reference is built, and the reading then says so.

### stage_metaa_atlas.py::seq_units
An atlas level, on the array scale, in sequencing units: a + b x level from the conversion the atlas's own build measured for the published
sequencing atlas (`Runtime Matrices/Atlas_V21/sequencing_term_v1.json`), clipped to 0 to 1. Every comparison of a sequencing sample against
the atlas goes through it: Methylation entropy reading for a sorted cell, Methylation entropy reading for each cell in a mix, and the regions.

[Contents](README.md) · [Previous](DC_34_19_the_reference_globes_and_the_series_runne.md) · [Next](DC_36_21_the_sequencing_atlas_development.md)
