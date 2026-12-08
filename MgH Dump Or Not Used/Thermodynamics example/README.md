# Calculation and provenance notes

This folder contains one short report in Word and Markdown, a source PCT crop, a new calculated van Hoff graph, extracted data and reproduction details.

Source: El-Eskandarany et al., Scientific Reports 6, 37335 (2016), https://doi.org/10.1038/srep37335. The publisher full Figure 4 image is https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fsrep37335/MediaObjects/41598_2016_Article_BFsrep37335_Fig4_HTML.jpg. Original is 1575 x 1284 pixels. Figure and article are CC BY 4.0, https://creativecommons.org/licenses/by/4.0/.

Read the lower PCT branch near source x=379.5 pixels, corresponding to about 2.0 wt%, in Figure 4a. The y centers at 275, 300, 325 and 350 C are 269, 215.5, 167 and 124.5 pixels. Axis calibration uses the 100, 1000 and 10000 mbar major ticks at y=418, 252 and 85 pixels. Fit log10(mbar) against pixel y. Fit only this four-temperature range to match the interval displayed in the authors' Fig. 4d. No pressure point is calculated by reversing the published van Hoff fit.

The marker-location image is an annotated audit supplement; the original PCT image in the report is an unannotated crop. A +/-3 pixel range is an explicitly selected graphical readout sensitivity, not an experimental standard deviation. The 16 independent corner perturbations assess its effect on enthalpy and entropy; systematic pressure calibration, temperature uncertainty, EOS corrections and experimental equilibration errors are not covered. Four graphical points and a large R squared do not establish complete experimental uncertainty or equilibrium.

For x=1000/T and y=ln(P/1 bar), slope m gives Hdes=-1000*R*m in J/mol H2; intercept b gives Sdes=R*b in J/(mol H2 K). Keep the source's separate absorption and desorption branches distinct. The source Fig. 4d uses MPa: changing its numerical pressure to bar adds ln(10) to the intercept. Its printed R=0.0083145 J/(mol K) is a unit typo; that numerical value is in kJ/(mol K).

The fit and reading sensitivity are new calculations. The pressure inputs are digitized graphical observations, not original instrument data. This example is not a measured defect-density comparison and does not replace, recalibrate or add numerical inputs to the existing C002/F001 project models.

Run `python calculate.py --output-dir .` with numpy, Pillow and matplotlib to regenerate the CSV, fit JSON and plots in this folder. The source Figure 4 JPEG is stored next to this script; its SHA256 is recorded in fit_results.json. Without --output-dir, a new deliverables subfolder is used. The paper PDF is saved in the project's Paper Reference/MgH folder. Reproduction uses no network calls and no hard-coded source-fit pressures.
