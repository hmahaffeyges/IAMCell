[Contents](README.md) · [Previous](DC_27_14_the_report.md) · [Next](DC_29_15_the_development_readings.md)

## 14b. The report's globe: `report_globe_v4.py`

**What it is for.** A reviewer turns a globe in the HTML report and sees where the sample differs from its healthy reference, with a
slider that fades only the healthy background, so the change can be seen by itself. The change is fixed by the measurement: each site's
difference from the healthy reference in that site's healthy width (the atlas's person-to-person spread and its own uncertainty), centered
and scaled by the sample's own spread, then read in blocks of 10 neighboring sites against the fixed 5 % family-wise line (below). Healthy
blood: 45 of 77,355 blocks. Tried first and dropped the same day: the atlas's 95 % range alone flagged 84 % of a healthy blood (it is how
sure the atlas is of the healthy average, not how much a healthy person varies), and single sites beyond 3 lit 2.1 % of a healthy blood's
sites across the whole globe. **A picture, not a reading:** nothing is scored from it, and Methylation entropy reading and the
Clustering reading keep their commissioned purified-array reference.

**Label: standard method** (display). The layout is the atlas's sky sphere: every the array atlas v2.1 site in genome order at NESTED pixel
floor(i × NPIX / n), NSIDE 256, the same pixels as the atlas's cell pages and the public globe. The order is frozen in
`Runtime Matrices/Atlas_V21/sky_order_v21.npz` (built by `atlas/tools/sky_order_v21.py` with Illumina's EPIC v1 B4 and 450K manifests,
checked against the cell pages: 785,718 measured neutrophil pixels on both), so the chain draws it without downloading a manifest.

**The reference, by specimen.** An isolated cell type is compared with that cell in the atlas. Whole blood and buffy coat are compared
with the atlas's healthy blood for this person's own mix: the six panel cells weighted by their Stage D21 shares, scaled to sum to 1.
Comparing blood with one cell would light up every site where blood differs from that cell.

**The information sphere's expected healthy distance.** On a sequenced sample the sphere reports, beside its measured distance, the
distance a healthy sample of the same depth should show (fisher_rao_expected_rms_rad) and the ratio of the two (fisher_rao_over_expected).
At each site the expected angle squared is 1/(4n) for the sample's own n reads, at any level, plus the reference's own uncertainty
mu_se^2 / (4e(1 - e)) in the sample's shares; the counting part is summed exactly over the possible read outcomes,
since at a few reads a site 1/(4n) is up to a third too small. A healthy sample reads near 1; the measured distance alone mostly measures depth.

**Every in-mix reading against one donor half.** For a healthy atlas input to be read held out, every healthy level it is compared with must come from
donors it does not belong to. `--seq-ref-half` did that only for sorted-cell Methylation entropy reading and the islands; `--seq-half-cols DIR` with it serves Methylation entropy reading for the
whole sample, Methylation entropy reading in the mix, the regions and the Clustering reading from that half's own columns (array_sites_halfA or _halfB, the same layout as the sequencing
atlas's columns, built from the atlas's per-CpG donor-half tables). The folder is outside the reference door, so the bundle records each file's checksum
(seq_half_columns). Development; without the flag nothing changes.

**A cell the atlas holds from one library.** The globe measures each site's change in its healthy width, which includes the person-to-person
spread of every cell in the sample's mix. Naive CD8, effector memory CD8 and naive CD4 T cells come from one library each, so they have no
spread of their own; when they held more than 1 % of a sample's shares, every site lost its width and the information sphere's regions
were empty (6 of 48 sorted libraries). Such a cell now borrows its lineage siblings' spread, the median at each site, and the globe lists
the cells that borrowed (width_borrowed).

**A specimen that names no cell.** The one button reads a sorted molecule file with the specimen 'sorted cells' and no cell named.
That label names no atlas cell, so the reference is the sample's own cells as the IAM-Deconvolver found them, weighted by their Stage D21
shares (in a sorted library the top share is about 0.98). Before this rule the globe looked for a cell called 'sorted cells', refused, and
the information sphere had no site-by-site change to place (152 of 156 atlas libraries in the joint run). With no shares it refuses and
says why.

