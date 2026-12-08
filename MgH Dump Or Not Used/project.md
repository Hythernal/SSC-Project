# Topic 7 project plan - narrowed calculation scope

**Ball-milling, one feasible defect mechanism and hydrogen sorption in Mg/MgH2**  
Revised 11 November 2026 at the user's request.

## 1 Objective and current authority

The quantitative core is a source-compatible comparison of unmilled and ball-milled Mg/MgH2, measured uptake/release kinetics, and one evidence-supported defect/transport interpretation. Investigate dislocations first and grain boundaries as the alternative. The choice is made from feasibility and included in the complete input package for approval; it is not a predetermined conclusion that more defects improve performance.

The [revised execution plan](project-run/revised_execution_plan.md) supersedes the former four-defect/nine-state run. [MgH2 workflow](MgH2%20Project%20Workflow.md) and E01-E18 below remain methodological references. Existing extracts and B001 approvals are retained. Newly compiled data remain pending; complete the consolidated package before requesting approval or starting material fits/simulations.

Mobility controls the approach to equilibrium. A shift in equilibrium pressure requires a material-state/free-energy change; faster diffusion alone is not a thermodynamic shift. A sorption rate constant is not automatically atomic diffusivity. Keep source phases, processing, particle geometry, surface state and cycling distinct. [1,2,4,5]

## 2 Revised output register

| ID | Current treatment | Required result or limit |
|---|---|---|
| O1 | Concise context | Cited Mg/MgH2 phases and transport picture focused on the selected mechanism; no four-defect atomistic reconstruction requirement |
| O2 | Qualitative selected-defect context | Explain the actual defect and its physical role; no mandatory numerical vacancy diagram or fictitious point-defect reactions for dislocations |
| O3 | Core: complete input package | Cited raw/digitized inputs, uncertainty, specimen/phase mapping, calculation coverage, assumptions and feasibility limits; consolidated approval before use |
| O4 | Conditional transport analysis | D(T)/Arrhenius only with compatible coefficient definitions and sufficient data; otherwise explain non-identifiability |
| O5 | One mechanism only | Measured descriptor/rate comparison; reference/low/high sensitivity only if a justified relation and all needed inputs are approved; no mandatory nine-state matrix |
| O6 | Conditional, excluded by default | Trapping only when required by the selected mechanism and supported by inputs |
| O7 | Conditional, excluded from core | No full spatial moving-front solver required; any retained diffusion illustration must state its phase, geometry and assumptions |
| O8 | Core measured kinetics | Capacity/time and justified model fits, residuals and uncertainty; t50/t90 only with valid endpoints, otherwise supported fixed-time/content comparisons |
| O9 | Thermodynamic control | Use compatible PCT observations to distinguish kinetics from stability; no mandatory defect-dependent PCT/hysteresis maps or new enthalpy/entropy fit |
| O10 | Core assessment and design | Compare measured states without forcing a causal attribution; describe limits, a supported processing proposal and concise cross-material context |

Retain qualitative crystal/defect/transport background and a brief LaNi5Hx/MgH2/NaAlH4 benchmark to connect to the original topic. The report, poster and presentation remain outside this execution run. The supplied assignment brief is unchanged; this narrower run does not claim completion of the earlier four-defect calculation package.

## 3 Execution and approval sequence

1. Compile all inputs required by the narrowed calculation list, using existing extracts and targeted primary literature. Document uncertainty, missing fields and source compatibility before fitting.
2. Present the complete versioned package C001: proposed mechanism, calculation list, every input, assumptions, coverage table and supported/conditional/not-identifiable verdicts. Ask for one consolidated approval; B002-B009 are retained source groups, not separate approval stops.
3. After approval, fit and compare source-compatible reference kinetics. Review any fitted values as results before adopting them as new inputs to a later physical model.
4. Run only the approved single-mechanism calculations. Keep geometry/surface/phase/history alternatives visible and include a baseline control; do not force a favourable defect response.
5. Assess hypotheses and provide a limited design proposal, then package reproducible scientific results. Continue one calculation stage per user request.

If a mandatory input remains missing, report the search and the affected output. Propose further research, a clearly labelled sensitivity range or deferral. Do not claim all data are available or silently substitute defaults.

## 4 Revised data requirements

The original I01-I16 identities are preserved for traceability. Only requirements used by the approved narrowed calculation list must be fully populated. All numerical entries retain source values, SI conversions, specimen/phase/state, exact source location, uncertainty and approval status.

