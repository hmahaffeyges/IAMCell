# A regular blood draw, cell by cell

**Question.** In a regular blood draw, is each cell type found and scored on its own, in the same direction on arrays and on sequencing, and does a blood cancer's own cell read beyond its range while the person's other cells stay inside?

| Part | What it holds |
|---|---|
| [Question, criteria and sealed plan](plan/README.md) | The question; the criteria every sample had to meet, written before any sample was chosen; the plan with its bars (GUM, expanded uncertainty, k = 2), written before any sample was read; and the seal: the SHA-256 of every file of the plan. |
| [Data](data/README.md) | The list of samples with their public accessions and the role of each; the exact download and alignment steps from the public reads to the chain's input file; and the SHA-256 of every input file, so a researcher can confirm the same input before running. |
| [Commands](run/README.md) | The only commands run, naming the frozen chain's version and the two atlas records on Zenodo, so the run can be repeated exactly. |
| [Reports](reports/README.md) | Each sample's printed one-button report and its bundle of readings, as the chain wrote them. |
| [Summary](summary/README.md) | The journal-style summary: question, data, methods, bars, every result with its uncertainty, the measured limits of what can and cannot be read at the data's depth, and the open problems left for others to take up. |

[Tests of the Physical Metrology](../README.md) · [All tests](../../README.md) · [Back to IAMCell](../../../README.md)