**Cells the atlas does not hold (no-cell route).** When the Deconvolver's shares include cells the atlas has no column for, they are left out
and the rest rescaled if together they hold at most 1 % of the shares (the coverage rule Methylation entropy reading uses at every site); the reference names them.
Above 1 % the globe refuses and names them.

**Four layers.** The sample; the reference; the difference (sample minus reference) at every site both hold; and Methylation entropy reading's 6,000 neutrophil
identity sites as the Clustering reading's departure map, centered and scaled by the sample's own median and spread as the report's overlay, drawn as
dots of radius 3 texture pixels at their own places so that a run of departing sites shows as a patch. The page prints the share of the
measured globe above the chosen size, from the equal-area sky pixels.

**What a reader will see on healthy blood.** The atlas blends 21 sources and sits about 0.006 closer to 0.5 than one array
, so a faint even difference everywhere (median 0.018 on the real healthy example, 2.9 % of the globe above 0.10). In a
woman, the X chromosome as a patch: one X is held methylated, and the reference pools both sexes (the last 2 % of the genome order differed 7
to 11 times as often as the rest on the first real blood). A small loss spread over many sites does not show on the whole-genome layer; it
shows on the departure layer.

**How to break it.** Lay the atlas's own healthy neutrophil on the globe as an isolated neutrophil sample: every difference must be 0
(release check V12). Give whole-blood shares that do not sum to 1: the weights must rescale. Edit the atlas site list: the globe must refuse
to draw, because the frozen order no longer matches.

**Two more layers.** Methylation entropy reading's own reference, the purified arrays: at its 6,000 identity sites, the purified group profiles
weighted by this blood's Stage A fractions (or the neutrophil profile for isolated neutrophils), with the sample's difference from it, drawn
as dots. And each cell the IAM-Deconvolver read, named with its share of this sample, as that cell's healthy map in the array atlas v2.1. Each
reading is shown against the reference its instrument reads against.

### stage_metaa_atlas.py::cscore_whole_departures
The whole-genome departure map behind the sequencing Clustering reading's whole_genome reading: at every atlas site the sample measured, H(beta) minus
H(e), e the atlas mixed in the sample's own Deconvolver shares, in genome order. The sky plate draws it for a sequenced sample, which has no
array Clustering reading map (before this the plate was never drawn on sequencing). The neutrophil overlays stay with the array map. Development.

### report_globe_v4.py::_dots
Draws a sparse texture as dots: every texture pixel within 3 of a measured one takes the nearest one's value.

### report_globe_v4.py::purified
Methylation entropy reading's purified-array reference at its 6,000 sites: the Stage A fractions times the purified group profiles for blood, the neutrophil profile
for isolated neutrophils; nothing for other specimens.

**One viewer for every globe (`globe_viewer.py`).** A globe is a spec: its pictures (each stored once), and groups of layers. A
layer is a picture shown as it is, the fixed change with a slider that fades only the background (the change and its count never move), or a
series of pictures a slider steps through (the noise maps). The same code draws the globe inside a report, the report's own full page
(written beside the report as `<name>_globe.html` and linked from it), and the site's Globe Explorer (`atlas/sphere.html`). It needs only
the standard library, so the site build imports it unchanged; release check V12 and the site build both check that its script parses.

