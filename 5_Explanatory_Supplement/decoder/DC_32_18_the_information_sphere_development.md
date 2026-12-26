[Contents](README.md) · [Previous](DC_31_17_the_whole_genome_globe_development.md) · [Next](DC_33_18b_iam_s_information_sphere_development.md)

## 18. The information sphere (development): `stage_info_sphere.py`

**What it is for.** Placing sites by how they behave across cell types instead of by their address, so how far apart states are can be seen.
Built by the one command: `run_sample.py --build info-sphere` (Section 1, `_build`). Development.

**Label: established mathematics.** Each site's levels b in S cell types become u = (√b₁…√b_S, √(1−b₁)…√(1−b_S))/√S, a point on a unit sphere;
the distance between two sites is the Fisher-Rao (Bhattacharyya) angle arccos(u_i · u_j). The globe keeps the three leading principal
directions of those points, scaled to length 1 (construction v1, the one that kept distances); nothing is tuned. The sky the sites do not
cover is masked, as the microwave sky masks the galaxy.

**The physics, step by step.** The information sphere is established mathematics; IAM's Law enters it through the expected point (the Information Sphere), not through the geometry.

1. **The geometry (calculated).** Each site's levels in S cell types become u = (√b₁…√b_S, √(1 − b₁)…√(1 − b_S))/√S on a unit sphere; the
   Fisher–Rao (Bhattacharyya) angle arccos(u_i · u_j) is the distance between sites; construction v5 removes each site's own level first.
2. **The sample's reading (statistics).** Each region's mean change in the sample's own spread of regions, against the line chance
   crosses less than once in 20 samples.
3. **Where the law could enter (open, SP1).** Through the healthy expectation at each site: the held level from M (A4, M2), the islands' meter
   (T1), the clustering statistic (C1) and the cell shares (D1). Construction test 7 passed; sample test 1 met on distance, not on regions
   (0 of 27); the null test is not part of this release.

### stage_info_sphere.py::counting_floor
The expected squared Fisher-Rao angle at each site of a healthy sample read n times at its true level, summed exactly over every
read outcome (binomial); the large-n value 1/(4n) above 200 reads.

### stage_info_sphere.py::info_vectors
The square-root vectors of a sites × cell types matrix.

### stage_info_sphere.py::fr_angle
The Fisher-Rao angle between pairs of sites, in the full space.

### stage_info_sphere.py::globe
Construction v1: centered, projected on the three leading directions, scaled to 1; with the share of the spread the three directions keep.

### stage_info_sphere.py::_spread
Interleaves the bits of a pixel coordinate, for the NESTED pixel number.

### stage_info_sphere.py::level_free
Construction v5 (development): each site's square-root vector minus that of a flat profile at the site's own mean level, scaled to length 1, so
the globe places sites by how they depart from their own level across the cell types, not by the level itself (a test on real cells found the
level dominates). Sites with no departure have no direction and are counted.

### stage_info_sphere.py::ang2pix_nest
The standard HEALPix NESTED angle to pixel; checked by a round trip through `stage_v4.nest_pix2ang` on all 196,608 pixels at NSIDE 128.

### stage_info_sphere.py::to_pixels
The pixel of each globe point.

### stage_info_sphere.py::concentration
How tightly a group of sites lands together: the length of the mean of its globe points (1 = one point, near 0 = spread over the sphere).
**Label: standard.** This is the mean resultant length of directional statistics, the field's usual measure of how concentrated points on a
sphere are; it is not ours. What the information sphere adds is where the points come from (the square-root map of each site's methylation
across cell types) and the tools that read the map.

### stage_info_sphere.py::edge_ratio
The mean jump of the mean-level map across HEALPix base-face edges over the jump within a face (about 1: no grid edges).

### run_sample.py::_build._R
With --build info-globe: the concentration R of a set of sites on the information sphere (the length of their mean direction, 0 spread evenly, 1 all in one place), reported for each family and each direction in the build record; at least 20 sites, else none.

