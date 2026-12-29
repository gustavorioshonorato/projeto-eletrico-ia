---
name: iec-60909-short-circuit
description: Calculates maximum, minimum and peak short-circuit current with the IEC 60909 method, using the c factor, impedances and motor contribution. Use to check Icu, busbars and whether the protection trips at the end of the cable.
---
# Short circuit following IEC 60909

There are two calculations. The maximum chooses Icu and busbars. The minimum shows whether the protection sees the fault at the end of the cable.

## Standard
IEC 60909-0:2026, edition 3, published in July 2026 to replace the 2016 one. The calculations below use the method and c factor of the 2016 edition. Check what the new one changed before signing. ABNT adoption not confirmed.

## Inputs
- Fault current or fault power of the supply, maximum and minimum, with R/X. Ask the utility in writing.
- Transformer: S, voltages, uk % and losses.
- Cables: material, size, length, reactance.
- Motors connected at the same time.

## Step by step
1. Draw the points: supply, busbar and end of each circuit.
2. Supply: ZQ = c·Un/(√3·Ik). Split it into R and X.
3. Transformer: ZT = (uk/100)·Un²/S. Apply the standard's KT correction in the maximum calculation.
4. Cable at 20 °C for the maximum. For the minimum, copper hot at the end of the fault.
5. Maximum: Ik3 = c·Un/(√3·Z), with c = 1.05 for low voltage with 6 % tolerance, or 1.10 with 10 %.
6. Peak: ip = κ·√2·Ik3, with κ = 1.02 + 0.98·e^(−3R/X).
7. Minimum phase to earth: c = 0.95 in low voltage. The loop adds phase and PE, or sequence components.
8. Motors: add their contribution when their rated current is relevant. A diode-input drive doesn't feed the fault back to the supply.
9. Final table: point, Ik3, ip, minimum Ik1, Icu, trip and result.

## Calculation: brewery, 10 kA at the supply, 30 m of 95 mm²
- ZQ = 1.05 × 380/(√3 × 10000) = 0.0230 Ω. With R/X = 0.1: X = 0.0229 and R = 0.0023.
- Cable at 20 °C: R = 0.0178 × 30/95 = 0.0056 Ω. X = 0.09 × 0.03 = 0.0027 Ω.
- Ik3 at the busbar = 8.6 kA. κ = 1.41 and a peak of 17.1 kA.
- The example's sheet gives 8.04 kA, because it uses c = 1 and a supply power factor of 0.5. The 7 % difference comes from the assumptions: write them on the sheet.
- Minimum at the end of R2, from the sheet: 3132 A. The C63 trips at up to 630 A. It passes.

## Site traps
- Using only the maximum fault level and approving the end of an 80 m cable without looking at the minimum.
- A generator instead of the grid: the current drops a lot and the breaker may not trip magnetically.
- A renovation changes the transformer and nobody redoes the calculation.
- Adding impedance magnitudes that have different angles.

## Reject if
- The incoming fault level has no source or date.
- Icu is lower than Ik3 at that point.
- The sheet doesn't state c, cable temperature and R/X.
- The minimum current is missing.

## In the program
- Checks: motor breakers against `icc_ka`, the fault level at the supply; miniature breakers and the main breaker against the fault current reaching the panel, with the supply cable. `icc_ka` is a value you type.
- Doesn't check: peak, minimum and motor contribution. The `curto_circuito` sheet shows the minimum at the end of each cable, but it doesn't reject the project.

## Needs a person
Fault data from the utility and a study signed by a qualified professional. An impedance measurement at the panel confirms the assumption.
