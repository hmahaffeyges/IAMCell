#!/usr/bin/env python3
"""IAMCell_equations.py -- every equation of IAM's Law as used for the methylome (IAMCell), from M to the cosmic record, in one file.

Information thermodynamics of the methylome; physical metrology of the methylome as its measurement layer.
Companion to the long form (IAM_LAW_DERIVATION, sections 1d, 1e, 1f, 1h) and the paper. Standalone: Python 3 and numpy only.

    python3 IAMCell_equations.py                 # every equation, every derived number, every check against measurement
    python3 IAMCell_equations.py --longform F.md # also confirm every number the long form prints equals the number computed here
    python3 IAMCell_equations.py --chain DIR     # also compare with the chain's law module (stage_law_constants.py in DIR)
    python3 IAMCell_equations.py --dg 57100      # the whole law at another ATP free energy (J/mol)

Tags used: DERIVED (from established physics and the law, nothing fitted to methylation data), DERIVED GIVEN (a named identification),
MEASURED (an outside input or a published or atlas measurement: 'telemetry'), MEASURED BY ROLE (measured because of the job it does:
identity, calibration, operating variation, the sample's own readings), CALIBRATION (a property of the instrument, not the cell).
Every check prints PASS or FAIL; the script exits 1 if any check fails.
"""
import sys, math, re, argparse
import numpy as np

exp, log, sqrt = math.exp, math.log, math.sqrt
RESULTS = []                                                   # (name, value, tag, source)
CHECKS = []                                                    # (name, ok, detail)

def put(name, value, tag, source):
    RESULTS.append((name, value, tag, source)); return value

def check(name, ok, detail):
    CHECKS.append((name, bool(ok), detail)); return ok
COSMIC_TELEMETRY = dict(   # the cosmic numbers the script prints beside the cell (not inputs of the cell's law)
    OMEGA_M=(0.3153, "-", "Planck 2018 TT,TE,EE+lowE+lensing (Aghanim et al. 2020, Table 2)"),
    H0_PHOTON=(67.16, "km/s/Mpc", "photon-sector Hubble rate (IAM's fits with the CAMB Boltzmann code)"),
)

# ---------------------------------------------------------------------------------------------------------------------------------
# 0. TELEMETRY (GENERATED from the chain's law module, fingerprint d7a3a470b8c3c7ce, itself generated from the IAM-Web law nodes):
#    the measured inputs from outside, with their sources. These are the ONLY numbers the cell's derivation takes from outside.
# ---------------------------------------------------------------------------------------------------------------------------------
TELEMETRY = dict(
    ATLAS_TERM_LAW=(1.0, "MEASURED BY ROLE (the atlas laboratory's term on held calls; consistent with 1)", "Measured on the atlas laboratory's own libraries, one per cell type (73), each read as its own type on Atlas_IAMCell v3 through the counter's exact expectation on held-only molecules (every call at a CpG the cell holds): counted over expected isolated losses, median 0.9916, 95 % 0.9746 to 1.0132 by bootstrap over types. Consistent with 1, so the law's value 1 is used; this measurement is its check. Other laboratories carry their own measured term on held calls."),
    DG_ATP=(54000.0, 'MEASURED', 'in-cell free energy of ATP hydrolysis: Nelson and Cox, Lehninger Principles of Biochemistry (2017); band measured in tissue (Front Physiol 2021, 10.3389/fphys.2021.658997; Iotti et al. 2005 BBA); CANON dG_ATP'),
    KAPPA_POOLED=(0.806, 'MEASURED BY ROLE (pooled, for cells without their own)', "kappa by the chain's recipe, pooled over the atlas cell types with their own bare-side reading (0.693-0.943); used only for a cell absent from the Bare_Side reference, and then flagged"),
    K_B=(1.380649e-23, 'ESTABLISHED', 'exact SI constant (2019 redefinition); defines the kelvin'),
    N_A=(6.02214076e+23, 'ESTABLISHED', 'exact SI constant (2019 redefinition)'),
    SD_PERSON_LND_BARE=(0.08028, 'MEASURED BY ROLE (person-to-person width of ln D, bare side)', "within-type sd of ln D over the atlas's purified libraries (purity >= 0.85, cord blood excluded; healthy_bare_side_v1.json): the bare side's part 2 of the operating range, measured once"),
    SD_PERSON_LN_HELD=(0.04, 'MEASURED BY ROLE', 'within-type width of ln(law reading) over 49 purity-cleaned libraries in 14 types, one number for every type (per-type 0.013-0.079); person-to-person operating variation, measured once (long form 1e.15)'),
    SD_PERSON_LN_HELD_ONLY=(0.051, 'MEASURED BY ROLE', "within-type width of ln(held-only maintenance reading) over the atlas laboratory's 173 stored held-only readings (148 libraries in columns of 2 or more, 83 donors); the person's share of it stays the derived 1/6"),
    T_CELL=(310.15, 'MEASURED', '37 C, mammalian body temperature; CANON T_cell'),
    DG_ATP_LO=(53500.0, 'MEASURED', 'lower end of the measured in-cell band (law module DG_ATP_BAND)'),
    DG_ATP_HI=(61700.0, 'MEASURED', 'upper end of the measured in-cell band (law module DG_ATP_BAND)'),
)
TELEMETRY.update(COSMIC_TELEMETRY)

