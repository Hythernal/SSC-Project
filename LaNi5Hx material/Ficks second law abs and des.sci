
clc;
clear;

// ===============================================
// FICKIAN HYDROGEN ABSORPTION AND DESORPTION
// LaNi5Hx - First and tenth hydrogenation cycles
// Experimental data: Millet et al. (2008)
// ===============================================


// STEP 1. DEFINE THE PHYSICAL PARAMETERS

// Gas constant (J/mol K)
R = 8.314;

// Activation energy (J/mol)
// The same activation energy is assumed for
// absorption and desorption.
Ea = 86830;

// Reference and simulation temperatures (K)
Tref = 298;
T = 316;

// Particle radius (m)
// Particle fragmentation reduces the radius
// during hydrogen cycling.
L1 = 50e-6;
L10 = 5e-6;


// STEP 2. DEFINE THE DIFFUSION COEFFICIENTS

// Effective diffusion coefficients at 298 K (m2/s)
// Approximately extracted from Millet et al. (2008).

// Absorption
Dabs1_ref = 6.00e-13;
Dabs10_ref = 4.00e-15;

// Desorption
Ddes1_ref = 3.42e-13;
Ddes10_ref = 3.68e-15;


// STEP 3. APPLY THE ARRHENIUS EQUATION

// Calculate the temperature correction factor.
factor = exp((Ea/R)*(1/Tref-1/T));

// Calculate absorption diffusivities at 316 K.
Dabs1 = Dabs1_ref*factor;
Dabs10 = Dabs10_ref*factor;

// Calculate desorption diffusivities at 316 K.
Ddes1 = Ddes1_ref*factor;
Ddes10 = Ddes10_ref*factor;


// STEP 4. DEFINE THE SIMULATION PARAMETERS

// Time vector: from 0 to 2000 seconds,
// with a time step of 0.1 seconds.
t = 0:0.1:2000;

// Number of terms in the infinite series.
// The series is approximated using 500 terms.
N = 500;


// STEP 5. IMPLEMENT FICK'S SECOND LAW

// Define a function to calculate the normalized
// hydrogen fraction for spherical particles.
//
// Model assumptions:
// - Spherical particle geometry.
// - Constant effective diffusion coefficient.
// - Uniform initial hydrogen concentration.
// - Constant surface hydrogen concentration.

function F = fick_model(t,D,L,N)

    // Initialize the summation.
    S = zeros(1,length(t));

    // Calculate and accumulate each term
    // of the analytical solution.
    for m = 1:N

        S = S + (1/m^2)*exp(-m^2*%pi^2*D*t/L^2);

    end

    // Calculate the normalized hydrogen fraction.
    F = 1-(6/%pi^2)*S;

    // Apply the exact initial condition.
    F(1) = 0;

endfunction


// STEP 6. CALCULATE THE HYDROGEN FRACTIONS

// The same analytical solution is used for
// absorption and desorption.
//
// For absorption, F represents hydrogen uptake.
// For desorption, F represents hydrogen release.

// Absorption curves
Fabs1 = fick_model(t,Dabs1,L1,N);
Fabs10 = fick_model(t,Dabs10,L10,N);

// Desorption curves
Fdes1 = fick_model(t,Ddes1,L1,N);
Fdes10 = fick_model(t,Ddes10,L10,N);


// STEP 7. PLOT THE ABSORPTION CURVES

// Open and clear the first figure.
scf(1);
clf();

// Plot the first and tenth cycles.
plot(t,Fabs1,"b");
plot(t,Fabs10,"r");

// Define the axis labels and title.
xlabel("Time (s)");
ylabel("Fractional hydrogen uptake, F(t)");
title("Fickian Hydrogen Absorption in LaNi5 at "+string(T)+" K");

// Add the legend.
legend(["First cycle";"Tenth cycle"],4);

// Remove gridlines and set a white background.
a = gca();
a.grid = [-1 -1 -1];
a.background = color("white");

// Define the axis limits.
a.data_bounds = [0,0;400,1];
a.tight_limits = "on";

f = gcf();
f.background = color("white");


// STEP 8. PLOT THE DESORPTION CURVES

// Open and clear the second figure.
scf(2);
clf();

// Plot the first and tenth cycles.
plot(t,Fdes1,"b");
plot(t,Fdes10,"r");

// Define the axis labels and title.
xlabel("Time (s)");
ylabel("Fractional hydrogen release, F(t)");
title("Fickian Hydrogen Desorption in LaNi5 at "+string(T)+" K");

// Add the legend.
legend(["First cycle";"Tenth cycle"],4);

// Remove gridlines and set a white background.
a = gca();
a.grid = [-1 -1 -1];
a.background = color("white");

// Define the axis limits.
a.data_bounds = [0,0;400,1];
a.tight_limits = "on";

f = gcf();
f.background = color("white");



// STEP 9. CALCULATE CHARACTERISTIC SORPTION TIMES

// Define a function to calculate the time required
// to reach a specific hydrogen fraction.

function tx = characteristic_time(t,F,target)

    // Find the first point that reaches the target.
    i = find(F >= target,1);

    // Check whether the target has been reached.
    if isempty(i) then

        tx = %nan;

    elseif i == 1 then

        tx = t(1);

    else

        // Perform linear interpolation between
        // the two points surrounding the target.

        tx = t(i-1)+(target-F(i-1))*(t(i)-t(i-1))/(F(i)-F(i-1));

    end

endfunction


// Absorption - First cycle
t50_abs1 = characteristic_time(t,Fabs1,0.5);
t90_abs1 = characteristic_time(t,Fabs1,0.9);

// Absorption - Tenth cycle
t50_abs10 = characteristic_time(t,Fabs10,0.5);
t90_abs10 = characteristic_time(t,Fabs10,0.9);

// Desorption - First cycle
t50_des1 = characteristic_time(t,Fdes1,0.5);
t90_des1 = characteristic_time(t,Fdes1,0.9);

// Desorption - Tenth cycle
t50_des10 = characteristic_time(t,Fdes10,0.5);
t90_des10 = characteristic_time(t,Fdes10,0.9);

// STEP 10. DISPLAY THE RESULTS

// Display the characteristic absorption times.
disp("ABSORPTION - FIRST CYCLE");
disp(t50_abs1, "t50 (s) =");
disp(t90_abs1, "t90 (s) =");

disp("ABSORPTION - TENTH CYCLE");
disp(t50_abs10, "t50 (s) =");
disp(t90_abs10, "t90 (s) =");

// Display the characteristic desorption times.
disp("DESORPTION - FIRST CYCLE");
disp(t50_des1, "t50 (s) =");
disp(t90_des1, "t90 (s) =");

disp("DESORPTION - TENTH CYCLE");
disp(t50_des10, "t50 (s) =");
disp(t90_des10, "t90 (s) =");
