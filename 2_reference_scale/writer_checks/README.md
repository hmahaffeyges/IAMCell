# Writer-estimate checks (Section 10 of the long form)

These scripts reproduce every number in Section 10's paragraph on the writer: the bottom-up record count
(8e-20 to 3e-19 of the rate the ledger needs), black-hole growth (3 to 29 orders of magnitude short in every booking),
and the Weyl energy of collapsing halos (0.51 to 0.77 of today's amplitude: the flow accounting of Clifton, Ellis and
Tavakol for halos above 1e8 solar masses per h, Sheth-Tormen and Tinker mass functions).

Run: `python3 run_all.py` (needs numpy, scipy, sympy and colossus; about a minute). Each script prints PASS or FAIL per
check and writes its own *_output.json. Known: bottom_up_checks.py check D4 compares two published sources with each other
(the integrated black-hole accretion rate against the local black-hole mass density); they disagree, it is reported, and
no number in Section 10 rests on it.
