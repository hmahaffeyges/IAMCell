[Contents](README.md) · [Previous](DC_24_13_two_draws_of_one_person_stage_12b.md) · [Next](DC_26_14b_the_report_s_globe.md)

## 14. The report: `report_v4.py`, `report_v3.py`, `report_figs_v4.py`, `report_pdf_v4.py`

**What it is for.** Writing what the stages measured, and nothing they did not. One self-contained HTML page per sample, and the same
report as two PDFs, built from the same rows and pictures so the formats cannot disagree.

**Label: standard method** (presentation). The report computes no reading. Every number it prints comes from the run's bundle or from
a committed reference file.

**Its parts, in page order.**

1. **The researcher view**: the reading at a glance (each instrument, the question it answers, its reading, its state and its
   commissioning status); the physics behind each reading with this run's own numbers; the cell shares; Methylation entropy reading on its
   gauge; the Clustering reading with its sky and the overlay of the sample on its healthy reference; Maintenance reading on its gauge.
2. **The plain view**: one gauge and one sentence per reading, and the sky.
3. **The technical record** (`report_v3.build`): every stage's record, the red flags, the safeguards, troubleshooting, and the
   development toolkit table.

**The gauge** (`report_figs_v4.gauge_png`). Left end the floor (derived), the Normal band around healthy 1 (measured), right end
saturation, every identity site fully scrambled (derived). Every mark is read from `Runtime Matrices/Gauge/cell_gauge_marks_v1.json`;
nothing is typed in the drawing code. On Maintenance reading's scale healthy sits close to the floor, so a magnified strip shows the band. A withheld
state draws no gauge at all. The Clustering reading has no derived ends, because it is a clustering ratio: its bar runs from scattered to clustered,
with its band.

**Commissioned or not, on every line.** A commissioned reading carries its record. Anything else is still shown and says so: "This score
is preliminary until [instrument] is officially commissioned on [cell]" (`report_v4.untested`).

**Red flags** (`report_v3.red_flags`): STOP (refused), FLAG (a commissioned call such as a clustered departure), WITHHELD (a reading not
given, with its reason), CAUTION and NOTE. They are written into the bundle as well as the page.

**Safeguards** (`report_v3.safeguards`), each PASS, FAIL or NOT_RUN on this run:
- **Rendered-claim scan:** no disease, cohort or population words in the report's prose.
- **Formula self-test:** H(0.5) = 1, H(0.25) = 0.81128, H(10⁻⁶) under 3 × 10⁻⁵.
- **Anchors**, **deconvolver conformance** and **atlas separability.**

**How to break it.** Write a disease word into a reading's text: the claim scan must fail. Remove a mark from the gauge file: the gauge
must not draw.

### report_v4.py::_law_sphere_sec
The report's IAM's Information Sphere section: every Information Sphere output for the whole sample and by job, beside its reference
(law) value, its unit and its basis (derived, calculated, measured), and the whole-genome globe's numbers; 'not run' with
the reason when the sample has no molecule file. The retired layers (hold against the self-reference line, stray marks, loose share) leave its table; the restore balance is named by its math.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_v4.py::_tl
The words the report prints for what an atlas-referenced reading is referenced to: on sequencing, 'atlas ruler; laboratory part from this sample's own reads'; on arrays, the legacy 'untared'.

### report_v4.py::_uri
A figure file as a data URI, so the page is self-contained.

### report_v4.py::_H
The entropy of a rate in bits, for the physics rows.

### report_v4.py::_sci
A number in HTML scientific notation (×10ⁿ).

### report_v4.py::_marks
Loads the gauge marks file.

### report_v4.py::_href
Methylation entropy reading's healthy reference in bits per site (0.33026), read from `metA_floors_v1_3.json`, never typed.

### report_v4.py::cellname
A cell type's display name.

### report_v4.py::untested
The line printed beside a reading outside what its instrument was commissioned on.

### report_v4.py::chip
The colored status label: commissioned, refused or withheld, not run, or development.

### report_v4.py::_glance
The at-a-glance table as HTML.

### report_v4.py::glance_rows
Changed. The maintenance row is now "Maintenance error rate": value ± standard error, state, and "development: read on IAM's Law, no control samples", or why it was not read. The clustering row on steady-state maintenance errors no longer carries the retired name.

### report_v4.py::_shares
The cell-shares section: each share with its 95 % interval and status, or the reason they were withheld.

### report_v4.py::_meta
The Methylation entropy reading section: its gauge (tared reading; an untared whole-blood reading has no gauge position) and its numbers.

### report_v4.py::_cscore
The Clustering reading section: its bar, its sky and the overlay.

