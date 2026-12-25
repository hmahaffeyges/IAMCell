# IAMCell Primer

*What IAMCell measures, why it can, and what that opens up. For physicists, biologists, engineers and anyone curious.*

---

## IAMCell in one minute

**Every cell keeps a record on its DNA, and keeping it costs energy.** Small chemical tags, methyl groups, sit on the DNA and tell each cell what it is. The tags are always being lost and always being rewritten, and every rewrite is paid for with the cell's fuel, ATP.

**IAM's Law says what that record must look like.** Physics already knows that keeping a bit of information costs a minimum amount of energy, set by temperature. IAM's Law applies that rule to the cell: the price is paid at body temperature, with one ATP as the coin. From those two measured quantities alone come **nine equations of state**: how well a kept tag must hold, how often it slips, what holding it costs, and the lowest and highest values any reading can take. Nothing is fitted to biological data.

**So the methylome can be measured, like temperature.** Because the law fixes the scale, a sample gets a reading on a gauge:
- **1** is where a well-kept record sits.
- The **normal operating range** around 1 is ordinary person-to-person variation.
- A reading **to the right** of that range is a measured departure toward more writing. Tumors and cancer cells read there.

**No cohorts. No controls.** Today, methylation research compares a sample with a control group, so the answer depends on which controls were picked. IAMCell reads each sample against the law itself. One sample is enough, every laboratory uses the same scale, and the same person can be read again later against their own earlier reading.

---

## 1. The record on your DNA

Every cell in your body carries the same DNA, the same 3-billion-letter instruction book. Yet a liver cell and a brain cell could hardly be more different. Each one knows which pages to use because of the tags written on top of the DNA. A tag sits at a spot where the letter C is followed by G (a **CpG**) and works like a sticky note: *don't read this page here.* There are about 28 million such spots, and the full set of tags is called the **methylome**. It is how a cell remembers what it is.

For decades, research has asked **where** the tags are, and which spots change in disease. IAMCell asks something new: **how and why** the record is kept, and **what it costs** to keep it.

## 2. A record that runs on power

The tags don't stay put. Heat jiggles them off, every copy of the DNA starts without them, and enzymes knock some loose. The cell keeps writing them back, using energy, all the time.

That's exactly how a computer's memory works. Each bit in a memory chip leaks away, so the chip rewrites every bit many times a second, around the clock. Cut the power and the memory is gone. The methylome is the same: not a printed page, but a **program that is always running**, kept alive by a steady supply of fuel.

## 3. IAM's Law

In 1961, Rolf Landauer at IBM showed that settling one bit of information always costs at least *k*<sub>B</sub>*T* ln 2 of energy, where *T* is the temperature. Chip designers live by this limit.

**IAM's Law** says where and how a living cell pays that price: on its own DNA, at its own temperature (310 K, body temperature), with its own coin (one ATP). One ATP is worth 20.94 "thermal kicks" at body temperature. That number, **M**, is the starting point for everything else.

Two measured inputs go in: the energy of one ATP and body temperature. Everything that follows is derived from them, the way the gas laws follow from a few constants.

## 4. The nine equations of state

An equation of state says how a system must behave given its basic conditions. For a gas, it links pressure, volume and temperature. For the methylome, IAM's Law gives nine:

| # | Equation of state | Value | What it tells you |
|---|---|---|---|
| 1 | **The coin** | M = 20.94 | One currency for every push in the cell: how much one ATP is worth against the heat around it. |
| 2 | **The floor** | about 1 error in a billion | The best a record could ever be kept with one coin: the left end of every gauge. |
| 3 | **The hold** | 95.55 % | What a maintained spot must read in any healthy cell: tags slip about 4.45 % of the time and are put back about 21.5 times per loss. |
| 4 | **The price of fidelity** | 3.07 thermal kicks per tag | The energy holding each tag: 14.6 % of every ATP becomes fidelity, the rest leaves as heat. |
| 5 | **The neighborhood** | 1/e = 0.368 | Every spot gets its own expected level from how loosely held its surroundings are, and loosely held regions begin at a constant, not at a threshold someone chose. |
| 6 | **The unmethylated side** | about 1 stray tag in 59 | Why the spots that should stay clear do stay clear, and how often a stray tag should appear. |
| 7 | **The ceiling** | a coin flip (50 %) | The right end of every gauge: a record so overwritten it no longer says which cell it belongs to. |
| 8 | **The person** | one sixth | The share of person-to-person difference that is your own, set by the double helix. It cancels when you're compared with yourself, so changes over time are judged on a narrower range. |
| 9 | **The restore balance** | 0.349, between 1/3 and 2/3 | One number for where the cell's repair loop stands, from every loss restored (1/3) to a coin flip (2/3). Its form is the same as the Koide formula of particle physics. |

Each one is derived in full, with a script that recomputes it, in the repository's reference scale.

## 5. Comparing versus measuring: the thermometer

Picture checking for a fever without a thermometer. All you can do is touch foreheads and compare. Is this one warmer than the others? It depends on whose foreheads you picked.

That is how methylation research works today: a sample is compared with controls, and there is no fixed zero and no fixed scale. IAMCell is the **thermometer**. The marks on its scale come from physics:

```
   floor ............... 1, a well-kept record ............... ceiling
   the least error one                                   every identity spot
   coin can buy                                          at a coin flip
        <---- less writing          |          more writing ---->
```

A single sample gets a reading: how far it sits from 1 and how far from the ceiling, with its uncertainty. That shift from comparing to measuring is a new field, the **physical metrology of the methylome**: the same science that defines the meter and the kilogram, applied to the cell's record.

