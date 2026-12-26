[Contents](README.md) · [Previous](DC_01_where_iam_s_law_is_in_the_chain.md) · [Next](DC_03_the_deconvolver_decides_what_is_in_a_sample_.md)

## Inputs: every number the chain reads, with its physics

This section lists every number the chain reads, so that a researcher can rebuild the chain's arithmetic, or write a new chain, from the
Decoder alone. One entry per input: a file under `chain/Runtime Matrices` that the stage files open, or a constant of the canon
(`CANON/iam_canon.json`). Each entry says what kind of number it is, which register rows decide its status, what it is, its physics (step
by step for the derived and calculated ones, enough to recompute it; for the measured ones, how it was measured and why it stays measured),
which function and stage read it, the command or calculation that reproduces it, and what is still open.

**The five kinds.**

- **Derived**: follows from IAM's Law at the DNA (M = ΔG_ATP / RT) and established physics, with no measured input beyond one ATP and the
  temperature.
- **Calculated**: arithmetic or established mathematics on stated inputs (a genome's CpG table, a geometry, a published bound, a count's null).
- **Measured**: counted from healthy cells, or taken from the literature, and kept measured: nature sets it and no derivation is claimed.
- **Calibrated**: the instrument's own response (the meter), measured once on references or on each array and library, never derived.
- **Development**: a reference or rule that is read and flagged but not commissioned, or retired and kept for earlier records.

**How the canon reaches the chain.** The chain's stage files do not open `CANON/iam_canon.json` while they run. Every number a reading uses
is in a stamped file under `Runtime Matrices` (or in the atlas folders), and the canon holds the same numbers with their derivation so that
`CANON/canon_check.py` can refuse any file that disagrees. Each canon entry below names the file through which its value reaches a reading,
or says that it reaches none and is printed by the Decoder and the report only.

**Where the files sit.** Paths are relative to `IAMCell_Instrument/chain`. Every run records the size and a SHA-256 prefix of
every file under `Runtime Matrices` in its bundle (`run_sample.py::_versions`), whether or not that run reads it, and the reference door
checks the atlases against their checksums before any reading (`reference_door.py`).

### The canon's constants: IAM's Law at the DNA, and what it is compared with

#### Input: dG_ATP (canon)

**Kind:** measured

