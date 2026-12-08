# Mg-vacancy van’t Hoff plots from DFT energy data

These are calculated hypothesis curves, not experimental PCT-derived van’t Hoff fits.

## Source and inputs

S. Bahou et al., *Improving desorption temperature and kinetic properties in MgH2 by vacancy defects: DFT study*, International Journal of Hydrogen Energy 45 (2020), 10806–10813. DOI: https://doi.org/10.1016/j.ijhydene.2020.02.024

Numerical inputs are the nine formation energies in Table 1 (PDF p. 4), for Mg-vacancy fractions x = 0, 0.01, …, 0.08. The paper approximates the desorption entropy by 130.7 J mol−1 H2 K−1 (PDF pp. 4–5). Readable article copy: https://www.academia.edu/95837488/Improving_desorption_temperature_and_kinetic_properties_in_MgH2_by_vacancy_defects_DFT_study

## Calculation added here

Use ΔHdes(x) ≈ −Eformation(x), with the original energies in kJ mol−1 H2 converted to J mol−1 H2. This reverses the source formation reaction. For x > 0, the source compares a defective Mg1−xH2 cell with a defective Mg1−x metal reference; the reconstruction inherits that constraint.

For ideal H2 and fixed solid states:

    ln(Pideal/P°) = −ΔHdes(x)/(R T) + ΔSdes/R

R = 8.31446261815324 J mol−1 K−1; P° = 1 bar; ΔSdes = 130.7 J mol−1 H2 K−1 for all x. The temperature grid is an analyst-selected 300–700 K at 5 K steps. The plotted horizontal coordinate is 1000/T, so its line slope is −ΔHdes/(1000R). Each line has the same intercept ΔSdes/R because the entropy is held constant. These are constructed lines, not regressions or independently measured pressure points.

The model 1 bar temperature is T = ΔHdes/ΔSdes. It reproduces the paper’s tabulated Kelvin temperatures to their displayed rounding. Celsius values in the workbook use T[K] − 273.15.

## Interpretation and limits

- In this reconstruction, increasing x makes the source formation energy less negative, reduces the approximate desorption enthalpy and raises the predicted pressure at the same T.
- Constant entropy, temperature-independent reaction enthalpy and fixed vacancy fractions are approximations. No additional zero-point, vibrational, heat-capacity, configurational-entropy or vacancy-relaxation corrections were added.
- At high x the formal ideal-gas pressures become extremely large. Such numbers are model extrapolations, not credible engineering pressure predictions. Quantitative treatment requires fugacity and verification of the competing phases and defect stability.
- x = 0 is the source’s ideal, vacancy-free DFT reference. It is not an experimental unmilled MgH2 sample. No milling process is assigned a vacancy fraction here.
- The curves do not calculate hydrogen diffusivity, migration barriers, absorption/desorption kinetics or pressure hysteresis. Those need separate data or models.

## Files

- `vacancy_comparison.png` and `.pdf`: all nine concentrations overlaid.
- `individual_vacancy_plots.png` and `.pdf`: nine panels with identical axes.
- `MgH2 Vacancy Vant Hoff Calculations.xlsx`: source energies, assumptions, formulas, an editable XY chart and calculated pressure table. The PNG/PDF files are fixed exports; changing Excel inputs updates its native chart and table only.
- `calculated_pressure_curves.csv`: 729 calculated records in a plain table.

The cited paper supplies energies and the entropy approximation. The pressure curves and their comparison are reconstructions produced for this project.
