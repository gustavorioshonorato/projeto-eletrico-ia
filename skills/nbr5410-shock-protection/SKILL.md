---
name: nbr5410-shock-protection
description: Checks shock protection following NBR 5410, with PE, earthing system, disconnection time, fault loop impedance and RCD. Use for socket outlets, motors, wet areas and whenever the cable is long.
---
# Shock protection

Insulation and enclosures take care of live parts. For a housing that became live, what saves you is the PE together with fast disconnection.

## Standard
ABNT NBR 5410:2004 (confirm the current edition), clause 5.1. Automatic disconnection in 5.1.2.2.4, TN system in 5.1.2.2.4.2, 30 mA RCD in 5.1.3.2. The NR-10 updated in 2026 also deals with RCDs, in 10.6.4, in force from June 2027.

## Inputs
- System: TN-S, TN-C, TT or IT. It is in the design of the incoming supply, and the site has to confirm it.
- Uo, phase-to-earth voltage, in V. Size and length of phase and PE.
- Impedance from the source to the panel, or the measured fault level.
- Situation of the location: dry, wet or submerged.

## Step by step
1. Every circuit carries a PE (5.1.2.2.3.6). Check the cable list and the drawing.
2. Limit touch voltage in AC: 50 V in situation 1, 25 V in 2, 12 V in 3.
3. Maximum time in TN with Uo = 220 V: 0.4 s in situation 1 and 0.2 s in situation 2.
4. Fault loop: Zs = Z of the source + Z of the phase + Z of the PE, with the cable hot.
5. Fault: If = Uo/Zs. Require If ≥ the current that trips the protection in the time of step 3.
6. Not enough? Increase the PE, shorten the cable, change the curve or use an RCD.
7. RCD of up to 30 mA where the standard asks for it: wet areas, outdoor sockets and the other cases in 5.1.3.2.
8. In a TT system, count on an RCD. The fault current rarely trips a breaker.

## Calculation: chiller, C16, 4 mm², 12 m, 95/50 mm² feeder of 30 m
- 10 kA source: 0.022 Ω. Feeder, phase plus PE: 0.0206 Ω. Branch, phase plus PE: 0.135 Ω.
- Zs = 0.178 Ω. If = 220/0.178 = 1239 A.
- The C16 trips at 160 A at most. It disconnects in hundredths of a second and meets 0.2 s.
- The same C16 on 4 mm² would only pass the limit at close to 98 m, using 0.8·Uo as margin and ignoring the supply.

## Site traps
- Neutral and PE joined after the main panel. The RCD trips for no reason, or fails to trip when needed.
- An ordinary RCD on a drive. The leakage current has a DC component: the manufacturer says whether it needs type B.
- Several switched-mode supplies add up their leakage and trip the 30 mA RCD. Count the leakage before grouping.
- An immersion heater ages and leaks current into the water. Without PE on the tank, the person closes the circuit.

## Reject if
- A load or metal structure appears without PE.
- The earthing system isn't written on the single-line.
- A wet area has a socket with no RCD.
- The longest cable in the panel has no Zs calculation.

## In the program
- Checks: every load with a field cable reaches the PE net on the drawing, and the PE size follows the phase rule.
- Doesn't check: Zs, disconnection time, RCD, situation of the location and touch voltage. Nor does it notice neutral and PE mixed outside the drawing.
- Do the Zs calculation by hand or create a `Regra` in `minhas/`.

## Needs a person
Measurement of PE continuity, Zs and RCD time, with a calibrated instrument and a professional authorised under NR-10.
