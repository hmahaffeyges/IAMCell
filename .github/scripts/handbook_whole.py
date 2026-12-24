#!/usr/bin/env python3
"""Joins the Handbook's parts (5_Explanatory_Supplement/IAMCELL_INSTRUMENT_HANDBOOK.md and handbook/HB_*.md, in the order its contents list them)
into one document whose links all point inside it, for the single-file HTML and the printable PDF. Usage: handbook_whole.py OUT.md"""
import os, re, sys
D = "5_Explanatory_Supplement"; FRONT = os.path.join(D, "IAMCELL_INSTRUMENT_HANDBOOK.md")
front = open(FRONT, encoding="utf-8").read()
parts = list(dict.fromkeys(re.findall(r"\]\(handbook/(HB_[^)#]+\.md)", front)))
missing = sorted(set(f for f in os.listdir(os.path.join(D, "handbook")) if f.endswith(".md")) - set(parts))
if missing: sys.exit(f"parts not in the contents: {missing}")
def local(t):
    t = re.sub(r"\]\((?:\.\./)?(?:handbook/)?HB_[^)#]+\.md(#[^)]+)\)", r"](\1)", t)          # a link into a part: its anchor
    t = re.sub(r"\]\((?:\.\./)?IAMCELL_INSTRUMENT_HANDBOOK\.md(#[^)]+)\)", r"](\1)", t)       # a link to the front: its anchor
    t = re.sub(r"\]\((?:\.\./)?(?:handbook/)?HB_[^)#]+\.md\)", "](#contents)", t)
    t = re.sub(r"\]\((?!#|https?:)([^)]+)\)", lambda m: "](https://github.com/hmahaffeyges/IAMCell/blob/main/" + os.path.normpath(os.path.join(D, m.group(1))) + ")", t)
    return t
out = [local(front)]
for f in parts:
    body = open(os.path.join(D, "handbook", f), encoding="utf-8").read()
    body = re.sub(r"^\[Contents\]\([^)]*\)\s*", "", body)
    out.append(local(body))
open(sys.argv[1], "w", encoding="utf-8").write("\n\n".join(out))
print(len(parts), "parts joined;", sum(len(x) for x in out) // 1024, "KB")
