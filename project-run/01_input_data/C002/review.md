# C002 v1: proposed inputs for dislocation predictions

**Status: pending. No new material fit or simulation has used these values.** The user approved the modelling route and the preparation of supported assumption ranges, not the individual inputs below. C001 remains unchanged. This packet asks for approval of the exact parameter IDs, assumptions A01-A24, reused source records and calculations C201-C206, with the limits stated here and in the tables.

Huot is the main comparison, not the only input source. The main prediction pair is 623 K desorption/PCT; 573 K absorption remains part of the measured reference section. The observed PCT is digitized published data, not the original laboratory raw record. A provisional absorption-branch equilibrium proxy and assumed endpoint capacities are necessary to close this reduced model. The original unmilled desorption equilibrium limitation is preserved.

## Values that matter most for your decision

| Proposed item | Exact values | Meaning |
|---|---|---|
| Hydride dislocation density | 0, 5e14, 1e15, 4.5e15, 1e16, 1.35e16 m^-2 | Assumed scenario grid, not measured Huot densities |
| Reference density | 0, 5e14, 4.5e15 m^-2; main 5e14 | Reference uncertainty; unmilled is not presumed perfect |
| Metal/hydride density ratio | 0, 0.5, 1, 2; main 1 | Reaction-side retained-density assumption |
| MgH2 elastic inputs | G_H=35.96 GPa; nu=0.221 | Static DFT from S15, not hot powder |
| Mg stiffnesses | C11=63.5, C33=66.5, C44=18.4, C12=25.9, C13=21.7 GPa | External experimental reference reproduced in S16; derive VRH moduli after approval |
| Lattice dimensions | Mg a=3.20, c=5.20 angstrom; MgH2 a=4.5188, c=3.0133 angstrom | Source dimensions; phase volumes derived only after approval |
| Elastic stiffness factors | 0.8, 1, 1.2 for each phase separately | Assumed +/-20% sensitivity, not measured thermal softening |
| Edge fraction and core cutoff | f_edge=0, 0.5, 1; rc/b=1, 4 | Main equal character and rc=b; exposes approximation dependence |
| Rate multiplier F at max density | 0.9, 1, 1.1 | Assumed signed scale inspired by S18; not a transferable powder bound |
| Separate wider rate stress | 0.5, 1, 2 | Explicitly uncalibrated stress test from historical workflow scale |
| Capacity proxies | 6.7255795, 7.0842 source wt% | Unmilled PCT maxima reused as assumed kinetic capacities; not measured endpoints |
| Initial release offsets | 0, 0.11082668 source wt% | Assumed reference offset scenarios |
| Pressure convention and conflict | absolute offsets 0 or 101325 Pa; desorption operating pressure reported as 10000 or 15000 Pa | Preserve both ambiguities; ideal gas only |

Other explicit assumptions, conversions, sources, extraction methods, uncertainty statements and phase limits are recorded in the canonical CSVs and the Excel review. The full tables are authoritative; the compact table does not replace their applicability limits. The small-effect and wider kinetic sets are separate sensitivity families. Neither is claimed as a measured density-response relation.

## What remains unavailable

Matched Huot densities, an independently calibrated density-to-rate coefficient, true kinetic endpoint inventories, full PCT hold histories and hot phase-specific elastic measurements remain unavailable. They are replaced only by the proposed, clearly labelled sensitivity closures. This enables conditional hypothesis calculations, not a uniquely identified microscopic explanation. Independent experimental error bars are not invented. Multi-temperature thermodynamics, diffusion/trap coefficients and spatial geometry remain outside this reduced model.

## Two required approval gates

1. C002: approve/revise/reject the exact proposed inputs, reused applicability and calculation list. No numerical calculation begins before this decision.
2. F001: after baseline fitting, review the actual fitted parameters and their adequacy before they are adopted into density prediction curves. This preserves the user's standing rule for fitted results.

See [the execution plan](plan.md), [availability](availability.csv), [parameters](parameters.csv), [assumptions](assumptions.csv) and [calculation list](calculations.csv). Previous reports remain historical partial work rather than the completed predictive result.
