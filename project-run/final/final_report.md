# Magnesium hydride milling and dislocation analysis

Final report for the C001 v1 reduced scope | 12 November 2026

## Main finding

The selected measurements support improved finite-time sorption in the ball-milled Huot specimen. They do not identify the fraction of that improvement caused by dislocations. Dislocation density supplies a geometric descriptor, while catalyst chemistry, particle and surface state, phase fractions and cycling remain competing explanations. This is a non-identifiability result for the available evidence, not a claim that dislocations cannot affect hydrogen storage.

| Result | Finding | Limit |
| --- | --- | --- |
| Huot comparison | At 573 K and 1500 s: 7.23 source wt% for milled powder versus 2.70 for unmilled powder. | Nonzero initial content and incomplete unmilled endpoints are preserved. |
| Kinetic fits | JMAK has the lowest original-scale RMSE among the three candidates on all six Paramonov 2026b (P26) curves. | Structured residuals remain; a unique microscopic mechanism is not established. |
| Dislocation descriptors | Eight geometric length descriptors span 8.61 to 44.72 nm. | Hydride and metal states are separate; the descriptor is not a measured H transport distance or D. |
| Observed PCT | Four pressure-composition-temperature (PCT) branches at 623 K and 29 shared-content comparisons are retained. | Unmilled desorption was not equilibrated; no equilibrium shift or enthalpy is identified. |

All calculations use the approved C001 input set and its stated limits. C01-C05 are complete within the reduced scope. Quantitative diffusivity, trapping, spatial moving fronts and thermodynamic fitting remain deferred or excluded. The earlier four-defect and nine-state package has not been claimed as complete.

The latest instruction authorizes continuous execution and a final report. It changes the previous one-stage-per-request cadence and the earlier exclusion of report preparation. Approval requirements for new data, assumptions and downstream physical-model inputs remain in force. The frozen C001 submission is preserved as historical decision evidence.

## Structure and evidence compatibility

Mg is hexagonally close packed. The common MgH2 structure is tetragonal and rutile type. Hydrogen uptake involves surface adsorption and dissociation, entry into Mg, transport, nucleation and hydride growth; the reverse process includes hydride decomposition and H recombination. Mg + H2 ⇌ MgH2 is the overall atom-balanced reaction. No atomic coordinates, lattice constants or numerical defect populations were adopted. [S06, Chapter 13, printed p. 360 / PDF p. 373]

Huot labels the common hydride beta, while the 2026 studies use alpha for their common hydride label. The phase mapping follows structural identity rather than the Greek letter alone. A dislocation is a line defect. Its disturbed lattice and surrounding elastic field can affect local H interactions, but a positive rate effect is not imposed here. General metal trapping examples provide qualitative context only; Pd/Nb trap parameters were not transferred to MgH2. [S01, S05, S13]

## Initial Huot characterization

| Initial XRD phase | Mass fraction source wt% | Coherent size source nm | RMS microstrain source % |
| --- | --- | --- | --- |
| beta MgH2 | 74(3) | 11.9(1) | 1.12(2) |
| gamma MgH2 | 18(2) | 17.1(7) | 1.18(4) |
| MgO | 8(1) | 6.7(3) | not reported |

Parentheses retain the source convention of three standard deviations in the last reported digits. These are initial XRD estimates, not the later sorption-state phase fractions or an independent dislocation-density measurement. Coherent size is not a powder-particle radius, and RMS microstrain is not signed uniform elastic strain. [S01 Table 1; approved B003]

The source BET areas are 1.2 and 9.9 m2/g for unmilled and milled states respectively. These separate characterization observations show why a density-only explanation would be underdetermined; they are not in-situ surface areas during each kinetic trace. The source-specific specimen, phase and processing limits remain in the approved records. [S01; approved B002]

