# C002 reference and dislocation thermodynamics

Current result: C201 reference kinetics, C202 PCT thermodynamics and C203 elastic defect-energy scenarios are complete. C204 and the kinetic part of C205 await F001 fitted-result adoption. The report is an interim handoff, not the completed full prediction project.

- [Report](reference_and_thermodynamic_report.pdf) and [editable text](reference_and_thermodynamic_report.md)
- [All kinetic model fits](kinetic_fits.csv), [residuals](kinetic_residuals.csv) and [raster stresses](kinetic_raster_stress.csv)
- [PCT-derived values](reference_PCT.csv), [defect scenarios](thermo_scenarios.csv), [PCT predictions](predicted_PCT.csv) and [held-out comparison](PCT_comparison.csv)
- [Derived phase properties](derived_phase_properties.csv), [summary](summary.json), [verification](verification.json) and [dependencies](requirements.txt)
- [F001 adoption review](../../01_input_data/F001/review.md)

The main six-density sweep gives about -0.14% to +2.44% pressure change; the 78-state one-factor set gives about -0.98% to +4.57%, at 623 K under the approved elastic assumptions. Only two original milled absorption PCT points lie inside the reference content domain. The tested small shape-preserving shifts do not reproduce their nominal differences; this does not establish equilibrium destabilization or unique defect causality.

JMAK describes the reference curve much better than CV3/CVD3, but capacity and initial-content proxies are assumed. The four nominal JMAK vectors and 32 paired extraction-stress vectors are results pending F001 adoption. No density-dependent kinetic curve has used them. Future use outside 400-1950 s is explicitly proposed as conditional extrapolation in F001.

Reproduction: python -B scripts/analyze_C002_reference.py; python -B scripts/verify_C002_reference.py; python -B scripts/build_C002_report.py, from project-run with requirements.txt installed. The builder uses the supplied source folder tree and approved/C002_v1 inputs. After PDF regeneration, render and visually inspect every page and renew the visual-review record. Frozen proposal files retain their submission status; the explicit decision and versioned approved baseline define authorization.
