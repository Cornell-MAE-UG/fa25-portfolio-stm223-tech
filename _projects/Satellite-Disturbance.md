---
layout: project
---
# Earth-Pointing Satellite: Pointing Requirements and Disturbance Modeling
 
**MAE 3260 Group Project: Modelling of Satellites**
 
## Overview
 
Our group studied the attitude motion and solar-panel vibration of an Earth-pointing satellite with flexible solar arrays in low Earth orbit, using a single-axis model. My part was to define what "good pointing" means for the mission, model the environmental disturbance torques, and test the design against those requirements.
 
**System:** 500 km circular orbit, bus inertia 120 kg·m², array inertia 30 kg·m², array natural frequency 4 rad/s, damping ratio 0.01
 
## Design Requirements
 
These targets are assumed design values, each chosen so it can be checked in simulation.
 
| # | Requirement | Target |
|---|---|---|
| R1 | Pointing accuracy | Peak error ≤ 0.1° (about 0.87 km on the ground) |
| R2 | Pointing stability | ≤ 0.001° peak-to-peak in any 1 s window |
| R3 | Retargeting (5° step) | Overshoot ≤ 10%, 2% settling ≤ 60 s |
| R4 | Structural margin | Array-mode damping ≥ open-loop value (0.011) |
 
## Disturbance Model
 
I modeled three pitch-axis torques:
 
| Source | Torque (N·m) | Behavior |
|---|---|---|
| Gravity gradient | 7.4×10⁻⁶ bias, plus a small angle-dependent term | Nearly constant |
| Aerodynamic drag | 1.8×10⁻⁵ | Constant (assumed constant altitude and density) |
| Solar radiation pressure | 6.6×10⁻⁶ | On in sunlight, off in eclipse (37.8% of each 94.6 min orbit) |
 
Combined, the disturbance averages 2.9×10⁻⁵ N·m and peaks at 3.2×10⁻⁵ N·m. Drag is the largest contributor.
 
## Results
 
I simulated three orbits, first open loop and then with a PD controller (Kp = 18 N·m/rad, Kd = 73 N·m·s/rad). Closed-loop disturbance metrics exclude the first 600 s.
 
| Case | Metric | Result | Status |
|---|---|---|---|
| Open loop | Time to exceed 0.1° (R1) | 129 s | ❌ Fails |
| Open loop | Error after one orbit (R1) | 189° | ❌ Fails |
| PD control | Peak pointing error (R1) | 1×10⁻⁴° | ✅ Meets |
| PD control | Worst 1 s peak-to-peak (R2) | 3.3×10⁻⁶° | ✅ Meets |
| PD control | 5° step overshoot / settling (R3) | 4.5% / 17.2 s | ✅ Meets |
| PD control | Array-mode damping (R4) | 0.025 | ✅ Meets |
 
## Takeaways
 
- Very small torques still cause large drift without feedback, so active control is necessary.
- The PD controller meets all four requirements, some by a wide margin.
- If tighter accuracy were needed, adding integral action would be a possible next step.
