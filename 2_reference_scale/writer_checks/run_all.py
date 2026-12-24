#!/usr/bin/env python3
"""Run the writer-estimate checks in their order and print each script's summary."""
import subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
steps = [["implied_history.py"], ["bottom_up_checks.py"], ["missing_writer_checks.py", "implied_history.json"],
         ["floor_pricing_checks.py", "missing_writer_output.json", "implied_history.json"],
         ["cooling_scale_checks.py", "missing_writer_output.json", "implied_history.json"],
         ["bh_writer_checks.py", "implied_history.json"]]
for s in steps:
    out = subprocess.run([sys.executable] + s, capture_output=True, text=True).stdout.strip().splitlines()
    print("==", s[0]); print("\n".join(out[-2:]))