**Register:** A10; A16 (each type's own ATP free energy, open)

**What it is:** The free energy one ATP hydrolysis delivers in the cell, one ATP: {{canon:dG_ATP:.0f}} J/mol.

**Physics / equation:** Measured, not derived: the nameplate value of cellular ATP hydrolysis (Nelson and Cox, Lehninger). Tissue measurements by 31P-NMR and magnetic resonance spectroscopy span 53.5 to 61.7 kJ/mol (the canon's band). It stays measured because it is set by the cell's own concentrations of ATP, ADP and phosphate; free ADP is not measured in blood cells, so one ATP is one value for every cell type.

**How the chain uses it:** Reaches every reading only through M (below). No stage file reads it directly.

**Reproduce it:** Read the canon's `band_note` and the cited sources; M follows as below.

**Status:** Stays measured. Each cell type's own ATP free energy is open (A16); the lever sweep of the cell simulator finds that one ATP would have to change 1.42 times to make the spread of healthy types, against 1.15 across tissues, so one ATP does not set each type's level (A8).

#### Input: T_cell (canon)

**Kind:** measured

**Register:** A11

**What it is:** The temperature of the surface that holds the record, the nucleus at body temperature: {{canon:T_cell:.2f}} K.

**Physics / equation:** Measured (37 °C). It stays measured: IAM's Law prices the hold at the holding surface's own temperature, and that temperature is a fact of the body. Through the derived passage (odds about M + 1/2) a nucleus 1 K warmer raises the steady-state maintenance error by a factor 1.003, so temperature differences between cells cannot make the spread of healthy types.

**How the chain uses it:** Reaches every reading only through M.

**Reproduce it:** None to compute.

**Status:** Stays measured.

#### Input: R and k_B (canon)

**Kind:** calculated

**Register:** none (SI constants)

**What it is:** The gas constant R = {{canon:R:.9f}} J/(mol K) and Boltzmann's constant k_B = {{canon:k_B:.6e}} J/K, exact in SI since the 2019 redefinition.

**Physics / equation:** R = N_A k_B. A kT is one thermal kick: {{canon:Landauer_floor_cell:.4e}} J is k_B T ln 2, Landauer's price of one bit at 310.15 K.

**How the chain uses it:** Reach the chain only through M.

**Reproduce it:** `python3 -c "print(6.02214076e23*1.380649e-23)"` gives R.

**Status:** Exact by definition.

#### Input: M_cell (canon)

**Kind:** derived

**Register:** A1 (uses M); A4; A10; A11

**What it is:** IAM's Law at the DNA: the drive ratio of the cell's memory, M = {{canon:M_cell:.2f}} thermal kicks per ATP ({{canon:M_cell_Landauer:.1f}} in Landauer units, M / ln 2).

**Physics / equation:** M = ΔG_ATP / (R T) = 54000 / (8.314462618 × 310.15) = {{canon:M_cell:.2f}}. The moles cancel: one ATP carries {{canon:M_cell:.2f}} kT. Every IAM quantity the chain uses below comes from this one number; the rest of the chain is standard method.

**How the chain uses it:** No stage file reads it; it is built into the derived files below (the gauge's floor, the forward table behind Maintenance reading's derived intercept) and printed by the Decoder and the report.

**Reproduce it:** `python3 -c "print(54000/(8.314462618*310.15))"` → 20.9405.

**Status:** Derived from two measured inputs (ATP and temperature), which stay measured.

#### Input: H_min_cell (canon): the floor

**Kind:** derived

**Register:** A1; M1

**What it is:** The gauge's floor: the least disorder a held mark can carry, {{canon:H_min_cell:.1e}} bits, at steady-state maintenance error 1/(1 + e^M) = {{canon:eps_floor_cell:.3g}}.

**Physics / equation:** A mark held behind a wall of M kicks, one ATP per copy, is lost with probability ε_min = 1/(1 + e^M) = 1/(1 + e^{{canon:M_cell:.2f}}) = {{canon:eps_floor_cell:.3g}}. Its disorder is H(ε_min) = −ε log₂ ε − (1 − ε) log₂(1 − ε) = 2.5 × 10⁻⁸ bits. Established neighbor: the one-step copy limit of Sartori and Pigolotti (2013), lowest error 1/(1 + e^x) for discrimination x kT.

**How the chain uses it:** Read as the gauge's left end from `Runtime Matrices/Gauge/cell_gauge_marks_v1.json` by `report_figs_v4.gauge_png`; no reading divides by it.

**Reproduce it:** `python3 -c "import math; M=54000/(8.314462618*310.15); e=1/(1+math.exp(M)); print(e, -(e*math.log2(e)+(1-e)*math.log2(1-e)))"`.

**Status:** Derived; nothing open.

#### Input: SAM_cost_ATP (canon): the price of one restore

**Kind:** derived

**Register:** A2

**What it is:** The ATP equivalents spent to make one S-adenosylmethionine, the methyl donor of each restore: {{canon:SAM_cost_ATP:.1f}} (range 1.967 to 2.033).

**Physics / equation:** Making SAM spends ATP → AMP + 2 Pi = (ATP → ADP + Pi) + (ADP → AMP + Pi). Adenylate kinase (ATP + AMP ⇌ 2 ADP) links the two bonds, so SAM / ATP = 2 − ΔG_AK / ATP, exactly 2 at adenylate-kinase equilibrium whatever the concentrations; the range allows adenylate kinase within a factor two of equilibrium. Counts only the ATP spent making SAM. The textbook standard free energies give 2.12 (canon SAM_cost_ATP_textbook), kept as a check.

**How the chain uses it:** Built into the drive w = 2M of the paid hold (below); no stage file reads it.

**Reproduce it:** `IAMCell_Instrument/minicell/sam_cost_ak.py`.

**Status:** Derived, given adenylate kinase at equilibrium.

#### Input: W_restore and odds_restore (canon): the paid hold

**Kind:** derived

**Register:** A3; A4

**What it is:** The push behind each restore, W = 2M = {{canon:W_restore:.2f}} kT, and the odds it buys, {{canon:odds_restore:.2f}} restores per loss.

**Physics / equation:** A lost mark is restored by a constant push of two ATP equivalents (register A3: a constant push is the best of 2,000 push profiles two ATP equivalents can buy). The restore is a driven first passage: with the push w = W/kT = 2M = {{canon:W_restore:.2f}} across the step and the Einstein relation fixing the noise, the ratio of restores to losses is odds(w) = (w/2) / (1 − (1 − e^−w)/w) = {{canon:M_cell:.2f}} / (1 − 1/{{canon:W_restore:.2f}}) = {{canon:odds_restore:.2f}}. For a strong push odds ≈ M + 1/2, which is why the result depends only weakly on one ATP and the temperature.

**How the chain uses it:** Built into eps0_candidate and so into the forward table behind Maintenance reading's derived intercept; no stage file reads it.

**Reproduce it:** `python3 -c "import math; M=54000/(8.314462618*310.15); w=2*M; print(w, (w/2)/(1-(1-math.exp(-w))/w))"` → 41.881, 21.4528.

**Status:** Derived. The identification of a mark's loss with the reverse step of the push is the physics claim the blind test checked (met, B cells on watch).

#### Input: eps0_candidate (canon): the steady-state maintenance error from M alone

**Kind:** derived

**Register:** A4; A6; S1

**What it is:** The share of maintained methylated sites lost at any moment when the hold is paid by M alone: {{canon:eps0_candidate:.4f}} per site (0.04386 to 0.04524 over the SAM price's range, canon eps0_candidate_SAM).

**Physics / equation:** Each interval a held mark is lost with probability f and restored with g; the balance settles at ε = f/(f + g) = 1/(1 + g/f) = 1/(1 + odds(2M)) = 1/(1 + {{canon:odds_restore:.2f}}) = {{canon:eps0_candidate:.5f}}. The balance is set by the ratio, not by how often the cell divides; division only sets how fast it is reached. This is a per-site loss. The counter reads a lone-loss share on qualifying molecules, a different quantity, so it is compared with a measurement only after planting molecules at this loss and reading them with the same counter (the forward table, Section 9).

**How the chain uses it:** Not read by any stage file at run time. It is the planted loss of the forward table (a synthetic known-answer script (development record)) that gives Maintenance reading's derived intercept, and the held level 1 − ε0 behind Methylation entropy reading's derived height.

**Reproduce it:** `python3 -c "import math; M=54000/(8.314462618*310.15); w=2*M; o=(w/2)/(1-(1-math.exp(-w))/w); print(1/(1+o))"` → 0.044538.

**Status:** Derived. The blind test (an unseen laboratory, GSE173787, 54 libraries) met by the standard written before the seal, B cells on watch (pull −2.45), none beyond 3. Compare the measured healthy pool, canon eps_healthy_pool.

#### Input: E_hold_candidate and phi_candidate (canon): the holding energy and the held share

**Kind:** derived

**Register:** A4; P4; E7

**What it is:** The energy that holds one mark, E_hold = {{canon:E_hold_candidate:.3f}} kT, and the share of one ATP it is, φ = E_hold / M = {{canon:phi_candidate:.4f}}.

**Physics / equation:** E_hold = kT ln[(1 − ε0)/ε0] = kT ln(odds) = ln {{canon:odds_restore:.2f}} = {{canon:E_hold_candidate:.3f}} kT. φ(M) = ln(odds(2M)) / M = {{canon:phi_candidate:.4f}}; for a strong push φ ≈ ln(M)/M, within 1 % at the cell's M. Measured on 56 healthy cell types: 3.084 kT and 0.1473 (canon E_hold_meth, phi). In plain words: the cell pays in ATP equivalents worth {{canon:M_cell:.2f}} kicks each, and each mark is held at about 3 kicks' worth. The driven-passage odds are the same function as a write ramped slowly against its own clock (kept over lost = (x/2)/(1 - (1 - e^-x)/x)), with x = w = 2M here. Sudden (x -> 0) gives one restore per loss, equal odds; the cell at x = 2M gives about 21, and φ = ln(odds)/M follows. φ is a share of one ATP, not the energy half that a sudden capacitor charge keeps.

**How the chain uses it:** Printed by the Decoder and the report; no stage file reads it.

**Reproduce it:** `python3 -c "import math; print(math.log(21.4528), math.log(21.4528)/20.9405)"`.

**Status:** Derived.

#### Input: England_hold_heat_kT (canon): England's bound, the established neighbor

**Kind:** calculated

**Register:** E7; A4

**What it is:** The least heat that holding a mark at error ε costs per hold interval, by England's bound: {{canon:England_hold_heat_kT:.2f}} kT at ε0.

**Physics / equation:** England (2013, J. Chem. Phys. 139, 121923, eq. 6), from microscopic reversibility: β⟨ΔQ⟩ + ln π(reverse) + ΔS_int ≥ 0, so holding a mark at error ε costs at least kT ln(1/ε) per interval even when nothing changes. At ε0: ln(1/{{canon:eps0_candidate:.5f}}) = {{canon:England_hold_heat_kT:.3f}} kT, which is E_hold plus ln(1/(1 − ε0)) = {{canon:E_hold_candidate:.3f}} + 0.046 kT: an identity on the same ε0, not a second estimate. At the floor ε = 1/(1 + e^M): ln(1 + e^M) = M, exactly one ATP. England supplies the inequality (no M, no ATP, no methylation); IAM supplies M → odds → ε0.

**How the chain uses it:** Printed only; no stage file reads it.

**Reproduce it:** `python3 -c "import math; e=0.0445379; print(math.log(1/e), math.log(1/(1-e)))"`.

**Status:** Calculated (an established bound applied). Still to check: that a held mark's loss is England's reverse transition, and the internal entropy term of a marked against an unmethylated site.

#### Input: E_hold_meth, phi, eps0_meth and H_ref_cell (canon): the measured holding energy

**Kind:** measured

**Register:** A4 (comparison); M2 (H_ref_cell caution)

**What it is:** What 56 healthy cell types actually hold, from the chain's own counts of 153 healthy samples (GSE186458): E_hold = {{canon:E_hold_meth:.3f}} kT per interior opportunity (SD 0.12 across types), φ = {{canon:phi:.4f}}, steady-state maintenance error {{canon:eps0_meth:.5f}}, and its disorder H_ref = {{canon:H_ref_cell:.4f}} bits.

**Physics / equation:** ε measured by the counter (Section 9); E_hold = ln[(1 − ε)/ε]; φ = E_hold / M; H_ref = H(ε). Measured: this is the healthy reference height as read, and it stays measured because it carries each type's own level. H_ref_cell is in sequencing units per interior opportunity, not an array level: it is compared with the derived height only through the same counter.

**How the chain uses it:** Printed by the Decoder in Section 9; no stage file reads it. The file is a synthetic known-answer script (development record) (`holding_energy_q2.py`).

**Reproduce it:** a synthetic known-answer script in the development record.

**Status:** Measured. The earlier instrument-corrected 3.77 kT was made on an older counter and is not carried.

#### Input: eps_healthy_pool (canon)

**Kind:** measured

**Register:** A4; A6

**What it is:** The healthy lone-loss intercept pooled over 197 samples (153 + 54 atlas samples, neurons out): {{canon:eps_healthy_pool:.5f}} (95 % range 0.04375 to 0.04657).

**Physics / equation:** Measured: the intercept of the lone-loss reading at zero loose share across the pooled healthy samples. It is the measured quantity the derived ε0 is compared with on the lone-loss axis, not an input of any reading.

**How the chain uses it:** Not read by the chain.

**Reproduce it:** `doors/data/PHY_050_PERCALL/m_or_m_plus_1.py` (summary `m_or_m_plus_1_summary.txt`).

**Status:** Measured.

#### Input: A_healthy_type_range (canon)

**Kind:** measured

**Register:** A8

**What it is:** Where healthy cell types sit on Maintenance reading, read by the one command on 31 atlas libraries: A from 0.77 (cortical neurons) to 1.07 (striated muscle).

**Physics / equation:** Measured: each type sits at its own fixed A, with no rise over donor age in any non-dividing type; T-cell memory sits above naive inside the same donors. This spread, about 81 % of Maintenance reading's healthy spread, is each type's own level, which the law sets from each cell's own map of loosely held region (a local neighborhood term and a whole-cell term, constants measured once; register A8, answered).

**How the chain uses it:** Not read by the chain. It is why Maintenance reading is commissioned for CD8 T cells only and every other type is labeled development.

**Reproduce it:** `run_sample.py` on the 31 libraries (GSE186458) with its defaults.

**Status:** Measured. Each type's level is register A8, answered: set by the cell's own loose domain through the law's neighborhood terms, whose constants are measured once and whose derivation from M is refinement; ruled out as causes: one ATP, the temperature, the SAM price (energy levers), division rate, a duty-cycle crew form, cooperativity.

#### Input: strand_coupling_maintenance_only and strand_coupling_wild_type (canon)

**Kind:** measured

**Register:** A12

**What it is:** Hairpin (both-strand) counts: fully lost pairs over independent strands, 5.08 to 8.21 with maintenance only and 5.43 to 5.56 in wild type (GSE116482).

**Physics / equation:** Measured; in the three-state balance the ratio equals the restore-rate ratio (half-lost over fully lost pair), which supports one SAM per restore. The reading is interpretation. Distinct from nearest-neighbor coupling along one strand.

**How the chain uses it:** Not read by the chain.

**Reproduce it:** a synthetic known-answer script (development record).

**Status:** Measured.

#### Input: Met_A_floor_EPIC_neutrophil and Met_A_floor_450K_neutrophil (canon)

**Kind:** measured

**Register:** M5

**What it is:** Methylation entropy reading's healthy reference for neutrophils on EPIC v1: H_ref = {{canon:Met_A_floor_EPIC_neutrophil:.5f}} bits; no 450K value is given.

**Physics / equation:** The mean over 6 purified healthy EPIC neutrophil arrays (Salas, GSE110554) of the mean H(β) over the 6,000 identity sites, calibrated by this chain's Stage 1. It stays measured: identity sites are not fully held (healthy levels 0.75 to 0.95 or 0.05 to 0.25), so their healthy disorder is a fact of the cell type, not a consequence of M alone. The key name 'floor' is older than the gauge's marks: it is the middle mark, healthy = 1.

**How the chain uses it:** Reaches the chain through `Runtime Matrices/Met_A_Floors/metA_floors_v1_3.json` (key `floor`), read by `stage_m_met_a.read`.

**Reproduce it:** See that file's entry.

**Status:** Measured; the 6-array base is noted. Held-out precision SD 0.020, 0.983 to 1.045.

#### Input: Met_A_site_rule (canon)

**Kind:** measured

**Register:** M4

**What it is:** Methylation entropy reading's site rule: across-array SD at most 0.05; own mean β 0.75 to 0.95 (methylated) or 0.05 to 0.25 (unmethylated); at most 3,000 per side, most stable first.

**Physics / equation:** The held sides follow from the physics (a loss moves a maintained methylated site toward 0.5, where H is largest); the small spread from the reading itself; the window's ends and the count are operational and stated (Section 5, 'Why these sites').

**How the chain uses it:** Applied when the identity sites were chosen; the chosen sites are in `metA_floors_v1_3.json` and, for every atlas cell, by `stage_metaa_atlas.identity_sites`.

**Reproduce it:** Apply the rule to the 6 purified arrays' Stage 1 values.

**Status:** Measured per cell type on the atlas (M4); partly derivable through A8.

#### Input: MetA_array_held_height (canon)

**Kind:** derived

**Register:** M2; S1; A4

**What it is:** Methylation entropy reading's healthy level at fully maintained methylated sites on the array scale, from M alone: {{canon:MetA_array_held_height:.4f}} array units.

**Physics / equation:** Step 1: the held level in sequencing units is 1 − ε0 = 1 − {{canon:eps0_candidate:.5f}} = 0.95546 (S1, derived as A6). Step 2: arrays read sequencing levels through the atlas's measured transfer (a synthetic known-answer script (development record): monotone, 42 knots, range 0.0089 to 0.9590, worst checked bin 0.018); between its knots 0.955 → 0.9543 and 0.9638 → 0.9590 it maps 0.95546 to about 0.9545. Step 3: that is 0.0044 below the array's saturation 0.959 and inside the transfer's own calibration error, so no array test can resolve it. The strong test is on sequencing (S1, the blind test met).

**How the chain uses it:** Not read by any stage file. Methylation entropy reading on arrays keeps the atlas's measured reference; the derived height is recorded in the canon and the register beside it, flagged not resolvable on arrays.

**Reproduce it:** Interpolate the transfer's knots at 0.95546.

**Status:** Derived; not resolvable on arrays. It is not printed beside array readings.

#### Input: Normal_band (canon)

**Kind:** development

**Register:** A9 (Maintenance reading's band)

**What it is:** The first commissioning's design tolerance for Methylation entropy reading, 0.95 to 1.05, superseded as the definition of Normal and kept so that earlier readings reproduce.

**Physics / equation:** None: a tolerance set by hand and confirmed on healthy arrays. Normal is now each cell's measured healthy width (the atlas's own donors), with 1 the middle. Maintenance reading has its own measured band and never borrows this one.

**How the chain uses it:** Still printed by `stage_m_met_a.read` (constant `NORMAL`) and `conductor_v3._state` until the measured widths (`Runtime Matrices/Met_A_Widths/donor_widths_v1.json`, read by `stage_metaa_atlas.width_state`) replace it.

**Reproduce it:** None.

**Status:** Superseded; to be removed from the printed state when every reading carries its measured width.

#### Input: islands_meter_slope, islands_meter_intercept and islands_writer_error_range (canon)

**Kind:** measured

**Register:** T1; A17

**What it is:** The islands as each library's own meter: islands stray-mark error = {{canon:islands_meter_slope:.2f}} × meter + {{canon:islands_meter_intercept:.4f}} (slope 0.69 to 1.22), and the writer's error at the islands with the meter removed, −0.0002 to 0.0014 per opportunity.

**Physics / equation:** Measured on 53 healthy blood libraries (GSE173787): ordinary least squares of each library's islands error on its meter (conv_fail + tc_err), 2,000 bootstrap resamples. The islands, sites every healthy cell type keeps unmarked, read the meter one for one: the writer leaves essentially no stray marks there, so the islands are an in-sample meter readable from molecule files alone.

**How the chain uses it:** Not subtracted from any reading. The islands count is made by `run_sample.py` (every sequencing reading counts the islands by default, `_site_counts`) (sites from `stage_metaa_atlas.territory_sets`).

**Reproduce it:** a synthetic known-answer script (development record) on `p093_read.csv`.

**Status:** Measured (exploration). The chain does not read each library's meter from its islands.

#### Input: clock_sites_writer_range (canon)

**Kind:** measured

**Register:** C3

**What it is:** The writer's stray-mark level at the epiTOC2 mitotic-clock sites with the meter removed: 0.0164 (monocytes) to 0.0311 (CD8 T) per opportunity, about twice the genome-wide writer level (0.0112 to 0.0147).

**Physics / equation:** Measured on 54 healthy blood libraries: the clock sites are islands where the shield fails, so they carry the writer's error and an accumulated part. The tick per round needs an age series of one type in one laboratory.

**How the chain uses it:** Not read by any reading. The count at these sites is made by `run_sample.py` (every sequencing reading counts the clock sites by default, `_site_counts`) (`Runtime Matrices/Clock_Sites/epitoc2_sites.csv`).

**Reproduce it:** a synthetic known-answer script (development record) (`p094_read.csv`).

**Status:** Measured; the clock tick from the writer's error is register C3 (open, lead).

#### Input: P_neutrophil_IAM_A (canon)

**Kind:** development

**Register:** none (retired position form)

**What it is:** The retired position form of Maintenance reading: 1.1492, H(ε of the other donors)/H(ε0) over 3 granulocyte donors of the published sequencing atlas, valid for that atlas's own pipeline only.

**Physics / equation:** None now: superseded by the self-reference reading (Section 9).

**How the chain uses it:** Read only by the retired Stage Q (`stage_q_iam_a.py`, a development flag) from `Runtime Matrices/IAM_A_Positions/iama_positions_v2.json`.

**Reproduce it:** None.

**Status:** Retired; kept so earlier records reproduce.

### Maintenance reading's files (Section 9)

#### Input: Runtime Matrices/IAM_A_SelfRef/selfref_line_v1.json

**Kind:** measured

**Register:** A4; A6; A7; A8; 

**What it is:** Maintenance reading's line, ε_predicted = firm + slope × L, on the raw held-error axis this counter writes: firm 0.040265 and slope 0.034625 (the Decoder prints them as 0.04026 and 0.03462). No scale factor anywhere.

**Physics / equation:** Measured once on 153 healthy samples of 56 cell types (GSE186458), counted by this same counter. Per cell type: the median loose share L and the opportunity-weighted steady-state maintenance error; across cell types a Theil–Sen line (the median of pairwise slopes). Median distance of a type from the line 0.0025. What the numbers mean: the intercept is derived from M alone through the counter (register A4, A6): 0.0359 at the healthy clustering 1.33, so the stored firm is 1.12 times the derived level in this, the atlas laboratory, while the blind-test laboratory reads 0.96 to 1.03 times it. The slope is measured; about 40 % of it is mixing inside a sample and follows from the pump (A7, partly derived), and the rest is cell type, the same open item as each type's own level (A8).

**How the chain uses it:** `stage_q2_selfref.line` loads the newest `selfref_line_v*.json` (or the version asked for) and refuses it if its payload no longer matches its chain stamp; `predict`, `residual` and `reading` use it; `stage_v4.stage_q2` reads every sample through it, and so does the mixed-specimen path of `run_sample.py`.

**Reproduce it:** `cd IAMCell_Instrument/chain` && `python3 -c "import stage_q2_selfref as Q; J=Q.line(1); print(J['firm'], J['slope'])"`. To rebuild it: `stage_q2_selfref.build_line(per_sample)` on the 153 healthy counts named in the file's stamp (`chain_stamp.inputs`). Check one reading by hand: the test library's steady-state maintenance error 0.034412 at loose share 0.0304 gives 0.034412 / (0.040265 + 0.034625 × 0.0304) = 0.8329.

**Status:** Measured; the chain's default line, loaded by version (`LINE_DEFAULT = 1`), never as the newest file. The derived intercept is read beside it (`derived_reading`, derived_line_v1.json). Making a derived line the default waits on the 12 % between-laboratory offset (open: A5 lead, A8, the meter) and comes together with band v2.

#### Input: Runtime Matrices/IAM_A_SelfRef/derived_line_v1.json

**What it is:** the forward table of the line whose intercept is the steady-state maintenance error from M alone ({{canon:eps0_candidate:.4f}}), read through this
counter at the sample's own clustering (firm_by_coupling), with the measured slope; and eps0 itself, which Methylation entropy reading sequencing's held-site
reading uses.

**How the chain uses it:** `stage_q2_selfref.derived_reading` (stamp checked) gives A_derived beside A when the sample's coupling lies inside
the table's range; outside it, or on a BAM count (no coupling), A_derived is not given and the reason is recorded.
`stage_metaa_atlas.derived_held` reads eps0 from it. Frozen (FROZEN_INPUTS_v4.json).

**Status:** Derived intercept, measured slope; reported beside A, not the default. Becoming the default needs a rehearsal, because it changes the commissioned reading.

#### Input: Runtime Matrices/IAM_A_SelfRef/band_v2.json

**What it is:** the healthy band on the derived line: the 2.5th to 97.5th percentile of A_derived over the healthy atlas libraries read by
the one button, by the same rule as band v1.

**How the chain uses it:** `derived_reading` gives state_derived against it, written to the bundle. Frozen (FROZEN_INPUTS_v4.json).

**Status:** In commissioning: the libraries that set it also set the line (a rehearsal reference). One pooled band; each
type's own position is in development.

#### Analysis: per-type band against band v2, like for like

**What it is:** an analysis, not a chain stage. The question: does judging each healthy cell type against its own measured level (A8's substitute, `type_positions_v1.json`) make Maintenance reading more sensitive without calling healthy libraries abnormal, compared with one pooled band (band v2)?

**How it was done:** 152 the sequencing atlas libraries (GSE186458), each with A_derived from the one-button joint run. For every library, all libraries from its donor stand-in (GEO lab + age + sex; GEO gives no donor id) are removed and both bands are rebuilt. Pooled band: band v2's rule (2.5th-97.5th percentile of all remaining libraries). Per-type band: center m = median A_derived of the remaining libraries of the same type; half-width w = t(0.975, df) x s x sqrt(1 + 1/n), s = the pooled within-type relative spread (0.035, df 94), the GUM prediction interval for one new library. Sensitivity is calculated: the prediction does not depend on steady-state maintenance error, so a rise r multiplies A_derived by (1 + r).

**Results (123 libraries scored; 16 types with fewer than 2 libraries left out):** per-type band 113 of 123 inside (91.9 %), +/-8.5 %, flags an 8.5 % held-error rise in all 43 types. Pooled band 115 of 123 (93.5 %), one window 0.874-1.178, flags a rise of 0.7 % to 46.9 % depending on the type (10 % in 18 of 43); it misses whole healthy types (erythrocyte progenitors 3 of 3 below, central memory CD4 2 of 3 above). The per-type misses are single libraries just past the edge (|z| 2.1-3.4).

**Physics and basis:** the line's intercept is derived from M alone (A1-A4: M = {{canon:M_cell:.2f}}, two ATP equivalents, the slow-write rule, steady-state maintenance error {{canon:eps0_candidate:.5f}}); the slope is partly derived (A7); each type's level (A8) is MEASURED, used as a substitute value (a pseudo-measurement). This is not a derivation of A8.

**Status:** exploration on spent data, not commissioning. Coverage 91.9 % is under the 95 % built for (a between-lab term, about -5 %, from the blind test, is not in it). Donor stand-in, not donor ids. Correction recorded: a first statement called band v2 'commissioned', scored it in-sample and quoted 17.8 % from A = 1; the numbers above replace it. Full record: the development record; rerun: a synthetic known-answer script (development record).

#### Input: Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_{blood,endothelial,epithelial}_v1.npz

**What they are:** the same CpG timing thirds as hg19_cpg_timing_thirds_v1.npz, each built from one family's own ENCODE UW Repli-seq lines:
blood (GM06990, GM12801, GM12812, GM12813, GM12878, K562), endothelial (HUVEC), epithelial (NHEK, MCF-7, HeLa-S3, HepG2). Built on GitHub by.

**How the chain uses them:** `stage_q2_selfref.count_pat_timing_sets` counts Stage Q2's held and gain errors by each family's thirds in one pass;
every sequencing reading records them under `iam_a.sites.timing_by_family`. They never change a reading. Frozen (FROZEN_INPUTS_v4.json).

**Status:** Development (register A8, exploration): does the late excess of immune and endothelial types survive their own timing?

#### Input: Runtime Matrices/Replication_Timing/hg19_cpg_timing_thirds_v1.npz

**What it is:** each hg19 CpG's constitutive replication timing (the mean of the 15 ENCODE UW Repli-seq wavelet signals at the CpG), cut into
early, mid and late thirds by CpG, stored as runs of the CpG index. Built on GitHub from the public tracks by.

**How the chain uses it:** `stage_q2_selfref.count_pat_timing` counts Stage Q2's held and gain errors by the third of each molecule's first CpG,
by `count_pat_sites`' rules; every sequencing reading records the counts under `iam_a.sites.timing`. It never changes a reading.
Frozen (FROZEN_INPUTS_v4.json).

**Status:** Development (register A8L2, the location test): does the spread of steady-state maintenance error between cell types live in
late-copied DNA? The timing is from cell lines, not each type's own.

#### Input: Runtime Matrices/IAM_A_SelfRef/band_v1.json

**Kind:** measured

**Register:** A9; COM-IAMA-054

**What it is:** Maintenance reading's Normal band v1: 0.7787 to 1.0551.

**Physics / equation:** Measured by nature: the 2.5th to 97.5th percentile of 156 pooled healthy readings A = steady-state maintenance error / line prediction (153 from GSE186458, 3 from GSE49627), each through the shape check first. It describes the healthy spread inside the set the line was measured on; it would narrow (from about 0.86 to 1.16 toward 0.94 to 1.07) once each type's own level is derived (A8).

**How the chain uses it:** `stage_q2_selfref.band` loads it and asserts its chain stamp; `stage_v4.stage_q2` gives the state (Normal, above, below) and `stage_v4.counting_error` the counting range's share of its width.

**Reproduce it:** `cd IAMCell_Instrument/chain` && `python3 -c "import stage_q2_selfref as Q; B=Q.band(1); print(B['lo'], B['hi'], B['n'])"`; rebuild with `stage_q2_selfref.build_band(healthy)`.

**Status:** Commissioned on healthy CD8 T cells with line v1 (sealed grand test: 7 of 8 read inside). Band v2 is to be rebuilt on the derived line from the joint run's healthy atlas libraries; until then v1 is shown.

#### Input: Runtime Matrices/IAM_A_SelfRef/shape_reference_v1.json

**Kind:** measured

**Register:** COM-IAMA-053 (a gate; no derivation row)

**What it is:** The sample-shape gate: per healthy cell type the lowest 10th percentile of tile means, and the margin 0.0543.

**Physics / equation:** Measured from the reference, never typed: the margin is the 90th percentile (SHAPE_Q), over the 53 cell types with at least 2 healthy samples, of the within-type spread (max − min) of the tile 10th percentile. The physics reason: a sample whose genome has let go more than any healthy sample of its type is not in a healthy state the line can be read from.

**How the chain uses it:** `stage_q2_selfref.shape_reference` (stamp checked) and `shape_check`: a sample is read only if tile_p10 ≥ min_p10 − margin; `stage_v4.stage_q2` refuses otherwise, with the five-part explanation. Not applied to a mixed specimen.

**Reproduce it:** `stage_q2_selfref.build_shape_reference(records)` on the healthy counts.

**Status:** Measured; a cell type with no healthy reference is not read.

#### Input: Runtime Matrices/IAM_A_Positions/hg19_cpg_chrom_ranges.json

**Kind:** calculated

**Register:** none (genome table)

**What it is:** Each autosome's range of CpG indices in the hg19 CpG dictionary (wgbstools init_genome hg19).

**Physics / equation:** Calculated from the genome sequence: no physics. The counter's tiles are 2,000 consecutive CpG indices, so the tile grid depends only on this numbering; a partial last tile is dropped.

**How the chain uses it:** `stage_q2_selfref.hg19_tiles` with TILE_SOURCE "dictionary" (`run_sample.py --tiles dictionary`, development; the default uses the table HG19_CPGS in the code); Stage Q0 check Q0.2 refuses a `.pat` line outside its chromosome's range.

**Reproduce it:** `wgbstools init_genome hg19`, then read the ranges.

**Status:** Calculated; nothing open.

#### Input: Runtime Matrices/IAM_A_Positions/iama_positions_v*.json (v1, v2)

**Kind:** development

**Register:** none (retired)

**What it is:** The retired position form of Maintenance reading (canon P_neutrophil_IAM_A).

**Physics / equation:** None now.

**How the chain uses it:** Read only by the retired Stage Q (`stage_q_iam_a.py`); `run_sample.py::_versions` records v2's hash in every bundle.

**Reproduce it:** None.

**Status:** Retired, kept so earlier records reproduce.

#### Input: Runtime Matrices/Coupling/coupling_reference_v1.json

**Kind:** measured

**Register:** CP1

**What it is:** Each cell type's healthy nearest-neighbor coupling and the Normal band of coupling-A.

**Physics / equation:** Measured from the array atlas v2.1's healthy sequencing inputs. The quantity: on held molecules, the adjacent pairs of unmethylated calls over what random placement gives each molecule from its own length L and its own number k of unmethylated calls, Σ k(k − 1)/L. Its null, 1 for independent losses, is counted exactly (statistics). Healthy values rise with differentiation: naive T 1.29 to 1.33, central memory 1.43 to 1.44, effector 1.52 to 1.58. No law term enters it; a candidate (development, not used) is that the restore crew works along a stretch, so coupling = 1 + (mean skip length − 1) × (share of losses from skips).

**How the chain uses it:** `stage_coupling.reference` loads it; `stage_coupling.read` gives coupling-A = coupling / healthy coupling of the sample's cell type, with floor 0 and ceiling coupling_max / healthy, both counted, and the state. Development, flagged.

**Reproduce it:** Count the healthy inputs with `run_sample.py --count-only` and take each type's coupling.

**Status:** Development; no law term enters it. If each type's level carries a history term, the healthy reference is to be split by history.

#### Input: Runtime Matrices/Clock_Sites/epitoc2_sites.csv

**Kind:** measured

**Register:** C3

**What it is:** The 163 CpGs of the epiTOC2 mitotic clock (Teschendorff, Genome Medicine 2020), the sites the count reads with 25 CpGs either side.

**Physics / equation:** A published site list (Polycomb-target island CpGs unmethylated in fetal tissue that gain methylation with stem-cell divisions); epiTOC2's own model is β_t = 1 − (1 − δ/2)^t (1 − β_0). Measured, not derived. In IAM's terms these are islands where the shield against the writer fails, so the writer's one-step errors are kept there (C3, lead).

**How the chain uses it:** `run_sample.py --count-only --count-sites epitoc2`: the steady-state maintenance error and the stray-mark (gain) side counted at these sites only, by Stage Q2's own rules (`stage_q2_selfref.count_pat_sites`). Development.

**Reproduce it:** Download the epiTOC2 site list from the paper's supplement.

**Status:** Measured site list; the tick per round from the writer's error is open (C3).

#### Input: Runtime Matrices/Info_Sphere/layout_v5.npz

**Kind:** calculated

**Register:** SP1

**What it is:** The information sphere's frozen layout: every site's id, its point on the globe, the cell type it marks most, the sign and size of that departure and its margin over the next type, the cell list and families, and the atlas's SHA-256.

**Physics / equation:** Established mathematics on the atlas's levels: u = (√b₁…√b_S, √(1−b₁)…√(1−b_S))/√S, a unit vector; distances are the Fisher–Rao (Bhattacharyya) angle arccos(u_i · u_j); construction v5 removes each site's own level (a flat profile at its mean) before projecting onto the three leading directions. No law term enters it.

**How the chain uses it:** `stage_info_sphere.load_layout` (LAYOUT), `groups_of` (regions: each family's clearly marking sites, margin ≥ CLEAR = 0.10, by direction) and `sample_reading` (each region's mean change t_g in the sample's own spread). Built by `run_sample.py --build info-sphere` (`stage_info_sphere.save_layout`).

**Reproduce it:** `python3 interface/run_sample.py --build info-sphere --build-construction v5 --build-input MATRIX --build-out LAYOUT --bundle B.json`.

**Status:** Development: construction test 7 passed; sample test 1 met on distance, not on regions (0 of 27); the null test is not part of this release.

### Methylation entropy reading's and the array stages' files (Sections 2 to 5)

#### Input: Runtime Matrices/Met_A_Floors/metA_floors_v1_3.json

**Kind:** measured

**Register:** M5; M4

**What it is:** Methylation entropy reading's commissioned reference: the 6,000 EPIC identity sites of the healthy neutrophil and the healthy reference H_ref (key `floor`, the middle mark) = {{canon:Met_A_floor_EPIC_neutrophil:.5f}} bits.

**Physics / equation:** Measured: mean H(β) over the identity sites on 6 purified healthy neutrophil arrays (GSE110554; GSE167998 re-deposits the same arrays, each physical array counted once), calibrated by Stage 1. Methylation entropy reading = mean_i H(β_i) / H_ref. It stays measured because identity sites are cell-type marks, not fully maintained methylated sites; the law's derived height applies at fully maintained methylated sites only.

**How the chain uses it:** `stage_m_met_a._floors` (FLOORS) and `stage_m_met_a.read`; `conductor_v3.stage_m_isolated`; the site list also serves `run_sample.py --count-sites` on sequencing.

**Reproduce it:** `cd IAMCell_Instrument/chain` && `python3 stage_m_met_a.py BETAS.csv neutrophils` on a purified array's Stage 1 values (two columns, cpg_id, beta).

**Status:** Measured; commissioned on isolated neutrophils, EPIC v1. Being re-commissioned with the array atlas v2.1 as the only healthy reference.

#### Input: Runtime Matrices/Met_A_Floors/metA_floors_v1_3_loo.csv

**Kind:** measured

**Register:** M5

**What it is:** The held-out precision of Methylation entropy reading's reference: each of the 6 arrays read with the sites re-chosen on the other 5 (0.983 to 1.045, SD 0.020).

**Physics / equation:** Measured; a leave-one-out check of the reference, printed with every isolated reading.

**How the chain uses it:** `stage_m_met_a.precision` (LOO).

**Reproduce it:** Re-choose the sites on 5 arrays by the site rule and read the sixth.

**Status:** Measured.

#### Input: Runtime Matrices/Met_A_Floors/neutrophil_reference_v1_2.json

**Kind:** measured

**Register:** M4; C1

**What it is:** The 6,000 neutrophil identity sites in genomic order, the healthy mean and shrunk SD of H at each, and the Clustering reading's block length (10) and healthy baseline 1.0103.

**Physics / equation:** Measured on the purified neutrophil arrays. The departure map z_i = (H(β_i) − H(ref_i)) / s_i is built on it; the Clustering reading's baseline is statistics.

**How the chain uses it:** `conductor_v3.ref`; the departure map of Stage M and the Clustering reading of Stage MC.

**Reproduce it:** Recompute the per-site H means and SDs on the 6 arrays.

**Status:** Measured.

#### Input: Runtime Matrices/Met_A_Floors/blood_composition_EPIC_v1.json

**Kind:** measured

**Register:** none (standard method)

**What it is:** Stage A's mix matrix: 963 marker sites and 8 blood groups' means at each, and the 8 groups' healthy means at the 6,000 identity sites.

**Physics / equation:** Measured from 91 purified-cell EPIC arrays (GSE110554, GSE167998) through Stage 1. Standard method (non-negative least squares); no IAM physics. The expectation e_i = Σ_g f_g μ_g,i makes Methylation entropy reading in whole blood independent of the person's mix.

**How the chain uses it:** `conductor_v3._bc`, `stage_a_composition`, `stage_m_blood`.

**Reproduce it:** `chain_tests/blood_comp.py`; the rebuild `metaa_rebuild` reproduced every group mean to 5 × 10⁻⁶.

**Status:** Measured; standard method.

#### Input: Runtime Matrices/Met_A_Floors/noise_sites_EPIC_v1.json and noise_gate_EPIC_v1.json

**Kind:** calibrated

**Register:** M3 (the array's own response)

**What it is:** The array's own noise: 48,528 sites every purified blood group holds fixed (each group's mean ≤ 0.03 or ≥ 0.97 and SD ≤ 0.02), and the gate N_max = 0.149.

**Physics / equation:** Calibrated: N is the mean entropy at sites where no blood cell has anything to say, so it measures the instrument, not the cells. N_max is the top of the reference arrays' range.

**How the chain uses it:** `conductor_v3.noise_sites`, `noise_gate`, `noise_index`.

**Reproduce it:** Apply the site rule to the 91 purified arrays; N_max from the reference arrays.

**Status:** Calibrated; stays measured per array.

#### Input: Runtime Matrices/Intake/intake_thresholds_v*.json (v1, v2)

**Kind:** calibrated

**Register:** none (standard method)

**What it is:** Stage 0's limits: control-probe, detection p-value, bead count and call rate thresholds (v1), and the three control-probe limits of the QC hand-off (v2: bisulfite conversion, hybridization, extension).

**Physics / equation:** Instrument limits, no IAM physics: each one states its measured value, its limit and the source of the limit.

**How the chain uses it:** `stage_0_intake._intake_thresholds` loads v1 at import (Stage 0 refuses to start without it); the control-probe gates read v2. `run_sample.py::_versions` records v1's hash.

**Reproduce it:** Read the file; each limit's source is printed with every stop (`run_sample._why`).

**Status:** Calibrated; a bisulfite limit marked provisional in v2 records a failure without stopping the array.

#### Input: Runtime Matrices/Gauge/cell_gauge_marks_v1.json

**Kind:** derived

**Register:** A1; M1

**What it is:** The gauge's marks: the floor 1/(1 + e^M), the Normal band around healthy 1, and saturation (every identity site fully scrambled). Its direction rule, carried in the file's own rule text: the gauge reads writing on the cell's surface; right of Normal is less fidelity toward the full surface (where cancer sits, identity kept), left of Normal is more fidelity than healthy, toward the floor, and below the floor identity can no longer be held.

**Physics / equation:** Floor and ceiling derived (A1, M1): floor H(1/(1 + e^M)) = {{canon:H_min_cell:.1e}} bits; ceiling one bit per site at β = 0.5. Healthy = 1 is measured (each reading's own reference).

**How the chain uses it:** `report_figs_v4.gauge_png` draws every mark from it; nothing is typed in the drawing code.

**Reproduce it:** Compute the floor from M (canon H_min_cell).

**Status:** Derived; already in the chain.

#### Input: Runtime Matrices/Met_A_Widths/donor_widths_v1.json

**Kind:** measured

**Register:** A9 (the same idea for Methylation entropy reading); M4

**What it is:** Each cell's healthy width on Methylation entropy reading, measured on the array atlas v2.1's own donors read by the one command.

**Physics / equation:** Measured by nature: Normal is 1 ± k widths with k = t(0.975, n − 1) × √(1 + 1/n) for n donors, the prediction interval for one new reading.

**How the chain uses it:** `stage_metaa_atlas.width_state` (arrays).

**Reproduce it:** Read the atlas donors through `run_sample.py` and take each cell's SD about 1.

**Status:** Measured; replaces the 0.95 to 1.05 tolerance as each cell's reading carries it.

#### Input: Runtime Matrices/Atlas_V21/sequencing_term_v1.json

**Kind:** calibrated

**Register:** M3; S1 (the bridge between scales)

**What it is:** The atlas's measured conversion of an array-scale level to sequencing units for the published sequencing atlas: sequencing = −0.0902 + 1.1026 × atlas level, clipped to 0 to 1.

**Physics / equation:** Calibrated: arrays read unmarked sites near 0.055 where sequencing reads 0 (each array's offset, M3), so a sequencing sample is compared with the atlas only after this term.

**How the chain uses it:** `stage_metaa_atlas.seq_units`: Methylation entropy reading for a sorted cell, for each cell in a mix, and the regions, on sequencing.

**Reproduce it:** Fit atlas level against the published sequencing atlas at the shared sites (the atlas's own build record).

**Status:** Calibrated.

#### Input: Runtime Matrices/CScore_Limits/cell_factors_v1.json and platform_term_450k.json

**Kind:** measured

**Register:** C1

**What it is:** The Clustering reading's limits: each cell's factor over the derived limit (neutrophils 1.0314 from 57 donors in 7 laboratories; monocytes 1.0062 from 40 donors in 6), and the 450K platform term.

**Physics / equation:** The derived limit is statistics, not IAM's Law: for scattered departures the block statistic is 1 with a band from independence (0.894 to 1.111 over 6,000 sites in blocks of 10). Healthy neutrophils carry a little real clustering in every laboratory, which the measured factor carries.

**How the chain uses it:** `stage_metaa_atlas._cs_cell_factor` and `cscore_limits`.

**Reproduce it:** One-sided 95 % prediction limit of C over the derived limit on the atlas's donors.

**Status:** Measured; statistics.

### The sequencing atlas's files (Section 21) and the sequenced sample's references

#### Input: Runtime Matrices/Seq_Atlas/metaa_seq_reference_v1.parquet (and .json)

**Kind:** measured

**Register:** M4; S1; Part I (Methylation entropy reading sequencing)

**What it is:** Methylation entropy reading's healthy reference on sequencing: per cell and identity site (cell, probe, cpg), the healthy level and the two sealed halves' values.

**Physics / equation:** Counted, not fitted, from the 153 healthy sequencing inputs behind the array atlas v2.1 (a synthetic known-answer script (development record)), each with its sealed donor half. Measured: the healthy level at a cell's identity sites is the atlas's per-type level. At fully maintained methylated sites the law predicts 1 − ε0 in sequencing units (register S1, derived as A6); identity sites are not all fully held, so the reference stays the measured level.

**How the chain uses it:** `stage_seq_atlas.metaa_reference_of` (METAA_REF), `noise_check`, `noise_at_identity`, `beta_vs_pat`, `identity_side_table`; `run_sample.py --seq-ref auto`, on by default for sequencing input ('the sequencing atlas as ruler').

**Reproduce it:** `run_sample.py --build seq-metaa-ref` on the atlas pieces (the build named in the file's .json).

**Status:** Measured. Using the derived held level where a reading is at fully maintained methylated sites, recorded beside the atlas level, is a chain item still to check.

#### Input: Runtime Matrices/Seq_Atlas/deconv_reference_v1.parquet and deconv_reference_mk_dev.parquet (and .json)

**Kind:** measured

**Register:** D1

**What it is:** The IAM-Deconvolver's reference for sequenced samples: per site and cell, μ and sd (spread 'full'), without (v1) and with (mk_dev) the provisional megakaryocyte column.

**Physics / equation:** Counted, not fitted, from the 153 healthy sequencing inputs behind the array atlas v2.1 (a synthetic known-answer script (development record)), each with its sealed donor half. Standard method (weighted non-negative least squares); not a law quantity.

**How the chain uses it:** `stage_seq_atlas.deconv_reference_of` (DECONV_REF) as `stage_v4.stage_d21` takes it; `run_sample.py` reads with `deconv_reference_mk_dev.parquet` by default (`--deconv-ref`), or a rebuilt atlas's `deconv_reference_v1.parquet` with `--seq-atlas-dir`.

**Reproduce it:** `run_sample.py --build seq-deconv-ref` (`--build-with-mk` keeps the megakaryocyte column).

**Status:** Measured; commissioned on arrays for four blood cells (share error 0.016); sequencing shares are development.

#### Input: Runtime Matrices/Seq_Atlas/array_sites/ (meth, reads, donor_sd and mu _part1-3.parquet, array_sites.json)

**Kind:** measured

**Register:** M4; T2

**What it is:** The sequencing atlas at the array atlas v2.1's sites, in three parts per column: methylated reads, reads, the donors' spread, and the pooled level.

**Physics / equation:** Counted, not fitted, from the 153 healthy sequencing inputs behind the array atlas v2.1 (a synthetic known-answer script (development record)), each with its sealed donor half. Levels are uint16 × 10,000, 65535 blank, nothing filled; the pooled level is meth / reads with its exact 95 % range.

**How the chain uses it:** `stage_seq_atlas` (ARRAY_COLS): the in-mix readings on sequencing, `domain_disorder` (each cell's level, disorder and donor spread at the domains), and `sphere_columns`, which turns these counts into the sphere columns below.

**Reproduce it:** `run_sample.py --build seq-array-cols` on the atlas pieces.

**Status:** Measured. The domains' healthy level is derivable as Maintenance reading's steady-state maintenance error at each site's loose share (T2, a lead); today it is read against the atlas.

#### Input: Runtime Matrices/Seq_Atlas/sphere_cols/ (mu, mu_lo, mu_hi, mu_se, donor_sd _part1-3.parquet, sites.parquet, sphere_cols.json, sphere_cols_build.json)

**Kind:** calculated

**Register:** SP1; M4

**What it is:** The sky sphere's input in the array atlas v2.1's layout: each cell's pooled level, the 95 % range of its average, its standard error and the donors' spread.

**Physics / equation:** Calculated from the array_sites counts (`range_of_average`); nothing fitted. A site measured by fewer of a cell's donors is not told apart.

**How the chain uses it:** `stage_seq_atlas.bridge` (SPHERE_DIR) and the report globe; `sphere_columns` writes it.

**Reproduce it:** `run_sample.py --build seq-sphere-cols`.

**Status:** Calculated, development.

#### Input: Runtime Matrices/Seq_Atlas/noise_cols/

**Kind:** calculated

**Register:** none (noise maps, statistics)

**What it is:** The sequencing atlas's two noise maps at the array atlas v2.1's sites: halfA, halfB (the sealed donor halves) and readA, readB (two random halves of every donor's reads, seed 20261029). The chain folder holds the README only; the columns are built with `--build seq-noise-cols`.

**Physics / equation:** Map 1 = donor half A − half B (donor difference plus counting); map 2 = read half A − read half B (counting only); their mean squares' difference is the healthy donor-to-donor part, measured.

**How the chain uses it:** `stage_seq_atlas.noise_maps`, `noise_check`, `noise_minkowski`, `noise_null` (NOISE_DIR).

**Reproduce it:** `run_sample.py --build seq-noise-cols`.

**Status:** Calculated, development.

#### Input: Runtime Matrices/Seq_Atlas/held_reference_v1.parquet (and .json)

**Kind:** measured

**Register:** A6; S1; A8

**What it is:** Each healthy cell's steady-state maintenance error tile by tile (2,000-CpG tiles), as counts: lone errors and their chances, all donors and each sealed half.

**Physics / equation:** Counted, not fitted, from the 153 healthy sequencing inputs behind the array atlas v2.1 (a synthetic known-answer script (development record)), each with its sealed donor half. Counts by Stage Q2's own rules (`count_pat_tile_errors`, even and odd lines). Measured: the per-type rates carry each type's own level (A8), which is not derived yet.

**How the chain uses it:** `stage_seq_atlas.iama_in_mix` (HELD_REF): Maintenance reading for a mixed sample, A = Σ_tiles steady-state maintenance errors / Σ_tiles (opportunities × Σ_cells share × the cell's healthy held-error rate there); healthy reads 1. Built by `held_reference`.

**Reproduce it:** `run_sample.py --count-only --count-tiles` on each input, then `run_sample.py --build seq-held` (`stage_seq_atlas.held_reference(samples, out)`).

**Status:** Measured, development. The one-line reading of Section 9 needs no atlas; this reference serves the reading in a mix.

#### Input: Runtime Matrices/Seq_Atlas/floor_sites_v1.parquet and input_floors_v1.parquet (and .json)

**Kind:** measured

**Register:** A15; A17; T1; S2

**What it is:** The library floor: the sites where every cell of the sequencing atlas has at least 20 reads and a pooled level ≤ 0.05 (unmarked) or ≥ 0.95 (marked), and every atlas input's own floor there.

**Physics / equation:** Measured. An opposite call at these sites (methylated at an unmarked site, unmethylated at a marked one) is counted as the library's own. Physics on each side: at unmarked sites it is the writer's one selection step, 1/(1 + D) with D 47.4 to 80 (0.0123 to 0.0207, A15), plus the meter (conv_fail + tc_err, A17); at marked sites a held loss also reads as an opposite call, so the marked side carries the steady-state maintenance error.

**How the chain uses it:** `stage_seq_atlas.library_floor`, `floor_by_position`, `identity_side_table` (FLOOR_SITES); `input_floors`, `floors_of`, `half_floor` (INPUT_FLOORS). Development, flagged.

**Reproduce it:** `run_sample.py --build seq-floor`, then `--build seq-input-floors`.

**Status:** Measured; the common and class library floors failed their own tests and stay off by default.

#### Input: Runtime Matrices/Seq_Atlas/metaa_half_counts/, metaa_donor_counts/, metaa_inner_reference/ and terr_half_counts/ (*_v1.parquet, metaa_inner_reference_t3)

**Kind:** measured

**Register:** M4; S2; T1

**What it is:** Counts behind Methylation entropy reading and the regions on sequencing: each cell's methylated and total reads at its identity sites per sealed half (metaa_half_counts) and per donor (metaa_donor_counts), the same without the molecules' end calls (metaa_inner_reference; t3 trims three), and the island probes' reads per half (terr_half_counts).

**Physics / equation:** Counted, not fitted, from the 153 healthy sequencing inputs behind the array atlas v2.1 (a synthetic known-answer script (development record)), each with its sealed donor half. Counts, never ratios. The end calls are the library's own chemistry, the end meter calibrated per library (S2).

**How the chain uses it:** `stage_seq_atlas.metaa_half_counts` and `metaa_reference_of` (METAA_COUNTS_DIR), `metaa_donors_of` (METAA_DONORS_DIR), `metaa_inner_of` and `ref_compare` (METAA_INNER), `terr_counts_of` (TERR_DIR; the counted island expectation, on by default).

**Reproduce it:** `run_sample.py --build seq-metaa-counts`, `--build seq-metaa-donors`, `--build seq-metaa-inner`, `--build seq-terr-halves`.

**Status:** Measured, development.

#### Input: Runtime Matrices/Provisional_References/megakaryocytes_v*.json and .parquet (v1, v2)

**Kind:** development

**Register:** D1

**What it is:** A provisional megakaryocyte column for the Deconvolver, beside the array atlas v2.1 (which has none).

**Physics / equation:** Measured from megakaryocyte sequencing reads: version 2 takes the level from the shrunk proportion (m + 1/2)/(n + 1), carries the counting spread through the atlas's inverse transfer, and keeps sites with at least 5 reads. Not a law quantity.

**How the chain uses it:** `stage_v4.stage_d21_provisional` (`stage_provisional.with_provisional`), on by default as `--provisional megakaryocytes`; `run_sample._id_collides` reads the column names so a typed id cannot erase a cell's name.

**Reproduce it:** `stage_provisional.column_v2`.

**Status:** Development; recorded beside the atlas's shares, never in place of them.

#### Input: a synthetic known-answer script (development record) (outside Runtime Matrices)

**Kind:** calibrated

**Register:** M2; M3

**What it is:** The smooth transfer curve between sequencing levels and the array scale with which the array atlas v2.1 was built.

**Physics / equation:** Calibrated: measured once on cells both platforms measured. Through it, the law's held level 1 − ε0 = 0.95546 maps to about 0.9545 array units (the bounded table `transfer_bounded_v21.json`), 0.0044 below saturation 0.959.

**How the chain uses it:** `stage_m_met_a.derived_baseline` (TRANSFER): the PCHIP curve through its knots, inverted on a grid of 200,001 points. Development. (The Deconvolver's laboratory spread comes from `transfer_v21_final.json` in the same folder, Section 7.)

**Reproduce it:** Interpolate its knots.

**Status:** Calibrated; it lives in a test-record folder and belongs in `Runtime Matrices`.

### Every other file under Runtime Matrices

#### Input: Runtime Matrices: every other file (no IAM quantity rides on it)

**Kind:** development

**Register:** none

**What it is:** Atlas_V21/sex_chromosome_sites_v21.json, sky_order_v21.npz, territories_seq_band_v1.json; Celltype_Marker/ (README.md, detection_panel_v3.json, iamatlas_celltype_markers_v0_2.json, iamatlas_celltype_markers_v0_3_TRIAL.json, percell_exclusivity_v0.json, twin_family_thresholds_v1.json); Development/ (dev_foreign_placenta_EPIC_v1.json, dev_metA_450K_neutrophils_v0.json, dev_selftare_450K_v0.json); Directional Panel/ (bidirectional_decomposition.py, directional_panels_v1_0.json); Met_A_Floors/README.md, metA_floors_v1_2_ALLCELLS_development.json, neutrophil_reference_v1_1.json; Patient_CMB/ (README.md, build_healpix_mapping.py, iamatlas_cpg_to_healpix_nside128.npz, presence_floors_v1.json); Report/report_text.json; Stage_T/atlas_ruler_v1.json, selftare_typeII_EPIC_v1.json; trace_detection_panel_v1.json; the README files of the Seq_Atlas folders.

**Physics / equation:** None of these carries a number derived from IAM's Law. They are site lists, display orders, report text, retired references and development panels, read by other modules (`reference_globes.py`, `report_v4.py`, `stage_metaa_atlas.py`, `stage_toolkit.py`, `stage_t_selftare.py` and others), each described in the Decoder entry of the function that loads it.

**How the chain uses it:** Recorded by size and hash in every bundle (`run_sample.py::_versions`). `metA_floors_v1_2_ALLCELLS_development.json` is named by `stage_m_met_a.py` as kept for development and not read there.

**Reproduce it:** Each file's builder is named in its own Decoder entry.

**Status:** Each is described where it is loaded; none needs a derivation.

[Contents](README.md) · [Previous](DC_01_where_iam_s_law_is_in_the_chain.md) · [Next](DC_03_the_deconvolver_decides_what_is_in_a_sample_.md)
