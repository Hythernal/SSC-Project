# Project plan — literature thermodynamics and kinetics master sheets

**Active workflow, 29 November 2026.** This replaces the previous defect-prediction plan. Historical calculations are retained; they do not supply inputs to this workflow.

## Objective and protected format

Compare literature modifications against a pure MgH₂ benchmark using [the existing calculation workbook](<../Experiment Calculations Vant Hoff-Hysteresis-Kinetics.xlsx>).

- Preserve both master sheets' styles, dimensions and merged cells. Fill selected result cells with links to the paper calculations; correct only authorized thermodynamic header/unit text.
- Preserve the P13 kinetics MT format, fits and source data; the newly authorized D6:G13 interpretation formulas and method notes are the exception. Its existing trailing space remains part of its sheet name.
- The only authorized thermodynamic MT changes are the absorption block below desorption and above hysteresis, consistent branch-specific signs/units, and affected links/chart positions.
- Leave new absorption input cells empty until a paper supplies the corresponding branch. Missing data use the existing `-` marker, not zero.
- Selecting a paper and curves authorizes extraction, fitting, Arrhenius analysis and compilation. Ask about uncertain conversions, endpoints or additional assumptions. Separate input/fitted-result approval gates from the old project no longer apply to this workflow.

## Repeatable calculation flow

```mermaid
flowchart TD
    A[Selected paper and curves] --> B[Documented per-paper raw-data Excel]
    B --> C[Copy thermodynamics and kinetics MT into paper sheets]
    C --> D[Convert units and normalize kinetic progress]
    D --> E[Branch-specific van't Hoff and JMAK fits]
    E --> F[Enthalpy, entropy, n and k]
    F --> G[Separate absorption/desorption Arrhenius fits]
    G --> H[Activation energy and prefactor]
    F --> I[Existing master sheets]
    H --> I
    I --> J[Check calculations, source traceability and format preservation]
    J --> K[Publish project-root workbook and verify Drive transfer]
```

1. **Extract.** Create a dedicated Excel under `MgH Data Scrap Approximation`. Retain original signed ordinates and units; document the paper/figure/page, material and state, conditions, axis calibration, extraction method and uncertainty limits. Prefer numerical values explicitly reported for the selected measurement over graph approximation.
2. **Prepare paper sheets.** Copy MT formatting into one thermodynamics sheet and one kinetics sheet per paper. Extend temperature blocks only in the paper copy; clear unused template data. Adapt each paper's kinetics columns to its actual specimen variations: P13 retains both 25 h and 50 h; P15 uses one case. Remove unused variation columns and empty internal spacers from paper copies, retain required calculation/chart-helper columns, and update formulas, merged headings and chart positions. Keep the kinetics MT unchanged.
3. **Calculate thermodynamics.** Use kelvin and the template reference pressure $P_0=1\,\mathrm{bar}=1000\,\mathrm{mbar}$. For fitted slope $s$ of $\ln(P/P_0)$ against $1000/T$ and intercept $b$:

   $$
   \Delta H_{\mathrm{des}}=-Rs,\quad \Delta S_{\mathrm{des}}=Rb,
   \qquad
   \Delta H_{\mathrm{abs}}=Rs,\quad \Delta S_{\mathrm{abs}}=-Rb.
   $$

   These expressions give enthalpy in kJ/mol H₂ and entropy in J/(mol H₂·K), using the existing SI gas constant. Fit branches separately. Calculate $H=\ln(P_{\mathrm{abs}}/P_{\mathrm{des}})$ only at matched temperature and source hydrogen content covered by both branches. Do not extrapolate missing branches.
4. **Calculate kinetics.** Preserve the source axis, convert time to minutes, and use each curve's own observed plateau:

   $$
   \alpha(t)=\frac{q(t)-q_0}{q_{\mathrm{ref}}-q_0},
   \qquad
   \ln[-\ln(1-\alpha)]=n\ln t+b,
   \qquad k=\exp(b/n).
   $$

   Define $q_{\mathrm{ref}}$ as the median of three latest clearly readable plateau readings and record their times. Use only $t>0$ and $0<\alpha<1$ for regression; retain all original readings. Do not change the fit window/model to improve agreement without confirmation. Show forward JMAK curves and fit quality.