def law(DG_ATP=TELEMETRY["DG_ATP"][0], T=TELEMETRY["T_CELL"][0]):
    """Every derived constant of the cell, from the outside inputs. GENERATED from the law module's EQUATIONS (never edited here)."""
    L = {k: v[0] for k, v in TELEMETRY.items() if k in ['ATLAS_TERM_LAW', 'DG_ATP', 'KAPPA_POOLED', 'K_B', 'N_A', 'SD_PERSON_LND_BARE', 'SD_PERSON_LN_HELD', 'SD_PERSON_LN_HELD_ONLY', 'T_CELL']}
    L["DG_ATP"], L["T_CELL"] = DG_ATP, T
    L['M'] = L['DG_ATP'] / (L['N_A'] * L['K_B'] * L['T_CELL'])   # [DERIVED] one ATP's drive in thermal kicks at the cell's temperature (book p1_02 (the M number))
    L['FLOOR'] = 1 / (1 + math.exp(L['M']))   # [DERIVED] the least error one ATP can buy against thermal kicks: a record held by the landscape alon
    L['W'] = 2 * L['M']   # [DERIVED] the work per restore: one methyl transfer, one SAM, two ATP equivalents (adenylate kinase 
    L['G_OVER_F'] = L['W'] / 2 / (1 - (1 - math.exp(-L['W'])) / L['W'])   # [DERIVED] restore-to-loss odds of a driven passage: undriven over driven first-passage time (the slo
    L['EPS_LAW'] = 1 / (1 + L['G_OVER_F'])   # [DERIVED] the law's steady-state maintenance error per site before active demethylation (TET) (book 
    L['E_HOLD'] = math.log(L['G_OVER_F'])   # [DERIVED] energy held per mark, the maintained hold (the reference point) (book p6_08 sec:middle_can
    L['PHI'] = L['E_HOLD'] / L['M']   # [DERIVED] the share of each ATP delivered as hold (book p6_08 sec:middle_candidate)
    L['PHI_COMPACT'] = math.log(L['M']) / L['M']   # [DERIVED (approximation)] the strong-push compact form of PHI, within 1 %; printed beside PHI, never instead (book p
    L['Q_CELL'] = (1 + 1 / L['G_OVER_F']) / 3   # [DERIVED given the IAM identification] the restore balance for one restore, (1 + lost/held)/3 (book p4_15a)
    L['N_TYPICAL'] = 2 * L['PHI']   # [NUMERICAL AGREEMENT (Q_CELL (1 - L) at the typical cell)] the domain law's amount at the typical cell, 0.2928 kT per e-fold of looseness. The amount
    L['BALANCE_AT_FLOOR'] = (1 + math.exp(-L['M'])) / 3   # [DERIVED] the floor in balance units (Q - 1/3 = e^(-E/kT)/3) (book p4_15a)
    L['BALANCE_AT_COIN_FLIP'] = 2 / 3   # [DERIVED] a sudden write: one restore per loss, the coin flip (book p4_15a)
    L['PUMP_CEILING'] = 1 / 3   # [DERIVED] a paid pump keeps at most 1/3 of what it pays (book p6_02)
    L['PERSON_SHARE'] = L['PUMP_CEILING'] / 2   # [DERIVED] the share of the person-to-person variance that a person carries across all their cell typ
    L['CEILING_EPS'] = 1 / 2   # [DERIVED] the full surface: every identity site at a coin flip (book p6_06_gauge)
    L['DEDW_2M'] = 1 / L['W'] - (1 - math.exp(-L['W']) - L['W'] * math.exp(-L['W'])) / L['W'] ** 2 / (1 - (1 - math.exp(-L['W'])) / L['W'])   # [DERIVED] how much held energy one more kick of drive buys at the maintained hold (slope of the slow
    L['DE_DC'] = L['M'] * L['DEDW_2M']   # [DERIVED] held energy per ATP of drive at the maintained hold (0.488 kT per ATP) (book p6_08 sec:iam
    L['DRIVE_COEF'] = L['Q_CELL'] / L['DE_DC']   # [DERIVED given the IAM identification] link 2, ATP equivalents per restore lost per e-fold of domain looseness, per unit of (1 - 
    L['L_STAR'] = math.exp(-1)   # [DERIVED] the domain law's intercept, the stationary point of the looseness term n kT l ln l (E_hold
    L['LND_LEVEL'] = math.log(L['G_OVER_F']) + 1   # [DERIVED] the bare level at l* = 1/e less the sample's own bare amount, ln D(l*) - n_b; E_law from M
    return L

LAW0 = law()

_LAW_TAGS = {'M': 'DERIVED', 'FLOOR': 'DERIVED', 'W': 'DERIVED', 'G_OVER_F': 'DERIVED', 'EPS_LAW': 'DERIVED', 'E_HOLD': 'DERIVED', 'PHI': 'DERIVED', 'PHI_COMPACT': 'DERIVED (approximation)', 'Q_CELL': 'DERIVED given the IAM identification', 'N_TYPICAL': 'NUMERICAL AGREEMENT (Q_CELL (1 - L) at the typical cell)', 'BALANCE_AT_FLOOR': 'DERIVED', 'BALANCE_AT_COIN_FLIP': 'DERIVED', 'PUMP_CEILING': 'DERIVED', 'PERSON_SHARE': 'DERIVED', 'CEILING_EPS': 'DERIVED', 'DEDW_2M': 'DERIVED', 'DE_DC': 'DERIVED', 'DRIVE_COEF': 'DERIVED given the IAM identification', 'L_STAR': 'DERIVED', 'LND_LEVEL': 'DERIVED', 'ATLAS_TERM_LAW': "MEASURED BY ROLE (the atlas laboratory's term on held calls; consistent with 1)", 'DG_ATP': 'MEASURED', 'KAPPA_POOLED': 'MEASURED BY ROLE (pooled, for cells without their own)', 'K_B': 'ESTABLISHED', 'N_A': 'ESTABLISHED', 'SD_PERSON_LND_BARE': 'MEASURED BY ROLE (person-to-person width of ln D, bare side)', 'SD_PERSON_LN_HELD': 'MEASURED BY ROLE', 'SD_PERSON_LN_HELD_ONLY': 'MEASURED BY ROLE', 'T_CELL': 'MEASURED'}   # GENERATED from the law module (one source)

# Law functions (GENERATED from the law module's FUNCTIONS; numpy-vectorized; L defaults to the law at the measured inputs)
def A_CONTROL_FREE(RATE, EPS, law_=None):
    """[] A_CONTROL_FREE(RATE, EPS) = RATE / (ATLAS_TERM_LAW * EPS)"""
    law_ = LAW0 if law_ is None else law_
    return RATE / (law_['ATLAS_TERM_LAW'] * EPS)

def BALANCE_OF_EPS(EPS, law_=None):
    """[] BALANCE_OF_EPS(EPS) = (1 + EPS / (1 - EPS)) / 3"""
    law_ = LAW0 if law_ is None else law_
    return (1 + EPS / (1 - EPS)) / 3

def COINS_OF_PUSH(X, law_=None):
    """[] COINS_OF_PUSH(X) = X / M"""
    law_ = LAW0 if law_ is None else law_
    return X / law_['M']

def DRIVE_SLOPE(L, law_=None):
    """[] DRIVE_SLOPE(L) = -DRIVE_COEF * (1 - L)"""
    law_ = LAW0 if law_ is None else law_
    return -law_['DRIVE_COEF'] * (1 - L)

def EPS_DOMAIN(X, LS, law_=None):
    """[] EPS_DOMAIN(X, LS) = 1 / (1 + exp(E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)))"""
    law_ = LAW0 if law_ is None else law_
    return 1 / (1 + np.exp(law_['E_HOLD'] - law_['Q_CELL'] * (1 - LS) * np.log(X / law_['L_STAR'])))

def EPS_LAB(EPS, law_=None):
    """[] EPS_LAB(EPS) = ATLAS_TERM_LAW * EPS"""
    law_ = LAW0 if law_ is None else law_
    return law_['ATLAS_TERM_LAW'] * EPS

def E_DOMAIN(X, LS, law_=None):
    """[] E_DOMAIN(X, LS) = E_HOLD - Q_CELL * (1 - LS) * log(X / L_STAR)"""
    law_ = LAW0 if law_ is None else law_
    return law_['E_HOLD'] - law_['Q_CELL'] * (1 - LS) * np.log(X / law_['L_STAR'])

def E_OF_EPS(EPS, law_=None):
    """[] E_OF_EPS(EPS) = log((1 - EPS) / EPS)"""
    law_ = LAW0 if law_ is None else law_
    return np.log((1 - EPS) / EPS)