### report_v4.py::_iama
Changed. The section prints:
- the maintenance error rate with its standard error and state;
- the operating range around the reference point 1;
- the measured steady-state maintenance error against IAM's Law's steady-state maintenance error at the sample's own layout;
- the laboratory's calibration term, the number of steady-state maintenance errors counted, and the scope.
It no longer prints the old band, the prediction from the fitted line, or the old counting interval.

### report_v4.py::_iama_derived
Changed. The derived-line reading is no longer carried, so the function returns an empty string. It is kept as a name for older callers.

### report_v4.py::_layout
The section 'How the losses are laid out along the molecules': run lengths (loss_run_ratio, with runs of two seen and expected), the line tile
by tile (steady-state maintenance error in firm and loose tiles), the spread over molecules (loss_dispersion), and the islands meter and clock sites (iam_a.sites).
Information only: no state uses them. Methylation entropy reading's held-site score is not printed until its null test on healthy libraries is read.

### report_v4.py::_figs
Changed. The maintenance gauge is drawn from the block: the reading, the lower and upper fixed points on its own scale, and the operating range. It is written to `<report>_gauge_maintenance.png`, with the ends labeled "lower fixed point" and "upper fixed point" and the middle labeled "reference point (IAM's Law)". It no longer recomputes a standard error from the Information Sphere's bins.

### report_v4.py::_physics
The physics section as HTML.

### report_v4.py::physics_rows
Changed. The maintenance row explains the reading on IAM's Law:
- the measured steady-state maintenance error against the law's steady-state maintenance error at the sample's own layout, and the laboratory term;
- the reading with its standard error and state;
- the bits and the holding energy (through `E_OF_EPS`);
- the gauge's lower fixed point, reference point and upper fixed point;
- the operating range.
It replaces the row built on the fitted self-reference line, which also typed the holding-energy formula by hand.

### report_v4.py::_skypair
The overlay of the sample on its healthy reference, with how sure the healthy reference is at those sites.

### report_v4.py::_plain
Changed. The plain view names the gauge "Maintenance error rate" and says it is read against IAM's Law at the sample's own layout, with no control samples.

### report_v4.py::build
**Reading the one-button report.** Every reading is placed on IAM's Law. The floor (the least writing a cell can run on, 1/(1 + e^M)) is at the left, 1 (the law's reference point) is in the middle, and the ceiling (every identity site at equal odds) is at the right. Left of 1 is more fidelity; right of 1 is less fidelity toward the full surface. A reading beyond its operating range is an exceedance to monitor and re-check, not a medical finding. Section 3 (each cell on the law) is the answer in a mixture or in plasma; section 4's whole-sample lines are summaries. Every number carries the bundle key it came from, and 'not in this bundle' means the chain did not produce that reading for this sample.

Every reading is read from its own bundle section by name: section 6 reads copies and the Information Sphere's split halves from their own sections.

### report_v3.py::_gauge
The gauge as inline HTML, drawn from the gauge marks file.

### report_v3.py::_H
The entropy of a rate in bits, for the formula self-test.

### report_v3.py::_load
Loads a chain file, or nothing if it is missing.

### report_v3.py::red_flags
Changed. The stop flag raised when the maintenance block carries a refusal is now named MAINTENANCE_NOT_READ. No other chain file reads the flag's name.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_v3.py::safeguards
The safeguards listed above.

### report_v3.py::troubleshooting
For each stop on this run, what it usually means and what to do.

### report_v3.py::toolkit_table
The development stages and whether each ran on this sample.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_v3.py::_table
A plain HTML table.

### report_v3.py::build
Changed. The technical record's stage 7 paragraph prints:
- the maintenance error rate, its standard error, state and operating range;
- the measured steady-state maintenance error against the law's steady-state maintenance error, on the laboratory term;
- the steady-state maintenance errors counted and the pipeline.
The old gauge call on the retired A is removed. The clustering paragraph is named by what it clusters.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### report_figs_v4.py::sci
A number in scientific notation for a figure.

### report_figs_v4.py::_bar
Draws one gauge bar: the gradient from the floor through healthy to the ceiling, the band, the needle and the ticks.

### report_figs_v4.py::gauge_png
Changed. Three new optional arguments:
- `ref_text`: the label at 1;
- `band_text`: the label of the band around 1;
- `needle_ha`: "auto" anchors a long needle label left near the left end and right near the right end.
Their defaults reproduce the old drawing exactly, so the other gauges are unchanged. The maintenance gauge passes its own words.

### report_figs_v4.py::cscore_png
The Clustering reading bar, scattered to clustered; the scale stretches to hold the reading.

