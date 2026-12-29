---
name: nbr5410-surge-protection
description: Chooses class, Uc, Up and connection of the SPD following NBR 5410 and coordinates it with NBR 5419. Use at the panel supply, on signals coming from outside the building and when there is lightning protection.
---
# Surge protective device (SPD)

A good SPD with a long cable protects badly. The sheet has to show the device, its protection and the path to the earth bar.

## Standard
ABNT NBR 5410:2004 (confirm the current edition), clauses 5.4.2 and 6.3.5.2. Product: ABNT NBR IEC 61643-11:2021, with a 2022 corrigendum. With lightning protection, NBR 5419-4:2026 also applies.

## Inputs
- Voltage and earthing system.
- Is there lightning protection or an incoming overhead line? That decides the class.
- Impulse withstand of the equipment: category II, III or IV.
- Fault level at the point and maximum fuse accepted by the SPD manufacturer.
- Real connection length: phase to SPD, plus SPD to PE bar.

## Step by step
1. Class I (Iimp, 10/350 µs wave) at the entry of a building with lightning protection or at risk of a direct strike. Class II (In, 8/20 µs wave) for surges conducted by the line.
2. Minimum Uc: 1.1·Uo between phase and PE in TN-S. At 220 V it gives 242 V; the market offers 275 V.
3. Up of at most 2.5 kV at the entry of a 220/380 V installation. For electronics, look for less.
4. Minimum currents: In of 5 kA per pole for class II, Iimp of 12.5 kA for class I.
5. Back-up protection from the catalogue, with the fault level at the point. Decide whether an SPD failure switches off the panel or only the SPD.
6. Total connection of up to 0.5 m. If it doesn't fit, take the phase through the SPD terminal and on to the panel (V connection).
7. SPD earth: copper of at least 4 mm², 16 mm² when there is lightning protection.
8. Take the signalling contact to the PLC. A burnt SPD doesn't announce itself.
9. A 4-20 mA signal that leaves the building has its own SPD, at both ends when the instrument is expensive or critical.

## Calculation: what the cable adds
- Voltage along the cable: U = L·di/dt. Straight, L is close to 1 µH/m.
- A 5 kA surge in 8 µs: 0.625 kV per metre.
- With 0.5 m: 0.31 kV. With 2 m: 1.25 kV.
- An SPD with an Up of 1.5 kV and 2 m of cable delivers 2.75 kV to the panel. It exceeds 2.5 kV although the catalogue is right.

## Site traps
- The SPD earth cable with the excess coiled up. Each turn increases the inductance.
- An SPD between phase and neutral in a panel with no neutral-PE module. Check the manufacturer's connection diagram.
- An SPD after the main RCD: the surge trips the RCD.
- Clean and dirty wires tied together. The surge passes from one to the other.

## Reject if
- The sheet says "SPD 45 kA" and gives no class, Uc and Up.
- No back-up protection is indicated.
- The plate drawing leaves more than 0.5 m and nobody recalculated.
- The building has lightning protection and there is only class II at the entry.

## In the program
- Checks: tag, connected pins, auxiliary contact within the quantity in the specification.
- Doesn't check: class, Uc, Up, current, back-up and connection length.
- In the example, the BPE-2 bar sits next to the SPD to shorten the path. That was the designer's decision.

## Needs a person
Coordination with the lightning protection belongs to whoever signs NBR 5419. The manufacturer confirms coordination between SPDs of different classes.