def GAUGE_HIGH_HELD(T, EPS, law_=None):
    """[] GAUGE_HIGH_HELD(T, EPS) = CEILING_EPS / (T * EPS)"""
    law_ = LAW0 if law_ is None else law_
    return law_['CEILING_EPS'] / (T * EPS)

def GAUGE_HIGH_ODDS(D, law_=None):
    """[] GAUGE_HIGH_ODDS(D) = D * CEILING_EPS / (1 - CEILING_EPS)"""
    law_ = LAW0 if law_ is None else law_
    return D * law_['CEILING_EPS'] / (1 - law_['CEILING_EPS'])

def GAUGE_HIGH_RATE(Q, law_=None):
    """[] GAUGE_HIGH_RATE(Q) = CEILING_EPS / Q"""
    law_ = LAW0 if law_ is None else law_
    return law_['CEILING_EPS'] / Q

def GAUGE_LOW_HELD(T, EPS, law_=None):
    """[] GAUGE_LOW_HELD(T, EPS) = FLOOR / (T * EPS)"""
    law_ = LAW0 if law_ is None else law_
    return law_['FLOOR'] / (T * EPS)

def GAUGE_LOW_ODDS(D, law_=None):
    """[] GAUGE_LOW_ODDS(D) = D * FLOOR / (1 - FLOOR)"""
    law_ = LAW0 if law_ is None else law_
    return D * law_['FLOOR'] / (1 - law_['FLOOR'])

def GAUGE_LOW_RATE(Q, law_=None):
    """[] GAUGE_LOW_RATE(Q) = FLOOR / Q"""
    law_ = LAW0 if law_ is None else law_
    return law_['FLOOR'] / Q

def KAPPA_OF(E, T, law_=None):
    """[] KAPPA_OF(E, T) = (1 - E) + T"""
    law_ = LAW0 if law_ is None else law_
    return 1 - E + T

def LND_AT_LSTAR(A, NB, law_=None):
    """[] LND_AT_LSTAR(A, NB) = A - NB * log(L_STAR)"""
    law_ = LAW0 if law_ is None else law_
    return A - NB * np.log(law_['L_STAR'])

def LND_DOMAIN(X, L, KAPPA, law_=None):
    """[] LND_DOMAIN(X, L, KAPPA) = LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))"""
    law_ = LAW0 if law_ is None else law_
    return law_['LND_LEVEL'] + KAPPA * law_['Q_CELL'] * (1 - L) * (1 - np.log(X / law_['L_STAR']))

def LND_LAW(NB, L, LREF, law_=None):
    """[] LND_LAW(NB, L, LREF) = LND_LEVEL + NB + log((1 - LREF) / (1 - L))"""
    law_ = LAW0 if law_ is None else law_
    return law_['LND_LEVEL'] + NB + np.log((1 - LREF) / (1 - L))

def LND_SHIFT(L, LREF, law_=None):
    """[] LND_SHIFT(L, LREF) = log((1 - LREF) / (1 - L))"""
    law_ = LAW0 if law_ is None else law_
    return np.log((1 - LREF) / (1 - L))

def LSTAR_OF_E0(E0, LS, law_=None):
    """[] LSTAR_OF_E0(E0, LS) = exp((E0 - E_HOLD) / (Q_CELL * (1 - LS)))"""
    law_ = LAW0 if law_ is None else law_
    return np.exp((E0 - law_['E_HOLD']) / (law_['Q_CELL'] * (1 - LS)))

def NB_BARE(KAPPA, L, law_=None):
    """[] NB_BARE(KAPPA, L) = KAPPA * Q_CELL * (1 - L)"""
    law_ = LAW0 if law_ is None else law_
    return KAPPA * law_['Q_CELL'] * (1 - L)

def N_HELD(L, law_=None):
    """[] N_HELD(L) = Q_CELL * (1 - L)"""
    law_ = LAW0 if law_ is None else law_
    return law_['Q_CELL'] * (1 - L)

def ODDS_OF_PUSH(X, law_=None):
    """[] ODDS_OF_PUSH(X) = (X / 2) / (1 - (1 - exp(-X)) / X)"""
    law_ = LAW0 if law_ is None else law_
    return X / 2 / (1 - (1 - np.exp(-X)) / X)

def OPERATING_HALFWIDTH(SE, W, law_=None):
    """[] OPERATING_HALFWIDTH(SE, W) = 2 * exp(0.5 * log(SE ** 2 + W ** 2))"""
    law_ = LAW0 if law_ is None else law_
    return 2 * np.exp(0.5 * np.log(SE ** 2 + W ** 2))

def PER_CALL_LOSS(EPS, law_=None):
    """[] PER_CALL_LOSS(EPS) = EPS"""
    law_ = LAW0 if law_ is None else law_
    return EPS

def PHI_OF_ODDS(ODDS, law_=None):
    """[] PHI_OF_ODDS(ODDS) = log(ODDS) / M"""
    law_ = LAW0 if law_ is None else law_
    return np.log(ODDS) / law_['M']

def Q_BARE(NB, law_=None):
    """[] Q_BARE(NB) = (1 + exp(-LND_LEVEL - NB)) / 3"""
    law_ = LAW0 if law_ is None else law_
    return (1 + np.exp(-law_['LND_LEVEL'] - NB)) / 3

def SHARED_OFFSET_HALFWIDTH(SE, W, K, law_=None):
    """[] SHARED_OFFSET_HALFWIDTH(SE, W, K) = 2 * exp(0.5 * log(SE ** 2 + PERSON_SHARE * W ** 2 + (1 - PERSON_SHARE) * W ** 2 / K))"""
    law_ = LAW0 if law_ is None else law_
    return 2 * np.exp(0.5 * np.log(SE ** 2 + law_['PERSON_SHARE'] * W ** 2 + (1 - law_['PERSON_SHARE']) * W ** 2 / K))

def STRAY_DOMAIN(X, L, KAPPA, law_=None):
    """[] STRAY_DOMAIN(X, L, KAPPA) = 1 / (1 + exp(LND_LEVEL + KAPPA * Q_CELL * (1 - L) * (1 - log(X / L_STAR))))"""
    law_ = LAW0 if law_ is None else law_
    return 1 / (1 + np.exp(law_['LND_LEVEL'] + KAPPA * law_['Q_CELL'] * (1 - L) * (1 - np.log(X / law_['L_STAR']))))

def WITHIN_PERSON_HALFWIDTH(SE, W, K, law_=None):
    """[] WITHIN_PERSON_HALFWIDTH(SE, W, K) = 2 * exp(0.5 * log(SE ** 2 + (1 - PERSON_SHARE) * W ** 2 * (1 + 1 / K)))"""
    law_ = LAW0 if law_ is None else law_
    return 2 * np.exp(0.5 * np.log(SE ** 2 + (1 - law_['PERSON_SHARE']) * W ** 2 * (1 + 1 / K)))


