#!/usr/bin/env python3
"""Move the instrument into IAMCell (T5-MOVE). The old folder Biological_Physics/MethylPhys becomes IAMCell_Instrument at the repository's
root, keeping its inner layout so every relative path still holds: chain/ (the program), chain/interface/ (was MethylPhys_Interface),
atlas/v2.1/ (the array atlas), doors/data/DEV_ATLAS_V21_01 and doors/data/DEV_ERASE_01 (the transfer files and the aligner).
Only the files the program opens (the traced file list) and the chain's code are copied. Text files get the name and depth replacements
below; data files are copied byte for byte.
    python3 move_instrument.py SRC_REPO FILE_LIST DEST_REPO [--code-only]"""
import os, re, sys, shutil
SRC, LIST, DST = sys.argv[1:4]; CODE_ONLY = "--code-only" in sys.argv
OLD = "Biological_Physics/MethylPhys/"
TEXT = (".py", ".sh", ".md", ".txt", ".yml", ".yaml", ".cfg", ".toml")
R = [   # order matters: the longest, most specific forms first
    (r"manual/OM_v4_decoder\.md", "5_Explanatory_Supplement/IAMCell_Chain_Decoder.md"),                                       # the old Decoder: the published one
    (r"os\.path\.join\(([^,()]+),\s*\"\.\./\.\./\.\./\.\./\.\.\"\)", r'os.path.join(\1, "../../../..")'),                    # Runtime Matrices/IAM_A_SelfRef: one level fewer
    (r"os\.path\.join\(HERE, \"\.\./\.\./\.\.\"\)", 'os.path.join(HERE, "../..")'),                                            # chain -> root: was 3 up
    (r"os\.path\.join\(CH, \"\.\.\", \"\.\.\", \"\.\.\"\)", 'os.path.join(CH, "..", "..")'),
    (r"os\.path\.join\(H, \"\.\.\", \"\.\.\", \"\.\.\"\)", 'os.path.join(H, "..", "..")'),
    (r"ROOT = os\.path\.dirname\(os\.path\.dirname\(MP\)\)", "ROOT = os.path.dirname(MP)"),
    (r"Biological_Physics/MethylPhys/chain/MethylPhys_Interface", "IAMCell_Instrument/chain/interface"),
    (r"Biological_Physics/MethylPhys/", "IAMCell_Instrument/"),
    (r"\"Biological_Physics\",\s*\"MethylPhys\"", '"IAMCell_Instrument"'),
    (r"MethylPhys/chain/MethylPhys_Interface", "IAMCell_Instrument/chain/interface"),
    (r"MethylPhys_Interface", "interface"),
    (r"([\"'])MethylPhys([\"'])", r"\1IAMCell_Instrument\2"),                                                                  # the root lookup's folder name
    (r"MethylPhys/", "IAMCell_Instrument/"),
    (r"\bMethylPhys\b", "IAMCell"),
    (r"MethylPhys", "IAMCell"),   # any remaining (file names in comments and messages)
    (r"METHYLPHYS", "IAMCELL"),
]
def newpath(p):
    assert p.startswith(OLD), p
    if p == OLD + "IAMCELL_INSTRUMENT_README.md": return "IAMCell_Instrument/README.md"   # the instrument's own README, generated from IAM-Web
    q = "IAMCell_Instrument/" + p[len(OLD):]
    return q.replace("chain/MethylPhys_Interface/", "chain/interface/")
files = [l.strip() for l in open(LIST) if l.strip()]
n_text = n_data = n_changed = 0; left = []
for p in files:
    s, d = os.path.join(SRC, p), os.path.join(DST, newpath(p))
    if not os.path.isfile(s): continue
    is_text = p.endswith(TEXT)
    if CODE_ONLY and not is_text: continue
    os.makedirs(os.path.dirname(d), exist_ok=True)
    if is_text:
        t = open(s, encoding="utf-8", errors="surrogateescape").read(); t0 = t
        for a, b in R: t = re.sub(a, b, t)
        open(d, "w", encoding="utf-8", errors="surrogateescape").write(t); n_text += 1; n_changed += t != t0
        if re.search(r"MethylPhys|Biological_Physics", t): left.append((newpath(p), len(re.findall(r"MethylPhys|Biological_Physics", t))))
    else:
        shutil.copy2(s, d); n_data += 1
print(f"text {n_text} ({n_changed} changed), data {n_data}; old names left in {len(left)} files: {left[:12]}")
