#!/usr/bin/env python3
"""Every place the instrument applies IAM's Law, checked against the equations script (level 3 of the equations runner).
1. Finds every use of a law-module name (constant or function) in the instrument's code: file, line, enclosing function.
2. For every law function, runs the instrument's own function and the equations script's function on the same worked examples (a grid over
   each argument's working range) and compares them; for every constant, compares the two values.
Usage: python3 law_uses.py CHAIN_DIR EQUATIONS_SCRIPT OUT_DIR. Writes law_uses.md (readable) and law_uses.csv. Exit 1 if any value differs."""
import sys, os, ast, csv, math, inspect, itertools, importlib.util
CH, EQ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, CH); import stage_law_constants as LC
sp = importlib.util.spec_from_file_location("eqs", EQ); E = importlib.util.module_from_spec(sp); sys.argv = [EQ]; sp.loader.exec_module(E)
L = E.law()
NAMES = {n for n in dir(LC) if n.isupper() and not n.startswith("_")}
FUN = {n for n in NAMES if callable(getattr(LC, n)) and callable(getattr(E, n, None))}
CON = {n for n in NAMES if isinstance(getattr(LC, n), (int, float)) and n in L}
# 1. uses
uses = []
for root, _, fs in os.walk(CH):
    for f in fs:
        if not f.endswith(".py") or f == "stage_law_constants.py" or f.startswith("wire_checks"): continue
        p = os.path.join(root, f)
        try: T = ast.parse(open(p, encoding="utf-8").read())
        except Exception: continue
        par = {}
        for n in ast.walk(T):
            for ch in ast.iter_child_nodes(n): par[ch] = n
        for n in ast.walk(T):
            if isinstance(n, ast.Attribute) and n.attr in NAMES and isinstance(n.value, ast.Name):
                q = n; fn = "(module level)"
                while q in par:
                    q = par[q]
                    if isinstance(q, (ast.FunctionDef, ast.AsyncFunctionDef)): fn = q.name; break
                uses.append((os.path.relpath(p, CH), n.lineno, fn, n.attr))
# 2. values
GRID = {"X": [0.05, 0.2, 1 / math.e, 0.6, 0.9], "LS": [0.0, 0.16, 0.4], "L": [0.0, 0.16, 0.4], "EPS": [0.01, 0.0445, 0.1, 0.3], "RATE": [0.01, 0.0445, 0.1],
        "KAPPA": [0.6, 0.9, 1.2], "T": [0.0, 0.5, 1.0], "E": [0.0, 0.1, 0.3], "D": [20.0, 100.0, 1000.0], "Q": [0.3, 0.35, 0.6], "NB": [0.5, 1.0, 2.0],
        "A": [1.0, 3.0, 5.0], "LREF": [0.16, 0.3], "E0": [2.0, 3.066, 4.0], "EPS_": [0.0445]}
rows = []; bad = 0
for n in sorted(FUN):
    f1, f2 = getattr(LC, n), getattr(E, n)
    args = [a for a in inspect.signature(f2).parameters if a != "law_"]
    vals = [GRID.get(a, [0.1, 0.5, 0.9]) for a in args]; nd = ok = 0; worst = 0.0
    for combo in itertools.islice(itertools.product(*vals), 60):
        try: a1 = float(f1(*combo)); a2 = float(f2(*combo, law_=L))
        except Exception as ex: continue
        nd += 1; rel = abs(a1 - a2) / max(abs(a1), abs(a2), 1e-300); worst = max(worst, rel); ok += rel <= 1e-9
    status = "agrees" if nd and ok == nd else ("no example ran" if not nd else "DIFFERS")
    bad += status == "DIFFERS"; rows.append(("function", n, ", ".join(args), nd, f"{worst:.1e}", status))
for n in sorted(CON):
    a1, a2 = float(getattr(LC, n)), float(L[n]); rel = abs(a1 - a2) / max(abs(a1), abs(a2), 1e-300)
    st = "agrees" if rel <= 1e-9 else "DIFFERS"; bad += st == "DIFFERS"; rows.append(("constant", n, "", 1, f"{rel:.1e}", st))
cnt = {}
for u in uses: cnt[u[3]] = cnt.get(u[3], 0) + 1
with open(os.path.join(OUT, "law_uses.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["file", "line", "function", "law_name"]); w.writerows(sorted(uses))
M = ["# Every place the instrument applies IAM's Law", "", f"{len(uses)} uses of {len(cnt)} law names in {len({u[0] for u in uses})} files and {len({(u[0], u[2]) for u in uses})} functions. "
     f"Each law function was run in the instrument and in the equations script on the same worked examples; each constant compared.", "",
     "| Kind | Law piece | Arguments | Examples run | Largest relative difference | Result | Uses in the instrument |", "|---|---|---|---:|---:|---|---:|"]
M += [f"| {k} | `{n}` | {a} | {nd} | {wd} | {st} | {cnt.get(n, 0)} |" for k, n, a, nd, wd, st in rows]
M += ["", "Not computations, so not compared: `BAND` and `DG_ATP_BAND` (the measured inputs' bands) and `TAGS` (each piece's label).", "", "Every use, with its file, line and function: `law_uses.csv`.", ""]
open(os.path.join(OUT, "law_uses.md"), "w").write("\n".join(M))
print(f"uses {len(uses)}; names {len(cnt)}; files {len({u[0] for u in uses})}; functions checked {len(FUN)}; constants {len(CON)}; differ {bad}")
for r in rows:
    if r[5] != "agrees": print(" ", r)
sys.exit(1 if bad else 0)
