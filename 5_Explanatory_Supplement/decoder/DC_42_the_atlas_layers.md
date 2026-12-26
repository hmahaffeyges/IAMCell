[Contents](README.md) · [Previous](DC_41_the_one_command.md) · [Next](DC_43_the_information_sphere_and_the_held_bare_ent.md)

## The atlas layers: `stage_atlas_layers.py`

Restored to the signed-off math: The headline share of a called cell (present and kept by the false-discovery control) comes from the refit on the called cells only, and the all-cell share is kept beside it as `share_all`, with `share_basis` naming which one was used. This is the safeguard signed off on main. A non-negative all-cell fit puts noise mass on absent cells, and the sum-to-one scaling then takes the same fraction off every real cell; the refit on the called cells removes that loss. Presence and calling are still decided on the all-cell fit, so the zero control is unchanged.

### The planted-copy generator: `tools/plant_law_copy.py`
Added (the forward model's molecule route; not loaded by the one command, so it has no function entry). It takes
a sample's own molecule file and the run's bundle, and writes a copy with the same lines, first CpGs, call positions and copy counts, every call
redrawn at the law's per-call level of the sample's own mixture: each molecule draws its cell of origin from the run's shares
(`development.law_sphere.shares_used`, cells at 0.001 or more, renormalised), then every call at that cell's law level, 1 - q at the CpGs the
cell holds (q = T eps, stated independently of the chain's step) and the law level elsewhere. Molecules are drawn
whole, as in real data. T is the copy's laboratory term (1 = a laboratory on the law). Read by the one button, a planted copy must read 1 on the
maintenance error rate: the chain's end-to-end check on a real file's layout. Usage: `plant_law_copy.py ATLAS_DIR IN.pat.gz BUNDLE.json
OUT.pat.gz T`; it writes OUT.pat.gz and its record OUT.pat.gz.json. Planted check W_PLANT_TOOL.

[Contents](README.md) · [Previous](DC_41_the_one_command.md) · [Next](DC_43_the_information_sphere_and_the_held_bare_ent.md)