| Evidence set | Role in this report | Compatibility boundary |
| --- | --- | --- |
| Huot 1999 | Unmilled and milled measurements at matched source temperature | Initial XRD and later sorption states remain distinct. |
| Paramonov 2026b | Densities and sorption for differently catalyzed powders | Same nominal final milling duration; chemistry varies and density is not measured during the trace. |
| Other supplied sources | Thermodynamic, structural and defect context | Sabitu curves and Hamm film-model values are excluded from numerical transfer. |

## Measured Huot sorption comparison

C01 retains raw source content and signed release. Values below are interpolated only between approved neighboring samples at the preapproved comparison times. No unmilled endpoint, zero-time point or induction correction was invented. [S01 Figures 3 and 4]

| Branch and temperature | Time s | Unmilled source wt% | Milled source wt% |
| --- | --- | --- | --- |
| ABS 573 K | 100 | 0.98 | 4.77 |
| ABS 573 K | 500 | 1.66 | 6.99 |
| ABS 573 K | 1500 | 2.70 | 7.23 |
| DES 623 K | 500 | -0.19 | -5.42 |
| DES 623 K | 700 | -0.52 | -6.39 |

![Figure 1. Approved source comparisons. Shading is the vertical raster extraction envelope, not experimental measurement uncertainty. Connecting segments guide the eye between retained samples.](../figures/stage03/huot_reference_comparison.png)

Figure 1. Approved source comparisons. Shading is the vertical raster extraction envelope, not experimental measurement uncertainty. Connecting segments guide the eye between retained samples.

The milled trace has greater plotted H content at the selected absorption times and greater release magnitude at the selected desorption times. This is whole-process performance under the reported protocols. The different initial contents and material/cycling states prevent its conversion into an isolated defect response or intrinsic rate coefficient.

The desorption caption/prose disagreement of 0.015 versus 0.01 MPa remains unresolved. The exact source wt% denominator and absolute/gauge pressure convention are unconfirmed. No active-mass or affinity correction is applied. Full bracketing input IDs, SI source-basis fractions and raster stress ranges are in results/stage03/huot_fixed_time.csv.

## Finite window timing and model comparison

C02 fits each P26 branch separately at 573 K. Reported absorption and desorption pressures are 1 MPa and 1 kPa. All three composites have the same nominal 3 h final milling duration, different catalysts and a reported nominal total catalyst content of 30 wt%. Cycle number and exact capacity denominator remain unresolved. [S13 Figure 12 and Table 2]

| Composition | Branch | Maximum source wt% | t50 s | t90 s |
| --- | --- | --- | --- | --- |
| FeTiH | ABS | 2.93 | 110 | 634 |
| FeTiH | DES | 2.36 | 725 | 1403 |
| FeTiH/GO | ABS | 2.98 | 62 | 565 |
| FeTiH/GO | DES | 2.87 | 209 | 644 |
| FeTiH/rGO | ABS | 2.61 | 84 | 452 |
| FeTiH/rGO | DES | 2.39 | 626 | 1338 |

Times use the source clock and interpolation between measured graph samples. Each target is a fraction of the corresponding finite-experiment Table 2 maximum, not an established equilibrium conversion. GO gives the shortest desorption t90 in these data. For absorption, rGO reaches 90% of its lower maximum earlier, while GO has the larger source-reported uptake at 100 s. A normalized timing ranking therefore depends on the amount defined as the target.

Curve codes use F for FeTiH, R for FeTiH/rGO and G for FeTiH/GO; ABS and DES denote absorption and desorption.

| Curve | JMAK K s⁻¹ | n | RMSE wt% points | Outside raster envelope |
| --- | --- | --- | --- | --- |
| F-ABS | 0.005228 | 0.832 | 0.0898 | 10/15 |
| F-DES | 0.001157 | 1.522 | 0.0608 | 13/16 |
| G-ABS | 0.008234 | 0.646 | 0.0926 | 10/18 |
| G-DES | 0.00347 | 1.096 | 0.0436 | 7/17 |
| R-ABS | 0.007148 | 0.970 | 0.1175 | 10/15 |
| R-DES | 0.001301 | 1.402 | 0.0440 | 12/17 |

