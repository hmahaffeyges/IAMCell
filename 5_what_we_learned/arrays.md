# Arrays follow the law's levels on average, with offsets that belong to the cell type

**Standing:** Measured; the source of the per-type offset is open.

## The question

Can a methylation array be read on the law's own levels through one response curve per platform, so the array atlas is needed only to fit that curve?

## How IAMCell answered it

One response curve was fitted per platform and probe design (450K and EPIC, Infinium I and II) between the law's level at each CpG and the purified array level, on 56 cell types, each tested with itself left out of the fit.

## The result

Pooled over cell types, the arrays meet the law's levels on all four units (mean departures −0.0027 to −0.0002). Cell by cell they do not: each type sits off by up to about 0.045, with a spread of 0.014 to 0.018 between types on maintained sites, and the same cell types are offset the same way on both platforms and both probe designs.

## What it teaches

Because the offsets repeat across platforms, they belong to the cell type, not to the array. Either the law's layout inputs for those types or their purified array samples carry them; the sequencing atlas can tell which.

## Where else it may matter

Reading archived array cohorts on the law's scale without a measured reference, once the per-type offset is explained.

## Reproduce it

Script in preparation for this folder.

[Back to the list](README.md)