5. **Calculate activation parameters.** Fit absorption and desorption separately using $\ln k=\ln A-E_a/(RT)$. Report $k,A$ in min⁻¹ and $E_a$ in kJ/mol. Derive $d,m,a$ using the user-approved highest-$d$ rule below; identify overlapping choices in Remarks.
6. **Compile.** Link finished paper results into the selected master rows. Paper sheets retain full precision; short rounding formulas keep master results readable without changing cell formatting. Embedded source inputs make the calculation workbook portable; changed raw data must be reimported before refreshing results.

## P15 benchmark trial

| Analysis | Selected source | Output |
| --- | --- | --- |
| Absorption kinetics | Figure 4b, 230/250/270 °C | Three $n,k$ pairs; absorption $E_a,A$ |
| Desorption kinetics | Figure 6b, 325/350/375 °C | Three $n,k$ pairs; desorption $E_a,A$ |
| Desorption thermodynamics | Reported plateau pressures on p. 6; Figure 8a on p. 8, 325/350/375/400 °C | $\Delta H_{\mathrm{des}}$, $\Delta S_{\mathrm{des}}$ |
| Absorption thermodynamics and hysteresis | No corresponding absorption PCT branch | Unavailable, explicitly marked |

The source kinetics are fractions of theoretical hydrogen capacity, not wt%. For this trial, graph readings every 50 s through 3550 s are retained, with signed desorption values. Plateau references use 3450, 3500 and 3550 s. Graphical bounds are approximately ±14 s and ±0.005 fraction; they are not experimental confidence intervals.

[P15 Data Scrap.xlsx](<../MgH Data Scrap Approximation/P15 Data Scrap.xlsx>) contains the observations, extraction details, axis calibrations and source figures. The main workbook contains `P15 Vant Hoff & Hysterisis` and `P15 Kinetics` and their linked master results.

P15 results are approximately $\Delta H_{\mathrm{des}}=90.25\,\mathrm{kJ/mol}$, $\Delta S_{\mathrm{des}}=157.30\,\mathrm{J/(mol\,K)}$, $E_{a,\mathrm{abs}}=98.71\,\mathrm{kJ/mol}$ and $E_{a,\mathrm{des}}=113.68\,\mathrm{kJ/mol}$. These are conditional on the chosen normalization and JMAK procedure. The 375 °C desorption log-linear fit is weaker ($R^2\approx0.8175$) and is flagged. Desorption activation energy comes from the selected isothermal curves, not the paper's DSC/Kissinger result.

## Verification and publication

- Independently verify conversions, all six normalizations/JMAK fits, both Arrhenius fits and the PCT regression.
- Verify Excel recalculation with temporary input changes, restore those inputs, and verify the linked master values return.
- Check source/master preservation, unavailable branches and the formula-derived $a,m,d$. Chart-helper `#N/A` values intentionally omit invalid logarithmic endpoints; result cells must remain free of formula errors.
- Review calculation tables and native charts. Preserve original P13 fitted results, source values, styles, merges and charts apart from the authorized interpretation cells D6:G13 and their numeric display.
- Publish the verified current calculation workbook in the project root, back up externally, and update the same Drive file ID. Leave the personal `BackUp` folder untouched. Upload the raw workbook and this active plan and verify transfers before completion.

**P15 run audit:** 26 numerical, traceability and preservation checks passed. Excel input-change/restore tests passed; no unexpected formula errors or external workbook dependencies remain. Existing master styles/merges/dimensions and all P13 kinetics MT formulas, values, styles and charts are preserved. Original source measurement uncertainties remain unavailable.

## P13 absorption completion and compact kinetics layout — 30 November 2026

P13's existing absorption block and master row now use 250/275/300/325/350 °C at 400/870/1770/3630/7710 mbar. The first two pressures are reported in the paper (p. 5); the remaining three are graphical readings of the upper absorption plateau near 3 wt.% H₂ in Figure 4a (p. 6), rounded to 10 mbar. Calibration, reading bounds, source discrepancies and the original Figure 4 are retained in the existing [P13 raw-data workbook](<../MgH Data Scrap Approximation/P13 Kinetics Data for JMAK.xlsx>), alongside its unchanged kinetic records.

