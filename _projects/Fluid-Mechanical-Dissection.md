---
layout: project
title: Fluid-Mechanical Dissection of a Two-Stroke String Trimmer
description: Teardown and fluid-mechanics analysis of a gas weed wacker's startup system, carburetor, two-stroke engine, and cooling fan
technologies: [Fluid Mechanics, Turbomachinery, Thermodynamics]
---

## Fluid-Mechanical Analysis Video

[![Fluid-mechanical dissection of a two-stroke weed wacker](http://img.youtube.com/vi/Z_LeZsGc5Gk/0.jpg)](https://www.youtube.com/watch?v=Z_LeZsGc5Gk "Fluid-Mechanical Dissection of a Weed Wacker")

## Dissection Teardown Video

[![Teardown of a two-stroke weed wacker](http://img.youtube.com/vi/rBWH9Ywqpuw/0.jpg)](https://www.youtube.com/watch?v=rBWH9Ywqpuw "Weed Wacker Teardown")

## Project Overview

For our undergraduate fluid machines course, our team of five took apart an old gas-powered two-stroke string trimmer, measured its internal parts, and made a short technical video explaining the mechanics behind how it works. The analysis video was designed to explain how the trimmer's mechanical components function and the governing equations driving those processes.   
We combined measurements from the physical teardown with outside research on typical operating conditions (for example, roughly 10,000–12,500 RPM at full throttle).

The video follows the machine's operation from start to finish:

- **Startup sequence:** the primer bulb, choke, pull cord, and ignition
- **Carburetor:** the venturi and how it draws fuel into the airstream, using Bernoulli's equation and conservation of mass. At about 10,000 RPM we estimated a throat velocity of about 57 m/s and a throat Reynolds number of about 34,500, so the flow is turbulent, which helps mix the fuel and air.
- **Two-stroke engine:** isentropic compression applied to measured cylinder volumes, giving a pressure ratio of about 65:1 across the stroke
- **Cooling fan:** a check of the pump type using specific speed and specific diameter on a Cordier diagram. We got a specific speed of about 0.51, inside the expected 0.2–2 range, so a radial-flow fan is a sensible choice here.

## My Contributions

The project was a team effort. Everyone helped with the teardown and with taking measurements, and each team member was responsible for one section of the script and its analysis.

**What I did:** I wrote and presented the **startup processes** section, which covers how the trimmer goes from sitting still to running on its own. This section explains:

- The **primer bulb** as a manually operated positive-displacement pump. Pressing it pushes air out of the carburetor and fuel lines and pulls fuel in.
- How closing the **choke** creates a large pressure difference that produces a fuel-rich mixture for a cold start.
- How the **pull cord** turns the spool beside the cooling fan, which sits on the same shaft as the crankshaft and piston. It also spins the flywheel magnet past the ignition coil, which produces the voltage that fires the spark plug in time with the cycle.
- How the **throttle** (downstream of the venturi) is held open, the engine warms up, and then the choke is opened so the pressure difference drives a high flow rate through the venturi. That leads into the carburetor section.

My section was mostly qualitative. Its job was to explain the system-level sequence and tie together the components my teammates analyzed in detail with equations.

**What my teammates did:**
-  carburetor analysis (venturi Bernoulli/continuity calculation, diaphragm fuel pump, metering circuits, Reynolds number, throat-diameter sensitivity)
-  two-stroke engine and Otto-cycle analysis (isentropic pressure ratio, ignition timing)
-  cooling fan / radial pump analysis (specific speed and specific diameter, Cordier diagram)
