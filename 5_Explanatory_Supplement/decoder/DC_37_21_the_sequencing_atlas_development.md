[Contents](README.md) · [Previous](DC_36_20_one_blood_draw_development.md) · [Next](DC_38_21b_the_iamcell_atlas_v3_how_to_rebuild_ever.md)

## 21. The sequencing atlas (development): `stage_seq_atlas.py`

The reference for sequenced samples, kept apart from the array atlas v2.1 (arrays), plan 35.30. Measured, not fitted: every value is counted from
healthy donors' reads at every one of the 28,217,448 CpGs of the hg19 numbering the.pat and.beta files share. The one command builds it
one block at a time (`run_sample.py --build seq-atlas --build-samples CSV --build-block START:END --build-out PARQUET`); the blocks together
are the atlas. Its inputs (a synthetic known-answer script (development record)) are the 153 healthy sequencing inputs behind IAM-Atlas
v2.1, each with its GEO.beta file, cell and sealed donor half. Each block is a parquet with the CpG index and, per cell, these columns
(uint16; levels times 10,000; 65535 is blank, where no donor of the cell has a read, and nothing is filled):
`donors`, `reads`, `meth` (methylated reads; with `reads` it gives the pooled level and its exact 95 % range), `level` (median of the donors'
levels), `spread` (the donors' standard deviation), `disorder` (each donor's binary entropy, averaged), `halfA`, `halfB` (the pooled level in
each sealed donor half; their difference is noise map 1), `readA`, `readB` (the pooled level in two random halves of every donor's reads,
seed 20261029; their difference is noise map 2, defined for a cell with one donor).

**The physics, step by step.** The sequencing atlas is measured: every value is counted from healthy donors' reads, nothing fitted.
Where IAM's Law enters a sequenced reading:

1. **Maintained methylated sites (derived, S1).** In sequencing the unmarked sites read at 0 with no array offset, so the healthy held-site level is Maintenance reading's
   derived baseline itself: 1 − ε0 = 0.95546 per site from M alone (A4), read like for like through the counter at the sample's own clustering
  (A6). The blind test met.
2. **Identity sites (measured, M4).** Methylation entropy reading on sequencing reads the atlas's measured per-type level (`metaa_seq_reference_v1.parquet`).
   Using the derived held level where a reading is at fully maintained methylated sites, recorded beside the atlas level, is still to check in this stage.
3. **The steady-state maintenance error by tile (measured, A8).** `held_reference_v1.parquet` holds each healthy cell's lone errors and chances per 2,000-CpG tile,
   so Maintenance reading in a mix (`iama_in_mix`) reads a sample against its own mix of the cells' healthy rates. The per-type rates carry each type's own
   level, open (A8).
4. **The library floor (measured; A15, A17).** At sites where every healthy cell agrees completely, an opposite call on the unmarked side is the
   writer's one selection step (1/(1 + D), A15) plus the meter (conv_fail + tc_err, A17); on the marked side a held loss also reads as one.
5. **The end calls (calibrated per library, S2).** The calls at a molecule's two ends carry the library's chemistry; the inner reference
  (`metaa_inner_reference_v1.parquet`) holds the donors' counts without them.
6. **Noise maps (statistics).** Donor half A − half B and read half A − read half B; their mean squares' difference is the healthy
   donor-to-donor part, measured.


### stage_seq_atlas.py::ref_compare

Development, run by `run_sample.py --build ref-compare --build-cell CELL[,SEQ_CELL] --bundle OUT.json`. At one cell's Methylation entropy reading identity sites, the array atlas's healthy level (the array atlas v2.1) against the sequencing atlas's pooled healthy donors (interior calls, sites with at least 10 reads): mean per-site disorder in bits, overall and by side. It shows how much of an array reference's height is the array's own response and how much the cells hold.

### stage_seq_atlas.py::domain_disorder
Each cell's mean pooled level, its disorder and the donor spread at the domains (`--build seq-domain-disorder`).

### stage_seq_atlas.py::metaa_inner_of

One cell's rows of the inner reference, by site.

### stage_seq_atlas.py::metaa_inner_reference

The sequencing atlas's level at every Methylation entropy reading identity site without the atlas's own molecule-end calls: its donors' calls after a one-call trim at each molecule end, and the end calls themselves (published minus trimmed). Built by run_sample.py --build seq-metaa-inner. Counts only. Development.

### stage_seq_atlas.py::merge_pieces
Piece folders joined block by block into one folder, so each builder sees every cell (`--build seq-merge-pieces`).

### stage_seq_atlas.py::half_floor
The mean library floor of the atlas inputs in one sealed half.

### stage_seq_atlas.py::floors_of
The recorded library floor of each named atlas input.

### stage_seq_atlas.py::input_floors
Every atlas input's library floor from its own .beta at the floor sites (`--build seq-input-floors`).

### stage_seq_atlas.py::minkowski
The three Minkowski functionals of a sphere map at each threshold: the share above, the boundary length, and the patches above minus below.

### stage_seq_atlas.py::minkowski.comps
The number of connected patches among the selected pixels (8 neighbors).

### stage_seq_atlas.py::sky_minkowski
A site-ordered map on the sphere, its Minkowski functionals, and those of shuffles of its own pixels.

### stage_seq_atlas.py::noise_minkowski
Every cell's two noise maps read by sky_minkowski (`--build seq-noise-minkowski`).

### stage_seq_atlas.py::read_block
One input's methylated and all reads over a block of CpGs: a .beta file (uint8 pairs) read locally or straight from GEO by byte range, with
retries, or an .lbeta (uint16 pairs, this stage's converted files). A file that is not the full hg19 length is refused.

### stage_seq_atlas.py::build_block
The atlas over one block: for each cell, every column above, from its donors' counts. Returns the table and a summary (each cell's donors,
halves, CpGs with reads and median reads; sites at the source files' 255-read cap).

### stage_seq_atlas.py::build_block.pooled
The pooled level of a cell's donors in one sealed half (all their methylated reads over all their reads), for the donor-half noise map.

### stage_seq_atlas.py::hg19_dictionary
The pipeline's hg19 CpG dictionary (wgbstools init_genome's CpG.bed.gz: chromosome, 1-based position, index), checked for 28,217,448 CpGs.

### stage_seq_atlas.py::lift_to_hg19
One donor's GRCh38 per-CpG read tables, pooled on GRCh38 and moved to the hg19 numbering (UCSC hg38ToHg19, pyliftover; a position that does
not move to one place is dropped and counted), each landing on the hg19 CpG whose C or G it is, so both strands add to one CpG. Written as an
.lbeta; the report counts positions read, moved and landed. Run by `run_sample.py --build seq-lift`.

### stage_toolkit.py::atlas_frame
The table the round-1 tools read (each cell's level, uncertainty and donor spread by site), served from the atlas the chain is using
(the array atlas v2.1, or the sequencing atlas for a sequenced sample); a cell the active atlas lacks stops the reading with its name.

The frame also carries each cell's interval as {cell}_ci_lo and {cell}_ci_hi (v2.1's mu_lo and mu_hi) and {cell}_n_obs (2 where v2.1 publishes a level, 0 where it does not: v2.1 publishes a level only where its own observation rule was met), the columns the array solver (stage_comp_methods.build_deconv, DeconvV2) reads. Without them the array composition by constrained ILC (W_NILC) and atlas_e could not run on the array atlas v2.1.