The independent five-temperature fit gives $\Delta H_{\mathrm{abs}}\approx-79.55\,\mathrm{kJ/mol\ H_2}$ and $\Delta S_{\mathrm{abs}}\approx-144.05\,\mathrm{J/(mol\ H_2\,K)}$, with $R^2\approx0.99764$ and $P_0=1\,\mathrm{bar}$. It is not a reproduction of the paper's four-temperature published fit. Original pressure-measurement uncertainties are unavailable; graphical bounds are reading limits, not confidence intervals. Earlier P13 desorption and hysteresis results remain unchanged.

P15's single-case kinetics copy has 28 unused variation/spacer columns removed. All six source curves, normalizations, fit statistics, Arrhenius results and master values are retained; controls and live chart references follow the compact layout. P13's kinetics MT retains both populated variations, with the interpretation-formula exception described below. Future paper copies follow the same variation-based column rule.

## Interpretation formulas from the supplied table — 30 November 2026

The user supplied $n=d/m+a$, with $d\in\{1,2,3\}$, $m\in\{1,2\}$ and $a\ge0$, and selected **higher $d$ as the priority** where the table permits several choices. Filter all valid $(d,m)$ choices by $a=n-d/m\ge0$, then choose the largest $d$. This is a selection convention; the fitted exponent alone may admit several mechanisms.

| Full-precision fitted $n$ | Selected $d$ | Selected $m$ | $a$ |
| --- | --- | --- | --- |
| $n<0.5$ | No table match | No table match | Blank |
| $0.5\le n<1$ | 1 | 2 | $n-0.5$ |
| $1\le n<1.5$ | 2 | 2 | $n-1$ |
| $1.5\le n<3$ | 3 | 2 | $n-1.5$ |
| $n\ge3$ | 3 | Pick $m$: both 1 and 2 are valid | Blank until resolved |

For a kinetics summary row, column C is $n$, D is $d$, E is $m$, and F calculates $a=C-D/E$ with numeric/blank guards. Calculations use unrounded paper-sheet $n$; display rounding does not select a different interval. Paper sheets retain full-precision $a$ and display three decimals; masters link the results and round $a$ to three decimals for review.

Remarks count **all** table-consistent choices before the priority: 1 choice for $0.5\le n<1$, 3 for $1\le n<1.5$, 4 for $1.5\le n<2$, 5 for $2\le n<3$, and 6 for $n\ge3$. Multiple-choice rows say max d; a highest-$d$ tie in $m$ says pick m. The existing P15 375 °C desorption check-fit warning is retained. Remarks-header notes explain the valid alternatives and the definitions $a=0$ (heterogeneous), $0<a<1$ (inhibited), $a=1$ (homogeneous), and $a>1$ (accelerated nucleation).

This request authorizes interpretation formulas in P13 kinetics MT cells D6:G13; its fits, source data and layout remain intact. P15 D6:G11 and the linked master results follow the same rule. All 14 current fitted exponents are resolved by the highest-$d$ rule; seven have multiple valid options and are visibly flagged. Future templates retain this formula logic.

## SDC–JMAK comparison — 2 December 2026

Add P13 Kinetics SDC-JMAK and P15 Kinetics SDC-JMAK as parallel calculation sheets. Preserve every existing JMAK, thermodynamics, MT and master sheet. The new summaries include one fitted $b$ per selected curve, together with $n,k,d,m,a,E_a,A$ and a matched-point fit comparison.

Use the user-supplied reference, Huang and Zhou (2023), *Surface Diffusion-Controlled Johnson–Mehl–Avrami–Kolmogorov Model for Hydrogenation of Mg-based Alloys*, J. Phys. Chem. C 127, 13900–13910, DOI: https://doi.org/10.1021/acs.jpcc.3c02650; local Paper Reference/JMAK intepretation in MgH.pdf, Eq. 17 on PDF p. 4. The fitted equation and its forward transformation are:

$$
z=\ln[-\ln(1-\alpha)]=n\ln t+c-bt,\qquad c=n\ln k,
$$

$$
\alpha(t)=1-\exp\!\left[-(kt)^n\exp(-bt)\right].
$$

