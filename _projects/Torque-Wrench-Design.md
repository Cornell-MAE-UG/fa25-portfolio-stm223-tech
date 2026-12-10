# Torque Wrench Design: Analysis, CAD and FEM

**MAE 3270, Fall 2026, Last HW (Design Project)**
**Author:** {{YOUR_NAME}}  |  **Worked with:** {{PARTNER_NAME or "worked individually"}}
**Date:** {{DATE}}

> **How to use this template**
> - Replace every `{{PLACEHOLDER}}`. Delete every `> TODO` note when done.
> - Values pre-filled with a note "(script)" came from `wrench_design.py` for the L = 18 / h = 0.375 / b = 0.4375 AISI 4340 design. Confirm them against your final numbers.
> - Image paths assume an `images/` folder next to this file. Suggested names are given with each placeholder.

---

## Contents
1. [Overview](#1-overview)
2. [Design approach (hand calculations)](#2-design-approach-hand-calculations)
3. [Baseline design](#3-baseline-design)
4. [My design](#4-my-design)
5. [Reflection](#5-reflection)
6. [Files and reproducibility](#6-files-and-reproducibility)
7. [References](#7-references)

---

## 1. Overview

{{1 to 3 sentences: what the project is. A non-ratcheting, 3/8 in drive, horizontally indicating torque wrench rated for 600 in-lbf. The torque is read from the deflection of the handle.}}

![Schematic of torque wrench](images/wrench_schematic.png)
> TODO: Optional. Use Figure 2 from the assignment, or a render of your own CAD.

### Requirements

| Requirement | Target | Source of check |
|---|---|---|
| Rated torque | 600 in-lbf, fully reversed (±600) for 10^5 cycles | Assignment |
| Load point deflection at 600 in-lbf | ≥ 1.0 in (maximize for sensitivity) | Hand calc + FEM |
| Strength safety factor (X_o) | ≥ 2 | Hand calc (yield for ductile, ultimate for brittle) |
| Crack growth safety factor (X_K) | ≥ 2, for an assumed 0.04 in crack | Hand calc (Dowling Fig. 8.13a, edge crack in bending) |
| Fatigue stress safety factor (X_S) | ≥ 1.5 at 10^5 cycles | Hand calc (Granta fatigue strength, R = -1) |
| Other | Low cost, machinable, recyclable, corrosion resistant, light | Granta |

### Summary of results

| Quantity | Baseline (M42) | My design ({{MATERIAL}}) | Requirement |
|---|---|---|---|
| Load point deflection (in), FEM | {{BASE_DELTA_FEM}} | {{DELTA_FEM}} | ≥ 1.0 |
| Max normal stress (ksi), FEM | {{BASE_SIGMA_FEM}} | {{SIGMA_FEM}} | n/a |
| Strength / Crack / Fatigue SF (hand) | 10.4 / 1.06 / 4.22 | 3.71 / 3.09 / 1.78 (script) | ≥ 2 / ≥ 2 / ≥ 1.5 |
| Weight (lb) | {{BASE_WEIGHT}} | {{WEIGHT}} | n/a |
| Material cost (USD) | {{BASE_COST}} | {{COST}} | n/a |

---

## 2. Design approach (hand calculations)

### 2.1 Model

The handle is modeled as a cantilever, clamped at the drive axis and loaded laterally at a distance L.

| Quantity | Equation |
|---|---|
| Load at the handle end | P = T / L |
| Max bending stress | σ = 6T / (b h²) |
| Load point deflection | δ = P L³ / (3 E I) = 4 T L² / (E b h³) |
| Stress intensity, edge crack | K_I = F σ √(π a), with a = 0.04 in |
| Safety factors | X_o = S / σ,  X_K = K_IC / K_I,  X_S = S_f(10^5) / σ |

where h is the width of the handle in the plane of bending, b is the thickness, and S is yield (ductile) or ultimate (brittle) strength.

Deflection can be written in terms of the allowable stress:

δ = (2/3) · σ_allow · L² / (E h)

so a material with high σ_allow / E gives a more sensitive wrench.

{{1 to 2 sentences on assumptions: small deflection, load at distance L from the drive axis, uniform rectangular section, crack at the point of highest stress.}}

### 2.2 Script check against the baseline

The script `code/wrench_design.py` reproduces the assignment's sample output (L = 16 in, h = 0.45 in, b = 0.5 in, M42).

| Output | Assignment | Script |
|---|---|---|
| Deflection (in) | 0.421 | {{ }} |
| Max normal stress (ksi) | 35.56 | {{ }} |
| X_o / X_K / X_S | 10.4 / 1.06 / 4.22 | {{ }} |
| Weight (lb) / cost (USD) | 1.04 / 6.26 | {{ }} |

> TODO: Mention that X_K = 1.06 uses F = 1.122 (shallow-crack limit). The Dowling polynomial at a/h gives F ≈ {{F_DOWLING}} and X_K ≈ {{XK_DOWLING}}.

### 2.3 Material selection

| Material | E (Msi) | Yield (ksi) | K_IC (ksi√in) | Fatigue strength, 10^5 cycles (ksi) | σ_allow (ksi) | Governing limit | Cost ($/lb) | Machinability | Fresh-water corrosion | Recyclable |
|---|---|---|---|---|---|---|---|---|---|---|
| M42 (baseline) | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | Fracture | {{ }} | {{ }} | {{ }} | {{ }} |
| 17-4PH | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} |
| Ti-6Al-4V | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} |
| 7075-T6 | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} |
| **AISI 4340 (chosen)** | {{ }} | {{ }} | {{ }} | {{ }} | {{ }} | Fatigue | {{ }} | {{ }} | {{ }} | {{ }} |

> TODO: Note the source (Granta) and the heat treatment or condition for each material. Machinability in Granta is given in sfm. State the tooling basis if listed.

**Rationale for choosing {{MATERIAL}}:** {{Why. Lowest cost and weight among passing designs, fatigue is the limit so what matters is fatigue strength relative to E, trade-offs against 17-4PH (corrosion) and Ti-6Al-4V (cost, machinability).}}

### 2.4 Design sweep and final dimensions

Sweep: L = {{12 to 20}} in, h in 1/32 in steps, b in 1/16 in steps. Constraints I added: hand force P ≤ {{50}} lbf and b/h ≤ {{4}}. The drive is 0.375 in wide, so h ≥ 0.375 in was used for a plain bar.

![Design space: deflection vs weight](images/design_space.png)
> TODO: `design_space.png` is produced by `python wrench_design.py --plot`.

| Parameter | Value |
|---|---|
| L (drive axis to load point) | 18 in |
| h (width) | 0.375 in |
| b (thickness) | 0.4375 in |
| Load P = T / L at 600 in-lbf | 33.3 lbf |
| Fillet radius at drive | {{R_FILLET}} in |

{{Why this design and not the L = 16 / h = b = 0.375 design: it had a fatigue SF of 1.52 vs 1.78 and a deflection margin of 7% vs 16%. Cost: {{WEIGHT_DIFF}} lb heavier.}}

---

## 3. Baseline design

Dimensions: L = {{ }} in, h = {{ }} in, b = {{ }} in. Material: M42 steel (E = 32 Msi, ν = 0.29). Applied load: T = 600 in-lbf, which is a lateral force of F = T / L = {{ }} lbf.

### 3.1 Results

#### 3.1.1 Hand calculation

| Quantity | Value |
|---|---|
| Max normal stress (ksi) | {{ }} |
| Load point deflection (in) | {{ }} |

#### 3.1.2 FEM

| Quantity | Value |
|---|---|
| Max normal stress, anywhere (ksi) | {{ }} |
| Normal stress on handle, away from the drive (ksi) | {{ }} |
| Load point deflection (in) | {{ }} |
| Nodes / elements | {{ }} / {{ }} |
| Element size (global / drive) | {{0.25}} in / {{0.06}} in |

![Baseline: normal stress contour](images/baseline_normal_stress.png)
![Baseline: directional deformation](images/baseline_deformation.png)

#### 3.1.3 Comparison

| Quantity | Hand | FEM | Difference (%) |
|---|---|---|---|
| Max normal stress (ksi) | {{ }} | {{ }} | {{ }} |
| Handle stress away from drive (ksi) | {{ }} | {{ }} | {{ }} |
| Load point deflection (in) | {{ }} | {{ }} | {{ }} |

### 3.2 Questions

**1. How do the FEM and hand calculated maximum normal stresses compare? If they differ significantly, why?**

{{Answer. Points to consider: the FEM max "anywhere" occurs at the drive-to-handle junction, which beam theory does not model. Stress concentration at the sharp corner, a stress singularity at the edge of the fixed region, which keeps growing with mesh refinement, and 3D effects at the clamp. Away from the junction the FEM matches 6T / (b h²) to within {{ }}%.}}

**2. How do the FEM and hand calculated displacements compare? If they differ, why?**

{{Answer. Points to consider: the drive and clamp are not perfectly rigid, so the root can rotate. The load is spread over the end face rather than a point. Shear deformation is small for a slender handle. The hand calc assumes small deflection.}}

---

## 4. My design

### 4.1 Results

#### 4.1.1 CAD model

![CAD render](images/cad_render.png)
![CAD dimensioned drawing](images/cad_drawing.png)
> TODO: The drawing must show all key dimensions: L, h, b, drive size (0.375 in square), drive height, setback behind the drive, and fillet radius.

| Dimension | Value |
|---|---|
| L (drive axis to load end) | 18 in |
| h (width) | 0.375 in |
| b (thickness) | 0.4375 in |
| Drive | 0.375 in square, {{DRIVE_HEIGHT}} in tall |
| Setback behind drive axis | {{ }} in |
| Fillet radius, drive to handle | {{ }} in |

Software: Autodesk Fusion. Exported as STEP and analyzed in Ansys 2026 R1.

#### 4.1.2 Material

**{{MATERIAL}}** ({{condition, e.g. quenched and tempered}})

| Property | Value | Source |
|---|---|---|
| Young's modulus E | {{ }} Msi | Granta |
| Poisson's ratio ν | {{ }} | Granta |
| Yield strength | {{ }} ksi | Granta |
| Ultimate strength | {{ }} ksi | Granta |
| Fracture toughness K_IC | {{ }} ksi√in | Granta |
| Fatigue strength, 10^5 cycles, R = -1 | {{ }} ksi | Granta |
| Density | {{ }} lb/in³ | Granta |

#### 4.1.3 Loads and boundary conditions

![Loads and boundary conditions](images/design_bc_diagram.png)
> TODO: Screenshot of the Ansys model showing the Fixed Support and the Force. Annotate with the force value and direction, the fixed faces, and the axes. Note that the CAD axes differ from the assignment's sketch.

| Item | Setting |
|---|---|
| Analysis | Static structural, linear (large deflection off) |
| Fixed support | {{faces: upper 0.4 in of the drive}} |
| Load | Force of P = {{33.3}} lbf on the handle end face, in the {{±Y}} direction |
| Equivalent torque | T = P × L = {{600}} in-lbf |
| Mesh | Global {{0.25}} in, drive {{0.06}} in, fillet face {{ }} in, method {{Multizone / other}} |
| Nodes / elements | {{ }} / {{ }} |
| Units | in, lbm, lbf |

#### 4.1.4 Normal stress contour

![Normal stress, full length](images/design_normal_stress_full.png)
> TODO: Use one of the two full-length contour screenshots (Normal Stress, X axis).

![Normal stress, close-up at the drive](images/design_normal_stress_drive.png)
> TODO: Use the zoomed screenshot of the drive-to-handle junction. Mark where the max and min occur.

#### 4.1.5 FEM results summary

| Quantity | Value |
|---|---|
| Max normal stress, anywhere (psi) | {{ }} |
| Location of max | {{e.g. fixed-support edge / fillet / handle}} |
| Normal stress on the handle, away from the junction (psi) | {{ }} |
| Equivalent (von Mises) stress, max (psi) | {{ }} |
| Load point deflection (in) | {{ }} |
| Sensitivity δ / T (in per in-lbf) | {{ }} |
| Reaction force vs applied load (lbf) | {{ }} vs {{ }} |

![Total deformation](images/design_total_deformation.png)
> TODO: Use the total deformation screenshot, or a Directional Deformation plot. State the deformation scale factor.

**Hand vs FEM:**

| Quantity | Hand (script) | FEM | Difference (%) |
|---|---|---|---|
| Load point deflection (in) | 1.162 | {{ }} | {{ }} |
| Handle normal stress (ksi) | 58.5 | {{ }} | {{ }} |
| Strength SF, X_o | 3.71 | {{ }} | {{ }} |

> TODO: The FEM peak stress at the junction is higher than the beam-theory stress. The Nov 24 guidance says the max stress in the FEM does not need to meet a safety factor. Say that here and explain the cause of the peak.

**Mesh convergence:**

| Mesh | Nodes | δ (in) | Max stress (ksi) | Handle stress (ksi) |
|---|---|---|---|---|
| Coarse | {{ }} | {{ }} | {{ }} | {{ }} |
| Medium | {{ }} | {{ }} | {{ }} | {{ }} |
| Fine | {{ }} | {{ }} | {{ }} | {{ }} |

{{1 to 2 sentences: deflection converges to within {{ }}%. The peak stress at {{location}} {{does / does not}} converge because {{singularity / fillet resolved}}.}}

#### 4.1.6 Weight, cost, and material considerations

| Item | Value |
|---|---|
| Weight (lb) | {{ }} (hand) / {{ }} (Ansys mass) |
| Material cost (USD) | {{ }} |
| Recyclability | {{ }} |
| Machinability | {{ }} sfm ({{tooling basis}}) |
| Fresh-water corrosion resistance | {{ }} |
| Notes | {{e.g. needs plating or coating, grip extension not included}} |

#### 4.1.7 Requirements check

| Requirement | Target | Hand | FEM | Met? |
|---|---|---|---|---|
| Load point deflection | ≥ 1 in | 1.162 (script) | {{ }} | {{ }} |
| Strength SF | ≥ 2 | 3.71 (script) | {{ }} | {{ }} |
| Crack growth SF | ≥ 2 | 3.09 (script) | n/a | {{ }} |
| Fatigue SF | ≥ 1.5 | 1.78 (script) | n/a | {{ }} |

### 4.2 Design iterations (optional)

| Iteration | Change | Result |
|---|---|---|
| 1 | {{ }} | {{ }} |
| 2 | {{ }} | {{ }} |

---

## 5. Reflection

**1. What other environmental, economic, safety or aesthetic factors would you consider in a design that you were going to manufacture and sell?**

{{A few lines.}}

**2. What additional information, knowledge and skills would you need to acquire to fully design, cost and manufacture such a torque wrench?**

{{A few lines.}}

**3. Beyond Google searching and AI queries, and if your job depended on it, how would you go about acquiring the requisite knowledge and skills and where might you find needed information?**

{{A few lines.}}

**4. Why is lifelong learning essential for engineers? How do you envision yourself approaching continuous learning throughout your career?**

{{A few lines.}}

---

## 6. Files and reproducibility

```
torque-wrench-design/
├── README.md
├── code/
│   └── wrench_design.py        # hand calculations and design sweep
├── cad/
│   ├── wrench.step
│   ├── wrench.f3d
│   └── wrench_drawing.pdf
├── ansys/
│   └── {{project}}.wbpz
├── data/
│   └── passing_designs.csv
└── images/
```

To reproduce the hand calculations:

```
pip install matplotlib
python code/wrench_design.py --plot
python code/wrench_design.py --check 4340 18 0.375 0.4375
```

---

## 7. References

- Dowling, *Mechanical Behavior of Materials*, Fig. 8.13a (edge crack in a beam in bending).
- Ansys Granta material database (properties for each material above).
- MAE 3270 Last HW handout and Nov 24 Ansys lecture slides.
- {{Any other sources}}
