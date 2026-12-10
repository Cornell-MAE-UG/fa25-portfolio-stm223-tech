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




I ultimately settled on the AISI 4340 which gave a passing design at the lowest weight and cost. Ti-6Al-4V deflects the most but costs several times more and is hard to machine. 7075 needs a wide, heavy section. 17-4PH resists corrosion better but costs more. Fatigue is what limits every candidate except M42, which is limited by fracture (its low K_IC caps stress at about 19 ksi, so it can't deflect enough). All of these materials are recyclable, so that wasn't a factor in deciding between these options. While AISI 4340 could require coating depending on the fluids its exposed to, it's cheap cost and high machinability outweighs this.
 
Chosen Dimensions: I picked the second cheapest/lightest of the passing AISI trials, L = 18 in, h = 0.375 in, b = 0.4375 in, over the lighter L = 16 / h = b = 0.375 design because fatigue SF goes from 1.52 to 1.78 and deflection margin from 7% to 16%, for about 0.2 lb more. 

AISI 4340 Properties: E = 29 Msi, ν = 0.33, Yield Strength = 217 ksi, Ultimate Tensile Strength = 260 ksi, K_IC = 71.9 ksi√in, S_f(10^5 cycles, R = -1) = 104 ksi, density = 0.282 lb/in³. All sourced from Granta.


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
 
Load point deflection = 1.1766 in 
Max normal stress = 119.05 ksi
 
![Total deformation](images/design_total_deformation.png)
 
Load point deflection remains above 1, fulfilling the sensitivity requirement. For this design, the max FEM stress isn't required to meet a safety factor. Still, the peak remains below yield, but is slightly too high for the original safety factor of two. However, the peak FEM stress does surpass fatigue strength at 10^5 cycles, likely resulting in poor durability. 
 
 
## Reflection
 
 
**1. Other factors to consider?**
Accuracy and calibration are other key factors I'd consider, both being outside the scope of this project but highly impactful for everyday use. I would also look deeper into the issue of corrosion to determine if a coating would make sense. The material should be able to handle freshwater, but I'm not sure about other fluids that could come into contact with the wrench.
 
**2. What else would I need to know to design, cost and manufacture it?**
I used a very simple cost model based off the wrench's weight and the materials price/lb. In reality, the cost of production would be significantly higher than the cost of its raw materials, and I would definitely need a better understanding of the manufacturing process to say what that real value would be. On top of that, there would likely be many other miscellaneous expenses involved in procuring large amounts of the material and having a facility to produce the wrenches.
 
**3. How would I learn it if my job depended on it?**
I would talk to people who build these devices like machinists and manufacturing engineers. Then I'd the relevant standards (ASTM, ISO) and handbooks (ASM, Machinery's Handbook), and do a deeper dive on industry standards for efficient materials. I would then try to build and test a prototype to expose any errors in my math or reasoning.
 
**4. Why does lifelong learning matter, and how will I do it?**
The last few years have brought software that's reshaped nearly every field in science and engineering, emphasizing the importance of quickly learning how to use new tools. This project was the first time I've used Ansys, and I can easily see it being helpful in a professional context. I think it's very important for me to keep updated on new tools in the field or exciting work that may inspire deeper learning. 
 
## Files
 
- `code/wrench_design.py`: hand calcs and sweep (`python wrench_design.py --plot`)
- `data/passing_designs.csv`: all designs that pass
- `cad/Torque_Wrench`: STEP, Fusion file, dimensioned drawing
- `ansys/TWFinal`: archived project (`.wbpz`)