JMAK is lowest in unweighted original-scale RMSE on all six curves, with two fitted parameters versus one for CV3 or CVD3. The ranking describes the approved objective and selected samples; it is not a statistical model-selection test. All 18 nominal fits, intervals and coefficients remain in results/stage03/kinetic_fits.csv.

No fitted coefficient is an atomic diffusivity. Coefficients are retained as results and have not been adopted as inputs to another physical model. Eight observations slightly exceed their tabulated normalization maxima; they remain in the data and residual objective.

Functions: JMAK X = 1 - exp[-(Kt)^n]; CV3 1 - (1-X)^(1/3) = kCV t; CVD3 1 - 2X/3 - (1-X)^(2/3) = kCVD t. K, kCV and kCVD are in s⁻¹; n is dimensionless. X uses the declared finite-window capacity normalization.

## Residuals and uncertainty limits

![Figure 2. Two illustrative source-scale fits and their signed residuals, drawn from the existing Stage 3 predictions. Complete plots and residuals for all six curves are included in the project files. No physical model is inferred from this illustration.](../figures/stage05/kinetic_diagnostics_report.png)

Figure 2. Two illustrative source-scale fits and their signed residuals, drawn from the existing Stage 3 predictions. Complete plots and residuals for all six curves are included in the project files. No physical model is inferred from this illustration.

Every global candidate has mismatches outside some combined raster extraction envelopes, and residuals vary systematically across the traces. No global candidate is accepted as a validated description of the entire microscopic mechanism. Unknown experimental uncertainty prevents a formal statistical rejection test.

All retained observations are fitted on their original capacity scale over the observed interval. The source maximum is fixed. The source clock is retained, with no fitted induction offset. The JMAK, CV3 and CVD3 forms use positive rate parameters and physically bounded model fractions; observed fractions above one are preserved rather than clipped.

Raster stress ranges come from eight coherent timing/ordinate perturbations for each nominal fit. They are deterministic extraction sensitivity cases, not experimental confidence intervals or exhaustive error bounds. They exclude unknown measurement, normalization-capacity, induction and model uncertainties. Graphical samples are correlated and are not experimental replicates. Numerical solver refinement changes predictions by less than 0.000001 wt percentage points, which establishes numerical stability for this objective only.

## Dislocation descriptors and attribution

C04 defines ℓ = 1/√ρ from density estimates obtained by convolutional multiple whole profile (CMWP) X-ray diffraction fitting. With ρ in m⁻², ℓ is in m. This geometric descriptor does not specify a hydrogen travel distance, core connectivity, trapping strength or pipe diffusivity. Source ρ uncertainties are unreported, so spacing uncertainty is not quantified. [S13 Table 4; approved A02]

| Composition | State and phase | ρ in 10¹⁵ m⁻² | ℓ nm |
| --- | --- | --- | --- |
| Pure milled reference | MgH2 as milled | 4.5 | 14.91 |
| Pure milled reference | Mg after dehydrogenation | 1.9 | 22.94 |
| FeTiH | MgH2 as milled | 11.7 | 9.25 |
| FeTiH | Mg after dehydrogenation | 1 | 31.62 |
| FeTiH/rGO | MgH2 as milled | 13.5 | 8.61 |
| FeTiH/rGO | Mg after dehydrogenation | 1 | 31.62 |
| FeTiH/GO | MgH2 as milled | 9.8 | 10.10 |
| FeTiH/GO | Mg after dehydrogenation | 0.5 | 44.72 |

