# Known gaps and source issues

These entries originate in the accepted project specification/workflow and the selected Huot pages checked during Step 1. They are a research queue, not a claim that the data do not exist. No external search has been carried out in Step 1. Ask the user about an unresolved required input after checking supplied files and targeted primary literature, before introducing a substitute.

| Inputs | Missing or unresolved item | Impact and next action |
|---|---|---|
| I01 | Full cited atomic coordinates/CIF and phase state at each experimental stage | Needed for O1/O2; locate structures and distinguish initial XRD from cycled sorption states |
| I02-I04, I06, I16 | Reusable point-level curves, complete specimen history, capacity basis and extraction uncertainty | Main Step 2 task; B001 supplies two approved conditions only |
| I03 | Matched equilibrated multi-temperature PCT data for each processing state; hold/convergence records | A single-temperature curve cannot identify a new enthalpy and entropy; do not treat unmilled Huot desorption as fully equilibrated |
| I05 | Compatible measured D(T), coefficient definition and geometry | No diffusion coefficients admitted; evaluate Hamm's specific regime before searching further |
| I06 | Actual transport distance/particle geometry separately from crystallite or grain size | Prevents unjustified D extraction from uptake |
| I07 | Phase/sublattice/charge-specific defect populations and compatible formation/compensation data | Conditional defect model until evidence is obtained and approved |
| I08 | Independent dislocation/boundary measurements and connectivity | Do not infer independent densities from milling duration or an uncalibrated line width |
| I09 | Material-specific trap density, binding and exchange parameters | No borrowed Pd/Nb parameters or unapproved defaults |
| I10 | Signed strain, elastic properties and mechanical constraints | Diffraction RMS microstrain is not a signed uniform elastic strain |
| I11 | Independently supported defect response coefficients and normalization scales | Any sensitivity values/ranges require a proposed approval batch |
| I12 | Free energies/compositions, surface/interface parameters and nucleation information | Quantitative moving-front model remains conditional; reduced-model differences must be documented |
| I13 | Pressure-reference convention, branch/hold history and independently justified thresholds | Distinguish transient lag, imposed thresholds and measured residual hysteresis |
| I14-I15 | Matched energy/capacity data and cross-material benchmark conditions | Use common capacity/energy bases; retain NaAlH4 reaction steps separately |

## Source issues to preserve during extraction

- **Huot Figure 3:** caption and nearby prose disagree on the desorption pressure. Preserve both source statements as a discrepancy; do not silently select a pressure for driving-force calculations. This is outside B001.
- **Huot Figure 5:** temperature is proposed in B001, but Section 3.2 states the unmilled desorption does not reach equilibrium. No hold/convergence history is admitted.
- **Huot processing/phase mapping:** Section 2 describes the milled sorption specimen; the PCT caption itself only distinguishes milled and unmilled. Phase fractions from initial XRD cannot automatically describe the cycled material.
- **Sabitu:** reproduce the original rate-constant convention; its JMAK coefficient differs in units from the workflow's K convention. Geometric notation in its model equations also needs care.
- **Hamm:** do not carry the conclusion's reported diffusivity-ratio inequality forward without reconciling its definition and abstract. Film/temperature/geometry applicability must be established before parameter transfer.
- **Extraction:** the local Huot text extraction emitted missing font-support warnings and loses some symbols/units. B001's two passages were checked visually; future numerical extraction must likewise use the original page to resolve ambiguous symbols.

## User decision queue

- B001 v1: both items approved. Temperature covers both Figure 5 specimen labels; milling duration covers only the milled sorption specimen. No approval request remains pending.
- No missing-data replacement or numerical sensitivity assumption has yet been proposed.

## Step 2 source compilation update

- B002-B009 are pending; [review index](step02_review.md) contains exact records, applicability and digitization details. Existing B001 approvals are unchanged.
- Unmilled and milled Huot curves are compiled separately; no absolute capacity denominator or per-point hold/convergence history was found in the supplied Huot paper. No absolute/gauge convention has been assumed. Search of supporting/primary sources belongs to Step 3 before asking about a replacement.
- Sabitu's pure control is source-specific; its exact milling/cycling history must not be inferred from the label pure. Its normalized curves provide no absolute capacity time series.
- Hamm Figure 1 lists 4 nm where methods prose lists 5 nm. Its loading description says constant flux but gives concentration-like units; Equation 1 is an erfc constant-source comparison. No grain-size or flux convention is silently selected. These join the already recorded ratio-inequality issue.
- Hamm Figure 8 is a mixed literature compilation with different methods, phases and extrapolations. It supplies candidates for original-source research, not one compatible D(T) dataset.
- Suggested primary-source follow-up: Corey et al. J Phys Chem 2008, 112, 19784-19790 (NMR/jump-frequency definitions); Hao and Sholl, Appl Phys Lett 2008, 93, 251901 (charged-defect calculations); Cermak and Kral, Acta Mater 2008, 56, 2677-2686 (transformation/transport conditions). These bibliography entries were located in Hamm; full texts have not been obtained or numerically adopted in this step.

## C001 research update

12 November 2026: [C001 v1](C001/README.md) contains the proposed reduced calculation list, complete selected input manifest, assumptions and targeted gap searches. All new values remain pending. The earlier entries below/above are preserved as historical source notes. B001 remains the only approved batch. No material fitting or simulation has run.
