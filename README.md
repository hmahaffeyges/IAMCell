![IAMCell: Physics of Informational Fidelity, Metrology of the Methylome](5_Explanatory_Supplement/figures/iamcell_logo.jpg)

# IAMCell: Physics of Informational Fidelity: Metrology of the Methylome
### IAM's Law: Informational Actualization and the Mach of the Methylome

> **New here?** Start with the [IAMCell Primer](5_Explanatory_Supplement/IAMCell_Primer.md) ([as a web page](https://hmahaffeyges.github.io/IAMCell/5_Explanatory_Supplement/IAMCell_Primer.html)): what IAMCell measures, how and why, in plain language for physicists, biologists, engineers and anyone curious. Terms are defined in the [glossary](5_Explanatory_Supplement/GLOSSARY.md).

IAMCell measures DNA methylation as what it physically is: not a static mark, but a dynamic record whose fidelity is held against constant loss and paid for in real time, in ATP at the cell's own temperature, the way a powered circuit holds its state. Its error and its cost are set by thermodynamics, not described by statistics after the fact.

We offer the field a physically derived reference scale for DNA methylation: an energy scale in units of k_BT whose fixed points (a lower bound, a reference point and an upper bound) are computed from the free energy of ATP hydrolysis and the cell's temperature, not set from control samples. Its values are traceable to the SI's defining constants and stated with their uncertainty, and each laboratory enters only through a measured calibration term. The scale follows from a candidate physical law, the foundation of the Informational Actualization Model; we call its application a physical metrology of the methylome. Most research focuses on location; ours focuses on performance. Where the field asks what and where, we ask how and why. Instead of only looking for answers in what has already been recorded, we are asking questions no one has asked before.

## Why this matters

![IAM's Universe: a zoom from the cell to one CpG](5_Explanatory_Supplement/figures/iam_ill_universe.png)

<sub>**IAM's Universe.** From a whole cell down to a single CpG, and what IAMCell reads at every scale.</sub>

**A record that has to be paid for.** Most of the field knows DNA methylation as marks that are written and then copied. Physics sees something more: a record that is lost continuously and restored continuously, paid for as it goes, the way computer memory is refreshed or a quantum bit is error-corrected. Landauer showed in 1961 that settling one bit costs at least *k*<sub>B</sub>*T* ln 2, and this was verified directly in 2012 (Bérut et al., *Nature* 483, 187). Jacobson showed in 1995 that the same thermodynamics, applied at horizons, yields Einstein's field equations as an equation of state (*Phys. Rev. Lett.* 75, 1260). IAM's Law, a candidate law of physics offered here for test, names the surface where the price is paid: for the cell, the chromatin at 310 K, with one ATP of one ATP. *Established:* Landauer, Jacobson. *Candidate law:* IAM's Law. *Derived from it:* everything below.

**From comparing to measuring.** Because the record's running cost is fixed by physics, so are the marks on its gauge: the floor, the reference point and the ceiling come from ATP and temperature, not from a control group. One sample, read cell type by cell type, gets a distance from the reference point and from the ceiling, with its uncertainty. The field's four hard limits remain: the chemistry destroys the sample, bulk samples average cells together, single cells give sparse data, and the cell's own machinery is noisy. What changes is the comparison: a frozen snapshot is read against a derived steady state, not against other people. The noisy spread the field has learned to describe statistically is predicted from the start (maintenance error rate 0.0445 per site, 21.45 restores per loss, 3.07 *k*<sub>B</sub>*T* per held mark). The predicted efficiency, 14.6 % of each ATP, met the 14.7 % measured in cells.

**Both records on the chromatin surface.** The surface IAM's Law names, the chromatin, keeps two records at once: its methylation, and the packing of its DNA on nucleosomes. A paired-end sequencing read carries both: its methylation calls, and its two ends, where the DNA was cut between nucleosomes. From the same press of the button, IAMCell also reads the fragment channel: the fragment size profile (DELFI's short and long classes), the nucleosome footprint at open chromatin (Snyder's and Griffin's windows) and how sharply nucleosomes are positioned. Each is read with established geometry and organized by the law, in firm and loose regions split at the law's point l* = 1/e, and each cell's fragment pattern is checked against its methylation on the same molecules. That the positioning should blur as a region loosens is a lead these readings are built to test. The fragment channel needs an aligned paired-end BAM file; on a methylation-only file it says so and gives no number.

**What a researcher can do with it.** Run the one button on your own sequencing or array data. Check the result against the known-answer samples that ship with the chain, then against the derivation, which is open line by line. Every number in the output is tagged by how it is known: derived, measured, or established.


## Quick start

Everything you need is in this repository and one Zenodo download. Python 3.11; EPIC v2 raw array files also need R with Bioconductor's SeSAMe (450K and EPIC v1 need only Python).

**1. Get IAMCell and its packages**

```
git clone https://github.com/hmahaffeyges/IAMCell.git
cd IAMCell
pip install -r IAMCell_Instrument/chain/requirements.txt
```

With Anaconda, make a separate environment for IAMCell first (`conda create -n iamcell python=3.11` and `conda activate iamcell`), then run the `pip install` line, so its pinned versions do not touch your other work. Linux and macOS (Apple silicon) both install from this file; the optional bigWig input installs on Linux only.

**2. Get the sequencing atlas** (sequencing samples only; array samples need no download). One command fetches it from Zenodo ([10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829)), checks every file and resumes if interrupted; about 26 GB unpacked.

```
python3 IAMCell_Instrument/atlas/tools/fetch_atlas_v3.py atlas
export IAMCELL_ATLAS=$PWD/atlas
```

**3. Put your files in a folder and press the one button**

```
python3 IAMCell_Instrument/chain/interface/run_folder.py my_samples --out reports
```

The folder can hold Illumina array IDAT pairs (`NAME_Grn.idat` with `NAME_Red.idat`), sequencing molecule files (`.pat.gz`), per-CpG coverage tables (`.cov.gz`) and, beside a molecule file of the same library, its aligned paired-end BAM for the fragment readings (a BAM alone is not enough: the cells and every reading on IAM's Law need the molecule file). Each sample gets its own report (HTML and PDF) and data bundle in `reports/`, and `reports/summary.csv` lists how every sample ended. To read one sample at a time, use `IAMCell_Instrument/chain/interface/run_sample.py` (`--help` lists every option). The full guide, with what each input needs and what comes out, is in [IAMCell_Instrument/README.md](IAMCell_Instrument/README.md); the tests we ran, with their data and commands, are in [6_Tests](6_Tests/README.md).


## Two uses of IAMCell

IAMCell has two uses. **Measuring a sample:** each cell is placed on the law's scale, its distance from 1 is read against the normal operating range, and the genes blocked on the unmethylated side are named, for early detection of departure. **Asking questions of the methylome itself:** because the law fixes the scale from physics, a question about how the record is kept becomes a measurement with an uncertainty rather than a comparison between groups, and anyone can ask it of their own data. Each page below is one question IAMCell has answered: the question, how it was answered, the result with its standing (derived, measured, or open), what it teaches, and where it may matter. See [what IAMCell has taught us](5_Explanatory_Supplement/what_we_learned/README.md), and [how each kind of sample is read](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md): every path a sample can take, each instrument in the order it runs, linked to its Handbook row.

![IAMCell: the early universe beside a black hole, a fertilized egg's zinc spark beside the genome](5_Explanatory_Supplement/figures/iamcell_banner.jpg)

<sub>Fidelity begins and entropy ends: a new record and a saturating one, in the sky and in the cell: the early universe beside a black hole, a fertilized egg's zinc spark beside the genome (an analogy).</sub><br>
<sub><sub>Planck 2018 CMB map (SMICA), ESA and the Planck Collaboration; zinc spark: illustration after Duncan et al. 2016, Sci Rep 6:24737; the genome: the IAM Sequencing Atlas, 28.2 million CpGs on a HEALPix sphere.</sub></sub>


## IAMCell beside current practice

<details><summary><b>Show: IAMCell beside current practice</b></summary>


Current methods compare: a sample is read against control samples chosen for the study, so the answer moves with the controls, and there is no zero and no fixed scale. IAMCell measures: IAM's Law fixes the scale (the floor, the reference point and the ceiling) from the free energy of one ATP and the cell's temperature, so one sample, cell type by cell type, gets a distance from the reference point with its uncertainty. The table sets each task beside the field's current practice.

| Task | Current practice | IAMCell | What it makes possible | Shown so far |
|---|---|---|---|---|
| **The reference a sample is read against** | the mean of control samples chosen for each study; it moves with that choice and has no zero and no units | computed from the free energy of one ATP and body temperature: the floor 1/(1+e^M), the reference point 1, the ceiling (every identity site at equal odds); the same for every study | a reading that means the same thing in every laboratory and every study, with no shared controls | maintained level 95.55 % predicted from M alone; share of each ATP kept as hold 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Reading one sample** | group statistics: cases against controls; a single sample has no reading without a reference group | one sample, cell type by cell type: a distance from the reference point and from the ceiling, each with its uncertainty | a measurement for one person at one time, repeatable and comparable over time | planted known-answer checks on every reading |
| **Putting a laboratory's data on a common scale** | batch correction: an additive and a multiplicative effect for every CpG and every batch, fitted to each study's own samples (detail below) | one measured number per laboratory, the same for every cell type and site, measured once (the reference laboratory's: 1 (95 % 0.975–1.013), read through the counter's exact expectation) | adding a sample or a study changes nothing already read; a laboratory problem shows up instead of being absorbed | reference laboratory residual 0.998 (95 % 0.983–1.008, 54 cell types, 132 libraries) |
| **Which cells a sample came from** | a fit of the sample to the measured mean levels of reference cell types (non-negative least squares or fragment-level methods); intervals, where given, assume the set of cells present is known | each cell type's reference levels from IAM's Law at its own layout; the cells clearly present refitted alone; every interval includes the uncertainty of which cells are present | small present cell types are not diluted by slivers given to absent ones; an absent cell reads 0 with an honest bound | on 114 planted samples: all 74 pure types recovered (lowest 0.993); absent types' intervals contain 0 in 100 %; planted shares inside their intervals in 94.7 % |
| **Whether a tissue's DNA in plasma is changed** | the shares say which tissues contribute; whether a tissue's DNA is altered is judged against control plasma | each cell type found is scored on the law at its own domain looseness, with no control plasma | a reading for each organ in one blood draw, on the same scale as tissue | planted per-cell checks met their bars |
| **Calling a CpG methylated or unmethylated** | fixed cutoffs chosen by convention (for example below 0.2 unmethylated, above 0.8 methylated) | three states with levels from the law (maintained 1 − ε, unmethylated 1/(1 + D), equal odds ½), chosen by likelihood at each CpG | a state call with a physical meaning and a probability, at single-CpG resolution | built into Atlas_IAMCell v3 at all 28.2 million CpGs |
| **Partially methylated domains** | regions found by segmentation (hidden Markov models or tuned thresholds), a yes-or-no call | a continuous looseness for every domain, with the turning point at the constant 1/e from the law | the boundary is the same in every sample and every laboratory; a domain's state is a number, not a call | domain amount 0.2928 predicted, 0.291 measured blind |
| **Disorder in the methylation record** | methylation entropy and related scores, read against control samples; no expected value for a maintained cell | the expected disorder of a maintained cell is fixed by the law (steady-state maintenance error 0.04454), so the same counts become a distance on the scale | disorder read as departure from a known value, not as rank among samples | planted known-answer check met on molecules drawn on the law |
| **Telling person-to-person difference from counting noise** | replicate concordance across samples | split-half noise maps at every CpG (a cosmic-microwave-background method), separating the counting from the person | an uncertainty for each CpG that says how much is the person and how much is the measurement | built in the atlas (noise maps 1 and 2) |
| **Change within one person** | a sample compared with population ranges | the person's own share of variance (one sixth, from the double helix) cancels against the person's own cells and earlier samples | a person-specific width for change over time and for one organ against the person's other cells, narrower than between two different people (the person's sixth cancels) | width 0.096 to 0.088 on the planted check; false calls 4.3 %, planted organ caught 97.7 % |
| **Where in the genome the methylation departs** | differentially methylated regions called between groups of samples | one sample read against the law at each place, by region family and along single molecules, each place named | places found in one sample without a comparison group, including regions arrays cannot see | planted windows: 10 of 10 called, none false |
| **Whether one sample's maintenance is off** | a z-score against a matched control distribution | a z against the law's derived steady-state maintenance error, with the uncertainty from the sample's own molecules | an alarm for one sample with no control group | planted check: maintenance exact expectation reads 1.0002 ± 0.0046 on the law |
| **What keeping the methylation costs** | maintenance fidelity as a probability per site; DNMT1 processivity measured in vitro | the share of each ATP kept as hold, and the ATP equivalents paid per restored mark, each against the law's reference (0.1464; two ATP equivalents per restore) | a sample's maintenance stated in energy and bits, at the cell's own temperature | share of each ATP kept as hold: 0.1464 predicted, 0.1473 ± 0.0057 measured |
| **Whether losses cluster along a molecule** | correlation between neighboring CpGs and read-level disorder, against other samples | losses on maintained molecules counted in pairs and runs against the exact count independent losses give each molecule | clustered loss (one failed pass) told apart from scattered loss, in one sample | planted clustering at 1.5 times: 10 of 10 windows called, none false |
| **Distance between methylation states** | differences in beta or M values against controls | the Fisher-Rao angle from the sample's state to the state the law predicts for its own cell mix, with a counting floor | a distance with a zero and a scale; on arrays, through the platform's measured transfer | a sample drawn on the law reads 1.004 ± 0.012 (arrays, planted) |
| **Seeing the whole methylome at once** | linear genome browsers and circular plots | an equal-area map of the genome (HEALPix, from cosmic-microwave-background analysis), every region weighing the same | one sample's departures from the law compared pixel for pixel with the law or with the same person's earlier sample | built; the Globe's planted checks met |
| **Reading tissues** | tissues or cell types compared with each other | every Information Sphere reading repeated for each tissue family against the same law | a family that departs is seen departing from the law, not from the other families |  |
| **Methylation arrays** | normalization, then beta or M-value differences against controls | the law's levels carried onto each array platform through its measured response (probe design, dye bias), so an array reading can be placed on the same scale as sequencing | array and sequencing samples on one scale | array transfer, distance and globe built and checked on planted arrays; the test on purified-cell arrays is planned with its bars written |
| **The uncertainty of a result** | p-values and false discovery rates for group differences | an expanded uncertainty (k = 2) on each reading, as in measurement science, traceable to the SI's defining constants through k_B and N_A | a result that can be stated, reproduced and audited like any physical measurement | every reading carries its interval; the measured range of ATP free energy (53.5–61.7 kJ/mol) is carried into the law's numbers (maintenance error 0.0393–0.0449) |

*Current practice as described in:* Bell et al. 2011; Landau et al. 2014; Burger et al. 2013 (MethylSeekR); Feng et al. 2014 (DSS); Gorski et al. 2005; Johnson et al. 2007 (ComBat); Wang et al. 2025 (ComBat-met); Laird et al. 2004; Fu et al. 2010; Moss et al. 2018 (meth_atlas); Loyfer et al. 2023 (UXM); Xie et al. 2011.


</details>

### Placing a laboratory on the scale, in detail

| | Batch correction (current practice) | IAMCell |
|---|---|---|
| Parameters per laboratory | two per CpG per batch (hundreds of thousands on an array) | one number |
| Estimated from | each study's own samples, every time | the laboratory's own libraries, once |
| Corrects toward | the average of the samples present | the law's fixed scale |
| Can absorb biology | yes, when the design is unbalanced; false differences have been shown (Price and Robinson 2018; Zindler et al. 2020) | hardly: one number shared by every cell type and site cannot fit a cell-specific change |
| Adding a sample or study | refit (incremental forms exist for this, iComBat 2025) | nothing changes |
| The reference laboratory | corrected like any other batch | 1: nothing to correct |

One number per laboratory is too stiff to hide anything: a laboratory whose readings needed different corrections for different cell types or sites could not be brought onto the scale by one term, and that disagreement is itself the warning. Per-site, per-batch parameters can always fit, which is why they can create or erase differences.

## Terms used here

<details><summary><b>Show: Terms used here</b></summary>


IAMCell uses the field's words wherever the field has one. Where the idea is new, it keeps its own word, defined here with the field's nearest term.

| Term | Meaning | Field's nearest term |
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



</details>

### IAMCell by the numbers

Counted from the chain's code at each release ([details in the Handbook](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#numbers)).

- **The code:** 122 modules; 1,556 functions plus 174 inner helpers; 24,580 lines of code and 4,462 lines of in-code documentation; 128 planted checks, each a sample with a known answer the chain must recover.
- **What goes in:** 90 options of the one button, 5 routes into it, and 216 reference files, each linked to the instruments that read it.
- **What comes out:** 406 reportable results, 311 on the sequencing route and 152 on the array route (some on both). By kind: 78 identification, 191 readings on IAM's Law, 51 locations, 13 fragment readings and 73 meter and calibration results; 23 of them come from options. Beside them, 263 settings and run details.
- **What is described:** 204 instruments and tools; 50 pieces of IAM's Law.

## The equations of state of the methylome

DNA methylation is not a static record: it is a continuously paid operation, governed by the laws of thermodynamics and by a candidate law of physics, IAM's Law. From two exact SI constants, the cell's temperature and the free energy of one ATP, the law gives the equations of state of this paid record. In brief:

- **M, the Mach of the methylome:** M = ΔG_ATP / (N_A k_B T) = 20.9405: the energy of one ATP over the thermal energy at 310.15 K, a dimensionless margin of the cell's ordering work over the noise.
- **The floor:** 1/(1 + e^M) = 8.047e-10, the best fidelity one ATP can buy.
- **The hold:** 21.45 restores per loss for a two-ATP restore, so a maintained CpG holds 95.55 % (maintenance error rate 0.04454): the reference point.
- **The price of fidelity:** 3.066 k_BT = 7.91 kJ/mol holds each mark, 14.6 % of each ATP (measured 14.7 %); the other 85.4 % is dissipated as heat.
- **The neighborhood:** a site's hold turns over at domain looseness (the share of a domain's CpGs not maintained; see Terms used here) 1/e = 0.3679.
- **The unmethylated side:** ln D = 4.066 at the turning point; a stray mark at about 1 call in 59.
- **The ceiling:** every identity site at equal odds (1/2), the full surface.
- **The person:** one sixth (0.1667) of person-to-person variance, from the double helix's three states.
- **The restore balance:** 0.3489, between 1/3 (nothing lost) and 2/3 (equal odds).



<details><summary><b>What knowing the equations of state lets you do</b></summary>


*The methylome is a continuously paid record: a live, driven system, like a power grid, in which every mark is restored against loss at a price set by the cell's energy. Knowing its equations of state lets you:*

1. **Read one sample without a control group.** The reference point, floor and ceiling come from the free energy of ATP and the cell's temperature, so your answer does not move with the controls you happened to choose. The laboratory term and the operating widths are measured once on reference material, as a meter's calibration certificate, not chosen per study. *(the hold, the floor, the ceiling)*
2. **Compare laboratories, platforms and years on one scale.** A laboratory enters as one measured term, the same for every cell type, so sequencing and arrays, your laboratory and another, meet on one physical scale. *(one ATP; the laboratory term)*
3. **Score each cell type in a sample, not just the mixture.** Each cell type the instrument finds is read on the law at its own neighborhood, including cell types for which no reference cohort exists anywhere. In cell-free DNA, the cells present are identified and the whole sample is scored at ordinary depth; scoring each cell separately needs deeper sequencing than most plasma libraries carry. *(the neighborhood, the unmethylated side)*
4. **See direction, not just abnormality.** A reading is less fidelity (toward the ceiling) or more fidelity (toward the floor), with its distance from the reference point and its distance to the ceiling. *(the gauge)*
5. **Ask why the methylome sits where it does, not only where.** Why a maintained site holds 95.5 %, why islands stay clear (a stray mark about 1 call in 59), why partially methylated domains begin at 1/e: segmentation thresholds become constants. *(the hold, the unmethylated side, the neighborhood)*
6. **Put an energy on fidelity.** 3.07 k_BT holds each mark, 14.6 % of every ATP: methylation connects to metabolism (ATP state, methyl-donor supply) as a cost you can compute. *(the price of fidelity)*
7. **Follow one person over time with a narrower band than between people.** One sixth of person-to-person variance is the person's own, from the double helix; it cancels when a person is compared with themself, so a change is judged against a narrower range than a comparison between two different people (for two samples, five thirds of W² instead of two W²; still wider than one sample against the law alone, since both samples carry their own five sixths). *(the person)*
8. **Run it the way an operator runs a grid.** Operating ranges, a power factor and an angle to the law, a restore balance between 1/3 and 2/3, a load against the ceiling: a cell's record monitored against its ratings, not against its neighbors. *(the restore balance)*
9. **Put an uncertainty on every number.** Each reading carries its counting band and the person-to-person width (GUM practice), so a real change can be told from noise.
10. **Rebuild it yourself.** Every equation ships with its full derivation and a script that recomputes it; every instrument with known-answer tests you can run.


Every equation, its derivation, the measured inputs and why they are measured, all derived constants and law functions, and where the equations meet measurement, and how they meet Einstein's field equations through the same first law at a surface: [the Reference Scale release](2_reference_scale/README.md).

> ### New to the field: all four releases
>
> **New to DNA methylation** (no prior use found in a literature search, or derived here):
>
> - **A reference scale for DNA methylation derived from physics**: three fixed lines computed from the free energy of one ATP and the cell's temperature: the floor 1/(1+e^M), the reference point 1 (the steady-state maintenance error 0.04454 from M alone) and the ceiling (every identity site at equal odds).
> - **One sample measured on that scale, with no control samples**: one sample, cell by cell, gets a distance from the reference point and a distance to the ceiling, each with its uncertainty, without any cohort of controls; each laboratory enters only through one measured calibration term.
> - **Each cell found in a sample scored on the law at its own looseness (in plasma, where the depth allows)**: after the Deconvolver names the cells in a plasma sample, each cell's maintenance and de novo writing is read on the law at that cell type's own loose share and its own atlas layout, so an organ can be scored without levels from that organ's controls.
> - **The person's sixth: within-person readings with a derived person share of 1/6**: one sixth of person-to-person variance is carried by the person across all their cell types (derived from the dyad, 1/2 x 1/3); against the person's own other cells it cancels, so an organ's departure is read against only what belongs to that cell.
> - **The angle to the law (Fisher-Rao angle), its power factor and its fidelity**: places the sample's methylation state and the state the law predicts on one sphere of probability states and reads the angle between them (the Fisher-Rao distance), its cosine (the power factor: how much of the sample's writing is in phase with the law) and its square (the fidelity); the angle between the law and the atlas is read the same way.
> - **Balanced-ratio null channel (symmetrical components)**: splits the platform calibration between sequencing and arrays into a balanced part and a null part, the way a three-phase system is split into symmetrical components, so an offset or a gain cannot hide inside the cell shares.
> - **Restore balance and its two fixed points (one third and two thirds)**: every restore is read as a balance of what is held and what is lost, (1 + lost/held)/3: it sits at one third when nothing is lost and at two thirds at equal odds, one restore per loss.
> - **Reading the genome the arrays cannot see**: the sequencing readings cover all 28.2 million CpGs; arrays read about 0.8 million.
> - **HEALPix equal-area pixelization** *(from cosmic-microwave-background analysis)*: places every CpG of the genome on an equal-area map, so a whole sample becomes one map in which every region weighs the same and can be compared pixel for pixel with the law or with another sample of the same person.
> - **pseudo-C_ℓ power spectrum of a masked map (MASTER)** *(from cosmic-microwave-background analysis)*: measures at which genomic scale departures from the law occur, single CpGs, regions, domains or whole chromosome arms, correcting for the masked parts of the genome.
> - **Minkowski functionals** *(from cosmic-microwave-background analysis)*: describe the shape of the departing regions on the genome map: many scattered small spots, or a few large connected blocks (the field's focal against block-like changes, made quantitative).
> - **monopole and dipole removal** *(from cosmic-microwave-background analysis)*: measure the sample's overall shift from the law and any large-scale gradient across the genome map before regional departures are read, so a global shift is not read as many regional ones.
> - **noise covariance** *(from cosmic-microwave-background analysis)*: describes how person-to-person differences are correlated between neighboring genomic windows, so that a reading does not count one correlated block as many independent sites.
> - **constrained internal linear combination (cILC)** *(from cosmic-microwave-background analysis)*: a matched filter for one cell type: the marker CpGs are weighted so that the chosen cell's signal is kept and its closest relatives and the sample's offset are removed exactly.
> - **a reference published as a full posterior (CosmoMC / NUTS practice)** *(from cosmic-microwave-background analysis)*: the array atlas is released as a full posterior: the mean, interval and donor spread of every cell type at every site, and 100 posterior draws, so any downstream reading carries the reference's own uncertainty.
>
> **New in form** (the field has a counterpart, credited; what differs is ours):
>
> - **One calibration term per laboratory, measured once by role**: the field removes batch effects against control samples (e.g. ComBat); the difference: a single named calibration term against a physics reference is new in form.
> - **Birth marks: each cell type's identifiers graded by how uniquely they name it**: the field publishes cell-type-specific markers (one cell against all, Loyfer et al. 2023, credited); the difference: grading against the nearest relatives, with per-call likelihood ratios and stability across persons, is new.
> - **The Locator: where the writing departs, read four ways and named**: the field calls differentially methylated regions between groups of samples, against controls; the difference: reading one sample's places against the law, on single molecules and by region family, with every place named and array-blind places counted, is new.
> - **half-mission difference maps and split-half null tests** *(from cosmic-microwave-background analysis)*: the field has split-sample reproducibility; the difference: the per-CpG noise maps are the CMB form.
> - **foreground masks and templates** *(from cosmic-microwave-background analysis)*: masking sex chromosomes and SNP-affected probes is standard practice; the difference: the template treatment of the plasma background is the CMB form.
> - **stacking** *(from cosmic-microwave-background analysis)*: aggregate profiles exist; the difference: weighted stacking for detection is the CMB form.
> - **residual null tests and jackknife** *(from cosmic-microwave-background analysis)*: jackknife errors are standard statistics; the difference: null tests of a fit's residual are the CMB form.
> - **cross-check of independent experiments** *(from cosmic-microwave-background analysis)*: the field compares methods on the same samples; the difference: a per-cell discordance reading is the CMB form.
> - **end-to-end simulations** *(from cosmic-microwave-background analysis)*: the field uses in silico mixtures; the difference: full end-to-end simulation of the instrument is the CMB form.
> - **MCMC posterior of a bounded parameter (the 'banana' contour, CosmoMC practice)** *(from cosmic-microwave-background analysis)*: Bayesian deconvolvers exist (e.g. decemedip, 2025); the difference: the bounded near-zero interval read from the full posterior is the CosmoMC form.
> - **Fisher-matrix identifiability (Fisher forecasting)** *(from cosmic-microwave-background analysis)*: the field notes collinear references; the difference: the Fisher-forecast form is cosmology's.
> - **signal-to-noise at a given depth (the observer's sensitivity at a given integration time)** *(from cosmic-microwave-background analysis)*: the field selects markers by effect size (Loyfer et al. 2023, credited); the difference: dividing by noise separated into person and counting at a stated depth is the observer's form.


</details>

## The four releases

| Folder | Release | Record |
|---|---|---|
| [`1_atlases/`](1_atlases/README.md) | **IAMCell Atlases**: physically referenced DNA methylation atlases of human cell types for whole-genome bisulfite sequencing and methylation arrays | published on Zenodo |
| [`2_reference_scale/`](2_reference_scale/README.md) | **IAMCell Reference Scale**: a physically derived reference scale for DNA methylation maintenance and de novo writing, computed from ATP free energy and temperature | in this repository |
| [`3_deconvolution_suite/`](3_deconvolution_suite/README.md) | **IAMCell Deconvolution Suite**: the IAMCell Deconvolver, a physically referenced, cross-platform reference-based deconvolution method for DNA methylation sequencing and array data, with its toolkit | in this repository |
| [`4_fidelity_suite/`](4_fidelity_suite/README.md) | **IAMCell Fidelity Suite**: physical-metrology software for single-sample measurement of DNA methylation maintenance and de novo fidelity, cell by cell, from sequencing and array data including plasma cfDNA | in this repository |
| [`5_Explanatory_Supplement/`](5_Explanatory_Supplement/README.md) | **IAMCell Documents**: the Instrument Handbook, the inputs and reference files, and what IAMCell has taught us | |
| [`6_Tests/`](6_Tests/README.md) | **IAMCell Tests**: the tests of the frozen chain on public data, one folder per test with its sealed plan, data, commands, reports and summary; if you run or repeat one, please tell us in Discussions | |

## IAMCell in numbers

Counted from the instrument's code and outputs at commit e2879ba49 each time the documents are built.

| | Count |
|---|---:|
| Instruments and tools | 204 |
| Pieces of IAM's Law | 50 |
| Reportable results | 406 |
| &nbsp;&nbsp;&nbsp;On the sequencing route | 311 |
| &nbsp;&nbsp;&nbsp;On the array route | 152 |
| &nbsp;&nbsp;&nbsp;Identification | 78 |
| &nbsp;&nbsp;&nbsp;Readings on IAM's Law | 191 |
| &nbsp;&nbsp;&nbsp;Locations | 51 |
| &nbsp;&nbsp;&nbsp;Meter and calibration results | 73 |
| &nbsp;&nbsp;&nbsp;Fragment readings | 13 |
| &nbsp;&nbsp;&nbsp;From options | 23 |
| Planted checks | 128 |
| Options of the one button | 90 |
| Routes into it | 5 |
| Reference files | 216 |
| Settings and run details | 263 |
| Modules | 122 |
| Public functions | 1,077 |
| Lines of code | 24,580 |

## Published data (Zenodo)

| Record | DOI | What it holds |
|---|---|---|
| Atlas_IAMCell v3 | [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829) | the human methylation atlas at one CpG per pixel on IAM's Law: 28,217,448 CpGs, 74 cell types, every layer the instrument reads (inventory in 1_atlases) |
| Sequencing Atlas molecule files | [10.5281/zenodo.24518180](https://doi.org/10.5281/zenodo.24518180) | the molecule files (.pat) of the 205 atlas libraries the sequencing atlas was built from |
| IAM-Atlas v2.1 (array atlas) | [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999) | the fitted array atlas for 450K and EPIC arrays (also in 1_atlases) |
| IAM-Atlas v2.1 posterior draws | [10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688) | the array atlas fit's full outputs, 100 draws per block |
| IAM's Law and Order (the book) | [10.5281/zenodo.23151068](https://doi.org/10.5281/zenodo.23151068) | the book: the law from the cosmic horizon to the cell |
| IAM Sequencing Atlas and noise maps (earlier version) | [10.5281/zenodo.24051846](https://doi.org/10.5281/zenodo.24051846) | superseded by Atlas_IAMCell v3 |
| IAM Sequencing Atlas Globe textures v1.1 | [10.5281/zenodo.24029332](https://doi.org/10.5281/zenodo.24029332) | the Globe's sky textures, 58 cell types |
| IAM-Atlas v2 (array atlas, earlier version) | [10.5281/zenodo.23325865](https://doi.org/10.5281/zenodo.23325865) | superseded by v2.1 |
| Repository archive | [10.5281/zenodo.24008693](https://doi.org/10.5281/zenodo.24008693) | an archived copy of the development repository |

## Stages of identification and measurement, beside Planck and the CMB

<details><summary><b>Show: Stages of identification and measurement, beside Planck and the CMB</b></summary>


Planck could measure temperature differences of a few millionths of a kelvin across the cosmic microwave background because it calibrated on a signal whose size is known from physics (the dipole from the spacecraft's known velocity), built its noise model from its own data splits, found sources by their own signatures, separated the sky into physical components, validated every source independently, and only then measured. IAMCell follows the same order, for the same reason: each stage needs the one before it.

What makes this possible here is that the methylome also has a signal known from physics. IAM's Law fixes what every maintained CpG must read, from the free energy of one ATP at the cell's temperature: 95.55 % held at the reference point, the unmethylated side's stray level, the floor and the ceiling. No control samples set these values.

This is not stochastic information theory. There, a methylation pattern is a static code described by probabilities fitted to samples, and "normal" is whatever the controls show. Here the record is a continuously paid, driven steady state: every mark is lost and restored at a thermodynamic price, so each level is the operating point of a dynamic process, computed from physics. Statistics enters only where it belongs, to measure the noise and the uncertainty around points the physics has already fixed. The table says, row by row, which part of each stage rests on the derived law, which on measurement, and which on statistics.

**The order, and why.**

1. **Stage 0, Build the instrument once.** Every sample is read against the same reference, built once.
2. **Stage 1, Mask.** Calibrating on CpGs whose one-half comes from an allele or a sex chromosome would bias the line.
3. **Stage 2, Calibrate on physics.** The calibration needs clean CpGs (stage 1); every later stage needs calibrated levels.
4. **Stage 3, Noise model.** The noise is measured on calibrated levels; detection and separation need it as their weights.
5. **Stage 4, Detect.** Candidates are found by their own signatures before any fit, so the fit cannot invent them.
6. **Stage 5, Separate the components.** The separation needs the weights (stage 3) and the candidates (stage 4).
7. **Stage 6, Validate.** A cell is kept only when evidence independent of its fitted share supports it.
8. **Stage 7, Measure.** Only confirmed cells are measured, through the same masks, calibration and noise.

| Stage | Item | Planck / CMB counterpart | Purpose | Rests on | In the Handbook |
|---|---|---|---|---|---|
| 0 | Reference level at every CpG, for every cell type | the Planck Sky Model: a physical model of each component | Why here: every reading needs a reference level fixed before any sample is seen. Why invented: Planck built a physical sky model so components could be separated by physics, not fitted from the data being tested. | IAM's derived law: each level from one ATP's free energy at 310 K and the cell's own layout; the layout is measured | [AT03](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03), [AT01](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01) |
| 0 | Noise maps: donor halves and read halves, and the person-to-person variance | half-mission and half-ring noise maps | Why here: errors must reflect real person-to-person and read noise. Why invented: data splits give the noise directly from the data, without trusting a model of the instrument. | measured on the atlas's libraries; their difference is the person term | [AT05](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05), [AT06](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [AT07](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07) |
| 0 | Covariance along the genome | the noise covariance matrix | Why here: neighboring CpGs depart together, so independent-site errors are too small. Why invented: correlated noise inflates false detections unless its covariance is in the error budget. | measured | [AT08](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 0 | Brilliance and birthmarks (each cell's identifying CpGs and their weight) | the source templates and beam | Why here: each cell needs identifying CpGs whose weight is known. Why invented: a source's expected shape (template, beam) is what a matched filter looks for. | measured | [AT09](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09), [AT10](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10) |
| 0 | Masks (sex chromosomes, chrM, allelic sites) | the Galactic and point-source masks | Why here: sites where a one-half level does not mean the law's equal odds would bias calibration. Why invented: the Galactic plane is too bright to calibrate on and is masked first. | genome annotation | [AT16](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16) |
| 0 | Domains, unmethylated regions (UMRs), DNA methylation valleys and unique runs | regions of the sky map | Why here: domains and runs are where cells differ in how they keep their record. Why invented: the sky is read in regions with different physics. | the domain boundary is IAM's derived law (1/e); the runs are measured layout | [AT11](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11), [AT12](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 0 | The Globe's pixels (one address per region, the same for every sample) | HEALPix pixelization | Why here: every sample is mapped onto the same addresses, so places can be compared. Why invented: HEALPix gives equal-area pixels so every part of the sky is treated alike. | geometry | [T02](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02) |
| 0 | Simulation set and known-answer runs: planted samples drawn from the atlas and the law, read end to end to measure the pipeline's bias and coverage | the FFP10 end-to-end simulations (they validate the pipeline and calibrate its errors; they are not run on each map) | Why here: the pipeline's bias and coverage are measured on samples with known answers. Why invented: FFP10 validated Planck's pipeline end to end before the real data were trusted. | IAM's derived law plus measured layout | [AT21](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21) |
| 1 | Masks applied to the identifying CpGs, before calibration | the Galactic plane masked before calibration on the dipole | Why here: masks must act before the calibration that would be biased by them. Why invented: Planck masked the Galactic plane before calibrating on the dipole. | genome annotation | [AT16](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Platform calibration line (the null channel): level read = a + b x the law's level, on CpGs every cell holds alike | gain from the orbital dipole, whose size is known from physics | Why here: the laboratory's offset and gain, and the plasma background, are read on a signal the law fixes, before any cell is named. Why invented: the orbital dipole, known from the spacecraft's velocity, gives a calibration independent of the sky. | IAM's derived law gives the expected levels on those CpGs; a and b are measured in the sample itself | [B07](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT24](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 2 | Calibration certificate: offset, gain, unmethylated admixture and the held-call loss ratio, each with its error | the calibration uncertainty budget | Why here: every later error carries the calibration's uncertainty. Why invented: a calibration is only usable with its uncertainty budget. | measured | [B07](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07), [AT04](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04) |
| 3 | The sample's own noise from its two read halves, with a null test | half-ring difference maps and null tests | Why here: the sample's own noise weights every marker, and the null test checks the noise model. Why invented: half-ring differences measure noise directly and expose anything that is not noise. | statistics (counting) | [AT06](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06), [B31](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31) |
| 3 | Person-to-person spread in each CpG's weight | the noise model's sky-signal term | Why here: markers that vary between people must weigh less. Why invented: the sky signal itself is a noise term for a component it is not. | measured | [AT05](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05) |
| 3 | Covariance along the genome in every interval (block bootstrap) | noise covariance in the error budget | Why here: intervals must carry the correlation along the genome. Why invented: correlated noise must be in every error bar. | statistics | [AT08](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08) |
| 4 | Each cell detected by its own stacked evidence, independent of its share | matched filtering (Mexican-hat wavelet) for compact sources | Why here: a cell must be seen by its own evidence, not only by its share. Why invented: matched filtering finds compact sources by their expected shape. | statistics, on levels the law fixes | [B19](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27), [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 4 | Look-elsewhere control over all 74 cell types | false-detection control in the source catalogs | Why here: testing 74 cell types invites false detections by chance. Why invented: false-detection control keeps a catalog's reliability known. | statistics | [B02](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02), [T20](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20) |
| 4 | Reliability by injection: the fitted mixture redrawn at the sample's own read depth | Monte Carlo quality assessment by injecting sources | Why here: how often a cell at this share and depth would be found. Why invented: injecting sources into the real maps measures completeness and reliability. | statistics, on the law's model of this sample | [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | The Deconvolver on the law's levels, with an unknown-cell column | Commander: components with physical spectra | Why here: shares are separated on the law's levels with an unknown-cell column for unmodeled writing. Why invented: Commander separates components with physical models. | IAM's derived law levels; the fit is statistics | [B13](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13), [B01](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01), [B10](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10), [B21](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21) |
| 5 | A second method beside it (unconstrained inverse-variance solution) | NILC beside Commander | Why here: a second method with different assumptions shows the answer does not hinge on one method. Why invented: NILC needs no model of the other components. | statistics | [B32](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32) |
| 5 | Confidence map: CpGs the named cells cannot explain | Commander's chi-square confidence mask | Why here: markers the named cells cannot explain are where an unnamed writer shows. Why invented: the chi-square mask removes pixels where the model breaks down. | statistics | [B33](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33), [B06](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06) |
| 5 | The Globe's departure map in the fitted shares | the residual map | Why here: regions departing from the law in the fitted shares. Why invented: the residual map shows what the model leaves. | IAM's derived law (the expected point per region) | [G05](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05), [G01](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01) |
| 6 | Faint shares read with the bounded posterior: detected, or an upper limit | CosmoMC's bounded intervals (the banana) | Why here: faint shares near zero need a detection or an honest upper limit. Why invented: bounded posteriors respect a physical wall. | statistics | [B03](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03) |
| 6 | Cells the data cannot separate, reported together | degenerate components and Fisher directions | Why here: lineage relatives may be inseparable on the markers. Why invented: Fisher analysis reports what the data can separate. | statistics | [B04](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04) |
| 6 | Witness: birthmarks stacked with brilliance weights | stacking | Why here: an independent witness from CpGs the call did not use. Why invented: stacking detects sources too faint to see singly. | statistics with measured weights | [B19](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19), [AT27](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27) |
| 6 | Witness: the cell's matched filter (constrained ILC) | constrained ILC | Why here: a same-marker check with a different method. Why invented: constrained ILC recovers one component and nulls others. | statistics | [B05](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05) |
| 6 | Witness: the cell's own unique runs and valleys | the source's own pixels | Why here: a present cell must show at its own unique runs and valleys. Why invented: a source must appear in its own pixels. | IAM's derived law levels | [B28](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28), [AT12](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12) |
| 6 | Witness: molecules read by origin | none | Why here: molecules carry which marks sit together, which levels lose. Why invented: no counterpart; this is information a map does not carry. | IAM's derived law levels per molecule | [B12](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12) |
| 6 | Witness: the law's numbers name the cell type (law fingerprint) | none | Why here: the cell's rates on the law name its type by how it runs, not where. Why invented: no counterpart. | IAM's derived law | [AT26](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26), [B20](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20) |
| 6 | Witness: each molecule assigned over the present cells, and fragments on aligned read inputs | a second frequency band | Why here: fragments are a separate physical channel. Why invented: a second frequency band sees a source through different physics. | measured fragment physics | [B12](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12), [AT28](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28) |
| 6 | Witness: sibling markers that separate it from a cell of its own lineage | none | Why here: lineage relatives are separated at the markers that tell them apart. Why invented: no counterpart. | statistics, on the atlas's measured levels | [B14](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14) |
| 6 | Witness: the call on two disjoint halves of the identifying CpGs (evidence family 2) | half-mission and half-ring maps; jackknife null tests | Why here: a cell's presence must be carried by both halves of its markers, not by chance in a few. Why invented: data split in time give independent noise, so a real signal shows in both halves. | statistics, on the law's levels | [B35](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35) |
| 6 | Witness: the Information Sphere's angle with and without the cell, outside the call's markers (family 3) | the change in chi-square when a component is removed from the sky model | Why here: a genome-wide test on a different metric, from data the call never read. Why invented: a component is kept only when the data demand it, not because an extra parameter improves the fit. | IAM's derived law (expected state) with statistics (jackknife) | [B36](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36) |
| 6 | Witness: the restore balance on the cell's own molecules (family 3) | a source confirmed by its physical signature (the thermal SZ spectral shape) | Why here: reads how the record is kept, not where its marks sit. Why invented: a signature only the source's physics produces tells it from noise. | IAM's derived law | [B37](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37) |
| 6 | The evidence-family rule: family 1 must hold, and family 2 or 3 must back the cell | catalog validation and reliability classes | Why here: same-marker tools agree even on false cells; only independent evidence confirms. Why invented: a catalog is useful only when each entry's reliability is known. | statistics (decision rule) | [B38](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38) |
| 6 | Every tool's finding for each candidate cell, side by side, grouped by family | the comparison of Commander, NILC, SEVEM and SMICA | Why here: shows the researcher which tools agree and whether the agreement is independent. Why invented: agreement across methods with different assumptions is the test of robustness. | statistics (comparison) | [B39](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39) |
| 6 | Arrays: the same order and family rule with the witnesses an array can give (masks, call, marker halves, birthmarks at probes, the Sphere on probes) | the same pipeline run on a different instrument (LFI beside HFI) | Why here: array results must rest on confirmed cells like sequencing results. Why invented: running one validated pipeline on each instrument makes their results comparable and states each instrument's limits. | statistics, on the atlas's measured levels | [B41](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41) |
| 6 | Witness: the nucleosome footprint at the cell's own unmethylated runs (family 3; BAM inputs) | calibration on the brightest source and confirmation at an independent band | Why here: confirms or refutes each called cell from nuclease protection, with no methylation involved. Why invented: a detection confirmed in a band with different physics cannot share the first band's noise or systematics. | statistics, on measured runs | [B42](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42) |
| 7 | Each confirmed cell scored on IAM's Law, through the same masks, calibration and noise | photometry through one common mask and noise model | Why here: each confirmed cell is scored through the same masks, calibration and noise. Why invented: photometry through one common mask and noise model keeps fluxes comparable. | IAM's derived law sets the reference point, floor and ceiling; statistics sets only the error bars | [B16](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16), [B17](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17), [F03](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f03) |
| 7 | The whole sample as a summary line | the full-sky power spectrum | Why here: one line for the whole sample, never the answer. Why invented: the power spectrum summarizes the whole sky. | IAM's derived law | [F07](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f07) |
| 7 | Every flagged place side by side, named with its genes | multi-frequency cross-identification of sources by position | Why here: most readings are also locators; places flagged by several readings, named with their genes, are leads to where an unnamed writer is. Why invented: independent detections at one position, matched to a known catalog, identify what is there. | IAM's derived law (each flag) with statistics | [B40](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40) |
| 7 | Fragment places: footprint blocks and size bins in the table of flagged places | independent observables mapped and cross-matched by position | Why here: the fragment channel gets the same gene-named places as the other readings. Why invented: places flagged by independent physics are the strongest leads. | statistics, on measured runs | [B43](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43) |

"IAM's derived law" means the value comes from physics (one ATP's free energy at the cell's temperature), not from samples. "Measured" means read once on the atlas's purified cells. "Statistics" means noise, uncertainty and decision rules around those values.



</details>

## Why one sample needs no control group
A reader who knows the field will ask where the controls went. Four things replace them, and none is a group of people to compare against:
- **IAM's Law gives the expected value.** At a CpG a cell keeps methylated, the law's maintenance error at that site's domain looseness and the cell's own loose share; at a CpG it keeps unmethylated, the law's stray-writing level. Both are computed from one ATP and body temperature, and they are the same for everyone.
- **The atlas gives the layout.** Measured once on purified cells (Loyfer et al. 2023, 74 cell types at all 28.2 million CpGs), it says which CpGs each cell type keeps methylated, unmethylated or loose, and how loose each domain is. The reference level at every kept site then comes from the law, not from the atlas donors' average; only loose sites carry a measured level. A sequenced sample is never scored against the people in the atlas. On arrays the methylation entropy reading is still read against the array atlas's measured level for each cell type (IAM-Atlas v2.1, posterior mean with its 95 % interval); the law's levels reach arrays through each platform's own response.
- **The sample calibrates itself.** Its own always-methylated and always-unmethylated sites give its offset and gain before any cell is named, and its two halves of reads give its own noise.
- **Two things are measured once, by their role.** Each laboratory's term is one number for that laboratory's chemistry, library preparation and counting; the atlas laboratory's is 1 (95 % 0.975 to 1.013). The person-to-person width (0.040 in ln on the maintenance side, 0.080 on the unmethylated side) sets how far a person normally sits from 1. It is a spread around the law's point, never the point itself; the part one person carries across all their cells is one sixth of it, derived from the two strands of a CpG.

So one sample from one person, read once, gets a distance from 1 and from the ceiling with its uncertainty.

## Where the 1 comes from: the law sets the level, the atlas gives the layout

Every reading on IAMCell's gauge is a ratio: what the sample shows, divided by what IAM's Law says that same cell must show. A reading of 1 is the law's point. Left of 1 is more fidelity on the cell's surface, down to the floor; right of 1 is less fidelity, toward rising entropy, up to the ceiling where every identity site is at equal odds. This section explains exactly where the denominator, the 1, comes from, because it is the single most important difference between IAMCell and the way the field reads methylation today.

### On sequencing, the 1 always comes from IAM's Law

For every sequenced sample (whole-genome bisulfite or enzymatic conversion, plasma cell-free DNA, buffy coat, tissue, purified cells, single molecules), every reading that places a sample on the gauge takes its reference value from the law, computed from one ATP at body temperature ($M$ = 20.94) and the cell's own layout. None of them takes its reference value from the average of any group of people.

| Reading | What it divides by |
|---|---|
| Maintenance reading (the whole sample, and each cell the Deconvolver finds) | the law's maintenance error at each CpG's domain looseness and the cell's own loose share, $\varepsilon(x, L)$, times the laboratory's term |
| De novo reading (the unmethylated side) | the law's stray-writing level $D(L)$ at the sample's own layout |
| Methylation entropy reading (the whole sample, and each cell the Deconvolver finds) | the atlas's law layer: the law's level at every CpG for every cell type, mixed in the sample's own cell shares |
| The Information Sphere, the Globe, the Locator | the law's expected state at every unit of the genome |
| Per-cell maintenance and de novo readings by component separation | the law's levels at each found cell's own layout, fitted jointly with the shares |

### What the atlas is used for on sequencing

The atlas (Atlas_IAMCell v3, built from the purified-cell sequencing of Loyfer et al. 2023: 74 cell types at every one of the genome's 28,217,448 CpGs) still enters every sequenced reading, but never as the 1. It enters in five places:

1. **Identity: the layout.** Which CpGs each cell type keeps methylated, which it keeps unmethylated, which it leaves loose, and how loose each domain is ($x$, the share of loose CpGs among classed CpGs within ±125 kb). The law needs this layout to compute its level: the same law gives a different expected error at a CpG in a tight domain than in a loose one, so the law cannot be applied until the layout is known. This is the atlas's main job.
2. **Identification.** The Deconvolver names the cells in a sample, and their shares, by comparing the sample's molecules with each cell type's layout. Identification is by address (which sites), never by performance (how well they are kept), so a cancer cell that writes more is still recognized as the cell it came from.
3. **The band around 1.** The atlas's noise maps and the person-to-person widths say how far a sample normally sits from 1 by chance and by who the person is. They set the width of the band, never the center.
4. **Loose sites.** At CpGs a cell type leaves loose (neither kept methylated nor kept clear), the law's level is ½, equal odds: such a site is restored without a sustained push (long form 1d). In the purified-cell atlas the CpGs classed as loose average 0.553 instead (74 cell types; k = 2 interval 0.549 to 0.557), the same at every domain looseness, so the expected value there is the atlas's measured level. This is the one place a measured level enters an expected value, and it is confined to loose sites; the readings on the gauge are read at held and unmethylated sites.
5. **Two comparison readings.** The methylation-pattern distance from the depth-matched reference, and the angle to the reference atlas, are comparisons by design: they say how far a sample's pattern is from the atlas's purified cells. They are reported beside the gauge, never on it.

### Arrays are the exception

On Illumina arrays (450K, EPIC v1, EPIC v2) a probe reports a fluorescence ratio for one CpG, not molecules. The law's levels are stated per molecule and per call, and an array's response to a given level depends on its chemistry, probe design and dye. So on arrays:

- the methylation entropy reading of each found cell is read against the measured level of that cell type in IAM-Atlas v2.1 (a Bayesian fit of 702 purified-cell arrays, with each probe's posterior mean and 95 % interval), not against the law;
- the law reaches arrays through the array-transfer readings, which carry the law's levels through each platform's own response;
- every array's own calibration line (offset and gain, fitted on its fixed probes) is removed before any cell is named;
- what an array cannot see (the CpGs it has no probe for, and so most of each cell's domains) is stated in the report.

The array path is therefore a measured comparison anchored to the purified-cell reference with its full uncertainty, while the sequencing path is a measurement against the law. The report says which one it is.

### Two numbers measured once, by role

- **Each laboratory's term.** One number per laboratory that carries its chemistry, library preparation and counting; it scales the law's expectation and never touches the cell. The atlas laboratory's term on held calls is 1 (measured 0.992, 95 % 0.975 to 1.013, from one library of each of 73 cell types). See [Laboratories: one number, not a batch correction](#labterm_vs_batch).
- **The person-to-person widths.** 0.040 in ln on the maintenance side and 0.080 on the unmethylated side, measured across the atlas's donors. The part a person carries in every one of their cells is one sixth of it, derived from the two strands of a CpG (a pair has three states, no tag, one, two, and a quantity spread evenly over three states has variance 1/6).

## The two atlases, and what each is for

IAMCell carries two atlases. They answer different questions and are used on different inputs.

### Atlas_IAMCell v3: the sequencing ruler

- **What it is.** Every one of 28,217,448 CpGs of the human genome (hg19 numbering), for 74 cell types (58 in the base atlas and 16 added for identification), from the deep whole-genome bisulfite sequencing of purified cells by Loyfer et al. 2023 (Nature 613:355; GSE186458). Public, with every file's checksum: [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829).
- **What it holds.** For every CpG and cell type: the counts read ($m$ and $n$); the state on the law (kept methylated, kept unmethylated, or loose), chosen by likelihood where the field cuts at 0.2 and 0.8; the domain looseness $x$, the share of loose CpGs among classed CpGs within ±125 kb, with partially methylated domains bounded at the law's $l^* = 1/e$ rather than by a fitted segmentation; the law's level at that site and cell (the law layer); the noise maps that separate the person from the counting; masks for sex chromosomes and allele-linked CpGs, so an allelic ½ is never read as equal odds; and the markers that separate each cell from its nearest relatives. The full inventory of layers is in the [atlases README](1_atlases/README.md).
- **What is measured and what is derived.** The layout (class, looseness, which cells hold which sites) and the noise maps are measured, once, on purified cells. The level at every held and unmethylated site, the law layer, is derived from $M$ and that layout. A sequenced sample's gauge readings are read against the law layer, never against the donors' measured levels.
- **How a researcher gets it.** One command downloads it from Zenodo, checks every file and resumes if interrupted (about 26 GB unpacked); the one button refuses a partial copy.

### IAM-Atlas v2.1: the array reference

- **What it is.** 79 purified human cell types at 813,951 Illumina array CpG sites (450K, EPIC v1 and EPIC v2), from one Bayesian hierarchical fit of 702 samples drawn from 21 public sources. For every cell type at every site: the posterior mean level, its 95 % interval and the person-to-person spread, each with its convergence diagnostics (R-hat and effective sample size). Each source study carries its own offset, so laboratory and batch differences are modeled rather than averaged in, and nothing is imputed. The fit ran as 700 blocks by Markov chain Monte Carlo, and 100 posterior draws of every block are published as their own record ([10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688)). Public: [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999).
- **What it is for.** Identification on arrays (which cells are in a blood array, with posterior intervals on each share), and the measured reference against which each found cell's methylation entropy reading is read on arrays.
- **Why arrays keep their own atlas.** An array's signal is a fluorescence ratio whose response to a given methylation level depends on the platform; reading arrays on the sequencing atlas would need a transfer that adds its own uncertainty. The array atlas is fitted on arrays, so the comparison is like for like, with its uncertainty carried into every reading.

### What neither atlas does

Neither atlas is ever used as a control group for a sample. Neither is refitted when a sample is added. Neither decides the route a sample takes: the sample's own evidence does (the cells the Deconvolver finds, its mixture check and the form of the input), and the specimen label is only recorded and compared with what was found.

<a id="labterm_vs_batch"></a>

## Laboratories: one number, not a batch correction

Two laboratories that read the same purified cell types do not get the same numbers. The field and IAMCell handle this in fundamentally different ways.

### What the field does

The standard approach is batch correction. In ComBat's model each CpG has its own effect, and each batch has an additive and a multiplicative effect at every CpG; on an EPIC array that is two parameters per site per batch, hundreds of thousands of numbers, re-estimated for every study from that study's own mix of samples. The samples are pulled toward one another, toward the cross-batch average, not toward a fixed reference. That has costs the field itself has documented:

- **Batch effects are large.** In one EPIC study, laboratory factors and sample characteristics explained 30.4 % of the variability of raw β values; that fell to 17.9 % with the residuals method, 17.1 % with ComBat and 6.5 % with SVA (Perrier et al. 2018, Clinical Epigenetics 10:38).
- **The correction can create findings.** Simulations showed that ComBat applied to methylation data can introduce false positives under certain sample distributions; in one reported study, about 25,000 differentially methylated CpGs before correction became about 100,000 after it (Zindler et al. 2020, BMC Bioinformatics 21:271, citing Buhule et al.).
- **Every new batch reopens the correction**, because the parameters were estimated from the samples that were present.

### What IAMCell does

The law's reference point is set by $M$, body temperature and the price of one ATP, which are the same in every person. So when two laboratories disagree on the same cell type, the disagreement belongs to the instruments, not to the cells, and it is carried by one number per laboratory: its term.

| | Field (batch correction) | IAMCell |
|---|---|---|
| Parameters per laboratory | two per CpG per batch | one number |
| Estimated from | the study's own samples, every time | the laboratory's own reference libraries, once |
| Corrects toward | the average of the samples present | the law's fixed scale |
| Can absorb biology | yes, if the design is unbalanced | hardly: one number shared by every cell type and every site cannot fit a cell-specific change |
| Adding a sample or study | refit | nothing changes |
| The atlas laboratory | corrected like any batch | 1, nothing to correct |

The evidence that the term is the instrument's and not the cells': the donors' condition does not move it, age does not move it, four cell types from one donor sit off by one common amount, and at matched cell types the maintenance error itself agrees between laboratories. The atlas laboratory's term on held calls is 1 (measured, 95 % 0.975 to 1.013).

A single number per laboratory is almost too stiff to hide anything. If a laboratory's readings needed different corrections for different cell types or sites, one term could not make them agree, and that disagreement would itself be the warning. Per-site parameters can always fit, which is exactly why they can manufacture or erase signal.

### Measuring a new laboratory's term

A laboratory's term is read once, on its own reference libraries (purified cells, or plasmas from donors without cancer), as the median maintenance reading on held calls against the law's exact expectation. It is then stored and applied to every sample from that laboratory. The same procedure is used for every public dataset IAMCell reads.

## Numbers worth knowing

Every number in this section is computed from the law module or from the cited source; none is typed by hand.

### What M sets

- **M.** The energy of one ATP at body temperature is $M$ = 20.94 times the thermal energy ($\Delta G_{\rm ATP}$ / $N_A k_B T$ at 310 K). Over the physiological range of ATP's free energy, 53.5 to 61.7 kJ/mol, $M$ runs from 20.75 to 23.93.
- **The floor.** The best fidelity any single ATP could buy is $1/(1+e^M)$ = 8.0e-10: about one error in 1.2 billion. No cell runs there; it is the physical limit, and no reading falls below it.
- **The price of a restore.** Putting back one lost methyl mark costs one S-adenosylmethionine, which costs two ATP: 41.9 $k_BT$.
- **The hold.** A push of that size restores a lost mark 21.45 times for every time it fails, so a maintained methylated CpG is methylated 95.55 % of the time, with a maintenance error of 0.04454. This is a prediction of the level from physics; nothing was fitted to methylation data.
- **The energy holding each mark.** $\ln$ 21.45 = 3.066 $k_BT$ = 7.91 kJ/mol, or 4.42 Landauer units ($k_BT \ln 2$ each).
- **Where one ATP goes.** The hold keeps 14.6 % of each ATP (measured: 14.7 %). The other 85.4 % leaves as heat: the running cost of keeping the record. A paid pump can keep at most one third of what it pays.

### The unmethylated side

- **Stray writing.** At CpGs a cell keeps clear, the writer's one selection step makes a stray mark about once in 59 calls at the turning point ($D$ = 58.3). That is why CpG islands stay clear, and how often they do not.
- **The turning point of a domain** is exactly $1/e$ = 0.3679 in domain looseness: the field draws partially methylated domains by segmentation; here their boundary is a constant of the law.

### The two strands

- **Half-marked pairs.** If each strand of a CpG is restored on its own, the share of maintained pairs carrying a mark on only one strand is $2\varepsilon(1-\varepsilon)$ = 0.0851. On single cells read on both strands, the strands of maintained pairs behave independently, as predicted.
- **The person's sixth.** A CpG pair has three states (no tag, one, two); a quantity spread evenly over three states has variance 1/6, and that is the share of person-to-person variation each person carries in every one of their cells.

### The scale of the work

- **Every methylation in the body.** Whole-body transmethylation in young adults runs at about 16.7 to 23.4 mmol of S-adenosylmethionine per day for a 70 kg person (stable-isotope infusion studies, reviewed by Mudd et al. 2007, American Journal of Clinical Nutrition 85:19). That is about 1.2 to 1.6 × 10¹⁷ methyl transfers per second, or about 3,100 to 4,400 per second for each of the body's roughly 3.7 × 10¹³ cells. Most of it goes to making creatine and phosphatidylcholine; DNA methylation is a small part of the total, so these numbers are the ceiling of the methyl economy the genome's record draws on, not the DNA's share of it.
- **The surface.** Each human cell keeps about 28 million CpGs, most of them methylated, every one paid for continuously at 41.9 $k_BT$ per restore.

### The same law at other scales

IAM's Law prices every irreversible record at $k_BT \ln 2$ per bit, written on the nearest surface at that surface's own temperature. A cell at 310 K is about 10³² times warmer than the cosmic horizon (about 2.7 × 10⁻³⁰ K at the measured expansion rate), which is why a cell can afford to write and the horizon books it at almost no cost per bit. The same rule spans black holes, processors, qubits and the cell; the methylome is the case where the record can be read molecule by molecule.

## How to cite, and the license

If you use IAMCell, its atlases or its readings, please cite IAMCell (this repository; the citation file [CITATION.cff](CITATION.cff) is read by GitHub's "Cite this repository" button) and the records you used:

| Record | DOI |
|---|---|
| Atlas_IAMCell v3 (the sequencing atlas) | [10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829) |
| IAM-Atlas v2.1 (the array atlas) | [10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999) |
| IAM-Atlas v2.1 posterior draws | [10.5281/zenodo.23422688](https://doi.org/10.5281/zenodo.23422688) |
| IAM's Law and Order (the book: IAM's Law from the horizon to the cell) | [10.5281/zenodo.23151068](https://doi.org/10.5281/zenodo.23151068) |

The sequencing atlas is built on the purified-cell methylomes of Loyfer et al. 2023 (Nature 613:355, [10.1038/s41586-022-05580-6](https://doi.org/10.1038/s41586-022-05580-6)); please cite that work as well when you use it.

IAMCell is released under the [MIT License](LICENSE): free to use, copy, change and share, with the copyright notice kept.

## IAM's Law, in full

- [The law module, printed in full](2_reference_scale/IAMCell_Law_Module.md): every input, the nine equations of state, every derived constant and every law function the instruments call, each computed from the instrument's own law module.
- [The full long-form derivation of IAM's Law](2_reference_scale/IAM_LAW_DERIVATION_LONG_FORM.md): every step from the cosmic horizon to the cell.
- [Run the equations yourself](2_reference_scale/README.md): one script, or one button on GitHub.

## How each kind of sample is read

The path is chosen by what the sample's own data show (the Deconvolver's found cells, its mixture check, the input form), never by the specimen label; the label is recorded and compared with what was found.

Each path below links to its full page in [How each kind of sample is read](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md), where every instrument is listed in the order it runs and linked to its row in the [Instrument Handbook](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md).


<details><summary><b>Plasma cell-free DNA (sequencing)</b></summary>


**Taken when** the Deconvolver finds a cell-free composition: blood cells together with organ cells, and the plasma background where the fit supports it; fragment lengths are used when the reads carry them.

**What it gives:** which cells are present and their shares, each with its interval and its confirmation evidence; each found cell's methylation entropy and Clustering reading; where along the genome the writing departs, named by gene; the fragment readings; the readings withheld for depth, each with its reason.

**The path:**

1. **Intake.** The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.
2. **Mask.** Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.
3. **Calibrate.** The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.
4. **Noise.** The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.
5. **Detect.** Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.
6. **Separate.** The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.
7. **Plasma pieces.** For plasma, the background and the unknown column are kept only where the fit needs them. When the reads carry fragment lengths, the fragments give a second, independent view of which cells are present.
8. **Validate.** A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.
9. **Measure.** Each confirmed cell is scored with the readings that hold inside a mixture: its methylation entropy at its own identity CpGs against the law-calibrated atlas (Methylation entropy reading), with its clustering (Clustering reading), each with its uncertainty. Reading each found cell's maintenance and de novo writing on IAM's Law inside a mixture is an open problem: the frozen chain does not print it, and the report names it as open.
10. **Location.** The Globe across all 28.2 million CpGs and the Locator name where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers, with the full list of named places written beside the report. Readings that pool every cell into one number (the whole sample on the law, its derived readings and the whole-sample entropy) are not printed for a mixture: they belong to one cell type, and the report says why each is withheld.
11. **Depth.** Every reading is held against the read depth it needs, measured once from depth-thinned runs: a reading whose sample depth falls below its floor is withheld and the report says so, and a found cell with too few molecules at its own markers is reported as not assessable.
12. **Open problems.** Open problem, not in the frozen chain: reading each found cell's maintenance and de novo writing on IAM's Law inside a mixture or plasma. The instruments exist and run, but they have not yet passed their bars on real mixtures, so the frozen chain prints no value for them and the report names them as open.
13. **Report.** Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

[Every instrument on this path, in order](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md#path-plasma) · checked on a real run: plasma pd01 (PRJNA952575, deep plasma from a person without cancer)


</details>


<details><summary><b>Whole blood, buffy coat and tissue (sequencing)</b></summary>


**Taken when** the Deconvolver finds several cell types in a cellular sample.

**What it gives:** the cell composition with intervals and confirmation evidence; each found cell's methylation entropy and Clustering reading; the Globe and the Locator; the readings withheld for depth, each with its reason.

**The path:**

1. **Intake.** The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.
2. **Mask.** Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.
3. **Calibrate.** The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.
4. **Noise.** The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.
5. **Detect.** Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.
6. **Separate.** The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.
7. **Validate.** A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.
8. **Measure.** Each confirmed cell is scored with the readings that hold inside a mixture: its methylation entropy at its own identity CpGs against the law-calibrated atlas (Methylation entropy reading), with its clustering (Clustering reading), each with its uncertainty. Reading each found cell's maintenance and de novo writing on IAM's Law inside a mixture is an open problem: the frozen chain does not print it, and the report names it as open.
9. **Location.** The Globe across all 28.2 million CpGs and the Locator name where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers, with the full list of named places written beside the report. Readings that pool every cell into one number (the whole sample on the law, its derived readings and the whole-sample entropy) are not printed for a mixture: they belong to one cell type, and the report says why each is withheld.
10. **Depth.** Every reading is held against the read depth it needs, measured once from depth-thinned runs: a reading whose sample depth falls below its floor is withheld and the report says so, and a found cell with too few molecules at its own markers is reported as not assessable.
11. **Open problems.** Open problem, not in the frozen chain: reading each found cell's maintenance and de novo writing on IAM's Law inside a mixture or plasma. The instruments exist and run, but they have not yet passed their bars on real mixtures, so the frozen chain prints no value for them and the report names them as open.
12. **Report.** Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

[Every instrument on this path, in order](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md#path-mixture) · checked on a real run: the full-mix known answer E4 (synthetic, drawn on the law)


</details>


<details><summary><b>Purified or sorted cells (sequencing)</b></summary>


**Taken when** the Deconvolver's mixture check finds one cell type dominant.

**What it gives:** that cell's maintenance and de novo readings on IAM's Law, its distance from 1 and to the ceiling with uncertainties, from the one sample with no control samples; the methylation entropy reading; the Globe and the Locator.

**The path:**

1. **Intake.** The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.
2. **Mask.** Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.
3. **Calibrate.** The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.
4. **Noise.** The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.
5. **Detect.** Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.
6. **Separate.** The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.
7. **One cell.** When the mixture check finds one cell type dominant, the sample is read as that cell, the Deconvolver confirming it. Its own held molecules are read against the law at its own loose share: the sample is its own reference, with no control samples.
8. **Validate.** A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.
9. **Measure.** Each confirmed cell is scored on IAM's Law at its own layout, through the same masks, calibration and noise as the call. For a purified sample the whole set of readings is that cell's own: the maintenance and de novo readings and every reading derived from them, the Information Sphere's readings, each with its uncertainty and its place on the gauge between the floor, 1 and the ceiling.
10. **Whole-sample and location.** The whole sample's readings follow as a summary line. The Globe maps all 28.2 million CpGs, and the Locator names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.
11. **Depth.** Every reading is held against the read depth it needs, measured once from depth-thinned runs: a reading whose sample depth falls below its floor is withheld and the report says so, and a found cell with too few molecules at its own markers is reported as not assessable.
12. **Report.** Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

[Every instrument on this path, in order](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md#path-one-cell)


</details>


<details><summary><b>Single molecules (sequencing)</b></summary>


**Taken when** the input carries whole molecules (molecule files or aligned reads) on any sequencing path.

**What it gives:** the readings that need whole molecules: the restore balance on each molecule, the held-error count by the counter's molecule rule, the two strands of a CpG pair, the runs that mark one cell.

**The path:**

1. **Intake.** The file is read into each CpG's calls and each molecule's pattern, and the run's own meters are taken: conversion, depth, duplicates and the agreement of its two halves of reads. The specimen label is recorded but never used to choose anything.
2. **Mask.** Sites that would mislead every later step are set aside first: the sex chromosomes, the mitochondrial genome, sites that differ between a person's two copies, and the ENCODE blacklist of problem regions.
3. **Calibrate.** The sample calibrates itself. Sites that every cell keeps methylated and sites that every cell keeps unmethylated give the laboratory's offset and gain, and the laboratory's term on maintained methylated sites is applied, so the sample is on the law's scale before any cell is named.
4. **Noise.** The sample's own noise is measured by comparing its two halves of reads and combined with the atlas's maps of how much each site varies between people, so every site and marker carries an honest weight.
5. **Detect.** Each cell type is looked for at its own marker sites: a filter matched to that cell's markers, and its markers stacked together with the atlas's brightness weights. Each candidate's reliability is checked by planting a known amount and recovering it.
6. **Separate.** The Deconvolver fits all the atlas cell types at once against the law's levels, together with a column for cells not in the atlas and, for plasma, the plasma background. A second, independent method repeats the call, and sites where no model fits are masked.
7. **Validate.** A found cell is confirmed only when it is detected, carries a share, and independent evidence agrees: its markers split into two halves, its own unmethylated runs, the restore balance on its molecules, and the fit with and without it. Each share gets an interval that cannot go below zero, cell types the data cannot tell apart are reported as one group, and a cell that is not needed is dropped and the fit redone.
8. **Measure.** Each confirmed cell is scored as on its own path: a sample of one cell type gets that cell's maintenance and de novo readings on IAM's Law, each with its uncertainty and its place on the gauge between the floor, 1 and the ceiling; in a mixture or plasma each found cell gets its methylation entropy and Clustering reading, and its maintenance and de novo readings on the law remain an open problem.
9. **Single molecules.** The readings that need whole molecules: where each molecule came from, whether losses on a molecule come singly or in blocks, CpG pairs marked on one strand only, and molecules that lose their marks together.
10. **Whole-sample and location.** For a sample of one cell type the whole sample's readings follow as a summary line; for a mixture the readings that pool every cell are withheld, as on the mixture path. The Globe maps all 28.2 million CpGs, and the Locator names where along the genome the writing departs: domains, islands, clusters and genes, including the regions no array probe covers.
11. **Depth.** Every reading is held against the read depth it needs, measured once from depth-thinned runs: a reading whose sample depth falls below its floor is withheld and the report says so, and a found cell with too few molecules at its own markers is reported as not assessable.
12. **Report.** Every result goes to the sample's record and its report, and the specimen label is compared with what the data found.

[Every instrument on this path, in order](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md#path-molecules)


</details>

### Arrays (450K, EPIC v1, EPIC v2)

**Taken when** the input is an IDAT pair or a table of array values.

**What it gives:** the cell composition against the array atlas v2.1 with posterior intervals; each found cell's methylation entropy reading; the array's own calibration; what the array cannot see, stated.

**The path:**

1. **Intake (arrays).** The array's raw files are calibrated (background and dye correction), and its probe quality and noise are read. The specimen label is recorded but never used to choose anything.
2. **Calibrate (arrays).** The array calibrates itself on its own always-methylated and always-unmethylated probes before any cell is named.
3. **Separate (arrays).** Identification in the same order as for sequencing, against the array atlas v2.1: the call, its posterior intervals and each found cell's confirmation.
4. **Measure (arrays).** Each confirmed cell's methylation entropy reading against the array atlas, with its uncertainty. What the array cannot see is stated, not read as no change.

[Every instrument on this path, in order](5_Explanatory_Supplement/HOW_EACH_SAMPLE_IS_READ.md#path-arrays) · checked on a real run: a 450K blood array (GSM2794387)

### Running it

Every option of the one button, every reference file the chain reads and every instrument are described in the [Instrument Handbook](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md).


## Candidate readings and methods

IAMCell keeps adding readings on IAM's Law. Each candidate below is a per-found-cell reading or a method for one. A candidate joins the Instrument Handbook when it passes its planted checks and its test on real samples.

### Readings, each for every found cell

1. **Per-cell loose share.** Each found cell's level at its loose sites, fitted as a third parameter beside its maintenance and de novo readings: how much of the cell's region runs near equal odds, IAM's direction toward the full surface, read cell by cell Parked: not separable per cell in a mixture with short reads.. *Rests on:* the upper fixed point (every identity site at equal odds) and the cell's own layout L in EPS_DOMAIN and STRAY_DOMAIN.
2. **Per-cell copy noise.** The spread of losses between whole molecules, attributed to each found cell: molecules copied and still awaiting their restore, read on the law's restore cycle (21.45 restores per loss) as a candidate reading of how often that cell divides Parked: not separable from library spread or neighbors in a mixture.. *Rests on:* the restore-to-loss odds G_OVER_F from M, and the counter's molecule rule.
3. **Per-cell restore balance.** The restore balance (1 + lost/held)/3 measured on each found cell's own molecules and read against the law's Q_cell = 0.3489. *Rests on:* Q_CELL and BALANCE_OF_EPS from M.
4. **Per-cell fragment readings.** Fragment length and nucleosome footprint used as further channels of the same fit, as Planck uses several frequency maps, so each cell is separated on two physical properties at once. *Rests on:* the joint fit of shares and readings on the law's levels. *Credit:* fragmentomics: Cristiano et al. 2019 (DELFI); Snyder et al. 2016 (nucleosome footprints).
5. **Per-cell location.** Where along the genome each found cell's extra writing sits and which genes it covers: the Globe read for each found cell. *Rests on:* the law's level at every CpG (EPS_DOMAIN, STRAY_DOMAIN) on the Globe's 28.2 million CpGs.
6. **Per-cell division count.** The mitotic clock read for each found cell on the law's scale Folded: the published clock is the known answer of per-cell copy noise, not a separate reading.. *Rests on:* the de novo side's stray level from M. *Credit:* epiTOC2: Teschendorff 2020.

### Methods

1. **Cross-spectra of the two read halves.** Each reading taken from the product of the sample's two independent read halves, so the noise bias cancels exactly; most useful for faint cells. *Rests on:* every per-cell reading. *Credit:* Planck Collaboration 2020, power spectra from half-mission cross-spectra.
2. **Needlet ILC.** Weights that change across the genome instead of one global set. *Rests on:* the Deconvolver's call on the law's levels. *Credit:* Delabrouille et al. 2009, needlet internal linear combination.
3. **Stacking on the catalog.** Each found cell's readings stacked on its catalog sites as an independent cross-check of the joint fit. *Rests on:* the joint fit of shares and readings. *Credit:* stacking on source catalogs, as in Planck's cluster and point-source work.
4. **The field's read-level methods, as comparisons.** Comparisons where they overlap, credited and never used as the scale. *Rests on:* none: comparisons only. *Credit:* CelFiE: Caggiano et al. 2021; UXM: Loyfer et al. 2023; ichorCNA: Adalsteinsson et al. 2017.


## Everything IAMCell offers, one line each

Every piece of IAM's Law the chain uses, every instrument and tool, and every result a sample's report can carry, in the order they appear in the [Instrument Handbook](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md). Open a list and follow any line to its full entry: a law piece to its equation, value and the instruments that use it; an instrument to its equation, inputs, tests and credits; a result to what it determines and the instrument that produces it.

<details>
<summary><b>The pieces of IAM's Law (50)</b></summary>

1. [Boltzmann constant (`K_B`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-k-b) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece K_B`
2. [Avogadro constant (`N_A`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-n-a) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_A`
3. [Cell temperature (37 C) (`T_CELL`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-t-cell) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece T_CELL`
4. [In-cell free energy of ATP hydrolysis (`DG_ATP`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-dg-atp) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DG_ATP`
5. [The atlas laboratory's calibration term (`ATLAS_TERM_LAW`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-atlas-term-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece ATLAS_TERM_LAW`
6. [Pooled response of the unmethylated side (`KAPPA_POOLED`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-kappa-pooled) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece KAPPA_POOLED`
7. [Person-to-person width on the unmethylated side (`SD_PERSON_LND_BARE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-sd-person-lnd-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SD_PERSON_LND_BARE`
8. [Person-to-person width, maintenance side (`SD_PERSON_LN_HELD`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-sd-person-ln-held) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SD_PERSON_LN_HELD`
9. [One ATP in thermal kicks (`M`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-m) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece M`
10. [Lower fixed point (the least error one ATP can buy) (`FLOOR`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-floor) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece FLOOR`
11. [Work per maintenance restore (`W`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-w) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece W`
12. [Restores per loss (maintenance odds) (`G_OVER_F`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-g-over-f) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece G_OVER_F`
13. [Reference maintenance error per methylated CpG (`EPS_LAW`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-eps-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_LAW`
14. [Retention energy of a methylated CpG (`E_HOLD`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-e-hold) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_HOLD`
15. [Maintenance efficiency (`PHI`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-phi) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PHI`
16. [The person's share of the person-to-person variance (1/6) (`PERSON_SHARE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-person-share) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PERSON_SHARE`
17. [Maintenance efficiency, compact form (`PHI_COMPACT`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-phi-compact) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PHI_COMPACT`
18. [Restore balance (held plus lost) (`Q_CELL`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-q-cell) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece Q_CELL`
19. [Domain-term amount at a typical cell (`N_TYPICAL`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-n-typical) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_TYPICAL`
20. [Lower fixed point in balance units (`BALANCE_AT_FLOOR`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-balance-at-floor) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece BALANCE_AT_FLOOR`
21. [Balance of a sudden write (`BALANCE_AT_COIN_FLIP`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-balance-at-coin-flip) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece BALANCE_AT_COIN_FLIP`
22. [Pump ceiling (`PUMP_CEILING`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-pump-ceiling) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PUMP_CEILING`
23. [Upper fixed point (the full surface) (`CEILING_EPS`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-ceiling-eps) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece CEILING_EPS`
24. [Hold gained per extra kick of push (`DEDW_2M`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-dedw-2m) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DEDW_2M`
25. [Hold gained per extra ATP (`DE_DC`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-de-dc) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DE_DC`
26. [ATP equivalents lost per e-fold of domain looseness (`DRIVE_COEF`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-drive-coef) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DRIVE_COEF`
27. [Reference domain looseness (1/e) (`L_STAR`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-l-star) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece L_STAR`
28. [Reference de novo selectivity (before the cell's own amount) (`LND_LEVEL`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lnd-level) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_LEVEL`
29. [Maintenance error rate on the law (control-free) (`A_CONTROL_FREE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-a-control-free) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece A_CONTROL_FREE`
30. [ATP equivalents per restore from the push (`COINS_OF_PUSH`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-coins-of-push) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece COINS_OF_PUSH`
31. [Push lost per e-fold of looseness at a sample's L (`DRIVE_SLOPE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-drive-slope) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece DRIVE_SLOPE`
32. [Reference maintenance error at one CpG (`EPS_DOMAIN`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-eps-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_DOMAIN`
33. [Reference retention energy at one CpG (`E_DOMAIN`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-e-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_DOMAIN`
34. [Retention energy from an observed error (`E_OF_EPS`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-e-of-eps) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece E_OF_EPS`
35. [Response of the unmethylated side (`KAPPA_OF`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-kappa-of) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece KAPPA_OF`
36. [De novo selectivity at the reference looseness (`LND_AT_LSTAR`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lnd-at-lstar) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_AT_LSTAR`
37. [De novo selectivity at one CpG (`LND_DOMAIN`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lnd-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_DOMAIN`
38. [The law's de novo selectivity for a sample (`LND_LAW`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lnd-law) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_LAW`
39. [Shift of selectivity with PMD fraction (`LND_SHIFT`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lnd-shift) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LND_SHIFT`
40. [Domain intercept from a sample's line (`LSTAR_OF_E0`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-lstar-of-e0) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece LSTAR_OF_E0`
41. [Unmethylated-side amount (`NB_BARE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-nb-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece NB_BARE`
42. [Methylated-side amount (`N_HELD`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-n-held) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece N_HELD`
43. [Maintenance odds from a push (`ODDS_OF_PUSH`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-odds-of-push) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece ODDS_OF_PUSH`
44. [Efficiency from observed odds (`PHI_OF_ODDS`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-phi-of-odds) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece PHI_OF_ODDS`
45. [Restore balance of the unmethylated side (`Q_BARE`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-q-bare) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece Q_BARE`
46. [Reference de novo stray level at one CpG (`STRAY_DOMAIN`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-stray-domain) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece STRAY_DOMAIN`
47. [Steady-state maintenance error as a laboratory reads it (`EPS_LAB`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-eps-lab) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece EPS_LAB`
48. [Normal operating range (`OPERATING_HALFWIDTH`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-operating-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece OPERATING_HALFWIDTH`
49. [Half-width of a reading against the same person (`WITHIN_PERSON_HALFWIDTH`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-within-person-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece WITHIN_PERSON_HALFWIDTH`
50. [Half-width of the mean of a sample's cells around 1 (`SHARED_OFFSET_HALFWIDTH`)](5_Explanatory_Supplement/IAMCell_Instrument_Handbook.md#law-shared-offset-halfwidth) · calculate: `python3 2_reference_scale/IAMCell_equations.py --piece SHARED_OFFSET_HALFWIDTH`

</details>

<details>
<summary><b>The instruments and tools (204)</b></summary>

1. [Per-CpG methylation level, atlas layout (74 cell types)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at01)
2. [Methylation state per CpG (methylated / unmethylated / intermediate)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at02)
3. [Reference methylation level per CpG](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at03)
4. [Laboratory-term calibration of the held-CpG methylation level](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at04)
5. [Biological variability per CpG (donor-to-donor)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at05)
6. [Read-half noise per CpG (counting)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at06)
7. [Borrowed noise for thin cells](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at07)
8. [Covariance of person differences along the genome](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at08)
9. [Marker informativeness per CpG (brilliance)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at09)
10. [Cell-type-specific markers (identifiers)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at10)
11. [PMDs and HMDs (loose and highly methylated domains)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at11)
12. [Unmethylated regions and DNA methylation valleys (unmethylated runs)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at12)
13. [Genomic region (CpG island context)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at13)
14. [Array probe coverage](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at14)
15. [Fragment-length windows](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at15)
16. [Masks](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at16)
17. [Problematic regions set aside (ENCODE Blacklist v2)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at29)
18. [Plasma background](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at17)
19. [Per-cell reference](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at19)
20. [Laboratory-split map](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at20)
21. [Simulation set (synthetic plasma)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at21)
22. [Packaging and deposit](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at23)
23. [Constitutively methylated background](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at24)
24. [Atlas dictionary (one entry per cell type)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at25)
25. [Law fingerprint per library](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at26)
26. [Signal stacking with brilliance weights](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at27)
27. [Fragment channel: size, footprint, fuzziness](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-at28)
28. [Posterior reference for arrays (Markov chain Monte Carlo, No-U-Turn sampler)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-t01)
29. [IAM-Atlas v2.1: per-site level of 79 cell types (the array reference)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av01)
30. [IAM-Atlas v2.1: the 95 % range of every reference value](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av02)
31. [IAM-Atlas v2.1: donor spread per site (the next person, not only the average)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av03)
32. [IAM-Atlas v2.1: convergence certificate and observation count at every value](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av04)
33. [IAM-Atlas v2.1: the site table and its genome keys](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av05)
34. [IAM-Atlas v2.1: the array sky order (every site's place on the HEALPix sphere)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av06)
35. [IAM-Atlas v2.1: sex-chromosome sites](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av07)
36. [IAM-Atlas v2.1: the measured line from array levels to sequencing levels](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av08)
37. [IAM-Atlas v2.1: the reference band of the CpG-island and domain readings on sequencing](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av09)
38. [IAM-Atlas v2.1: uncertainty maps (where the atlas is unsure)](5_Explanatory_Supplement/handbook/HB_3_the_reference_the_atlas_and_everything_t.md#row-av10)
39. [Sample intake checks (file, genome build, conversion, coverage, duplicates)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a01)
40. [Genetic sex from the molecules](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a02)
41. [Per-chromosome CpG coverage](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a03)
42. [Read depth (calls per CpG, per unit)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a04)
43. [Conversion correction to the reference's scale (to_ref)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k04)
44. [Bisulfite non-conversion rate (CpH, lambda spike-in)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a05)
45. [Sequencing T>C error rate](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a06)
46. [Islands meter (library false-call floor)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a07)
47. [Pile-up mask](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k07)
48. [M-bias / read-end damage](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a08)
49. [Variant guard (common-variant CpG mask)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k09)
50. [Split-half reproducibility (noise-corrected)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a10)
51. [Laboratory term (instrument calibration to the law)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a11)
52. [Genome build and sex chromosomes](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k11)
53. [Counting band](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k12)
54. [Reference integrity and provenance](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-a13)
55. [CpG-density standardization](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k15)
56. [Atlas column calibration flag](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k17)
57. [Library purity rule for coefficients](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k18)
58. [Calibrated uncertainty of each share](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k20)
59. [Plasma all-bare-site background (fully written fragments, unowned by any atlas cell)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k21)
60. [Array dye bias, background and probe-type normalization](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k22)
61. [Array probe and sample quality](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k23)
62. [Copy overdispersion (read-half phi)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k24)
63. [Metering uncertainty of every whole-sample reading (counting, and genome-block resampling)](5_Explanatory_Supplement/handbook/HB_4_2_sample_quality_measuring_the_run_s_own_e.md#row-k25)
64. [The sequencing Deconvolver's call: cell-type composition from sequencing (the signed-off call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b01)
65. [The comparison call on the sequencing atlas v3 (read beside the signed-off call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b47)
66. [The array Deconvolver: cell-type composition from arrays (IAM-Atlas v2.1)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-r04)
67. [Identification in Planck's order on arrays (450K, EPIC v1, EPIC v2)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b41)
68. [Array composition (constrained internal linear combination)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-t33)
69. [The array's own calibration line (offset and gain before the call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b45)
70. [Cell-type detection call with false-discovery control (Benjamini-Hochberg q)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b02)
71. [Small-share credible interval](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b03)
72. [Lineage-level fraction (cell types the reference cannot separate)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b04)
73. [Cell-type-specific matched filter (signal of one cell, nulling its close relatives)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b05)
74. [Deconvolution goodness of fit (residual, unexplained signal)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b06)
75. [Platform calibration line (offset and gain of methylation levels)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b07)
76. [Sample identity / purity check (declared cell type vs measured)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b09)
77. [Joint unknown component (reference-free extra column in cfDNA deconvolution)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b10)
78. [Read-level cell-of-origin assignment (each cfDNA fragment's cell)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b12)
79. [Methylation-level deconvolution with physics-based reference channels](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b13)
80. [Sibling-pair markers](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b14)
81. [Anomalous read detection, then tissue of origin (score first, identify after)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b15)
82. [Per-cell maintenance methylation fidelity in a mixture (maintenance error rate)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b16)
83. [Per-cell de novo methylation rate in a mixture (bare score per cell)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b17)
84. [Sporadic de novo errors versus coordinated methylation blocks on one read](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b18)
85. [Stacked per-cell signal across marker CpGs (brilliance-weighted z)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b19)
86. [Cell-type consistency check (law fingerprint check)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b20)
87. [Unknown cell type (reference-free deconvolution catch-all column)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b21)
88. [cfDNA fragment size profile (fragmentomics, DELFI short/long ratio)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b22)
89. [Nucleosome footprint at open chromatin (cfDNA coverage, Griffin-style)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b23)
90. [Nucleosome positioning sharpness by domain (fuzziness)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b24)
91. [Fragmentomics versus methylation discordance per cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b25)
92. [Mixture check (second lineage above its limit)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b26)
93. [Dominant cell type and its share](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b27)
94. [Unmethylated runs where every cell type is methylated (loss side of score first)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b28)
95. [Each cell against the person's own other cells (organ-specific departure)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b29)
96. [Shared offset of all cells of one sample (sample-level check)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b30)
97. [Identification preparation (masks, calibration line and read-half noise before the call)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b31)
98. [Candidate confirmation by its own evidence (reliability by injection, second method)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b32)
99. [Marker confidence map (where the named cells cannot explain the sample)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b33)
100. [Candidate witnesses (independent evidence for each called cell before its scores are reported)](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b34)
101. [Marker halves: the call on two disjoint halves of the identifying CpGs](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b35)
102. [The Information Sphere's with-and-without test for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b36)
103. [The restore balance on a candidate cell's own molecules](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b37)
104. [Evidence families: the confirmation rule for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b38)
105. [Is each called cell needed? Its share at its own unmethylated runs](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b44)
106. [Identification side by side: every tool's finding for each candidate cell](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b39)
107. [Every flagged place side by side, named with its genes](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b40)
108. [The nucleosome footprint as a witness of a called cell's presence](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b42)
109. [Fragment places: footprint blocks and size bins, named with their genes](5_Explanatory_Supplement/handbook/HB_4_3_identification_the_deconvolver_and_its_t.md#row-b43)
110. [Maintenance error rate at methylated CpGs (observed over the law)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c01)
111. [Stray writing rate at unmethylated CpGs (1/(1+D))](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d01)
112. [Normalized methylation entropy at cell-identity CpGs](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01)
113. [Maintenance error rate (raw), interior lone losses on held reads](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c02)
114. [Writer selectivity (odds against writing an unmethylated site)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d02)
115. [Methylation entropy ratio by genomic compartment](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e02)
116. [De novo methylation rate on IAM's Law (D_law / D, with its operating range)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d03)
117. [Distance to maximum entropy (headroom)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e03)
118. [Retention energy per methylated CpG](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c04)
119. [Response of the unmethylated side to domain looseness (kappa)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d04)
120. [Sensitivity: entropy shift per 1 % methylation loss](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e04)
121. [Thermodynamic efficiency of the methylation hold (phi)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c05)
122. [Active demethylation share (TET share of losses, e)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d05)
123. [Island and PMD regions (entropy, level change)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e05)
124. [ATP cost per restore (ATP equivalents paid per mark restored)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c06)
125. [Stray-traffic power (t)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d06)
126. [Push lost per e-fold of domain looseness (drive slope)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c07)
127. [Stray hypermethylation at never-marked CpG islands (array and off-array)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d07)
128. [Hold alarm (steady-state maintenance error vs reference, in sigma)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c08)
129. [Restore balance of the unmethylated record](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-d08)
130. [Steady-state maintenance error by molecule length and by CpG distance](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c09)
131. [Loss over-dispersion across molecules](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c10)
132. [Co-methylation loss between neighboring CpGs](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c11)
133. [Run lengths of consecutive losses (processive vs distributive)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c12)
134. [Error in firm vs loose (intermediate) tiles](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c13)
135. [PMD fraction (loose share L)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c14)
136. [U/X/M read fractions](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c15)
137. [Mitotic clock (epiTOC2) gain and loss](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c16)
138. [Late- vs early-replication hypomethylation](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c17)
139. [Whole-sample maintenance error in a mixture](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c18)
140. [Retention energy per CpG (map, kT)](5_Explanatory_Supplement/handbook/HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-c20)
141. [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f01)
142. [Regions changed on the information sphere](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f02)
143. [Angle to the law's predicted state, and its alarm over the counting floor](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f03)
144. [State fidelity to the law (cos^2)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f04)
145. [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f05)
146. [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle; Bhattacharyya 1943, Rao 1945)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f06)
147. [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f07)
148. [Information Sphere readings per tissue family (Jobs)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-f08)
149. [Distance between methylation states (Fisher-Rao, Bhattacharyya)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t12)
150. [Methylation entropy (Shannon entropy)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-t16)
151. [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v01)
152. [Suddenness by region (where restores come in bursts rather than steadily)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v02)
153. [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v03)
154. [ATP free energy by cell type (ATP free energy per type)](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v04)
155. [Methyl-donor pressure (SAM/SAH) by tissue](5_Explanatory_Supplement/handbook/HB_4_5_the_information_sphere.md#row-v05)
156. [Spatial clustering of departures (entropy side, whole genome, own cell)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g01)
157. [Epimutation load (stochastic epigenetic mutations, SEM load)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g02)
158. [Overdispersion of maintenance error between regions](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g03)
159. [Scale spectrum of the methylation departure map (pseudo-C_l / MASTER, Hivon et al. 2002)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g04)
160. [Differentially methylated blocks (genome globe; on X/Y separately)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g05)
161. [Differentially methylated places (DMRs), FDR-controlled with loss/gain direction](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g07)
162. [Nearest gene, promoter/body, CpG context (island/shore/shelf/open sea)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g08)
163. [Array-blind regions](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g09)
164. [Per-CpG detection limit at sequencing depth](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g10)
165. [Region families (copy timing, clock, islands, domains runs)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g12)
166. [Windows of changed co-methylation and run lengths (2 kb and 10 kb)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g13)
167. [Changed places vs reference chance-call allowance](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g14)
168. [Morphology of methylation-departure regions (Minkowski functionals)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g15)
169. [Large-scale tilt of the departure map (monopole, dipole)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-g16)
170. [Equal-area genome map (HEALPix pixelization)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t02)
171. [Null tests (shuffled and sign-flipped)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t04)
172. [Scale of departures along the genome (angular power spectrum, MASTER)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t05)
173. [Shape of departing regions (Minkowski functionals)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t06)
174. [Mean and large-scale tilt of the departure map (monopole, dipole)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t11)
175. [False discovery rate (Benjamini-Hochberg)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t20)
176. [Mitotic clock CpGs (epiTOC2)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t21)
177. [Replication timing (Repli-seq)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t22)
178. [Block-shuffle null](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t32)
179. [Index of dispersion](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t34)
180. [Within-person comparison of two samples (difference imaging)](5_Explanatory_Supplement/handbook/HB_4_6_the_globe_and_the_locator_where_along_th.md#row-t35)
181. [Array intake QC (control probes, detection p, bead counts, call rate, sex)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r01)
182. [noob background and dye-bias calibration; SNP-probe array noise read](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r02)
183. [Array noise index and gate](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r03)
184. [Reference methylome for arrays (IAM-Atlas v2.1, 79 types): how the array route uses it](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r05)
185. [Normalized methylation entropy at identity CpGs (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r06)
186. [Spatial clustering of departures (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r07)
187. [Array globe of per-CpG departure from atlas](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r09)
188. [Fisher-Rao distance from the expected reference state (arrays)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r10)
189. [Array-transfer projection of the law (held-site level 1 − eps, bare-site level 1/(1+D), angle to the law)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r11)
190. [Derived physics in the array readings (law levels through the array transfer, pooled sites)](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r12)
191. [Array self-tare: the array's own fixed sites put its levels on the reference arrays' scale](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-r13)
192. [Foreign DNA template fit, arrays](5_Explanatory_Supplement/handbook/HB_4_7_the_array_route_450k_and_epic.md#row-j03)
193. [Within-person change between two samples](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i01)
194. [Group shift (two groups of one series)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-i02)
195. [Blind analysis and pre-registration](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t08)
196. [End-to-end simulation (inject and recover)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t09)
197. [Cross-calibration of two methods (Bland-Altman)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t10)
198. [Measurement uncertainty (GUM)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t17)
199. [Jackknife errors](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t18)
200. [Per-unit readings (per-unit system)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-t23)
201. [Gauge uncertainty from the ATP band (every fixed point at both ends of the measured free energy)](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-h10)
202. [Report safeguards: claim scan, scope, red flags](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s02)
203. [The sample's results report: every result in its place, with its gauge and operating range](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s03)
204. [Depth readability: each reading against its measured depth floor](5_Explanatory_Supplement/handbook/HB_5_validation.md#row-s04)

</details>

<details>
<summary><b>The results (406)</b></summary>

1. [Birthmark stack on array probes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-identifier-stack)
2. [Is each called cell needed? (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-needed)
3. [Sphere with-and-without witness (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-sphere)
4. [Sphere witness per cell (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-sphere-cells)
5. [Confirmation across evidence families](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses)
6. [Each called cell's witnesses and verdict](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells)
7. [Nucleosome footprint witness (each called cell)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-footprint)
8. [Laboratory split witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-laboratory-split)
9. [Is each called cell needed? (sequencing)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-needed)
10. [Cells not confirmed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-not-confirmed)
11. [Reliability by injection](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-reliability-by-injection)
12. [Restore-balance witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-restore-balance)
13. [Sibling-marker witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-siblings)
14. [Sphere with-and-without witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-sphere)
15. [Valley witness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-valleys)
16. [Cell-type composition (the Deconvolver's shares)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares)
17. [Fit with every atlas cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-all-cell-fit)
18. [Array identification record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification)
19. [Plasma background share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-background)
20. [Each cell's share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells)
21. [Cells called present](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-cells-called)
22. [Confidence map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confidence-map)
23. [Confirmation of each called cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation)
24. [Banana interval of each small share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-banana)
25. [Marker halves](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-halves)
26. [Lineages in the confirmation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-lineages)
27. [Cells rejected by their own evidence](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-rejected)
28. [Reliability by injection](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-reliability-by-injection)
29. [Second method](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-second-method)
30. [Each called cell's own stacked evidence (z)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-confirmation-z)
31. [Signed-off array solver's shares](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-main-solver-beside)
32. [Cells the needed test would have removed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-needed-check)
33. [Reading name](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-reading)
34. [Refit without cells not needed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-refit)
35. [Unknown-cell share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-unknown-cell)
36. [Composition on arrays (the array Deconvolver)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6)
37. [Fit with every atlas cell (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-all-cell-fit)
38. [Array identification record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-array-identification)
39. [Six blood cells' shares (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells)
40. [Cells called present (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-cells-called)
41. [Confidence map (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confidence-map)
42. [Confirmation (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-confirmation)
43. [Signed-off solver's shares (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-main-solver-beside)
44. [Unknown-cell share (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-unknown-cell)
45. [Cells withheld (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-blood6-withheld)
46. [The comparison call on the sequencing atlas v3](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-v3)
47. [Cells found, each read on its own reference](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cells-found)
48. [Cells found and their instruments](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cells-found-cells)
49. [The Deconvolver's tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools)
50. [Per-cell tool readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-cells)
51. [Goodness of fit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-goodness-of-fit)
52. [Calibration line inside the Deconvolver (offset a, gain b)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-instrument)
53. [Laboratory correction in the tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-laboratory-correction)
54. [Shares on the law's channels](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-law-channel)
55. [Lineage shares](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-lineages)
56. [Copy overdispersion phi](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-overdispersion)
57. [Cells present by the tools](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-present)
58. [Read origin summary](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-read-origin)
59. [Unknown cell (tools)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-deconv-tools-unknown-cell)
60. [Direction of departure toward another cell type](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-direction)
61. [Stand-in null (in-sample)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-standin-null)
62. [Foreign DNA template fit (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign)
63. [Foreign DNA called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-called)
64. [Foreign DNA share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-f)
65. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-foreign-se)
66. [Identification side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-compare)
67. [Identification side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-compare-cells)
68. [Identification preparation (Planck's order, stages 1-3)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep)
69. [Label check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check)
70. [Label agrees with the cells found](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-agrees)
71. [Cell named in the label](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-claimed-cell)
72. [Cells found against the label](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-label-check-found)
73. [Mixture check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check)
74. [Lineage groups](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-groups)
75. [Mixture called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-mixed)
76. [Mixture refusal](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-mixture-check-refusal)
77. [Array composition by matched combination (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-nilc)
78. [Trace blood-cell candidates](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-trace)
79. [Clustering of departures on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering)
80. [Clustering ratio](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c)
81. [Clustering ratio, wide runs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-c-wide)
82. [Clustering limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit)
83. [Clustering limit, wide runs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-limit-wide)
84. [Neighbor correlation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-neighbor-corr)
85. [Pixels read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-pixels)
86. [Run length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run)
87. [Wide run length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-run-wide)
88. [Within the limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within)
89. [Within the wide limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-clustering-within-wide)
90. [Derived physics in the array readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-derived)
91. [Distance from the expected state (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance)
92. [Angle to the expected state](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-angle)
93. [Angle, methylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-held-side)
94. [Reference angle](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-reference-angle)
95. [Site groups past their limit](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-site-groups)
96. [Angle, unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-unmethylated-side)
97. [Angle over its reference, whole sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-distance-whole)
98. [Entropy on the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy)
99. [mean H expected bits](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-expected-bits)
100. [mean H sample bits](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-mean-h-sample-bits)
101. [Entropy ratio on the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio)
102. [Entropy ratio's error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-entropy-ratio-se)
103. [Angle to the law's predicted state (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-law-projection)
104. [Methylation entropy against the atlas (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-e)
105. [IAM's Law on the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side)
106. [De novo selectivity D](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-d)
107. [Loose share used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-l)
108. [Unmethylated-side bins](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-bins)
109. [Unmethylated-side line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-bare-line)
110. [Depth dilution of the counted looseness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-dilution)
111. [The law's drive](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-law)
112. [Drive slope](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-drive-slope)
113. [Eraser's share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-eraser-share)
114. [Held-side amount on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-amount-on-law)
115. [Held-side bins](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-held-bins)
116. [Response of the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-kappa)
117. [ln D](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd)
118. [lnD counting se](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-counting-se)
119. [lnD less nb](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb)
120. [lnD less nb law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-lnd-less-nb-law)
121. [Unmethylated-side amount n_b](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-b)
122. [Held-side amount n_h](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-n-h)
123. [De novo reading (unmethylated side)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-score)
124. [Stray power t](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-bare-side-t)
125. [Each cell confirmed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-candidate-witnesses-cells-confirmed)
126. [Each cell scored on IAM's Law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell)
127. [Per-cell scores](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells)
128. [Each cell's stray writing rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-bare)
129. [Each cell's maintenance error rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-held)
130. [Each cell's law fingerprint](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-cells-law-fingerprint)
131. [Island excess per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-island-excess)
132. [Cells not detected for scoring](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-not-detected)
133. [Cells separated on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-separated)
134. [Each cell against the person's other cells](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-each-cell-within-person)
135. [The readings gathered for the report](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell)
136. [Readings by family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-families)
137. [Readings gathered](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gathered)
138. [The gauge's marks for this run](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-gauge)
139. [Readings not gathered](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-iamrcell-not-gathered)
140. [The Information Sphere](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere)
141. [Sphere on the unmethylated side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-bare-side)
142. [Chromosomes read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-chromosomes)
143. [Maintenance error rate on the law (control-free)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-control-free)
144. [Readings by tissue family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-jobs)
145. [The law's values used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law)
146. [E_hold](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-e-hold)
147. [M, one ATP in kT](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-m)
148. [The law's steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-eps-law)
149. [The floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-law-floor)
150. [Per-unit layers](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers)
151. [Alarm over the counting floor (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-alarm-law)
152. [Angle to the atlas (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-atlas)
153. [Angle to the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law)
154. [Angle between law and atlas (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law-atlas)
155. [ATP equivalents per restore (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-coins-per-restore)
156. [State fidelity to the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-fidelity-law)
157. [Held-versus-lost balance (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance)
158. [The law's balance (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance-law)
159. [Hold against the law (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law)
160. [Hold against the law before the term (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law-raw)
161. [Kicks held (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-kicks-held)
162. [Efficiency phi (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-phi)
163. [Power factor (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-power-factor)
164. [Retention energy per pixel](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-retention-energy)
165. [Whole-sample Sphere readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole)
166. [Alarm over the counting floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law)
167. [Angle to the atlas (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms)
168. [Angle between law and atlas (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-atlas-rms)
169. [Angle to the law (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-rms)
170. [ATP equivalents per restore](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-coins-per-restore)
171. [State fidelity to the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-fidelity-law)
172. [Counting floor angle (rms)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-floor-rms)
173. [Read halves agreement](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-halves)
174. [Steady-state maintenance error (Sphere)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-err)
175. [Held losses counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-counted)
176. [Held losses expected by the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-losses-expected)
177. [Restore balance (held against lost)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance)
178. [The law's restore balance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-law)
179. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-se)
180. [Hold against the law, whole sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law)
181. [Hold against the law, all molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-all-molecules)
182. [Hold against the law before the term](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-raw)
183. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law-se)
184. [Retention energy (kicks held), kT](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-kicks-held)
185. [Efficiency phi](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-phi)
186. [Power factor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-whole-power-factor)
187. [Maintenance error rate (whole sample)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance)
188. [Molecule counts behind the maintenance reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count)
189. [Non-conversion rate (CpH)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail)
190. [Non-conversion on the lambda spike-in](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-conv-fail-lambda)
191. [Coupling of neighboring losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling)
192. [Coupled share of losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-err-share)
193. [Coupled pair share](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-coupling-pair-share)
194. [Molecule-end damage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-end-damage)
195. [Gains at unmethylated sites (measured)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-gain-err)
196. [Steady-state maintenance error by CpG distance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-distance)
197. [Steady-state maintenance error by molecule length](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-by-length)
198. [Steady-state maintenance error per call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-e-call)
199. [Steady-state maintenance error per site (measured)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err)
200. [Steady-state maintenance error by tile call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-by-tile-call)
201. [Steady-state maintenance error, firm tiles](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-firm-tiles)
202. [Steady-state maintenance error, length bias removed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-length)
203. [Steady-state maintenance error, loose tiles](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-held-err-loose-tiles)
204. [Loose share L (counted)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loose-share)
205. [Loss overdispersion across molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-dispersion)
206. [Excess of runs of 2](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-2)
207. [Excess of runs of 3 or more](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-excess-3)
208. [Loss-run ratio](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-run-ratio)
209. [Loss runs counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-loss-runs)
210. [The run's false-call meter](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-meter)
211. [Sequencer T>C miscall rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tc-err)
212. [Held slope n_h (tiles)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-line-n)
213. [Tile held-error 10th percentile](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-count-tile-p10)
214. [Steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-err)
215. [Steady-state maintenance errors counted](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-held-errors-counted)
216. [The law's expected steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-law-expected-held-error)
217. [Maintenance error rate on IAM's Law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate)
218. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-maintenance-error-rate-se)
219. [Measured steady-state maintenance error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-measured-held-error)
220. [Mixture check for maintenance](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-mixture)
221. [Operating range half-width](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-halfwidth-ln)
222. [Operating range](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-operating-range)
223. [Per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-per-cell)
224. [Error on the log scale](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-se-ln)
225. [Single-layout reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-single-layout-reading)
226. [Sites behind the maintenance reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites)
227. [Mitotic clock sites (epiTOC2): gains and losses](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-epitoc2)
228. [Islands steady-state maintenance error and gain (islands meter)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-islands)
229. [Copy timing: early against late replicating](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing)
230. [Copy timing by tissue family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-sites-timing-by-family)
231. [Whole-sample maintenance in a mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture)
232. [Whole-sample maintenance in a mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-beside)
233. [Each cell's part](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-each-cell)
234. [Steady-state maintenance error (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-held-error)
235. [The law's steady-state maintenance error (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-law-held-error)
236. [Maintenance error rate (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate)
237. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-maintenance-error-rate-se)
238. [Operating range half-width (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-halfwidth-ln)
239. [Operating range (mixture)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-maintenance-in-mixture-operating-range)
240. [Methylation entropy against the atlas (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas)
241. [Methylation entropy against the atlas](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-a)
242. [H ref atlas](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-h-ref-atlas)
243. [Levels at identity sites](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-levels-at-identity)
244. [Methylation entropy self-tare](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-selftare)
245. [Sensitivity per 1 % loss](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-shift-per-1pct-loss)
246. [Methylation entropy values](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-metaa-atlas-values)
247. [Methylation entropy on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy)
248. [Entropy readings beside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-beside)
249. [Entropy by compartment](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-by-compartment)
250. [Entropy per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-each-cell)
251. [Entropy at identity CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity)
252. [Headroom to the full surface](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-headroom)
253. [Level change at identity CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-level-change)
254. [Entropy ratio on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio)
255. [Ratio at the floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-floor)
256. [Ratio at the full surface (the ceiling)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-at-full-surface)
257. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-ratio-se)
258. [Shift per 1 % loss](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-methylation-entropy-identity-sensitivity-per-1pct-loss)
259. [Stray writing at never-marked islands](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands)
260. [Stray writing at never-marked islands](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-all)
261. [Islands meter beside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-meter-beside)
262. [Never-marked islands off the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-never-marked-islands-off-array)
263. [Second per-cell score (extras)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-percell-b)
264. [Inputs to the Information Sphere](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs)
265. [ATP free energy by cell type](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-coin-by-type)
266. [Copy-timing lag](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-copy-lag)
267. [Methyl-donor pressure](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-donor-pressure)
268. [Dyad triple](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-dyad-triple)
269. [Loose share L](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sphere-inputs-loose-share)
270. [Array Globe: where on the genome the sample departs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe)
271. [Array blocks called](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks)
272. [Array blocks changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed)
273. [Array blocks changed, by direction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-blocks-changed-by)
274. [Clustering on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-clustering)
275. [Maintained methylated sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-held-sites)
276. [Shape of departing regions on the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-morphology)
277. [Per-site departure](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-site-z)
278. [Angular spectrum of the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-spectrum)
279. [Tilt of the array map](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-tilt)
280. [Unmethylated sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-globe-unmethylated-sites)
281. [Fragment-size places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1-places)
282. [Footprint places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2-places)
283. [The Globe: where on the genome the sample departs from the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe)
284. [Blocks read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks)
285. [Blocks changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed)
286. [Blocks changed, by direction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-by)
287. [Blocks changed on X and Y](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-blocks-changed-on-xy)
288. [Blocks changed per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-cell-blocks-changed)
289. [Clustering of departures](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-clustering)
290. [Entropy of the Globe against the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-entropy)
291. [Epimutation load](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-epimutation-load)
292. [Shape of departing regions](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-morphology)
293. [Overdispersion between pixels](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-overdispersion-between-pixels)
294. [Places called, with genes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-places)
295. [Angular spectrum of the Globe](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-spectrum)
296. [Maintenance by region](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-territories)
297. [Each region's angle over its floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-territories-territories)
298. [Regions changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-territories-territories-changed)
299. [Tilt of the map (monopole and dipole)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-globe-tilt)
300. [Sky in the mixture](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sky)
301. [The Locator: places that depart, at full resolution](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where)
302. [Places gaining marks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-gain)
303. [Places losing marks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-loss)
304. [Pixels tested](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-pixels)
305. [Variant check of each place](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-variant-check)
306. [Every flagged place, side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare)
307. [Every flagged place, side by side](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places)
308. [Places flagged by two or more readings](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-places-flagged-by-two-or-more)
309. [Readings without places](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-compare-unplaced)
310. [Places judged per reader](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged)
311. [Places judged per cell](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged-cell)
312. [Places judged changed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-judged-changed)
313. [Departures by region family](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-regions)
314. [Region families](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-regions-families)
315. [Shape of losses on single molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape)
316. [Expected under the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-expected)
317. [Molecules read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-molecules)
318. [Sites read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-sites)
319. [Whole-sample shape reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-whole)
320. [By window size](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-where-shape-windows)
321. [The fragment channel](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel)
322. [Fragment size profile (short/long)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f1)
323. [Nucleosome footprint](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f2)
324. [Nucleosome positioning sharpness](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f3)
325. [Fragments versus methylation](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-f4)
326. [Anomalous molecules, scored first](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-anomalous)
327. [Read-level cell of origin](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-assignment)
328. [All-bare-site background](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-background)
329. [Sporadic versus coordinated writing](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-blocks)
330. [Loss runs on molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-loss-runs)
331. [Sibling-pair molecule classes](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-siblings)
332. [U/X/M molecule fractions on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-uxm)
333. [Fragment-length windows](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-fragment-channel-windows)
334. [Array's own fixed-probe line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-needed-line)
335. [CpGs this array can report](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-n-cpgs)
336. [Probes placed on a CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-keyed)
337. [Probes with a value](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-array-visibility-probes-with-value)
338. [Atlas cell named for the sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-cell)
339. [Atlas layers applied to this sample](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers)
340. [Unmethylated runs of the present cells](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-bare-runs)
341. [Loose and highly methylated domains](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-loose-firm-domains)
342. [Library purity rule](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-atlas-layers-purity-rule)
343. [Brightness (level-scale interval)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-brightness)
344. [Array's own calibration line](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-cell-shares-array-identification-calibration-line)
345. [EPIC v2 through SeSAMe](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-epic-v2)
346. [Hard failures at intake](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-hard-failures)
347. [Calibration line and certificate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-line)
348. [Masks before the call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-mask)
349. [Read-half noise and its null test](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-identification-prep-noise)
350. [Intake (arrays)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake)
351. [Array platform](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-array-type)
352. [Bead-count check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-bead-qc)
353. [Call rate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate)
354. [Call-rate status](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-call-rate-status)
355. [Control-probe check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc)
356. [Control-probe measurements](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-ctrl-qc-metrics)
357. [Detection-p check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-detection-qc)
358. [EPIC identity-site coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-epic-identity-site-coverage)
359. [450K coverage gate](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-coverage-gate)
360. [450K reference coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-hm450-reference-coverage)
361. [File integrity](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-integrity-status)
362. [Probes with 3 or more beads](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-bead-count-ge-3)
363. [Probes detected](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-pct-probes-detected-p-le-01)
364. [Sex predicted from the array](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-predicted-sex)
365. [Sex check](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-sex-check)
366. [Borderline checks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-borderline)
367. [Stopping checks](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-hard-fail)
368. [Intake verdict](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage0-verdict)
369. [Stage 1 record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-intake-stage1-qc)
370. [Laboratory false-call correction](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction)
371. [Atlas laboratory's floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-atlas)
372. [This sample's floor](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample)
373. [Its standard error](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-q-sample-se)
374. [Shift applied](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-lab-correction-shift)
375. [Depth (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-depth)
376. [Read halves (per unit)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-law-sphere-layers-halves)
377. [The reference used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference)
378. [Sequencing atlas used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-atlas-v3)
379. [Calibration terms used](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-calibrated-terms)
380. [Reference files checked](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-files-checked)
381. [Atlas columns on the law](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-law-calibration)
382. [References refused](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-reference-refused)
383. [Report safeguards](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards)
384. [Claim scan](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-claim-scan)
385. [Red flags](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-report-safeguards-red-flags)
386. [Genetic sex from the molecules](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex)
387. [Agreement with the record](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-agreement)
388. [Sex read](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sample-sex-read)
389. [Self-tare II (alias)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-selftare-ii)
390. [Intake (sequencing)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake)
391. [File checks failed](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-intake-file-checks-failed)
392. [Depth and coverage of the run](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values)
393. [Atlas CpGs](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-atlas-sites)
394. [Median calls per CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-median)
395. [10th percentile of calls per CpG](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-calls-per-site-p10)
396. [Genome coverage](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-genome-coverage)
397. [CpGs with a call](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-any-call)
398. [CpGs with a value](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-sequencing-values-sites-with-value)
399. [CpGs set aside before any reading](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside)
400. [Set-aside mask](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside--aside)
401. [Set aside, by reason](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-by-bit)
402. [Calls set aside](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-calls-total)
403. [CpGs left out](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-cpgs-left-out)
404. [Reasons applied](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-set-aside-set-aside-from-readings)
405. [Probes detected (Stage 1)](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-stage1-detection)
406. [Probes carried forward](5_Explanatory_Supplement/handbook/HB_6_everything_iamcell_reports.md#res-stage1-n-cpgs)

</details>