### stage_toolkit.py::_sky_in_mix_core
The residual sky against the sample's own mix of atlas cells (the Deconvolver's shares): each site's departure over its expected scatter
(the cells' spreads, plus the array's 0.02 or, on sequencing, counting at the site's reads), mapped on the sphere, read against the
within-chromosome block-shuffle null with the look-elsewhere statistic.

### stage_toolkit.py::sky_in_mix
The residual sky against the sample's own mix: identification-only cells (stage_metaa_atlas.ID_ONLY, the megakaryocyte column) are left out of the healthy expectation, as in Methylation entropy reading's mix rule, and recorded under left_out_id_only; the rest is _sky_in_mix_core unchanged.

### stage_seq_atlas.py::iama_in_mix
Maintenance reading for a mixed sample: the sample's steady-state maintenance errors over the number its own shares predict, tile by tile, from each cell's healthy held-error
rate in the sequencing atlas's held-error reference and the sample's own opportunities; healthy reads 1.

### stage_metaa_atlas.py::expected_H_counted
The expected disorder of a healthy sample's k of n reads when the healthy level is itself counted (m of N reads in the reference): the
beta-binomial mean of the entropy, Jeffreys' half counts; a reference level of 0 then predicts the small disorder such a level really gives.

### stage_seq_atlas.py::metaa_half_counts
Each cell's methylated and total reads at its Methylation entropy reading identity sites in each sealed donor half, summed over the healthy inputs' .beta files.

### stage_seq_atlas.py::noise_at_identity
At each cell's Methylation entropy reading identity sites, by side: noise map 1 (donor halves) and noise map 2 (read halves) as mean squares, and map 1 against the
counting its two halves' own reads predict (`run_sample.py --build seq-noise-identity`).

### stage_seq_atlas.py::beta_vs_pat
One healthy input's published .beta counts against counts taken from its own molecule file at its cell's Methylation entropy reading identity sites, and the
share of molecules covering two or more of those sites (`run_sample.py --build seq-beta-vs-pat`).

### stage_seq_atlas.py::table_to_lbeta
A published per-CpG table (hg19 or hg38; plain counts or Bismark coverage) written as .lbeta on the hg19 numbering, both strands added to one
CpG (`run_sample.py --build seq-table`).

### stage_metaa_atlas.py::donor_pair
The sample's disorder and one healthy person's expected disorder at a common depth (the smaller of the sample's reads and the deepest
donor's): both sides' reads thinned without replacement to that depth, so both are exact.

### stage_metaa_atlas.py::donor_pair.thin
The exact expected entropy of K methylated of N reads thinned without replacement to m reads (the hypergeometric), remembered per (K, N, m).

### stage_metaa_atlas.py::expected_H_mix_counts
The expected disorder of a healthy sample of a mix, from each cell's reference reads: every read from a cell of the mix, drawn without
replacement from that cell's reads, so no level is treated as exact (exactly unbiased).

### stage_metaa_atlas.py::_floor_probes

The library-floor sites by probe (Seq_Atlas floor_sites_v1, side 'unmarked': every healthy cell of the sequencing atlas unmarked there). The class floor (--floor-class) counts a sample's and its reference's false-call rate at those of them that lie inside the islands read, so a call there is a false call and never the islands' own low methylation.

### stage_metaa_atlas.py::islands_counted
The islands read with that expectation, against the donor half given, both sides at a common depth of at most 20 reads.

### stage_metaa_atlas.py::thin_H
The exact expected disorder of a site's reads drawn down to fewer reads without replacement.

### report_globe_v4.py::use_atlas
Read the globe's healthy reference from another atlas in v2.1's layout (the sequencing atlas for a sequenced sample).
The record's change_rule names the atlas the Globe read (the array atlas v2.1 for arrays; the sequencing atlas, its own donors' widths, for sequenced samples).
build also keeps the score of every fixed block of 10 neighboring sites of the frozen layout (mean standardized site score over the measured sites, and how many), written beside the bundle with --globe-blocks-out, for each block's own healthy spread; the record's sites_changed and sites_with_range hold block counts (equal to blocks_changed and blocks), kept for earlier reproduction scripts.

### stage_seq_atlas.py::bridge
Each cell's sequencing level against the array atlas v2.1's at the sites both measure (`--build seq-bridge`).

### stage_seq_atlas.py::genome_spectrum
The correlation of a map's values at two sites by the genome distance between them, in distance bands.

### stage_seq_atlas.py::noise_spectrum
Every cell's two noise maps read by genome_spectrum (`--build seq-noise-spectrum`).

### stage_seq_atlas.py::sky_mask_sites
The sites the sky statistics leave out: the sex chromosomes and the probes that cannot be placed uniquely in the genome.

### stage_seq_atlas.py::sky_null
A map in site order on the sky sphere at NSIDE 128, its band powers against its own shuffled null; the bands above it.

### stage_seq_atlas.py::noise_null
Every cell's two noise maps read by sky_null (`--build seq-noise-null`).

### stage_seq_atlas.py::noise_maps
The atlas's two noise maps at v2.1's sites per cell (donor halves; read halves) and a summary row per cell.

### stage_seq_atlas.py::noise_check
The noise columns against the committed Methylation entropy reading reference at the identity sites: the share of values identical.

### reference_globes.py::noise_sphere
The sequencing atlas's two noise maps drawn on the sky sphere per cell (`--build seq-noise-sphere`).

### reference_globes.py::noise_sphere.tex
One noise map as a sky texture on a diverging scale, gray where blank.

### stage_seq_atlas.py::range_of_average
Each cell's pooled level at a site and the 95 % range of the cell's average: donor spread over the square root of the donors times the t
quantile, or counting only for one donor.

### stage_seq_atlas.py::sphere_columns
The sky sphere's input from the sequencing atlas, in the array atlas v2.1's layout (`--build seq-sphere-cols`).

### stage_seq_atlas.py::terr_half_counts
Each cell's reads at every island site in each sealed donor half (`--build seq-terr-halves`).

### stage_seq_atlas.py::terr_counts_of
The given cells' reads at the island sites, from one donor half or both.

### stage_metaa_atlas.py::expected_H_donors
One healthy person's expected disorder at k of n reads, from healthy donors' own counts: n of each donor's reads drawn without replacement
(exactly unbiased where the donor has at least n reads), averaged over donors; differences between healthy people enter as they are.

### stage_seq_atlas.py::metaa_donor_counts
Each healthy input's own methylated and total reads at its cell's Methylation entropy reading identity sites, one row per input and site (`--build seq-metaa-donors`).

### stage_seq_atlas.py::metaa_donors_of
One cell's per-donor counts at its identity sites (sites by donors), the donor half's donors only when a half is given.

### stage_seq_atlas.py::array_columns
The sequencing atlas at every site of the array atlas v2.1, in v2.1's layout (`run_sample.py --build seq-array-cols`): each cell's counted
level and donor spread, so a sequenced sample's in-mix readings mix sequencing levels; the sites themselves are still chosen on v2.1.

### stage_seq_atlas.py::deconv_reference
The IAM-Deconvolver's reference for sequenced samples (`run_sample.py --build seq-deconv-ref`): each sequencing atlas cell's counted level
and donor spread at the array sites, marker sites chosen on the sequencing atlas by the Deconvolver's own rule; only the markers stored.

### stage_seq_atlas.py::deconv_reference_of
That reference as Stage D21 takes it (levels, spreads, cells, markers); nothing when the file is absent, and the shares then say they were
read against the array atlas v2.1.

### stage_seq_atlas.py::metaa_reference
Each cell's the sequencing atlas values at its Methylation entropy reading identity sites (`run_sample.py --build seq-metaa-ref`): the same sites Methylation entropy reading reads on
arrays, chosen by its site rule on the array atlas v2.1, so Methylation entropy reading stays one instrument, with every stored column from the built pieces, as one
long table (cell, probe, cpg, columns). Small enough to sit in the chain (`Runtime Matrices/Seq_Atlas/metaa_seq_reference_v1.parquet`).

### stage_seq_atlas.py::floor_sites
The library floor's sites (`run_sample.py --build seq-floor`): among the array atlas v2.1's sites, the CpGs where every cell of the IAM Sequencing
Atlas has at least 20 reads and reads at or below 0.05 or at or above 0.95. There a healthy cell carries no information, so an opposite call
is the library's own (unconverted DNA, sequencing error, damage).

### stage_seq_atlas.py::library_floor
A sequenced sample's library floor: at those sites, the share of opposite calls on each side and pooled, from the sample's own calls;
recorded on every sequenced sample as `development.library_floor`, flagged.

### stage_seq_atlas.py::identity_side_table

The sites `floor_by_position` reads when `run_sample.py --build seq-floor-position` is given `--build-cell CELL`: that cell's Methylation entropy reading identity sites in the sequencing atlas's Methylation entropy reading reference, each with the side the cell holds it on (level at most 0.2 unmarked, at least 0.8 marked, between left out). So the read-end split is made where Methylation entropy reading reads, not only at the floor. CELL is the cell the IAM-Deconvolver found in that library, never its label. Counts only.

### stage_seq_atlas.py::floor_by_position

The library floor counted from the molecules themselves, split by where each call sits on its molecule: at the floor sites (every healthy cell agrees completely), the share of opposite calls by the call's distance in CpGs from the nearer end of its molecule, and apart, beside a gap between the two reads of a pair. Biology does not depend on where a CpG sits on a molecule; library chemistry at the read ends does (the M-bias of end repair, as geneticists call it). It is the detector-split null test of the CMB missions on sequencing: split the data by a property the sky cannot depend on, and whatever differs is the instrument. Run alone by `run_sample.py --build seq-floor-position --build-input PAT`. The counts are also given per side (`by_side`: a false C at an unmarked site and a false T at a marked one, which are different errors), so a library's own error profile can be built into its expected value. With `--geo-pat GSM` the route fetches the sample's molecule file from GEO itself.

### stage_seq_atlas.py::floor_by_position.mh

The site-matched ratio inside `floor_by_position`: over the floor sites holding both end calls and inner calls, the end calls' opposite rate against the inner calls' at the same sites (a Mantel-Haenszel ratio, each site weighted by its calls), so the mix of sites cancels. Counts only.

### stage_seq_atlas.py::metaa_reference_of
One cell's rows of that reference, indexed by probe, levels 0 to 1 (blank as missing); nothing when the file or the cell is absent, and the
reading then says it was read against the array atlas v2.1.

### stage_seq_atlas.py::held_reference
Each healthy cell's steady-state maintenance error region by region, stored beside the sequencing atlas (`run_sample.py --build seq-held`): from each healthy
sample's held-error counts by tile (`--count-only --count-tiles`; a tile is 2,000 consecutive CpGs), summed by cell, as counts, never
ratios: donors, lone errors and their chances in all, in each sealed donor half, and in each half of every donor's molecules. A tile's held
error is its lone errors over its chances. It is the healthy steady-state maintenance error a plasma's own mix is built from: each cell's, weighted by its share.

### stage_seq_atlas.py::compare_pair
How far two samples sit from each other (`run_sample.py --build seq-pair`): at the CpGs where both have at least 5 reads, the mean level
difference, and the summed squared differences over the squared difference counting predicts (about 1 for the same cell read twice).

### stage_seq_atlas.py::compare
How far one sample sits from every cell of the atlas (`run_sample.py --build seq-compare`): at the CpGs where the sample has at least 5 reads
and every cell has a level, the mean distance between the sample's level and each cell's, cells ranked nearest first; and for each cell, the
mean distance between its two donor halves at the same CpGs. Reads the built pieces in two passes (levels first, halves only at the compared
CpGs) so a 16 GB machine holds it. Also a depth-weighted score per cell: each CpG's squared difference over the scatter counting gives it
(the sample's and the column's binomial scatter and the column's donors' spread squared), averaged, about 1 for a healthy cell of that column;
ranked as `weighted_ranked`, so a column pooled from sparse reads is not pushed away by its own counting scatter.

### stage_seq_atlas.py::geo_url
The hg19 .beta file of a published sequencing sample on GEO (used when the inputs list gives no file).

### stage_seq_atlas.py::_u16
Values to the stored uint16 form (times 10,000, clipped; blank 65535).

### stage_seq_atlas.py::_H
Binary entropy in bits, 0 at a level of 0 or 1.

### stage_conv_corr.py::load_ref
Reads Runtime Matrices/Lab_Correction/conversion_ref_v1.json, the atlas libraries' own false-mark rate (median islands meter) and the libraries it came from.

### stage_conv_corr.py::to_ref
Puts one level or gain rate on the atlas's conversion scale: q_atlas + (o - q_sample)(1 - q_atlas)/(1 - q_sample), clipped to 0 and 1. Bisulfite non-conversion turns an unmethylated CpG into a methylated call with probability q; a methylated CpG always reads methylated.

### stage_conv_corr.py::meter
The sample's false-mark rate and its counting error from the islands meter (methylated calls at CpG islands no healthy cell type methylates, on the sample's own molecules).

The sample's non-conversion comes only from a true count, unconverted non-CpG cytosines or an unmethylated spike-in (site_counts['conversion']). Methylated calls at CpG islands are never taken as non-conversion: an unnamed cell, a tumor's DNA, writes there, and the correction would have shifted every level the Deconvolver reads. On a .pat file the correction is not applied and the record says why.

### stage_conv_corr.py::record
The bundle record lab_correction: the sample's rate, its error and opportunities, the atlas's rate, the shift, what was corrected, the formula and the reference file.

### stage_conv_corr.py::apply_levels
Corrects every site level once, before the Deconvolver, so Methylation entropy reading sequencing, the Methylation entropy reading Clustering reading, the regions, the Deconvolver and mixture check and the distance to maximum disorder all read the sample on the atlas's conversion scale.

With a true non-conversion count q, every level is put on the law's scale by removing q entirely (Q_REF_CONVERSION = 0: the law's levels carry no non-conversion). Without one, the levels pass unchanged and the record says 'not applied' with the reason.

### stage_conv_corr.py::apply_rate
The same correction for one molecule-counted gain rate.

### run_sample.py::_lab_sites
The islands meter and clock counts, counted once and reused by the Maintenance reading step; the clock's gain rate is also given on the atlas's conversion scale (gain_err_on_atlas_scale).


### run_sample.py::main._short
The short calibration record attached to a reading that names an atlas cell: whether the column sits on the law, its held-side residual and its level-side residual at held places, each over the atlas laboratory's own term. The full record of each column read is kept once, in the bundle's reference block.

### run_sample.py::main._walk
Walks the whole bundle (nested records and lists, to depth 8, the reference block itself skipped) and attaches the short calibration record to every record whose 'cell' names an atlas column, whichever instrument wrote it. Collects the columns read, so the reference block can hold their full records and name those flagged.

### stage_where.py::bh
Benjamini and Hochberg (1995) at the 5 % false discovery rate. This function is unchanged.

### stage_where.py::detection_limit
At the median calls and median expected share of the tested pixels, finds the smallest departing count whose p passes the sample's cut. It reports that count as a multiple of the expected count. Because this is a median pixel, a departure exactly at the limit is named about half the time.

The smallest passing count is found by bisection between the expected count and the median calls (the tail p falls monotonically with the count), the same answer as scanning every count, in about twenty evaluations instead of up to millions.

A count whose tail is not a number (a non-integer median call count, where the binomial is undefined) never passes, as in the full scan it replaced; on integer counts the bisection returns the scan's count exactly (checked on every call of W_LOCATOR).

### stage_where.py::read
The law-null reading, kept beside the Locator as development. It takes the pixel counts C (stage_law_sphere.to_units), the law's expected point X (stage_law_sphere.expect_v3) and phi, and calls places by Benjamini-Hochberg at 5 % against counting with the sample's overdispersion mixed over one shared person width. It is not the one button's Locator: on unchanged samples it calls many places, rising with depth. W_LOCATOR checks it through run_law.

