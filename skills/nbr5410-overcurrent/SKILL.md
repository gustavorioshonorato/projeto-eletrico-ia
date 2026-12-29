---
name: nbr5410-overcurrent
description: Chooses and checks breakers or fuses against overload and short circuit following NBR 5410, including Icu, energy in the cable and selectivity. Use when closing a load schedule, single-line or breaker list.
---
# Overload and short circuit

These are two separate questions. Overload: does the breaker open before the cable cooks? Short circuit: can it break the current, and can the cable wait for it?

## Standard
ABNT NBR 5410:2004 (confirm the current edition), clauses 5.3.4 and 5.3.5. Industrial panel breakers follow NBR IEC 60947-2. Modular ones may be NBR NM 60898 or IEC 60898-1: read the label, because the breaking capacity changes.

## Inputs
- Ib, In, Iz and breaker curve.
- Maximum fault current at the point of installation and minimum at the end of the cable, in A.
- Icu and Ics at the site voltage, and the manufacturer's I²t curve.
- Cable size and insulation. k = 115 for copper with PVC up to 300 mm², 143 for EPR and XLPE.

## Step by step
1. Overload: Ib ≤ In ≤ Iz and I2 ≤ 1.45·Iz. I2 is the current at which it certainly trips within the conventional time.
2. Breaker Icu ≥ maximum fault current at the point. If not, study back-up protection with the manufacturer's table.
3. Energy in the cable: I²t let through by the breaker ≤ k²·S². Use the manufacturer's curve when it opens in under 0.1 s.
4. Minimum fault: the current at the end of the cable has to reach the magnetic trip. Curve C trips between 5 and 10 times In; use 10.
5. Selectivity: compare the curves up to the fault level at the point. Above the crossing, only tests published by the manufacturer count.
6. Write the result per circuit: Icu, fault current, trip, minimum current and selectivity limit.

## Calculation: chiller, C16 with 4 mm² cable and 12 m
- Iz = 28 × 0.87 × 0.72 = 17.5 A. I2 = 1.45 × 16 = 23.2 A, below 1.45 × 17.5 = 25.4 A. It passes.
- k²S² = (115 × 4)² = 211,600 A²s. At 10 kA the cable lasts 2.1 ms.
- A breaker that opens in half a cycle (8.3 ms) destroys this cable. It only passes with a limiting breaker and I²t from the catalogue.
- Minimum fault calculated on the sheet: 973 A at the end. The C16 certainly trips from 160 A. It passes with margin.

## Site traps
- 10 kA on an "Icn" label (60898) and 10 kA of "Icu" (60947-2) come from different tests.
- A small motor breaker usually has a huge Icu, and from 10 A up it drops a lot at 380 V. Read it per model.
- Replacing the transformer with a larger one raises the fault level and invalidates every Icu in the panel.
- Curve D rides through the motor's start and may leave the end of the cable with no magnetic trip.

## Reject if
- A breaker has an Icu below the fault level at its point, with no back-up table attached.
- The sheet says "selective" without saying up to how many amperes.
- A 2.5 or 4 mm² cable leaves a busbar with a high fault level and nobody showed the I²t.
- Two parallel cables share a breaker without a calculation for each.

## In the program
- Checks: Ib ≤ In ≤ Iz per circuit and at the main breaker. It also checks, on the drawing, whether opening the protection switches off the load.
- Checks: Icu of the motor breaker against the fault level at the supply, and Icu of the miniature and main breakers against the fault current reaching the panel, when they are in the catalogue.
- Doesn't check: I2, I²t, minimum fault and selectivity.
- The short-circuit sheet does part of these calculations. They belong to the sheet: if the result is bad, the checker doesn't reject.

## Needs a person
The short-circuit study and the protection settings belong to a qualified professional. I²t and the selectivity table come from the manufacturer, with document and page.