### report_figs_v4.py::atlas_sky_png
The healthy reference of the sample's cell from the array atlas v2.1, at the same sites, in the same order and on the same pixels as the
sample's Clustering reading sky, so the two line up site for site.

### report_figs_v4.py::changes_sky_png
The sample laid over its healthy reference at Methylation entropy reading's 6,000 identity sites: the healthy cell in grays, color only on blocks that changed,
by the globe's rule (blocks of 10 neighboring sites in genome order, each block's mean departure beyond the 5 % family-wise line), so the
flat picture and the globe count the same change (healthy example blood: 0 of 597 blocks; the planted clustered loss: 44). Each pixel keeps
the block value of largest size, so a changed block is never averaged away.

### report_figs_v4.py::changes_sky_png.pext
The block value of largest size in each pixel, its sign kept, so a changed block is never averaged away by an unchanged neighbor.

### report_figs_v4.py::changes_sky_png.pmean
The mean of the values falling in each pixel.

### report_figs_v4.py::law_gauge_png
Draws one gauge per reading. The left panel runs from the floor to the ceiling with 1 in the middle; each half is on its own log scale, so the floor, 1 and the ceiling always sit at the left end, the middle and the right end. The right panel is a linear magnification around 1 that shows the operating range and the reading's k = 2 interval; an arrow marks a reading beyond the magnified window. The ends are passed in by the caller and nothing is typed in the figure code.

### report_figs_v4.py::law_pos
This function takes a numeric value along with a lower floor and an upper ceiling bound, and returns a gauge position scaled to the range [0, 1], or None if the input value is missing or not finite. Values at or below the floor map to 0, a value of 1 maps to 0.5, and values at or above the ceiling map to 1, with each half of the range computed on a logarithmic scale relative to its boundary. It is used to convert a raw measurement into a normalized position for display on a bounded gauge, such as one used to visualize a ratio or score that is expected to center around 1.

### report_figs_v4.py::_short
This function takes a single numeric value and returns it as a formatted string. If the value is nonzero and its magnitude is either smaller than 0.001 or at least 10,000, it formats the number in scientific notation using the `sci` helper; otherwise it formats the number as a plain decimal with three significant figures. It serves as a compact display helper for rendering numeric results, such as measurement values or statistics, in a readable, fixed-precision form regardless of their scale.

### report_figs_v4.py::shares_png
This function takes an output path, a list of cell-type dictionaries (each with keys for cell name, share, lower bound, and upper bound), and an optional title string. It renders a horizontal bar chart with one row per cell type, drawing a bar for the estimated share and an overlaid line segment for the confidence interval (with the lower bound clipped to zero), and labels each bar with its percentage value. It saves the resulting figure as a PNG to the given output path at 200 DPI and returns that path. Its purpose is to visualize cell-type composition estimates and their uncertainty intervals from a deconvolution analysis of a DNA sample.

### report_figs_v4.py::places_png
This function takes an output path, a dictionary of places with "loss" and "gain" lists (each entry carrying a chromosome name and a start coordinate), and an optional title string. For each category it plots one point per place, positioning points by chromosome along the x-axis and by start coordinate (converted to megabases) along the y-axis, with loss and gain offset to either side of each chromosome tick and colored differently. It saves the resulting scatter plot as a PNG image to the given output path and returns that path. It is used to visualize, across all chromosomes, where lost and gained genomic places fall relative to one another.

### report_pdf_v4.py::_cap

In the PDF report, a list reading longer than 400 characters (for example Methylation entropy reading for every atlas cell type) shows its first eight entries and the count of the rest; the HTML report keeps the whole list. Table rows may split across pages (after the release check found every PDF failing on a row taller than a page).

### report_pdf_v4.py::P
A paragraph for the PDF, keeping only the tags the PDF library understands.

### report_pdf_v4.py::_img
A figure scaled to a width, or nothing if missing.

A figure is never taller than the page frame: a tall figure is scaled down whole (the shares figure once listed every atlas cell and stopped the PDF build).

### report_pdf_v4.py::_head
The PDF's heading block, with the research-use line and how to read the commissioning status.

### report_pdf_v4.py::_tbl
A PDF table.

### report_pdf_v4.py::build_pdfs
Changed. The researcher PDF's gauge heading and the plain PDF's entry name the maintenance error rate and say it is read against IAM's Law with no control samples.

### report_pdf_v4.py::build_pdfs.doc
Writes one PDF.

[Contents](README.md) · [Previous](DC_24_13_two_draws_of_one_person_stage_12b.md) · [Next](DC_26_14b_the_report_s_globe.md)
