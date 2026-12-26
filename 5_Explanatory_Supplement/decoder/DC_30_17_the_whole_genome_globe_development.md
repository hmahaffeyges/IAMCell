[Contents](README.md) · [Previous](DC_29_16_methylation_entropy_reading_against_the_a.md) · [Next](DC_31_18_the_information_sphere_development.md)

## 17. The whole-genome globe (development): `stage_q2_globe.py`

**What it is for.** Drawing a sequenced sample's whole genome, molecule by molecule, so where it holds its marks can be seen: the sample
against its own predicted steady-state maintenance error, and against a second reading. Run by the one command with `--pat FILE --genome-globe`
(`--prior-pat` for the second reading). Development: written under `development.genome_globe`.

**Label: from IAM's physics.** The steady-state maintenance error is counted exactly as Stage Q2 counts it (Section 9): on molecules that hold their marks, how
often one unmethylated call sits between two methylated ones. The prediction is the sample's own: Maintenance reading's baseline at its loose share.

**Layout.** hg19's autosomal CpGs in the .pat files' own index order (chr1 to chr22; the X and Y are left off, as the loose share leaves them,
so a difference of sex is never drawn), cut into regions of 1,000 CpGs; region i of n at NESTED pixel floor(i × NPIX / n), NSIDE 256, and every
pixel of its span carries it. Nothing fitted. A region is drawn when it holds at least 200 held-error chances.

**The change.** Each region's departure in counting noise, scaled by the sample's own spread of departures (never below 1: counting is the
floor); changed beyond the family-wise line the report globes use.

### stage_q2_globe.py::site_owner
The atlas sites that have a CpG index, with their atlas rows, for counting on the atlas's layout.

### stage_q2_globe.py::cscore_regions

The Maintenance reading Clustering reading on the sequencing globe's regions. Physics: IAM's Law prices each held mark independently, so losses of held marks should fall like independent equal-odds states; the Clustering reading asks whether they do. Same definition as stage_q_iam_a.cscore: C = sum over blocks of (k - eps o)^2 / sum eps (1 - eps) o, eps the sample's pooled steady-state maintenance error, here with the globe's regions (1,000 CpGs by default) as the blocks. Independent losses give 1 with null spread sqrt(2 / regions). Each region's term is the globe's own departure, so the globe shows where C comes from. Healthy regions also differ by nature, so the healthy band is measured on the atlas libraries, not assumed. Development; on in the full chain.
The one button reads the Clustering reading on err1/opp1 (each held line once, both halves); the copy-weighted value is kept beside it as iama_cscore.copy_weighted (copy-weighted rho moved about 80 times its null se under a planted change).

### stage_q2_globe.py::_owner_of
The atlas row of each CpG index, by binary search.

### stage_q2_globe.py::count_pat_sites
Per atlas site: steady-state maintenance errors, held-error chances, methylated calls and calls, by Stage Q2's rule and line split; with the genome totals.

### stage_q2_globe.py::count_pat_sites.flush
Adds the buffered counts to the site totals.

### stage_q2_globe.py::departures
Blocks of neighboring counted atlas sites: each block's z of observed against predicted errors, and which pass the family-wise line.

### stage_q2_globe.py::count_pat_regions
The same counts per region of 1,000 consecutive CpG indexes on the autosomes.
Also returns err1 and opp1: steady-state maintenance errors and opportunities with every held line counted once, from both halves (a line's identical copies are one draw).

### stage_q2_globe.py::count_pat_regions.flush
Adds the buffered counts to the region totals.

### stage_q2_globe.py::_z_self
Each region's steady-state maintenance errors against the number its chances predict at the sample's own predicted steady-state maintenance error, in counting noise.

### stage_q2_globe.py::_z_pair
Each region's steady-state maintenance error against the other reading's, in both regions' counting noise; with which regions both readings drew.

### stage_q2_globe.py::_own_spread
The sample's (or pair's) own spread of region departures: MAD × 1.4826 over the drawn regions, never below 1.

### stage_q2_globe.py::_page_layers
The globe's layers: methylation level, steady-state maintenance error, and the change (departures over the own spread, beyond the line), with their keys.

### stage_q2_globe.py::_page_layers.rgb
Turns a coded map into the page's colors.

### stage_q2_globe.py::self_globe
The sample against itself (its own predicted steady-state maintenance error), with the count of changed regions.

### stage_q2_globe.py::pair_globe
The sample against another reading, with the count of changed regions.

[Contents](README.md) · [Previous](DC_29_16_methylation_entropy_reading_against_the_a.md) · [Next](DC_31_18_the_information_sphere_development.md)
