![IAMCell: the early universe beside a black hole, a fertilized egg's zinc spark beside the genome](figures/iamcell_banner.jpg)

<sub>Fidelity begins and entropy ends: a new record and a saturating one, in the sky and in the cell: the early universe beside a black hole, a fertilized egg's zinc spark beside the genome (an analogy).</sub><br>
<sub><sub>Planck 2018 CMB map (SMICA), ESA and the Planck Collaboration; zinc spark: illustration after Duncan et al. 2016, Sci Rep 6:24737; the genome: the IAM Sequencing Atlas, 28.2 million CpGs on a HEALPix sphere.</sub></sub>

# IAMCell Primer

![IAMCell: Physics of Informational Fidelity, Metrology of the Methylome](figures/iamcell_logo.jpg)

<sub>The IAMCell mark: the double helix is the gauge between two extremes, a spark of light above (a fresh record) and a black hole below (saturation).</sub>

<sub><sub>Original artwork for IAMCell.</sub></sub>


*What IAMCell measures, why it can, and what that opens up. For physicists, biologists, engineers and anyone curious.*

---

## IAMCell in one minute

**Every cell keeps a record on its DNA, and keeping it costs energy.** Small chemical tags, methyl groups, sit on the DNA and tell each cell what it is. The tags are always being lost and always being rewritten, and every rewrite is paid for with the cell's fuel, ATP.

**IAM's Law says what that record must look like.** Physics already knows that keeping a bit of information costs a minimum amount of energy, set by temperature. IAM's Law applies that rule to the cell: the price is paid at body temperature, with one ATP as one ATP. From those two measured quantities alone come **nine equations of state**: how well a kept tag must hold, how often it slips, what holding it costs, and the lowest and highest values any reading can take. Nothing is fitted to biological data.

**So the methylome can be measured, like temperature.** Because the law fixes the scale, a sample gets a reading on a gauge:
- **1** is where a well-kept record sits.
- The **normal operating range** around 1 is ordinary person-to-person variation.
- A reading **to the right** of that range is a measured departure toward less fidelity. Tumors and cancer cells read there.

**No cohorts. No controls.** Today, methylation research compares a sample with a control group, so the answer depends on which controls were picked. IAMCell reads each sample against the law itself. One sample is enough, every laboratory uses the same scale, and the same person can be read again later against their own earlier reading.

![IAM's Universe: a zoom from the cell to one CpG](figures/iam_ill_universe.png)

<sub>**IAM's Universe.** Zoom from a whole cell down to a single CpG: the power plant, the drive, the hardware, the nucleosome, the islands and the open sea, and the bit itself. At every scale, IAMCell has an instrument reading it.</sub>


---

## 1. The record on your DNA

![A methylated DNA molecule](figures/photo_methylated_dna.jpg)

<sub>**The record itself.** A DNA molecule carrying a methyl group on the C of a CpG, on both strands: one stored bit of the methylome (5-methylcytosine, in the field's word).</sub>

<sub><sub>Image: Christoph Bock, Max Planck Institute for Informatics, CC BY-SA 3.0 (Wikimedia Commons).</sub></sub>


Every cell in your body carries the same DNA, the same 3-billion-letter instruction book. Yet a liver cell and a brain cell could hardly be more different. Each one knows which pages to use because of the tags written on top of the DNA. A tag sits at a spot where the letter C is followed by G (a **CpG**) and works like a sticky note: *don't read this page here.* There are about 28 million such spots, and the full set of tags is called the **methylome**. It is how a cell remembers what it is.

For decades, research has asked **where** the tags are, and which spots change in disease. IAMCell asks something new: **how and why** the record is kept, and **what it costs** to keep it.

![A cell is a programmable chip](figures/iam_ill_chipstack.png)

<sub>**A cell is a programmable chip.** The genome is the program library, the methylation pattern is the configuration, each methyl tag is a memory bit, and chromatin with its enzymes is the hardware. IAM's Law is the hardware test.</sub>


## 2. A record that runs on power

The tags don't stay put. Heat jiggles them off, every copy of the DNA starts without them, and enzymes knock some loose. The cell keeps writing them back, using energy, all the time.

That's exactly how a computer's memory works. Each bit in a memory chip leaks away, so the chip rewrites every bit many times a second, around the clock. Cut the power and the memory is gone. The methylome is the same: not a printed page, but a **program that is always running**, kept alive by a steady supply of fuel.

![A memory that runs on power](figures/iam_panel_memory.png)

<sub>**A memory that runs on power.** Like a computer's DRAM, every methyl mark leaks away to heat and is refreshed, here by the enzyme DNMT1, paid for in ATP. IAM's Law sets the price of that refresh, and the price sets the error rate.</sub>


## 3. IAM's Law

In 1961, Rolf Landauer at IBM showed that settling one bit of information always costs at least *k*<sub>B</sub>*T* ln 2 of energy, where *T* is the temperature. Chip designers live by this limit.

**IAM's Law** says where and how a living cell pays that price: on its own DNA, at its own temperature (310 K, body temperature), with the energy of one ATP. Divide one ATP's energy by the thermal energy at body temperature and you get **M** = 20.94. Every equation of state starts from that one number (section 4).

Two measured inputs go in: the energy of one ATP and body temperature. Everything that follows is derived from them, the way the gas laws follow from a few constants.

![The hardware test: error rate against supply voltage](figures/iam_ill_hardwaretest.png)

<sub>**The hardware test.** A chip's datasheet states its bit error rate at a given supply voltage and temperature. IAM's Law does the same for the methylome, from the floor to the ceiling, with the cell's own measured ATP marked.</sub>


## 4. M, the Mach of the methylome

Everything IAMCell expects of a cell's record, before it looks at any data, starts from a single dimensionless number, **M**. Both physicists and biologists tend to misread it the first time, each in a different way, so this section explains what it is and what it is not before anything is built on it.

### What M is

**M** = ΔG<sub>ATP</sub> / (R T) = 54,000 J/mol ÷ (8.314462 J/(mol·K) × 310.15 K) = **20.94**

M is a ratio of two energies, so it has no units.

Every term is a textbook quantity:

- **ΔG<sub>ATP</sub> ≈ 54,000 J/mol**: the Gibbs free energy released by hydrolyzing one mole of ATP *under cellular conditions*. ATP is the cell's energy currency, the packet every enzyme spends to do one step of ordering work, including the enzymes that write methyl marks back onto DNA. Cell biology texts give the in-cell value as roughly 50 to 60 kJ/mol.
- **R = 8.314 J/(mol·K)**: the gas constant, the bookkeeping constant that puts energy and temperature into the same units (per molecule it is Boltzmann's constant, k<sub>B</sub>).
- **T = 310.15 K**: body temperature, exactly 37 °C in kelvin.

So the denominator, RT, is the size of one random thermal kick at 37 °C: the noise that works to randomize the record. Thermal kicks are what knock a record toward disorder.

These are not new numbers. ΔG<sub>ATP</sub> and body temperature were measured and published long before IAMCell existed, and the gas constant R only puts energy and temperature into the same units. Nothing in M is hidden or proprietary. What is new is not the ingredients but the recognition that their ratio fixes the state a kept record must hold, with the same form in physical systems that have nothing to do with biology (see the end of this section).

So M answers one question: **how many times larger is the energy one ATP can put into keeping order than the thermal noise working to undo it?** For a human cell the answer is 20.94. One unit of ordering energy stands about 21 thermal kicks above the noise. That margin of fidelity over the noise floor is what lets a cell keep a record at all.

M plays the role for the methylome that the Mach number plays for flight. A Mach number divides an aircraft's speed by the speed of sound in the air around it, which is set by that air's temperature. It has no units, the same value means the same regime at any altitude, and the regime it names decides which physics applies. M divides the cell's ordering energy by the thermal energy of the cell's own surroundings. Like Mach, it is read against the medium's own temperature, and its value decides how faithfully a record can be kept there.

Two measured physical quantities go in, and nothing is fitted to biological data. Every human cell type has the same M, because every human cell has the same energy supply and the same temperature. Cell types differ in what they write (their layout), not in M.

Because the denominator is the body's own temperature, M belongs to the organism, not to ATP alone. A dog runs at about 38.5 °C (311.65 K); with the same ATP its M is 20.84, a little lower than a human's 20.94, because the same energy stands fewer thermal kicks above a warmer bath. Mach works the same way: the same speed in warmer air is a lower Mach number.

![The cell's grid in volts](figures/iam_ill_volts.png)

<sub>**The cell's grid in volts.** Divide each energy by Faraday's constant and the cell reads like a power system: a millivolt noise floor, a hold on every mark, a supply per ATP. M is simply supply over noise.</sub>


### Three things, not two

Three different things are involved, and keeping them apart prevents most misreadings:

| | What it is | In the cell |
|---|---|---|
| **The noise** | what erases the record | thermal kicks at body temperature, RT |
| **The power that resists the noise** | what pays to write the record and keep it written | one ATP, ΔG<sub>ATP</sub> |
| **The record itself** | the information being protected | the methylation pattern, which differs by cell type |

M is the ratio of the first two. It is not the information; it measures how strongly that information can be held against the noise. The third item, the record, is what IAMCell reads in each sample.

### Why everything follows from M

Landauer showed that settling one bit of a record costs at least k<sub>B</sub>T ln 2 at the temperature where it is kept. M expresses the cell's energy supply in those same thermal units, so the rest of IAM's Law is arithmetic on M and the cell's own layout:

| Equation of state | From M | Value |
|---|---|---|
| The floor: the least error any record held by one ATP can have | 1 / (1 + e<sup>M</sup>) | about 8 × 10<sup>−10</sup> per site |
| The drive of one restore: one methyl transfer uses one SAM, made from one ATP with both phosphate bonds spent | W = 2M | 41.88 thermal kicks |
| The hold: restores per loss under the slow-write rule at W = 2M | g/f | 21.45 |
| The law's maintenance error per site | 1 / (1 + g/f) | 0.04454 (a held level of 95.55 %) |
| The energy holding each mark | ln(g/f) | 3.07 thermal kicks |
| The share of each ATP that ends up as hold | ln(g/f) / M | 0.146 (measured 0.147) |

Change M and every line of the table changes with it. That is why the gauge has a fixed reference point that no group of control samples sets. The floor is the left end of every gauge: readings to the left of 1 move toward it, toward fewer errors and a more faithful record, and no reading can pass it. The right end is the ceiling, where every identity site sits at equal odds.

![A controlled close: the ramped RC charge](figures/iam_ill_controlledclose.png)

<sub>**A controlled close.** The same equation as charging a capacitor through a resistor: switch on suddenly and half the energy burns, ramp up slowly and almost all is kept. The cell's restore runs on that ramp, at x = 2M.</sub>


### What M is not

**It is not metabolism or a metabolic rate.** Basal metabolic rate is a flow: energy per unit time, which rises with exercise and falls with rest. M is energy divided by energy, with no time in it. A cell frozen at one instant would still have M = 20.94. Metabolism is how fast fuel is burned; M is how far above the noise each unit of ordering work stands. Metabolism is a river's flow rate; M is the river's depth relative to the rocks. The tell is the units: metabolism has *per day* in it, and M has no time in it at all.

**It is not a difference.** M does not mean "20.94 more than the noise". It means 20.94 *times* the noise. As a ratio it compares directly across systems of any size and at any temperature; a difference in joules would not.

**It is not the hold odds, 21.45.** A second number close to M appears in every derivation: g/f = 21.45, the number of times a lost mark is restored for each time it is lost. It is computed from M (the slow-write rule at W = 2M), and for large M it sits almost exactly half a unit above it (g/f ≈ M + ½), which is why the two look alike. M is the margin of one ATP over the noise; 21.45 is what that margin buys at a maintained site.

**It is not a count of ATP molecules or a currency.** M does not say how many ATPs a cell spends, or how much a mark costs in ATP. It is the size of one ATP's energy expressed in units of thermal noise.

**It is not the textbook standard free energy of ATP.** The standard value, about −30.5 kJ/mol, applies at 1 M concentrations that no cell has. Inside a cell, ATP, ADP and phosphate are held far from equilibrium, and the measured free energy is roughly 50 to 60 kJ/mol. Using the standard value would give M ≈ 11.8 and every prediction would be wrong.

**It is not a count of bits.** M is measured in thermal kicks (k<sub>B</sub>T), not in Landauer bits (k<sub>B</sub>T ln 2). In bits, one ATP is worth 30.2 settlings of a binary record at the minimum cost.

**It does not change with how the energy is counted.** ΔG<sub>ATP</sub>/RT per mole and ΔG<sub>ATP</sub>/k<sub>B</sub>T per molecule are the same number, because the units cancel either way.

**It is not a reading of the sample.** M does not change when a cell drifts toward disease or age. Every human cell keeps the same M. What IAMCell measures is how far a cell's record sits from the state M fixes for it, on the gauge between the floor and the ceiling.

**It is not tuned.** No value of M was chosen to make the readings come out right. It is fixed by two measured quantities before any sample is read.

### How well M is known

Body temperature is known to a fraction of a percent. The in-cell free energy of ATP varies between tissues and conditions; the measured band of 53.5 to 61.7 kJ/mol corresponds to M between 20.75 and 23.93. IAMCell uses 54 kJ/mol (Nelson and Cox, *Lehninger Principles of Biochemistry*).

### The same ratio outside the cell

![The Double Helix Nebula, seen in infrared by Spitzer](figures/photo_double_helix_nebula.jpg)

<sub>**A double helix in the sky.** The Double Helix Nebula near the heart of the Milky Way, about 25,000 light-years away, seen in infrared by Spitzer: the same shape the cell writes its record on.</sub>

<sub><sub>Image: NASA/JPL-Caltech/M. Morris (UCLA).</sub></sub>


The ratio is not specific to biology. Any system that keeps a record against thermal noise has an M: the energy it spends on one ordering act divided by the thermal energy at its own temperature.

| System | What it spends to keep order | What it is measured against |
|---|---|---|
| A living cell | the free energy of one ATP | the thermal energy at 37 °C |
| A computer chip | the switching energy of one bit | the thermal energy at the chip's temperature, with Landauer's minimum of k<sub>B</sub>T ln 2 per bit |
| A quantum processor | the energy of one operation | the thermal energy near absolute zero: it is chilled to shrink the denominator so its fragile states survive |

Landauer's principle (1961), that settling one bit of a record has a minimum energy cost set by temperature, is established physics and is used every day in chip design. IAMCell evaluates M once, for the human cell, and everything IAMCell computes follows from that value.

## 5. The nine equations of state

An equation of state says how a system must behave given its basic conditions. For a gas, it links pressure, volume and temperature. For the methylome, IAM's Law gives nine:

| # | Equation of state | Value | What it tells you |
|---|---|---|---|
| 1 | **M** | 20.94 | The energy of one ATP divided by the thermal energy at body temperature: how far the cell's ordering work stands above the noise (section 4). |
| 2 | **The floor** | about 1 error in a billion | The best a record could ever be kept with one ATP: the left end of every gauge. |
| 3 | **The hold** | 95.55 % | What a maintained spot must read in any healthy cell: tags slip about 4.45 % of the time and are put back about 21.5 times per loss. |
| 4 | **The price of fidelity** | 3.07 thermal kicks per tag | The energy holding each tag: 14.6 % of every ATP becomes fidelity, the rest leaves as heat. |
| 5 | **The neighborhood** | 1/e = 0.368 | Every spot gets its own expected level from how loosely held its surroundings are, and loosely held regions begin at a constant, not at a threshold someone chose. |
| 6 | **The unmethylated side** | about 1 stray tag in 59 | Why the spots that should stay clear do stay clear, and how often a stray tag should appear. |
| 7 | **The ceiling** | equal odds (50 %) | The right end of every gauge: a record so overwritten it no longer says which cell it belongs to. |
| 8 | **The person** | one sixth | The share of person-to-person difference that is your own, set by the double helix. It cancels when you're compared with yourself, so changes over time are judged on a narrower range. |
| 9 | **The restore balance** | 0.349, between 1/3 and 2/3 | One number for where the cell's repair loop stands, from every loss restored (1/3) to equal odds (2/3). Its form is the same as the Koide formula of particle physics. |

Each one is derived in full, with a script that recomputes it, in the repository's reference scale.

![Datasheet: the human methylome](figures/iam_ill_datasheet.png)

<sub>**Datasheet: the human methylome.** The methylome read as a memory chip, with its pins and its ratings. Every row says whether it is counted, measured, established or derived.</sub>


## 6. Comparing versus measuring: the thermometer

Picture checking for a fever without a thermometer. All you can do is touch foreheads and compare. Is this one warmer than the others? It depends on whose foreheads you picked.

That is how methylation research works today: a sample is compared with controls, and there is no fixed zero and no fixed scale. IAMCell is the **thermometer**. The marks on its scale come from physics:

```
   floor ............... 1, a well-kept record ............... ceiling
   the least error one                                   every identity spot
   ATP can buy                                          at equal odds
        <---- more fidelity          |          less fidelity ---->
```

A single sample gets a reading: how far it sits from 1 and how far from the ceiling, with its uncertainty. That shift from comparing to measuring is a new field, the **physical metrology of the methylome**: the same science that defines the meter and the kilogram, applied to the cell's record.

**Reading the gauge.** The scale doesn't say "good" or "bad." It says how the record is being run.
- **Near 1:** a record kept the way physics says a healthy cell keeps it.
- **To the left:** fewer errors, more fidelity, toward the floor.
- **To the right:** less fidelity, more disorder, toward the ceiling. Tumors and cancer cells sit here. They don't fall apart; they write more, filling their record while keeping their identity.

![Regulation against disturbance](figures/iam_ill_regulation.png)

<sub>**Regulation against disturbance.** With the cell's supply, nearly every point on the board stays on schedule. Without it, every point drifts to equal odds and the record says nothing at all.</sub>


## 7. What changes for the field

Methylation research has leaned on statistics for good reasons. Measuring the record destroys it, so each sample is one frozen snapshot. Most samples grind many cell types together. A single cell yields very little to read. And the cell's own machinery is noisy, so even identical cells differ.

Those limits stay. What changes is what a reading is compared against:

| The challenge | Until now | With IAM's Law |
|---|---|---|
| One frozen snapshot | Compared with other people's snapshots | Placed on a fixed scale; the same person can be read again against themselves |
| A mixture of cells | Unmixed against references, then compared with controls | The Deconvolver finds each cell type, and each one is measured on the law |
| Sparse data | Missing spots guessed from other data | Every spot has an expected level from physics |
| Noisy machinery | The spread described after the fact | The spread predicted: its center and width follow from ATP and temperature |

The field found, correctly, that the methylome is a probability distribution. IAM's Law says **which** distribution. The statistics turn out to be physics.

![One program, many machines](figures/iam_ill_samegenome.png)

<sub>**One program, many machines.** Every cell carries the same genome; its methylation pattern decides which cell it becomes. In blood, the Deconvolver reads which cells sent their DNA, and the law reads how well each one held its code.</sub>


## 8. Running a cell is like running a power grid

![One law, two circuits](figures/iam_panel_twocircuits.png)

<sub>**One law, two circuits.** A powered memory cell and the methylome, part by part: supply, regulator, stored charge, leakage, meter. And what a grid operator would check, including a brownout.</sub>


A power grid and a cell solve the same problem: keep a system running steadily, all the time, while losses happen everywhere and have to be made up as they occur.

| Power grid | In volts | Your cell |
|---|---|---|
| Background electrical noise | 26.7 mV | The thermal jiggle at body temperature |
| The supply voltage | 0.56 V | One ATP |
| How far the signal sits above the noise | 82 mV | How firmly each tag is held |
| Line losses as heat | 85 % | The share of each ATP released as heat |

An operator watches a grid against its ratings, not against the neighbor's grid. IAMCell watches a cell's record the same way: against its physical ratings, not against a control group.

![IAMCell in grid language](figures/iam_ill_gridtable.png)

<sub>**IAMCell in grid language.** Every instrument said the way a power system operator would say it, each marked as the same equation or an analogy.</sub>


## 9. What this makes possible

**One sample, read on its own.** No control group to choose, so the answer doesn't move with the controls.

**Every laboratory on one scale.** Each laboratory is calibrated by a single measured number, once, so sequencing and arrays, one hospital and another, meet on the same physical scale.

**Every cell in a blood draw.** Cells all over the body shed DNA into the blood. IAMCell sorts it by cell type and measures each one on the law, including cell types for which no reference group exists anywhere. A change in one organ can show up in a routine draw.

**Direction, not just "abnormal."** A reading says less fidelity or more, how far from 1 and how far from the ceiling.

**One person over time.** Because a person's own share cancels against themselves, changes are judged on a narrower range than comparisons between people. That suits following a treatment, or watching for a return.

**Energy you can compute.** Fidelity gets a price in energy and efficiency, so the methylome connects directly to metabolism.

**A new lens for cancer research.** Altered methylation turns up in nearly every cancer studied, and until now every finding has been a comparison: tumor against normal tissue, one cohort against another. A physical scale changes the question. A tumor's record lands on the same gauge as a healthy cell's, in absolute terms. A blood draw shows which tissues are shedding DNA and how well each one is holding its code. And one person can be followed against their own earlier reading, through treatment and after it. Fidelity becomes something you can measure, price in energy and track over time: exactly what a field needs to turn a pattern into a mechanism.

**Questions nobody has asked yet.** Every new measuring instrument, from the microscope to the telescope, showed things its builders never imagined.

## 10. What IAMCell is made of

IAMCell is one instrument: a single program, called the chain, run from one button. It has four parts, and each part has its own permanent public record so anyone can cite it, download it and check it:

1. **The atlases (the maps).** The **sequencing atlas v3** covers 74 cell types at all 28 million spots, built mostly on the open data of Loyfer and colleagues (Nature, 2023). At every spot it adds the level IAM's Law says that spot should read. The **array atlas v2.1** does the same for Illumina methylation arrays.
2. **The reference scale (the ruler).** The physics as a small program: the nine equations of state, computed from ATP and temperature.
3. **The Deconvolution Suite (the sorter).** Works out which cell types a sample's DNA came from, and how much from each, with a margin of error on every share.
4. **The Fidelity Suite (the readings).** One sample in; out comes a reading for the whole sample and for every cell type found in it, each with its uncertainty.

The chain uses all four parts together on every sample. Its code lives whole in one folder of the repository, `IAMCell_Instrument`; the four part folders are guides that point into it and hold no second copy.

**What it reads:** Illumina methylation arrays (450K, EPIC, EPIC v2) and bisulfite or enzymatic (EM-seq) sequencing, including RRBS and cell-free DNA from blood plasma. Over the past year it has been built and tested on public data from many laboratories: purified cell types and tissues, whole blood, tumors with matched normal tissue, plasma, and cells whose maintenance machinery was blocked by a drug.

## 11. Where it comes from

![The star-forming region Messier 78, seen by Euclid](figures/photo_euclid_m78_banner.jpg)

<sub>**From the sky to the cell.** The tools that pull faint signals out of a noisy sky, equal-area pixels, split-half noise maps, masks, now read the methylome.</sub>

<sub><sub>Messier 78: ESA/Euclid/Euclid Consortium/NASA, image processing by J.-C. Cuillandre (CEA Paris-Saclay), G. Anselmi, CC BY-SA 3.0 IGO; cropped.</sub></sub>


IAMCell stands on others' work and credits it gladly. From **methylation research**: the atlas measurements, the chemistry for reading tags, and sorting a mixed sample against reference cell types. From **cosmology**: the tools built to pull a faint signal out of a noisy sky, such as dividing a sphere into equal pixels, split-half noise maps, masks and end-to-end simulations. From **electrical engineering and metrology**: supply, losses, ratings, and the rule that every number carries its uncertainty.

**What's new here:** IAM's Law and its nine equations of state; a fixed scale with a floor, a reference point and a ceiling; the law's level at every spot of the atlas; reading one sample without controls; measuring each cell type found in blood on the law; and one calibration number per laboratory.

![The twisting pair: Ningishzida's staff, Moses' bronze serpent and the DNA double helix](figures/iam_ill_serpentstaff.png)

<sub>**The twisting pair.** A coil around an upright, carried across four thousand years: Ningishzida's serpent staff from Mesopotamia, Moses and the bronze serpent, and the methylated DNA double helix that IAMCell reads today.</sub>


## 12. Where to go next

- **The book**, *IAM's Law and Order*, for the full physics: https://hmahaffeyges.github.io/IAM-Validation/read/
- **The reference scale** (folder 2) for the equations of state and the scripts that recompute them.
- **The Instrument Handbook** (folder 5) for every instrument, what it reads and how far to trust it.
- **The Fidelity Suite** (folder 4) to run a sample yourself.

Everything is open: the law, the code and the data. Read it, run it, try to break it.

---

### A few words

- **CpG:** a spot on the DNA where C is followed by G; where the tags sit.
- **Methylome:** the full set of tags on a cell's DNA.
- **ATP:** the energy molecule every cell runs on; IAM's Law's ATP.
- **Equation of state:** a law that says how a system must behave given its basic conditions.
- **Deconvolution:** working out which cell types a mixed sample came from.
- **Metrology:** the science of measurement.

![A view through a light microscope](figures/photo_microscope.jpg)

<sub>**Look for yourself.** Every number here can be checked, every line of code run.</sub>

<sub><sub>Photo: Heath W. Mahaffey.</sub></sub>

[IAMCell Documents](README.md) · [Glossary](GLOSSARY.md) · [Back to IAMCell](../README.md)
