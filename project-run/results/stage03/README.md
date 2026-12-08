# Stage 3: approved reference kinetics

**Complete for C01 and C02 under C001 v1.** Five Huot fixed-time comparisons, six separate P26 sorption curves, 18 nominal model fits and 144 coherent raster-stress fits are saved. No dislocation spacing, PCT, diffusion, trapping or moving-front calculation was run in this stage. All 163 used source records match the approved baseline. Fitted coefficients are results; they have not been admitted as inputs to a subsequent physical model.

## Measured Huot comparison

The 20 h milled specimen has higher plotted hydrogen content at the approved absorption times and a larger release magnitude at the approved desorption times. These are source-basis curve comparisons. They do not establish an isolated dislocation effect, an intrinsic diffusivity or a common equilibrium endpoint.

| Branch / temperature | Source time (s) | Unmilled source wt% | Milled source wt% |
|---|---:|---:|---:|
| ABS / 573 K | 100 | 0.98 | 4.77 |
| ABS / 573 K | 500 | 1.66 | 6.99 |
| ABS / 573 K | 1500 | 2.70 | 7.23 |
| DES / 623 K | 500 | -0.19 | -5.42 |
| DES / 623 K | 700 | -0.52 | -6.39 |

Desorption values are signed changes, so a more negative value means greater plotted release. Absorption retains the source's nonzero initial content. No value at t=0 or final unmilled endpoint was invented. The original desorption caption/prose pressure discrepancy (0.015 versus 0.01 MPa) is unresolved. The exact wt% mass denominator and absolute/gauge pressure convention remain unconfirmed. No pressure-affinity correction was applied.

[Fixed-time results](huot_fixed_time.csv) include bracketing input IDs, SI source-basis fractions and coherent raster-stress ranges. Linear interpolation stays inside the retained common windows. [Huot graph](../../figures/stage03/huot_reference_comparison.png) preserves all retained observations; its shading shows the vertical extraction envelope, while timing stresses are recorded in the table.

## P26 finite-window timing metrics

Each branch uses its own source-reported Table 2 maximum. These maxima are finite-experiment capacities, not demonstrated equilibrium endpoints. Times below come from interpolation between observed samples, **not inversion or extrapolation of a kinetic fit**. Absorption and desorption are separate experiments at 573 K, with reported pressures of 1 MPa and 1 kPa respectively. Pressure reference and exact cycle number remain unresolved. All three compositions have the same nominal 3 h final milling duration and different catalysts.

| Composition | Branch | Source maximum (wt%) | t50 (s) | t90 (s) | t90 coherent raster stress range (s) |
|---|---|---:|---:|---:|---:|
| FeTiH | ABS | 2.93 | 110 | 634 | 598–676 |
| FeTiH | DES | 2.36 | 725 | 1403 | 1369–1437 |
| FeTiH/GO | ABS | 2.98 | 62 | 565 | 521–610 |
| FeTiH/GO | DES | 2.87 | 209 | 644 | 614–685 |
| FeTiH/rGO | ABS | 2.61 | 84 | 452 | 410–491 |
| FeTiH/rGO | DES | 2.39 | 626 | 1338 | 1295–1381 |

The GO composite has the shortest source-clock desorption t90 among these three conditions. Absorption does not give one universal ranking: GO has the greatest source-reported uptake at 100 s, while rGO reaches 90% of its lower reported maximum earlier. Its 90% target is a smaller hydrogen amount. This is why source capacity and normalized times are retained together. Do not pool this catalyst comparison with Huot's pure-powder milling comparison.

[Timing and capacity table](p26_metrics.csv) includes t50/t90 brackets, raster stress ranges, source maxima, Table 2 fixed-time capacities and trace/table differences. Source traces slightly exceed the corresponding tabulated maxima at eight retained points, by at most approximately 0.0345 wt percentage points. The raw conversions above one are retained; the measurements were not clipped or rescaled to force agreement.

## Model comparison and limits

JMAK gives the lowest unweighted original-capacity RMSE for each of the six selected curves. It also has two fitted parameters, whereas CV3 and CVD3 each have one. This ranking describes the approved sample set and objective. It is not a statistical model-selection test or evidence for a unique reaction mechanism.

| Curve | JMAK K (s^-1) | n | RMSE (wt percentage points) | Points outside combined raster envelopes |
|---|---:|---:|---:|---:|
| P26-F-ABS | 0.005228 | 0.832 | 0.0898 | 10/15 |
| P26-F-DES | 0.001157 | 1.522 | 0.0608 | 13/16 |
| P26-G-ABS | 0.008234 | 0.646 | 0.0926 | 10/18 |
| P26-G-DES | 0.00347 | 1.096 | 0.0436 | 7/17 |
| P26-R-ABS | 0.007148 | 0.970 | 0.1175 | 10/15 |
| P26-R-DES | 0.001301 | 1.402 | 0.0440 | 12/17 |