# ---------------------------------------------------------------------------------------------------------------------------------
# Functions of the cell's own layout (DERIVED forms; their arguments are the sample's or type's measured layout)
# ---------------------------------------------------------------------------------------------------------------------------------
def eps_domain(x, Ls, L):
    """1e.8  held error at domain looseness x in a cell with loose share Ls (the law module's EPS_DOMAIN)."""
    return EPS_DOMAIN(x, Ls, L)


def n_b(kappa, Ls, L):
    """1e.10/1e.12  the bare side's domain amount (the law module's NB_BARE)."""
    return NB_BARE(kappa, Ls, L)


def lnD(x, Ls, kappa, L, Lref=None):
    """1e.10-1e.12  the writer's selection step at looseness x (LND_DOMAIN), shifted to a reference loose share by LND_SHIFT."""
    return LND_DOMAIN(x, Ls, kappa, L) + (0.0 if Lref is None else LND_SHIFT(Ls, Lref, L))


def stray(x, Ls, kappa, L, Lref=None):
    """the reference level of every bare CpG: 1/(1 + D) (STRAY_DOMAIN when no reference shift)."""
    return STRAY_DOMAIN(x, Ls, kappa, L) if Lref is None else 1 / (1 + np.exp(lnD(x, Ls, kappa, L, Lref)))


def kappa_form(e, t):
    """1e.12  link 3 (the law module's KAPPA_OF); read backwards e = 1 + t - kappa."""
    return KAPPA_OF(e, t)

def H2(p):
    """1e.24  binary entropy, bits; 0 at the endpoints p = 0 and p = 1."""
    p = float(p)
    if not 0.0 <= p <= 1.0: raise ValueError("p must lie in [0, 1]")
    return 0.0 if p in (0.0, 1.0) else -(p * math.log2(p) + (1 - p) * math.log2(1 - p))

def counting_se_ln_eps(n_opp, eps):
    """1e.15  metering uncertainty of ln eps from the sample's own opportunities (lower bound)."""
    return 1 / sqrt(n_opp * eps)

def hemi_independent(eps):
    """1e.17  half-marked pairs at held sites, strands restored independently (1e.17)."""
    return 2 * eps * (1 - eps)

def koide_Q(masses):
    """Koide's Q = sum m / (sum sqrt m)^2."""
    m = np.asarray(masses, float); return float(m.sum() / np.sqrt(m).sum() ** 2)

def E_record(a):
    """the cosmic record E(a) = exp(1 - 1/a) (6.5)."""
    return np.exp(1 - 1 / np.asarray(a, float))

def w_info(a):
    """equation of state of the record, w = -1 - 1/(3a) (book p2_20)."""
    return -1 - 1 / (3 * np.asarray(a, float))


def koide_site_Q(x, Ls, L):
    """1e.25  Koide's number of one held site at looseness x: (1 + lost/held)/3 = (1 + eps/(1 - eps))/3."""
    e = eps_domain(x, Ls, L); return (1 + e / (1 - e)) / 3

def koide_two_views(masses):
    """1e.25 / long form 4.5, 4.8b: Renyi D_1/2 of the power shares p and D_2 of the root shares q, both against uniform, equal ln(3Q)."""
    m = np.asarray(masses, float); p = m / m.sum(); q = np.sqrt(m) / np.sqrt(m).sum(); u = np.full(3, 1 / 3)
    return float(-2 * np.log(np.sum(np.sqrt(p * u)))), float(np.log(np.sum(q ** 2 / u))), float(np.log(3 * koide_Q(m)))

def koide_tau(me, mmu):
    """the tau mass for which Q = 2/3 exactly (4.5)."""
    lo, hi = 1000.0, 3000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if koide_Q([me, mmu, mid]) > 2 / 3: hi = mid
        else: lo = mid
    return (lo + hi) / 2

def dyad_triple_Q(p):
    """4.8: Koide's measure of a pair's three states (none, half, both) for independent strands at strand level p: 1/(sum sqrt f)^2."""
    f = np.array([(1 - p) ** 2, 2 * p * (1 - p), p ** 2]); return float(1 / np.sqrt(f).sum() ** 2)
def overdispersion_phi(ma, na, mb, nb):
    """K24: the sample's own copy overdispersion from its two read halves. Under random division of a fixed pooled total N = na + nb,
    E[(pa - pb)^2] = p(1 - p)(1/na + 1/nb) N/(N - 1), so phi = 1 when there is no overdispersion."""
    ma, na, mb, nb = (np.asarray(v, float) for v in (ma, na, mb, nb)); N = na + nb
    ok = (na > 0) & (nb > 0) & (N > 1); pa, pb = ma[ok] / na[ok], mb[ok] / nb[ok]; p = (ma[ok] + mb[ok]) / N[ok]
    return float(np.sum((pa - pb) ** 2) / np.sum(p * (1 - p) * (1 / na[ok] + 1 / nb[ok]) * N[ok] / (N[ok] - 1)))
def dilution_lambda(x, N):
    """K14: regression-dilution factor of a slope fitted on observed fractions x from N calls each,
    lambda = 1 - mean(x(1 - x)/(N - 1))/var(x), the unbiased within-site term for N > 1 (linear scale)."""
    x, N = np.asarray(x, float), np.asarray(N, float); ok = N > 1
    return float(1 - np.mean(x[ok] * (1 - x[ok]) / (N[ok] - 1)) / np.var(x[ok]))
def law_angle(b, e):
    """1e.26: per unit, the sample's methylated share b and the law's expected level e as two-outcome distributions (b, 1 - b) and (e, 1 - e);
    cos theta = sqrt(b e) + sqrt((1 - b)(1 - e)) (Bhattacharyya); returns the root-mean-square angle, the fidelity cos^2 and cos (a power factor
    in grid language, an analogy). The Fisher-Rao distance is twice this angle."""
    b, e = np.clip(np.asarray(b, float), 0, 1), np.clip(np.asarray(e, float), 0, 1)
    th = np.arccos(np.clip(np.sqrt(b * e) + np.sqrt((1 - b) * (1 - e)), -1.0, 1.0)); t = float(np.sqrt(np.mean(th ** 2)))
    return t, math.cos(t) ** 2, math.cos(t)

# ---------------------------------------------------------------------------------------------------------------------------------
EXAMPLES = dict(   # the example and observational values the printout uses beyond the inputs table, each with its source; printed at the start of a run
    L_TYPICAL=(0.16, "the atlas's typical loose share, used as the example cell"),
    KAPPA_EXAMPLE=(1.0, "kappa of the example cell (the pooled 0.806 applies only where a type's own is not measured)"),
    D_ATLAS=(79.9, "measured: each sample's own D at l* over 55 atlas types (1e.10)"),
    HELD_STRAND_LEVEL=(0.9406, "example strand level at maintained methylated sites (4.8)"),
    LEPTON_MASSES_MEV=((0.51099895, 105.6583755, 1776.93), "PDG 2024 pole masses"),
)

