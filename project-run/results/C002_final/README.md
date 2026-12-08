# C002/F001 final predictive calculation

Completed C201-C206 within the approved reduced scope. Huot is the main comparison, with other approved sources supplying properties and context. The source observations are digitized published points, not original laboratory raw records.

- [Final report](final_report.pdf) and [editable report](final_report.md)
- [Plan and follow-up](final_plan.md), [output status](output_status.csv), [six hypotheses](hypotheses.csv)
- [Summary](summary.json), [numerical verification](verification.json), [final audit](audit.json), [visual review](render_review.json)
- [Scientific run manifest](run_manifest.json), [figure manifest](figure_manifest.json), [report manifest](report_manifest.json)
- [Reference fit/PCT stage](../C002_reference/README.md)

## Canonical numerical outputs

| File | Contents |
| --- | --- |
| [kinetic_states.csv](kinetic_states.csv) | 3240 whole approved joint fit/reference-density/density/F states; rate and comparison metrics |
| [predictions_at_observations.csv](predictions_at_observations.csv) | 19440 predictions at six withheld target times, linked to exact states and target input IDs; source/mapped time flags |
| [characteristic_times.csv](characteristic_times.csv) | Conditional t_alpha50/t_alpha90 relative to each assumed endpoint, with extrapolation flags; not observed times |
| [validation_envelopes.csv](validation_envelopes.csv) | 36 family/reference-density/target joint envelopes including target-clock raster stress |
| [curve_envelopes.csv](curve_envelopes.csv) | Analytic trajectory envelopes for plotting; scenario sensitivities, not confidence intervals |
| [required_rate_diagnostic.csv](required_rate_diagnostic.csv) | 216 pointwise inverse diagnostics; results only, not adopted or used to retune predictions |

Thermodynamic scenarios and original reference inputs remain in C002_reference. New kinetic graphs are figures/C002_final/07-09, PNG and SVG; reference/thermodynamic graphs are figures/C002_reference/01-06. Every density is hypothetical; none is called a measured Huot density. Uncertainty missing from a source remains missing. Both pressure conventions and the 10000/15000 Pa source discrepancy are retained.

## Reproduction

Use Python 3.12.14 and [recorded dependencies](requirements.txt). Paths below start at project-run. Exact C002/F001 approval gates must pass before material calculation.

1. `python -B scripts/verify_C002.py --require-approval`
2. `python -B scripts/verify_F001.py --require-approval`
3. Preserve or reproduce C002_reference as described in its README. Its historic interim report correctly records the then-pending F001 handoff; current authority is the separate F001 decision.
4. `python -B scripts/analyze_C002_final.py`
5. `python -B scripts/verify_C002_final.py`
6. `python -B scripts/plot_C002_final.py`
7. `python -B scripts/build_C002_final_report.py`
8. Render every resulting PDF page using Poppler and inspect it; renew render_review.json for its exact hash.
9. `python -B scripts/audit_C002_final.py`

The equations have closed-form evaluation; plot time-node count is a display choice, not new experimental information. Checks validate algebra/provenance and lumped physical bounds. No unimplemented spatial conservation, analytical diffusion solution or coupled hysteresis solver is claimed verified. The inverse diagnostic is deliberately not fed back into the response law. The old final/package_manifest.json audits the preserved C001 package and inventories all files; the current scientific completion audit is audit.json here.
