[Contents](README.md) · [Previous](DC_22_10d_the_instrument_s_own_errors_and_their_ca.md) · [Next](DC_24_12_the_retired_position_reading_stage_q.md)

## 11. Group-A, has a whole group moved: `stage_groupa.py`

**What it is for.** One person's whole-blood Methylation entropy reading cannot show a 1 % change: healthy people differ by about 2 % after the tare. The
average of a group can. Group-A compares two groups read in one series.

**Label: standard method** (two tared means, Welch's standard error; register GA1: statistics, not IAM's Law), applied to one physical
reading per person, each against its own expected value for that person's cell mix. The physics is in the readings it compares (Methylation entropy reading).
Its commissioned rule tares each reading against same-run healthy arrays, a reference the atlas rule retires; Group-A's commissioned rule is not used with the array atlas v2.1; its development route (`compare-cells`) reads each cell against the atlas alone.

**How it reads.** Each person is read by the one command, unchanged. Each reading is tared against healthy arrays run the same way: the
median of the healthy references on the same slide when the slide holds at least 3, else of the same series. A sample is never its own
reference. Then the two groups' tared means are compared:

  difference d = mean₁ − mean₂, standard error SE = √(s₁²/n₁ + s₂²/n₂), t = d / SE.

|t| ≥ 2 is a group that moved. |t| < 2 is no difference found, and the smallest difference the design could have found (2 × SE) is
printed. Nothing is fitted.

**The physics, step by step.** Group-A is statistics (register GA1: not IAM's Law, like the Clustering reading); the physics is in the readings it
compares.

1. **Each person's reading (physics, Section 5).** Methylation entropy reading from the one command, unchanged: disorder at the identity sites over the healthy
   expectation for that person's mix.
2. **The comparison (standard method).** d = mean₁ − mean₂, SE = √(s₁²/n₁ + s₂²/n₂), t = d / SE; |t| ≥ 2 is a group that moved.
3. **The reference (open).** The commissioned rule tares each reading against same-run healthy arrays, a reference the atlas rule retires.
   Group-A's commissioned rule is not used with the array atlas v2.1; its development route (`collect-cells`, `compare-cells`) compares each cell found
   against the atlas alone, with no tare, because two groups of one series share that series' own array line and it cancels in the difference.
   Where the derivation could enter is through Methylation entropy reading's held level (M2), which arrays cannot resolve.


**Built from, tested on.** Sealed before any array was opened, then scored once on 278 healthy controls of a laboratory no instrument had
read (GSE318173): 263 read; women and men 0.36 % apart at 1.2 standard errors; a 1 % loss planted into half of them found at 7.3 standard
errors. Commissioned for groups of whole bloods run in one series, EPIC v1. Release check V10 reproduces bars 2 and 3 to every
printed digit from the committed rows. Groups in any other specimen are read and labeled preliminary.

**Why one series.** Across laboratories, untared readings differ by several percent. Two groups from two laboratories would differ by
their laboratories. The download is checked against the size GEO states: an empty or short body (GEO sometimes sends one with no error) is fetched again, up to the retries, and never read. An empty folder page from GEO is fetched again before the sample is taken to hold no molecule files.

### stage_groupa.py::_find
A person's bundle in the bundles folder (named ID_bundle.json, or ID.json as the series runner's pass 1 writes it), or in any folder below it (sequencing runs land each bundle in its own folder).

### stage_groupa.py::tare
Each reading over the median of its healthy references (same slide when there are at least 3 there, else the series), excluding itself;
records which scope was used.

### stage_groupa.py::welch
The two groups' means, counts, difference, standard error and t.

### stage_groupa.py::compare
Tares, compares and calls the result, with the smallest findable difference and the commissioning label.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### stage_groupa.py::collect
Builds one row per person from the run's report bundles and the researcher's sample list (id, slide, group column, optional
healthy_reference).

### stage_groupa.py::collect_cells
Development (Group-A against the array atlas v2.1 alone): one row per person and per cell the IAM-Deconvolver found (the bundle's cells_found rows), with the cell's share, its Methylation entropy reading against the atlas (each cell divided by its own healthy prediction) and its Clustering reading; no tare. `python3 stage_groupa.py collect-cells BUNDLE_DIR SAMPLES.csv OUT.csv`.

### stage_groupa.py::compare_cells
Development: Group-A per cell found, against the atlas alone. For each cell read in at least 3 people of each group at a share of at least 5 %, the two groups' Methylation entropy reading means are compared (welch: difference, standard error, t; groups differ when |t| >= 2). Two groups of one series share that series' own array line, so it cancels in their difference and nothing but the atlas is used as healthy. `python3 stage_groupa.py compare-cells CELLS.csv GROUP_COLUMN A B`.

[Contents](README.md) · [Previous](DC_22_10d_the_instrument_s_own_errors_and_their_ca.md) · [Next](DC_24_12_the_retired_position_reading_stage_q.md)
