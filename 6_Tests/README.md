# IAMCell Tests

Tests of the frozen IAMCell chain on public data, in two series. Each test asks one question. Its criteria are written before any sample is chosen, and its plan and bars (GUM, expanded uncertainty, k = 2) before any sample is read; the plan is then sealed by the SHA-256 of every file, and the one button is run exactly as sealed. Every sample is read alone, against IAM's Law: no control group and no cohort.

Each test's folder holds everything needed to repeat it, from the public accession to the printed number. The chain reads the sequencing atlas v3 ([10.5281/zenodo.25001829](https://doi.org/10.5281/zenodo.25001829)) and the array atlas v2.1 ([10.5281/zenodo.23441999](https://doi.org/10.5281/zenodo.23441999)); both are public with every file's checksum.

## [Tests of the Physical Metrology](1_Tests_of_the_Physical_Metrology/README.md)

Evidence for the physical metrology: IAM's Law read without controls. Each test asks whether a reading lands where the law places it, with nothing fitted to the data being read and no control group to say what normal is.

| Test | Question |
|---|---|
| [Rehearsal on a known answer](1_Tests_of_the_Physical_Metrology/0_rehearsal_on_a_known_answer/README.md) | Does the whole testing protocol (seal, verify, run, replication package) work end to end on a sample whose answer is known by construction? |
| [The reference point needs no controls](1_Tests_of_the_Physical_Metrology/1_the_reference_point_needs_no_controls/README.md) | Do purified cells from laboratories other than the atlas's read at the reference point, cell by cell, after one calibration term per laboratory and with no comparison group? |
| [A known break reads where the law says](1_Tests_of_the_Physical_Metrology/2_a_known_break_reads_where_the_law_says/README.md) | Does a known break in the maintenance machinery read where the law says, in the right direction and in the order of time and dose? |
| [Normal when normal, cancer when cancer](1_Tests_of_the_Physical_Metrology/3_normal_when_normal_cancer_when_cancer/README.md) | Read alone and blind to its label, does normal tissue read inside its operating range and the same patient's tumor read beyond it, in the same direction on sequencing and on arrays? |
| [Mixtures and the depth curve](1_Tests_of_the_Physical_Metrology/4_mixtures_and_the_depth_curve/README.md) | In a mixture, is each planted cell found at its share, is every absent cell left out, and down to what depth and share can each reading and each cell be read? |
| [A regular blood draw, cell by cell](1_Tests_of_the_Physical_Metrology/5_a_regular_blood_draw_cell_by_cell/README.md) | In a regular blood draw, is each cell type found and scored on its own, in the same direction on arrays and on sequencing, and does a blood cancer's own cell read beyond its range while the person's other cells stay inside? |
| [One button, every input; plasma cell by cell](1_Tests_of_the_Physical_Metrology/6_one_button_every_input_plasma_cell_by_cell/README.md) | Does the same sample give the same answer entered as raw reads, as an aligned file and as a coverage file, and in deep plasma from people without cancer is each blood cell present in quantity found and read within its operating range? |

## [Application of the Physical Metrology to Disease](2_Application_of_the_Physical_Metrology_to_Disease/README.md)

The physical metrology applied in the real world: tumors and cancers read before and during diagnosis, each person read alone against IAM's Law, with no control group and no cohort. These public datasets were examined during the instrument's development; this is not a blind test. The criteria, sample list and bars were written and sealed before this run.

**Ran one of these tests, or repeated one?** Please tell us in the repository's [Discussions](https://github.com/hmahaffeyges/IAMCell/discussions/categories/show-and-tell): what you ran, on which data, and what you found, whether it agrees with ours or not. Every replication and every disagreement is welcome, and with your permission we credit you by name.

## What each test's folder holds

| Folder | What it holds |
|---|---|
| `plan/` | **Question, criteria and sealed plan.** The question; the criteria every sample had to meet, written before any sample was chosen; the plan with its bars (GUM, expanded uncertainty, k = 2), written before any sample was read; and the seal: the SHA-256 of every file of the plan. |
| `data/` | **Data.** The list of samples with their public accessions and the role of each; the exact download and alignment steps from the public reads to the chain's input file; and the SHA-256 of every input file, so a researcher can confirm the same input before running. |
| `run/` | **Commands.** The only commands run, naming the frozen chain's version and the two atlas records on Zenodo, so the run can be repeated exactly. |
| `reports/` | **Reports.** Each sample's printed one-button report and its bundle of readings, as the chain wrote them. |
| `summary/` | **Summary.** The journal-style summary: question, data, methods, bars, every result with its uncertainty, the measured limits of what can and cannot be read at the data's depth, and the open problems left for others to take up. |

How the instrument itself is checked (known answers, planted checks, and the one-button test of every route) is described in the [Explanatory Supplement](../5_Explanatory_Supplement/README.md).

[Back to IAMCell](../README.md)
