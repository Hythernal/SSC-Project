SSC PROJECT | APPROVED C002 v1 + F001 v1 | 13 NOVEMBER 2026

# Mg / MgH2: dislocation predictions tested against ball milling

The approved reduced calculation is complete. Huot (1999) is the main experimental comparison; external references supply the elastic properties, equation form and assumption context. Reference data are shown first, followed by thermodynamic and kinetic predictions as dislocation density and approved parameters vary.

## 1. Reference kinetics: what the measurements establish

![01_measured_kinetics](../../figures/C002_reference/01_measured_kinetics.png)

Huot Figures 3-4: unmilled and 20 h ball-milled powder. The 573 K absorption and 623 K desorption records retain separate protocols. The source wt% denominator is unresolved. Horizontal bars and shaded ranges describe graphical extraction, not measurement confidence intervals. [S01]

<b>Observed:</b> the milled specimen absorbs/releases more hydrogen over the displayed finite times. <b>Predicted:</b> the tested elastic model produces small pressure shifts, while the approved rate-response families fail to reproduce the full milled desorption change. This limits the selected models; it does not establish that dislocations make no contribution.

The model distinguishes hcp Mg from rutile MgH2 and balances Mg + H2 = MgH2. A dislocation is an extended line defect; density is line length per volume (m^-2). Elastic storage and altered reaction/transport routes can act differently. No numerical vacancy population, fictitious point-defect reaction or atomic transport pathway is inferred from this continuum calculation. [S01, S15-S17; approved qualitative context]

# 2. Reference kinetic fit before defect modification

![02_reference_fits](../../figures/C002_reference/02_reference_fits.png)

Eight unmilled 623 K desorption observations, 400-1950 s. The ball-milled target is withheld. Four JMAK capacity/offset scenarios and competing CV3/CVD3 models are fitted to the original source scale. [S01; F001]

| JMAK fit | Kref (s^-1) | n | RMSE (pp) | Outside raster |
| --- | --- | --- | --- | --- |
| C1-O0 | 0.000561493991 | 2.688073 | 0.044901 | 0/8 |
| C1-O1 | 0.000558601529 | 2.804426 | 0.075611 | 1/8 |
| C2-O0 | 0.000542751622 | 2.620011 | 0.053921 | 0/8 |
| C2-O1 | 0.000540417816 | 2.733401 | 0.084201 | 1/8 |

Capacity proxies C1=6.7255795 and C2=7.0842 source wt% reuse unmilled PCT maxima under an approved assumption. Initial release offsets O0=0 and O1=0.11082668 source wt% are also assumptions. They are not independently measured kinetic endpoints or initial inventories. The positive-offset fits are weaker sensitivity cases, each missing one combined raster envelope.

JMAK RMSE is 0.04490-0.08420 percentage points. CV3 (0.7743-0.8143) and CVD3 (1.1593-1.1825) have substantially larger systematic residuals and are excluded from adoption. A good JMAK fit and its exponent do not identify a microscopic mechanism or diffusivity.

F001 explicitly approves four nominal plus 32 paired raster-stress JMAK vectors. Each K/n/capacity/offset vector remains intact in every prediction. Raster perturbations are coherent extraction stresses, not independent replicate experiments or statistical confidence bounds. The source supplies no usable original measurement uncertainties.

# 3. Thermodynamics derived from the PCT observations

![03_reference_thermodynamics](../../figures/C002_reference/03_reference_thermodynamics.png)

Four digitized Huot Figure 5 branches at 623 K, 44 observations. These are published graphical data, not original laboratory raw records. Unmilled desorption was not equilibrated and remains an observed branch only. [S01]

## Calculated quantity and pressure reference

The derived relative gas chemical potential is <b>mu_H2,rel = R T ln(P_abs / 100000 Pa)</b>, per mole H2, using the approved ideal-gas assumption f=P_abs. Both pressure conventions are retained: P_abs=P_reported, and P_abs=P_reported+101325 Pa. The offset is standard atmosphere, not a measured ambient laboratory pressure. [C002-A11/A12; S19]

This is a relative gas chemical-potential profile along each observed branch. It does not constitute an absolute solid free-energy curve. One temperature cannot identify new reaction enthalpy/entropy, so no new van't Hoff fit is made.

## Reference used to generate new thermodynamic curves

Unmilled absorption is an approved provisional equilibrium proxy. Its log absolute pressure is interpolated versus retained source hydrogen content. The predicted branch keeps its shape and capacity domain. No source-content extrapolation, active-mass correction or conversion to a confirmed atomic H/Mg scale is performed.

Huot reports little absorption-plateau change after milling. The extracted branches also differ in shape/content span. Both statements are retained. Desorption operating pressure differs between source passages (10000 versus 15000 Pa); neither value is silently selected. Branch separation is not automatically equilibrium hysteresis.