| Input | Revised priority | Current requirement |
|---|---|---|
| I01 | core context | Identify relevant phases and state; full CIF/atomistic coordinates only if an atomistic figure is retained. |
| I02 | core | Matched composition, milling, activation and cycling records; keep pure and catalyzed sources separate. |
| I03 | conditional control | Use compatible measured PCT as a stability check; a new multi-temperature thermodynamic fit is not mandatory. |
| I04 | core | Compile all time-series, capacity/endpoint and condition inputs for the selected kinetic comparisons. |
| I05 | conditional transport | Obtain compatible D and its definition or an identifiable extraction model; otherwise do not report a material D. |
| I06 | core context / conditional model input | Document particle/grain/surface descriptors separately; require actual transport geometry only for a model using it. |
| I07 | background; excluded from core numerical work | No vacancy concentration model or four-defect population sweep required. |
| I08 | selected mechanism only | Dislocations first: seek independent phase/state-specific density and relevant kinetics. Assess boundary descriptors only as the alternative. |
| I09 | conditional; excluded by default | Collect trap populations/energies only if necessary to an explicitly selected and feasible mechanism. |
| I10 | descriptive control | Keep reported diffraction microstrain as a descriptor; no independent signed-strain/mechanics calculation required. |
| I11 | conditional mechanism relation | Identify the selected defect-response relation; if not identifiable, use limited association/sensitivity claims only with approval. |
| I12 | excluded from core | No full moving-front model or independent surface/interface parameter fit required. |
| I13 | operating-condition context | Record available pressure protocols and conventions; no residual-threshold hysteresis sweep required. |
| I14 | context; conditional numerical addition | Use energy/capacity evidence already relevant to the design; do not initiate a system-energy model. |
| I15 | brief background benchmark | Keep concise cross-material context; no parallel material-specific model calibration required. |
| I16 | core | Complete provenance, units, uncertainty and input-to-calculation links for the consolidated package. |


Use the canonical observation/parameter schemas in project-run/01_input_data. Evidence categories remain measured, digitized, literature parameter, fitted, assumed sensitivity input and not available. Missing values remain blank with a reason. Pending source batches are grouped under C001, while the original B001 approvals remain limited to their original use.

## 5 Conventions and equation provenance

Use SI units, kelvin and natural logarithms. R = 8.314462618 J/(mol K) is the molar gas constant. Concentrations c and site densities N below are mol atomic H/m3 unless another species is specified. Reaction enthalpy, entropy, pressure-driving energy and W are per mol H2; migration and trap energies are per mol atomic H or defects as explicitly identified. One eV per particle corresponds to approximately 96.485 kJ/mol of those particles.

X is reaction progress from 0 to 1 for either an uptake or a release experiment. The reduced model instead uses a, a hydrogenated-state coordinate that increases on uptake and decreases on release. Hydride volume fraction is phi_beta; it need not equal X or a. Dm is mobility-related diffusivity, Dchem chemical diffusivity, and Dapp a specified apparent transport coefficient. Phase labels alpha/beta always need an accompanying structure/composition.

Equation groups marked **standard/restricted** are established relations under stated assumptions; **derived** groups follow conservation, equilibrium or algebra here; **proposed** groups are project modeling choices. The bibliography distinguishes locally read sources from supplementary material. No equation below supplies missing MgH2 parameters by itself.

## 6 Equation library: optional method reference

The following equation groups are retained for reference. They are not a requirement to calculate all defect classes or all coupled outputs. C001 will identify the subset actually needed by the single selected mechanism. Numerical use requires approved inputs and the stated applicability conditions.

### E01 Measurement, capacity and reaction progress

For one gas volume at a known uniform temperature:

$$
n_{H_2,gas}=\frac{pV}{ZRT},\qquad
\Delta n_{H,solid}=2\left(n_{H_2,initial}-n_{H_2,final}-n_{H_2,blank\ loss}\right).
$$

Apply the balance to every connected calibrated volume, with its own temperature, and account for gas added/removed during a controlled-pressure experiment. The equation is a closed-volume accounting example, not a complete instrument correction. [5, Chapter 7]

$$
w_H=100\frac{M_{H_2}n_{H_2,stored}}{m_{basis}},\qquad
X(t)=\frac{w_H(t)-w_H(0)}{w_H(\infty)-w_H(0)},\qquad
t_p=\inf\{t:X(t)\ge p\}.
$$

For release both numerator and denominator in X are negative. State whether mbasis is initial dry specimen, charged specimen or active material; do not compare different mass bases without conversion. Retain absolute capacity and report when a final endpoint is extrapolated. t50 and t90 use p = 0.5 and 0.9. **Standard accounting and definitions.**

### E02 Gas-solid equilibrium and driving force

$$
f_{H_2}=\varphi_f p_{H_2},\qquad
\mu_H^{gas}=\frac12\left[\mu_{H_2}^{\circ}(T)+RT\ln(f_{H_2}/f^{\circ})\right].
$$

The fugacity coefficient varphi_f must come from an appropriate equation of state or a justified ideal-gas approximation. At equilibrium the solid H chemical potential equals the gas value per mol atomic H. For a reaction consuming/releasing one H2:

$$
\mathcal A_{abs}=RT\ln(f_{op}/f_{eq}),\qquad
\mathcal A_{des}=RT\ln(f_{eq}/f_{op}).
$$

A positive affinity favors the indicated direction. Compare rates at matched affinity or matched fugacity ratio at the same temperature; explain which is held fixed. Equal ratios across temperatures do not give equal affinity. **Standard equilibrium relations** [1,3,5].