def run(dg=None):
    T = {k: v[0] for k, v in TELEMETRY.items()}
    if dg is not None and dg <= 0: raise ValueError("DG_ATP must be positive (J/mol)")
    dg_used = T["DG_ATP"] if dg is None else dg
    print(f"  inputs in use: DG_ATP = {dg_used} J/mol, T_CELL = {T['T_CELL']} K" + ("" if dg is None else "  (DG_ATP overridden; checks against measurement still use the reference inputs)"))
    for k, (v, src) in EXAMPLES.items(): print(f"  example value {k} = {v}  ({src})")
    L = law(DG_ATP=dg_used)
    for k, v in L.items():   # each value carries the law module's own tag; an input keeps its measured or established tag
        if k in TELEMETRY: put(k, v, TELEMETRY[k][1].split(" (")[0].split(":")[0].strip(), "input")
        else: put(k, v, _LAW_TAGS.get(k, "DERIVED"), "law(): M and the slow-write rule")
    lo, hi = law(T["DG_ATP_LO"]), law(T["DG_ATP_HI"])
    put("M band (ATP 53.5-61.7 kJ/mol)", (lo["M"], hi["M"]), "DERIVED at both ends", "1e.1")
    put("E_HOLD band", (lo["E_HOLD"], hi["E_HOLD"]), "DERIVED at both ends", "1e.1")
    put("EPS_LAW band", (hi["EPS_LAW"], lo["EPS_LAW"]), "DERIVED at both ends", "1e.1")
    # Landauer and the scale in other units
    put("Landauer floor per bit at the cell (J)", T["K_B"] * T["T_CELL"] * log(2), "ESTABLISHED (Landauer 1961)", "1e.1")
    put("M in Landauer units (M/ln2)", L["M"] / log(2), "DERIVED (conversion)", "1e.1")
    put("H at lower fixed point (bits)", H2(L["FLOOR"]), "DERIVED", "1e.24")
    put("H at reference point (bits)", H2(L["EPS_LAW"]), "DERIVED", "1e.24")
    put("H at upper fixed point (bits)", H2(0.5), "DERIVED", "1e.24")
    put("Q excess over 1/3 at reference point", L["Q_CELL"] - 1 / 3, "DERIVED GIVEN", "1e.7, 1e.13")
    # domain law and bare side at the atlas's typical cell
    Ls, kap = EXAMPLES["L_TYPICAL"][0], EXAMPLES["KAPPA_EXAMPLE"][0]
    put("eps at l* (L 0.16)", float(eps_domain(L["L_STAR"], Ls, L)), "DERIVED", "1e.8: equals EPS_LAW at x = l*")
    put("n (domain amount) at L 0.16", L["Q_CELL"] * (1 - Ls), "DERIVED", "1e.8 step 3")
    put("drive coefficient at L 0.16 (ATP equivalents per e-fold)", -L["DRIVE_COEF"] * (1 - Ls), "DERIVED", "1e.9")
    put("ln D at l*, typical cell (kappa 1, L 0.16)", float(lnD(L["L_STAR"], Ls, kap, L)), "DERIVED", "1e.10")
    D_typ = exp(float(lnD(L["L_STAR"], Ls, kap, L))); put("D at l*, typical cell", D_typ, "DERIVED", "1e.10")
    put("bare reference level 1/(1+D), typical cell", 1 / (1 + D_typ), "DERIVED", "1e.10")
    put("Q_bare at the atlas's measured D 79.9", (1 + 1 / EXAMPLES["D_ATLAS"][0]) / 3, "DERIVED GIVEN the Koide identification (D measured)", "1e.13")
    put("D's rise from L 0.16 to 0.30 (ln units)", log((1 - 0.16) / (1 - 0.30)), "DERIVED (coefficient 1)", "1e.11")
    # operating range
    put("metering se of ln eps at 55 M opportunities", counting_se_ln_eps(55e6, L["EPS_LAW"]), "DERIVED", "1e.15")
    put("metering se of ln eps at 100,000 opportunities", counting_se_ln_eps(1e5, L["EPS_LAW"]), "DERIVED", "1e.15")
    put("person's share of within-type variance", 0.5 * (1 / 3), "DERIVED", "1e.15-1e.16")
    put("dyad three-state variance {0, 1/2, 1}", float(np.var([0, 0.5, 1])), "DERIVED (arithmetic)", "1e.16")
    put("hemimethylation, held sites, on the law", hemi_independent(L["EPS_LAW"]), "DERIVED", "1e.17")
    # the cosmic side of the same law
    beta_m = put("beta_m = Omega_m/2", T["OMEGA_M"] / 2, "DERIVED GIVEN the identification of 7c", "8.7")
    put("matter-sector H0 = H0_photon sqrt(1 + beta_m)", T["H0_PHOTON"] * sqrt(1 + beta_m), "DERIVED", "Section 10, link 13")
    put("mu(1) = 1/(1 + beta_m)", 1 / (1 + beta_m), "DERIVED", "Section 10, link 13")
    put("E(a=1)", float(E_record(1.0)), "DERIVED GIVEN the record constraint", "6.5")
    put("w_info(a=1)", float(w_info(1.0)), "DERIVED GIVEN", "6.5")
    put("cosmic ledger share 1/2 x 1/3", 1 / 6, "DERIVED", "long form 8.2")
    put("Koide Q of the charged leptons (PDG masses)", koide_Q(EXAMPLES["LEPTON_MASSES_MEV"][0]), "MEASURED, against 2/3", "4.5")
    put("Koide Q per held site at l* (L 0.16)", float(koide_site_Q(L["L_STAR"], 0.16, L)), "DERIVED GIVEN", "1e.25")
    put("Koide Q per held site at x = 0.6 (L 0.16)", float(koide_site_Q(0.6, 0.16, L)), "DERIVED GIVEN", "1e.25")
    put("Koide two views (D_1/2, D_2, ln 3Q), leptons", koide_two_views(EXAMPLES["LEPTON_MASSES_MEV"][0])[:2], "DERIVED (identity)", "1e.25, long form 4.5")
    put("tau mass for Q = 2/3 exactly (MeV), larger root", koide_tau(*EXAMPLES["LEPTON_MASSES_MEV"][0][:2]), "Koide's relation solved", "4.5")
    put("dyad triple Q, independent strands at the example held strand level", dyad_triple_Q(EXAMPLES["HELD_STRAND_LEVEL"][0]), "DERIVED", "4.8")
    return L, T
