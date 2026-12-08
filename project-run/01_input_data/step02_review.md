# Step 2 review: supplied measurements

Prepared 2026-11-11T16:15:49+01:00. Review small batches separately. **Historical source compilation: individual approval requests are superseded. These records are pending candidates for the complete C001 review; no decision is requested on B002 alone.**

| Batch | Content | Proposed records | Status |
|---|---|---|---|
| B002 v1 | Huot starting specimen, processing and surface area | 7 | Pending |
| B003 v1 | Huot Table 1: initial milled XRD state | 8 | Pending |
| B004 v1 | Huot Figure 5 PCT: four selected branches | 44 | Pending |
| B005 v1 | Huot Figure 3 desorption: five series | 38 | Pending |
| B006 v1 | Huot Figure 4 absorption: six series | 81 | Pending |
| B007 v1 | Sabitu Table 1 and experiment conditions | 16 | Pending |
| B008 v1 | Sabitu Figure 2 desorption: four series | 60 | Pending |
| B009 v1 | Hamm imposed simulation settings: documentary benchmark only | 5 | Pending |

[Inspect the retained B002 source group](proposed/B002_v1.md). All groups will be filtered for relevance and consolidated with the remaining required inputs under C001.

## Interpretation and approval boundary

All eight new batches are **pending**. The two B001 approved parameters are unchanged; no curve points, fits or new model settings have entered the approved input tables. Source extraction, graphical calibration and unit conversions are preparation for review, not material-model calculations. One batch may be approved independently; approval never expands its applicability.

The CSV files list every proposed item and its exact value, raw units, SI conversion, source location, specimen, intended use, uncertainty convention and limits. A source condition repeated in a figure batch is part of that batch's scope, not a silent extension of an earlier approval.

## Source and specimen separation

- **S01 Huot (1999):** `Paper Reference/MgH/1-s2.0-S0925838899004740-main.pdf`, DOI https://doi.org/10.1016/S0925-8388(99)00474-0. Filled/hollow markers distinguish source specimens. Initial milled XRD is a separate specimen state from cycled sorption. The commercial unmilled powder is the measured reference; it is not treated as an ideal defect-free material.
- **S02 Sabitu et al. (2011):** `Paper Reference/MgH/1-s2.0-S0925838810029373-main.pdf`, DOI https://doi.org/10.1016/j.jallcom.2010.11.174. Keep the pure control and three additive mixtures separate from Huot. The pure control's exact history is not assigned from the word pure.
- **S03 Hamm and Pundt (2017):** `Paper Reference/MgH/hamm2017_copy.pdf`, DOI https://doi.org/10.1016/j.ijhydene.2017.05.050. Imposed FEM settings and literature reinterpretations are not measured powder diffusivities. Figure 8 is a literature compilation, not a new compatible D(T) dataset for this project.

## Digitization method and uncertainty

The source PDF bitmaps were extracted at native resolution, preserving the original images. Pixel origin is top left. The [extraction record](extraction/digitization_records.json) contains exact image dimensions, hashes, axis anchors, calibration coefficients and source mapping. [Dataset register](extraction/dataset_register.csv) identifies all 19 curves.

Huot time and concentration axes are linear; the PCT pressure axis is logarithmic. Its displayed pressure number is in units of **0.1 MPa**, so multiply by **100000** for reported Pa. Because absolute/gauge reference is unconfirmed, `pH2_Pa` stays blank. Sabitu time is in minutes and converts to seconds; its ordinate is already reacted fraction.

The 223 samples represent selected visible markers or drawn-curve locations, not original raw observations. Huot uses manual raster-profile/marker reading; Sabitu uses colour-assisted tracing with explicit legend exclusion. Crowded or occluded regions are omitted. All samples remain labelled as graphical samples in `sample_kind`; `extraction_method` identifies manual marker-centre reading or raster-profile tracing for each point. Do not treat interpolated graphical samples as independent experimental repeats.

Conservative coordinate half-widths are 40 native pixels for Huot and 4 for Sabitu. Each point stores the resulting x bound and lower/upper y envelope, including asymmetric pressure bounds. These are proposed digitization envelopes only, not measured standard uncertainties, confidence intervals, or justified fit weights. True measurement uncertainty remains unavailable. Source-image distortion and manual placement are covered conservatively, but unseen original experimental errors are not.

Code-native SVG overlays superimpose sample locations on unchanged embedded source images. Inspect the overlays before approving a curve batch. No original endpoints, induction periods or capacities have been invented; no kinetic or Arrhenius fit has been made.

## B002 v1 - Huot starting specimen, processing and surface area

[Exact proposed records](proposed/B002_v1.csv). Items: 7.

Starting composition and particle size are supplier nominal values. BET states and the methods-level cycle count have narrower applicability than a complete cycled baseline. [Full review](proposed/B002_v1.md).
## B003 v1 - Huot Table 1: initial milled XRD state

[Exact proposed records](proposed/B003_v1.csv). Items: 8.

Table 1 has eight reported values. Parentheses represent **three standard deviations**. Strain is a diffraction magnitude, not signed elastic strain; crystallite size is not particle radius. MgO strain is absent and remains missing. [Table and footnote](proposed/evidence/huot-table1.png).
## B004 v1 - Huot Figure 5 PCT: four selected branches

[Exact proposed records](proposed/B004_v1.csv). Items: 44.

[Original figure](proposed/evidence/huot-p5-image1.png) | [Sample overlay](proposed/evidence/H99-F5-overlay.svg)