### stage_where.py::name
Names each called place from the gene library (where_units_v2.parquet; layout only). The library's unit ids are the pixel ids. The logic is unchanged, except that a missing library file now gives a printed note instead of an error.
`NAME_COLS` reads both gene relations the gene library carries, NCBI RefSeq (UCSC refGene) and UCSC known genes (knownGene with kgXref symbols): nearest gene, relation (promoter, body, intergenic), TSS distance, promoter genes and body genes from each (`*_refseq`, `*_known`). Planted check W_WHERE_NAMES.

### stage_where.py::run
The Locator in the one button. It reads the places against the measured atlas reference (read_measured), names them, writes the full place list beside the report and keeps the top 300 per side in the bundle. The law-null count is recorded beside as law_null_development. The bundle's reference record names the atlas reference rates, the measured null and the positions file. Without the law's expected point (no cell shares) it returns the same not-run reason as before.

### stage_where.py::read_measured
The Locator's reading against its measured atlas reference. Inputs: the Information Sphere's counts by place (err, opp, gerr, gopp) and the sample's cell shares. For each side the expected count at a place is the atlas reference rate there in the sample's shares (where_rates_v1, by cell type), times the sample's own rate over the reference's places, times the place's opportunities. Each place's p is a negative binomial whose variance inflation per bin of expected count was measured on the atlas's reference libraries read leave-one-out (where_null_v1; m_pval); places are called by Benjamini-Hochberg at 5 % (m_bh), with the detection limit at the median place (m_detection_limit). m_load_ref reads the reference once.

### stage_where.py::run_law
Development beside the one button: the law-null reading (read) with its places named. Kept so its planted check (W_LOCATOR) still guards the law-null reader; the one button's Locator is run.

### stage_q0_intake.py::sex_reading
The sample's sex read from its own molecules: chrX and chrY molecules per CpG, each over the autosomes' (Stage Q0's per-chromosome counts). Male when chrY is at least 0.08 and chrX at most 0.75 of the autosomes; female when chrY is at most 0.04 and chrX at least 0.80; otherwise unclear. The rule (SEX_RULE) was measured on 54 GSE186458 libraries with GEO's sex (female chrX 0.87-1.13, chrY 0.014-0.021; male chrX 0.44-0.56, chrY 0.17-0.37). A declared sex that disagrees is flagged SEX_MISMATCH and printed; the reading continues, because loss of chrY occurs in blood cancers and in older men's blood. The bundle block sex_reading also records the declared sex and age.

### stage_q0_intake.py::sex_first
Returns the bundle with 'sample_sex' as its first block: the sex read from the sample's own molecules (chrX and chrY molecules per CpG over the autosomes', SEX_RULE), the sex given in the sample record, and whether they agree (AGREES, DISAGREES, NO SEX GIVEN, READ UNCLEAR, NOT READ). The sex chromosomes, chrM and allelic sites then leave every per-CpG law reading, because a half-methylated level there comes from X inactivation or an allele, not from equal odds. A disagreement is flagged, never stopped.

### stage_metaa_atlas.py::_in_seq_atlas
Whether the sequencing atlas folder in use holds a cell (its level files at the array atlas v2.1's sites).

### stage_metaa_atlas.py::_in_v21
Whether the array atlas v2.1 holds a cell; a cell neither atlas holds (megakaryocytes) keeps no level.

### stage_metaa_atlas.py::_col_v21
One cell's the array atlas v2.1 column on the array scale, whichever atlas is in use; _col puts it in sequencing units (sequencing_term_v1) for a found cell the sequencing atlas lacks (V21_FALLBACK, on) or a shared cell named by the development option (V21_FORCE), and records the cell in V21_USED (bundle field v21_levels). Array sites only: no far islands for such a cell. The fallback applies only to cells in V21_FOUND (v2.1-only cells the array atlas v2.1's presence reading found at 1 % or more) or V21_FORCE; other callers keep no level, as before. A found v2.1-only cell does not enter the mixture readings, which take their cells from the sequencing atlas's Deconvolver.

### stage_metaa_atlas.py::_bounded
The adopted bounded transfer of the array atlas v2.1 (transfer_bounded_v21.json: monotone piecewise-linear, 42 knots, 22 cells), an array level to a sequencing level. seq_units uses it when V21_CONV is 'bounded' (development option); the default 'linear' is sequencing_term_v1; 'none' passes levels through, as the Deconvolver reads.

### (development: run_sample.main, sequencing)
On a sequenced mixture, Stage Q0's file checks and per-chromosome counts run (only Maintenance reading is turned away), so the sex reading reads mixtures too. The array atlas v2.1 presence reading puts the sample's sequencing levels on v2.1's array scale by the inverse of the adopted bounded transfer (transfer_bounded_v21.json) before the IAM-Deconvolver reads them; the reading on the levels as they are is kept as cell_shares_v21_unconverted.

### (development: stage_law_sphere.save_counts)
The saved per-unit counts keep every Information Sphere unit (592,067 over the 28,217,448 CpGs), not only the 237,850 the sphere uses, so the Locator's reference can be built over every place, including places alike in every healthy cell type. No reading changes.

### (development: stage_v4.stage_q2)
Maintenance reading's sample-shape check no longer stops the reading: a sample outside its type's healthy shape, or of a type with no shape reference, is read and carries shape_flag beside A (with explained_shape); the derived line and the Information Sphere's hold alarm follow.

### stage_metaa_atlas.py::_lab
(development): puts a healthy expectation built from the atlas onto the sample's own bisulfite conversion, e' = q_s + (e - q_atlas)(1 - q_s)/(1 - q_atlas), the exact inverse of the laboratory correction's level map (stage_conv_corr.apply_levels). The Methylation entropy reading family reads entropy, which a corrected level below 0 does not have, so these readings keep the sample's own uncorrected levels and move the expectation instead; every expectation the module builds from the atlas columns mixed in the sample's shares passes through it (Methylation entropy reading in the mix, whole-sample Methylation entropy reading, departures, C-Scores, regions, healthy predictions). LAB holds q_sample and q_atlas when the one button applied the correction to this sample (set in run_sample.py after the islands meter); when LAB is None the expectation is unchanged. The level fits (the Deconvolver's readings) take the corrected levels unclipped (apply_levels(..., clip=False)); other readings keep the clipped corrected levels.

### stage_where.py::variant_check
Not changed. It still marks a probable genetic variant at a CpG from the sample's own molecules at each named place.