### stage_info_sphere.py::save_layout
Freezes the information sphere's layout (every site's id, direction and role, and the atlas file's fingerprint) in Runtime Matrices/Info_Sphere,
written by `--build info-globe`, so every sample is placed on the same sphere.

### stage_info_sphere.py::load_layout
Reads the frozen layout back.

### stage_info_sphere.py::groups_of
The regions a sample is read on: each family's clearly marking sites (margin at least 0.10), split by direction (methylated there, or
unmethylated there), the same groups the picture colors.

### stage_info_sphere.py::sample_reading
One sample on the information sphere. It takes the change the address globe already read at each site (the site's difference from the
sample's own expected healthy self, in that site's healthy width and the sample's own spread), so both globes read the same change. Each
region's mean change is put in standard errors, then in the sample's own spread of regions (median and spread over the regions
read, as the address globe reads its blocks in its own block spread). A region has changed beyond the line chance crosses less than once
in 20 samples (5 % family-wise over the regions read). Also the Fisher-Rao angle between the sample and its expectation at each site, and
its root mean square: the sample's distance from its own expected healthy self. Nothing fitted.

### stage_info_sphere.py::roles
What groups a site with its neighbors on the information sphere. With each site's own level taken out (construction v5), a site's direction
is set by how it departs from that level across the cell types, so the cell where it departs most is the identity it carries: returned with
the sign (methylated there, or unmethylated), the size of that departure, and the margin over the next cell. The 15 families that color the
picture are a *stated* grouping of the atlas's 79 cell types by tissue and lineage (FAMILIES); nothing is computed from them. Measured, not
assumed: a cell's methylated and unmethylated sites gather on opposite sides of the sphere (T cells: two groups, each tight, R 0.88 and 0.86).

### info_sphere_viewer.py::_b64
Packs an array into text so the page carries its own data and needs no other file.

### info_sphere_viewer.py::regions
Computes, for each family, a smoothed density of marking-site directions over a grid of points spanning the sphere's surface. It takes an array of 3D unit direction vectors, an array assigning each vector to a family index, the number of families, and parameters controlling the grid resolution and kernel width. For each grid cell it sums a von Mises-Fisher kernel (an exponential function of the dot product between the cell's direction and each input vector) over all vectors belonging to that family, processing the grid in chunks for memory efficiency. It returns a three-dimensional array of shape (height, width, number of families) giving each family's density value at every latitude-longitude grid cell, intended for visualizing or comparing the spatial distribution of each family's marking sites as a texture.

### info_sphere_viewer.py::territory_texture
Colors each direction by the family most over-represented there: its share of the local density divided by its share of all clearly marking
sites (the enrichment), so a large family does not color the sphere by size alone. The glow grows with the enrichment and the density; it
dims where two families are nearly equal, which draws the dark lanes between regions; empty sky stays dark.

### info_sphere_viewer.py::territory_peaks
Where to write each family's name: up to two directions where it is most enriched and leads, at least 55 degrees apart (*stated*).

### info_sphere_viewer.py::write
Writes the information sphere as one page with everything inside it: every site's direction, cell, sign, size and margin; the region
picture; the labels; and the page's own drawing code. The drawing turns the sphere, shows the regions, the sites as points, a wire
graticule for depth, and reads which family's region is under the pointer. Its page (checked control by control): redraws only while turning or after a control changes; a family shown alone or one cell type chosen turns the sphere to face it and stops the turn; the readout states how strongly a family's sites gather, how many sites a chosen cell has at the slider's setting, and, on a sample with no changed region, why nothing remains at full fade.

### stage_info_sphere.py::build
The layout and its report: variance kept, sky covered and masked, distance agreement on 5,000 seeded pairs, edge ratio, and for each named
group its concentration against the 99th percentile of 500 random groups of the same size.

[Contents](README.md) · [Previous](DC_31_17_the_whole_genome_globe_development.md) · [Next](DC_33_18b_iam_s_information_sphere_development.md)
