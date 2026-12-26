[Contents](README.md) · [Previous](DC_33_18b_iam_s_information_sphere_development.md) · [Next](DC_35_19_the_reference_globes_and_the_series_runne.md)

## 18c. IAM's Law from M: `stage_law_constants.py`
Every number of IAM's Law the chain uses for the cell is computed here, from four inputs, by the law's own equations; no stage, report page or document types one. The module is generated from IAM's derivation record (the same record the book's derivation is written from) and carries its fingerprint; the chain's physics audit (CANON/physics_audit.py, run before every push) re-evaluates every equation independently, checks the inputs against the canon, and refuses any law value typed anywhere else in the chain.

Inputs, each with its source: the in-cell free energy of ATP hydrolysis, 54 kJ/mol (Nelson and Cox 2017; measured in tissue at 53.5-61.7 kJ/mol), body temperature 310.15 K, and the exact SI constants N_A and k_B. From these: one ATP M = {{canon:M_cell:.2f}} kT; the floor 1/(1 + e^M) = {{canon:eps_floor_cell:.3g}}; the work per restore w = 2M = {{canon:W_restore:.2f}} kT (one SAM, two ATP equivalents); the restore odds g/f = (w/2)/(1 - (1 - e^-w)/w) = {{canon:odds_restore:.2f}} (the slow-write rule); the law's steady-state maintenance error 1/(1 + g/f) = {{canon:eps0_candidate:.5f}}; the held energy ln(g/f) = {{canon:E_hold_candidate:.3f}} kT; the share of each ATP kept as hold E_hold/M = {{canon:phi_candidate:.4f}}; the cell's restore balance (1 + f/g)/3 = {{canon:Q_cell:.4f}} (derived given the IAM identification); the domain law's amount 2 phi; and the gauge's fixed marks (Koide 1/3 and 2/3, the pump's 1/3, equal odds 1/2).

The module also gives every value at the two ends of the measured ATP band (BAND), so the gauge's own uncertainty from one ATP can be printed beside a reading.

### stage_law_constants.py::law
law(**inputs) returns every derived quantity of IAM's Law for the cell from the inputs, by the equations listed in the module (EQUATIONS), in order. Called with no arguments it uses the measured inputs; called with another ATP or temperature (for example law(DG_ATP=57100.0) for a tissue whose ATP free energy was measured at 57.1 kJ/mol) it gives that cell's law, by the same equations. The module's constants (M, FLOOR, W, G_OVER_F, EPS_LAW, E_HOLD, PHI, PHI_COMPACT, Q_CELL, N_TYPICAL, BALANCE_AT_FLOOR and the rest) are law() at the measured inputs; BALANCE_AT_FLOOR is the restore balance at the floor, (1 + exp(-M))/3, since lost/held = e^-M there, and N_TYPICAL = 2 PHI counts both strands of a CpG pair, each restored by its own transfer; TAGS gives each one's standing (derived, derived given the IAM identification, measured) and SOURCES its plain meaning and book reference. DATABASE_FINGERPRINT is the fingerprint of IAM's derivation record the module was generated from, checked by the physics audit; DG_ATP_BAND is the measured range of the in-cell free energy of ATP hydrolysis (tissue measurements, CANON dG_ATP band), from which BAND gives each constant's range.

The law module's table of LAW FUNCTIONS, generated from IAM-Web's formula nodes by lawdb (never typed by hand): each row is a name, its parameters (a sample's own quantities) and the law's expression in the module's derived constants. EPS_DOMAIN(X, LS) = 1/(1 + exp(E_HOLD - Q_CELL (1 - LS) ln(X / L_STAR))), the steady-state maintenance error the law expects at a firm unit of domain looseness X in a sample of loose share LS (eq:EPS_DOMAIN; used by stage_law_expect). LND_SHIFT(L, LREF) = ln((1 - LREF)/(1 - L)), the rise of the writer's selection step ln D with the sample's own loose share, coefficient 1 from one ATP budget over the held share (eq:LND_SHIFT; derived; used by stage_bare_side's score). Each function is also exposed as a module-level callable of the same name; physics_audit re-evaluates every row against IAM-Web.

### stage_law_constants.py::EPS_DOMAIN
Generated from IAM-Web eq:EPS_DOMAIN (never edited here). EPS_DOMAIN(X, LS) = 1 / (1 + exp(E_HOLD - Q_CELL (1 - LS) ln(X / L_STAR))): a firm site's steady-state maintenance error at its domain's looseness X in a cell of loose share LS, from M alone

`EPS_DOMAIN(X, LS) = 1 / (1 + exp(E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::LND_SHIFT
Generated from IAM-Web eq:LND_SHIFT (never edited here). LND_SHIFT(L, LREF) = ln((1 - LREF) / (1 - L)): the rise of the writer's selection step ln D with the sample's own loose share L from its cell type's layout loose share LREF; one ATP budget over the held share, coefficient 1 from the law

`LND_SHIFT(L, LREF) = log((1 - LREF) / (1 - L))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::NB_BARE
Generated from IAM-Web eq:NB_BARE (never edited here). NB_BARE(KAPPA, L) = KAPPA Q_CELL (1 - L): the unmethylated side's amount, kappa times the methylated side's (link 3)

`NB_BARE(KAPPA, L) = KAPPA * Q_CELL * (1 - L)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### CANON/law_formula_check.py
Finds law formulas typed by hand in the chain. Any arithmetic in a chain stage on a law-module value (LC.NAME, or a module-level alias of one) is a law formula: it must be a function on IAM-Web, generated into the law module (stage_law_constants.py), and called, so that no stage carries its own copy of the law that can go stale. Exempt: a law function's own call, and passing a value through. Usage: `python3 CANON/law_formula_check.py [CHAIN_DIR] [--json OUT]`; it exits 1 when any hit is found, and it expects 0. CANON/physics_audit.py runs it on every push.
### stage_law_constants.py::LND_DOMAIN
Generated from IAM-Web eq:LND_DOMAIN (never edited here). LND_DOMAIN(X, L, KAPPA) = LND_LEVEL + NB_BARE (1 - ln(X / L_STAR)): the law's writer's selection step ln D at an unmethylated site whose domain looseness is X, in a cell of loose share L and response kappa

`LND_DOMAIN(X, L, KAPPA) = LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::STRAY_DOMAIN
Generated from IAM-Web eq:STRAY_DOMAIN (never edited here). STRAY_DOMAIN(X, L, KAPPA) = 1 / (1 + exp(LND_DOMAIN)): the law's reference level at an unmethylated site (the stray level)

`STRAY_DOMAIN(X, L, KAPPA) = 1 / (1 + exp(LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::LND_LAW
Generated from IAM-Web eq:LND_LAW (never edited here). LND_LAW(NB, L, LREF) = LND_LEVEL + NB + ln((1 - LREF)/(1 - L)): the law's ln D for one sample read through l* = 1/e, from its own bare amount NB, its loose share L and the cell's layout loose share LREF. NB is the sample's own measured amount, held fixed in the shift term; a change of NB with the loose share is carried by NB itself

`LND_LAW(NB, L, LREF) = LND_LEVEL + NB + log((1 - LREF) / (1 - L))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::A_CONTROL_FREE
Generated from IAM-Web eq:A_CONTROL_FREE (never edited here). A_CONTROL_FREE(RATE, EPS) = RATE/(ATLAS_TERM_LAW EPS): a steady-state maintenance error read against the law's steady-state maintenance error, on the atlas laboratory's term

`A_CONTROL_FREE(RATE, EPS) = RATE / (ATLAS_TERM_LAW * EPS)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::COINS_OF_PUSH
Generated from IAM-Web eq:COINS_OF_PUSH (never edited here). COINS_OF_PUSH(X) = X/M: a push of X kicks in ATP equivalents (one ATP = M kicks)

`COINS_OF_PUSH(X) = X / M` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::DRIVE_SLOPE
Generated from IAM-Web eq:DRIVE_SLOPE (never edited here). DRIVE_SLOPE(L) = -DRIVE_COEF (1 - L): ATP equivalents per restore against ln(looseness), the law's slope (link 2)

`DRIVE_SLOPE(L) = -DRIVE_COEF * (1 - L)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::E_DOMAIN
Generated from IAM-Web eq:E_DOMAIN (never edited here). E_DOMAIN(X, LS) = E_HOLD - Q_CELL (1 - LS) ln(X / L_STAR): the law's held energy (kT) at a firm site whose domain looseness is X, in a cell of loose share LS (EPS_DOMAIN = 1/(1 + e^E_DOMAIN))

`E_DOMAIN(X, LS) = E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::E_OF_EPS
Generated from IAM-Web eq:E_OF_EPS (never edited here). E_OF_EPS(EPS) = ln((1 - EPS)/EPS): the energy held per mark, in kT, for a steady-state maintenance error EPS (Boltzmann's two-state odds)

`E_OF_EPS(EPS) = log((1 - EPS) / EPS)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::KAPPA_OF
Generated from IAM-Web eq:KAPPA_OF (never edited here). KAPPA_OF(E, T) = (1 - E) + T: the unmethylated side's response from active demethylation (TET) share E and the traffic power T (link 3). When E is read back from a sample's own kappa and T (E = 1 + T - kappa) it is a reading, not a test of this form; the form is tested only against an independent measure of erasure (5hmC per tissue, TET knockouts), which is in the sealed test plan

`KAPPA_OF(E, T) = (1 - E) + T` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::LND_AT_LSTAR
Generated from IAM-Web eq:LND_AT_LSTAR (never edited here). LND_AT_LSTAR(A, NB) = A - NB ln(l*): the sample's bare line read at l* = 1/e (intercept A, amount NB)

`LND_AT_LSTAR(A, NB) = A - NB * log(L_STAR)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::LSTAR_OF_E0
Generated from IAM-Web eq:LSTAR_OF_E0 (never edited here). LSTAR_OF_E0(E0, LS) = exp((E0 - E_HOLD)/(Q_CELL (1 - LS))): the looseness at which a sample's own held-energy line E0 - n ln x meets E_HOLD (its own l*, read beside the derived 1/e). Defined for a loose share LS below 1 and a sample line with a nonzero amount; at LS = 1 there is no held surface and no l* to read

`LSTAR_OF_E0(E0, LS) = exp((E0 - E_HOLD) / (Q_CELL * (1 - LS)))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::N_HELD
Generated from IAM-Web eq:N_HELD (never edited here). N_HELD(L) = Q_CELL (1 - L): the methylated side's amount at loose share L (link 1d)

`N_HELD(L) = Q_CELL * (1 - L)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::ODDS_OF_PUSH
Generated from IAM-Web eq:ODDS_OF_PUSH (never edited here). ODDS_OF_PUSH(X) = (X/2)/(1 - (1 - e^-X)/X): the slow-write rule, restore-to-loss odds of a constant paid push of X kicks (the same rule as G_OVER_F at X = W)

`ODDS_OF_PUSH(X) = (X / 2) / (1 - (1 - exp(-X)) / X)` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::PHI_OF_ODDS
Generated from IAM-Web eq:PHI_OF_ODDS (never edited here). PHI_OF_ODDS(ODDS) = ln(ODDS)/M: the share of each ATP held, from observed held-to-lost odds

`PHI_OF_ODDS(ODDS) = log(ODDS) / M` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::Q_BARE
Generated from IAM-Web eq:Q_BARE (never edited here). Q_BARE = (1 + exp(-LND_LEVEL - n_b))/3: Koide's number of the unwritten record at l* = 1/e (kept = unwritten, lost = a stray write, lost/kept = 1/D); with n_b at the sample's own value

`Q_BARE(NB) = (1 + exp(-LND_LEVEL - NB)) / 3` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::OPERATING_HALFWIDTH
Generated from IAM-Web eq:OPERATING_HALFWIDTH (never edited here). OPERATING_HALFWIDTH(SE, W) = 2 sqrt(SE^2 + W^2): the normal operating range's half-width in ln around the reference point, from the sample's own metering uncertainty SE and the person-to-person width W (k = 2); readings beyond it are exceedances

`OPERATING_HALFWIDTH(SE, W) = 2 * exp(0.5 * log(SE ** 2 + W ** 2))` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::EPS_LAB
Generated from IAM-Web eq:EPS_LAB (never edited here). EPS_LAB(EPS) = ATLAS_TERM_LAW x EPS: the law's steady-state maintenance error as the atlas laboratory's counter reads it at the reference point (the laboratory's term enters on held molecules, where it is measured)

`EPS_LAB(EPS) = ATLAS_TERM_LAW * EPS` []. Called by the chain's stages; the physics audit re-evaluates it on every push.

### stage_law_constants.py::WITHIN_PERSON_HALFWIDTH
Generated from IAM-Web eq:WITHIN_PERSON_HALFWIDTH: 2 sqrt(SE^2 + (1 - PERSON_SHARE) W^2 (1 + 1/K)), the k = 2 half-width in ln of a reading against the same person's own (K other cells of one sample, or K = 1 earlier sample). The person's sixth cancels; the five sixths that belong to each cell and library remain.

### stage_law_constants.py::SHARED_OFFSET_HALFWIDTH
Generated from IAM-Web eq:SHARED_OFFSET_HALFWIDTH: 2 sqrt(SE^2 + PERSON_SHARE W^2 + (1 - PERSON_SHARE) W^2 / K), the k = 2 half-width in ln of the mean of a sample's K cells around 1: the person's sixth is shared by all cells and does not average away; each cell's own five sixths does.

### stage_law_sphere.py::pileup_mask

A unit read deeper than PILEUP_X (10) times the sample's median calls per unit is a depth pile-up, usually a repeat where reads from many places stack, and is left out of every pooled hold reading and the hold alarm. A chain rule, not physics. Before this the whole-sample and per-job hold pooled only units with at least 200 held chances, which at atlas depth were mostly pile-ups (steady-state maintenance error 0.079 on the known-answer library), so a healthy library read 1.73 times its own line. With pile-ups out the same library reads 0.04253, against Maintenance reading's 0.042375 over the whole genome; 5 and 20 times the median give the same to 0.0001. The whole-sample and per-job records also carry the halves (the angle between the two strands' levels over its counting floor).

### stage_law_sphere.py::count_pat_units.flush
Adds the buffered (CpG, weight) pairs into the per-unit sums and empties the buffers.

[Contents](README.md) · [Previous](DC_33_18b_iam_s_information_sphere_development.md) · [Next](DC_35_19_the_reference_globes_and_the_series_runne.md)
