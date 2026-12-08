# Concept Notes: Hydrogen Storage Materials

Prepared: 5 November 2026  
Main reference: Andreas Züttel, "Materials for hydrogen storage", Materials Today 6(9), 24-33 (2003).  
[Paper DOI](https://doi.org/10.1016/S1369-7021(03)00922-2) | [Annotated project paper on Drive](https://drive.google.com/file/d/1uhmfEXY5WpLOXTIvGcojUeV_JH4zUgLN/view)

Scope: the **Metal hydrides** and **Complex hydrides** sections, printed pages 29-32 (PDF pages 6-9). These notes explain all 16 highlighted comments in the local annotated project copy. Paper summaries and explanatory clarifications are distinguished below. Sections 11-12 add brief overviews of the two other project papers; their detailed focus areas will be selected later.

## 1. The main storage problem

A useful hydrogen-storage material must both hold hydrogen and release it under practical conditions. Strong hydrogen binding can help absorption but make release require more heat or a higher temperature. Weak binding can make release easier but require higher pressure to store hydrogen.

Keep four quantities separate:

- **Capacity:** how much hydrogen is stored.
- **Equilibrium pressure:** the pressure at which the solid phases and hydrogen gas coexist at a specified temperature.
- **Kinetics:** how rapidly hydrogen enters or leaves under specified conditions.
- **Heat requirement:** the thermal energy that must be removed during absorption or supplied during desorption.

A material can have high capacity and still deliver hydrogen slowly. A fast surface reaction also does not establish that hydrogen can diffuse rapidly through the bulk. [Züttel 2003, pp. 29-32]

## 2. Metal hydrides: where hydrogen is stored

### Interstitial sites - highlighted as important

In an interstitial hydride, hydrogen occupies spaces between the atoms of the host metal lattice. These spaces include tetrahedral and octahedral sites. Hydrogen does not need to replace a host metal atom to occupy an interstitial site.

The local arrangement of metal atoms determines the geometry and energy of a site. Storage capacity depends on which sites can actually be occupied, not simply how many geometric holes can be drawn in the structure. Site energies, interactions between hydrogen atoms, and structural changes constrain occupancy.

LaNi5 is an AB5 intermetallic example in the paper. It becomes LaNi5Hx as hydrogen content changes. Here x counts hydrogen per LaNi5 formula unit; it is not the same quantity as H/M, which counts hydrogen per total metal atoms. For example, LaNi5H6 has H/M = 6/(1+5) = 1. [p. 29; p. 30; Table 2, p. 31]

### Electropositive elements - comment: "tend to be cation"

Electropositive means that an element tends to donate electron density and form positive ions in an ionic description. Your interpretation captures that tendency.

**Clarification:** a metallic interstitial hydride is not adequately described as an assembly of isolated integer-charge ions. Its electrons participate in an extended electronic structure. Hydrogen's partial charge depends on the host; the paper describes partial negative charge in many hydrides and discusses Pd as an exception. Do not assume that every stored hydrogen atom is H+.

For simple ionic bookkeeping in MgH2, Mg is assigned +2 and H is assigned -1. That formal oxidation-state picture is different from the bonding description of LaNi5Hx. [p. 29]

### Nonstoichiometry and multiple phases - comment: "several phase"

**Nonstoichiometry** means that hydrogen occupancy can vary over a composition range. It does not automatically mean that several phases are present.

**Phase coexistence** means that distinct regions with different equilibrium compositions and/or structures are present together. A common sequence is a hydrogen-poor solid solution, followed by coexistence of hydrogen-poor and hydrogen-rich phases, followed by a predominantly hydrogen-rich hydride.

Thus, varying x in MHx and crossing a two-phase region are related but separate concepts. [pp. 29-30]

### A and B in intermetallic storage alloys

The paper describes A as a component with a strong affinity for hydrogen and B as a component with a weaker affinity. Combining them allows hydride stability and operating conditions to be adjusted. B is often partly Ni, which also assists hydrogen dissociation at the surface.

AB5 is an alloy-family label, not a complete description of hydrogen occupancy. Partial substitution of A or B can alter equilibrium pressures as well as other properties. [p. 29; Table 2 and Fig. 6, p. 31]



![Table 2: hydride-forming intermetallic families, prototypes, and structures](concept-notes-assets/zuttel-2003-table-2.png)

*Table 2. Intermetallic storage-alloy families. Screenshot from Züttel (2003), printed p. 31, including the original caption.* [Open image on Drive](https://drive.google.com/file/d/18LaUxajzjiJQf2OtkijuR1TOHVPn90xk/view?usp=drivesdk)

## 3. Absorption and the surface energy barrier

### Absorption process - highlighted as important

A useful sequence for an interstitial metal hydride is:

H2 gas → molecular adsorption → dissociation and chemisorption → subsurface incorporation → interstitial diffusion → hydride formation where favourable.

**Adsorption** refers to hydrogen at the surface. **Absorption** refers to hydrogen entering the bulk. These terms describe different stages. [p. 29, Fig. 4]

### What Figure 4 explains - highlighted activation barrier


![Figure 4: potential-energy landscape for hydrogen adsorption, dissociation, and entry into a metal](concept-notes-assets/zuttel-2003-figure-4.png)

*Figure 4. Hydrogen absorption and the surface energy barrier. Screenshot from Züttel (2003), printed p. 29, including the original caption.* [Open image on Drive](https://drive.google.com/file/d/1vjsDfV8ZB70Goq_iVlCTdRtVRbgV06RD/view?usp=drivesdk)

Figure 4 is a schematic potential-energy landscape as hydrogen approaches and enters a metal.

1. Far from the surface, hydrogen is molecular H2.
2. A weak attractive interaction can produce a molecular, physisorbed state.
3. Closer to the surface, hydrogen must pass an activation barrier associated with dissociation and metal-hydrogen bonding.
4. Dissociated hydrogen occupies chemisorbed surface states.
5. Hydrogen can then enter subsurface sites and move between interstitial sites.

The paper's approximately 436 kJ/mol H2 gas-phase dissociation energy is **not** a measured activation energy for absorption by a particular storage alloy. A surface reaction follows a different energy pathway. Figure 4 also does not supply a material-specific bulk diffusion coefficient.

The distinction to retain is **barrier height versus final-state stability**. A lower barrier can accelerate a reaction without making the final hydride more thermodynamically stable. [p. 29, Fig. 4]

### Hydrogenation catalysts - comment: "accelerate for the addition of hydrogen to chemical bonds"

Your definition describes hydrogenation in general. In this storage context, catalytic surface sites can assist H2 dissociation, hydrogen transfer into the host, and the reverse recombination process during release.

A catalyst's usefulness at the surface and the host's ability to store hydrogen in the bulk are separate properties. Avoid copying the paper's grouped statement about Pt, Ru, Pd, and Ni as a universal claim that none can form hydrides; the same page explicitly discusses a Pd hydride. [p. 29]

## 4. Solid solution, hydride formation, and PCT isotherms

### The alpha phase - highlighted as important

At low hydrogen concentration, hydrogen dissolves in the metal as a solid solution, commonly labelled alpha (α). In the example described by the paper, dissolution releases heat and expands the lattice.

The stated H/M < 0.1 range is an illustrative description, not a universal phase boundary for every material. The boundary depends on the material and temperature. [p. 30]

### The beta phase - highlighted nucleation and growth

At higher concentration, hydrogen-rich hydride regions, commonly labelled beta (β), can nucleate and grow. Lattice strain and electronic interactions help determine whether this phase becomes favourable.

The paper reports substantial volume differences between coexisting phases in many systems. Misfit stresses can cause cracks and **decrepitation**, meaning fragmentation into smaller particles. Fragmentation can shorten transport distances, but phase changes and mechanical damage can also affect subsequent cycling.

The hydrogen-poor and hydrogen-rich regions coexist over part of the transformation. Increasing total hydrogen then changes their relative amounts. [p. 30]

### Reading the pressure-composition isotherm - highlighted as important


![Figure 5: alpha and beta phases, pressure-composition isotherms, and van't Hoff construction](concept-notes-assets/zuttel-2003-figure-5.png)

*Figure 5. PCT behaviour and the van't Hoff construction. Screenshot from Züttel (2003), printed p. 30, including the original caption.* [Open image on Drive](https://drive.google.com/file/d/1tP2_ep9SvY7NYndhAickxQft-AP5-Z51/view?usp=drivesdk)

A PCT isotherm plots equilibrium hydrogen pressure against hydrogen content at a fixed temperature. Read Figure 5 from left to right:

| Region | Meaning |
|---|---|
| Hydrogen-poor α region | Additional hydrogen dissolves in the host; pressure changes with concentration. |
| α + β coexistence region | Hydrogen-rich hydride grows at the expense of the hydrogen-poor phase. The idealized curve has a plateau. |
| Hydrogen-rich β region | Once the transformation is largely complete, further hydrogen uptake requires a stronger pressure increase. |

The plateau's composition width measures the hydrogen-content change associated with the two-phase transformation. It is not automatically the usable capacity over an application's actual pressure window.

Figure 5 also illustrates a critical temperature above which the distinct two-phase transition disappears in that schematic system. Real plateaus may slope, and absorption and desorption branches may differ. A plateau-pressure comparison must specify temperature, branch, and measurement conditions. [p. 30, Fig. 5]

## 5. Van't Hoff plots: answering the graph comment

### What can we learn from Figure 6?


![Figure 6: equilibrium pressure versus inverse temperature for selected hydrides](concept-notes-assets/zuttel-2003-figure-6.png)

*Figure 6. Comparing hydride stability and operating conditions. Screenshot from Züttel (2003), printed p. 31, including the original caption.* [Open image on Drive](https://drive.google.com/file/d/1tGbxHzi8apaMy4gClSBZm7afYUFy6y7c/view?usp=drivesdk)

Figure 6 compares equilibrium pressure against inverse absolute temperature for several hydrides.

- The lower horizontal axis is 1000/T, with T in kelvin. Moving right means **lower temperature**.
- The upper axis gives temperature in degrees Celsius.
- The vertical axis is hydrogen pressure in MPa on a logarithmic scale. For orientation, 0.1 MPa is approximately 1 bar.

**At a fixed temperature:** compare the lines vertically. A lower equilibrium decomposition pressure generally indicates a more stable hydride relative to its dehydrogenated products under those conditions.

**At a fixed delivery pressure:** draw a horizontal line. Its intersection with each material's line gives the corresponding equilibrium temperature. This helps compare the temperatures needed to make hydrogen release thermodynamically possible at that pressure.

**For substitutions:** the LaNi5-based examples show how composition shifts the equilibrium-pressure/temperature relationship. The paper specifically illustrates stabilization by replacing some Ni with Al.

**What the graph does not establish:** uptake time, desorption rate, diffusion coefficient, or cycling lifetime. A favourable equilibrium operating point does not guarantee rapid hydrogen delivery. [p. 31, Fig. 6]

### Equation and sign convention

For hydride **formation**, with enthalpy and entropy defined per mole of H2 consumed:

$$
\ln\left(\frac{p_{\mathrm{eq}}}{p^\circ}\right)
=
\frac{\Delta H_{\mathrm{form}}}{RT}
-
\frac{\Delta S_{\mathrm{form}}}{R}.
$$

For the reverse **desorption** reaction:

$$
\ln\left(\frac{p_{\mathrm{eq}}}{p^\circ}\right)
=
-\frac{\Delta H_{\mathrm{des}}}{RT}
+
\frac{\Delta S_{\mathrm{des}}}{R}.
$$

These expressions agree because the reaction direction reverses both signs. The formation enthalpy is usually negative for the reversible hydrides discussed here; desorption enthalpy is positive.

For a graph of natural log pressure against 1/T, the formation convention gives slope ΔHform/R and intercept -ΔSform/R. The caption of Figure 5 omits the minus sign in its verbal description of the intercept; use Equation 5 with an explicitly stated convention.

Figure 6 instead uses a base-10 logarithmic pressure scale and 1000/T. A numerical slope read directly from those axes therefore requires both scale conversions; it cannot simply be multiplied by R. Consistent pressure units and a reference pressure are also needed for an entropy intercept. [p. 30, Eq. 5 and Fig. 5; p. 31, Fig. 6]

## 6. Reaction heat and higher heating value

### Heat during absorption and desorption - highlighted as important

For the reversible reaction considered:

Metal + H2 ⇌ metal hydride

hydride formation is exothermic, so charging requires heat removal. The reverse reaction is endothermic, so discharge requires heat input. If heat cannot be transferred effectively, the sample temperature changes and influences both equilibrium and reaction rate.

For an ideal reverse reaction between the same states at the same temperature, the enthalpy changes have equal magnitudes and opposite signs. Actual equipment also has sensible-heating requirements and thermal losses. The total system energy demand therefore exceeds a reaction-enthalpy value alone.

The paper's discussion of TΔS is tied to its equilibrium treatment; do not use TΔS as a universal formula for heat in an arbitrary uptake experiment. At constant pressure, the reaction enthalpy is the relevant heat quantity under the usual thermodynamic assumptions. [p. 30]

### HHV - your comment about heat released by complete combustion

**Higher heating value (HHV)** is the heat released by complete fuel combustion when product water is brought to the liquid state at the specified reference conditions. It includes the heat recovered by condensing that water. Lower heating value leaves product water as vapour and excludes that contribution.

The paper estimates that releasing hydrogen from MgH2 at 300 °C and 1 bar requires heat equal to approximately 25% of hydrogen's HHV. This compares desorption heat with a fuel-energy reference. It does not mean that exactly 25% of the hydrogen must be burned, or that the entire storage system has a fixed 75% efficiency. The heat source, heat recovery, and equipment matter. [p. 30]

## 7. Capacity, density, and stability models

### High volumetric density - highlighted as important

Hydrogen atoms can be closely packed in a solid host, giving high hydrogen mass per volume of storage material. However, a heavy host contributes substantial mass.

- **Gravimetric hydrogen capacity:** hydrogen mass divided by the stated total mass basis.
- **Volumetric hydrogen capacity:** hydrogen mass divided by the stated volume basis.

The paper gives LaNi5-based hydride as an example of high volumetric density, while noting the mass penalty of conventional transition-metal storage hosts. Distinguish crystal/material density from packed-powder or complete-tank density; voids, vessel walls, and heat exchangers change the system figures. Treat the numerical comparisons in this 2003 review as historical examples. [p. 31]

### Miedema model and semiempirical estimates - your comments

Your description of the Miedema model as a semiempirical framework for estimating alloy formation enthalpies captures its purpose.

In the hydride context, the paper discusses a qualitative tendency: stronger stabilization of an intermetallic host can correspond to weaker stabilization of its hydride relative to that host. This is a guide to chemical trends, not a universal prediction for any composition.

The highlighted limitation matters: hydrogen can change crystal structure and electronic bonding during a phase transformation. Simplified models based on a nearly unchanged electronic structure can then lose accuracy. Use measured equilibrium data or a validated calculation to test a proposed stability trend. [p. 31]

## 8. Complex hydrides

### How they differ from interstitial metallic hydrides

The paper emphasizes light-element compounds containing hydrogen-bearing complex units. Familiar examples are tetrahedral [AlH4]- and [BH4]- anions, with positive ions such as Na+ or Li+ providing charge balance.

Examples:

- NaAlH4: sodium alanate, containing [AlH4]- units.
- LiBH4: lithium borohydride, containing [BH4]- units.

Bonding is not simply hydrogen occupying holes in an otherwise metallic lattice: there are covalent bonds within the complex anion and ionic interactions with the counterion.

**Classification clarification:** MgH2 is a binary hydride, whereas NaAlH4 and LiBH4 contain complex hydrogen-bearing anions. A hydrogen/metal ratio by itself does not establish whether a material is a complex hydride. [pp. 31-32]

### Why they are attractive and what limits them

Light elements and high hydrogen contents can provide high gravimetric capacity. However, releasing hydrogen can require decomposition of strongly bonded units, formation of new solid phases, and subsequent reconstruction during rehydrogenation. Total hydrogen content therefore differs from practical reversible capacity.

A catalyst can improve a reaction pathway and rate. Its presence alone does not prove that the equilibrium reaction enthalpy has changed. Composition changes or new reaction products must be considered separately. [p. 32]

### Sodium alanate: the two-step example

The review describes catalysed NaAlH4 releasing hydrogen through:

$$
3\,\mathrm{NaAlH_4}
\rightleftharpoons
\mathrm{Na_3AlH_6}+2\,\mathrm{Al}+3\,\mathrm{H_2}
$$

$$
\mathrm{Na_3AlH_6}
\rightleftharpoons
3\,\mathrm{NaH}+\mathrm{Al}+\tfrac{3}{2}\,\mathrm{H_2}.
$$

The reported desorption enthalpies are approximately 37 and 47 kJ/mol H2 for the first and second steps. Treat each step as a separate transformation with its own equilibrium and kinetic behaviour.

**Capacity-basis clarification:** the review labels the steps about 3.7 wt% and 3.0 wt%. These use different reacting-hydride mass bases, so they should not be added directly as percentages of the original NaAlH4 mass.

Calculated from the balanced reactions, three initial NaAlH4 units release three H2 in step 1 and another 1.5 H2 in step 2. On the common original-NaAlH4 basis, the theoretical contributions are approximately 3.7 wt% and 1.9 wt%, totalling 5.6 wt%. This stoichiometric total is different from the review's example of approximately 4.2 mass% experimentally reversible hydrogen.

The paper reports little/no hysteresis for particular catalysed alanate isotherms. That observation belongs to those experiments; it is not a universal property of complex hydrides. [p. 32]

### Lithium borohydride: total content versus releasable hydrogen

The review quotes approximately 18 mass% total hydrogen for LiBH4. This is attractive as a material composition, but is not a demonstrated complete-system reversible storage capacity.

Its discussed decomposition route leaves LiH and boron:

$$
\mathrm{LiBH_4}
\rightarrow
\mathrm{LiH}+\mathrm{B}+\tfrac{3}{2}\,\mathrm{H_2}.
$$

Only three of the four hydrogen atoms are released through that route. The hydrogen retained in LiH cannot be counted as released by the same reaction. Reversibility and the conditions for recovering the starting material remain essential questions.

The review also discusses bridging hydrogen and electron-deficient bonding in some covalent borohydride species. Use that discussion for the appropriate compounds; it is not a description of every bond in every ionic borohydride. [p. 32]

## 9. Comparison to keep in mind

| Feature | Interstitial metallic hydride | Complex hydride |
|---|---|---|
| Representative system | LaNi5Hx | NaAlH4 or LiBH4 |
| Structural picture | Hydrogen occupies interstitial sites in a metallic host | Hydrogen occurs in complex anionic units with counterions |
| Uptake/release picture | Solid solution and hydride phase formation | Often multistep solid-state transformations |
| Main attraction in this review | Dense hydrogen storage and tunable operating pressures | High hydrogen mass fraction from light elements |
| Main questions | Which sites fill, how do phases transform, and how quickly does hydrogen move? | Which reaction steps release hydrogen, and can the starting material be recovered? |

Both classes require separate evaluation of equilibrium, rate, reversible capacity, and heat management. [pp. 29-32]

## 10. Annotation coverage

All 16 highlights have been addressed:

| Printed page / PDF page | Highlight or comment | Notes location |
|---|---|---|
| 29 / 6 | Interstitial sites | Section 2: interstitial sites |
| 29 / 6 | "tend to be cation" on electropositive | Section 2: charge and bonding |
| 29 / 6 | "several phase" | Section 2: nonstoichiometry and coexistence |
| 29 / 6 | Hydrogenation catalysts | Section 3: catalyst role |
| 29 / 6 | Absorption process | Section 3: adsorption versus absorption |
| 29 / 6 | Dissociation/bond-formation barrier | Section 3: Figure 4 |
| 30 / 7 | Low-concentration α phase | Section 4: alpha phase |
| 30 / 7 | β-phase nucleation and growth | Section 4: beta phase |
| 30 / 7 | Pressure-composition isotherms | Section 4: Figure 5 |
| 30 / 7 | Heat supplied for desorption | Section 6: reaction heat |
| 30 / 7 | Higher heating value | Section 6: HHV |
| 30 / 7 | Capacity and available interstitial sites | Section 2: site occupancy |
| 31 / 8 | High volumetric density | Section 7: density measures |
| 31 / 8 | Miedema model | Section 7: semiempirical models |
| 31 / 8 | Limits of simplified stability models | Section 7: structural/electronic changes |
| 31 / 8 | "What can we know from this graph" | Section 5: Figure 6 |

## 11. Short overview: hydrogen interactions with defects

**Paper:** Pundt, A. and Wagner, S. (2024), *Hydrogen Interactions with Defects in Materials*, Chemie Ingenieur Technik 96, 182-191. [DOI](https://doi.org/10.1002/cite.202300235) | [Project PDF](https://drive.google.com/file/d/1Fr-3tGGaj1i8L9WC_Ft-Q2oJa_CWr6yd/view)

**Big picture:** hydrogen behaviour depends on the host's crystal structure, defects, and mechanical constraints. After H2 dissociates at the surface, hydrogen can enter interstitial sites, diffuse, and accumulate at energetically favourable locations. Vacancies, dislocations, grain boundaries, and interfaces can change hydrogen solubility and trapping. Hydrogen can also change defect energies and stress, so the interaction works in both directions.

Three ideas to retain:

- **Solubility and mobility are different:** a region that holds more hydrogen does not necessarily transport or release it faster.
- **Trapping depends on conditions:** hydrogen retained at one temperature or timescale may become mobile at another.
- **Structure and strain matter:** lattice geometry affects migration, while mechanical constraint can shift phase stability and hydride formation.

For Topic 7, this paper provides the atomic explanation linking defects, diffusion, and phase transformations. Many examples use Pd-H and Nb-H, so their numerical parameters should not be transferred directly to MgH2 or LaNi5Hx. This overview draws on Sections 1-7 and 9; detailed concepts will be selected later.

![Pundt and Wagner Figure 1: hydrogen adsorption, dissociation, absorption, and diffusion to a defect](concept-notes-assets/pundt-wagner-2024-figure-1.png)

*Figure 1 from Pundt and Wagner (2024), printed p. 182 / PDF p. 1. The uptake sequence is illustrated near a crack; the defect labelled 6 is a pore.* [Open image on Drive](https://drive.google.com/file/d/1TBAlbqMerojibhND3lsuM_TfbJnjJ90h/view?usp=drivesdk)

## 12. Short overview: thermodynamics and kinetics of Mg-based storage

**Paper:** Li, Q. et al. (2021), *Thermodynamics and kinetics of hydriding and dehydriding reactions in Mg-based hydrogen storage materials*, Journal of Magnesium and Alloys 9, 1922-1941. [DOI](https://doi.org/10.1016/j.jma.2021.10.002) | [Project PDF](https://drive.google.com/file/d/177ZNdKxXFiLmrsIbjOSYhVINN6aw0VG4/view)

**Big picture:** Mg-based hydrides offer high hydrogen capacity, but useful storage requires both suitable equilibrium conditions and sufficiently fast uptake/release. Stable Mg-H bonding makes hydrogen release thermodynamically demanding, while surface reactions, transport through material, and phase nucleation/growth can limit the rate.

The review connects three questions:

- **What conditions favour release?** Gibbs free energy, reaction enthalpy/entropy, PCT isotherms, and van't Hoff plots describe equilibrium stability.
- **How fast does release occur?** Kinetic models examine surface steps, diffusion, and moving phase boundaries; an observed rate is not automatically a measurement of bulk diffusivity.
- **Which modifications help?** Alloying, composites, nanostructuring, and catalysts can alter stability, transport distances, or reaction barriers. Their effects and trade-offs require separate evaluation.

For Topic 7, this is the bridge from physical mechanisms to quantitative comparison. It helps distinguish an improvement in reaction rate from a change in equilibrium hydride stability. Sections 2-3 provide the thermodynamic and kinetic framework; Section 4 discusses remaining challenges, including aggregation and cycling stability. Detailed equations and case studies will be selected later.

![Li and colleagues Figure 1: thermodynamic and kinetic contributions to Mg-based hydrogen-storage performance](concept-notes-assets/li-2021-figure-1.png)

*Figure 1 from Li et al. (2021), printed p. 1923 / PDF p. 2. The overview distinguishes the activation barrier from the free-energy difference and connects both to storage performance.* [Open image on Drive](https://drive.google.com/file/d/1zhtIKohaHlPs8uDVGDni6oNIEUT2AYo2/view?usp=drivesdk)

## References and provenance

Züttel, A. (2003). Materials for hydrogen storage. Materials Today, 6(9), 24-33. https://doi.org/10.1016/S1369-7021(03)00922-2

Pundt, A. and Wagner, S. (2024). Hydrogen Interactions with Defects in Materials. Chemie Ingenieur Technik, 96, 182-191. https://doi.org/10.1002/cite.202300235

Li, Q. et al. (2021). Thermodynamics and kinetics of hydriding and dehydriding reactions in Mg-based hydrogen storage materials. Journal of Magnesium and Alloys, 9, 1922-1941. https://doi.org/10.1016/j.jma.2021.10.002

Sections 1-10 summarize Züttel: Metal hydrides, pp. 29-31; Complex hydrides, pp. 31-32; Figures 4-6, Table 2, and Equation 5. Sections 11-12 give introductory summaries of Pundt and Wagner and Li et al.; each includes its original Figure 1.

This is a paraphrased study summary. Sections labelled clarification explain definitions, sign conventions, or limitations of broad wording in the review. The sodium-alanate common-mass-basis percentages are a stoichiometric calculation from the paper's balanced reactions. Historical performance examples should retain their original material and operating conditions.


The figure screenshots are stored in the accompanying concept-notes-assets folder. Keep that folder beside this Markdown file so the images display in a Markdown viewer; the image links also provide access through Drive. Screenshots retain the original figure captions and existing highlights.