![Figure 3. Geometric descriptors are separated by phase. The pure reference here was itself milled; it is not Huot's unmilled control. The phase change prevents interpreting the two panels as one-phase defect recovery.](../figures/stage04/dislocation_spacing.png)

Figure 3. Geometric descriptors are separated by phase. The pure reference here was itself milled; it is not Huot's unmilled control. The phase change prevents interpreting the two panels as one-phase defect recovery.

The rGO composite has the highest as-milled density, whereas GO has the greater reported fixed-time uptake and release. This contradicts an unconditional cross-composition density-only ranking. It does not reject a dislocation contribution under controlled chemistry and matched working state. Source S12 also cautions that overall kinetics does not directly correlate with raw CMWP descriptors in its own material/processing context. Those cohorts are not pooled as independent validation.

## Observed pressure control

C03 retains all 44 approved PCT samples at 623 K. Source-axis pressure values are reported values; their reference is unconfirmed. Points are compared at 29 existing source-content anchors within paired branch overlap. Interpolation is linear in log pressure between neighboring source points, consistent with the original graph. This is a numerical observation comparison, not an equilibrium model. [S01 Figure 5]

![Figure 4. Observed branches and raster bounds. Unmilled desorption was explicitly not equilibrated. Connecting points in content order does not reconstruct the pressure/time protocol or per-point hold history.](../figures/stage05/huot_pct_control.png)

Figure 4. Observed branches and raster bounds. Unmilled desorption was explicitly not equilibrated. Connecting points in content order does not reconstruct the pressure/time protocol or per-point hold history.

| Branch | Existing source content wt% | Unmilled reported MPa | Milled reported MPa |
| --- | --- | --- | --- |
| ABS | 5.93 | 0.763 | 0.590 |
| DES | 1.42 | 0.299 | 0.487 |

These illustrative matched-content values are nominal interpolations; they are not estimates of an equilibrium pressure change. Three source points share the same low nominal content but different pressures. They are retained without averaging and lie outside the common desorption comparison interval. The incomplete equilibration history, pressure convention and single temperature prevent an enthalpy/entropy fit or a thermodynamic hysteresis claim.

A change in mobility changes the approach to equilibrium. A true equilibrium-pressure change requires a changed free-energy balance. The present observations do not separate these possibilities quantitatively. Compatible multi-temperature equilibrium data would require an additional approved input set. [S04; C001 deferral]

## Hypothesis assessment and processing proposal

| ID | Claim tested | Assessment |
| --- | --- | --- |
| H01 | Milling improves finite-time source sorption | Consistent |
| H02 | Dislocations uniquely explain the Huot improvement | Not distinguishable |
| H03 | Largest as-milled density always gives largest fixed-time source capacity | Inconsistent as a ranking rule |
| H04 | One global candidate matches every point within raster bounds | Inconsistent with the recorded extraction bounds |
| H05 | The kinetic fit identifies a unique microscopic rate limit | Not distinguishable |
| H06 | The PCT establishes a true equilibrium pressure or enthalpy shift | Not distinguishable |

The H03 and H04 classifications apply to their explicit descriptive claims. They are not a controlled rejection of dislocation physics or a statistical rejection of a kinetic mechanism. The causal tests remain underdetermined by chemistry, phase, surface and cycling differences. The full evidence and limits for each claim are in results/stage05/hypotheses.csv.

## Recommended processing direction

Use the documented milled reference as an evidence-backed performance comparison, rather than optimizing for the largest dislocation density. Prioritize reproducible sorption performance at matched source conditions while tracking particle and surface state, phase fractions and the microstructure present during the working cycle. The current evidence does not select an optimum milling duration, a universal catalyst or an isolated dislocation-response coefficient.

A further comparison should hold chemistry and activation/cycling history fixed, measure density in the same phase and working state as the sorption data, and include an appropriately characterized reference. A recovery treatment could be useful only if its other effects on size, surface and phase are also measured. No new treatment setting is selected or used in this run; any such study needs a documented input/protocol amendment.

This recommendation is supported by the measured finite-time improvement and by the failure of the density-only ranking across the catalyzed powders. Its practical benefit is a testable processing strategy. Its present limitation is that the independent contribution of dislocations remains unquantified.

## Material context and output completion

| Material family | Storage picture | Interpretation for the present project |
| --- | --- | --- |
| LaNi5Hx | Hydrogen storage in an intermetallic host, with composition-dependent phase behavior. | Useful qualitative reversibility benchmark; no unmatched numerical performance ranking is made. |
| MgH2 | A binary hydride formed through Mg/H transport and phase transformation. | Kinetics, material state and thermodynamic stability must be assessed separately. |
| NaAlH4 | A complex alanate with staged decomposition and reformation chemistry. | Catalysis and phase-reaction steps limit direct transfer of MgH2 kinetic parameters. |

This benchmark is qualitative and uses the supplied approved context sources. It does not introduce new numerical capacities, temperatures or reaction enthalpies. [S06 Chapter 13; S07 printed pp. 31-32 / PDF pp. 8-9]

| Output | Status | Delivered interpretation |
| --- | --- | --- |
| O1 | Complete as narrowed | Cited phase and transport context; no atomic-coordinate reconstruction. |
| O2 | Complete as narrowed | Dislocation context; numerical point-defect chemistry excluded. |
| O3 | Complete | Approved input package, provenance, compatibility and uncertainty records. |
| O4 | Deferred | No compatible calibrated D(T) or density-response relation. |
| O5 | Complete as narrowed | One-defect descriptors and non-identifiability assessment. |
| O6 | Excluded | No supported MgH2 trap-input set adopted. |
| O7 | Excluded | No spatial moving-front solver implemented or claimed verified. |
| O8 | Complete with limits | Measured comparisons and descriptive fits; mechanistic mismatches retained. |
| O9 | Complete as control | Observed PCT comparison; thermodynamic fitting remains deferred. |
| O10 | Complete as narrowed | Hypotheses, processing proposal and qualitative benchmark. |

Completion refers to the approved reduced calculation list. Excluded calculations are not mislabeled as performed, and no mass-conservation, analytical-diffusion or coupled-hysteresis verification is claimed for an unimplemented spatial/response model.

## Updated plan and reproducibility

The approved computational run is complete. The next decision is whether the present evidence-limited conclusion is sufficient, or whether a causal dislocation or thermodynamic claim is required. The following work is proposed only; it has not supplied new inputs to this run.

| Step | Proposed work | Evidence required | Decision gate |
| --- | --- | --- | --- |
| 1 | Resolve specimen and measurement conventions | Establish capacity denominator, pressure reference, clock/hold history and exact cycling state. | Before intrinsic cross-source rate or thermodynamic comparison. |
| 2 | Obtain matched defect and sorption evidence | Hold chemistry/protocol fixed and characterize phase-specific working-state density together with particle/surface information. | Before estimating an independent dislocation effect. |
| 3 | Obtain equilibrated temperature-series PCT | Document separate branches and equilibration/hold criteria for each processing state. | Before fitting enthalpy/entropy or equilibrium hysteresis. |
| 4 | Select a compatible transport measurement and model | Specify what diffusivity is measured, its phase/geometry/regime, and independently supported response inputs. | Before introducing D(rho), traps or a moving front. |

Continue autonomously within approved scope. Pause for approval before using new datasets, numerical assumptions, changed applicability or fitted parameters as later physical-model inputs. New experiments and operating settings have not been authorized by these research suggestions. The full updated plan is in final/updated_plan.md.

## Verification and reproduction

The approved baseline contains 231 source records and five analysis definitions/assumptions. Stage 3 retains 18 nominal fits and 144 raster stress fits. The remaining calculations retain eight density/spacing states, four PCT branches and six hypothesis assessments. Numerical checks cover approval hashes, dimensions, source signs, physical fraction bounds, residual reconstruction, solver refinement and independent equation/interpolation checks.

Run the project validators before material calculations. Pinned calculation dependencies are in results/stage03/requirements.txt. Reproduce Stage 3 with scripts/stage03_kinetics.py and scripts/verify_stage03.py. Reproduce C03/C04 with scripts/remaining_analysis.py and scripts/verify_remaining.py. The report builder reads these results. final/package_manifest.json records package hashes; final/final_audit.json records final checks. All paths are relative to project-run.

Unknown experimental uncertainty, correlated graphical sampling, capacity normalization and state mismatch remain scientific limits even when numerical tests pass. Parameter stress ranges are not measurement confidence intervals. Fitted coefficients remain results and were not used to create a physical transport law.

## References and evidence locations

[S01] Huot et al. (1999). Structural study and hydrogen sorption kinetics of ball-milled magnesium hydride. https://doi.org/10.1016/S0925-8388(99)00474-0 Printed pp. 496-499; Section 2, Section 3.2, Table 1, Figures 3-5.

[S02] Sabitu, Fagbami and Goudy (2011). Kinetics and modeling study of magnesium hydride with various additives at constant pressure thermodynamic driving forces. https://doi.org/10.1016/j.jallcom.2010.11.174 Printed pp. S589-S590; Figures 2-4; Equations 1-4.

[S03] Hamm and Pundt (2017). FEM simulation supported evaluation of a hydrogen grain boundary diffusion coefficient in MgH2. https://doi.org/10.1016/j.ijhydene.2017.05.050 PDF p. 2 Equation 3; pp. 2-3 geometry; pp. 5-6 time dependence.

[S04] Li et al. (2021). Thermodynamics and kinetics of hydriding and dehydriding reactions in Mg-based hydrogen storage materials. https://doi.org/10.1016/j.jma.2021.10.002 Sections 2.1 and 3.1; Equations 20-21.

[S05] Pundt and Wagner (2024). Hydrogen Interactions with Defects in Materials. https://doi.org/10.1002/cite.202300235 Sections 5-7 and 9.

[S06] Walker, editor (2008). Solid-state hydrogen storage: Materials and chemistry. Grant Chapter 13 Sections 13.3-13.7; Gray Chapter 7 Sections 7.2-7.6; printed p. 372 corresponds to PDF p. 385.

[S07] Zuttel (2003). Materials for hydrogen storage. https://doi.org/10.1016/S1369-7021(03)00922-2 Printed pp. 29-32; Figures 4-6; Table 2.

[S12] Paramonov et al. (2026a). Detailed microstructural analysis and hydrogenation performance of ball-milled nanocrystalline MgH2 powders co-catalyzed by FeTiH2 and GO. https://doi.org/10.1016/j.jallcom.2026.186509 PDF pp. 2-3 methods; pp. 9-12 Figures 8, 12, 15; discussion.

[S13] Paramonov et al. (2026b). Hydrogen storage performance and microstructure of ball-milled MgH2 catalyzed by FeTiH2, GO and rGO. https://doi.org/10.1016/j.jmrt.2026.04.007 PDF p. 3 methods; p. 9 Figure 12; p. 10 Table 2; p. 11 Table 4.

[S14] Revesz et al. (2023). Microstructure and Hydrogen Storage Performance of Ball-Milled MgH2 Catalyzed by FeTi. https://doi.org/10.3390/en16031061 Methods, CMWP discussion and kinetics; alternative candidate only.

Sources S02 and S03 are retained for context and compatibility limits; their excluded numerical batches were not used as calculation inputs. Source S12 supplies qualitative contrary/limiting evidence, and S14 remains an alternative reviewed source without an adopted numerical dataset. Source S13 cohorts are not silently pooled with S12 as independent validation.

The source catalogue, specimen mapping, evidence categories, raw digitization and exact user decision are preserved under 01_input_data. Original proposals and the Excel review retain their submission labels; the approved baseline and decision log define current authorization.