**The map-layer slider (lesson C35).** A map layer (a value picture: a cell's methylation, how sure the atlas is) carries a
lossless value picture beside it. Sliding right keeps only the sites at or above the chosen value; **every other pixel goes dark**, the sites
below the value, the sky with no site, and the rim of each dot alike, so at the right end the globe is dark. Release check V13 requires at
least 90 % of the globe dark at every map layer's right end, layers drawn as dots included.

### globe_viewer.py::inline
The reverse of dedupe: each layer's picture written back in place of its asset name, so groups taken from several globes can be joined into one.

### globe_viewer.py::dedupe
Stores every picture of a spec once under a short name; layers refer to it by name (a reference is both a layer and a difference's gray).

### globe_viewer.py::dedupe.one
Gives one inlined picture its name, reusing the name if the same picture was already stored.

### globe_viewer.py::fragment
The globe inside a report: one section with the controls, the viewer and the specs inlined, so the report stays one file that works offline.

### globe_viewer.py::page
A full dark page for one or more globes with a globe chooser: a report's own globe page, or the site's Globe Explorer.

### globe_viewer.py::write_files
Writes a spec's inlined pictures as files for the site and returns the spec pointing at them, so each globe loads only when it is chosen.

### globe_viewer.py::write_files.one
Writes one inlined picture to its file and returns its address.

### report_globe_v4.py::_to_sky
One value per site in genome order to a NESTED map: the mean per pixel, nothing where no site was measured (the atlas tools' own rule).

### report_globe_v4.py::_borrow_sd
For a cell whose person-to-person spread (donor_sd) is missing at every site, a type the atlas holds from one library,
the median spread of its lineage siblings at each site (stage_0_intake.LINEAGE); returns the spreads and which cells borrowed from whom.

### report_globe_v4.py::_mu
Reads the atlas best values of the named cells from the compact copy (`atlas/v2.1/mu_part*.parquet`), 65535 decoded as no value.

**The change is read in the Clustering reading's blocks, beyond a fixed family-wise line.** Judged site by site, a change beyond 3 spreads lit 2.1 %
of a healthy blood's sites, spread over the whole globe (16,372 of 773,556), while a loss that runs along the genome (many small moves the same
way) passes 3 at hardly any single site. So both change layers read blocks of 10 neighboring measured sites in genome order, the Clustering reading's
block. On the whole genome each block's mean is taken in the sample's own block spread (neighboring CpGs move together, so a healthy block
spreads about twice as wide as independent sites would); on Methylation entropy reading's 6,000 nearly independent sites the block mean is in standard errors. A
block has changed beyond the line pure chance crosses less than once in 20 genomes (5 % family-wise, two-sided; 4.98 for the genome's 77,355
blocks, 3.93 for Methylation entropy reading's 597): FW_LINE. Healthy blood: 45 of 77,355 genome blocks and 0 of 597 Methylation entropy reading blocks; the planted clustered example:
44 Methylation entropy reading blocks, in clumps; 200 planted runs of 30 sites in a copy of the healthy blood: 229 of their 756 blocks found. The slider ends on
pure black, so only the changes stay lit.

### report_globe_v4.py::FW_LINE
The fixed line for n blocks: the size a normal block crosses by chance less than once in 20 genomes, two-sided (5 % family-wise).

### report_globe_v4.py::_vmask
A map's values (0 to 1) as a half-size 8-bit picture for the page: 0 where no site, 1 to 255 the value. With it every map layer has a slider
that keeps only the sites at least as methylated as the chosen value, and prints the share of the measured globe kept (before,
the map layers had no tool). A browser that color-manages the picture may shift a code by a step or two, about 1 % of the scale at the
slider's line: a viewing tool, never a reading.

### report_globe_v4.py::sex_sites
Loads the frozen list of the array atlas v2.1's sites on the X (14,759) and Y (3) chromosomes, `Runtime Matrices/Atlas_V21/sex_chromosome_sites_v21.json`,
built by `atlas/tools/sex_sites_v21.py` from the two Illumina manifests Stage 1 is pinned to (it refuses any other manifest).

### report_globe_v4.py::_xy_index
The X and Y site names as a pandas Index, built once, so a block's sex-chromosome check is a hashed lookup (np.isin on site names had taken about 10 s per call).

### report_globe_v4.py::_xy_blocks
How many changed blocks hold at least one X or Y site. Every change count on the globe is printed with this count beside it.

### report_globe_v4.py::key_css
The parchment scale of the methylation maps as a color bar, for the color key under every map layer.

### report_globe_v4.py::build_pair
DEVELOPMENT, not commissioned: one person's sample (a tumor) against the same person's own other sample (its adjacent normal) on the atlas's
layout, by the globe's block rule without the atlas: each site's difference in the pair's own spread, blocks of 10 neighboring sites, the
block mean in its own block spread, changed beyond the 5 % family-wise line. Run as `python3 report_globe_v4.py pair SAMPLE REFERENCE NAME
OUT.html` on chain Stage 1 values. A pair with no change lights 0 of 77,356 blocks; 200 planted regional runs of 30 sites light 620.
`drop` leaves listed sites out before anything is computed (the X and Y, so a difference of sex is not counted as a change). The record also
gives the changed blocks above and below the reference and the share of the globe's measured pixels the change lights.

### report_globe_v4.py::build_pair.rgb
Draws a methylation map for the pair's globe on the atlas pages' parchment scale; gray where no site was measured.

### report_globe_v4.py::build._code
Codes a change map for the page: 0 where no site was measured, 128 where the sites are unchanged, and 128 plus or minus at least one step for a
changed site, its size up to a fixed full scale (10 spreads), so the page can fade the unchanged background without ever touching the change.

### report_globe_v4.py::_to_sky_extreme
One value per site to the sky map, keeping in each pixel the value of largest size with its sign, so a changed site is never averaged away by
an unchanged neighbor sharing its pixel.

### report_globe_v4.py::_lookup
For each pixel of the 1024 × 512 texture, the nearest sky pixel center (the chain's `stage_v4.nest_pix2ang`).

### report_globe_v4.py::_png_b64
A grayscale texture as base64 PNG, for the difference and departure codes (0 = no site; 1 to 255 = −0.5 to +0.5, or −5 to +5 spreads).

### report_globe_v4.py::_jpg_b64
A color texture as base64 JPEG, for the sample and reference layers.

### report_globe_v4.py::reference
The healthy reference for a specimen: the matching atlas cell, or for blood the six panel cells weighted by the Stage D21 shares and scaled
to 1; refuses with the reason when there are no shares or no specimen.

### report_globe_v4.py::_paint_blocks
Drawing only. A changed block of 10 sites (the Methylation entropy reading layer, each cell's layer) is painted over the stretch of the genome it covers, from its
first placed site to its last, at their places on the genome-order sky. Methylation entropy reading's 6,000 sites lie far apart along the genome, so a block drawn as
10 dots landed as 10 specks in different places; painted over its stretch (a median of about 0.15 % of the sphere) a clustered loss shows as
patches where it sits on the genome. Which blocks changed, and every count, are untouched; a block whose sites lie far apart gives a large patch
from only 10 measured sites, and the layer's note says so.

### report_globe_v4.py::_patch
Drawing only. On the whole-genome change layer a block of 10 neighboring sites covers only a few texture pixels; each changed pixel is drawn as a
patch of the dots' radius (R_DOT), the larger change winning where two meet. Unchanged and unmeasured pixels and every count are untouched.

### report_globe_v4.py::_cell_change
One cell's change layer on the globe (development): the departure behind Methylation entropy reading for that cell
(`stage_metaa_atlas.departure_in_mix`), in the sample's own spread at that cell's identity sites, read in blocks of 10 of those sites in genome
order; a block changed beyond the 5 % family-wise line is lit, drawn as dots. Each cell the IAM-Deconvolver read gets one, in the group
"each cell's change". It shows a loss that clusters along the genome; a loss spread evenly over every site of a cell is canceled by the
sample's own centering and shows in that cell's Methylation entropy reading number instead (the example blood with a 5 % even CD4 T loss: 2 of 597 blocks
before and after).

### report_globe_v4.py::build
Checks the frozen layout against the atlas site list, builds the four layers, the shares above each size, and the page fragment (canvas,
controls and script, no outside library). Returns the record kept in the bundle, marked `scored: False`.

### report_globe_v4.py::build.rgb
Colors a sky map for the texture with the atlas pages' parchment scale, 0 to 1; gray where no site was measured.

[Contents](README.md) · [Previous](DC_27_14_the_report.md) · [Next](DC_29_15_the_development_readings.md)
