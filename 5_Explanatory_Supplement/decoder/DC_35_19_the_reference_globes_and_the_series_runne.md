[Contents](README.md) · [Previous](DC_34_18c_iam_s_law_from_m.md) · [Next](DC_36_20_one_blood_draw_development.md)

## 19. The reference globes and the series runner: `reference_globes.py`, `run_series.py`

**What they are for.** `reference_globes.py` draws the site's reference globes, so every globe on the site comes from the chain: Methylation entropy reading's
purified-array reference, the atlas's noise, the 79 atlas cells' textures and their slider pictures (`run_sample.py --build explorer-purified`,
`explorer-noise`, `atlas-sphere`, `atlas-masks`). `run_series.py` runs the one command over a series of arrays on GitHub (`series.yml`):
pass 1 reads each array without references; pass 2 reads it again with run_sample.py's own tare against the other healthy arrays of the series
or slide. It reads, tares and scores nothing itself; a scorer reads only the bundles.

### reference_globes.py::wg_layers

The Globe Viewer's layers of the Sequencing Atlas Globe beyond the level and range pictures, each the picture of a tool already measured at every CpG; nothing is read or scored. Per cell: the slider codes for the level and the range; noise map 1 (donor halves) and noise map 2 (read halves) from the noise tools' maps, on one fixed scale (+/-0.05, NZ_LIM) so cells and maps compare; the null, map 2's own values shuffled among the pixels the tools use, one of the shuffles the null test compares against. One mask for the globe: the sex chromosomes the tools leave out, the pixels no cell measured, the pixels used. Run by `run_sample.py --build seq-wg-layers`.

### reference_globes.py::wg_layers.tex

Draws a noise map as a picture on the fixed scale, blue below zero and red above; pixels with no value are gray.

### reference_globes.py::wg_layers.code

Writes the one-byte code the viewer's slider reads: 0 for no measured CpG, else 1 plus the value over its top times 254, every other row and column, the rule atlas_masks uses for the other atlas globes.

### reference_globes.py::wg_sphere

The Globe Viewer's pictures of the Sequencing Atlas Globe at every CpG, drawn from the published browser-sized textures (NSIDE 256, every pixel the average of the CpGs it holds, about 36 of the 28,217,448) by the same drawing rule as the other atlas globes: the level 0 to 1 and the half-width of the 95 % range 0 to 0.15. A picture of the atlas; nothing is read or scored from it. Run by `run_sample.py --build seq-wg-sphere`.

### reference_globes.py::wg_sphere.tex

Draws one map as a picture: each picture pixel takes the value of the nearest sphere pixel, colored on the given scale; pixels with no measured CpG are gray. The same rule atlas_sphere uses for the other atlas globes.

### reference_globes.py::slug
A cell name as a file name.

### reference_globes.py::purified
Methylation entropy reading's purified-array group profiles at its 6,000 neutrophil identity sites, drawn as dots on the atlas's layout.

### reference_globes.py::noise
The atlas's noise maps: per blood cell, the noise left in an average of k posterior draws at every site, on one log scale.

### reference_globes.py::manifests
Finds Illumina's 450K and EPIC manifests in methylprep's download folder (it differs between installs).

### reference_globes.py::atlas_sphere
The 79 cells' globe textures (best value and how sure), laid out by the frozen sky order; each cell's measured pixels must equal its cell
page's count, or the build stops.

### reference_globes.py::atlas_sphere.tex
One texture from a sky map.

### reference_globes.py::atlas_masks
The value pictures for the atlas globe's sliders (best value, and half-width of the 95 % range), losslessly coded; checked against the textures.

### reference_globes.py::atlas_masks.code
Codes a map 1 to 255 on its scale, 0 where no site.

### run_series.py::matrix_values
Reads a series published only as a GEO value table (no IDATs): each array's column becomes a values file (cpg, beta) read by run_sample.py with --betas, the replays' values route; nothing in the values is changed, and the chip-level intake checks, which need IDATs, do not run. Synthetic check: a matrix holding the example healthy blood gives the same Methylation entropy reading (0.9845), Clustering reading (0.9686) and cell shares as reading the same values directly.

### run_series.py::fetch
An array's two IDATs from GEO, retried.

### run_series.py::run
Runs the one command with the given flags and keeps its log.

### run_series.py::refs_for
The pass-1 readings of the other arrays of the scope (series, slide, or slide when it holds at least 3 others, else series), as the one
command's reference inputs; never the array itself.

### run_series.py::bundle_row
One bundle's numbers for the table: Methylation entropy reading, its tare, the Clustering reading, atlas Methylation entropy reading and its tare, the intake verdict, the reason when not read.

The bundle has no 'development' section. Every reading the one button runs is its own named section of the bundle (for example law_sphere, deconv_tools, foreign, nilc, atlas_e, percell_b), read and reported like any other; this code reads or writes that section by its own name.

### run_series.py::read
One shard of a pass, as described above; with `--plant`, the constructed loss is planted in the array's own saved values and read by the one
command with the same references (Group-A's design: the planted and unplanted halves both by the values route). A per-array atlas cell (samples column atlas_cell) replaces --metaa-atlas CELL for that array, so one series run reads each sorted subtype against its own the array atlas v2.1 column.

`--plant neutrophil_atlas` (pass 1, development; Group-A against the atlas alone): with a `half` column, both halves are read again from their own saved values, so they take the same route; the planted half carries a constructed 1 % loss of the neutrophils' pattern scaled by the neutrophil share the IAM-Deconvolver found in that array (`stage_metaa_atlas.plant`). No references are used.

`--keep-values DIR` (pass 1): each array's calibrated values (its `--save-betas` file) are also copied to DIR as GSM_betas.parquet before the work folder is removed; used to build healthy bloods from the atlas's own donors.

### run_series.py::table
One row per bundle, for the scorer.

[Contents](README.md) · [Previous](DC_34_18c_iam_s_law_from_m.md) · [Next](DC_36_20_one_blood_draw_development.md)