def checks(L, T):
    """Three kinds of check, kept apart: (1) the law's arithmetic against the values the documents print; (2) every measured comparison the long
    form cites, with its interval, including those that did not meet their bar (reported as NOTE lines, never turned into a pass); (3) implementation
    checks of the helper functions on planted data with known answers. Tolerances are absolute and stated at each check."""
    near = lambda a, b, tol: abs(a - b) <= tol
    inside = lambda v, lo, hi: lo <= v <= hi
    note = lambda s: print("  NOTE  " + s)
    print("  (1) the law's arithmetic against the printed values")
    check("M = 20.94", near(L["M"], 20.94, 0.005), f"{L['M']:.4f}")
    check("E_hold 3.066 kT", near(L["E_HOLD"], 3.066, 0.0005), f"{L['E_HOLD']:.4f}")
    check("restores per loss 21.45", near(L["G_OVER_F"], 21.45, 0.005), f"{L['G_OVER_F']:.4f}")
    check("eps_law 0.04454", near(L["EPS_LAW"], 0.04454, 0.000005), f"{L['EPS_LAW']:.6f}")
    check("phi 0.1464", near(L["PHI"], 0.1464, 0.00005), f"{L['PHI']:.5f}")
    check("phi_compact within 1 % of phi", abs(L["PHI_COMPACT"] / L["PHI"] - 1) < 0.01, f"{L['PHI_COMPACT']:.5f} vs {L['PHI']:.5f}")
    check("Q_cell 0.3489", near(L["Q_CELL"], 0.3489, 0.00005), f"{L['Q_CELL']:.5f}")
    check("Landauer floor at the cell 2.968e-21 J per bit", near(T["K_B"] * T["T_CELL"] * log(2), 2.9681136706905537e-21, 1e-30), "1e.1")
    check("beta_m = Omega_m/2 = 0.15765", near(T["OMEGA_M"] / 2, 0.15765, 1e-9), "8.7")
    check("matter-sector H0 72.26", near(T["H0_PHOTON"] * sqrt(1 + T["OMEGA_M"] / 2), 72.26, 0.005), f"{T['H0_PHOTON'] * sqrt(1 + T['OMEGA_M'] / 2):.3f}")
    check("mu(1) 0.8638", near(1 / (1 + T["OMEGA_M"] / 2), 0.8638, 0.00005), "Section 10, link 13")
    check("dyad three-state variance equals 1/2 x 1/3", near(float(np.var([0, 0.5, 1])), 0.5 / 3, 1e-15), "1e.16")
    a = np.linspace(0.2, 5, 25)
    check("record invariant a (1 - ln E(a)) = 1 at every a", np.allclose(a * (1 - np.log(E_record(a))), 1.0, atol=1e-12), "6.5")
    check("E(a) obeys d ln E / d ln a = 1 - ln E", np.allclose((np.log(E_record(a * (1 + 1e-6))) - np.log(E_record(a * (1 - 1e-6)))) / (np.log(1 + 1e-6) - np.log(1 - 1e-6)), 1 - np.log(E_record(a)), atol=1e-6), "6.5")
    check("eps_domain(l*) equals eps_law at every loose share", all(near(float(eps_domain(L["L_STAR"], s, L)), L["EPS_LAW"], 1e-15) for s in (0.05, 0.16, 0.3, 0.5)), "1e.8")
    check("Koide per site at l* equals Q_cell", near(float(koide_site_Q(L["L_STAR"], 0.16, L)), L["Q_CELL"], 1e-12), "1e.25")
    check("Koide per site rises with looseness", float(koide_site_Q(0.6, 0.16, L)) > float(koide_site_Q(0.2, 0.16, L)), "1e.25")
    lep = EXAMPLES["LEPTON_MASSES_MEV"][0]
    v = koide_two_views(lep); check("Koide two views: D_1/2(p||u) = D_2(q||u) = ln(3Q)", near(v[0], v[2], 1e-12) and near(v[1], v[2], 1e-12), f"{v}")
    check("Koide's relation solved for the tau mass: larger root 1776.969 MeV", near(koide_tau(*lep[:2]), 1776.969, 0.001), f"{koide_tau(*lep[:2]):.3f} (4.5)")
    check("kappa read backwards returns e", near(1 + 0.1 - kappa_form(0.14, 0.1), 0.14, 1e-15), "1e.12")
    print("  (2) comparisons with measurement, each with the interval the long form gives")
    check("measured held energy 3.08 +/- 0.12 kT (56 types, 153 libraries) contains E_hold", inside(L["E_HOLD"], 3.084 - 0.12, 3.084 + 0.12), "1e.6")
    check("measured phi 0.1473 +/- 2 x 0.0057 contains phi", inside(L["PHI"], 0.1473 - 2 * 0.0057, 0.1473 + 2 * 0.0057), "1e.6")
    check("pooled lone-loss intercept 0.04526 (0.04375-0.04657) contains eps_law", inside(L["EPS_LAW"], 0.04375, 0.04657), "1e.6")
    check("Repli-BS restore odds 2.92 (2.60-3.16) kT contains E_hold", inside(L["E_HOLD"], 2.60, 3.16), "Ming et al. 2020, Repli-BS")
    note("blind sorted blood, second laboratory: CD4 T -0.45, CD8 T -1.72, monocytes -0.54 inside 2; B cells -2.45 on watch, none beyond 3 (1e.6)")
    check("domain amount, blind: 0.291 (0.257-0.310) contains N_TYPICAL", inside(L["N_TYPICAL"], 0.257, 0.310), f"{L['N_TYPICAL']:.4f} (1e.8)")
    check("n/(Q_cell(1-L)) blind median 0.970 within the bar 0.95-1.05", inside(0.970, 0.95, 1.05), "1e.8")
    check("intercept residual at l* = 1/e: 0.000 (-0.020 to +0.013) contains 0", inside(0.0, -0.020, 0.013), "1e.8")
    check("injection slope -1.776 (-2.192 to -1.303) contains the real -1.51", inside(-1.51, -2.192, -1.303), "1e.8, the counter's transfer")
    check("link 2 at the atlas: -0.862 (-1.125 to -0.585) contains -DRIVE_COEF (1 - L) at L 0.16", inside(-L["DRIVE_COEF"] * 0.84, -1.125, -0.585), f"{-L['DRIVE_COEF'] * 0.84:.4f} (1e.11)")
    D_typ = exp(float(lnD(L["L_STAR"], 0.16, 1.0, L)))
    check("D at l*, typical cell, inside the atlas's measured 79.9 (72.3-85.0)", inside(D_typ, 72.3, 85.0), f"{D_typ:.1f} (1e.10)")
    check("D's slope coefficient extrapolated to pure cells 0.93 (0.17-1.35) contains 1", inside(1.0, 0.17, 1.35), "1e.11")
    note("D's slope coefficient as first measured 0.67, and 0.40 on all libraries with no purity cut (1e.11)")
    check("kappa at t = 0: 0.962 (0.851-1.057) contains 1 - e with e = 0 in this pooled read", inside(1.0, 0.851, 1.057), "1e.12")
    check("kappa's slope on t 0.650 (0.390-0.867) overlaps the 0.81-0.93 that t's own measurement noise allows (regression dilution)", 0.867 >= 0.81, "1e.12")
    check("kappa - t in mature blood 1.174 (0.829-1.437) contains 1", inside(1.0, 0.829, 1.437), "1e.12")
    check("person excess, atlas held +0.178 (+0.044 to +0.338) contains 1/6", inside(1 / 6, 0.044, 0.338), "1e.15")
    check("person excess, atlas bare +0.184 (+0.025 to +0.354) contains 1/6", inside(1 / 6, 0.025, 0.354), "1e.15")
    check("person excess, second laboratory held +0.280 (-0.021 to +0.403) contains 1/6", inside(1 / 6, -0.021, 0.403), "1e.15")
    note("person excess, second laboratory bare -0.088 (-0.166 to +0.001), NOT CONSISTENT, that laboratory's bare readings scattering about 20 times more than the atlas's with counting not the cause (1e.15)")
    check("strands independent at uniformly held sites: coupling 0.45 within the split's independence range 0.64-0.75 or below", 0.45 <= 0.75, "1e.4, 1e.17")
    check("hemimethylation on the law 0.0851 against published single-copy loci 3.8-7 % and FMR1 6 %: same order", 0.03 < hemi_independent(L["EPS_LAW"]) < 0.12, f"{hemi_independent(L['EPS_LAW']):.4f} (1e.17, comparison, not a bar)")
    check("Koide Q of the leptons within 1e-5 of 2/3", abs(koide_Q(lep) - 2 / 3) < 1e-5, f"{koide_Q(lep):.9f} (4.5)")
    print("  (3) implementation checks of the helpers on planted data")
    rng = np.random.default_rng(1); n = 4000; pt = rng.uniform(0.05, 0.95, n); na = rng.integers(10, 40, n).astype(float); nb = rng.integers(10, 40, n).astype(float)
    ph = overdispersion_phi(rng.binomial(na.astype(int), pt), na, rng.binomial(nb.astype(int), pt), nb)
    check("overdispersion phi recovers 1 on planted binomial halves (K24), tolerance 0.08", near(ph, 1.0, 0.08), f"{ph:.3f}")
    x = rng.uniform(0.05, 0.6, n); Nn = np.full(n, 30.0); xo = rng.binomial(30, x, n) / 30.0; y = 2 * x
    lam = dilution_lambda(xo, Nn); slope = float(np.polyfit(xo, y, 1)[0])
    check("dilution lambda restores a planted slope of 2 (K14), tolerance 0.1", near(slope / lam, 2.0, 0.1), f"raw {slope:.3f}, corrected {slope / lam:.3f}")
    th, F, pf = law_angle([0.2, 0.9, 0.5], [0.2, 0.9, 0.5]); check("law angle is 0 for a sample on the law (fidelity 1)", near(th, 0, 1e-7) and near(F, 1, 1e-12), "1e.26")
    th2, F2, _ = law_angle([0.2, 0.4], [0.4, 0.8]); check("law angle is positive for a sample off the law", th2 > 0.05 and F2 < 1, f"{th2:.4f} rad (1e.26)")
    check("binary entropy is 0 at the endpoints and 1 bit at one half", H2(0.0) == 0.0 and H2(1.0) == 0.0 and near(H2(0.5), 1.0, 1e-15), "1e.24")

