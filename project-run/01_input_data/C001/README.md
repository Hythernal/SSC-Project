# C001 v1: complete input review for the reduced calculations

Prepared 2026-11-12T06:38:06+01:00. **Pending approval. No material fits, diffusion calculations or simulations have run.**

The proposed mechanism is **dislocations, limited to measured descriptors and an explicit non-identifiability assessment**. The available evidence supports measured kinetics and geometric spacing. It does not identify a dislocation-controlled hydrogen diffusivity or isolate a causal dislocation effect in Huot's unmilled/milled experiment. Approving this package accepts those limits and the exclusions below.

## What approval would cover

1. **C01:** Huot unmilled/milled absorption at 573 K and desorption at 623 K, raw capacity/time and the proposed common-window fixed-time comparisons. Nonzero initial content and signed release remain visible. No endpoint-normalized fit for the incomplete unmilled curves.
2. **C02:** six P26 curves for three catalyzed compositions at 573 K. Compare JMAK, CV3 and CVD3 as descriptive candidates, retain failed models, inspect residuals, and report bracketed t50/t90 relative to the source-reported finite-experiment maxima. This is an additional measured comparison with different catalysts, not a pure milling control.
3. **C03:** Huot's four observed PCT branches at 623 K as a descriptive stability check. No equilibrium hysteresis or fitted thermodynamic enthalpy/entropy.
4. **C04:** eight phase/state-labeled CMWP dislocation densities and the geometric descriptor ell = rho^(-1/2). List the kinetic evidence and alternative explanations alongside the descriptors. No density-to-rate regression or conversion to hydrogen diffusivity.
5. **C05:** evidence-based milling hypothesis assessment and processing proposal, plus concise qualitative crystal/transport and cross-material context. No new numerical benchmark inputs.

The [calculation coverage table](calculation_coverage.csv) maps every task to its inputs, assumptions and limits. All prerequisites for these five reduced tasks are documented; this does **not** mean inputs exist for the deferred physical predictions.

[Excel review workbook](C001_v1_review.xlsx) presents the same selected records, source register and assumptions. CSV records remain canonical.

## Exact input set

There are **231 included records**, consisting of the two already approved B001 conditions and **229 pending records**. Batch counts: B001: 2, B002: 7, B003: 8, B004: 44, B005: 14, B006: 29, B010: 29, B011: 98. Every included ID and scientific-content hash is in [included_inputs.csv](included_inputs.csv). Exact values, original units, SI conversions, conditions, uncertainty and intended applicability remain in the versioned files:

- [B001](../proposed/B001_v1.csv): existing narrow approval preserved.
- [B002](../proposed/B002_v1.csv), [B003](../proposed/B003_v1.csv): Huot processing and initial microstructure, used only with their original state limits.
- [B004](../proposed/B004_v1.csv): all four PCT branches, 44 retained graphical samples.
- [B005](../proposed/B005_v1.csv): only H99-U-DES-623 and H99-M20-DES-623 included.
- [B006](../proposed/B006_v1.csv): only H99-U-ABS-573 and H99-M20-ABS-573 included.
- [B010](../proposed/B010_v1.csv): 29 new dislocation, capacity and protocol records from S13.
- [B011](../proposed/B011_v1.csv): 98 new source-curve samples; [calibration](P26_digitization.json) and [source overlay](evidence/P26_trace_overlay.png).

[Excluded records](excluded_inputs.csv) stay pending and are not admitted by a C001 approval. In particular, B007/B008 Sabitu and B009 Hamm remain separate archived candidates. No entire source or batch receives blanket permission where only selected IDs are listed.

SI conversion of source wt% to kg/kg means division by 100 **on the same unspecified source mass basis**. It does not establish active-MgH2 capacity or authorize cross-source capacity ratios. Raw observation CSVs retain the source ordinate; the Excel review includes a separately labeled SI source-basis fraction. Pressure values are reported pressures; absolute/gauge remains unconfirmed.

## Proposed analysis assumptions and definitions

The five pending choices A01-A05 are fully recorded in [assumptions.csv](../assumptions.csv). They cover finite-window normalization, the dimensional spacing definition, model/time conventions, bracketed 0.5/0.9 thresholds, and fixed-time interpolation choices. No assumed material response coefficient is introduced.

For C02, fit the original source-capacity ordinate with the declared signed normalization: JMAK X=1-exp[-(K t)^n]; CV3 1-(1-X)^(1/3)=kCV t; CVD3 1-2X/3-(1-X)^(2/3)=kCVD t. K, kCV and kCVD have units s^-1, n is dimensionless. All use the source clock with no inferred induction correction. Positive coefficients are fitted outputs, not supplied data. Compare only within the observed interval; accept that a single global model can fail. Do not reinterpret kCVD as atomic D. Unweighted residuals and raster-envelope sensitivity describe the extraction, not experimental replicate uncertainty. Later adoption of a fitted coefficient as a new physical-model input requires renewed approval.

For C01, proposed absorption comparison times are 100, 500 and 1500 s within the retained common window. Desorption times are 500 and 700 s within the retained 400-800 s overlap. Interpolate between neighboring extracted points only. Coarse source sampling remains a precision limit.

## Missing inputs and proposed exclusions

The [search and gap log](research_and_gaps.csv) states what was checked and which outputs are affected. It is a bounded search record, not proof that suitable data exist nowhere.

- **Quantitative dislocation transport is not identifiable:** no compatible core diffusivity, core size/partitioning/connectivity or independently calibrated density-response relation was obtained. Huot has no independent dislocation-density measurement. No invented low/high coefficients or D(rho) law.
- **Grain-boundary prediction is deferred:** Hamm's specific benchmark and unresolved source discrepancies do not supply a compatible hot-powder transport input set. No second defect calculation is introduced merely to fill the gap.
- **Thermodynamic fitting is deferred:** no matched equilibrated multi-temperature unmilled/milled PCT series. Huot's unmilled desorption was not equilibrated.
- **Trapping, vacancy populations, mechanics, moving fronts, nine-state sweeps and quantitative hysteresis maps are excluded.** Their additional inputs are not required by C01-C05.
- The exact capacity mass basis, pressure reference and P26 kinetic cycle number remain unavailable. The selected tasks retain source quantities and avoid calculations that require these missing conventions. [Evidence notes](evidence_notes.md) preserve all known source discrepancies and confounding limits.

If the intended goal remains a numerical prediction of the isolated dislocation contribution to ball-milling enhancement, this package cannot deliver it. The alternatives are further targeted primary research, new simultaneous microstructure/transport measurements, or a separately proposed sensitivity model with explicitly approved assumptions. The present proposal is to defer that prediction and complete the supported reduced comparison.

## Decision and next stage

One decision is requested for **C001 v1**, its exact included IDs/hashes, A01-A05, C01-C05 and the listed exclusions. Approval authorizes only those tasks; unchanged B001 approval remains narrow. Revisions to numerical content, applicability or model scope require a new review version. The approved tables will remain unchanged until an explicit decision is recorded. After approval, the next request executes Stage 3; subsequent stages remain one per request.