### E03 Phase-specific defect chemistry

For an ionic bookkeeping model of MgH2, formal Mg is +2 and lattice H is -1. Examples of balanced reactions are:

$$
H_H^{\times}\rightleftharpoons V_H^{\bullet}+e^{\prime}+\tfrac12 H_2(g),
$$

$$
H_H^{\times}\rightleftharpoons V_H^{\bullet}+H_i^{\prime}.
$$

The second is a hydrogen Frenkel pair; empty interstitial sites are implicit. Dots/primes are effective charge relative to the perfect lattice, not oxidation states of isolated atoms. These reactions are **bookkeeping model choices**, not proof that one charge state controls every experiment. MgH2 calculations also admit other vacancy charge states [8]. Metallic Mg requires a separate dissolved-H/host-vacancy description; do not transfer this ionic model unchanged to Mg.

For the chosen species set:

$$
K_r(T)=\prod_s a_s^{\nu_{sr}}=\exp[-\Delta G_r^{\circ}(T)/(RT)],
$$

$$
K_{loss}=\frac{a_{V_H^{\bullet}}a_e(f_{H_2}/f^{\circ})^{1/2}}{a_{H_H^{\times}}},\qquad
K_F=\frac{a_{V_H^{\bullet}}a_{H_i^{\prime}}}{a_{H_H^{\times}}}.
$$

Activities are dimensionless; retain occupied/empty interstitial activities outside the dilute limit. Solve mass action with site balances and electroneutrality:

$$
C_{H_H}+\sum_q C_{V_H^q}=N_H,\qquad
C_{H_i}+C_{empty,i}=N_i,\qquad
\sum_q qC_q+p_e-n_e=0.
$$

Cq includes charged defects and charged dopants; ne/pe are electron/hole molar densities. For quantitative carrier compensation, supply the carrier statistics or a justified fixed electron chemical potential. A nondegenerate approximation is ne = NC exp[-(EC-EF)/(RT)] and pe = NV exp[-(EF-EV)/(RT)], with all energies on a molar basis and effective densities NC/NV in mol/m3. Check that this approximation is applicable. The pressure exponent is conditional on compensation; do not impose a universal vacancy-versus-pressure slope. Use hydrogen partial pressure as the relevant gas variable; discuss oxygen pressure only if a sourced oxide/surface model is included. Dislocations and boundaries need extended-defect models, not fictitious point-defect reactions.

For dilute independent defects an alternative population expression is:

$$
C_q=N_qg_q\exp[-\Delta G_f(q;T,\mu_H,E_F)/(RT)].
$$

Nq is the available site density and gq the degeneracy. Do not include the same configurational entropy both in gq and in Delta Gf. This is an equilibrium population law; quenched/milling-generated populations can be independent nonequilibrium inputs. Neutral-vacancy and charged-defect calculations use different approximations and must not have their energies mixed. [8,9]

### E04 Diffusivity, migration and defect population

$$
D(T)=D_0\exp[-Q_D/(RT)],\qquad
\ln D=\ln D_0-\frac{Q_D}{R}\frac1T.
$$

If bD is the fitted slope, QD = -R bD. Fit only one coefficient definition and a compatible phase/regime. For a simple isotropic vacancy-hopping hypothesis:

$$
D_H^*\simeq \frac{z_c\ell^2\nu_0 f_{corr}}{2d}\,c_{v,H}
\exp[-\Delta G_m/(RT)].
$$

zc is the number of equivalent neighboring jumps, ell the jump distance, nu0 a per-neighbor attempt frequency, fcorr a correlation factor, d the dimensionality and cv,H a fraction of available hydrogen-sublattice sites. This tracer relation is restricted to that jump model; a hydrogen vacancy is not the same defect as a missing Mg atom. Charged-carrier and thermodynamic coupling may change the measured coefficient. The apparent diffusion activation energy can include defect formation/population changes as well as migration. It is not automatically the migration barrier, nor the whole-particle sorption activation energy. **Standard restricted random-walk/Arrhenius forms; chosen mechanism needs evidence** [4,6,8].

### E05 Four defect response functions

$$
\mathbf z=(c_v,\rho_d,S_{GB},e),\qquad
u_j=\frac{z_j-z_{j,ref}}{s_j}.
$$

Name the phase, vacancy sublattice and charge states represented by cv. If both host-metal vacancies and hydrogen-sublattice vacancies are needed, give them separate population variables and coefficients; one number cannot represent both. The scales sj carry the relevant units; particle radius is a separate input. The local response functions used in the detailed workflow are:

$$
\delta g_{form}(T,\mathbf u)=\sum_j(A_j-TB_j)u_j,\qquad
\ln\frac{D_m(T,\mathbf u)}{D_{m,ref}(T)}=
\sum_j\left(d_j-\frac{q_j}{RT}\right)u_j.
$$

These are **proposed sensitivity/calibration laws**. They do not identify a universal favorable sign for any defect. Use them as a coarse response route, or use independently parameterized hopping/trap/elastic models. Do not count the same vacancy-population, elastic or boundary-energy effect twice. Parameters from a local response law apply only over its stated range.

