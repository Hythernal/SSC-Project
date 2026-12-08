# C002 reference and dislocation thermodynamic results

C002 v1 is approved. Completed: C201 reference kinetics, C202 PCT-derived thermodynamics, C203 elastic defect scenarios and the thermodynamic diagnostic part of C205. C204 density-dependent kinetic predictions remain pending F001 approval. This is an interim result report, not a claim that the full predictive project is complete.

## Reference kinetics

![Measured kinetics](../../figures/C002_reference/01_measured_kinetics.png)

![Reference fits](../../figures/C002_reference/02_reference_fits.png)

Four JMAK endpoint/offset fits use only eight unmilled 623 K desorption points over 400-1950 s. K=0.0005404178156 to 0.0005614939909 s^-1; n=2.6200114 to 2.8044256. JMAK RMSE is 0.04490-0.08420 source-wt% percentage points. CV3/CVD3 have much larger systematic residuals and are not proposed for adoption. The positive-offset JMAK variants each miss one combined raster envelope. Endpoints remain assumptions; no D or unique mechanism is inferred. [Exact fitted-result proposal](../../01_input_data/F001/review.md).

## Reference PCT thermodynamics

![Reference PCT and relative gas chemical potential](../../figures/C002_reference/03_reference_thermodynamics.png)

Use only the approved ideal-gas relation mu_H2_rel=RT ln(P_abs/100000 Pa), with pressure offsets 0 and 101325 Pa. This is relative gas chemical potential, not an absolute solid free energy. Unmilled absorption is a provisional equilibrium proxy. Unmilled desorption is explicitly not equilibrated. No new deltaH, deltaS, hysteresis solver or 573 K equilibrium transfer is calculated.

## New defect predictions and variations

![Predicted PCT families](../../figures/C002_reference/04_defect_PCT_predictions.png)

![Energy sensitivity](../../figures/C002_reference/05_defect_energy_sensitivity.png)

The main six-density sweep gives delta_g=-7.256437 to +124.773457 J/mol H2 and a pressure ratio 0.998600100 to 1.024380416 at 623 K (-0.140% to +2.438%). The full 78-state one-factor set gives delta_g=-51.109288 to +231.380000 J/mol H2 (-0.982% to +4.568% pressure change). These are conditional stored-energy predictions; densities are not measured Huot properties. Both MgH2 and Mg contributions and the reference-state correction are included. Static/hot-property, lattice, character, cutoff, entropy and core-energy assumptions retain their C002 limits. One-factor extrema are not exhaustive joint extrema or confidence bounds.

## Experimental comparison and handoff

![Held-out PCT residuals](../../figures/C002_reference/06_PCT_comparison_residuals.png)

Only two original milled absorption points overlap the reference content domain. The tested small shape-preserving shifts do not reproduce their nominal matched-content differences. This is a prediction-family limitation, not proof of equilibrium destabilization or unique defect causality. The source's plateau qualification and the retained curve-shape/content differences remain documented; inputs are not edited to force agreement.

F001 proposes four nominal JMAK vectors plus 32 paired raster-stress vectors (36 total) for conditional kinetic predictions. Any use outside 400-1950 s must be labelled extrapolation. No fitted vector has been used as a downstream kinetic-model input yet.

Verification: 21 checks passed. [Verification record](verification.json), [run manifest](run_manifest.json), [all fit values](kinetic_fits.csv), [thermodynamic scenarios](thermo_scenarios.csv), [predicted PCT points](predicted_PCT.csv), [nominal PCT comparison](PCT_comparison.csv). Reproduce with scripts/analyze_C002_reference.py, scripts/verify_C002_reference.py and scripts/build_C002_report.py using the recorded Python versions. The standalone PDF contains the main numerical tables and source notes.
