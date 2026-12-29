---
name: nbr5410-earthing-bonding
description: Designs the earth bar, main equipotential bonding, PE and connection of exposed parts following NBR 5410. Use for the earthing sheet, the panel PE bar and when there is lightning protection, a cable tray or a metal tank.
---
# Earthing and equipotential bonding

A rod in the ground doesn't trip a breaker in a TN system. What trips it is a continuous PE that is thick enough. Bonding deals with the voltage difference between nearby exposed parts.

## Standard
ABNT NBR 5410:2004 (confirm the current edition), clause 6.4. Main equipotential bonding in 6.4.2.1, PE in 6.4.3, sizes of the main conductor in 6.4.4.1.1. Lightning protection in ABNT NBR 5419-3:2026.

## Inputs
- Earthing system and the point where neutral and PE separate.
- Phase sizes, fault level and tripping time of the protection.
- Existing electrode: ring, foundation reinforcement, rods. Ask for the report.
- Exposed and extraneous parts: tanks, piping, structure, cable tray, walkway.

## Step by step
1. Place the main earthing terminal (BEP) near the incoming supply.
2. Connect to it: electrode, incoming PE, neutral according to the system, structure, metal pipes and lightning protection.
3. PE from the phase size: up to 16 mm², equal; from 16 to 35, 16 mm²; above that, half.
4. PE by calculation, when the criterion above gets expensive or tight: S = √(I²·t)/k.
5. Main bonding conductor: half of the largest PE, with a minimum of 6 mm² in copper and a usual limit of 25 mm².
6. One terminal per conductor on the bar. Keep 20 % of the holes spare.
7. Cable tray: continuity at every joint and connection at both ends.
8. Instrument earth: the screen goes to the bar at one end only, with a short connection. It doesn't replace the PE of the housing.
9. Number the holes of the bar and repeat the number in the cable list.

## Calculation: PE of the brewery feeder
- Phase of 95 mm². Half gives 47.5, so 50 mm².
- By calculation: 10 kA for 0.1 s with k = 115. S = √(10000² × 0.1)/115 = 27.5 mm². The 50 mm² is enough.
- Resistance expected in the test, copper at 20 °C: 16 mm² PE with 9 m, 10 mΩ. 2.5 mm² PE with 14 m, 100 mΩ.
- Read the test against that value. A single limit for every cable approves a short cable with a bad contact.

## Site traps
- A separate "electronic earth" with its own rod. In a lightning strike the two earths are at different voltages and burn the communication card.
- Piping, flexible conduit and clamps used as PE. Clause 6.4.3.2.3 lists what isn't allowed.
- Paint between the mounting plate and the bar. Require a contact washer or scraping.
- A panel door with buttons and HMI and no earth braid.
- Neutral connected to PE at a second point. The return current flows through the structure.

## Reject if
- The sheet shows only rods and "R ≤ 10 Ω", with no BEP and no PE.
- Two connections share the same screw on the bar.
- There is lightning protection and it doesn't reach the BEP.
- The bar drawn has fewer holes than the cable list needs.

## In the program
- Checks: each load with a field cable reaches the PE net on the drawing. Calculates the PE from the phase size.
- Doesn't check: BEP, electrode, adiabatic calculation, cable tray, door, repeated hole on the bar and screen braid.

## Needs a person
Measurement of electrode resistance, PE continuity and the lightning protection report by a qualified professional. Soil resistivity only comes from measuring on site.