### E06 Trap capacity, occupancy and retardation

$$
N_T=N_{T,0}+\eta_vn_sc_v+\lambda_d\rho_d+\Gamma_{GB}S_{GB}.
$$

This **proposed** capacity law requires compatible definitions: NT,0 is a background contribution, ns is the relevant molar site density, eta_v H capacity per vacancy, lambda_d mol H per dislocation length and GammaGB mol H per boundary area. The background is not automatically the measured total at the reference state. Enforce NT >= 0 and avoid overlapping trap counts.

The immobile trap population must be physically distinct from any mobile hydrogen-vacancy carrier population. Do not automatically count a mobile H vacancy as a permanent trapping site as well. Set its contribution to this trap-capacity law to zero unless a separate persistent complex/trap mechanism is justified; use distinct variables if host-vacancy traps and H-vacancy carriers coexist.

For one noninteracting immobile trap class in local equilibrium:

$$
\theta_L=\frac{c_L}{N_L},\quad K_T=\exp(E_b/RT),\quad
c_T=N_T\frac{K_T\theta_L}{1+(K_T-1)\theta_L},
$$

$$
R_T=1+\frac{N_T}{N_L}\frac{K_T}{[1+(K_T-1)\theta_L]^2},\qquad
D_{app}=\frac{D_{chem,L}}{R_T}.
$$

Eb is a positive binding magnitude per mol H. The retardation expression follows by differentiating occupancy and conserving lattice plus trapped H. It assumes fixed traps, one phase and local equilibrium; sum derivatives for multiple classes. A trapped fraction can be reported as cT/(cL+cT) with that denominator stated. [6]

If trapping is slow, replace instantaneous equilibrium by an explicit **chosen exchange model**:

$$
\frac{d\theta_T}{dt}=\nu_{cap}\theta_L(1-\theta_T)
-\nu_{rel}\theta_T(1-\theta_L),\qquad
c_T=N_T\theta_T,\qquad
\frac{\nu_{cap}}{\nu_{rel}}=K_T.
$$

The frequencies are in s-1 and require data. Couple this to conservation of cL+cT. Do not use both explicit trapping and a second retardation correction for the same traps.

### E07 Chemical-potential-driven transport

$$
\mu_H=\frac{\partial\psi}{\partial c_H},\qquad
\mathbf J_H=-M_H\nabla\mu_H,\qquad
M_H=\frac{D_mc_L}{RT},\qquad
\frac{\partial c_{tot}}{\partial t}=-\nabla\cdot\mathbf J_H.
$$

psi is the chosen phase free-energy density in J/m3, including chemical, defect, trap and elastic contributions as needed. Flux is mol H/(m2 s). In one phase at uniform T, without additional stress or electric gradients:

$$
D_{chem,L}=M_H\frac{\partial\mu_H^{chem}}{\partial c_L},\qquad
\mathbf J_H=-D_{chem,L}\nabla c_L.
$$

Thus a chemical diffusivity includes the thermodynamic factor. For ideal dilute mobile H it reduces to Dm. Use a stable single-phase branch for this Fickian reduction. A nonconvex two-phase free energy cannot be handled simply by inserting a negative D into an ordinary diffusion equation; use the moving-boundary model or a separately specified phase-field model. The full potential framework is motivated by Li's Equations 20-21 [1]; explicitly writing mobility avoids assigning diffusivity units to a chemical-potential transport coefficient.

For an explicit, quasineutral, zero-electrical-current charged-carrier model:

$$
\widetilde\mu_s=\mu_s+z_sF\Phi,\qquad
\mathbf J_s=-M_s\nabla\widetilde\mu_s,\qquad
\sum_s z_sF\mathbf J_s=0.
$$

F is the Faraday constant, Phi electric potential, and the sum includes electronic compensation. This restricted zero-current closure omits charge accumulation; space-charge transients need a separate electrostatic/charge-conservation model. In a stationary lattice, hydrogen-vacancy motion represents atomic-H motion in the opposite direction, while an H interstitial carries H in its own direction. Distinguish defect flux from elemental-H flux when constructing the mass balance. The minimum project route uses an experimentally defined chemical/ambipolar coefficient that already includes charge compensation. It does not treat an uncompensated charged-defect flux as neutral Fickian H transport. An explicit multi-carrier calculation additionally requires electronic mobilities and electrical boundary conditions.

### E08 Initial and boundary conditions

A spatial calculation is incomplete without initial conditions, geometry and boundary conditions. A single-phase sphere example is:

$$
\frac{\partial(c_L+c_T)}{\partial t}
=\frac1{r^2}\frac{\partial}{\partial r}
\left(r^2D_{chem,L}\frac{\partial c_L}{\partial r}\right),\qquad
c_L(r,0)=c_{L,0},\qquad c_T(r,0)=c_{T,0}.
$$

