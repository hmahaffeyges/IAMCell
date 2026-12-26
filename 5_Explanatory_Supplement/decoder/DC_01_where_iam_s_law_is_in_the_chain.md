[Contents](README.md) · [Previous](DC_00_how_to_read_the_decoder.md) · [Next](DC_02_inputs_every_number_the_chain_reads_with_its.md)

## Where IAM's Law is in the chain

The law: holding a mark costs energy paid at the surface that holds it, at that surface's own temperature, never less than k_B T ln 2 per bit
(Landauer). For a cell the surface is the DNA, at 310 K, and the drive is one ATP: M = ΔG_ATP / RT = {{canon:M_cell:.2f}}. Every IAM quantity
the chain reads comes from that one statement; everything else in the chain is standard method.

- **The floor (derived).** A mark held behind a wall of M thermal kicks is lost with odds 1/(1 + e^M): millions of times below any reading.
- **The ceiling (derived).** One bit per site, every identity site scrambled: H(β) = 1 bit at β = 0.5 (Methylation entropy reading's `_ceiling` caveat).
- **The healthy level (derived from M alone).** A mark kept by a constant push of two ATP equivalents per restore (one S-adenosylmethionine) against
  thermal kicks (first passage under a drive) has odds(w) = (w/2) / (1 − (1 − e^−w)/w) restores per loss at w = 2M: steady-state maintenance error
  {{canon:eps0_candidate:.4f}} per site and held share φ = E_hold/M = {{canon:phi_candidate:.4f}} from M alone. In mature blood no eraser share is
  needed (a lead); in stem and progenitor types the measured eraser share is part of that type's distance from Maintenance reading's one line. Read through
  the counter at the sample's own clustering it gives Maintenance reading's derived intercept, 0.0359 at the healthy clustering (Section 9), and through H(β)
  the healthy level at fully maintained methylated sites, which arrays cannot resolve (Section 5). The chain reads against the measured references; the
  derivation explains them. The measured Maintenance reading line sits {{canon:lab_reading_atlas:.2f}} times the derived level in the atlas laboratory and {{canon:lab_reading_second_lo:.2f}} to {{canon:lab_reading_second_hi:.2f}} times it in
  the blind-test laboratory: the laboratories' reading, not the cells (Physics root, 'What is derived, what is measured, and what is open').
- **What every Maintenance reading reading carries.** Besides A, each reading keeps the count's run lengths (loss runs against the
  independent expectation), the steady-state maintenance error in firm and loose tiles (the line tested tile by tile), and the meter's own fields. On a molecule
  file (.pat) the meter's fields are empty: conversion failure and the T-to-C slip are counted only from an aligned BAM, and the lambda
  spike-in only on the count-only route. None of these fields is used by A or the state; they are recorded.
- **The derived line beside A.** An Maintenance reading reading from a molecule file whose clustering (coupling) lies inside the forward table's range also gives A_derived: the steady-state maintenance error over the line whose
  intercept is the steady-state maintenance error from M alone ({{canon:eps0_candidate:.4f}}, no eraser input in mature blood, a lead) read through this counter
  at the sample's own clustering (Runtime Matrices/IAM_A_SelfRef/derived_line_v1.json), with the measured slope. A (the measured line) stays
  the default until the control-free test shows one healthy band serves every cell type; the atlas laboratory's {{canon:lab_reading_atlas:.2f}} times the derived
  level ({{canon:lab_reading_second_lo:.2f}} to {{canon:lab_reading_second_hi:.2f}} in the blind-test laboratory) is that laboratory's reading, corrected by one laboratory term, not the cells.
- **Islands and clock sites in every reading.** Each sequencing reading also counts, by the same rules as the steady-state maintenance error, the held and
  absent sides at the islands region (sites every healthy cell type keeps unmarked, so what is counted there is the library's own meter,
  register T1) and at the epiTOC2 mitotic-clock CpGs with 25 CpGs either side, written as iam_a.sites. No reading uses them yet.
- **The healthy band on the derived line.** Where A_derived exists the reading also gives state_derived: A_derived against band v2
  (Runtime Matrices/IAM_A_SelfRef/band_v2.json), the 2.5th to 97.5th percentile of A_derived over the healthy atlas libraries read by the one
  button, by the same rule as band v1. Band v1 on the measured line stays the default and keeps its commissioning record; band v2 is in
  commissioning, because the libraries that set it also set the line. The report prints A_derived and state_derived beside A, marked in commissioning
  (report_v4._iama_derived). Readings from an aligned BAM get neither (the BAM count has no clustering), and the report says so.
- **Methylation entropy reading sequencing at maintained methylated sites, against the derived level.** Each sequencing Methylation entropy reading reading also gives A_derived_held: the library's
  disorder over the cell's held identity sites (atlas level at least 0.80) over the disorder of 1 - eps0 ({{canon:eps0_candidate:.4f}}, the held
  error from M alone) at each site's own read count. It sits beside A; the per-type reference stays measured, because each type's own position (A8) is measured, not derived.
- **The balance (derived form).** Lost with probability f and restored with g, the steady-state maintenance error settles at ε = f/(f + g), E_hold = kT ln[(1 − ε)/ε]
  (Section 9).
  Established neighbors: the floor 1/(1 + e^M) is the one-step copy limit of Sartori and Pigolotti (2013); England's (2013) bound
  from detailed balance says that holding a mark at error ε costs at least kT ln(1/ε) of heat per interval, about 3 kT at the
  derived level and one ATP at the floor. Both rest on Landauer's price of a bit at kT.
- **Active demethylation (TET) (measured, by cell type).** The share of losses the erasers cause is measured in eraser-removal libraries: 13.6 % in stem cells, about 5 % in hematopoietic progenitors, near zero in mature B cells; its price per erasure is calculated
 . Maintenance reading has one line for every cell type: in mature blood the share drops out (a lead), and in stem and progenitor types it is one
  contributor to that type's distance from the line, inside each type's own level, which the law sets from the cell's own loose domain (register A8, answered).
- **The bit.** Methylation entropy reading reads disorder in bits, H(β); Maintenance reading reads the steady-state maintenance error, the share of maintained methylated sites wrong at any moment.

[Contents](README.md) · [Previous](DC_00_how_to_read_the_decoder.md) · [Next](DC_02_inputs_every_number_the_chain_reads_with_its.md)
