[Contents](../IAMCell_Instrument_Handbook.md#contents)



<a id="part-4"></a>
# 4. Processing a sample, in run order

<a id="sec-accepts"></a>
## 4.1 What IAMCell accepts

What samples and laboratory methods the instrument reads, and what a sample must have.

**Sample types.** No sample is refused for its type. The sample's own evidence decides the route the instrument takes, never the word written on its label: in every route the Deconvolver first finds which cells' DNA is present, and each cell is then scored against IAM's Law. The specimen word is recorded and compared with what was found.

- **Blood:** whole blood and buffy coat.
- **Cell-free DNA (liquid biopsy):** plasma, serum, urine cell-free DNA and cerebrospinal-fluid cell-free DNA.
- **Cellular mixtures:** peripheral blood mononuclear cells, urine, saliva, buccal swabs, stool, cerebrospinal fluid, bone marrow, tissue, tumor, biopsies, FFPE tissue, cell lines, cultured cells, sperm, and samples of unknown origin.
- **A single cell type:** a sorted population (for example sorted CD8 T cells) or isolated neutrophils.

**Laboratory methods.**

- **Methylation arrays:** Illumina Infinium 450K, EPIC v1 and EPIC v2, from the scanner's raw files (the red and green IDAT pair) or from a table of methylation values per array site. From the raw files the instrument also runs the array's own quality checks (bisulfite conversion, detection, control probes) before anything is read.
- **Bisulfite or enzymatic sequencing (whole-genome bisulfite sequencing, EM-seq):** molecule files (each sequenced molecule with its CpG pattern), or per-CpG count tables (Bismark coverage, CpG tables or methylation-level tracks, on hg19 or hg38); an aligned BAM (from bwa-meth or Bismark) is read beside the molecule file for the fragment readings, and on its own only for the maintenance count, because which cells are present and every reading on IAM's Law need the molecules..
- **Raw reads from public archives:** FASTQ files in the Sequence Read Archive are aligned to hg19 on GitHub's machines, then read like any sequencing sample.
- **Public molecule files:** fetched from GEO by sample accession.
- **Paired-end sequencing:** the fragments' lengths and ends give the fragment readings (size profile, nucleosome footprint, positioning).

**What a sample must have.** Sequencing must cover the whole genome (molecules on all 22 autosomes); positions are on the hg19 build (hg38 tables are moved to hg19); when the alignment reports a bisulfite conversion rate, it must be at least 98 %. Mouse data (mm10) are read for counts only.

Every option of the one button, its file formats, how each specimen is routed and its run controls are in the annex, [every input, option and route in detail](HB_A_annexes.md#sec-inputs-detail).



[Back to contents](../IAMCell_Instrument_Handbook.md#contents)