# 4. New thermodynamic curves versus dislocation density

![04_defect_PCT_predictions](../../figures/C002_reference/04_defect_PCT_predictions.png)

Hypothetical MgH2 density grid: 0, 5e14, 1e15, 4.5e15, 1e16 and 1.35e16 m^-2. Main reference density 5e14 m^-2; Mg/hydride density ratio 1, edge fraction 0.5, core cutoff b and stiffness factors 1. Both pressure conventions remain visible. None is a measured Huot defect density. [C002-A01-A08]

| Hydride density (m^-2) | delta_g (J/mol H2) | P / Preference |
| --- | --- | --- |
| 0 | -7.256 | 0.998600 |
| 5e+14 | +0.000 | 1.000000 |
| 1e+15 | +6.261 | 1.001209 |
| 4.5e+15 | +43.853 | 1.008502 |
| 1e+16 | +94.853 | 1.018480 |
| 1.35e+16 | +124.773 | 1.024380 |

<b>P_scenario / P_reference = exp[delta_g / (R T)].</b> The main density sweep gives pressure changes from <b>-0.14% to +2.44%</b> at 623 K. The two-solid correction includes both hydride and metal elastic energies and subtracts the reference-state energy. Density alone is not assigned a destabilization sign.

The curves are new conditional predictions under fixed shape, fixed lattice, elastic-energy-only and equilibrium-proxy assumptions. They do not measure defect thermodynamics in Huot powder. Core chemistry, defect entropy, density evolution and new phase fractions are not modelled.

# 5. Thermodynamic parameter variations and phase accounting

![05_defect_energy_sensitivity](../../figures/C002_reference/05_defect_energy_sensitivity.png)

The 78 scenarios are 13 one-factor settings at six densities: reference density, metal/hydride density retention, line character, core cutoff and separate phase stiffness factors. They are not a full Cartesian uncertainty sweep. [C002 approved assumptions]

| Phase | G (GPa) | Poisson ratio | Vm (cm3/mol reaction) |
| --- | --- | --- | --- |
| Mg hcp | 19.34025 | 0.276906 | 13.88529 |
| MgH2 rutile | 35.96000 | 0.221000 | 18.52719 |

For each phase: <b>U = G b^2 rho ln[1/(c_core b sqrt(rho))] / (4 pi kappa)</b>, kappa=1-f_edge nu and U(0)=0. The formation correction is <b>delta_g = [V_H U_H - V_Mg U_Mg]_scenario - [V_H U_H - V_Mg U_Mg]_reference</b>. Invalid log-cutoff domains are rejected. The candidate Burgers vectors remain approved continuum assumptions. [S17 equation structure; C002]

Mg uses Voigt-Reuss-Hill moduli derived from the approved experimental stiffness entries reproduced by Zhou; MgH2 uses static DFT Hill properties from Benyelloul. Fixed-lattice transfer to 623 K and separate 0.8/1/1.2 stiffness factors remain assumptions. No ZK60 alloy property is transferred from the line-energy source. [S15-S17]

Across this one-factor set, delta_g ranges from <b>-51.11 to +231.38 J/mol H2</b>, giving <b>-0.98% to +4.57%</b> pressure change. These are scenario extrema, not experimental error bars or guaranteed bounds for all possible joint parameter combinations.

# 6. New kinetic curves versus dislocation density

![07_kinetic_density_families](../../figures/C002_final/07_kinetic_density_families.png)

623 K desorption under the Huot protocol. Colour identifies hypothetical density; bands span both signs of the approved response. The main nominal C1/O0 vector is used for clarity. F=1 and rho=rho_ref give the reference response. Dashed segments mark source-clock or mapped-clock extrapolation.

## Approved conditional response

<b>K(rho) = Kref F^u</b>, with <b>u = (rho_H-rho_H,ref)/(1.35e16-rho_H,ref)</b>. Release magnitude is <b>y(t)=y0+(C-y0){1-exp[-(K(rho)t)^n]}</b>. C, y0 and n remain fixed within each adopted joint vector; the signed source change is -y(t). The model does not adjust equilibrium when only F changes.

Small-response anchors F=0.9, 1 and 1.1 are an approved sensitivity scale, informed only qualitatively by the preliminary HPCI Mg simulations. Their 300-600 K nanoscale uptake result is not a validated 623 K powder-desorption bound. The separate F=0.5, 1 and 2 family is an explicitly uncalibrated wider stress test. [S18; C002-A16/A17]

All six density states are evaluated for three reference densities (0, 5e14 and 4.5e15 m^-2) and all 36 adopted fit vectors. With the shared F=1 counted once, this gives <b>3240 unique parameter states</b>. Both acceleration and retardation are retained; a lower-than-reference density represents relaxation.