With local-equilibrium trapping, choose cT,0 consistently with cL,0 through E06; independent initial trap occupancy requires the finite-rate model. At r = 0 require symmetry, dcL/dr = 0. At the particle surface choose either a specified equilibrium concentration cs(T,f), obtained from the relevant phase isotherm, **or** a finite exchange condition:

$$
J_{in}=D_{chem,L}\left.\frac{\partial c_L}{\partial r}\right|_{R_p}
=k_s[c_s^{eq}(T,f)-c_L(R_p,t)].
$$

Positive Jin denotes influx; ks is in m/s. The linear surface law is a **restricted model choice**. Do not prescribe both fixed concentration and fixed flux at the same boundary. Include the actual f(t) history. A dilute Mg solid solution can use a justified Sieverts law cs = KS(T) sqrt(f/f°); nearly stoichiometric MgH2 requires its own site/phase relation. A two-phase sphere needs E11 and phase-specific transport, not this single-phase equation alone.

### E09 Analytical diffusion checks and coefficient extraction

For an initially uniform, single-phase, semi-infinite medium with constant D, fixed surface concentration cs and no additional reactions:

$$
\frac{c(x,t)-c_0}{c_s-c_0}
=\operatorname{erfc}\left(\frac{x}{2\sqrt{Dt}}\right).
$$

For a chosen concentration fraction chi between 0 and 1:

$$
x_\chi=2\operatorname{erfc}^{-1}(\chi)\sqrt{Dt},\qquad
x_\chi^2=4[\operatorname{erfc}^{-1}(\chi)]^2Dt.
$$

The assignment's x = 2 sqrt(Dt) is a characteristic diffusion scale, not a universally defined phase-front position. For an actual parabolic moving front write xf squared = Kp(t-tind); extracting D requires the Stefan solution and its concentration/thermodynamic boundary conditions. A slope Kp is not automatically D.

For a uniform single-phase sphere with fixed cs, constant D, radius Rp, negligible surface resistance and normalized average uptake X:

$$
X(t)=1-\frac6{\pi^2}\sum_{m=1}^{\infty}\frac1{m^2}
\exp\left[-\frac{m^2\pi^2Dt}{R_p^2}\right].
$$

The long-time form is ln(1-X) approximately ln(6/pi squared) - pi squared D t/Rp squared. It provides a conditional extraction method with a known radius. It is not a universal MgH2 two-phase sorption law. These are **standard analytical solutions**, also obtainable by solving E07-E08 with their stated assumptions; use them as numerical checks before extending the model.

### E10 Grain-boundary and geometrical inputs

$$
\rho_d=\frac{\text{dislocation line length}}{V},\qquad
S_{GB}=\frac{A_{GB}}V\simeq\frac{\kappa_g}{d_g},\qquad
g\simeq\delta_{GB}S_{GB}\ll1.
$$

kg is a shape/size-distribution factor, dg grain size and deltaGB the total effective boundary width. Count each boundary consistently and correct for overlapping boundary regions if needed. These geometrical estimates are assumptions unless measured.

In the connected, no-segregation Harrison A regime treated by Hamm and Pundt:

$$
D_{eff}=gD_{GB}+(1-g)D_V.
$$

Do not use this arithmetic mixture for every boundary network or transport regime. Segregation, trapping, anisotropy and geometry can require a different effective-medium or spatial model. [4]

### E11 Diffusion coupled to phase transformation

For a normal from hydride beta toward metal alpha and positive hydride growth velocity:

$$
v_n(c_\beta-c_\alpha)=(\mathbf J_\beta-\mathbf J_\alpha)\cdot\mathbf n,
$$

$$
v_n=M_I(\omega_\alpha-\omega_\beta-\gamma\kappa),\qquad
\omega_i=\psi_i-\mu_Hc_i.
$$

The first equation is **derived interfacial mass conservation**. The second is a **restricted interface-mobility model** with the driving-force structure discussed by Li [1]. It uses a common interfacial chemical potential, fast local exchange across the interface and finite phase-conversion mobility. Specify interfacial compositions from phase free energies/isotherms. gamma is J/m2, curvature kappa is positive for a convex hydride and MI is m4/(J s). Include elastic energy once in psi. Supply an initial nucleus, a nucleation rule or a measured induction time; this growth law does not create a nucleus by itself.

For a fixed-radius, fixed-volume metal-core/hydride-shell approximation:

$$
\phi_\beta=1-(r_{core}/R_p)^3.
$$

For measured phase mass fractions wi and densities rhoi, volume fraction is phi_i = (wi/rhoi)/sum_j(wj/rhoj). Transformation expansion, nonstoichiometry, oxide and other phases can prevent normalized hydrogen capacity from equaling hydride volume fraction. A front inferred from uptake using this geometry is a model-dependent estimate, not an independently measured front.

### E12 Whole-particle kinetic comparisons

With tau = max(t-tind,0), useful candidates are:

$$
X=1-\exp[-(K\tau)^n],\qquad
1-(1-X)^{1/3}=k_{CV}\tau,
$$