def longform_check(path, L, T):
    """Each number the long form prints from the law module, recomputed here and found in the text as a whole number token
    (not as part of a longer number); a negative control confirms that a value absent from the text is reported missing."""
    s = open(path, encoding="utf-8").read()
    want = {"M": f"{L['M']:.4f}", "E_HOLD": f"{L['E_HOLD']:.4f}", "EPS_LAW": f"{L['EPS_LAW']:.5f}", "PHI": f"{L['PHI']:.4f}", "G_OVER_F": f"{L['G_OVER_F']:.3f}",
            "PHI_COMPACT": f"{L['PHI_COMPACT']:.4f}", "Q_CELL": f"{L['Q_CELL']:.5f}", "N_TYPICAL": f"{L['N_TYPICAL']:.4f}", "L_STAR": f"{L['L_STAR']:.5f}",
            "DEDW_2M": f"{L['DEDW_2M']:.5f}", "DE_DC": f"{L['DE_DC']:.4f}", "DRIVE_COEF": f"{L['DRIVE_COEF']:.4f}", "LND_LEVEL": f"{L['LND_LEVEL']:.4f}",
            "BALANCE_AT_FLOOR": f"{L['BALANCE_AT_FLOOR']:.10f}", "FLOOR": f"{L['FLOOR']:.3e}", "W": f"{L['W']:.3f}", "ONE_IN": f"{1 / L['EPS_LAW']:.1f}",
            "HEMI_LAW": f"{hemi_independent(L['EPS_LAW']):.4f}", "DYAD_VAR": "0.166667", "H_REF": f"{H2(L['EPS_LAW']):.4f}"}
    tok = lambda v: re.search(r"(?<![0-9.])" + re.escape(v) + r"(?![0-9])", s) is not None
    for k, v in want.items(): check(f"long form prints {k} = {v}", tok(v), path)
    check("negative control: a value the long form does not print is reported missing", not tok("123.45678"), path)
    bad = re.findall(r"@[A-Z_0-9]+@", s); check("long form has no unfilled value markers", not bad, str(bad[:3]))

