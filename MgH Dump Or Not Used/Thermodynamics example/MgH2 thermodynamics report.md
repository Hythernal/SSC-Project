# MgH2 thermodynamics from experimental PCT data

A simple van't Hoff calculation | 23 November 2026

Reading four desorption plateaus gives an enthalpy of 75.8 kJ/mol H2, close to the paper's 75.66 kJ/mol H2. The calculation below shows how the original PCT information becomes a van't Hoff plot.

## Original PCT information

Source [1]: Ni-containing MgH2 after 25 h of reactive ball milling with Ni balls. Figure 4(a), PDF page 6, shows five temperature loops. This example uses the four-temperature interval, 275-350 degrees C, displayed in the authors' desorption fit in Figure 4(d).

![Original PCT panel from El-Eskandarany et al.](assets/original-pct.png)

*Figure 1. Original PCT panel, cropped from Figure 4(a) of El-Eskandarany et al. [1]. Reproduced under CC BY 4.0; no curves have been added.*

## Plateau pressures used in the calculation

| T (C) | T (K) | P (mbar) | P (bar) | 1000/T | ln(P/1 bar) |
|---|---|---|---|---|---|
| 275 | 548.15 | 787 | 0.787 | 1.82432 | -0.2397 |
| 300 | 573.15 | 1649 | 1.649 | 1.74474 | 0.5002 |
| 325 | 598.15 | 3225 | 3.225 | 1.67182 | 1.1709 |
| 350 | 623.15 | 5804 | 5.804 | 1.60475 | 1.7586 |

Table 1. Approximate graph-derived pressures; 1000/T is in K^-1. Unrounded inputs are retained in the [data CSV](pct_vant_hoff_data.csv).

Read the lower (desorption) branch near 2.0 wt.% at each temperature. The logarithmic pressure axis was calibrated at 100, 1000 and 10000 mbar. The entries are graphical readings, not laboratory raw data. The 250 degrees C curve remains visible in Figure 1 but is outside this four-point fit.

## Calculation and resulting van't Hoff plot

For MgH2 -> Mg + H2, use the desorption sign convention, P0 = 1 bar and the pressure approximation f approximately P. No gas equation-of-state correction is applied. Use kelvin and natural logarithms.

$$
\ln\left(\frac{P_{des}}{P_0}\right)=-\frac{\Delta H_{des}}{RT}+\frac{\Delta S_{des}}{R}
$$

$$
y=-9.11525x+16.39740,\qquad x=\frac{1000}{T},\quad y=\ln(P_{des}/1\,\mathrm{bar})
$$

![Calculated van Hoff plot](assets/calculated-vant-hoff.png)

*Figure 2. New least-squares fit from the PCT readings in Table 1. Bars show an illustrative +/-3-pixel readout range; they are not experimental confidence intervals.*

$$
\Delta H_{des}=-1000Rm=75.8\ \mathrm{kJ\,mol^{-1}},\qquad\Delta S_{des}=Rb=136.3\ \mathrm{J\,mol^{-1}\,K^{-1}}
$$

The factor 1000 is required because x = 1000/T. The fit has R squared = 0.99983; its enthalpy is about 0.17% above the authors' 75.66 kJ/mol H2. Agreement is within graphical precision. Independent +/-3-pixel perturbations give 72.0-79.6 kJ/mol H2; this is a reading-sensitivity envelope, not a confidence interval or total uncertainty.

Unit check. The paper's Figure 4(d) uses ln pressure in MPa. Converting to P/P0 with P0 = 1 bar adds ln(10) to its intercept and leaves the enthalpy slope unchanged. Use R = 8.31446 J/(mol K); the paper's printed 0.0083145 corresponds to kJ, not J.

Scope. This is one processed, Ni-containing specimen. It demonstrates the PCT-to-van't Hoff calculation; it does not identify a defect-concentration effect. A processing comparison needs another compatible PCT temperature series and characterization of the tested material states. Separate absorption and desorption fits where hysteresis persists.

## Reference

[1] El-Eskandarany MS, Shaban E, Ali N, Aldakheel F, Alkandary A. In-situ catalyzation approach for enhancing the hydrogenation/dehydrogenation kinetics of MgH2 powders with Ni particles. Scientific Reports 6, 37335 (2016). https://doi.org/10.1038/srep37335. Figure 4 and Methods; CC BY 4.0.

Supplement: [marked reading locations](assets/pct-reading-locations.png), [unrounded fit results](fit_results.json), [calculation and provenance notes](README.md).
