---
name: nbr5410-conductor-sizing
description: Chooses phase, neutral and PE sizes following NBR 5410, with corrected ampacity, voltage drop and minimum size. Use when defining or checking any low-voltage cable, or when length, grouping or temperature changes.
---
# Conductor sizing following NBR 5410

The cable meets six criteria and keeps the largest size among them (6.2.6.1.2). Whoever stops at the first criterion gets long cables and cables with high fault levels wrong.

## Standard
ABNT NBR 5410:2004, corrigendum of 2008, confirmed in 2018. The revision was under national consultation in 2026. Confirm the current edition before issuing. Clauses used: 6.2.5, 6.2.6, 6.2.7 and 6.4.3.

## Inputs
- Design current Ib in A, power factor, voltage in V, length in m.
- Installation method and cable insulation. PVC works at 70 °C, EPR and XLPE at 90 °C.
- Ambient temperature, number of circuits together and how they are arranged: bundle or single layer.
- Chosen protection (In or setting range) and fault level where the cable starts.

## Step by step
1. Define the reference method (A1, A2, B1, B2, C, D, E, F, G). If the route changes, the worst section applies (6.2.5.8).
2. Read the ampacity in Tables 36 to 39 of the standard.
3. Correct it: Iz = table I × ft (Table 40) × fa (Tables 42 to 45).
4. Require Ib ≤ In ≤ Iz. For a motor with an overload relay, In is the setting.
5. Three-phase voltage drop: ΔV% = 100·√3·I·L·(r·cosφ + x·sinφ)/V, with r and x in Ω/km and L in km.
6. Compare with the limit in 6.2.7: 4 % on the final circuit, 5 % in total with low-voltage supply, 7 % with your own transformer.
7. Check short circuit (`nbr5410-overcurrent`) and shock (`nbr5410-shock-protection`).
8. Apply the copper minimum: 1.5 mm² for lighting, 2.5 for power, 0.5 for control.
9. Neutral: equal to the phase, except under the conditions of 6.2.6.2. With a lot of 3rd harmonic it may exceed the phase.

## Calculation: R2, 36 kW heater at 380 V
- Ib = 36000/(√3·380) = 54.7 A. C63 breaker.
- 25 mm² in B1: 89 × 0.87 (40 °C) × 0.72 (grouping) = 55.7 A. It passes on current and fails on protection, because 55.7 < 63.
- 35 mm²: 110 × 0.87 × 0.72 = 68.9 A. It passes.
- Drop: 0.14 % over 9 m, plus 0.39 % in the feeder, gives 0.53 %. Here the protection decided.

## Site traps
- The 0.72 tray factor is for a single layer. The installer ties everything in a bundle and the factor drops close to 0.5.
- Future spare space in the tray counts in the grouping today.
- Reactance matters in thick cable. In the 95 mm² feeder the drop goes from 0.388 % to 0.413 % with x = 0.09 Ω/km.
- EPR cable connected to a 70 °C terminal or breaker loses the 90 °C advantage at the termination.

## Reject if
- The sheet shows the size and doesn't show method, ft and fa.
- In > Iz, even with Ib well below.
- The drop was added only over the final section, without the feeder.
- The PE is below what Table 58 or the adiabatic calculation asks for.

## In the program
- Checks: Ib ≤ protection ≤ Iz, total drop within the project limit and PE by the phase size rule.
- Only knows: copper, PVC, three loaded conductors, method B1, up to 120 mm², temperatures from 30 to 50 °C in steps of 5.
- Doesn't check: reactance, change of method along the route, neutral with harmonics, drop at start and short circuit in the cable. Grouping is typed in and isn't applied to the feeder.

## Needs a person
A qualified professional signs the criterion and the calculation. In the field, confirm route, length and how many cables really ended up together.
