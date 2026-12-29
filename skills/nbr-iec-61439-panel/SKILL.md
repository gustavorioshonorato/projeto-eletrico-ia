---
name: nbr-iec-61439-panel
description: Checks the panel design as an NBR IEC 61439 assembly, with temperature rise, short circuit, IP, insulation and routine verification. Use when closing the mounting plate, choosing a fan or writing a specification for the panel builder.
---
# Panel to NBR IEC 61439

A certified breaker inside a certified box doesn't make a certified panel. The standard looks at the finished assembly.

## Standard
ABNT NBR IEC 61439-1:2016 (general rules) and 61439-2:2016 (power assemblies), based on IEC edition 2. IEC has already published 61439-1:2020, edition 3. Write in the specification which one the client wants. The old NBR IEC 60439-1 is no longer a reference.

## Inputs
- InA (assembly current), fault level at the point and its duration, voltage and frequency.
- List of devices with losses in W, from the catalogue.
- Enclosure dimensions, position (wall, free-standing, side by side), material, IP.
- Maximum temperature outside the panel and limit of the most sensitive device.

## Step by step
1. Divide the tasks. The original manufacturer does the design verification; the builder follows its manual and does the routine verification.
2. Add the losses in W. Include cable, busbar and power supply.
3. Effective area Ae: sum of the faces weighted by position. Wall-mounted panel: Ae = 1.4·W·D + 1.8·H·(W + D), dimensions in m.
4. Temperature without ventilation: Ti = Ta + P/(k·Ae). For painted steel, k is close to 5.5 W/m²K.
5. Over the limit? Air flow: Q = 3.1·(P − k·Ae·ΔT)/ΔT, in m³/h. Allow for a dirty filter.
6. Short circuit: compare the fault level with the assembly's withstand value. The standard waives testing in some cases of low fault level or limiting protection: read the exact condition before using it.
7. Rated diversity factor (RDF): declare it. It is not the plant's demand factor.
8. Form of separation: declare it, from 1 to 4. Form 1 switches everything off to work on one circuit.
9. Label with manufacturer, standard, InA, Un, fault rating and traceability.

## Calculation: brewery panel, 1200 × 1900 × 420 mm
- Losses added on the sheet: 924 W. Drives, 308 W. Solid-state relays, 301 W.
- Ae = 1.4 × 1.2 × 0.42 + 1.8 × 1.9 × 1.62 = 6.25 m².
- With no fan, 40 °C outside: 40 + 924/(5.5 × 6.25) = 66.9 °C. Not acceptable for a drive or PLC.
- To stay at 50 °C: 3.1 × (924 − 344)/10 = 180 m³/h. The 230 m³/h fan brings it to 48.5 °C.

## Site traps
- A fan at the top blowing inwards fights convection. Inlet at the bottom, outlet at the top.
- A drive touching its neighbour, without the clearance in the manual.
- A new hole in the roof after delivery. The IP rating ended there.
- Neighbouring breakers at full load heat each other. The value on the label is for a device on its own.

## Reject if
- The sheet declares the standard and doesn't give InA, fault rating, IP and form.
- There is no heat calculation, or the loss was "estimated" with no catalogue.
- The panel mixes parts from several systems and nobody takes on the design verification.
- The air outlet is behind a duct or document holder.

## In the program
- Checks: a typed temperature factor on the breaker, whether the plate's tags are in the bill of materials and the Icu of each breaker against the fault current reaching the panel.
- Doesn't check: heat, withstand of the assembly, RDF, form, creepage distance and IP.
- In the example, the heat calculation lives in the panel sheet and stops if the fan's air flow is lower than needed.

## Needs a person
Design verification with the system manufacturer. Routine at the builder: inspection, torque, insulation, functional test and signed report.