Every global candidate has residual mismatches outside some recorded raster envelopes. The residuals show structured early/middle/late deviations. Consequently, none is accepted as a validated mechanistic description of the full trace. The unknown experimental uncertainty prevents a statistical rejection test. A small residual or a stable numerical optimum cannot identify a dislocation-controlled process.

[All 18 fits](kinetic_fits.csv) retain CV3 and CVD3 results, parameter counts, fit intervals, solver status, local numerical conditioning, model mismatch counts and raster-stress parameter ranges. [Every fitted point and residual](fit_residuals.csv) links to an approved observation ID and normalization-capacity ID. See the [original-scale fit graphs](../../figures/stage03/p26_fits.png) and [residual graphs](../../figures/stage03/p26_residuals.png). PNG and editable SVG versions are supplied for each graph.

## Methods, uncertainty and verification

Fits minimize the sum of squared residuals on the original wt% scale. Release magnitudes are fitted and converted back to the original negative sign for residual tables and graphs. The declared functions are JMAK X=1-exp[-(Kt)^n], CV3 1-(1-X)^(1/3)=kCV*t, and CVD3 1-2X/3-(1-X)^(2/3)=kCVD*t. Positive rates and exponent are optimized in logarithmic coordinates. Capacity is fixed at the approved source maximum. CV3/CVD3 remain at X=1 after their finite mathematical completion time, so model predictions stay physically bounded. Data above X=1 remain in the residual objective.

Each model uses the same full retained interval for its curve, from the first to the last sample listed in the fit table. The source clock is retained; no induction-time correction or independent induction estimate is fitted. Predictions are shown only inside that observed interval. No JMAK exponent, kCV or kCVD is converted to an atomic diffusion coefficient.

The [raster sensitivity table](raster_sensitivity.csv) contains eight coherent perturbations per nominal fit: all combinations of early/nominal/late timing and lower/nominal/upper source ordinate, except the all-nominal case. The source maximum stays fixed. These are deterministic extraction stress cases. Their ranges are **not experimental confidence intervals, exhaustive error bounds or independent-point noise estimates**. They omit unknown measurement uncertainty, capacity uncertainty, clock/induction uncertainty and model discrepancy. Graph error bars show raster extraction bounds only. Correlated graphical samples are not experimental replicates; no replicate-based standard errors, p-values or confidence intervals are reported.

The [verification record](verification.json) checks exact approval/provenance, physical bounds, direct equation agreement, an independent CVD3 root solution, synthetic mathematical recovery of JMAK parameters, residual reconstruction and interpolation/unit conversions. All checks pass. Refining the solver tolerances changes predictions by at most 9.37e-08 wt percentage points. A second run from the installed project scripts reproduces all five numerical CSVs and six PNG/SVG files byte for byte. Plots were visually inspected for labels, signs, fit windows and clipping.

The [run manifest](run_manifest.json) records input IDs/hashes, approved baseline fingerprint, numerical settings, code hash, Python/package versions and output hashes. Only mathematical fixtures are used in numerical unit checks; they introduce no material dataset or operating condition.

Run from project-run in an environment containing the [pinned dependencies](requirements.txt):

```text
python -m pip install -r results/stage03/requirements.txt
python scripts/validate_inputs.py --require-calculation-approval
python scripts/stage03_kinetics.py
python -B scripts/verify_stage03.py
```

The fit implementation uses SciPy's documented [nonlinear least-squares](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html) and [scalar minimization](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize_scalar.html) routines. Solver tolerances and starting points are numerical controls, not added material inputs.

## Sources and handoff

- Huot et al. (1999), Figures 3 and 4, source S01, DOI [10.1016/S0925-8388(99)00474-0](https://doi.org/10.1016/S0925-8388(99)00474-0). Use the original source/state limits retained in C001.
- Paramonov et al. (2026b), Figure 12 and Table 2, source S13, DOI [10.1016/j.jmrt.2026.04.007](https://doi.org/10.1016/j.jmrt.2026.04.007). These are catalyst-composition comparisons, not a defect-only intervention.

Stage 4 is next: the approved dislocation-spacing descriptors and explicit limits on transport attribution. Predictive defect-controlled diffusivity remains deferred. No new source data or numerical material assumptions were introduced. The fitted coefficients remain results and require approval before adoption as physical-model inputs. This stage is complete; subsequent calculation stages await the next request.