Time is in minutes, so $k,b$ are in min$^{-1}$. Fit $z$ against $\ln t$ and $-t$ using ordinary least squares with an intercept; derive $k=\exp(c/n)$. Signed, unconstrained $b$ is a reported fit result. The source paper itself reports some negative $b$ values (Table 2 footnote, PDF p. 6); these do not support interpreting the term as a retarding surface barrier. Desorption fits are explicitly empirical extensions of a model developed for hydrogenation.

Use exactly the existing P13/P15 normalization and fitting row windows. Both models retain the same valid points with $t>0$ and $0<\alpha<1$. Source rows are linked live from the original calculation sheets. Invalid original-window points remain visible; only valid points enter the coefficient and goodness-of-fit calculations. Both conversion and log plots mask excluded or missing points; they show the same valid fitting points used by the regressions.

Compare both log-space $R^2$ and forward-conversion $R^2$ on the same valid points. Compute $R^2=1-\mathrm{SSE}/\mathrm{SST}$ and conversion RMSE. Include adjusted log-space $R^2$:

$$
R^2_{\mathrm{adj}}=1-(1-R^2)\frac{N-1}{N-p},\quad p_{\mathrm{JMAK}}=2,\quad p_{\mathrm{SDC}}=3.
$$

Raw log-space $R^2$ alone favors the extra-parameter model and does not establish a surface-barrier mechanism. For $b>0$, calculate the turnover time $t^*=n/b$ and flag it when it lies inside the valid fitted-time interval. Do not adopt long-time extrapolations. Arrhenius outputs use the new fitted $k$ values, separately by branch/specimen, with the original SI gas constant. Existing master results continue to represent the original JMAK model.

The 14 same-window comparisons show higher log-space $R^2$ in all 14 SDC fits and higher conversion-space $R^2$ in 11. JMAK has higher conversion-space $R^2$ for P13 50 h absorption at 250 °C, P15 absorption at 270 °C and P15 desorption at 325 °C. Eight fitted $b$ values are negative. Three fits turn down within their valid fitting interval: P13 25 h absorption at 250 °C, P13 50 h absorption at 275 °C and P15 desorption at 375 °C. These flags remain visible beside the coefficients and comparison metrics.

Verify the coefficients, goodness-of-fit, valid-point counts and separate Arrhenius results against an independent regression. Check that the $b=0$ limit reproduces JMAK when $n,k$ match, test live source changes and restore the data, verify all chart references and preserve every original cell/style/result. Review the new summaries, comparison tables and reconstruction/log-space charts before publishing to the project root and updating the same Drive file ID.


## Conversion fit quality and P15 desorption cutoffs

Show conversion-space $\alpha R^2=1-\sum_i(\alpha_i-\widehat{\alpha}_i)^2/\sum_i(\alpha_i-\bar{\alpha})^2$ after the activation-energy columns in the kinetics summaries and link the classical JMAK values into the master sheet. Classical summaries score the measured conversion curve, including its measured plateau. The SDC comparison summaries score their established matched fit points. Treat the SDC comparison as the original-window analysis.

The P15 calculation sheet displays signed H wt% using $\mathrm{H~wt\%}=7.6f$, where $f$ is the signed fraction of theoretical capacity. The raw workbook retains the source units. This factor cancels in $\alpha=(q-q_0)/(q_{\rm ref}-q_0)$.

For the revised classical P15 desorption fits at 350 and 375 °C, stop the log fit at whichever comes first: the first $\alpha\ge1$ reading or the start of five consecutive identical conversion readings at the plateau. Include the first plateau reading when it is below 1. Exclude $\alpha\ge1$ and $t=0$ from the logarithm and retain all measurements for review. For 350 °C, the user selected an earlier cutoff at the first reading displayed as $\alpha=0.952$. This is $\alpha=0.9522878$ at 20.83 min, and the log fit retains 25 of the original 43 valid points. Full-curve conversion $R^2$ increases from 0.9890 to 0.9962. The 375 °C cutoff at 10.00 min and $\alpha\approx0.98768$ retains 12 of the original 41 fitted points. Record the cutoff and compare fit quality on matched observations alongside the original in-window scores.

For subsequent papers, check the linear fit and the reconstructed conversion curve after completing the calculations. Report any weak fit in chat with its specimen, branch, temperature, $R^2$, fit window and visible residual pattern. Leave further revisions that are outside the agreed endpoint rule for the user to decide.
