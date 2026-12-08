# Approved calculation inputs

C001 v1 is approved. See [the user decision](../C001/approval_decision.md) and [the versioned baseline](baseline_C001_v1.json).

Canonical calculation inputs are parameters.csv (46 records), observations.csv (185 records) and assumptions.csv (five approved definitions/analysis choices). The 231 numerical source records match the reviewed IDs and versions exactly. Original proposals and the review workbook remain unchanged as historical submission evidence. Excluded candidates are not calculation inputs.

Run scripts/validate_inputs.py --require-calculation-approval before a material calculation. Read only approved tables and the baseline; do not fall back to proposed values or substitute missing entries. C001 permits C01-C05 with the documented limits and deferrals. It does not authorize new data or later physical-model use of fitted coefficients.

B001 remains narrow: the Figure 5 temperature is 623 K for both unmilled and milled labels; the 20 h milling duration applies only to the milled sorption specimen. Unmilled does not mean defect-free. Initial XRD and later sorption states remain separate.

The next stage is approved reference kinetics, one stage per subsequent user request. Approval recording itself runs no material model.