**Reading the gauge.** The scale doesn't say "good" or "bad." It says how the record is being run.
- **Near 1:** a record kept the way physics says a healthy cell keeps it.
- **To the left:** fewer errors, less writing, toward the floor.
- **To the right:** more writing, more disorder, toward the ceiling. Tumors and cancer cells sit here. They don't fall apart; they write more, filling their record while keeping their identity.

## 6. What changes for the field

Methylation research has leaned on statistics for good reasons. Measuring the record destroys it, so each sample is one frozen snapshot. Most samples grind many cell types together. A single cell yields very little to read. And the cell's own machinery is noisy, so even identical cells differ.

Those limits stay. What changes is what a reading is compared against:

| The challenge | Until now | With IAM's Law |
|---|---|---|
| One frozen snapshot | Compared with other people's snapshots | Placed on a fixed scale; the same person can be read again against themselves |
| A mixture of cells | Unmixed against references, then compared with controls | The Deconvolver finds each cell type, and each one is measured on the law |
| Sparse data | Missing spots guessed from other data | Every spot has an expected level from physics |
| Noisy machinery | The spread described after the fact | The spread predicted: its center and width follow from ATP and temperature |

The field found, correctly, that the methylome is a probability distribution. IAM's Law says **which** distribution. The statistics turn out to be physics.

## 7. Running a cell is like running a power grid

A power grid and a cell solve the same problem: keep a system running steadily, all the time, while losses happen everywhere and have to be made up as they occur.

| Power grid | In volts | Your cell |
|---|---|---|
| Background electrical noise | 26.7 mV | The thermal jiggle at body temperature |
| The supply voltage | 0.56 V | One ATP |
| How far the signal sits above the noise | 82 mV | How firmly each tag is held |
| Line losses as heat | 85 % | The share of each ATP released as heat |

An operator watches a grid against its ratings, not against the neighbor's grid. IAMCell watches a cell's record the same way: against its physical ratings, not against a control group.

## 8. What this makes possible

**One sample, read on its own.** No control group to choose, so the answer doesn't move with the controls.

**Every laboratory on one scale.** Each laboratory is calibrated by a single measured number, once, so sequencing and arrays, one hospital and another, meet on the same physical scale.

**Every cell in a blood draw.** Cells all over the body shed DNA into the blood. IAMCell sorts it by cell type and measures each one on the law, including cell types for which no reference group exists anywhere. A change in one organ can show up in a routine draw.

**Direction, not just "abnormal."** A reading says more writing or less, how far from 1 and how far from the ceiling.

**One person over time.** Because a person's own share cancels against themselves, changes are judged on a narrower range than comparisons between people. That suits following a treatment, or watching for a return.

**Energy you can compute.** Fidelity gets a price in energy and efficiency, so the methylome connects directly to metabolism.

**Questions nobody has asked yet.** Every new measuring instrument, from the microscope to the telescope, showed things its builders never imagined.

## 9. What IAMCell is made of

Four parts, each with its own permanent public record so anyone can cite it, download it and check it:

1. **The atlases (the maps).** The **sequencing atlas v3** covers 74 cell types at all 28 million spots, built mostly on the open data of Loyfer and colleagues (Nature, 2023). At every spot it adds the level IAM's Law says that spot should read. The **array atlas v2.1** does the same for Illumina methylation arrays.
2. **The reference scale (the ruler).** The physics as a small program: the nine equations of state, computed from ATP and temperature.
3. **The Deconvolution Suite (the sorter).** Works out which cell types a sample's DNA came from, and how much from each, with a margin of error on every share.
4. **The Fidelity Suite (the instrument).** One sample in; out comes a reading for the whole sample and for every cell type found in it, each with its uncertainty.

**What it reads:** Illumina methylation arrays (450K, EPIC, EPIC v2) and bisulfite or enzymatic (EM-seq) sequencing, including RRBS and cell-free DNA from blood plasma. Over the past year it has been built and tested on public data from many laboratories: purified cell types and tissues, whole blood, tumors with matched normal tissue, plasma, and cells whose maintenance machinery was blocked by a drug.

## 10. Where it comes from

IAMCell stands on others' work and credits it gladly. From **methylation research**: the atlas measurements, the chemistry for reading tags, and sorting a mixed sample against reference cell types. From **cosmology**: the tools built to pull a faint signal out of a noisy sky, such as dividing a sphere into equal pixels, split-half noise maps, masks and end-to-end simulations. From **electrical engineering and metrology**: supply, losses, ratings, and the rule that every number carries its uncertainty.

**What's new here:** IAM's Law and its nine equations of state; a fixed scale with a floor, a reference point and a ceiling; the law's level at every spot of the atlas; reading one sample without controls; measuring each cell type found in blood on the law; and one calibration number per laboratory.

## 11. Where to go next

- **The book**, *IAM's Law and Order*, for the full physics: https://hmahaffeyges.github.io/IAM-Validation/read/
- **The reference scale** (folder 2) for the equations of state and the scripts that recompute them.
- **The Instrument Handbook** (folder 5) for every instrument, what it reads and how far to trust it.
- **The Fidelity Suite** (folder 4) to run a sample yourself.

Everything is open: the law, the code and the data. Read it, run it, try to break it.

---

### A few words

- **CpG:** a spot on the DNA where C is followed by G; where the tags sit.
- **Methylome:** the full set of tags on a cell's DNA.
- **ATP:** the energy molecule every cell runs on; IAM's Law's coin.
- **Equation of state:** a law that says how a system must behave given its basic conditions.
- **Deconvolution:** working out which cell types a mixed sample came from.
- **Metrology:** the science of measurement.

[IAMCell Documents](README.md) · [Glossary](GLOSSARY.md) · [Back to IAMCell](../README.md)