These are apparent whole-specimen rate changes under a fixed protocol. K is not atomic D, and the rate closure is not derived from the elastic free-energy correction. The branches form separate conditional predictions, not a fully coupled affinity-dependent reaction or spatial diffusion solver.

# 7. Kinetic parameter variation and extrapolation limits

![08_kinetic_parameter_sensitivity](../../figures/C002_final/08_kinetic_parameter_sensitivity.png)

Left: all 36 paired vectors at maximum density and F=2, with four nominal curves. Right: the independent reference-density sensitivity of K/Kref, at both accelerating and retarding F anchors. Envelopes are conditional sensitivities, not confidence intervals.

## When a calculation is an extrapolation

The fit interval is <b>400-1950 s</b>. A prediction is flagged if its physical source time or its mapped reference time <b>t_mapped=(K/Kref)t</b> lies outside that interval. Three of the six milled target times (100, 200, 300 s) precede the reference fit. For F=2 at maximum density, mapped time exceeds 1950 s beyond 975 s. The stored CSVs carry both flags for every target prediction.

All 3240 states preserve the F001 joint K/n pairs, endpoint assumptions and coherent raster stresses. Using marginal minimum K with a separately chosen maximum n would create an unapproved vector and is not done. Positive-offset vectors remain weaker sensitivity fits.

## Conditional timing descriptors

The delivered characteristic_times.csv gives t_alpha50 and t_alpha90 for each scenario, defined relative to that vector's assumed capacity and offset: <b>t_alphaq = [-ln(1-q)]^(1/n)/K</b>. These are model times to normalized progress, with extrapolation flags. They are not measured endpoint-based t50/t90 values or identified induction times. At fixed n, the model times scale as 1/(K/Kref).

Neither source uncertainty nor missing endpoint information is repaired by a numerical sensitivity envelope. Solver refinement of the original fits changes predictions by less than 5e-9 source percentage points; this is a numerical stability check, not experimental validation.

# 8. Predictions compared with the withheld milled specimen

![09_validation_and_required_response](../../figures/C002_final/09_validation_and_required_response.png)

Left: joint approved fit/endpoint/density/F sensitivities including target-clock raster bounds. Neither family intersects any of the six target raster envelopes. Right: inverse rate diagnostic after comparison; it is not used to recalibrate the predictions. [Huot 623 K desorption]

The best RMSE among evaluated states is <b>3.890</b> source percentage points for the small family and <b>2.800</b> for the wider family. Both cover <b>0/6</b> target raster envelopes for all three reference-density cases. This is a mismatch within tested scenarios, not a statistical rejection using experimental error bars.

Pointwise inversion of the four nominal JMAK vectors would require multipliers <b>3.26-6.33</b>. The paired-fit/target-raster diagnostic range is <b>3.04-10.34</b>. These values vary with time and exceed the approved 2x maximum. They are diagnostic results only; neither a new density law nor an adopted parameter range.

## PCT comparison at matched source hydrogen content

| Source H (wt%) | Unmilled proxy (MPa) | Milled (MPa) | ln(M/U) |
| --- | --- | --- | --- |
| 5.926548 | 0.763099 | 0.589986 | -0.257289 |
| 6.700413 | 0.970689 | 0.661001 | -0.384250 |

Only two original milled absorption points overlap the reference content domain; the table uses the zero-offset convention at the reference density. Small elastic shifts do not reproduce the nominal matched-content separation. Shape/capacity differences, unknown mass basis and the equilibrium proxy limit this comparison. No missing branch domain is extrapolated. The full pressure-convention residual sweep remains in figures/C002_reference/06_PCT_comparison_residuals.*.

# 9. Hypotheses, design implication and material context

| Hypothesis | Assessment | Meaning |
| --- | --- | --- |
| H01 Ball milling improves finite-time Huot sorption performance | consistent | Does not isolate dislocations from surface, particle, phase or cycling changes. |
| H02 The tested elastic shape-preserving model reproduces the milled absorption PCT branch | inconsistent within tested nominal scenarios | Equilibrium proxy, unknown mass basis and fixed shape/capacity limit interpretation; no unique rejection of all dislocation physics. |
| H03 The small-response density-rate family explains the milled desorption curve | inconsistent within approved scenarios | Includes conditional early/mapped-time extrapolation and assumed endpoints; a model-family check, not statistical experimental rejection. |
| H04 The wider 0.5-2 rate family explains the milled desorption curve | inconsistent within approved scenarios | The wider F values are stress assumptions; no independently measured Huot density-rate law exists. |
| H05 Dislocations are the sole cause of the measured milling improvement | not distinguishable | Failure of this response family does not prove that dislocations make no contribution. |
| H06 Faster measured kinetics establishes equilibrium hydride destabilization | inconsistent as an inference | Measured finite-time pressure separation is not automatically an equilibrium pressure shift. |