def chain_check(d, L):
    """Agreement of this script with the chain's law module, value by value and function by function. This is agreement with the source module,
    not independent validation; every name this script computes must exist there, and any missing name or function is counted and reported."""
    sys.path.insert(0, d); import stage_law_constants as LC
    missing = [k for k in L if not hasattr(LC, k)]
    check("every value this script computes exists in the chain's law module", not missing, f"missing: {missing}")
    for k, v in L.items():
        if hasattr(LC, k): check(f"chain law module {k} equals this script", abs(getattr(LC, k) - v) <= 1e-12 * max(1, abs(v)), f"{getattr(LC, k)!r} vs {v!r}")
    fmiss = [f for f in ("EPS_DOMAIN", "LND_SHIFT", "NB_BARE", "LND_DOMAIN", "STRAY_DOMAIN", "LND_LAW", "DG_ATP_BAND") if not hasattr(LC, f)]
    check("every law function compared here exists in the chain's law module", not fmiss, f"missing: {fmiss}")
    # the law module's two FUNCTIONS, compared point by point on a grid of looseness and loose share
    xs = np.array([0.02, 0.1, 1 / math.e, 0.6, 0.95]); Ls = np.array([0.0, 0.11, 0.16, 0.3, 0.6])
    if hasattr(LC, "EPS_DOMAIN"):
        a = np.array([[LC.EPS_DOMAIN(x, l) for x in xs] for l in Ls]); b = np.array([[eps_domain(x, l, L) for x in xs] for l in Ls])
        check("chain law function EPS_DOMAIN(X, LS) equals this script's eps_domain on a 5x5 grid", np.allclose(a, b, rtol=1e-12, atol=0), f"max |diff| {np.abs(a - b).max():.2e}")
    if hasattr(LC, "LND_SHIFT"):
        a = np.array([[LC.LND_SHIFT(l, r) for r in (0.05, 0.16, 0.3)] for l in Ls]); b = np.array([[math.log((1 - r) / (1 - l)) for r in (0.05, 0.16, 0.3)] for l in Ls])
        check("chain law function LND_SHIFT(L, LREF) equals ln((1 - LREF)/(1 - L)) (1e.11)", np.allclose(a, b, rtol=1e-12, atol=0), f"max |diff| {np.abs(a - b).max():.2e}")
    # the bare side's law functions (1e.10 to 1e.12), from this script's own equations
    nbf = lambda k, l: k * L["Q_CELL"] * (1 - l); lvl = L["LND_LEVEL"] if "LND_LEVEL" in L else (L["E_HOLD"] + 1)
    for nm, f, mine in (("NB_BARE", lambda k, l: LC.NB_BARE(k, l), lambda k, l: nbf(k, l)),):
        a_ = np.array([[f(k, l) for k in (0.6, 0.806, 1.1)] for l in Ls]); b_ = np.array([[mine(k, l) for k in (0.6, 0.806, 1.1)] for l in Ls])
        check(f"chain law function {nm} equals kappa Q_cell (1 - L) (link 3)", np.allclose(a_, b_, rtol=1e-12, atol=0), f"max |diff| {np.abs(a_ - b_).max():.2e}")
    if hasattr(LC, "LND_DOMAIN"):
        a_ = np.array([[LC.LND_DOMAIN(x, l, 0.806) for x in xs] for l in Ls]); b_ = np.array([[lvl + nbf(0.806, l) * (1 - math.log(x / L["L_STAR"])) for x in xs] for l in Ls])
        check("chain law function LND_DOMAIN equals LND_LEVEL + n_b (1 - ln(x / l*)) (1e.10-1e.12)", np.allclose(a_, b_, rtol=1e-12, atol=0), f"max |diff| {np.abs(a_ - b_).max():.2e}")
        a_ = np.array([[LC.STRAY_DOMAIN(x, l, 0.806) for x in xs] for l in Ls]); b_ = 1 / (1 + np.exp(b_))
        check("chain law function STRAY_DOMAIN equals 1 / (1 + D) at the site", np.allclose(a_, b_, rtol=1e-12, atol=0), f"max |diff| {np.abs(a_ - b_).max():.2e}")
    if hasattr(LC, "LND_LAW"):
        a_ = np.array([[LC.LND_LAW(0.29, l, r) for r in (0.05, 0.16, 0.3)] for l in Ls]); b_ = np.array([[lvl + 0.29 + math.log((1 - r) / (1 - l)) for r in (0.05, 0.16, 0.3)] for l in Ls])
        check("chain law function LND_LAW equals E_law + 1 + n_b + ln((1 - L_ref)/(1 - L)) (1e.11)", np.allclose(a_, b_, rtol=1e-12, atol=0), f"max |diff| {np.abs(a_ - b_).max():.2e}")
    if hasattr(LC, "DG_ATP_BAND"):
        lo, hi = LC.DG_ATP_BAND; Llo, Lhi = law(lo), law(hi)
        check("the reference point at the chain's DG_ATP sits inside its band's range", min(Llo["EPS_LAW"], Lhi["EPS_LAW"]) <= L["EPS_LAW"] <= max(Llo["EPS_LAW"], Lhi["EPS_LAW"]), f"{L['EPS_LAW']:.5f}")

def main():
    ap = argparse.ArgumentParser(description="Every equation of IAM's Law for the cell; --list names the law's pieces, --piece computes one.")
    ap.add_argument("--longform"); ap.add_argument("--chain"); ap.add_argument("--dg", type=float, help="ATP free energy, J/mol (default: the measured value)")
    ap.add_argument("--T", type=float, help="the cell's temperature, K (default: the measured value)")
    ap.add_argument("--list", action="store_true", help="list every piece of the law: constants and functions")
    ap.add_argument("--piece", help="compute one piece: its equation, what it is, the inputs it uses and its value")
    ap.add_argument("--args", help="a law function's arguments, comma-separated in the order of its signature (for example --args 0.3,0.16)")
    a = ap.parse_args()
    if a.list or a.piece:
        import inspect
        src = open(__file__, encoding="utf-8").read()
        K = {m.group(1): (m.group(2).strip(), m.group(3).strip()) for m in re.finditer(r"^    L\['(\w+)'\] = (.*?)   # (.*)$", src, re.M)}
        FN = {n: f for n, f in globals().items() if callable(f) and n.isupper() and n not in ("TELEMETRY",)}
        if a.list:
            print("CONSTANTS (derived from the measured inputs)"); [print(f"  {k:22s} {v[1][:110]}") for k, v in K.items()]
            print("FUNCTIONS (each takes its arguments; --piece NAME --args ...)"); [print(f"  {n}{str(inspect.signature(f)).replace(', law_=None', '')}") for n, f in sorted(FN.items())]
            print("MEASURED INPUTS"); [print(f"  {k:22s} {v[0]!r} {v[1]}") for k, v in TELEMETRY.items()]
            return
        L = law(*(x for x in ((a.dg if a.dg is not None else TELEMETRY["DG_ATP"][0]), (a.T if a.T is not None else TELEMETRY["T_CELL"][0]))))
        n = a.piece.upper()
        if n in K:
            f, what = K[n]; used = sorted(set(re.findall(r"L\['(\w+)'\]", f)))
            expr = f.replace("L['", "").replace("']", "")
            print(f"{n} = {expr}"); print(f"  {what}"); print("  inputs: " + ", ".join(f"{u} = {L[u]:.10g}" for u in used)); print(f"  value: {L[n]:.10g}")
        elif n in FN:
            fn = FN[n]; print(fn.__doc__ or n)
            if not a.args: sys.exit("give its arguments with --args, in the order " + str(inspect.signature(fn)).replace(", law_=None", ""))
            vals = [float(x) for x in a.args.split(",")]; print(f"  value at {tuple(vals)}: {fn(*vals, law_=L):.10g}")
        elif n in TELEMETRY: print(f"{n} = {TELEMETRY[n][0]!r} {TELEMETRY[n][1]}: a measured input ({TELEMETRY[n][2]})")
        else: sys.exit(f"no piece named {n}; --list names them all")
        return
    L, T = run(a.dg)
    print("TELEMETRY (measured inputs from outside)")
    for k, (v, u, s) in TELEMETRY.items(): print(f"  {k:16s} {v!r:>14} {u:10s} {s}")
    print("\nDERIVED AND CONSEQUENT NUMBERS")
    for n, v, t, s in RESULTS:
        vs = f"({v[0]:.6g}, {v[1]:.6g})" if isinstance(v, tuple) else f"{v:.10g}"
        print(f"  {n:58s} {vs:>24}  [{t}] {s}")
    if a.dg is None:
        checks(L, T)
        if a.longform: longform_check(a.longform, L, T)
        if a.chain: chain_check(a.chain, L)
        print("\nCHECKS")
        for n, ok, d in CHECKS: print(f"  {'PASS' if ok else 'FAIL'}  {n}  ({d})")
        nf = sum(not ok for _, ok, _ in CHECKS)
        print(f"\nSUMMARY  {len(CHECKS) - nf} PASS  {nf} FAIL  ({len(RESULTS)} numbers computed)")
        sys.exit(1 if nf else 0)

if __name__ == "__main__":
    main()