### stage_where.py::_phi_of
Takes the sample's copy overdispersion either as the record from the Deconvolver tools' measure_phi (the sample's two read halves) or as a number. It returns the value to use and a small record that the bundle prints. When the overdispersion could not be measured, it uses 1 (counting alone) and says so.

### stage_where.py::_bb_sf
Gives the probability of at least x departing calls out of n at an expected share s, with variance phi times the binomial variance (beta-binomial). With phi at 1, or a pixel with fewer than 2 calls, it is the plain binomial.

Above BB_DIRECT_MAX calls (2,000) the beta-binomial tail is summed directly in log space by _bb_upper; at or below it, scipy's betabinom.sf. Grouped places carry up to millions of calls, where scipy's generic tail (one term at a time, then 1 - cdf) was both slow and inaccurate below about 1e-11.

### stage_where.py::_shift
Moves an expected share by t person-to-person widths. On the loss side the move is in ln of a held pixel's unmethylated share; on the gain side it is in ln D, the log odds of an unmethylated pixel. The widths come in as values from the law module (SD_PERSON_LN_HELD, SD_PERSON_LND_BARE).

### stage_where.py::null_p
Computes the upper-tail p of a pixel's departing calls. It mixes the counting tail (_bb_sf) over the person-to-person width with 9 Gauss-Hermite nodes. A normal approximation screens first. Pixels with z below 0.5 keep the normal tail, because a p of 0.3 or more can never reach a Benjamini-Hochberg cut. Every other pixel is computed exactly. On 592,067 pixels the reading takes about 1 s.

### stage_where.py::reading_ln
Gives a place's reading in ln: its departure from the law's point toward the full surface. On the loss side the reading is ln(observed unmethylated share / expected). On the gain side it is ln D expected minus ln D observed. The function also returns the reading's counting standard error at the law's point, including phi. A place's operating half-width is the law module's OPERATING_HALFWIDTH of this error and the person width (k = 2). A reading beyond that half-width is an exceedance.

### stage_where.py::pixel_sides
Returns, for each pixel, the calls, the methylated calls, the law's expected level e and the two sides. A pixel is tested when its expected point is finite, it has at least the Information Sphere's MIN_CALLS calls, and it is not a depth pile-up (the Information Sphere's pileup_mask). Equal odds divides the sides; it is the law's upper fixed point, CEILING_EPS. A held pixel has e above equal odds and a steady-state maintenance error defined; it counts unmethylated calls against the share 1 - e. An unmethylated pixel has e below equal odds; it counts methylated calls against the share e.

### stage_where.py::_bb_upper
P(X >= x) for a beta-binomial on n calls, summed in log space over the tail that does not contain the mean, in blocks of 4,096 terms, until a term falls below 1e-17 of the running sum; the complement is taken for a lower tail. Checked against a 50-digit computation: it agrees to about ten significant figures, including tails near 1e-24 that scipy's generic sf returns as 0.

### stage_where.py::name_cpgs
Names CpGs by their number: chromosome and hg19 position from the atlas's own per-chromosome CpG tables (tier1/x250), else from the positions file; then name_positions. No separate positions file is needed when the atlas is mounted.

### stage_where.py::_lib
Reads the gene library's rows for the given chromosomes.

### stage_where.py::name_positions
Names genome spans from the gene library: the place overlapping the span, or the nearest on the same chromosome within 10 kb, with its nearest genes (NCBI RefSeq and UCSC), promoter or body relation, island and CpG context, and the distance in bp. Unplaced spans carry a reason.

### stage_where.py::name_units
The gene-library row of each pixel id (the Globe's and the region families' places carry pixel ids).

### Atlas route on sequenced samples
### Atlas route on sequenced samples
Sequenced samples are read against the sequencing atlas only: which cells are present, their shares, every level reading and every healthy range. the array atlas v2.1 is the array atlas, built on array sites and the array scale. Two tests decided this. The presence test (six in-silico mixtures of real healthy molecules through the one button, finding ): the Sequencing Atlas read granulocytes 0.59-0.64 of a planted 0.60, T cells 0.22-0.25 of 0.25, monocytes 0.05-0.11 of 0.08, NK 0.05-0.07 of 0.07, with no false presence, also at plasma depth; v2.1 on the same samples read monocytes and NK at 0 and lung macrophages at 0.26-0.36 in every blood mixture. The agreement test (51 reads of 17 never-used healthy libraries): a sequenced sample's level on v2.1's scale differs from the Sequencing Atlas by an amount that depends on the cell type (about 2-3 % for cardiomyocytes, up to 23 % for cortical neurons), so no single conversion makes v2.1 a healthy ruler for sequencing. The v2.1 side reading and the v2.1 level fallback remain as the development option --v21-presence for later tests. Cells only v2.1 holds (marrow progenitors, eosinophils, basophils, some T and NK subsets) have no open sequenced data of their own; the report says so under 'What we could not test, and why'.

### stage_seq_atlas.py::swap_dir
(development: run_sample.py's rebuilt-atlas option (seq_atlas_dir)): reads a rebuilt the sequencing atlas in place of the committed one, for each reference the rebuilt folder holds under the same name and place as under Runtime Matrices/Seq_Atlas (the names in SWAPPABLE: in-mix sites, Deconvolver reference, Methylation entropy reading reference, held-error reference, floor sites, input floors, the per-input count tables, sphere and noise columns, the inner reference; and law_sphere/). Function defaults bound to the old path at import are repointed too. Used for a new cell's held-out test (the cord blood B column: each donor read against the atlas rebuilt without it). The bundle lists what was read from the rebuilt folder, not door-checked.

### stage_seq_atlas.py::deconv_reference_v3
The Deconvolver's sequencing reference from the sequencing atlas v3 (WIRE-DECONV): Runtime Matrices/IAMCell_v3/deconv_reference_v3.parquet, one row per marker CpG (column probe = the CpG number), '<cell>|mu' and '<cell>|sd' for each of the 74 cell types. Markers are the atlas's stable identifiers, the 50 held and 50 unmethylated with the highest brilliance at 10 calls per cell type; mu = methylated calls over calls in the atlas libraries (the identity ruler), sd = the person variance's square root with a floor of 0.01; a CpG is kept only where every type has at least 10 calls. Built by jobs/deconv_ref_v3.py from the atlas files, whose sha256 it records; checked by the reference door. Returns (R, markers) as stage_v4.stage_d21 takes it, or None when absent.

### stage_seq_atlas.py::levels_at
The sample's methylation level at each marker CpG from the chain's own per-CpG counter (stage_law_sphere.count_pat_cpg, both read halves): methylated calls over calls, only where there is at least one call. Returns the levels and the calls, keyed by CpG number. The Deconvolver and the Information Sphere read the same counts, counted once (stage_prefetch.share).

### stage_seq_atlas.py::deconvolve_v3
Cell shares of a sequenced sample on the sequencing atlas v3 (R, M from deconv_reference_v3): calls deconvolve_called, main's signed-off non-negative fit followed by the called-cell refit and the whole-procedure bootstrap.

The plasma background is not a column of the call: as a free column it absorbed the share of cells whose markers are mostly unmethylated (W5: 127/169 planted shares inside, pure cells 0.973). The unknown cell's column stays. background_level_v3 remains for the fragment channel's cross-check.

### stage_seq_atlas.py::deconvolve_called
The Deconvolver's sequencing solver on the sequencing atlas v3. (1) Main's signed-off fit: weighted non-negative least squares on every cell (stage_deconv_v21._solve), normalized, with its interval from resampled refits (marker sites resampled, each cell's profile redrawn from the reference's person spread). (2) Cells called present: Benjamini-Hochberg q <= 0.05 on z = f/se and f >= 2 se. (3) The called cells refitted alone and normalized, so absent cells no longer each take a sliver from the present ones (that sliver made present shares read about 0.009 low). (4) The interval from bootstrapping the whole procedure, calling included, so the uncertainty of which cells are present enters every share's interval. On W5's 114 samples: pure 74/74, absent-cell intervals contain 0 in 100 %, planted shares inside 94.7 %, no share below 0, shares sum to 1. boot = 0 returns the point only.

The unknown cell's column. When the atlas layout is present, the unknown cell's law levels are one more column in every fit: the all-cell fit, the call, the refit and every bootstrap replicate. It is never called away; atlas cells are called beside it (Benjamini-Hochberg over the atlas cells). Before this, the catch-all was fitted only after the cells were called, so an unnamed cell's molecules went first to absent atlas cells: in a planted mixture with an unnamed 5 % cell, two absent cells were called at 0.042 each and the unknown read 0.0. The record gives unknown_cell: its share, its all-cell fit, its 95 % interval from the whole-procedure bootstrap, and detected when the interval excludes 0. The atlas cells' shares and the unknown's sum to 1.

The plasma background: when the atlas layout is present, the background's column (background_level_v3) is one more column in every fit, beside the unknown cell's, always kept and never called away; its person spread is 0. Without it, an unmethylated background of a few percent in plasma is absorbed by absent cells whose markers are unmethylated (pd01: pancreatic delta and lung bronchus smooth muscle called at about 0.06 each, unexplained held-side loss 0.085). The record gives background: its share, its all-cell fit, its 95 % interval and detected.

Planck's order: the call reads levels already masked, calibrated by the line on the axis CpGs and weighted by the sample's own noise (prepare_v3, apply_line). After the Benjamini-Hochberg call, every called atlas cell must stand on its own stacked evidence (confirm, z >= 2) before it is kept. After the refit, the confidence map: each marker's standardized residual at the final mixture; markers beyond |z| = 3.89 (two-sided 1e-4, Commander's chi-square confidence mask) are flagged and listed (confidence_map), where the named cells cannot explain the sample. The record carries confirmation (each candidate's z and the rejected cells) and confidence_map.

Faint shares and inseparable cells. After the confirmation, the shares' posterior on the simplex is drawn (stage_deconv_tools.sample_simplex: flat prior, the zero wall kept; CosmoMC's bounded intervals, the banana), with each marker weighted at the all-cell mixture. Every called cell, the unknown cell and any cell with an all-cell share above 0.001 is read on it: detected when its posterior mean is at least 2 posterior standard deviations above 0, otherwise reported as not detected with its 95 % upper limit. A called cell the posterior does not hold above zero is not called. Called cells whose posterior shares correlate at or below the lineage convention (LINEAGE_RHO) are grouped (lineages, the Fisher directions the data cannot separate); a group's summed share and interval are the reading. Both are in confirmation.banana and confirmation.lineages.

Reliability by injection and the genome's covariance: each called cell's reliability is the share of 20 redraws of the fitted mixture, at the sample's own calls, in which the confirmation still keeps it (Planck's Monte Carlo quality assessment). The whole-procedure bootstrap draws markers in blocks of 50 in genomic order, so the intervals carry the covariance along the genome.

A second method beside the call, as Planck runs NILC beside Commander: the unconstrained inverse-variance (GLS, ILC-type) solution on every column, weighted at the final mixture; each called cell's GLS share and standard error are recorded (confirmation.second_method), and it agrees when its GLS share is at least 2 standard errors above 0.

Each called share's 95 % interval is the wider of its two evaluations of the same quantity: the whole-procedure block bootstrap and the bounded posterior on the simplex (the banana), as the share's uncertainty is the larger of its Type A and Type B evaluations elsewhere in the chain. The bootstrap alone missed the trade between a small called cell and the unknown-cell column.

The marker halves (evidence family 2): the markers are split into two halves by alternating genome blocks of HALF_BLOCK = 10,000 CpG numbers (about 1 Mb), and each half is fitted alone with the signed-off fit and its inverse-variance error. As Planck reads half-missions, detection stays with the full call; the halves test consistency: a called cell is supported when it shows in each half (share at least 1 SE) and the halves agree within 2 combined SE. Recorded under confirmation.halves.

site_num: on arrays each probe's CpG number from the atlas's key, used for the marker halves' genome blocks and the block bootstrap's genome order; sequencing markers are already CpG numbers.

### stage_seq_atlas.py::_bh_called
Benjamini-Hochberg at q = 0.05 on one-sided p-values: True for the cells called present.

### stage_seq_atlas.py::deconvolve_called.call
Inner helper: the cells called present at a set of shares (Benjamini-Hochberg q <= 0.05 on z = f/se, and f >= 2 se).

### stage_seq_atlas.py::deconvolve_called.refit
Inner helper: the called cells refitted alone by main's weighted non-negative solver and normalized; uncalled cells read 0.

### stage_seq_atlas.py::detect_table_format
The format of a per-CpG file from its first data line: six columns = Bismark coverage; four columns with a decimal fourth value, or a third column one or two past the second with a fourth of at most 100 = a bedGraph of levels; four whole numbers = a CpG table (chrom, position, methylated, all reads). Track and comment lines are skipped. A file it cannot place stops with a plain message asking for --coverage-format.

### stage_seq_atlas.py::unknown_level_v3
The unknown cell's level at each v3 marker: the law's level of the state most atlas cells carry there (held at 1 - T eps(x, L), unmethylated at the stray level, loose at equal odds), at the marker's median looseness over the atlas cells and the atlas cells' median loose share, kappa pooled (stage_deconv_tools.unknown_column). The markers are the atlas cells' identity marks, so a cell the atlas does not name carries none of them and sits in the majority state at each. Cached per atlas; None without the atlas layout.

### stage_seq_atlas.py::deconvolve_called._unk
The unknown cell's record from a share vector: its share, its all-cell fit, and, when the bootstrap ran, its 95 % interval and detected (the interval's lower end above 0). NOT_AVAILABLE with the reason when the atlas layout gave no column.

### stage_seq_atlas.py::background_level_v3
The plasma background's level at each v3 marker (AT17, the CMB foreground template): a fully unmethylated writer, at the law's stray level 1/(1 + D(x, L, kappa)) at the marker's median looseness over the atlas cells and their median loose share, kappa pooled. Cached per atlas; None without the atlas layout.

### stage_seq_atlas.py::prepare_v3
Stages 1-3 of identification, before the call, in Planck's order. 1. Masks: markers on a set-aside bit (sex chromosomes, chrM, allelic candidates) leave the call, as Planck masks the Galactic plane before calibrating. 2. The platform calibration line: level_read = a + b level_law, read on the atlas's all-held and all-bare CpGs (percell_ref_v3.npz), which every cell holds alike and so carry no identity; their expected levels are the law's (tier1 law_level, median over the cells, weighted by the sample's calls). Two points give b = (held read - bare read) / (held law - bare law) and a = bare read - b x bare law, each with its binomial standard error. b below 1 is a gain below 1 or an admixture of fully unmethylated DNA (the plasma background): on bisulfite levels they act the same, so the line removes the background before the call; a is the false-mark offset. 3. Noise: the sample's own overdispersion phi from its two read halves at the markers (measure_phi); each marker's calls enter the call's weights as calls / phi. Returns the kept markers, their levels and effective calls, the line and the record (bundle identification_prep).

The certificate: the line also records the held-axis loss ratio (1 - held read)/(1 - held law), the laboratory's held-call term with any admixture in it, and 1 - b with its standard error. The read halves' null test: phi within 1 + 2 sqrt(2/units) means the half-difference reads counting alone.

### stage_seq_atlas.py::apply_line
The calibration line applied: the call reads (level - a) / b, clipped to [0, 1]. Levels pass unchanged when the line was not read, or when b is implausibly small (0.2 or less).

### stage_seq_atlas.py::deconvolve_called._var
Each marker's variance at a fitted mixture: the cells' person spread at their shares, the laboratory term, and counting p(1 - p)/n at the mixture's predicted level; and the predicted level itself.

### stage_seq_atlas.py::deconvolve_called.confirm
Stage 6, each candidate confirmed on its own evidence: for every called atlas cell, the other called cells (and the unknown cell) are refitted without it, and the cell's contrast against what they predict, d = its reference level - the prediction, is stacked over every marker with matched weights 1/variance: z = sum d (level - prediction) / v / sqrt(sum d^2 / v). The cell is kept only when z >= 2 (k = 2). A cell that fails is not called, in the point and in every bootstrap replicate, and its share returns to the cells that remain and the unknown cell. This evidence does not use the cell's fitted share, so an absent cell that only absorbs what nothing else explains is not kept.

### stage_seq_atlas.py::deconvolve_called._f
The union-find root of a called cell in the lineage grouping (path halving).

### stage_seq_atlas.py::deconvolve_called._blocks
One bootstrap draw of the markers in blocks of 50 consecutive markers in genomic order (a block bootstrap), so the call's intervals carry the person-to-person covariance along the genome.

### stage_seq_atlas.py::counts_on_line
The effective calls on the calibrated scale: a level divided by the line's gain b has its counting variance multiplied by 1/b^2, so each marker's effective calls become n b^2. Unchanged when the line was not applied. Without it the call's weights were too large by 1/b^2 on any sample with b below 1 (every plasma sample), which showed as a chi-square per marker of 1.49 on the planted check (1.23 after) and as false flags in the confidence map.

