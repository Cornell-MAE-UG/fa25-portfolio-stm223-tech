---
layout: project
---
# Torque Wrench Design (MAE 3270)
 
Sean McCarey 12/9/2026
 
## Intro
 
I Designed a 3/8 in drive, non-ratcheting, horizontally indicating torque wrench rated for 600 in-lbf (±600 fully reversed, 10^5 cycles). The tool reads torque values based on handle deflections, so I needed a strong material that still had sufficient deflection for a clear reading.
 
Final design: AISI 4340 Q&T, L = 18 in, h = 0.375 in, b = 0.4375 in. FEM deflection 1.17 in at 600 in-lbf (need ≥ 1 in), weight 0.84 lb, material cost $0.75.


 ### Design Requirements
 
Deflection  ≥ 1 inch at 600 in-lbf
Safety Factor ≥ 2 for yield or brittle failure
Safety Factor ≥ 2 for crack growth (Assuming a 0.04 inch crack depth)
Safety Factor ≥ 1.5 against fatigue at 10^5 cycles


Cost, weight, and recyclability were also considered when choosing the material and geometry.


## Initial Calculations
 
For a handle/cantilever clamped at the drive axis, with a lateral load P = T/L at the end:
 
- stress: σ = 6T/(b h²)
- deflection: δ = P L³/(3EI) = 4TL²/(E b h³)
- crack: K_I = F σ √(πa), a = 0.04 in, F = 1.122 (edge crack in bending, shallow-crack value)
- safety factors: X_o = strength/σ, X_K = K_IC/K_I, X_S = S_f(10^5, R = -1)/σ
 
Plugging σ into δ gives δ = (2/3) σ_allow L²/(E h). So the best material is the one with the highest σ_allow/E, where σ_allow is set by whichever of the three safety factors is lowest.
 
I wrote a Python script (`code/wrench_design.py`) that checks any design and sweeps L, h, b over stock sizes. I tested a few different materials in this script: M42 Steel, 17-4PH Stainless, Ti-6Al-4V, Aluminum 7075-T6, and AISI 4340 (Q&T). I stored passing trials in a csv file and plotted deflection vs weight for them.


 
![Passing Trials Plot](images/design_space.png)




