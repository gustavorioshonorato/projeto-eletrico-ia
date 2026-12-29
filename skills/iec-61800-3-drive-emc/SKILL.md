---
name: iec-61800-3-drive-emc
description: Defines EMC category, filter, screened cable, earthing and separation for drives following IEC 61800-3. Use when designing a panel with a drive or investigating an unstable analogue signal or dropped communication.
---
# Drive EMC

The drive switches hundreds of volts in under a microsecond. The high-frequency current returns by some path: you choose it, with screening and an unpainted plate.

## Standard
IEC 61800-3:2022, edition 4, with a 2025 corrigendum. ABNT adoption not confirmed. The drive manual says with which filter, cable and frequency it meets each category.

## Inputs
- Environment: first (public network that supplies homes) or second (industrial with its own transformer).
- Model, voltage, current, switching frequency, internal filter.
- Length and type of the motor cable.
- Earthing system. In IT, the ordinary filter is usually not allowed.
- Nearby signals: 4-20 mA, PT100, encoder, RS-485.

## Step by step
1. Choose the category. C1: first environment, no restriction. C2: first environment, installed by a professional. C3: second environment. C4: 1000 V, 400 A or a complex system, with an EMC plan.
2. Copy the accepted combination from the manual: filter, metres of cable, switching frequency.
3. Motor on a symmetrical screened cable. Screen clamped over 360° at both ends.
4. Unpainted galvanised plate under the filter and the drive.
5. Separate into three groups: supply, motor cable, signal. Keep 200 mm apart or use an earthed divider. Cross at 90°.
6. 4-20 mA screen: earthed at one end, usually at the panel.
7. Line reactor for harmonics; EMC filter for high frequency. One doesn't do the other's job.
8. Long cable: check the voltage peak at the motor. Use a dV/dt or sine filter when the manual asks for it.
9. Upstream RCD: type and current as the manufacturer states.

## Calculation: why a pigtail ruins the screen
- A 5 cm pigtail has close to 50 nH.
- At 10 MHz: X = 2π × 10·10⁶ × 50·10⁻⁹ = 3.1 Ω.
- A 1 A noise current generates 3.1 V right at the cable entry. A 360° clamp stays far below that.

## Example: brewery
Four drives, screened motor cables, tray with a divider at 200 and 100 mm. The example doesn't declare the category. A real project has to.

## Site traps
- A contactor between drive and motor opening under load.
- The motor cable running in a duct next to the analogue card.
- An EMC gland on a painted plate.
- Raising the switching frequency to quieten the motor: leakage, heat and noise go up.

## Reject if
- "Screened cable" appears without the detail of how to clamp the braid.
- The category or the matching filter is missing.
- Motor power and signal share the same compartment.
- The filter was connected to an IT system without consulting the manual.

## In the program
- Checks: voltage reaching the drive's start input, current of the model and breaker from the catalogue.
- Doesn't check: category, filter, metres of cable, separation, screening and RCD.

## Needs a person
An EMC test when there is a contract, a complaint or category C4. At commissioning, measure the noise on the 4-20 mA with all the drives running.