### stage_seq_atlas.py::drop_cells
The sequencing reference (R, M) without named cells: their columns leave every table of R, the cell list is filtered, the markers stay (a dropped cell's markers still inform the unknown-cell column).

### stage_metaa_atlas.py::expected_H_spread
(development: run_sample.py's spread option): the expected disorder at each site of a sequenced sample when its level is drawn around the healthy level with the atlas's person-to-person spread (variance v) and then read as k of n reads, k ~ BetaBinomial; the exact binomial where v is 0. With SPREAD on it replaces the copy correction for whole-sample Methylation entropy reading, the regions and Methylation entropy reading in the mix: the copy correction read uneven floor sites as copies where there were none, and a conversion error moved it; the spread is measured by the atlas itself.

### stage_metaa_atlas.py::_spread
The variance of a healthy sample's level at each site, sum_k f_k^2 sd_k^2 over the cells in the sample's shares that have a column there (each cell's donor_sd from the atlas), the shares renormalized over those cells as the expectation's own mix rule.

### stage_seq_copies.py::expected_H_copies
Used only when a sequencing library's own copy distribution is set (stage_metaa_atlas.COPIES, the development option for linearly amplified libraries; off by default, so the one button's entropy expectation is the exact binomial one). It gives the expected disorder H(k/n) at a site of healthy level e with n calls when the calls are copies of fewer molecules drawn from the measured copy distribution q: each site's molecules Poisson(n / mean(q)), each methylated with probability e and copied by q, tabulated by e in steps of 0.01 and by call count, and taken as a ratio to the same simulation without copies times the exact binomial expectation, so the tabulation's binning cancels. copy_distribution measures q from the library-floor sites, where every healthy cell holds the CpG unmarked and a false call is mostly one molecule's copies; sites holding two false molecules are removed by a Poisson deconvolution. Nothing fitted.
### stage_q2_selfref.py::held_counts
(development: run_sample.py's variant-mask option): Maintenance reading's isolated steady-state maintenance errors and chances on one held molecule. Without VMASK exactly the count used before. With VMASK (load_variant_mask, the common-variant mask in Runtime Matrices/Variant_Mask) a call at a CpG that is a common single-base variant is not a chance, so a DNA variant is not read as a lost mark; it still counts as a marked neighbor. The '.' positions of the pattern keep each call at its own CpG index.

### stage_q2_selfref.py::load_variant_mask
Reads VMASK_FILE (variant_cpg_mask_v1.npz: the sorted hg19 CpG indices whose C or G is a dbSNP 151 common single-base variant, UCSC snp151Common; built by build_variant_mask.py beside it) into a boolean array by CpG index.

### report_globe_v4.py::_drop_id_only
(development): before the globe's healthy mix is built, cells the sequencing atlas holds for identification only (stage_metaa_atlas.ID_ONLY, megakaryocytes: named by the Deconvolver, no healthy levels) are left out and the remaining shares renormalized, as the Information Sphere and the Locator do. The reference name prints the share left out. Without this, a plasma sample with any megakaryocyte share drew no globe and no information sphere. Any other cell missing from the atlas levels still stops the globe, as before.

### stage_law_sphere.py::writes_conversion
(development): the term taken out of the sample's observed gain rate so that the Information Sphere's writes (stray marks against the law) are read at the atlas's conversion (Runtime Matrices/Lab_Correction, q_ref) rather than the sample's. Uses the sample's islands meter q_s; returns None when the laboratory correction is off. The writes then read (observed - term) / (stray + q_ref (1 - stray)). On the known-answer library with a planted 1 % non-conversion, planted over unplanted moved from x1.042 to x1.0017. One extra pass over the molecules.

### stage_law_sphere.py::_writes_expect
The exact expected gain errors over opportunities on the sample's own molecules after an added conversion d, by Maintenance reading's molecule rule (b side; at least the minimum calls; unmarked class): summed over the number j of a molecule's T calls converted (binomial in d); a C between two T's survives with C(t-2, j)/C(t, j), a T between two T's becomes one with C(t-3, j-1)/C(t, j). At d 0 it equals the counter exactly.

### stage_law_sphere.py::count_pat_cpg
Counts a sample's molecules by the held-error counter's rule (count_pat_units) with one unit per CpG index (1-based), so every later pixel is an exact sum of its CpGs. Arrays of length n_cpg + 2 (28.2 million CpGs on hg19): run on a machine with a few GB of memory, never a laptop.

### stage_law_sphere.py::to_units
Sums the per-CpG counts into the Information Sphere's pixels (islands, then blocks of 50 CpGs). Identical to counting on the pixels directly, so every stage that reads pixel counts (the methylated side, the unmethylated side, the Deconvolver's tools) is unchanged.

### stage_law_sphere.py::_norm
Normalizes a cell name for matching (lower case, punctuation to spaces), so 'B cells', 'b_cells' and 'b cells' are one cell.

### stage_law_sphere.py::match_cells
Puts the sample's cell shares (the Deconvolver's names) onto the atlas v3's columns; shares are renormalised over the matched cells and the unmatched names are returned and printed.

### stage_law_sphere.py::expect_v3
The law's expected point for one sample from the IAMCell atlas v3, in the sample's own shares s_c, at every CpG: the expected level e_i = sum_c s_c law_level_c,i (the law's level per CpG, long form 1d.A2); the atlas's measured point a_i = sum_c s_c m_c,i/n_c,i; and the law's steady-state maintenance error where the mixture holds, eps_i = sum_c s_c [held] (1 - law_level_c,i) / sum_c s_c [held] (kept for the Locator). Each pixel's value is the sum over its CpGs weighted by the sample's own calls (levels) or held-error opportunities (steady-state maintenance error). The pixel's job is the region most of its CpGs carry (atlas sites layer). Reads one chromosome at a time, every file checked against the manifest. Returns None when the atlas is not available.
 The law's expected LEVEL at a held CpG is 1 - q, where q = EPS_LAB(eps) = T eps (loss_of_eps; T the laboratory's term, which enters on held molecules where it is measured; unmethylated and loose CpGs carry no term): eps is the book's steady-state maintenance error (isolated losses on methylated molecules, both neighbors marked, over interior opportunities), q the per-call loss that produces it. The atlas law_level layer holds 1 - eps at held CpGs, so this function converts it when reading.
 given the sample's qualifying molecules (mols, from held_molecules), it also builds X["exact"]: per pixel, the counter's observed isolated losses and their EXACT expectation on those molecules (expect_molecules), each molecule keyed to the pixel of its first call as the counter keys it. Each call is read at each share cell's per-call level at its CpG: held 1 - q with q = eps (no laboratory term), bare and loose the law level; cells with share >= EXACT_MIN_SHARE (0.005) enter, renormalised (X["exact_cells"]). Molecules are taken with the chromosome that holds their first call, so the atlas layers are read once.

Read by origin: beside each molecule's exact expectation, its log-likelihood under the called cells' mixture is formed from the same per-call levels; origin_weights turns it into the molecule's weight.

The laboratory's term on held calls. The exact expectation puts the atlas laboratory's term T on held calls only: each held call's per-call loss is loss_of_eps(EPS_LAB(eps)) = T eps. T is not a divisor of the whole-sample ratio: in a mixture only part of the expected isolated losses come from held calls (about a third in the known-answer samples), so dividing the whole ratio by T over-corrects (it read 1.07 where 1 was planted). With T in the expectation the reading is the counted losses over the expected, with no further division.

Held-only molecules. Each qualifying molecule is marked held-only when every one of its calls is at a CpG held by every cell in the exact expectation. X['exact_held'] carries the counter's sums on those molecules alone (with the origin weights), beside X['exact'] on all of them. On held-only molecules the law's per-site steady-state maintenance error is the whole model; the atlas laboratory reads 0.992 (95 % 0.975 to 1.013) times the law there over its 73 cell types, so its term is 1.

Each cell's own expected column: when at most ECELL_MAX = 40 cells are mixed, every cell's call-weighted level per pixel is kept (e_cell, e_cells, e_weights), so the Sphere's with-and-without witness can remove one cell and renormalize without rebuilding the expected point.

### stage_law_sphere.py::reading_v3.summ
The summary over a set of pixels used by reading_v3: pooled angle and alarm; the observed hold (the counter's rate at the pixels' interior CpGs) with kicks, phi and ATP equivalents per restore; the maintenance error rate pooled on the molecules (exact_ratio: observed over exact expected, on the laboratory's term) with its counting standard error, the losses counted and expected, chances, molecules and the expectation's step; the halves; pile-up pixels left out. Without the molecules' expectation it says so (hold_vs_law_status) and prints no maintenance error rate.

### stage_law_sphere.py::held_molecules
Added. The held-error counter's qualifying molecules, read from the sample's molecule lines by the held-error counter's rule exactly as count_pat_units applies it: only odd lines (the line index k with k % 2 = 1, every line counted, so no molecule serves both the levels and the classes), at least QUAL_MIN_CALLS calls ('.' is no call) and at least QUAL_MIN_METH of them marked ('C'). Returns flat arrays: each molecule's number of calls, each call's CpG index, whether each call is lost (not 'C'), the line's count, the counter's own isolated losses on the molecule (an interior 'T' with 'C' on both sides) and the first call's CpG index (the counter's key for a molecule). Its totals equal count_pat_units' held, err and opp on the same lines (checked on 20,000 random lines with dots and short lines). Lines are turned into arrays every 500,000 molecules, and CpG indices are kept in 32 bits, to hold memory down on deep libraries. Run as its own side-by-side pass by the one button (stage_prefetch, held_molecules).

### stage_law_sphere.py::_mol_arrays
Added. held_molecules' arrays for one batch of qualifying lines (the vectorized conversion of patterns into calls, positions and isolated losses).

### stage_law_sphere.py::_qual_kmax
Added. The most losses a molecule of L calls may carry and still qualify, from the counter's own test (L - k) >= QUAL_MIN_METH x L, evaluated with the same arithmetic so the walk and the counter agree at every length.

### stage_law_sphere.py::counter_walk
Added. For a block of molecule rows of one length L with per-call losses q (the probability a call reads unmarked), the probability the molecule qualifies and the expected isolated losses times the qualifying indicator, exact: a walk over the calls whose state is the losses so far (capped at _qual_kmax) and the last two calls; an isolated loss is scored when a lost call has a marked call on each side. Two virtual lost calls before the first keep the ends from ever being interior. Equal to a dictionary walk over every pattern (the diagnostic's walk) to 7e-16 at L = 6-30, and to stage_q2_selfref.qual_iso_expect for a constant q. Arrays only (numpy), so a whole library's molecules are walked in blocks.

### stage_law_sphere.py::exact_step
Added. The step the expectation is read at for n qualifying molecules: EXACT_STEP (1), raised to ceil(n / EXACT_MAX_MOLECULES) for very deep libraries.

### stage_law_sphere.py::expect_molecules
Added. The counter's expected isolated losses on each qualifying molecule: E = sum_c s_c E_c[isolated losses x 1{qualify}] / sum_c s_c P_c(qualify), each share cell c walked over the molecule's own calls at its own per-call level at each CpG (counter_walk), mixed by share x P(qualify | cell). The per-call losses carry NO laboratory term: every reading divides by the term afterwards (A_CONTROL_FREE), so the term stays a pure calibration factor. A call where a cell has no level takes that cell's mean over the molecule's other calls, else 0.5 (as in the diagnostic); losses are clipped to [1e-9, 1 - 1e-9]. Molecules are grouped by length and walked in blocks of EXACT_CHUNK molecule-cell rows. Every molecule carries its expectation up to EXACT_MAX_MOLECULES (3 million, about 4 minutes with 10 share cells on one CPU); above it every k-th molecule does (k = ceil(n / 3 million), exact_step), the observed count stays on every molecule, and the expectation's sampling error enters the reading's standard error (exact_ratio); the record carries the step (expectation_step). Speed: 1.3 minutes per million molecules with 10 share cells on one CPU (synthetic benchmark, 300,000 molecules of 6-40 calls).

### stage_law_sphere.py::exact_sums
Added. Per key (a Information Sphere pixel, or one key for a whole reading) the sums the reading needs: isolated losses and chances (interior calls) on every molecule; on the molecules carrying an expectation, the chances, the expected losses, and the pieces of the counting variance (sum w iso^2, w iso E, w E^2) and of the expectation's sampling error (sum w^2 E^2, w^2 E c, w^2 c^2).

With origin weights r (read by origin), each molecule counts at w x r: the whole-sample maintenance error rate is read on the molecules the called cells explain; writing no called cell gives is reported apart.

### stage_law_sphere.py::exact_ratio
Added. The pooled reading over a set of keys: observed rate (isolated losses / chances, every molecule), exact expected rate (expected losses / chances, on the molecules with an expectation), their ratio and its counting standard error, from the molecules' own residuals sum w (iso - R E)^2 (scaled to all molecules); with EXACT_STEP > 1 the ratio estimator's sampling error of the expectation is added in quadrature. Returns None when nothing is expected.

### stage_law_sphere.py::law_input
Added. Sets one run-time law input of the v3 reading for the duration of one reading and restores it after: only the law module's
calibration input `ATLAS_TERM_LAW` (the laboratory term), which every v3 reading reads at run time through `EPS_LAB` and `A_CONTROL_FREE`.
Derived constants are never varied (they follow from M); any other key is refused with the list of keys.

### stage_law_sphere.py::_shares_with
Added. The sample's shares with one cell set to a given share and the other cells scaled to the remainder in their own proportions
(names matched as `match_cells` matches them).

### stage_law_sphere.py::sweep_v3
Added. The v3 reading (`expect_v3`, then `reading_v3`) at each value of one run-time input: the laboratory
term `ATLAS_TERM_LAW`, or `share` with a cell. Inputs: the sample's per-CpG counts (`count_pat_cpg`), the pixel map, the shares, and its
qualifying molecules (`held_molecules`) for the exact expectation. Returns, per value, the status, the whole-sample record and every job's.
At the law module's own term it returns exactly what `reading_v3` returns (planted check W_SPHERE_TOOLS). Development tool; never a reading.

### stage_law_sphere.py::fit_v3
Added. The value of one run-time input that brings the sample nearest the law: the chosen summary (default
the alarm, the angle over its counting floor) at its minimum over a grid of n values, for the whole sample and each job, with the curve and
whether the minimum lies on the grid's edge.

### stage_law_sphere.py::fit_v3.best
The minimum of one summary over the fit's grid, and whether it lies at the grid's edge.

### stage_where_groups.py::load_sets
Not changed in logic. It reads the region-set layout (copy-timing domains, clock sites, islands, island runs) and gained an optional path argument. The unit ids are pixel ids.

### stage_where_groups.py::group_counts
For each group, sums over its pixels tested on the set's side: the departing calls, the calls, and the expected departing calls (calls times the law's share).

### stage_where_groups.py::read
Reads every region set the same way as single pixels. A group's p uses its summed calls and its calls-weighted expected share. The person-to-person shift enters as one shift for the whole group, because a person's shift moves every pixel together. Each group is called by Benjamini-Hochberg 5 % within its set and side, and carries its reading, operating half-width and exceedance.
Planted check (W_WHERE_GROUPS): per-group sums equal brute force; a group planted at 4 x the law's departing share is called; groups drawn on the law are not called beyond the false discovery bound.

### stage_where_groups.py::read_all
Runs every family's copy-timing sets and the default family's clock sites and islands on the sample's pixels. It uses the expected point X and phi; the measured leave-one-out null file is no longer read.

### stage_where_shape.py::unit_windows
Not changed. It gives each pixel its window from the Information Sphere's pixel layout and the chromosome boundaries (layout only): a window is a count of consecutive pixels, never a fixed number of kilobases (its span in kilobases is printed by `read_all`).

### stage_where_shape.py::count_units
One pass over the sample's molecule lines, b side (odd lines), using the chain's held-molecule rule from stage_q2_selfref:
- a held molecule has at least QUAL_MIN_CALLS calls;
- at least QUAL_MIN_METH of those calls are methylated.

For each pixel (the pixel of the molecule's first CpG), the function counts the held molecules. It also keeps every held molecule that has at least two losses (first CpG, pattern, count), because only those can carry a pair or a run.

The call signature is unchanged, so stage_prefetch's side-by-side pass still produces it. The old independent-placement keys (pairs_exp, run2_exp) are gone.

### stage_where_shape.py::read_window
Reads one kind at one window size.
- Every window with an expected count is tested.
- Windows are called by Benjamini-Hochberg at 5 % across windows.
- Each called window carries its reading in ln, its operating half-width and its exceedance flag.
- The record also gives the whole-sample reading over the tested windows and the detection limit at the median window, as a multiple of expected.

### stage_where_shape.py::read_all
Runs every kind (coupling, run_length_2, run_length_3, run_length_4plus) at every window size, on the sample's molecules or on the prefetched counts. It also gives a whole-sample reading per kind.
- Without the atlas v3 it reports "not available".
- Given counts from an earlier counter (no stored molecules), it reports "not run" and says why.
- For the planted check, q, the pixel map, the windows and the atlas folder can be passed in.

The bundle key coupling is kept. The old run_lengths (runs of 2 or more, one kind) is now three kinds.
The windows are 2,000 and 10,000 consecutive Information Sphere pixels, not kilobases (a pixel is a CpG island or 50 consecutive CpGs outside islands). Each window size now carries `pixels_per_window` and `kb_span`: the kilobases its windows cover on the genome (first CpG of the first pixel to last CpG of the last pixel) and on the sample (the same over the pixels with held molecules), median and 5-95 % range; every listed place carries `span_kb` and `span_kb_on_sample`. Positions from the atlas v3 (`cpg_pos_v3`); without them `kb_span` says NOT_AVAILABLE. No reading changes.

### stage_where_shape.py::observed
Counts, along a molecule's calls, the adjacent loss pairs and the maximal loss runs of length 2, 3, and 4 or more. Adjacency follows the molecule's calls; uncalled positions are skipped, as before.

### stage_where_shape.py::_esp
Builds the prefix and suffix elementary symmetric polynomials of the sites' odds, up to the molecule's number of losses.

### stage_where_shape.py::mol_expect
The law's expectation on one molecule.
- **Conditioning on k:** the counter keeps a molecule only when it has few enough losses, so the molecule's own count of losses k is taken as given. The chain's earlier random-placement expectation did the same.
- **Placement under independence:** the k losses fall with probability proportional to the product of the odds w = q / (1 - q) of the sites lost; the other sites are held.
- **Output:** the expected adjacent pairs, and the expected maximal runs of each length with their flanking sites held, as exact sums of these products.
- **Uniform case:** with equal q along the molecule, the pairs reduce to the random placement k(k - 1)/L.
- **Verified:** against full enumeration on 40 random molecules (4 to 10 calls, 2 to 6 losses); largest difference 2.2e-15.
- **Cost:** 21 µs for a molecule of 12 calls with 2 losses; 78 µs for 25 calls with 4 losses.

Why not the plain product sum Σ q_i q_(i+1) over all held molecules? That sum ignores the counter's held-molecule floor. The floor excludes molecules with many losses: a molecule of 6 to 9 calls can carry at most one loss. So the plain sum reads below 1 even when the sites are independent.

### stage_where_shape.py::site_q_v3
Gives each CpG's per-call loss on a held molecule, from the atlas v3 in the sample's own shares.
- For each share cell that holds the CpG (cls 1), q = loss_of_eps(EPS_LAB(1 - law_level)). This is stage_law_sphere.expect_v3's convention: the laboratory's term enters on held molecules.
- The cells' q are mixed by share. The result is NaN where no share cell holds the CpG.
- The atlas is read once per chromosome. The output is one float32 array over every CpG (about 113 MB for 28.2 M CpGs).

### stage_where_shape.py::expect_units
For each pixel, sums the observed and expected pairs and runs over the stored molecules, weighted by count.
- A site with no q of its own takes the mean of the molecule's other sites.
- A molecule with no q at all is left out.
- Both cases are counted in the record.

### stage_where_shape.py::null_p
The upper-tail p of a window's count.
- **Counting:** negative binomial with variance phi times the mean, where phi is the sample's own overdispersion from its two read halves (Poisson where phi is 1).
- **Person width:** mixed over SD_PERSON_LN_HELD from the law module, in ln of the reading, with 9 Gauss-Hermite nodes. No new width is measured.

### stage_where_shape.py::reading
Gives observed / expected (1 is the law) for one count, with:
- its counting standard error at the law's point, sqrt(phi / expected);
- the operating half-width in ln at k = 2, OPERATING_HALFWIDTH of that error and SD_PERSON_LN_HELD;
- whether the reading is an exceedance.

### stage_where_shape.py::cpg_pos_v3
Added. Each CpG's hg19 position from the atlas v3 (the law_level layer's pos column), indexed by CpG; -1 where the atlas has none.

### stage_where_shape.py::window_spans
Added. Per window, the kilobases it covers: on the genome, from the first to the last CpG position of its pixels; on the sample, the same over its pixels with held molecules. Checked against brute force on a planted layout of irregular CpG spacing (W_WINDOW_SPAN).

### stage_where_shape.py::window_spans.span
The span in kilobases of the selected pixels of each window.

### stage_where_shape.py::_span_summary
The median and the 5 % and 95 % points of the windows' spans, and how many windows have one.

### stage_where_judge.py::judge.add
Inside judge, adds one reader's result (its key in where_rules_v1.json and its called count) with its allowance, the allowance's basis and its label; readers with no rule or no count are skipped.

### stage_where_judge.py::judge
The window part now labels every kind the window reader gives, each by its own false discovery control. It used to label only coupling and run_lengths.
Planted check (W_WHERE_JUDGE): on a planted bundle the judge lists exactly the readers that ran, each with q x called as its bound on false places, and labels changed exactly those with a place called.

### stage_prefetch.py::_open
Opens a .pat file as text (gzip when it ends .gz).

### stage_prefetch.py::_q2
Stage Q2's count, exactly as the one button calls it (stage_v4.count_sequencing(pat=...)).

### stage_prefetch.py::_law_sphere
The Information Sphere's unit counts, exactly as the one button calls them (stage_law_sphere.count_pat_units on the unit map from load_ref).

### stage_prefetch.py::_globe
The Globe's region counts (stage_q2_globe.count_pat_regions) at the read's region size.

### stage_prefetch.py::_where_shape
The where-shape unit counts (stage_where_shape.count_units on the one-unit windows).

### stage_prefetch.py::_site_counts
The islands and clock site counts, the one button's own _site_counts.

### stage_prefetch.py::free_gb
Memory available on the machine (/proc/meminfo MemAvailable), in GB; None where it cannot be read.

### stage_prefetch.py::start
Starts the five molecule passes side by side in separate processes when at least MIN_FREE_GB (10 GB) of memory is free; returns the state recorded as pipeline_prefetch.

### stage_prefetch.py::get
A pass's result from its side-by-side worker if started, otherwise the stage's own call; a failed worker falls back to the stage's own call (recorded).

With IAM_PASS_CACHE set to a folder, each molecule pass's finished result is stored there as one whole file (written to a temporary name, then renamed, so an interrupted write leaves nothing partial), and a later run of the same molecule file by the same code loads it instead of counting again. The key is the file's size and the sha256 of its first and last megabyte, with the code of the passes and the stages they call; a different file or a code change makes a new key. The bundle's pipeline_prefetch record lists the passes stored and the passes taken from the cache. Without IAM_PASS_CACHE nothing is stored. Planted check W_PASS_CACHE: identical results fresh and from the cache; another file does not reuse a stored result.

### stage_prefetch.py::state
The recorded state (passes started, used, fallen back); closes the worker pool once every started pass is taken.

### stage_prefetch.py::share
A pass two stages take: the first call takes it from the side-by-side worker (or runs it), the second receives the same object. Used for the per-CpG counts, which the Deconvolver (atlas v3 levels) and the Information Sphere both read.

### stage_prefetch.py::_held_molecules
Added. The side-by-side pass that reads the held-error counter's qualifying molecules (stage_law_sphere.held_molecules) once for the Information Sphere's and the control-free reading's exact expectation.

### stage_prefetch.py::_cached
Stores or loads one pass's result for get (see stage_prefetch.py::get).

### stage_prefetch.py::_key
The cache key for get: the molecule file (size, sha256 of its first and last megabyte) and the code of the passes.

### stage_prefetch.py::get.compute
Inside get: the pass's result from the side-by-side worker if it was started, otherwise the stage's own call; the cache (see get) wraps it.

### stage_q2_selfref.py::load_positions
The hg19 CpG positions (bp) by CpG index, built from the public genome; used only for the development density tally.

### stage_q2_selfref.py::Q2Counter.__init__
(development: read once, step 3; OW-READ-ONCE): Stage Q2's count as an accumulator: add() takes one molecule line, finish() returns exactly count_pat's result, state() the raw tallies before any reading, from_state() rebuilds the counter from a stored count file. With POS set, steady-state maintenance error is also tallied by molecule CpG density (held_by_density, development). The constructor starts an empty count for the given tiling (tile index of each CpG block); every tally at zero.

### stage_q2_selfref.py::Q2Counter.add
Adds one molecule (chromosome, first CpG index, call string, count) to the tallies by Stage Q2's own rules: tile calls, isolated losses and gains with their opportunities, the length, distance and (with POS) CpG-density tallies. Also tallies, for the stored count file only, the error pass's molecules by (calls, marked calls), the input of the islands meter's response to its 0.2 rule, and with POS set coupling, loss runs and dispersion of held molecules, the meter's gains on bare molecules, and the tile pass's molecule classes, each by molecule CpG density.

### stage_q2_selfref.py::Q2Counter.finish
Turns the tallies into the Stage Q2 result, exactly what count_pat returned before (checked on synthetic lines and the gate's known-answer read).

### stage_q2_selfref.py::Q2Counter.state
The raw tallies as plain numbers, before any reading, for the stored count file (--q2-counts-out), so a later counter version reads them without re-reading molecules. State version 2 adds KDEN, RLDEN, REDEN, DVDEN, GDEN, MDEN (by density bin, DENSITY_EDGES stored beside them) and CK ((calls, marked) -> molecules); finish() does not read them, so no reading changes.

### stage_q2_selfref.py::Q2Counter.from_state
Rebuilds a counter from a stored state; finish() then gives the same result as the original count (round trip checked in the edit's smoke test). Reads version 2 and still reads version 1 files (the new tallies then start empty).

### stage_iamrcell.py::assemble
IAMCell: gathers every reading of the sample into one bundle section, `iamrcell`, in the field's words, grouped by family (sample quality; composition; maintenance methylation; de novo methylation; methylation entropy; information geometry and Koide; where; the law's fixed marks; over time; development; support). Nothing is recomputed: each reading's value is copied from the bundle path where the chain already computed it. The list of readings (field name, IAMCell name, units, basis, the law's healthy value, bundle paths) is `Runtime Matrices/IAMCell/readings_v1.json`, generated from IAM-Web (table mr_readings) by IAM-Web's generator and never typed by hand; its SHA-256 (12 characters) is printed. A reading absent from this sample is listed with status 'not in this sample'; study-level readings and those still to build are listed with 'study level or to build'; none is dropped. Maintenance error is gathered once, as Maintenance reading control-free on IAM's Law derived from M; Maintenance reading on the fitted line is not gathered (RULE 0). The gauge (M, floor, healthy hold, eps_law, Q_cell, l* = 1/e) is printed from the law module with the ATP band: every law value at both ends of 53.5-61.7 kJ/mol (stage_law_constants.BAND). Called by run_sample.py immediately before the bundle is written.

### stage_iamrcell.py::_paths
Reads the bundle paths named in one reading's chain key (IAM-Web, mr_readings.chain_key): dotted names, and the named top-level sections (cell shares, label check, the Locator's sections, Methylation entropy reading whole and per cell, cells found, safeguards, the globe, the Clustering reading sky); bracketed notes in the key are ignored.

### stage_iamrcell.py::_get
Walks one dotted path through the bundle. At a list of per-cell records (the Deconvolver's cells, Methylation entropy reading per cell) it gathers the value for each cell, keyed by the cell's name, at most 60 cells. Returns nothing when the path is absent, so the reading is listed as 'not in this sample'.

### stage_iamrcell.py::_small
Keeps a gathered value small enough for the IAMCell section: numbers to six significant digits, nested sections two levels deep (deeper ones named by their size), lists of plain values to 60 entries.

### stage_percell_law.py
EACH CELL IN A MIXTURE, SCORED ON IAM'S LAW (IAMCell readings B16 held, B17 bare, B18 score first; register ### PERCELL-LAW plan; long form 1d.A5; framework 15). Identify first (the Deconvolver's called cells and shares), then score each called cell at its own UNIQUE RUNS from the new atlas (only that cell bare, or only that cell holds), with every other present cell's level taken FROM THE LAW where its class is held or bare, and from the atlas layout where loose. The score does not come out of unmixing and each molecule is weighed CpG by CpG. Development reading on the information-sphere branch.

### stage_percell_law.py::load_ref
load_ref(path): the per-cell reference (Runtime Matrices/PerCell_Law/percell_ref_v3.npz, built by jobs/percell_ref_build.py from the new atlas): cells; each unique run's cell, kind (1 held, 2 bare) and CpG range; per CpG in the runs every cell's law class, atlas level, calls and domain looseness x (x250 / 250); the all-bare CpGs (score first).

### stage_percell_law.py::cell_params
cell_params(cells): each cell's loose share L and kappa from Runtime Matrices/Bare_Side (measured by role); a cell absent there gets L from its classed loose share and kappa 0.806 (pooled), and is flagged in the output.

### stage_percell_law.py::law_levels
law_levels(ref, params): per cell per run CpG the level the law (or the layout) gives: held 1 - q with q = EPS_LAB(EPS_DOMAIN(x, L)) (stage_law_sphere.loss_of_eps; the laboratory's term enters on held molecules, as in the Information Sphere's expected level); bare 1/(1 + D) = STRAY_DOMAIN(x, L, kappa); loose or unclassed the atlas level (layout). Returns the levels and each cell's own law steady-state maintenance error and stray level (the score's denominators come from these). Every constant from stage_law_constants (derived from M).

### stage_percell_law.py::gather
gather(lines, ref): reads the sample's molecule lines once; for each unique run, the molecules that overlap it (their calls at the run's CpGs only, and their counts); and the score-first tallies at the all-bare CpGs (written calls; molecules with at least 3 calls there, and those fully written), with the calls and marks at each all-bare CpG (the meter's law level is weighted by them).
 A molecule is parsed only when its span touches a unique run or an all-unmethylated site (a position test on sorted lists first), so a whole-genome sample is read in one pass without building arrays for every molecule.

Masks: with aside given (the set-aside CpGs from stage_atlas_layers.apply_set_aside: sex chromosomes, chrM, allelic candidates), a molecule's calls at those CpGs leave the reading before it is assigned to any run.

### stage_percell_law.py::at_bound
at_bound(fit, ref_rate, held=True): a per-cell fit whose rate sits at the EM's lower bound (RATE_FLOOR_FIT = 1e-5; no loss on held calls, no stray mark on bare calls) is not a reading. Returns None when the rate is a reading; otherwise NOT_ASSESSABLE with the reason, the effective calls, and the one-sided 95 % upper limit a zero count allows (3 events over the effective calls), on the score's own scale. Used by both routes (the cell's unique runs and the present route). Found by the known answers, where two cells read exactly 0.

### stage_percell_law.py::em_cell
em_cell(mols, _, P_others, w_o, held): the mixture likelihood P(y) = pi prod Bern(y; p_X) + (1 - pi) sum_o w_o prod Bern(y; p_o,i), fitted by EM for the cell's local share pi and its own per-CALL rate (held: the per-call loss theta, p_X = 1 - theta; bare: the stray rate q); standard error sqrt(r(1 - r)/n_eff) from the effective calls. Its calls are those of each molecule at the run's CpGs, the same CpGs the law's denominator is averaged over.

Read by origin. Three components: the cell at its own fitted rate; the other called cells at their law levels in their Deconvolver shares; and the full surface, every call at equal odds (the law's upper fixed point), for writing no called cell gives. A molecule from a cell the atlas does not name (a tumor's, in a loose stretch) is read there and counted (pi_surface, surface_molecules), never taken as the cell's losses. The rate's uncertainty carries an unnamed-cell term, rate x pi_surface / pi, in quadrature with counting: an unnamed cell that writes exactly where this cell alone writes cannot be told from it molecule by molecule. Planted check W_PERCELL_ORIGIN: a 5 % unnamed cell (loose, held and bare in equal parts) moved the plain fit's loss rate from 0.030 to 0.051; with the full surface it reads 0.028, covered at 0.975 with the unnamed-cell term; with no unnamed cell the reading is unchanged. A molecule may carry a fourth element, a fit mask: calls outside it (the cell's own unmethylated CpGs that tag its origin) are read at the cell's law level pX_of and never fitted; the full surface still reads every call; calls_tagging counts them.

### stage_percell_law.py::read
read(lines, shares, ref, classed_L, detected, r): per called cell, held A_cell = A_CONTROL_FREE(theta_cell, mean_i q_law,i) (theta the fitted per-call loss at the cell's held runs; q_law the law's per-call loss, q = EPS_DOMAIN(x, L), averaged over the same CpGs and calls) and bare B_cell = (q_cell - meter) / mean stray_law over its run CpGs, the meter from meter_excess; each with its standard error, local share and molecules; NOT_ASSESSABLE under 30 molecules at the cell's runs (counting). 1 is the law's reference point; right of 1 is less fidelity, the cell still itself. Recorded beside A: loss_cell, loss_law and eps_law. Plus score_first (written calls and fully written molecules per million at the all-bare CpGs) and the meter's record.
 Called by the one button (work_list 2a): after IAM's Information Sphere, with the Deconvolver's shares. Cell names are matched without regard to case (both come from the atlas v3 dictionary); shares the reference does not carry are listed as unmatched_cells. Written to the bundle as each_cell.
 Detection: only cells the Deconvolver detects (share interval excludes 0) are scored; every present cell still enters the others' background; undetected cells are listed in not_detected.

The meter is meter_conversion (conv, from the run's non-CpG count); the islands' excess over the law at the CpGs every called cell keeps bare is reported as island_excess, a reading, never subtracted.

The stand-in null: after the called cells are scored, the same molecule-share fit (em_cell, the called cells as the alternative) runs at the unmethylated runs of up to NULL_CELLS = 24 uncalled cells, spread evenly through the atlas. Their median and robust spread (1.4826 x the median absolute deviation) are what a cell that is not there reads in this sample: each_cell.standin_null {cells, pi_median, pi_spread, pi_q95, per_cell}. NOT_ASSESSABLE with fewer than 5 such cells.


Why the runs are unique among all atlas types, and what it costs: the reading was rebuilt to read each molecule's origin rather than share the steady-state maintenance error out by the cells' shares (shared out, plasma readings were 10-30 times noisier than counting). Runs unique among every atlas type exist for most tissues but not for blood cells, which are held wherever other tissues are: granulocytes and monocytes get no held runs and the held score returns NOT_ASSESSABLE for them. The routes that restore them are counted first (jobs/percell_route_count.py, PERCELL-ROUTES): runs held in the cell and unmethylated in every other CALLED cell, and molecules crossing the cell's own unmethylated runs read at the CpGs it holds. Read() also runs the present route (read_present) for every scored cell when the molecule lines can be read a second time; the held score keeps the unique runs when they give one and takes the present route otherwise, marked by held.route; both readings are kept (held_unique_runs, held_present), with the route's summary in present_route.

### stage_percell_law.py::_runs
_runs(mask, bridge, run_min): the CpGs of `mask` that sit in runs holding at least run_min of them (RUN_MIN = 3, as the atlas's own runs in jobs/atlas_domains.py), bridged across unclassed CpGs.
### stage_percell_law.py::present_roles
present_roles(CL, uniq_bare, flank): for the cells present in the sample (CL: their classes at consecutive CpGs), each cell's role at each CpG. Role 1: the cell holds it while every other present cell is unmethylated (a run of at least 3). Role 3: the cell's own unmethylated CpGs that tag a molecule's origin, either on its unique unmethylated runs (no other atlas type unmethylated there) or where every other present cell holds it. Role 2: a CpG the cell holds within FLANK (20) CpG indices of a role-3 CpG. Why: IAM's Law gives every cell's level at every CpG, so a cell needs no runs unique among all 74 atlas types to be read; blood cells have none. The cells present are the comparison, as the in-mix reading used, and every molecule is still read by its origin, so nothing is shared out by the shares.

### stage_percell_law.py::_at_cpgs
_at_cpgs(D, cols, cpgs, dtype): a tier-1 layer's values at the CpG indices asked for (cells x CpGs), 0 where the layer has no row; used by present_ref for m, n and x250.
### stage_percell_law.py::present_ref
present_ref(present, ref, r, chroms): the sample's own reference for the cells the Deconvolver called, built per autosome from the atlas v3 tier-1 layers cls, m, n and x250 (each file checked against the manifest by stage_iamcell_atlas.layer): the CpGs with a role for any present cell, every present cell's class, level (m / n, stored as the per-cell reference does) and domain looseness there, the roles, and each cell's intervals over its own role CpGs (gaps up to 2 FLANK + 1 joined, so a tagging run and its flank sit in one interval). The unique unmethylated runs come from tier0/percell_ref_v3.npz. Returns None with fewer than two present cells.
### stage_percell_law.py::gather_exact
gather_exact(lines, xref, aside): one pass over the molecule lines; for each interval of xref, the molecules overlapping it, with their calls at the CpGs xref lists only (other CpGs dropped) and their counts. The masks (set-aside CpGs) apply as in gather.
### stage_percell_law.py::read_present
read_present(lines, xref, shares, params, score_cells, aside, r): each scored cell's held score on the present route. A molecule enters with its role-1 calls, or with role-2 calls only when it also carries a role-3 call (its origin tagged by the cell's own unmethylated CpG). The fit is em_cell's three parts (the cell, the other present cells at their law levels in their shares, the full surface): the cell's role-3 calls are read at its own law level (unmethylated: STRAY_DOMAIN) and never fitted; only the calls at CpGs it holds fit its per-call loss. A = A_CONTROL_FREE(fitted loss, the law's per-call loss averaged over the fitted CpGs); the person term over the same CpGs (person_se). Planted check W_PRESENT_ROUTE: a cell with no CpG of its own to hold, read only through tagged molecules, reads 0.998 +- 0.016 planted at 1 and 2.015 +- 0.021 planted at 2 (10 seeds).
### stage_percell_law.py::meter_excess
Added. The meter the de novo score removes: the sample's mark rate at the all-bare CpGs (every classed cell keeps them bare) in EXCESS of the law's own strays there, floored at 0: meter = max(0, sum_i m_i / sum_i n_i - sum_i n_i sum_c s_c STRAY_DOMAIN(x_c,i, L_c, kappa_c) / sum_i n_i), with n_i, m_i the sample's calls and marks at each all-bare CpG, s_c the present cells' shares renormalised, x_c,i from the atlas v3 x250 layer at those CpGs, L_c and kappa_c each cell's own (cell_params). It removes the laboratory's false marks (conversion failure), never the law's own strays: the islands meter it replaces removed both, so a planted cardiomyocyte read a de novo rate of 0.19. Without calls at all-bare CpGs or without the atlas it removes nothing and says why (status NOT_MEASURED). The floor at 0 gives a small upward bias of the meter (and downward of the de novo rate) when the excess is within counting of 0.

### stage_percell_law.py::meter_conversion
The laboratory's false-mark rate removed from the de novo scores: bisulfite non-conversion measured where no cell writes (non-CpG cytosines, else an unmethylated spike-in, else the plastid), from the run's own count. Marks at CpG islands are never subtracted: they may be an unnamed cell's writing, a tumor's. A .pat file carries no non-CpG calls, so on it nothing is removed and the reason is stated.

### stage_percell_law.py::person_terms
Per present cell: noise map 1's person variance (tier1 sigma2, floored at 0) at each reference CpG of the unique-runs reading, and the cell's person correlation by lag along the genome (the dictionary's person_covariance_by_lag). A missing layer or cell gives None, and the counting error stands alone.

### stage_percell_law.py::person_se
The person term's standard error of a cell's rate over the reference columns used: sqrt(sum c_k^2 sigma2_k) / sum c_k with c_k the calls at column k, widened by the covariance factor (stage_atlas_layers.sum_factor at the mean run of consecutive columns). Added in quadrature to the EM's counting error.

### stage_percell_law.py::shares_in
A cell's share from the Deconvolver's shares, matched without case.

### stage_percell_law.py::_calls_per_cpg
_calls_per_cpg(lines): the sample's methylated and total calls at each CpG index (1-based, as the .pat), counted in chunks of two million lines into dense arrays; returns the CpG indices with calls, their methylated and total counts.
### stage_percell_law.py::compsep_stats
compsep_stats(lines, present): the found cells' atlas columns and the sample's calls per CpG; opens the estimator's statistics (normal-equation blocks for the held and unmethylated-side scores and for the share-weighted base).
### stage_percell_law.py::compsep_accumulate
compsep_accumulate(S, data, col, f0): reads atlas v3's cls and law_level layers chromosome by chromosome for the found cells, keeps the CpGs where any found cell is held (cls 1) or bare (cls 2) and the sample has calls, and adds them with _acc_arrays at the nominal shares f0; set-aside CpGs are left out. Each found cell's template at each site is the law's level at that cell type's layout (the atlas's law_level layer; maintained methylated sites as the laboratory reads them, 1 - EPS_LAB(eps), the term on held calls as in read()), loose sites at the measured level (layout), as every per-cell reading on IAM's Law is read (long form 1e.19: the atlas gives identity, the law gives scale). With noise_maps (default), the atlas's person-to-person variance sigma2 (AT05: donor halves less the read-half counting noise; missing values filled with the cell's median) enters the noise model as sum_c f_c^2 sigma2_c beside counting. 1 is the law's reference point.
### stage_percell_law.py::_acc_arrays
_acc_arrays(S, cl, L, y, nsite, f0): one block of CpGs into the statistics. Model at CpG i: y_i = sum_c f_c (1 - A_c (1 - L_ci)) at held, f_c B_c L_ci at bare, f_c L_ci at loose (0.5 where the law gives no level). Weights n_i / p_i (1 - p_i) at the law's prediction (A = B = 1). Through the call's objects (Planck's stage 8): the reading is mapped back by the sample's instrument line, y' = (y - a)/b, the weights carry b^2/phi (phi the noise from the sample's read halves), and the call's set-aside masks leave the same CpGs out; the one button passes identification_prep's line and noise.
### stage_percell_law.py::compsep_solve
compsep_solve(S, f, share_se): the generalized least-squares solution for every found cell's A and B at shares f; covariance from the normal matrix, scaled by the reduced chi-square when above 1; the shares' uncertainty carried by 64 redraws of the shares (normal, clipped at 0, renormalized); returns each cell's A, B, their SE and the SE's counting and share parts, status NOT_ASSESSABLE when a cell has no information.
### stage_percell_law.py::compsep
compsep(lines, shares, share_se): the full estimator in one call (PERCELL-VISIBILITY part c); the one button stores it as each_cell.compsep beside the unique-runs reading. Planted check: wire_checks.W_COMPSEP. Through the call's objects (Planck's stage 8): the reading is mapped back by the sample's instrument line, y' = (y - a)/b, the weights carry b^2/phi (phi the noise from the sample's read halves), and the call's set-aside masks leave the same CpGs out; the one button passes identification_prep's line and noise.
### stage_percell_law.py::compsep_joint
compsep_joint(S, prior_draws): the shares and the scores fitted jointly, as Commander fits amplitudes and spectral parameters together. The model is linear in each found cell's share f, v = f A and w = f B (held: f - v (1 - L); bare: w L; loose: f L). The call's banana (its posterior draws of the shares) is a Gaussian prior on f, so every held and bare CpG refines the shares. The joint posterior is Gaussian; A = v / f and B = w / f are read from 4,000 draws (median, half the 68 % interval as SE); a cell whose share is not held above zero in 90 % of draws is NOT_ASSESSABLE. Covariance scaled by the reduced chi-square when above 1. compsep returns it whenever the banana's draws are present, with the fixed-share solve kept beside it (fixed_shares).
### wire_checks.py::W_COMPSEP_BANANA
W_COMPSEP_BANANA: three cells at shares about 0.78, 0.20 and 0.02, the faint share drawn from a posterior bounded at zero (the banana, 400 draws); each of 40 seeds draws its true shares from the banana, plants A = 1.0, 1.2, 1.5 and B = 1.0, 1.0, 2.0, calls Poisson(30), and is scored by compsep_joint. Passes when every planted value is within 2 SE of its mean reading and the SE matches the scatter within 1.5. Result at build: the faint cell's A 1.54 +- 0.34, B 2.24 +- 0.66, SE over scatter 0.84-0.99 (with the shares held fixed and the banana only redrawn the faint cell's SE was 6.5, 1.9 times its scatter).
### stage_percell_law.py::_align
_align(D, c, idx): a tier-1 layer's column c at the CpG indices idx, NaN where the layer has no row.
### wire_checks.py::W_COMPSEP_TEMPLATE
W_COMPSEP_TEMPLATE: three cells at shares 0.6, 0.3, 0.1 (the last two siblings, correlated 0.9) whose own levels scatter around the law's level site by site with mean zero (sd 0.4 x level x (1 - level)), as the domain law requires, each person departing again (noise map 1, mean-preserving); planted A = 1.0, 1.3, 1.6 and B = 1.0, 1.0, 2.0 on the law; 20 seeds. Passes when the fit on the law's template with the person variance recovers every planted value within 2 SE with SE matching the scatter.
### wire_checks.py::W_COMPSEP
Three cells at shares 0.70, 0.20, 0.10 on 300,000 CpGs, planted held scores 1.0, 1.5, 0.8 and unmethylated-side scores 1.0, 2.0, 1.0, calls Poisson(8), 40 seeds: passes when every planted value is within 2 SE of its mean reading and the stated SE matches the seed-to-seed scatter within a factor of 1.5.
### wire_checks.py::W_COMPSEP_LINE
W_COMPSEP's sample read through an instrument line (a = 0.028, b = 0.967, pd01's own), with the scorer given the line: Planck's stage 8, each cell scored through the call's calibration. Same bar.

[Contents](README.md) · [Previous](DC_36_20_one_blood_draw_development.md) · [Next](DC_38_21b_the_iamcell_atlas_v3_how_to_rebuild_ever.md)