| Dataset | Specimen | Branch | T / K | Samples |
|---|---|---|---|---|
| H99-U-PCT-ABS | H99-U | absorption | 623 | 12 |
| H99-U-PCT-DES | H99-U | desorption | 623 | 13 |
| H99-M20-PCT-ABS | H99-M20 | absorption | 623 | 7 |
| H99-M20-PCT-DES | H99-M20 | desorption | 623 | 12 |

Only selected PCT markers are resolved; crowded high-capacity endpoints are excluded. The upper/lower branch assignment follows continuity and Section 3.2, not explicit arrows. Unmilled desorption is not equilibrated. No hold history, equilibrium plateau fit or van't Hoff parameter is supplied.
## B005 v1 - Huot Figure 3 desorption: five series

[Exact proposed records](proposed/B005_v1.csv). Items: 38.

[Original figure](proposed/evidence/huot-p4-image1.png) | [Sample overlay](proposed/evidence/H99-F3-overlay.svg)

| Dataset | Specimen | Branch | T / K | Samples |
|---|---|---|---|---|
| H99-U-DES-648 | H99-U | desorption | 648 | 5 |
| H99-U-DES-623 | H99-U | desorption | 623 | 8 |
| H99-U-DES-573 | H99-U | desorption | 573 | 9 |
| H99-M20-DES-623 | H99-M20 | desorption | 623 | 6 |
| H99-M20-DES-573 | H99-M20 | desorption | 573 | 10 |

Signed hydrogen-content changes are preserved. Caption pressure 0.015 MPa conflicts with prose 0.01 MPa; neither is silently selected. Overlaps and late merged plateaus are omitted. Incomplete unmilled 623 K release cannot establish t90 without an approved endpoint basis.
## B006 v1 - Huot Figure 4 absorption: six series

[Exact proposed records](proposed/B006_v1.csv). Items: 81.

[Original figure](proposed/evidence/huot-p4-image0.png) | [Sample overlay](proposed/evidence/H99-F4-overlay.svg)

| Dataset | Specimen | Branch | T / K | Samples |
|---|---|---|---|---|
| H99-U-ABS-673 | H99-U | absorption | 673 | 13 |
| H99-U-ABS-573 | H99-U | absorption | 573 | 13 |
| H99-U-ABS-423 | H99-U | absorption | 423 | 13 |
| H99-M20-ABS-573 | H99-M20 | absorption | 573 | 16 |
| H99-M20-ABS-473 | H99-M20 | absorption | 473 | 13 |
| H99-M20-ABS-373 | H99-M20 | absorption | 373 | 13 |

Filled symbols identify unmilled curves; hollow symbols and plus identify milled curves. The caption reports 1.0 MPa without an explicit absolute/gauge statement. The nonzero initial content is preserved; no normalized conversion or final capacity is inferred. The plus-symbol 373 K curve is assigned to the milled specimen from Figure 4 context and the low-temperature uptake discussion; its symbol itself has no filled/hollow distinction. This mapping is part of the pending review scope.
## B007 v1 - Sabitu Table 1 and experiment conditions

[Exact proposed records](proposed/B007_v1.csv). Items: 16.

Table 1 provides onset, T90 and apparent activation energy for four specimens. Onset temperatures belong to TPD; activation energies come from thermal-ramp/Kissinger analysis. Do not use either as equilibrium enthalpy or atomic diffusion barrier. The mol% denominator and full control-specimen cycle history remain unresolved. [Source table and protocol](proposed/evidence/sabitu-pS589.png).
## B008 v1 - Sabitu Figure 2 desorption: four series

[Exact proposed records](proposed/B008_v1.csv). Items: 60.

[Original figure](proposed/evidence/sabitu-p2-image1.png) | [Sample overlay](proposed/evidence/S11-F2-overlay.svg)

| Dataset | Specimen | Branch | T / K | Samples |
|---|---|---|---|---|
| S11-PURE-DES | S11-PURE | desorption | 673.15 | 13 |
| S11-TiH2-DES | S11-TiH2 | desorption | 673.15 | 18 |
| S11-Nb2O5-DES | S11-Nb2O5 | desorption | 673.15 | 14 |
| S11-Mg2Ni-DES | S11-Mg2Ni | desorption | 673.15 | 15 |

The figure states 400 degC and N=Pm/Pop=5. Additive states differ from Huot; source reacted fraction is not absolute capacity. Plot-clipped or hidden plateau regions remain qualified. Table 1 T90 values in B007 are source summaries, not project fits.
## B009 v1 - Hamm imposed simulation settings: documentary benchmark only

[Exact proposed records](proposed/B009_v1.csv). Items: 5.

These five records are author-imposed FEM settings, proposed only as documentary benchmark information. They do not calibrate hot-powder MgH2. Two additional source issues were found on visual review: Figure 1 lists a lateral size of 4 nm where methods prose lists 5 nm, and the stated constant-flux loading has concentration-like printed units. Equation 1 is a constant-source erfc comparison. Resolve these before claiming exact numerical reproduction; no grain-size choice or flux value is admitted. [Methods page](proposed/evidence/hamm-2.png) | [Geometry and continuation](proposed/evidence/hamm-3.png).

## Remaining data for the unmilled baseline

The supplied figures provide a useful measured reference comparison, but do not supply full raw instrument records, a stated exact capacity denominator, original error bars, per-point equilibration holds or a confirmed absolute-pressure reference. Keep these missing. A compatible original D(T) series and matched multi-temperature PCT series still require Step 3 research; none is reconstructed by combining incompatible studies. Formation, trap, dislocation and signed-strain inputs remain unresolved.

This earlier local-source compilation is preserved. Continue the complete narrowed input compilation under Stage 1 of revised_execution_plan.md; present one consolidated C001 approval only when its inputs and feasible calculation list are ready.