$$
1-\frac23X-(1-X)^{2/3}=k_{CVD}\tau.
$$

These are the JMAK, contracting-volume and product-layer-diffusion forms used in the workflow, with units K and k of s-1. n is dimensionless; another convention uses k times t to power n, changing the units of that k. Reproduce the exact source convention. [2,3,5]

$$
\ln K=\ln K_0-\frac{E_{a,app}}{RT}.
$$

Fit original time-series data over a justified common interval, not only linearized plots. Control pressure driving force and temperature. t90 can be calculated by inverting the fitted curve within its validated range. The CVD coefficient is a lumped geometric/reaction coefficient until its physical mapping to D is derived. JMAK linearity or a fitted exponent alone does not uniquely identify a transport mechanism.

### E13 Thermodynamic curves and defect-induced shifts

For desorption quantities per mol H2:

$$
\ln(f_{eq}/f^{\circ})=-\frac{\Delta H_{des}}{RT}+\frac{\Delta S_{des}}R.
$$

If bVH and aVH are the fitted slope and intercept against 1/T, Delta Hdes = -R bVH and Delta Sdes = R aVH. Persistent branch separation gives branch-specific apparent fits; do not assume their average is the unique equilibrium pressure. [1,5]

Combining equilibrium with E05 gives the **derived** response:

$$
\ln(f_{eq}/f_{eq,ref})=\frac{\delta g_{form}}{RT},\qquad
\Delta H_{des}=\Delta H_{des,ref}-\sum_jA_ju_j,\qquad
\Delta S_{des}=\Delta S_{des,ref}-\sum_jB_ju_j.
$$

The enthalpy/entropy form assumes Aj and Bj are temperature-independent in the fitted range. For an initial PCT sensitivity curve one may shift the reference log fugacity by delta gform/(RT) while retaining its shape and endpoints. This is a **shape-retention hypothesis**, not a complete two-phase free-energy calculation. Diffusion does not appear in the equilibrium expression.

### E14 Diffusion-related pressure lag and hysteresis

For quasisteady one-dimensional dilute transport at fixed geometry:

$$
\Delta\mu_{diff}=\mathcal R_{diff}J_H,\qquad
\mathcal R_{diff}=\frac{RTL}{D_mc_L},\qquad
\Delta\ln f_{diff}=\frac{2J_HL}{D_mc_L}.
$$

The factor two converts per-atomic-H potential to molecular-H2 log fugacity. The approximation uses a representative Dm cL; large gradients require integrating the local resistance or solving E07. Add consistent surface/interface resistances if needed. For positive influx magnitude Jabs and release flux magnitude abs(Jdes):

$$
\ln(f_{abs}/f_{eq})=\frac{W_{abs}+2J_{abs}\mathcal R_{abs}}{RT},\qquad
\ln(f_{eq}/f_{des})=\frac{W_{des}+2|J_{des}|\mathcal R_{des}}{RT}.
$$

Therefore Hhyst = ln(fabs/fdes) is their sum at the same T, hydrogen content and appropriately defined reference state. The resistance equations are **derived linear-response approximations**. Nonnegative Wabs/Wdes are **proposed overdriving thresholds**, not Arrhenius activation energies. They summarize barriers/history effects; [7] only qualitatively supports a coherent-strain contribution and has not been checked quantitatively for MgH2 powder.

At a fixed flux, larger transport resistance requires greater pressure offset. At a fixed hold time, flux also changes, so integrate the history. A diffusion-only loop should shrink as the protocol approaches equilibrium; a persistent loop on laboratory timescales requires barriers or evolving state beyond that account. Do not call an imposed W a measured or independently predicted residual hysteresis.

### E15 Minimum coupled calculation for output families

Let q = ln(f/f°), qeq(a,T,u) be the baseline PCT relation plus E13's correction, and hb = Wb/(RT). A **proposed reduced threshold model** is:

$$
\frac{da}{dt}=\mathcal L\left([q-q_{eq}-h_{abs}]_+
-[q_{eq}-q-h_{des}]_+\right),\qquad [x]_+=\max(x,0),
$$

$$
\mathcal L^{-1}\simeq\tau_{surface}+\tau_{interface}
+C_D\frac{L^2}{D_{app}},\qquad
J_H=\frac{\Delta n_H}{A_s}\frac{da}{dt}.
$$

Lcalligraphic is s-1; CD is a dimensionless calibrated response/geometry factor. Delta nH is the full reversible increment in mol atomic H. This time-scale closure is approximate; local relaxation also depends on the slope of qeq. Surface/interface times here are lumped coefficients and must not be fitted again as independent explicit resistances for the same process without a consistent derivation.

Integrate the recorded f(t) steps, enforce endpoints and update the chosen state inputs. For uptake X = (a-a0)/(af-a0); for release the same endpoint-normalized form has a negative denominator. Defects can change hysteresis through Dapp and, if supported, through free energy or threshold changes. If a threshold response is explored, Wb(u) = max[0, Wb,ref + sum_j wb,j uj] is a further **proposed sensitivity law**, with wb,j in J/mol H2. Its coefficients need calibration.

