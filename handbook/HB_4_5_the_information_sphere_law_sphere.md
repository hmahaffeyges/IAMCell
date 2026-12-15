[Contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


<a id="sec-sphere"></a>
## 4.5 The Information Sphere (Law Sphere)

How far the sample's whole methylation state sits from the law's predicted state, and how much energy it holds: performance.

| Row | Question | Basis |
|---|---|---|
| [Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)](#row-f01) | How far does the sample's observed per-unit methylated/unmethylated read distribution sit, in information-geometric angle, from the distribution expected at this sample's sequencing depth, relative to the rms angle that depth-driven sampling noise alone would produce? | STATISTICS |
| [Regions changed on the information sphere](#row-f02) | How many methylation regions — contiguous groups of CpG sites — show a departure from reference that exceeds what sampling chance alone would produce? | DERIVED |
| [Angle to the law's predicted state, and its alarm over the counting floor](#row-f03) | At each CpG, how far does the observed methylated-versus-unmethylated split sit, in angular distance, from the split IAM's Law predicts for that CpG's domain, and has that distance crossed the angle set by the counting floor? | DERIVED |
| [State fidelity to the law (cos^2)](#row-f04) | How closely does a CpG site's held-versus-stray methylation split match the split IAM's Law predicts for that domain's looseness, expressed as a squared overlap between the two distributions? | DERIVED |
| [Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)](#row-f05) | How much of the sample's methylation state overlaps the state IAM's Law predicts, on a 0 to 1 scale? | DERIVED |
| [Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)](#row-f06) | How far, as an angle on the space of methylation-state probabilities, does a cell's measured CpG methylation state sit from the measured reference atlas, and separately, how far does the law's predicted reference state sit from that same measured atlas? | MEASURED |
| [Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)](#row-f07) | What is the characteristic balance between the methylated (held) mass and the lost (unmethylated/demethylated) mass of the record, read at the single-CpG level, at the level of a tissue-specific job, and for the whole methylome? | DERIVED |
| [Law Sphere readings per tissue family (Jobs)](#row-f08) | When every Law Sphere reading is recomputed on each tissue family's own layout, what does the full panel look like across all 14 tissue families? | DERIVED |
| [Distance between methylation states (Fisher-Rao, Bhattacharyya)](#row-t12) | How far is the sample's methylation state from the law's predicted state? | DERIVED |
| [Methylation entropy (Shannon entropy)](#row-t16) | How mixed are the methylation states at identity CpGs? | DERIVED |
| [Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)](#row-v01) | What share of CpG pairs carry no, one or two methyl tags? | open |
| [Suddenness by region (where restores come in bursts rather than steadily)](#row-v02) | Where in the genome are restores sudden rather than slow? | open |
| [Copy-timing lag layer (the extra loss while the new strand waits for its marks)](#row-v03) | How much maintenance error comes from the lag after DNA copying? | open |
| [Coin size by cell type (ATP free energy per type)](#row-v04) | Does a cell type run on a different coin size? | open |
| [Methyl-donor pressure (SAM/SAH) by tissue](#row-v05) | Does the methyl donor's pressure differ by tissue enough to move the hold? | open |

<a id="row-f01"></a>
### Methylation-pattern distance from the depth-matched reference (Fisher-Rao distance, Rao 1945)

**Basis:** STATISTICS

**Read against.** MEASURED (atlas): angle to the old atlas's measured levels over its counting floor; the law's version is [Angle to the law's predicted state, and its alarm over the counting floor](#row-f03) (angle to the law's predicted state), which replaces it on the branch

**Question.** How far does the sample's observed per-unit methylated/unmethylated read distribution sit, in information-geometric angle, from the distribution expected at this sample's sequencing depth, relative to the rms angle that depth-driven sampling noise alone would produce?

**Purpose.** Asks whether the spread of methylated-versus-unmethylated read counts across units departs from the depth-matched expectation by more than sequencing noise allows, using an information-geometric angle.

**Equation.** `theta = arccos sum_i sqrt(p_i q_i) (Fisher-Rao), rms over units, over its expected value at this depth`

**What it does.** This asks whether the spread of a sample's methylated-versus-unmethylated read counts across CpGs or bins departs from the expected reference distribution by more than ordinary coverage noise would allow at that depth. It uses an information-geometry angle (Fisher-Rao/Hellinger-type distance) between the observed read-fraction vector and the depth-matched expectation, then compares the pooled rms angle to the rms expected from sampling noise alone. A ratio near one says the dispersion seen across units is consistent with coverage/read-depth noise in the bisulfite sequencing itself; a ratio above one flags units whose divergence from the reference distribution exceeds what shallow-depth sampling would explain, which can point to real methylation heterogeneity (epipolymorphism) rather than counting noise.

**IAM's Law used.** none: this is an information-geometry distance (Fisher-Rao/Rao angle) between an observed read-count distribution and a depth-matched statistical expectation; it calls no IAM's Law piece (no M, EPS_LAW, Q_CELL, or LND functions) and the row itself is flagged 'not the law: geometry'.

**How it works.** stage_info_sphere.sample_reading places one sample on the information sphere, a frozen layout of sites built from a reference matrix of cell types (each site a unit vector of square-root levels). When the sample's levels b and its expected levels e are given at the sphere's sites, it computes at each measured site the Fisher-Rao (Bhattacharyya) angle theta = arccos(sqrt(b e) + sqrt((1 - b)(1 - e))), and reports the root mean square and median over sites. counting_floor gives each site's expected squared angle for a sample read n times at level e, summed exactly over every binomial outcome (1/(4n) above 200 reads), and the reading fisher_rao_over_expected is the measured rms over the expected rms: about 1 when the sample differs from its expectation only by counting. run_sample.py supplies e and the floors from the address globe's site-by-site expectation.

**Why it is built this way.** The Fisher-Rao angle is the natural distance between two probability states: it is the geodesic on the sphere of square-root probabilities, and it does not depend on how the level is parametrized, so a change near 0 or 1 and a change near 1/2 are weighed by how distinguishable they are. Dividing by the exact counting floor at the sample's own depth makes the reading comparable across depths, since a shallow sample has a larger angle from counting alone. The exact binomial sum is used because at a few reads per site the large-depth value 1/(4n) is too small by up to a third.

**How it was tested.** W_RETIRED in wire_checks_decisions.py requires that the one-button full chain no longer sets the information sphere. The law-based angle on the Law Sphere (a separate reading) is checked by W3 in wire_checks.py, which requires the alarm to sit at its counting floor on a sample drawn on the law. A suitable check would plant a sample at its expectation at several depths and require fisher_rao_over_expected within its standard error of 1 at each depth, then plant a known shift and require the angle the shift implies, at k = 2.

**How to change or replicate it.** The layout is frozen by stage_info_sphere.save_layout from a reference matrix; rebuilding it needs run_sample.py --build info-sphere. The angle, the floor's binomial cap and the summary are in stage_info_sphere.sample_reading and counting_floor; the expectation e comes from run_sample.py's globe block. Re-run run_sample.py with the information sphere option and add a planted check that plants a sample at its expectation and requires the reading to be 1 within its standard error.

**What is new against the field.** The Fisher-Rao distance (Rao 1945) and information geometry are established methods; no prior use in DNA methylation has been identified (information geometry has been applied to single-cell expression). This row reads one sample's distance from its expected state as a Fisher-Rao angle, over its exact counting floor at the sample's own depth, via info_sphere.fisher_rao_over_expected and rms in run_sample.py. The expectation is taken from the measured reference; the angle to the law's predicted state, computed from constants in stage_law_constants.py, is read separately.

**In power-system terms.** *displacement angle from the true power factor, against metering noise* (same equation). The true power factor is the cosine of the angle between two waveforms taken as vectors; its arccos is the displacement angle. The Fisher-Rao angle is the arccos of the same cosine between the square-root state vectors of the sample and the law's expected state at the sample's depth, read against what counting noise gives.

**Other inputs.** p_i and q_i come from per-sample, per-unit methylated/unmethylated read counts at the observed sequencing depth (platform: sequencing, route: counts, decoder run_sample.py, 24 entries); theta_rms_expected(depth) is the sampling-noise rms predicted from that same depth model; none of these are law-module constants or functions.

**In the chain.** [run_sample.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/MethylPhys_Interface/run_sample.py)

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Angle to the atlas (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-atlas); [Angle to the atlas (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms); [Counting floor angle (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-floor-rms).

**Credit.** Fisher-Rao / Rao distance, information geometry: C. R. Rao, 'Information and accuracy attainable in the estimation of statistical parameters,' Bulletin of the Calcutta Mathematical Society, 1945.

**Beware.** The expected angle depends on the depth model, so uneven coverage across units must be modeled correctly; the reference here is depth-matched, not the law (the law's angle is a separate reading).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f02"></a>
### Regions changed on the information sphere

**Basis:** DERIVED

**Read against.** DERIVED: regions' departures from the law's level, judged by the operating range (metering plus person-to-person width)

**Question.** How many methylation regions — contiguous groups of CpG sites — show a departure from reference that exceeds what sampling chance alone would produce?

**Purpose.** Counts how many methylation regions depart from the expected state by more than counting alone gives, saying how many places moved before each is scored on the law.

**Equation.** `regions whose departure exceeds the counting floor`

**What it does.** Counts the regions (groups of Law Sphere units) whose departure from the expected state is larger than counting alone would give. It says how many places moved, before each is scored on the law.

**IAM's Law used.** none: this is a statistical detection count (DMR calling against a false-discovery-controlled chance floor), not a reading of M, EPS_LAW, or any LND/E function; it only identifies which regions changed so they can be handed to the law sphere for scoring afterward

**How it works.** Reads, for each region of the atlas (the family of cell types in which a pixel departs most from its own level), whether the region's maintenance error rate has left its operating range. The Law Sphere first sums the sample's per-CpG counts into pixels (each CpG island one pixel; outside islands, 50 consecutive CpGs) and, per region, divides the isolated losses counted on held molecules by their exact expectation under the law in the sample's own cell shares, on the atlas laboratory's term (law pieces A_CONTROL_FREE, EPS_LAB, EPS_LAW). The region reader (stage_globe_v3.regions) takes that rate h and its standard error, reads ln h, and calls the region changed when |ln h| exceeds OPERATING_HALFWIDTH(se/h, SD_PERSON_LN_HELD), the k = 2 range built from counting and the person-to-person width. Output: regions read, regions changed, and for each its rate, reading in ln, half-width and direction (right: more writing; left: less writing). Resolution: region, summed over its pixels; one sample.

**Why it is built this way.** The law fixes the point each region should read: 1, the maintenance error rate at the law's steady-state maintenance error (EPS_LAW, derived from M through the slow-write rule). A region is therefore judged against physics, not against other samples. The half-width combines two terms because a region can move for two reasons that are not a change of the cell: counting noise at the sample's depth, and the ordinary spread between persons (SD_PERSON_LN_HELD, measured once over purified libraries). Reading in ln makes the range symmetric in ratio, so a doubling right and a halving left are judged alike. Counting the regions that moved, before scoring each, tells the reader whether a departure is confined to one tissue family or spread over many; without the person term, ordinary person-to-person variation would be called change.

**How it was tested.** W_GLOBE part (d) in wire_checks_sphere_globe.py tests three planted regions with known rates of 1.0, 1.5, and 0.6, standard error 0.005, which must read as unchanged, changed to the right, and changed to the left respectively. The rate each region carries is checked upstream by W3 and W_EXACT in wire_checks.py, where molecules drawn on the law read a maintenance error rate of 1 against the counter's exact expectation. No planted check yet covers a whole sample with a region-specific plant passed through the counter and the region reader together.

**How to change or replicate it.** The person width is the law module input SD_PERSON_LN_HELD and the coverage factor sits inside OPERATING_HALFWIDTH; both are set in stage_law_constants.py, computed from the law's measured inputs. The region assignment comes from the atlas v3 sites layer (tier1/sites, column region) and its names from tier0/dictionary.json; a new region map means a new atlas release. The reader itself is stage_globe_v3.regions. After any change, rerun wire_checks_sphere_globe.py (W_GLOBE) and wire_checks.py (W3, W_EXACT), then the sample.

**What is new against the field.** The field reports tissue-of-origin or region-level methylation differences between case and control groups; a region changes only relative to the chosen controls. Here each region of one sample is read against the law's own maintenance error rate, with a stated operating range from counting and a measured person width, and its direction is read on the gauge (more or less writing). No planted check yet covers a per-tissue-family maintenance error rate read against a physical reference point. The region map itself (the family where a pixel departs most) is an address, not a score.

**In power-system terms.** *alarm count: sections off their expected state beyond metering tolerance* (same job). The operator counts how many sections sit off their expected state by more than the meters' tolerance. The count of regions departing beyond the counting floor says how many places moved before each is scored on the law.

**Other inputs.** decoder run_sample.py (24 entries); route = counts; platform = sequencing (bisulfite sequencing read counts feeding the caller); chain_key info_sphere.territories_changed

**What it produces.** [The Globe: where on the genome the sample departs from the law](HB_6_everything_iamcell_reports.md#res-globe); [Maintenance by region](HB_6_everything_iamcell_reports.md#res-globe-regions); [Each region's angle over its floor](HB_6_everything_iamcell_reports.md#res-globe-regions-regions); [Regions changed](HB_6_everything_iamcell_reports.md#res-globe-regions-regions-changed).

**Beware.** At low depth the counting allowance is wide and few regions can clear it; array data leave PMD and off-array regions unread.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f03"></a>
### Angle to the law's predicted state, and its alarm over the counting floor

**Basis:** DERIVED

**Read against.** DERIVED: alarm compares to counting-FLOOR angle, both law-module pieces.

**Question.** At each CpG, how far does the observed methylated-versus-unmethylated split sit, in angular distance, from the split IAM's Law predicts for that CpG's domain, and has that distance crossed the angle set by the counting floor?

**Purpose.** Measures the angle between each unit's methylated/unmethylated split and the split IAM's Law predicts there, and an alarm dividing it by the angle counting alone gives: about 1 is on the law within counting noise, above 1 is a real departure to re-check.

**Equation.** `theta_law (Fisher-Rao angle to the law's expected state); alarm = theta_law / theta_counting floor`

**What it does.** The angle between the sample's methylated/unmethylated split in each unit and the split the law predicts there (from the atlas v3 law level, at the sample's own cell shares), combined over units (root mean square). The alarm divides it by the angle counting alone would give at the sample's depth: about 1 means the sample sits on the law within counting noise; above 1 means a real departure. Fisher-Rao angle (Rao 1945).

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** At each Law Sphere pixel with at least 20 calls, the reader (stage_law_sphere.reading_v3) forms the sample's methylated share b from both read halves and the law's expected level e for that pixel in the sample's own cell shares (stage_law_sphere.expect_v3: each share cell's atlas v3 law level, held CpGs at the per-call level 1 - q with q = EPS_LAB(eps), weighted by the sample's own calls). The angle is the Fisher-Rao angle between the two-outcome distributions (b, 1 - b) and (e, 1 - e): theta = arccos(sqrt(b e) + sqrt((1 - b)(1 - e))). The alarm divides theta by the angle counting alone gives at that depth: the expected squared angle summed exactly over every binomial outcome up to 200 calls, 1/(4n) above (stage_info_sphere.counting_floor). Per pixel, per region and for the whole sample, the reader prints the root-mean-square angle, the root-mean-square floor and their ratio (alarm_law).

**Why it is built this way.** The angle is the natural distance between probability states: it is the same for a shift near 0, near 1 or near the coin flip once counting is accounted for, unlike a difference in beta value, which compresses near the ends where held and unmethylated CpGs live. The reference is the law's predicted state, built from the law's levels (EPS_LAW, the stray level, EPS_LAB for the laboratory term) in the sample's own shares, so no control sample is needed. Dividing by the counting floor turns the angle into a reading with a stated zero: about 1 means the sample sits on the law within counting at its depth; above 1 is a real departure. The exact floor is used at low depth because the large-depth form 1/(4n) is too small by up to a third at a few reads.

**How it was tested.** W3 in wire_checks.py checks the pixel sums, each pixel's expected level, and the steady-state maintenance error against brute force, along with the alarm at its floor on a sample drawn on the law. W_SPHERE (wire_checks_sphere_globe.py) checks the angle readings on a synthetic two-chromosome atlas v3. No planted check yet covers a known angular departure read back as a stated alarm value: a change to this step's code would not make any check fail, so its output rests on code review and on the upstream checks named here until a planted check with a known answer is written. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** The expected point comes from the atlas v3 law_level layer and the sample's shares (expect_v3); the laboratory term is the law input ATLAS_TERM_LAW, computed in stage_law_constants.py from the law's measured inputs. The minimum calls per pixel is MIN_CALLS in stage_law_sphere.py; the floor's exact-sum cap is the cap argument of stage_info_sphere.counting_floor. Rerun W3 and W_SPHERE after any change. Every law number and law function the stage uses is read by name from stage_law_constants.py; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never edited in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** The field compares beta values or M-values between groups and has no stated zero for one sample. The Fisher-Rao angle (Rao 1945) is standard information geometry and has been applied to single-cell gene expression, but no prior use in DNA methylation is known. New here: one sample's angle to the state the law predicts for its own cell mix, divided by the angle counting alone would give at its depth, so the reading has a physical zero and a counting scale.

**In power-system terms.** *bad-data test: residual over measurement noise; bus angle against the reference* (analogy; no counterpart). Angle to the law divided by its counting floor; 1 = consistent with the model at this metering accuracy. The phase angle between the sample and the law's state: 0 means exactly in phase. The primer reads the cosine of this angle as the Law Sphere's power factor, as an analogy with the angle between voltage and current. No primer entry describes a stage-ran status flag. The Law Sphere as a whole is compared (in its instrument record) to a state estimator with bad-data detection.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Alarm over the counting floor (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-alarm-law); [Angle to the law (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law); [Alarm over the counting floor](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-alarm-law); [Angle to the law (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-rms); [Counting floor angle (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-floor-rms).

**Credit.** Fisher-Rao angle (information-geometry distance between probability distributions): C. R. Rao, 1945, 'Information and accuracy attainable in the estimation of statistical parameters,' Bulletin of the Calcutta Mathematical Society.

**Beware.** The counting angle grows at low depth, so shallow samples can only show large departures; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged); the predicted split uses the sample's own cell shares, so a cell type missing from the atlas biases it.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f04"></a>
### State fidelity to the law (cos^2)

**Basis:** DERIVED

**Read against.** DERIVED: Compared to IAM's Law-predicted split via EPS_LAW/E_HOLD/FLOOR/A_CONTROL_FREE, not raw control comparison.

**Question.** How closely does a CpG site's held-versus-stray methylation split match the split IAM's Law predicts for that domain's looseness, expressed as a squared overlap between the two distributions?

**Purpose.** Gives state fidelity to the law, the squared overlap between a CpG's held-versus-stray split and the split IAM's Law predicts at that domain's looseness, so movement toward more writing shows before bulk entropy summaries move.

**Equation.** `F = cos^2 theta_law`

**What it does.** This score checks whether a CpG's actual balance of maintenance-held methylation versus stray, de novo-style writing sits on the curve IAM's Law predicts for that domain's looseness in the atlas, rather than just comparing raw methylation fractions. The comparison is made the way physicists compare two quantum states' overlap, cos^2 of the angle between the two probability vectors (quantum state fidelity, credit Jozsa 1994; equivalently the Bhattacharyya/Hellinger affinity, credit Bhattacharyya 1943), repurposed here for held-versus-stray CpG splits instead of wavefunctions. A high value means the site's held/stray balance tracks the law; a falling value flags sites moving toward more writing (right of the reference point) before that departure shows up in bulk methylation entropy or epipolymorphism summaries.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** Uses the same per-pixel angle as the angle-to-the-law reading: at each Law Sphere pixel with at least 20 calls, theta between the sample's methylated share b and the law's expected level e in the sample's own cell shares (stage_law_sphere.expect_v3 and reading_v3). The fidelity layer is cos^2 theta per pixel. For a region or the whole sample, the reader reports cos^2 of the root-mean-square angle (summ in reading_v3), not the mean of the per-pixel values. Inputs: the sample's per-pixel methylated and total calls from both read halves; the atlas v3 law levels of the share cells (held CpGs at the per-call level with the laboratory term, EPS_LAB). Output: law_sphere.whole.fidelity_law and the same per region; resolution pixel, region, sample. Law pieces: EPS_LAW and EPS_LAB through the atlas law levels, CEILING_EPS implicitly as the point of greatest entropy.

**Why it is built this way.** cos^2 of the Fisher-Rao angle between two distributions is the squared Bhattacharyya overlap, the classical form of the fidelity between two states. It runs from 1 (the sample's state is the law's) toward 0, so it states how much of the sample's state the law accounts for, on a fixed scale with no control group. It is printed beside the angle and the alarm because a reader may prefer a 0-to-1 number; it carries no information beyond the angle. The whole-sample value is taken from the root-mean-square angle so that the three readings (angle, power factor, fidelity) agree with one another exactly.

**How it was tested.** Through the angle: W3 (wire_checks.py) checks the expected level per pixel against brute force and the alarm at its floor on a sample drawn on the law; W_SPHERE checks the sphere's angle readings on a synthetic atlas. No planted check yet covers this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is added. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**How to change or replicate it.** Same inputs as the angle to the law: the atlas v3 law_level layer, the sample's shares, ATLAS_TERM_LAW. The aggregation rule (cos^2 of the rms angle) is in summ inside stage_law_sphere.reading_v3. Rerun W3 and W_SPHERE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Quantum state fidelity (Jozsa 1994) and the Bhattacharyya coefficient (1943) are established measures. The field measures read-level disorder and group differences, but no planted check yet covers a fidelity to a predicted methylation state. New: the overlap (cos^2) of one sample's state with the state predicted for its own cell mix, using a physical reference rather than a control group.

**In power-system terms.** *power-factor squared* (analogy). Same mathematics, different quantities: the square of the cosine of the angle between the sample's state and the law's state, as the power factor is the cosine of the angle between voltage and current.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Coins per restore (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-coins-per-restore); [State fidelity to the law (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-fidelity-law); [Kicks held (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-kicks-held); [Efficiency phi (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-phi); [State fidelity to the law](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-fidelity-law).

**Credit.** Quantum state fidelity (Jozsa, 1994); equivalent to the Bhattacharyya coefficient / Hellinger affinity (Bhattacharyya, 1943)

**Beware.** Stray calls are rare, so depth and non-conversion drive the held-versus-stray split; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f05"></a>
### Overlap with the law's predicted state (power factor; Bhattacharyya coefficient)

**Basis:** DERIVED

**Read against.** DERIVED: Compares sample's state to law's predicted state via EPS_LAW/FLOOR/A_CONTROL_FREE law pieces.

**Question.** How much of the sample's methylation state overlaps the state IAM's Law predicts, on a 0 to 1 scale?

**Purpose.** Gives the overlap (0 to 1) between the sample's methylation state and the state IAM's Law predicts, read like a power factor: the share of the sample's state in phase with the law.

**Equation.** `PF = cos theta_law (Bhattacharyya coefficient)`

**What it does.** cos theta_law: 1 when the sample's state and the law's predicted state coincide, lower as they separate. Read like a power factor: the share of the sample's state that is in phase with the law. Bhattacharyya (1943).

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The same angle as the angle-to-the-law reading, reported as its cosine. At each Law Sphere pixel with at least 20 calls, stage_law_sphere.reading_v3 computes theta between the sample's methylated share b and the law's expected level e in the sample's own cell shares (expect_v3), and the power_factor layer is cos theta. For each region and for the whole sample, summ reports cos of the root-mean-square angle. cos theta between two two-outcome distributions is the Bhattacharyya coefficient sqrt(b e) + sqrt((1 - b)(1 - e)). Output: law_sphere.whole.power_factor, per region and per pixel; resolution pixel, region, sample. Law pieces through the expected point: the atlas law levels built on EPS_LAW, the stray level, and EPS_LAB.

**Why it is built this way.** The power factor reads as the share of the sample's state that is in phase with the law's predicted state: 1 when they coincide, lower as they separate. It is the square root of the fidelity and the cosine of the angle, so the three readings are one quantity on three scales; engineers and physicists each recognize one of them. Using the rms angle for the summary keeps the three exactly consistent with each other. The reference is the law's predicted state, so the number has a fixed meaning for any one sample without controls.

**How it was tested.** Through the angle: W3 in wire_checks.py checks expected level per pixel and alarm at its floor on a sample drawn on the law, and W_SPHERE checks sphere readings on a synthetic atlas v3. No planted check yet covers the power factor value itself. Its output currently rests on code review and the upstream checks named here, until a planted check with a known answer is written.

**How to change or replicate it.** Inputs and code are those of the angle to the law: atlas v3 law levels, the sample's shares, ATLAS_TERM_LAW; aggregation in summ inside stage_law_sphere.reading_v3. Rerun W3 and W_SPHERE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** The Bhattacharyya coefficient (1943) is established statistics; the power factor is a grid-engineering term. No planted check yet covers use of either as a reading of a methylation sample against a predicted state. New: one sample's in-phase share with the law's predicted state for its own cell mix, on a scale whose 1 is set by the law, not by controls.

**In power-system terms.** *phase angle; Power factor of a type* (analogy). The angle between the measured and the law's point; its cosine is the power factor. Cos of the angle between voltage and current. In the cell: the Law Sphere's power-factor reading, the cos of the angle between the sample's state and the law's state; reference ~1.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Power factor (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-power-factor); [Power factor](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-power-factor).

**Credit.** Bhattacharyya coefficient (A. Bhattacharyya, 1943); related to the Hellinger distance (E. Hellinger, 1909)

**Beware.** Low depth lowers the overlap through counting noise alone, so read it beside the counting-floor alarm; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f06"></a>
### Angle to the reference atlas; angle between law and atlas (Fisher–Rao angle, Rao 1945/Fisher 1922)

**Basis:** MEASURED

**Read against.** MEASURED LAYOUT: angle to the atlas = distance from identity layout; the angle to the law is [Angle to the law's predicted state, and its alarm over the counting floor](#row-f03) (DERIVED)

**Question.** How far, as an angle on the space of methylation-state probabilities, does a cell's measured CpG methylation state sit from the measured reference atlas, and separately, how far does the law's predicted reference state sit from that same measured atlas?

**Purpose.** Keeps two context angles beside the score: the sample's angle to the atlas's measured levels and the angle between the law's predicted levels and the atlas, a check that the law tracks the data.

**Equation.** `theta to the reference atlas; theta between the law's state and the atlas's`

**What it does.** Two angles kept as context: the sample's angle to the atlas's measured levels, and the angle between the law's predicted levels and the atlas's measured levels (a check that the law tracks the data). The score is the angle to the law.

**IAM's Law used.** Calls **The coin in thermal kicks** (`M`); **Reference maintenance error per methylated CpG** (`EPS_LAW`); **Restore balance (held plus lost)** (`Q_CELL`).

**How it works.** Two context angles printed beside the angle to the law. At each Law Sphere pixel read (at least 20 calls), stage_law_sphere.reading_v3 forms (1) the Fisher-Rao angle between the sample's methylated share b and the atlas's measured point a, and (2) the angle between the law's expected level e and that same measured point a. Both e and a come from expect_v3 in the sample's own cell shares: e from each share cell's atlas v3 law level; a from the atlas's counted level m/n of the same cells, each weighted by the sample's calls. summ reports angle_atlas_rms and angle_law_atlas_rms for the whole sample and for each region; the per-pixel layers are angle_atlas and angle_law_atlas. Resolution: pixel, region, sample.

**Why it is built this way.** The score is the angle to the law; these two angles are kept as context and never scored. The angle to the atlas's counted level shows how far the sample sits from the measured reference libraries of the same cells, which helps a reader see drift toward another region. The angle between law and atlas is a running check that the law tracks the data: if the law's predicted point and the atlas's counted point drift apart in some region, the reader sees it in every sample without running a separate study. Both are measured, because the atlas levels are data from reference libraries; mixing them into the score would bring the reference libraries back in as controls.

**How it was tested.** W_SPHERE in wire_checks_sphere_globe.py: on a synthetic two-chromosome atlas v3, the whole-sample angle to the atlas's counted level and the angle between the law and the atlas must equal a brute-force root-mean-square within 1e-5, and every region record must carry the angle. The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2, the chosen threshold. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** The measured point comes from the atlas v3 layers m and n (tier1); the law's point comes from the law_level layer and the law module. Code: _theta and summ in stage_law_sphere.reading_v3. A new atlas release changes both points; W_SPHERE and the sample are rerun. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** Distances of a sample to reference profiles are common in the field (correlation or Euclidean distance to cell-type profiles). New here: the same Fisher-Rao angle is read to both the measured atlas and the law, so every sample also reports how far the law's predicted state sits from the measured reference in its own cell mix. No prior use of a Fisher-Rao angle in DNA methylation has been found.

**In power-system terms.** *State estimator with bad-data detection* (no counterpart; analogy). The primer's power-factor entry is the angle between a sample's state and the law's state; no primer entry describes the angle between the law and the reference atlas with no sample. How the system is performing against the physics model, each reading judged against its own noise.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.1 (The two measured inputs and the cell's drive M); 1e.6 (The reference point: the maintained hold, from M alone); 1e.7 (the restore balance of one restore, and the pump's ceiling). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Why it is measured, not derived.** The atlas is measured data (the reference libraries' own levels), so an angle to it reads the sample against data, not against the law. It is context beside the angle to the law, never a score.

**What it produces.** [Angle to the atlas (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-atlas); [Angle between law and atlas (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-angle-law-atlas); [Angle to the atlas (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-atlas-rms); [Angle between law and atlas (rms)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-angle-law-atlas-rms).

**Credit.** Fisher–Rao angle / information metric on the probability simplex: C. R. Rao, 1945, "Information and accuracy attainable in the estimation of statistical parameters"; R. A. Fisher, 1922.

**Beware.** These are context, never a score; a cell type missing from the atlas makes the angle to the atlas uninformative for that cell.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f07"></a>
### Held-versus-lost methylation balance (per CpG unit, per tissue job, whole methylome)

**Basis:** DERIVED

**Read against.** DERIVED: The reference is the law's own balance, BALANCE_OF_EPS at the law's maintenance error (EPS_LAW), which equals Q_cell at the reference point; nothing is fitted to biology.

**Question.** What is the characteristic balance between the methylated (held) mass and the lost (unmethylated/demethylated) mass of the record, read at the single-CpG level, at the level of a tissue-specific job, and for the whole methylome?

**Purpose.** Reads the restore balance (1 + lost/held)/3 per CpG unit, per tissue family and for the whole methylome against the law's reference at the operating push, between the one-third floor and the two-thirds coin flip.

**Equation.** `Q = (1 + lost/held)/3 per unit, per job, whole`

**What it does.** The restore balance (1 + lost/held)/3 read per unit, per tissue family and for the whole sample. The law's reference is Q_cell = 0.349 at the operating push; 1/3 is the floor (nothing lost) and 2/3 a sudden write (one restore per loss, the coin flip).

**IAM's Law used.** Calls **Restore balance (held plus lost)** (`Q_CELL`).

**How it works.** Reads the restore balance Q = (1 + lost/held)/3 from the observed steady-state maintenance error (stage_law_sphere.reading_v3). Per pixel, per region and for the whole sample, the observed steady-state maintenance error h is the isolated losses over their opportunities on held molecules (err/opp), put on the law's scale by A_CONTROL_FREE(h, 1), which divides by the laboratory term ATLAS_TERM_LAW taken from the law module. Q follows from the restore-balance function of a steady-state maintenance error, Q(eps) = (1 + eps/(1 - eps))/3, to be read from the law module, and is printed beside the law's value Q_CELL, the balance at the law's steady-state maintenance error for two coins of M kicks. The scale runs from essentially 1/3 (nothing lost; the floor in balance units) through Q_CELL to 2/3, the balance of a sudden write (one restore per loss, the coin flip). Output: law_sphere whole, jobs and per-pixel layer. Resolution: pixel, region, whole sample. The law's own balance at each unit comes from BALANCE_OF_EPS in the law module.

**Why it is built this way.** The balance places the observed hold on a fixed scale set by the law alone: 1/3 at the floor, Q_CELL at the law's slow-write hold (odds G_OVER_F = 21.45 restores per loss), 2/3 at a sudden write. It is the same quantity as the steady-state maintenance error, re-expressed so that the floor, the reference point and the coin flip are evenly readable, and it is the form in which the same balance appears at other scales of the law. The function must come from the law module rather than be typed in the stage, so that one source defines it; until it exists the reading is withheld rather than computed from an untracked formula.

**How it was tested.** W_SPHERE (wire_checks_sphere_globe.py): while the restore-balance function is absent from the law module, the balance must be absent from the output and marked NOT_RUN; once present, the whole-sample value must equal (1 + h/(1 - h))/3 with h = A_CONTROL_FREE(held_err, 1) within 1e-4. Only the first branch runs today; the second is untested, and the code it would exercise has a defect (see the defects list).

**How to change or replicate it.** The law's balance is BALANCE_OF_EPS(EPS) = (1 + EPS/(1 - EPS))/3 in the law module, stage_law_constants.py; the Information Sphere reads it per unit as law_sphere layers held_lost_balance (the sample's) and held_lost_balance_law (the law's, through the counter's exact expectation). A change to the formula is made in the law module and followed by W_SPHERE and the Sphere's checks.

**What is new against the field.** The held-versus-lost balance of a record, (1 + lost/held)/3, read on every unit of the genome against the law's own value: 1/3 is a fully held record, 2/3 a coin-flip write, and the law's maintained hold sits at Q_cell between them.

**In power-system terms.** *zero-sequence against balanced split* (same equation). A three-phase reading split into its balanced and zero-sequence parts: a fully held record is the balanced end (1/3), a coin-flip write the other end (2/3). Treating the cell's record this way is a mapping, not a result.

**Other inputs.** the law's constants only (from M)

**Derivation.** Derived in the long form: 1e.7 (the restore balance of one restore, and the pump's ceiling). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**What it produces.** [Readings by tissue family](HB_6_everything_iamcell_reports.md#res-law-sphere-jobs); [Per-unit layers](HB_6_everything_iamcell_reports.md#res-law-sphere-layers); [Held-versus-lost balance (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance); [The law's balance (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-held-lost-balance-law); [Restore balance (held against lost)](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance); [The law's restore balance](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-law); [Its standard error](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-held-lost-balance-se).

**Beware.** Units with few held molecules give unstable ratios; incomplete conversion inflates the lost mass.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-f08"></a>
### Law Sphere readings per tissue family (Jobs)

**Basis:** DERIVED

**Read against.** DERIVED: Statistic repeated across 14 layouts, referencing IAM's Law module pieces (EPS_LAW, FLOOR, etc.).

**Question.** When every Law Sphere reading is recomputed on each tissue family's own layout, what does the full panel look like across all 14 tissue families?

**Purpose.** Repeats every Law Sphere reading on each of 14 tissue families' own layouts, so maintenance and de novo behavior can be seen family by family under one law.

**Equation.** `every Law Sphere reading repeated for 14 tissue families`

**What it does.** Every Law Sphere reading repeated on each of 14 tissue families' own layouts, so maintenance and de novo behavior can be seen family by family. Cell types differ only by layout; the law is the same.

**IAM's Law used.** none directly: this entry calls no law formula of its own. It is the repetition harness that, for each family j, feeds that family's loose share (L_j) and domain looseness (KAPPA_j) into each individual reading's own law functions (EPS_DOMAIN, LND_DOMAIN, STRAY_DOMAIN, N_HELD, and the other Law Sphere formulas), so the law_use for any one cell is whatever that underlying reading's row already states.

**How it works.** Every Law Sphere summary is repeated on each region (job) of the atlas v3. expect_v3 assigns each pixel the region that most of its CpGs carry in the atlas v3 sites layer (up to 32 codes). reading_v3 then applies the same summary (summ) to the pixels of each region: rms angle to the law, its floor and alarm, fidelity and power factor; the pooled steady-state maintenance error with energy held per mark (ln of the odds), the share of each coin kept as hold (PHI_OF_ODDS) and the implied coins per restore (COINS_OF_PUSH, inverting ODDS_OF_PUSH); the maintenance error rate on the counter's exact expectation with its standard error; the halves agreement; and the angles to the atlas. Output: law_sphere.jobs.territory_<k>. A separate pair of tools (sweep and fit) varies one law-card input and finds the value that brings each region closest to the law, but only on the older reading.

**Why it is built this way.** The law is the same for every cell; cell types differ in their layout (which CpGs they hold, their domain looseness and loose share). Reading each region on its own shows whether a departure is general or confined to one tissue family, without any control group. The per-region summaries use exactly the whole-sample code so that the parts add up to the whole and can be compared with the law's values (E_HOLD = 3.066 kT per mark, PHI = 0.1464, 2 coins per restore, maintenance error rate 1).

**How it was tested.** W_SPHERE (wire_checks_sphere_globe.py) requires every region record with an angle to also carry the atlas angles; W3 (wire_checks.py) checks the whole-sample summary that each region repeats. The region reading of a planted region-specific change is checked only at the region-reader level (W_GLOBE part (d)). No planted check yet covers a per-region plant through reading_v3: a change to its code would not make any check fail, so the step's output rests on code review and the upstream checks named here until a planted check with a known answer is written and added.

**How to change or replicate it.** The region map is the atlas v3 sites layer and dictionary (new atlas release). The summaries are summ inside stage_law_sphere.reading_v3. Law values come from stage_law_constants.py. The sweep and fit tools (stage_law_sphere.sweep, fit; run_sample --build law-sphere-fit) take any key of the law card CARD. No planted check yet covers porting them to reading_v3. Re-run W3 and W_SPHERE. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Tissue-specific methylation analyses in the field compare tissues or cell types with each other. New here: every Law Sphere reading of one sample is repeated per tissue family against the same physical law, so a family that departs is seen as a departure from the law itself, not from other families. No planted check yet covers per-tissue-family readings against a derived maintenance law.

**In power-system terms.** *the same readings repeated for each control area* (same job). Every reading is reported for each control area on its own model, under one set of rules. Every Law Sphere reading is repeated on each of the tissue families' own layouts under the one law.

**Other inputs.** The 34 Law Sphere reading definitions (each with its own inputs, from their respective rows); the 14 tissue families' loose share and domain looseness values, taken from the atlas/layout calibration, not generated here.

**In the chain.** [stage_law_sphere.py](https://github.com/hmahaffeyges/IAM-Validation/blob/information-sphere/Biological_Physics/MethylPhys/chain/stage_law_sphere.py)

**What it produces.** [Readings by tissue family](HB_6_everything_iamcell_reports.md#res-law-sphere-jobs); [Hold against the law (per unit)](HB_6_everything_iamcell_reports.md#res-law-sphere-layers-hold-vs-law); [Hold against the law, whole sample](HB_6_everything_iamcell_reports.md#res-law-sphere-whole-hold-vs-law).

**Beware.** A tissue family missing from the atlas, or with thin reference data for its layout, cannot be read on its own layout.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t12"></a>
### Distance between methylation states (Fisher-Rao, Bhattacharyya)

**Basis:** DERIVED

**Read against.** DERIVED: Distance measures angle to law's predicted probability distribution, referencing IAM's Law module.

**Question.** How far is the sample's methylation state from the law's predicted state?

**Purpose.** The established information-geometry distance and fidelity measures (Fisher-Rao angle, Bhattacharyya coefficient) that the Information Sphere uses to say how far a sample's methylation state is from the law's predicted state.

**What it does.** The angle between the sample's and the law's probability distributions: the Information Sphere's distance and fidelity readings.

**IAM's Law used.** Calls **Reference maintenance error at one CpG** (`EPS_DOMAIN`); **Reference de novo stray level at one CpG** (`STRAY_DOMAIN`).

**How it works.** The distance between two methylation states, as the sequencing chain reads it: at each Law Sphere pixel (a CpG island, or 50 consecutive CpGs outside islands) with at least 20 calls, the sample's methylated share b and the law's expected level e (stage_law_sphere.expect_v3, the atlas v3 law levels of the cells the Deconvolver found, at the sample's shares) are treated as two-outcome probability distributions. The Fisher-Rao angle theta = arccos(sqrt(b e) + sqrt((1 - b)(1 - e))) is their distance on the sphere of probability states; cos theta is the Bhattacharyya coefficient and cos^2 theta the fidelity (stage_law_sphere._theta, reading_v3). The angle is also divided by its counting floor (stage_info_sphere.counting_floor). Outputs: per-pixel layers and rms summaries per region and whole sample. This row is the method behind the angle, alarm, fidelity and power-factor readings.

**Why it is built this way.** A distance between probability distributions should not depend on where on the 0-to-1 scale the change happens once counting is allowed for; the Fisher-Rao metric is the unique metric with that property (Rao 1945, building on Fisher's information). It is computed between the sample and the state the law predicts, so the distance has a physical zero: the law's state, built from EPS_LAW, the stray level and the laboratory term EPS_LAB. The chord form on the sphere (Cavalli-Sforza and Edwards 1967) and the overlap form (Bhattacharyya 1943) are the same geometry, so one quantity serves the three readings.

**How it was tested.** W3 (wire_checks.py: expected level and alarm at its floor for a sample drawn on the law) and W_SPHERE (wire_checks_sphere_globe.py: the sphere's angles against a brute-force root-mean-square on a synthetic atlas v3). The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result by its own counting uncertainty at k = 2, the agreed bar. It runs as part of wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** The metric is _theta in stage_law_sphere.py; the floor is stage_info_sphere.counting_floor; the reference state is expect_v3 (atlas v3 layers). Re-run W3 and W_SPHERE after a change. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made there and the chain's checks are rerun. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with MethylPhys_Interface/run_sample.py, and the bundle keys named in the row carry the new values.

**What is new against the field.** The field measures differences between methylation levels mostly as beta or M-value differences, and divergences between epiallele distributions in some read-level work. The Fisher-Rao distance has not previously been used for DNA methylation. This adds the distance of one sample to the state the law predicts for its own cell mix, with a counting floor, so the distance has a zero and a scale.

**In power-system terms.** *true power factor (cosine between two vectors)* (same equation). The true power factor is the cosine of the angle between voltage and current taken as vectors. The Bhattacharyya coefficient is the cosine between the square-root state vectors of the sample and the law, and the Fisher-Rao angle is its arccos.

**Other inputs.** x, the domain looseness around each CpG (atlas v3 layer); L, the sample's PMD fraction (loose share); kappa = (1 - e) + t of the cell (atlas dictionary; the pooled value only for a cell without its own, flagged)

**Derivation.** Derived in the long form: 1e.8 (The domain law: why each cell type sits where it does); 1e.10 (The unwritten side: the writer's selection step D, from M). Every number from M = ΔG_ATP/(N_A k_B T) and the cell's own layout.

**Credit.** Rao C.R. (1945) Bull. Calcutta Math. Soc. 37:81-91 (Fisher-Rao distance); Bhattacharyya A. (1943) Bull. Calcutta Math. Soc. 35:99-109; Cavalli-Sforza L.L. & Edwards A.W.F. (1967) Phylogenetic analysis: models and estimation procedures, Evolution 21:550-570, doi 10.1111/j.1558-5646.1967.tb03411.x (the chord distance on the sphere)

**Beware.** At low depth counting noise alone produces an angle, so read it against the counting floor; a cell type without its own kappa in the atlas dictionary falls back to the pooled value (flagged).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-t16"></a>
### Methylation entropy (Shannon entropy)

**Basis:** DERIVED

**Read against.** DERIVED: entropy read against the law's entropy at each CpG's law level ([Normalized methylation entropy at cell-identity CpGs](HB_4_4_readings_on_iam_s_law_maintenance_de_nov.md#row-e01))

**Question.** How mixed are the methylation states at identity CpGs?

**Purpose.** The established Shannon entropy of per-CpG methylation state, normalized, on which all the methylation entropy readings rest.

**What it does.** Shannon entropy of the per-CpG methylation state, normalized; the basis of the entropy readings.

**IAM's Law used.** the upper fixed point (every identity CpG a coin flip) is its maximum

**How it works.** Reads the binary entropy of methylation at every Law Sphere pixel the Globe reads (at least 20 calls, a finite expected point, not a depth pile-up). stage_globe_v3.entropy forms the observed methylated share f per pixel and its entropy H(f) = -f log2 f - (1 - f) log2 (1 - f) in bits, call-weighted over the pixels read. Beside it, the law's expected plug-in entropy at each pixel's own calls: H(e) - phi/(2 n ln 2), where e is the law's expected level in the sample's own cell shares, n the pixel's calls and phi the sample's own copy overdispersion (the second-order counting bias). Output: globe.entropy.entropy_bits, law_expected_bits, ratio_to_law (law value 1) and full_surface_bits, the entropy at the upper fixed point CEILING_EPS = 1/2 (1 bit). Resolution: pixel, summed to the sample.

**Why it is built this way.** Entropy reads writing directly: a held CpG at the law's error and an unmethylated CpG at the law's stray level carry little entropy; every step toward the coin flip raises it, up to 1 bit at the full surface. Comparing with the law's expected entropy at the same calls removes the plug-in bias that makes any finite sample look more ordered than it is, so a ratio of 1 means the sample writes as the law predicts and values above 1 mean more writing, right of the reference point. Using the sample's own overdispersion keeps copy noise from being read as writing.

**How it was tested.** W_GLOBE (wire_checks_sphere_globe.py): on a sample drawn on the law the ratio must lie within 0.02 of 1; on a planted sample the observed bits and the law's expected bits must equal a brute-force call-weighted sum within 1e-5. The identity-site entropy family has its own check, W_ENTROPY (wire_check_entropy.py). The check builds a small synthetic input with a known answer (under a minute and under 1 GB), runs the wired stage function on it, and judges the result against its own counting uncertainty at k = 2, the accepted threshold. It is included in wire_checks.py, so the full suite fails if it fails, and it also confirms that no retired word appears in the output.

**How to change or replicate it.** The expected level comes from expect_v3 (atlas v3, law module); the ceiling is CEILING_EPS in the law module; the bias term uses the sample's phi from stage_deconv_tools.measure_phi. Code: stage_globe_v3.entropy and _H. Checks W_GLOBE (and W_ENTROPY if the entropy family changes) are rerun. Every law number and law function the stage uses is read by name from stage_law_constants.py, computed from the law's measured inputs; the derived law values are not typed in the stage, so a change to the law is made in stage_law_constants.py and the chain's checks are rerun, never in the stage file. The planted checks run with python3 wire_checks.py and exit 0 only when every check passes; the sample is then re-read with the one button (MethylPhys_Interface/run_sample.py), and the bundle keys named in the row carry the new values.

**What is new against the field.** Shannon entropy of methylation is established (Shannon 1948; methylation entropy, Xie et al. 2011), read against controls or as an absolute level. New: each sample's entropy is read against the entropy the law predicts for its own cell mix at its own depth, with the full surface printed as the ceiling, so the reading has a reference point and an end.

**In power-system terms.** *none* (none). No grid counterpart: the grid does not measure the entropy of its status points; the nearest picture is the primer's coin flip, a point that gives the estimator nothing.

**Credit.** Shannon C.E. (1948) A Mathematical Theory of Communication, Bell System Technical Journal 27:379-423 and 623-656, doi 10.1002/j.1538-7305.1948.tb01338.x

**Prior art.** Read-level methylation heterogeneity: methylation entropy (Xie et al. 2011), epipolymorphism (Landan et al. 2012), proportion of discordant reads (Landau et al. 2014); these measures are known to depend on the methylation level itself. [what this adds](HB_A_annexes.md#prior-entropy)

**Beware.** Low depth inflates per-CpG entropy, and array beta values at intermediate levels cannot separate a mixture of cells from mixed molecules.

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-v01"></a>
### Dyad triple per CpG pair: unmethylated, half-methylated, methylated (U, H, M)

**Basis:** open

**Question.** What share of CpG pairs carry no, one or two methyl tags?

**Equation.** `U, H, M per CpG pair from double-stranded reads; the law's expectation from the restore balance`

**What it does.** The dyad is where the person's sixth and the restore balance come from; reading the three states directly tests them. Needs double-stranded (hairpin-bisulfite) data by cell type.

**How it works.** Not built in the chain. The reading would take double-stranded (hairpin-bisulfite) reads, in which both strands of each CpG pair are read on one molecule, and count per CpG pair the three dyad states: unmethylated on both strands (U), methylated on one strand only (H, half-methylated) and methylated on both (M). Per pixel, per cell type where sorted data exist, and for the sample, the shares U, H and M would be compared with the law's expectation: at a held CpG the share of half-methylated dyads follows from the restore-to-loss odds G_OVER_F = 21.45 (the slow-write rule) and the restore balance Q_CELL; at an unmethylated CpG from the stray level. The cell simulator already uses hairpin data from mouse stem cells to calibrate its maintenance lever.

**Why it is built this way.** The dyad is where maintenance acts: after copying, each held CpG is half-methylated until restored, so the half-methylated share measures directly how many restores are pending or lost. Two quantities the law uses from the dyad (the person's share of the person-to-person width, PERSON_SHARE = 1/6, and the restore balance) are derived there; counting U, H and M in human cells tests both directly instead of through single-strand levels, where a half-methylated pair and a mixture of two fully methylated and unmethylated molecules look the same.

**How it was tested.** No planted check yet covers this step. A check would draw hairpin molecules at the law's odds and require the U, H, M shares to read back within counting. Until a planted check with a known answer exists, no automated check guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here.

**How to change or replicate it.** Requires hairpin-bisulfite data by cell type as input, a dyad counter added to the molecule pass (stage_fragments.pat_pass or a new stage), and the law's dyad expectation as a law function. The law's constants are computed from the law's measured inputs and live in stage_law_constants.py; changes are made there and the chain's checks are rerun. A planted check in wire_checks.py is also needed. No planted check yet covers this value, so it does not appear in any output. Each new input must be entered as measured or derived, with its source, before a stage reads it; the planted check is written with its threshold before it is run, and the function is included in the chain only after the check passes.

**What is new against the field.** Hairpin-bisulfite sequencing (Laird et al. 2004) and dyad-level maintenance analysis exist in the field, mostly in cell lines and mouse stem cells. New, once built: the human dyad shares read against the law's derived expectation, cell type by cell type. No claim is made until it is built. The difference would be that the expectation for the half-methylated share comes from the derived restore odds, so a human sample's dyads test the law directly rather than fitting a kinetic model to them.

**In power-system terms.** *balance of a record (zero-sequence share)* (same equation). Q = 2/3 means the zero-sequence part carries as much as the balanced part: the vector at 45 degrees to (1,1,1) — on the cell side, this is the restore balance of a record.

**Other inputs.** hairpin-bisulfite reads (Laird 2004 method)

**What it produces.** [Inputs to the Information Sphere](HB_6_everything_iamcell_reports.md#res-sphere-inputs); [Dyad triple](HB_6_everything_iamcell_reports.md#res-sphere-inputs-dyad-triple).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-v02"></a>
### Suddenness by region (where restores come in bursts rather than steadily)

**Basis:** open

**Question.** Where in the genome are restores sudden rather than slow?

**Equation.** `the slow-write rule's odds read region by region from half-methylated dyads`

**What it does.** The law says a slow restore keeps the record (21.45 restores per loss) and a sudden one is a coin flip; regions where restores are sudden would show it. Needs both strands.

**How it works.** Not built in the chain. From hairpin-bisulfite reads, the half-methylated share at held CpGs would give the restore-to-loss odds region by region (per Law Sphere pixel or region family). Each region's odds would then be placed on the slow-write rule, odds = (x/2)/(1 - (1 - e^-x)/x) (law function ODDS_OF_PUSH), and inverted for the push x in kicks (the chain already has push_for_odds in stage_law_sphere.py); a region whose push is far below the law's 2 coins per restore (x = 2M, odds G_OVER_F = 21.45) restores suddenly, and one at the coin flip restores with no hold at all. Output would be a map of suddenness by region with its counting uncertainty.

**Why it is built this way.** The law says a slow restore keeps the record (21.45 restores per loss at two coins) and a sudden one is a coin flip. Where in the genome restores come in bursts is therefore a direct reading of where the cell writes at a loss: the same total steady-state maintenance error can come from a uniform slow restore or from slow restores in most places and sudden ones in a few. Only the dyad separates the two, because single-strand levels average them; both strands are needed.

**How it was tested.** No planted check yet covers this. A check would plant regions at chosen pushes, draw hairpin molecules, and require the inverted push to read back within counting. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added to the chain's checks.

**How to change or replicate it.** Needs hairpin-bisulfite reads (input), a dyad counter, and the regional inversion through ODDS_OF_PUSH (push_for_odds in stage_law_sphere.py). No planted check yet covers this. Until then the row stays open and no reading of it appears in a bundle or report. Each new input must be entered as measured or derived, with its source, before a stage reads it. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun. A planted check is written with its bar before it is run, and the function enters the chain only after the check passes.

**What is new against the field.** Maintenance kinetics and dyad-level persistence have been studied in the field from hairpin and time-course data. New, once built: regional suddenness read on the law's slow-write rule, in kicks and coins, from one sample. No claim is made until it is built. The difference would be that each region's suddenness is expressed as a push in kicks against the law's two coins per restore, a physical scale, rather than as a fitted rate constant per region.

**In power-system terms.** *Controlled vs uncontrolled close* (same equation). On the grid, an uncontrolled close onto a big capacitor burns half the energy in the transient while a slow ramp burns almost nothing; in the cell, a sudden restore is a coin flip with no record kept, while the cell's actual slow close at x = 2M keeps 21.45 restores per loss. 'Suddenness by region' is meant to tell which genomic regions are behaving like that sudden, bursty close rather than the slow, steady one.

**Other inputs.** hairpin-bisulfite reads

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-v03"></a>
### Copy-timing lag layer (the extra loss while the new strand waits for its marks)

**Basis:** open

**Question.** How much maintenance error comes from the lag after DNA copying?

**Equation.** `extra held loss by copy timing (copier lag 0.10 cycles; about 0.4 % in resting blood)`

**What it does.** Late-copied DNA has less time to restore before the next round; this layer gives the expected extra loss by copy timing beside the law's steady-state maintenance error. The copy-timing region family in the Locator counts it; no planted check yet covers the expectation layer.

**How it works.** Not built as a reading. The layer would give, at each Law Sphere pixel, the extra held loss expected from the lag between DNA copying and restoration: late-copied DNA has less time to restore before the next round. Using copy-timing tracks by cell family (Repli-seq thirds already shipped for the Locator's region families: default, blood, endothelial and epithelial) and the copier lag of the cell simulator (0.10 cycles, per the row; the simulator's maintenance calibration assumes 0.1 cycle), it would add the timing term to the law's steady-state maintenance error EPS_LAW at each pixel, giving an expected steady-state maintenance error by copy timing. The row's figure is about 0.4 % extra loss in resting blood. Today the Locator's copy-timing region family counts departures in late and early domains, but against the law's level without this layer.

**Why it is built this way.** Loss of methylation concentrates in late-replicating domains as cells divide. If that is a timing effect of the restore, it belongs in the expectation, not in the departure: otherwise every late domain of a dividing cell reads as more writing. Building it from the copier lag keeps it physical (a time budget for restoring), with copy timing as a measured input rather than a fitted correction.

**How it was tested.** No planted check yet covers this step. A check would plant the timing term in simulated molecules (the simulator has the lag lever) and require the layer to remove it from the departures. Currently no automated check guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and run.

**How to change or replicate it.** Needs the copier lag added as an input in stage_law_constants.py, along with the timing tracks (Runtime Matrices/Replication_Timing), then an expectation layer added to stage_law_sphere.expect_v3 and read in stage_where_groups. Re-run W_LOCATOR and add a new planted check. No planted check yet covers this lag, and no reading of it appears in results until one does. Each new input must be entered as measured or derived, with its source, before a stage reads it; the planted check is written with its bar before it is run, and the function enters the chain only after the check passes.

**What is new against the field.** Methylation loss concentrates in late-replicating domains and tracks cell division. The timing term enters the law's expected point from a physical lag, so late-domain loss is read as departure only beyond what the restore's time budget predicts. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun. No planted check yet covers this term; the claim concerns how the reading is constructed, not a result on data.

**In power-system terms.** *restoration lag (load restored last has least time before the next event)* (same job). In a restoration, the last load picked up has the least time to settle before the next disturbance. DNA copied late has the least time for its marks to be restored before the next division, and this layer gives the expected extra loss (planned).

**Other inputs.** Repli-seq tracks by family; copier lag (simulator)

**What it produces.** [Copy-timing lag](HB_6_everything_iamcell_reports.md#res-sphere-inputs-copy-lag).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-v04"></a>
### Coin size by cell type (ATP free energy per type)

**Basis:** open

**Question.** Does a cell type run on a different coin size?

**Equation.** `M_type = DG_ATP(type) / (R T); every law value at the type's own coin`

**What it does.** The law uses one measured constant for every cell; published ATP free energies span 53.5-61.7 kJ/mol across tissues (x1.14). A tool for per-type values exists (by_type); per-type data are limited. No planted check yet confirms this as a source of each type's own level on its own.

**How it works.** Not a chain reading. The law uses one measured coin for every cell: M = DG_ATP/(N_A k_B T_CELL) = 20.94 kicks at 54,000 J/mol and 310.15 K. The tool would compute M per cell type from a type's own in-cell ATP free energy, and every law value at that coin (FLOOR, EPS_LAW, E_HOLD, PHI, Q_CELL), then read each type's held level against its own law values. The law module's law() function already re-evaluates every derived value from any set of inputs, and the Law Sphere card (stage_law_sphere.CARD) accepts dG_ATP and per-type coins; the per-type input data are few. Published ATP free energies span 53.5-61.7 kJ/mol across tissues (the law module's DG_ATP_BAND), a factor of 1.14.

**Why it is built this way.** If cell types differ in the size of their coin, each type's floor and steady-state maintenance error move with it, and a type-specific level could be physics rather than a calibration. Testing it from measured ATP free energies keeps the coin a measured input and everything downstream derived. The test as a source of each type's own level was run and did not meet its bar alone, so the single coin stays the default and this row stays open.

**How it was tested.** No planted check yet covers this step. An earlier test of per-type coins as the source of each type's own level did not establish this alone. The law module's equations are re-evaluated independently by the physics audit referenced in stage_law_constants.py. No automated check yet guards this step: a change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written.

**How to change or replicate it.** Per-type DG_ATP values would be added as measured or derived inputs, with sources, in stage_law_constants.py, and the law's constants recomputed with a per-type evaluation; the stage card's by_type entries in stage_law_sphere.CARD carry them into the Law Sphere. Re-run W3, W_SPHERE and the per-cell checks. No planted check yet covers this row, and no reading of it appears in a bundle or report. Each new input must be entered with its source before a stage reads it; the planted check is written with its bar before it is run, and the function enters the chain only after the check passes.

**What is new against the field.** Tissue ATP free energies are published (the law module cites Lehninger and tissue measurements). New: a method to carry a type's own coin through every derived law value. No claim beyond the tool is made, because the test has not met its bar. If per-type data become available, the difference would be that a type's own level follows from its own measured coin through the derived law, instead of being calibrated per type; the test so far does not support that alone.

**In power-system terms.** *One ATP (the coin)* (analogy). One dispatched correction packet — here the packet size itself is read as varying from one cell type to another, rather than being a single fixed size.

**Other inputs.** DG_ATP by tissue (literature)

**What it produces.** [Coin size by cell type](HB_6_everything_iamcell_reports.md#res-sphere-inputs-coin-by-type).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)

<a id="row-v05"></a>
### Methyl-donor pressure (SAM/SAH) by tissue

**Basis:** open

**Question.** Does the methyl donor's pressure differ by tissue enough to move the hold?

**Equation.** `SAM/SAH ratio; its free energy beside the two coins per restore`

**What it does.** One SAM costs two ATP equivalents (derived); the donor's own ratio could shift the price per restore by tissue. Sealed test written, not run.

**How it works.** Not built. The reading would take the methyl donor's ratio SAM/SAH by tissue (published measurements; the enzymes making and clearing them, MAT2A and AHCY, as context) and compute its free energy per methyl transfer beside the two coins the law charges per restore (W = 2M; one SAM costs two ATP equivalents where adenylate kinase is at equilibrium, derived in the cell simulator). A tissue whose donor ratio shifts the price per restore would shift the push, and through the slow-write rule (ODDS_OF_PUSH) its steady-state maintenance error. A sealed test is written and not run.

**Why it is built this way.** The law prices a restore in coins; if the donor's own pressure differs between tissues, the effective price per restore differs, and the hold with it. Reading it from measured SAM/SAH keeps the donor a measured input and the consequence derived, so a tissue difference in steady-state maintenance error could be traced to chemistry rather than absorbed into a calibration. Its result would be read on the same gauge as every other reading.

**How it was tested.** No planted check yet covers this step. A change to its code would not make any check fail, so the step's output rests on code review and on the upstream checks named here until a planted check with a known answer is written and added to the chain's checks.

**How to change or replicate it.** SAM and SAH levels by tissue serve as inputs to a law function for the donor's free energy per transfer, which feeds into the push (stage_law_sphere.CARD coins or push by type). This requires running the sealed test and adding a planted check; no planted check yet covers this. Until a check is added and passed, this field stays open, and no reading from it appears in any bundle or report. Each new input must be entered as measured or derived, with its source given, before a stage reads it. The planted check must be written with its threshold set before it is run, and the function enters the chain only after the check passes. The law's constants live in stage_law_constants.py, computed from the law's measured inputs; changes are made there and the chain's checks are rerun.

**What is new against the field.** SAM/SAH ratios are measured in the field as a 'methylation index'. New, once built: the donor's pressure entered into the law's price per restore and read through to the steady-state maintenance error. No claim is made until it is run. The difference, once built, would be that a tissue's donor pressure enters as a change in the price per restore, so its effect on the steady-state maintenance error is predicted by the slow-write rule instead of being fitted.

**In power-system terms.** *fuel supply pressure by plant (the energy each packet delivers)* (same job (link weak: for review)). The energy a plant delivers per unit of fuel depends on its fuel supply conditions, which differ by plant. The methyl donor's pressure could change the price per restore by tissue beside the two coins each restore costs (sealed test written, not run).

**Other inputs.** SAM/SAH by tissue (MAT2A, AHCY; literature)

**What it produces.** [Inputs to the Information Sphere](HB_6_everything_iamcell_reports.md#res-sphere-inputs); [Methyl-donor pressure](HB_6_everything_iamcell_reports.md#res-sphere-inputs-donor-pressure).

[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)


[Back to contents](../IAMCELL_INSTRUMENT_HANDBOOK.md#contents)
