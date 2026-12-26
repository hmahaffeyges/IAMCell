# IAMCell Glossary

IAMCell uses the field's words wherever the field has one. Where an idea is new, it keeps its own word, defined here beside the field's nearest term.

| Term | Meaning | The field's nearest term |
|---|---|---|
| **M** | the energy of one ATP divided by the thermal energy at the cell's temperature, M = ΔG_ATP / (N_A k_B T) = 20.94: a dimensionless margin of the cell's ordering work over the thermal noise that erases its record, the Mach of the methylome. Every fixed point of the scale follows from it. | none; built from the in-cell free energy of ATP hydrolysis, ΔG_ATP / RT |
| **steady-state maintenance error (ε)** | the chance that a maintained methylated CpG reads unmethylated at steady state: the balance of losses against restores, ε = 1/(1 + g/f) = 0.04454, from M alone. | related to, but not the same as, the per-division maintenance (copy) error measured from hairpin bisulfite data |
| **restore** | one maintenance event that puts back a lost methyl mark; it costs one SAM, two ATP-equivalents. | maintenance methylation (DNMT1-UHRF1) |
| **restore balance (g/f)** | restores per loss at a site: 21.45 for a maintained site. | none (new) |
| **domain looseness (l)** | a measured number for each domain: the share of its CpGs that are not maintained. A site's hold turns over at l* = 1/e, a constant of the law, not a fitted cutoff. | PMD (partially methylated domain), which the field calls by segmentation as a yes/no; the domains past 1/e are the field's PMDs |
| **loose share (L)** | the share of a sample's or cell type's CpGs that sit in loose domains (past 1/e). | PMD fraction (from segmentation) |
| **floor** | the least error a single ATP can buy, 1/(1 + e^M) ≈ 8 × 10⁻¹⁰: the most faithful record one ATP can buy; no reading falls below it. | none (new) |
| **reference point** | the value 1 on the scale: the level a maintained record must read, computed from M, not taken from control samples. | none; the field compares with control samples |
| **ceiling (full surface)** | every identity site at equal odds: the record saturated, at its most disorder (entropy). Right of the reference point is less fidelity: kept-methylated sites losing marks and kept-unmethylated sites gaining them both move a site right, toward equal odds. | none (new) |
| **right and left of 1** | Right of 1 is the direction of rising entropy on the cell's surface: maintained marks lost and stray marks written at sites the cell keeps unmethylated, toward the full surface. Left is a tighter record than the law, toward the floor. Gain and loss name which way a methylation level moved; left and right name where that places the cell. | none; the field reports gain and loss (hyper- and hypomethylation) |
| **equal odds** | a site written either way equally often: level ½, the maximum-entropy state of a two-state site. It is the law's level for a site written without a sustained push, and the state of every identity site at the ceiling. | 50 % (intermediate) methylation; maximal methylation entropy |
| **equations of state** | the relations that fix what a continuously paid record must read: a driven steady state, not equilibrium. | none (new) |
| **power-system terms** | operating range, rating, load, power factor and angle are used beside the field's terms because the record behaves like a driven grid, paid continuously, with losses and restores. | none (analogy) |
| **instrument** | a measurement procedure that returns a value traceable to a physical reference, with its uncertainty (the metrology sense); IAMCell's readings and scores are each made by one. | tool, pipeline step |
| **the Deconvolver** | IAMCell's reference-based deconvolution: which cell types' DNA is in the sample and in what shares, with 95 % intervals, from the atlas's 74 purified cell types (sequencing) or 79 (arrays). | reference-based cell-type deconvolution |
| **maintenance reading** | a cell's steady-state maintenance error read against IAM's Law, as a ratio: 1 at the reference point, left of 1 more fidelity, right of 1 less fidelity. | maintenance error rate, against control samples |
| **de novo reading** | a cell's writing at sites it keeps unmethylated, read against IAM's Law the same way. | de novo methylation rate |
| **methylation entropy reading** | the disorder of a cell's methylation at its identity sites, read against IAM's Law. | methylation entropy |
| **clustering reading** | whether departures from the law gather in particular regions of the genome rather than spread evenly. | differentially methylated regions |
| **operating range** | the band around 1 within which a reading on the law falls for a person without disease: twice the combined uncertainty of the sample's own measurement and the person-to-person spread. | reference interval |
| **laboratory term** | one number per laboratory that places its libraries on the law's scale, measured once on that laboratory's own non-cancer samples. | batch correction |
| **the Information Sphere** | a map of the genome's units that differ between cell types, laid out so that units behaving alike sit close together; each sample is drawn on it. | none (new) |
| **the Globe** | every CpG of the genome on one equal-area map of the sphere (HEALPix), so samples and cell types can be compared site for site. | genome browser track |
| **the Locator** | names where along the genome a departure sits: the region, the nearby genes and the CpG-island context. | region annotation |
| **self-tare** | an array's own fixed sites, which every cell type holds alike, used to put its levels on the reference arrays' scale. | normalization |
| **the one button** | the single command that reads a sample from intake to report. | pipeline run |

The same terms are explained in context in the [IAMCell Primer](IAMCELL_PRIMER.md).

[IAMCell Documents](README.md) · [Back to IAMCell](../README.md)