This route generates internally consistent trend hypotheses with a measured reference PCT curve. It does not replace the spatial concentration profiles and independently validated phase-front calculation in E07-E11. The existing workflow's normalized figures are illustrative controls, not calibrated predictions or completed literature fits.

### E16 Fitting, sensitivity and hypothesis assessment

For observations yi, predictions yhat_i and known standard uncertainties sigma_i:

$$
\chi^2=\sum_i\left(\frac{y_i-\widehat y_i}{\sigma_i}\right)^2,\qquad
r_i=y_i-\widehat y_i.
$$

Without defensible uncertainties, report residuals and a clearly defined unweighted error instead of fabricated weights. Compare the same data interval and account for extra fitted parameters. Report confidence intervals or bootstrap/range estimates and check correlations between parameters. Do not claim four independent defect coefficients when measured descriptors co-vary.

For symmetric input perturbations around the reference:

$$
\frac{\partial y}{\partial u_j}\simeq
\frac{y(u_j=+\Delta u)-y(u_j=-\Delta u)}{2\Delta u}.
$$

Use one-sided or physically bounded perturbations if a negative density would result. Plot sensitivities for Dapp, t90, equilibrium pressure and Hhyst. A trend match establishes consistency under assumptions, not unique microscopic causality.

### E17 Energy implications

$$
Q_{reaction,rev}=n_{H_2,released}\Delta H_{des},\qquad
Q_{sensible}=m\int_{T_i}^{T_f}c_p(T)\,dT.
$$

The first is a reversible reaction heat contribution under the stated molar convention. System heat additionally includes sensible heating, losses and any other defined terms; recoverable heat and auxiliaries need their own system model. Ea is a rate barrier and must not be substituted for the heat required to release H2. Compare energy on a common mol H2 or kg H2 basis. **Thermodynamic accounting** [1,5].

### E18 Strain and mechanics when treated explicitly

$$
\boldsymbol\sigma=\mathbb C:
(\boldsymbol\varepsilon-\boldsymbol\varepsilon^H-\boldsymbol\varepsilon^p),\qquad
\nabla\cdot\boldsymbol\sigma=0,
$$

$$
\psi_{el}=\tfrac12(\boldsymbol\varepsilon-\boldsymbol\varepsilon^H-\boldsymbol\varepsilon^p)
:\mathbb C:(\boldsymbol\varepsilon-\boldsymbol\varepsilon^H-\boldsymbol\varepsilon^p),\qquad
\mu_H=\mu_H^{chem}-\bar V_H\sigma_h.
$$

These are **restricted small-strain elastic/quasistatic relations**, with hydrostatic tension positive in the last expression. Supply stiffness, chemical/transformation eigenstrain, mechanical constraints and a plasticity law if plastic evolution is included. The appropriate thermodynamic potential differs for prescribed strain and applied stress. Do not add the stress contribution twice if it is already included through the free-energy derivative. Transformation expansion can require finite-strain mechanics and transport with material motion. For the minimum sensitivity route, use a clearly defined scalar strain response in E05 instead of claiming this full mechanics problem has been solved. [1,6]


## 7 Feasibility and stopping rules

Classify each proposed calculation before approval: supported by applicable inputs; conditional on explicit additional evidence/assumptions; or not identifiable from the available evidence. Dislocation spacing or density/rate association can be feasible when density is independently available, but a predictive D or rate response additionally requires a justified mechanism relation. Grain-boundary calculations require actual geometry/regime/connectivity and compatible transport properties; imposed film-model settings are not powder calibration.

Do not derive independent dislocation density from milling time or crystallite size alone. Do not equate diffraction microstrain with signed elastic strain. Do not identify D, surface rate, interface rate and transport distance independently from one lumped sorption curve. A fitted JMAK exponent is not unique mechanistic proof. A single-temperature PCT comparison cannot give new enthalpy and entropy values.

## 8 Unbiased comparison with ball milling

Compare at least two measured states with documented conditions. Check particle size/transport length, BET surface area, phase fractions, catalyst chemistry/distribution, activation/cycling and source pressure protocols alongside the chosen defect descriptor. These are alternative explanations and controls; they do not require a four-defect model. If descriptors co-vary or are measured before a different activation state, limit causal conclusions accordingly.

Use consistent with, inconsistent with or not distinguishable as appropriate. No valid defect-specific prediction may be possible with the available data; a clearly demonstrated limit is an acceptable scientific outcome. A sensitivity calculation can illustrate a declared hypothesis but does not repair missing calibration or prove the milling mechanism.

## 9 Completion checklist

- [ ] Complete the input/feasibility package for the narrowed calculation list and document unresolved searches.
- [ ] Obtain C001 approval before material fitting or simulation; retain existing limited approvals.
- [ ] Produce source-compatible measured kinetic comparisons and defensible rate fits.
- [ ] Complete one supported defect/transport analysis, or explicitly establish why a quantitative prediction is not identifiable.
- [ ] Retain relevant stability/morphology/phase controls and assess competing explanations.
- [ ] Package reproducible scientific results, limits and a justified processing/design proposal.

