# The two strands of a maintained CpG keep their marks independently

**Standing:** Prediction derived from M; measured on one cell type.

## The question

A CpG sits on both strands of the double helix. When a maintained site loses a mark, does the other strand tend to lose it too, or does each strand keep its own?

## How IAMCell answered it

The law predicts the answer before any data: at a maintained site each strand is lost with the steady-state maintenance error and restored on its own, so the half-marked share of pairs is 2ε(1 − ε) = 0.0851. The prediction was then read on human fibroblasts sequenced on both strands, one cell at a time (233 cells, GEO GSE280161), at sites sorted by how uniformly the cells hold them.

## The result

Where cells differ in which sites they hold, the strands appear to agree strongly (coupling about 25), because a cell either holds a site on both strands or leaves it. At sites every cell holds (level at least 0.98, 79,336 pairs), the coupling falls to 0.45, consistent with independent strands (synthetic independent strands read 0.64 to 0.75 by the same method).

## What it teaches

Maintenance works strand by strand, one restore per strand, as the law's picture of the methylated side assumes. Apparent strand agreement in pooled data is mostly a record of which sites each cell holds, not of pairs kept together.

## Where else it may matter

Reading hemimethylation in other tissues and in aging; separating site choice from maintenance in single-cell data.

## Reproduce it

The prediction: `python3 2_reference_scale/IAMCell_equations.py`. The single-cell read: script in preparation for this folder.

[Back to the list](README.md)
