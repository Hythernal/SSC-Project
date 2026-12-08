# F001 v1: fitted-reference parameter adoption

Status: **pending user approval**. C002 v1 is approved. Reference fits and elastic thermodynamic predictions are complete; density-dependent kinetic curves have not used these coefficients.

Proposed adoption: the four nominal JMAK reference fits below, plus their eight paired raster-stress fits each, for **36 exact joint parameter vectors** in fitted_parameters.csv. These are the fitted outputs now proposed as inputs to C204 and the kinetic part of C205. K and n remain paired; a marginal lower K must not be combined with an unrelated upper n to invent a new fit. Capacity and initial-offset proxies retain their already approved C002 meanings.

| Fit ID | Capacity proxy (source wt%) | Initial release offset (source wt%) | K (s^-1) | n | RMSE (percentage points) | Points outside combined raster envelope |
|---|---|---|---|---|---|---|
| F001-JMAK-C1-O0 | 6.7255795 | 0 | 0.0005614939909 | 2.6880734 | 0.044901 | 0 |
| F001-JMAK-C1-O1 | 6.7255795 | 0.11082668 | 0.0005586015289 | 2.8044256 | 0.075611 | 1 |
| F001-JMAK-C2-O0 | 7.0842 | 0 | 0.0005427516224 | 2.6200114 | 0.053921 | 0 |
| F001-JMAK-C2-O1 | 7.0842 | 0.11082668 | 0.0005404178156 | 2.7334014 | 0.084201 | 1 |

The zero-offset fits have lower RMSE and no nominal points outside the combined extraction envelopes. Both positive-offset variants are retained only as explicitly weaker endpoint-sensitivity cases: each has one nominal point outside the combined raster envelopes. Across all four nominal fits K is approximately 5.4042e-4 to 5.6149e-4 s^-1, and n is approximately 2.6200 to 2.8044. The input CSV contains full precision.

## Adequacy and intended interpretation

- Calibration uses only eight unmilled Huot desorption observations at 623 K, source times 400-1950 s. Ball-milled data were withheld from fitting.
- The four JMAK fits give RMSE 0.04490-0.08420 source-wt% percentage points. The CV3 fits give 0.7743-0.8143, and CVD3 gives 1.1593-1.1825. CV3/CVD3 show systematic residuals and are **not proposed for predictive adoption**.
- The local log-parameter condition is about 5.1-5.3; the logK/logn correlation is about 0.51-0.59. These diagnose the conditional objective geometry, not statistical confidence. Endpoints are assumed proxies, not identified measurements.
- Solver refinement changes predictions by less than 5e-9 percentage points. Raster-stress ranges do not represent original experimental error bars, independent replicates or confidence intervals.
- Adopting these fits permits conditional extrapolation outside the 400-1950 s calibration interval when constructing the approved kinetic scenarios. Any resulting early-time/late-time prediction must be visibly labelled extrapolation, with the assumed endpoint and clock origin retained. It must not be presented as a validated baseline measurement. If the extrapolation disagrees with the ball-milled experiment, record the model limitation rather than refitting the target.
- The resulting K(rho) is a whole-particle phenomenological response under C002 assumptions. Neither K nor n is an atomic diffusion coefficient or proof of a dislocation mechanism. No 573 K equilibrium extrapolation or new activation energy is approved here.

Review the [reference and thermodynamic report](../../results/C002_reference/reference_and_thermodynamic_report.pdf), [all model fits](../../results/C002_reference/kinetic_fits.csv), [original-scale residuals](../../results/C002_reference/kinetic_residuals.csv) and [full proposed vectors](fitted_parameters.csv). The original C002 fit-reuse gate is being observed; no adoption decision has been inferred from the C002 input approval.