I ultimately settled on the AISI 4340 which gave a passing design at the lowest weight and cost. Ti-6Al-4V deflects the most but costs several times more and is hard to machine. 7075 needs a wide, heavy section. 17-4PH resists corrosion better but costs more.Fatigue is what limits every candidate except M42, which is limited by fracture (its low K_IC caps stress at about 19 ksi, so it can't deflect enough).
 
Chosen Dimensions: I picked the second cheapest/lightest of the passing AISI trials, L = 18 in, h = 0.375 in, b = 0.4375 in, over the lighter L = 16 / h = b = 0.375 design because fatigue SF goes from 1.52 to 1.78 and deflection margin from 7% to 16%, for about 0.2 lb more. 

AISI 4340 Properties: E = 29 Msi, ν = 0.33, Yield Strength = 217 ksi, Ultimate Tensile Strength = 260 ksi, K_IC = 71.9 ksi√in, S_f(10^5 cycles, R = -1) = 104 ksi, density = 0.282 lb/in³. Source: Granta.


Resulting Values: δ = 1.162 in , σ = 58.5 ksi , X_o = 3.71 , X_K = 3.09 , X_S = 1.78 , Weight = 0.84 lb , Cost = $0.75 
 
## My design
 
### CAD
 
![CAD With Dimensions](images/cad_render.png)
 
 
### Loads and boundary conditions
 
![BC diagram](images/design_bc_diagram.png)
 
 
- fixed support on the upper 0.4 in of the drive
- force of 33.3 lbf on the end face, in the ±Y direction. That's T/L, so the torque at the drive is 600 in-lbf.
- mesh: global 0.25 in, drive 0.06 in, 4560 nodes
 
### Stress
 
![Normal stress, full length](images/design_normal_stress_full.png)
![Normal stress at the drive](images/design_normal_stress_drive.png)
 
### FEM results
 
| | Hand (script) | FEM | Diff |
|---|---|---|---|
| Load point deflection (in) | 1.162 | {{1.1766 (screenshot, total deformation.)}} | {{ }}% |
| Max normal stress, anywhere (ksi) | 58.5 | {{119.05 (screenshot)}} | {{ }}% |
| Normal stress on handle, away from drive (ksi) | 58.5 | {{ }} | {{ }}% |
| Max von Mises (ksi) | n/a | {{ }} | n/a |
| Sensitivity δ/T (in per in-lbf) | 0.00194 | {{ }} | {{ }}% |
 
![Total deformation](images/design_total_deformation.png)
 
Deflection matches the hand calc to {{ }}%, and the handle stress matches too. The max normal stress is about twice the hand value and sits at the drive junction ({{+119 / -99}} ksi on opposite sides, which is bending in the drive/handle region). Two reasons: the stress concentration at the geometry change, and the singularity at the edge of the fixed support, which isn't physical. {{Mesh refinement: the peak went from {{ }} to {{ }} ksi as nodes went from {{ }} to {{ }}, so it {{is / is not}} converging.}} Per the Nov 24 guidance, the max FEM stress doesn't need to meet a safety factor. Still, the peak is {{ }}% of yield, so there's no static yielding, but compared to the fatigue strength ({{S_F}} ksi) it is {{above / below}}. {{Say what that means for fatigue life: check the stress on the fillet itself, away from the fixed edge.}}
 
| Mesh | Nodes | δ (in) | Max stress (ksi) | Handle stress (ksi) |
|---|---|---|---|---|
| coarse | {{ }} | {{ }} | {{ }} | {{ }} |
| medium | {{ }} | {{ }} | {{ }} | {{ }} |
| fine | {{ }} | {{ }} | {{ }} | {{ }} |
 
### Weight, cost, etc.
 
- weight: {{ }} lb (hand) / {{ }} lb (Ansys mass). Handle plus drive, no grip extension.
- material cost: ${{ }} at ${{ }}/lb
- recyclable: {{ }}
- machinability: {{ }} sfm ({{tooling basis}})
- fresh-water corrosion: {{ }}. {{Plating or coating would be needed.}}
 
 
## Reflection
 
 
**1. Other factors for a wrench I'd actually sell?**
Accuracy and calibration come first. Real torque wrenches have to meet a standard (e.g., ISO 6789) for accuracy and repeatability, and need recalibrating over time. Beyond that: how easy the scale is to read, grip comfort, overload protection, and what happens at failure (a cracked handle in a user's hand is a safety issue, so the failure mode matters). Steel like 4340 also needs a corrosion coating. Cost depends on machining time and heat treatment, not just material price. Then there are packaging, branding, and recycling at end of life.
 
**2. What else would I need to know to design, cost and manufacture it?**
Real fatigue behavior, since Granta gives smooth-specimen data and a real part has a machined surface, the fillet, and the stress concentration at the drive. Heat treatment and its distortion, manufacturing processes (forging vs machining), tolerancing, and how the indicator and scale are built and calibrated. Also design-for-manufacturing, cost estimating at volume, and human factors for the grip.
 
**3. How would I learn it if my job depended on it?**
Talk to people who build these: machinists, a manufacturing engineer, a metrologist or calibration lab. Read the relevant standards (ASTM, ISO) and handbooks (ASM, Machinery's Handbook). Take apart commercial wrenches, check patents, and read supplier datasheets. Then build and test a prototype, including a fatigue test, because testing exposes what calculations miss.
 
**4. Why does lifelong learning matter, and how will I do it?**
Materials, standards, and software tools keep changing, and every new product forces you to learn a field you didn't study. This project is an example: I used hand calcs, Granta, Fusion and Ansys, and each one required learning along the way.
 
## Files
 
- `code/wrench_design.py`: hand calcs and sweep (`python wrench_design.py --plot`)
- `data/passing_designs.csv`: all designs that pass
- `cad/Torque_Wrench`: STEP, Fusion file, dimensioned drawing
- `ansys/TWFinal`: archived project (`.wbpz`)
