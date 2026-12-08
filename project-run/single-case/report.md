# One experimental case: Huot MgH2 absorption

Active scope: Huot et al. (1999), Figure 4, absorption at 573 K; unmilled versus the specimen identified in the methods as 20 h ball-milled. This is one study and one temperature/branch, with two specimen conditions. Reported pressure: 1.0 MPa (1,000,000 Pa); absolute/gauge convention is unconfirmed.

## What counts as a prediction?

No independently validated forward prediction of the milling or dislocation effect has been produced. The earlier file `results/stage03/fit_residuals.csv`, columns `prediction_signed_wt_percent` and `prediction_conversion`, contains model values fitted to the same P26 measurements being assessed. These are in-sample fitted predictions, not an independent test. They are outside the active single-case comparison.

The earlier dislocation spacings in `results/stage04/dislocation_descriptors.csv` are geometric descriptors derived from a different study. They are neither diffusivities nor hydrogen travel distances and are outside this case. The numerical values below are interpolations of Huot measurements, not a new mechanistic prediction.

## Measured comparison

![Digitized Huot curves](huot_absorption.png)

| Source time (s) | Unmilled (source wt%) | 20 h milled (source wt%) | Milled minus unmilled (percentage points) |
|---|---|---|---|
| 100 | 0.98 | 4.77 | +3.79 |
| 500 | 1.66 | 6.99 | +5.33 |
| 1500 | 2.70 | 7.23 | +4.54 |

Linear interpolation uses only retained source samples that bracket each already approved A05 time. Lines connect digitized samples; shading and horizontal bars show extraction bounds. These bounds and the CSV coherent raster stress ranges are not experimental confidence intervals. The 29 retained samples are correlated curve samples, not 29 independent experiments. Original measurement uncertainty is unavailable.

## Interpretation and limits

The milled specimen has higher source hydrogen content at the three matched times. This supports better finite-time sorption performance under this reported protocol. It does not identify a dislocation contribution: matched dislocation densities and an approved density-to-mobility/rate relation are absent for this pair. Milling can change several material features at once; this experiment does not separate their effects.

The exact wt% denominator is unconfirmed. Nonzero initial content and the source clock are preserved; values are not baseline-corrected uptake, equilibrium capacity, or intrinsic rate constants. Milling duration is processing metadata, not defect density. No t50/t90, normalized conversion, diffusion coefficient, equilibrium pressure or thermodynamic fit is inferred for this case.

## Evidence and reproduction

Huot et al., Journal of Alloys and Compounds 293-295 (1999), 495-500, DOI: https://doi.org/10.1016/S0925-8388(99)00474-0 . Curve: printed p. 498 / PDF p. 4, Figure 4. Milling duration: printed p. 496 / PDF p. 2, Section 2. Local source: `Paper Reference/MgH/1-s2.0-S0925838899004740-main.pdf` relative to the project root.

Authority: C001 v1, calculation C01 and assumption A05; processing metadata P-H99-MILL-T retains its B001 scope. The selected CSV files preserve all original input IDs, source fields and approval fields. The canonical approved baseline is unchanged. No new scientific inputs or downstream parameter adoption were required.

Run `python -B scripts/single_case_huot.py` from project-run using the recorded Stage 3 and report dependencies. See `case_manifest.json` for hashes and `verification.json` for checks. See [the simplified plan](plan.md). The prior multi-study report remains preserved at `../final/final_report.pdf` as historical work.
