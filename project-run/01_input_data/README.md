# Input documentation and data dictionary

Current status: **C001 v1 approved with documented limits and deferrals.** Canonical inputs are in [approved](approved/README.md). See the [recorded decision](C001/approval_decision.md). The older pending statements below describe the preserved compilation history. The approved reduced run is complete; see ../final/final_report.pdf and ../final/updated_plan.md.


All numerical scientific inputs are subject to explicit user approval through one consolidated review after the complete narrowed input package is compiled, including supplied-paper data, newly found literature values, assumed ranges and physical simulation conditions. The user approved both B001 v1 items, within their original documented limits. There are two approved parameter records, no approved observation points and zero numerical assumptions.

## Files and authority

| File | Purpose |
|---|---|
| input_register.csv | I01-I16 requirements copied from the accepted specification, with current extraction/approval progress |
| sources.csv | Supplied scientific references, brief and project documents; exact relative paths, file sizes and SHA-256 fingerprints |
| specimens.csv | Source-specific candidate specimen identifiers; no implied approval or equivalence across states |
| assumptions.csv | Proposed assumptions, reasons and departures from a fuller model; intentionally empty until a specific assumption is proposed |
| approval_log.csv | Batch/version/item decisions; pending entries contain no decision text or approved scope; approved decisions retain the user's exact wording and a timestamp |
| proposed/ | Documented review batches and supporting evidence; not admitted input tables |
| approved/parameters.csv | Approved physical/operating/processing inputs only; currently the two B001 records |
| approved/observations.csv | Approved point-level measured or digitized data only; headers only until approval |
| gaps_and_source_issues.md | Unresolved requirements and reporting issues, with evidence/search status |

CSV encoding: UTF-8 with BOM; delimiter: comma; quoting follows the CSV standard. Blank fields mean unavailable or inapplicable, with an explanation in notes/limitations. They never mean zero. Dates use ISO 8601; local timestamps include the Europe/Warsaw UTC offset.

## Identity and evidence

`input_id` identifies a requirement I01-I16; `item_id` identifies an individual proposed/approved input. A requirement is not a numerical record. `dataset_id` groups points from one compatible source experiment. `specimen_id` is study-specific; do not combine studies or processing/cycling states merely because they are all described as MgH2.

`source_id` links to sources.csv. A source inventory entry proves the file is present, not that its full contents have been re-read or all of its values are usable. `inspection_status` distinguishes new verification from locations inherited from existing project notes. Bibliographic metadata, file fingerprints and documentation IDs are provenance records, not admitted material parameters.

Allowed evidence statuses in scientific parameter/observation rows are exactly: **measured**, **digitized**, **literature parameter**, **fitted**, **assumed sensitivity input**, **not available**. Evidence status and user approval are independent. Reported conditions transcribed from a publication use `literature parameter`; data points later extracted from graphs use `digitized`.

`approval_status` is **pending**, **approved**, **rejected** or **superseded**. A model result is not automatically approved as a new downstream input. Track its parent approved inputs and seek a new batch decision when adopting a fitted value.

## Parameter fields

Retain the specification's `parameter`, `symbol`, `value_or_range`, `unit`, `phase`, `specimen_id`, `T_p_range`, `source_location`, `status` and `uncertainty`. `value_or_range` and `unit` contain SI values; `raw_value_or_range`, `raw_unit` and `conversion_rule` preserve the source and conversion. Additional identity, extraction, applicability and batch/version fields complete the record.

Report numerical uncertainty with its meaning: standard deviation, standard error, confidence interval or digitization estimate. Distinguish a source uncertainty from extraction uncertainty. If unavailable, say so. Never invent weights or interpret printed precision as uncertainty.

## Observation fields

Keep one row per measured point with the specification's source/location, branch, temperature, absolute pressure/fugacity, time/hold, hydrogen content, capacity basis, uncertainty and notes. Preserve raw values, units and calibration provenance. Fill `pH2_Pa` only when the absolute-pressure interpretation is established; record unconfirmed pressure conventions in the review evidence instead. Proposed curve samples now exist in B004-B006/B008; the approved observation table remains empty.

Digitization records must identify the original PDF page, figure and series, image/page resolution, axis type and calibration anchors, extraction method/software, traced points and uncertainty estimate. Logarithmic axes require logarithmic calibration. Raw points remain separate from normalized, fitted or model-predicted values.

## Approval procedure - supersedes individual-batch requests

1. Compile all inputs required by the narrowed calculation list using the supplied files and targeted primary-source research. Keep new numerical records pending. Do not request separate approval for each value or source batch during compilation.
2. Build C001 as one versioned review package: selected mechanism, exact calculation list, complete input manifest and values, source/units/state/uncertainty documentation, all proposed assumptions, coverage and feasibility verdicts.
3. Report unresolved required inputs and searches. Propose further research, an explicit assumption, deferral or a smaller supported claim; do not claim complete coverage while an essential input is absent.
4. Request approval of the complete package before material fitting/simulation. Record the exact decision/version/scope and admit only included, approved records. Existing B001 approval is preserved; it does not approve C001 or any other source batch.
5. Amend the package for new external inputs, changed values/applicability or new assumptions after approval. Fitted values are results first; adopting them as inputs to a later physical model still requires approval at that stage.

The earlier B002-only question is superseded. B002-B009 remain pending source groups for consolidation; no numerical decisions were inferred from the request to revise scope. The machine-readable consolidated status is in consolidated_review.json. Documentation checks can pass while calculation authorization remains false.

## Model notes

For every simplified result, record its equation group, approved parent inputs, assumptions, difference from the full model and interpretation limit. Keep single-phase profiles, geometric front estimates and quantitative two-phase predictions distinct. No specific new numerical model assumption has been made in Step 1.

## Step 2 additions

[Review index](step02_review.md) documents eight pending batches, source-separated specimens, calibration and limitations. Observation fields now distinguish reacted fraction, signed content change and PCT pressure. `reported_pressure_Pa` is a source reading; `pH2_Pa` remains blank until the absolute-pressure convention is established. `pixel_x/pixel_y`, raw axes and digitization envelopes preserve extraction provenance. `sample_kind` identifies graphical samples, not original laboratory records. Empty approved-observation schema was extended; existing approved parameter values and scope are unchanged.

## Current input review

12 November 2026: [C001 v1](C001/README.md) contains the proposed reduced calculation list, complete selected input manifest, assumptions and targeted gap searches. All new values remain pending. The earlier entries below/above are preserved as historical source notes. B001 remains the only approved batch. No material fitting or simulation has run.

## C001 v1 decision recorded

The user approved C001 v1 with its documented limits and deferrals. See [approval decision](C001/approval_decision.md). The approved baseline contains 231 source records and five assumptions/definitions. Original review files retain their submission labels. Stage 2 is complete; The approved reduced run is complete; see ../final/final_report.pdf and ../final/updated_plan.md. No material calculation has run.

## Stage 3 results

The approved input baseline is unchanged. [Stage 3 results](../results/stage03/README.md) contain descriptive kinetic fits and measured comparisons. Fitted parameters remain results, not approved physical-model inputs. Stage 4 awaits the next request.

## Final input audit

C001 source records and assumptions are unchanged. The remaining calculations and report use the approved subset and retained context only. Additional material data, assumptions, applicability or fitted physical-model inputs still require approval. Latest execution cadence is recorded in ../run_policy.md.