## Processing and measurement proposal

Ball milling is supported as a route to better finite-time sorption in the observed Huot comparison. This model does not establish an optimum milling duration or an optimum dislocation density. Increasing density alone is not justified as a guarantee of greater capacity or lower equilibrium pressure; the model retains capacity, and the elastic energy changes are small.

The useful next test would characterize phase-specific working-state density alongside particle/surface condition and cycling history, using the same sorption protocol and equilibrated PCT branches. A carefully characterized defect-relaxation comparison could help separate defect changes from concurrent material changes. No new temperature, duration or experimental numerical setting is selected here. These are research proposals; new data and protocols still need approval before calculation.

| Material | Qualitative storage picture | Relevance |
| --- | --- | --- |
| LaNi5Hx | Interstitial hydrogen in an intermetallic host | Reversibility context; no unmatched numerical ranking |
| MgH2 | Binary hydride and Mg/H phase transformation | Separate finite-time rate, material state and equilibrium stability |
| NaAlH4 | Complex alanate with staged decomposition/reformation | Catalysis and reaction steps prevent transfer of MgH2 rate constants |

The benchmark reuses the approved qualitative context from supplied S06 Chapter 13 and S07 printed pp. 31-32 (PDF pp. 8-9). No new capacities, temperatures or enthalpies are introduced. Quantitative milling-energy and system-level design benefits remain unavailable.

# 10. Scope, reproducibility and evidence audit

| Output | Status in this reduced run | Delivered scope |
| --- | --- | --- |
| O1 | Complete qualitative context | hcp Mg and rutile MgH2, phase-specific dislocation picture |
| O2 | Complete qualitative context | Dislocation line density/character and competing roles; no fictitious point-defect populations |
| O3 | Complete | C002 and F001 exact approved baselines and provenance |
| O4 | Deferred | No intrinsic D(T) or atomic diffusivity claimed |
| O5 | Complete conditional | Dislocation density and approved parameter variations |
| O6 | Excluded | No trapping model in the approved reduced calculation |
| O7 | Excluded | No spatial moving-front solver in the approved reduced calculation |
| O8 | Complete conditional | Reference fits, approved kinetic scenarios, extrapolation and held-out comparison |
| O9 | Complete conditional | Single-temperature PCT/gas chemical potential and elastic energy shifts; no new deltaH/deltaS |
| O10 | Complete within reduced model | Hypothesis classification and qualified processing/measurement design |

Verification: <b>21 reference checks and 20 final numerical checks pass</b>, alongside C002/F001 approval gates. Checks cover exact input hashes, whole fit vectors, independent equations, zero/reference controls, positivity, lumped progress bounds, residual reconstruction, inverse diagnostic round trips and unchanged equilibrium under rate-only changes. They do not validate the assumed material responses. No spatial conservation, analytical diffusion agreement or hysteresis convergence is claimed for an unimplemented model.

Canonical inputs are approved/C002_v1 and approved/F001_v1 under 01_input_data. The frozen review packets retain their original submission labels; decision records and approved baselines define authority. Historic C001 and interim C201-C203 results remain intact. Current numerical data and manifests are in results/C002_final; PNG/SVG graphs are in figures/C002_reference and figures/C002_final. All scientific dependencies and hashes are recorded in run_manifest.json and figure_manifest.json.

Reproduce: verify_C002.py and verify_F001.py with --require-approval; analyze_C002_final.py; verify_C002_final.py; plot_C002_final.py; build_C002_final_report.py. For a full rebuild, first reproduce the C002_reference stage as documented there. Use the recorded Python/dependency versions. Re-render and visually inspect every regenerated PDF page before renewing render_review.json. Final audit is audit.json.

## Principal sources and exact evidence locations

[S01] Huot et al. (1999), DOI 10.1016/S0925-8388(99)00474-0, Sections 2/3.2, Figures 3-5. [S15] Benyelloul et al. (2015), Revue des Energies Renouvelables 18, 611-631, Tables 1/2/4, PDF pp. 4/5/15. [S16] Zhou et al. (2019), DOI 10.1002/cphc.201800991, archived manuscript p. 9, experimental Mg entries. [S17] Cengeri et al. (2024), DOI 10.1007/s10853-024-09529-0, Eq. 6, PDF p. 5; equation form only. [S18] HPCI report hp240198 (2025), pp. 2-3, preliminary nanoscale Mg context only. [S19] NIST 2022 CODATA tables (2024 publication), SI constants. External density records in S13 provide magnitude context only; they are not Huot measurements. Exact raw/SI values, local source hashes, extraction methods, uncertainty and compatibility limits remain in the C002/F001 reviews and approved tables.