## 10 References and source status

Prioritize the six locally supplied sources below. References [7]-[9] are supplementary and do not supply calibrated coefficients for the project. The detailed workflow records source notation discrepancies that must remain flagged during digitization.

[1] Li Q et al. Thermodynamics and kinetics of hydriding and dehydriding reactions in Mg-based hydrogen storage materials. *Journal of Magnesium and Alloys* 9, 1922-1941 (2021). Local: `Paper Reference/Thermodynamics Calculation.pdf`. Sections 2.1 and 3.1, including Equations 20-21. Relevant local sections read. [DOI](https://doi.org/10.1016/j.jma.2021.10.002).

[2] Huot J, Liang G, Boily S, Van Neste A, Schulz R. Structural study and hydrogen sorption kinetics of ball-milled magnesium hydride. *Journal of Alloys and Compounds* 293-295, 495-500 (1999). Local: `Paper Reference/MgH/1-s2.0-S0925838899004740-main.pdf`. Full local paper read; Table 1 and Figures 3-5 are initial benchmarks. Figure 3 caption/prose pressure discrepancy must be flagged. [DOI](https://doi.org/10.1016/S0925-8388(99)00474-0).

[3] Sabitu ST, Fagbami O, Goudy AJ. Kinetics and modeling study of magnesium hydride with various additives at constant pressure thermodynamic driving forces. *Journal of Alloys and Compounds* 509S, S588-S591 (2011). Local: `Paper Reference/MgH/1-s2.0-S0925838810029373-main.pdf`. Full local paper read. Figure 2 is at 400 degrees C and N = 5; its single-temperature curves do not independently determine Arrhenius activation energy. [DOI](https://doi.org/10.1016/j.jallcom.2010.11.174).

[4] Hamm M, Pundt A. FEM simulation supported evaluation of a hydrogen grain boundary diffusion coefficient in MgH2. *International Journal of Hydrogen Energy* 42, 22530-22537 (2017). Local: `Paper Reference/MgH/hamm2017_copy.pdf`. Full local article-in-press copy read. Equation 3 and geometry/regime restrictions support E10. Do not transfer its film/room-temperature estimates to hot powder or copy the inconsistent ratio inequality in its conclusion. [DOI](https://doi.org/10.1016/j.ijhydene.2017.05.050).

[5] Walker G, editor. *Solid-state hydrogen storage: Materials and chemistry*. Woodhead (2008). Local book in `Paper Reference`. Relevant chapters read: D. Grant, Chapter 13, Sections 13.3-13.7, particularly printed page 372 (PDF page 385) for kinetic model forms; E. MacA. Gray, Chapter 7, Sections 7.2-7.6 for measurement controls. Analytical Fick solutions in E09 are standard mathematical solutions under their stated conditions, not a claim that this book validates their application to every MgH2 experiment.

[6] Pundt A, Wagner S. Hydrogen Interactions with Defects in Materials. *Chemie Ingenieur Technik* 96, 182-191 (2024). Local: `Paper Reference/Defects in Hydrogen Materials.pdf`. Relevant sections read: 5-7 on site energies/traps/transport and 9 on mechanics. Its concepts do not establish MgH2-specific numerical trap or stress coefficients. [DOI](https://doi.org/10.1002/cite.202300235).

[7] Schwarz RB, Khachaturyan AG. Thermodynamics of open two-phase systems with coherent interfaces: Application to metal-hydrogen systems. *Acta Materialia* 54, 313-323 (2006). Publisher abstract checked in the earlier workflow; full equations not read. Used only for qualitative coherence/barrier context, not numerical MgH2 modeling. [DOI](https://doi.org/10.1016/j.actamat.2005.08.044).

[8] Park MS, Janotti A, Van de Walle CG. Formation and migration of charged native point defects in MgH2: First-principles calculations. *Physical Review B* 80, 064102 (2009). **Publisher abstract checked; full text not available through the checked publisher view.** It supports the need to consider charged vacancies/interstitials and phase/chemical-potential conditions. E03's reaction bookkeeping and general mass-action closure are our explicit construction, not equations claimed to have been transcribed from this abstract. Obtain the full paper before using its numerical formation/migration parameters. [Publisher link](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.80.064102).

[9] Grau-Crespo R, Smith KC, Fisher TS, de Leeuw NH, Waghmare UV. Thermodynamics of hydrogen vacancies in MgH2 from first-principles calculations and grand-canonical statistical mechanics. *Physical Review B* 80, 174117 (2009). Public author manuscript: [arXiv PDF](https://arxiv.org/pdf/0910.4331), relevant Section III, Equations 4-6. Its gas/solid statistical treatment supports conditioning vacancy populations on equilibrium; it is a different approximation from an explicit charged-defect/carrier model. Do not combine their energies without reconciling definitions. No numerical coefficients from it have been assigned here. [DOI](https://doi.org/10.1103/PhysRevB.80.174117).
