---
name: nbr14039-medium-voltage
description: Guides the incoming supply, substation, transformer, 50/51 protection and cable from 1 to 36.2 kV following NBR 14039. Use when the site is supplied at medium voltage or when the panel depends on the fault power of its own transformer.
---
# Medium-voltage supply

Medium voltage starts at the utility. A project that doesn't follow its standard comes back from approval, however good the calculation is.

## Standard
ABNT NBR 14039:2021, confirmed in December 2026. Valid for installations from 1.0 to 36.2 kV. The local utility's technical standard has its own requirements: ask for the current revision. Work safety follows NR-10.

## Inputs
- Utility letter: voltage, fault power (or three-phase and phase-to-earth fault current), X/R, maximum relay setting.
- Demand in kVA and expected growth.
- Transformer: power, voltages, impedance z in %, vector group, oil or dry insulation.
- Location of the substation, truck access, distance to the main panel.

## Step by step
1. Confirm the type of entry allowed for the power: outdoor post, masonry substation or metal-clad switchgear.
2. Primary: I1 = S/(√3·V1). Secondary: I2 = S/(√3·V2), with S in kVA, V in kV and I in A.
3. Fault at the secondary, with an infinite supply: Isc = I2/(z/100). It is on the safe side for choosing Icu.
4. Relay 51: above the load with growth and below the utility's limit.
5. Relay 50: above the inrush current and the reflected secondary fault; below the minimum fault at the primary.
6. Draw the transformer damage curve and check that the relay stays below it.
7. Medium-voltage cable: ampacity, short circuit in the screen, bending radius and the right termination for the location.
8. Line surge arresters at the overhead-underground transition and next to the transformer to be protected.
9. Interlocked isolation: the off-load switch can't open before the breaker.

## Teaching example: 300 kVA, 13.8 kV to 380 V, z = 4.5 %
- Primary: 300/(√3 × 13.8) = 12.6 A. Secondary: 300/(√3 × 0.38) = 456 A.
- Fault at the secondary: 456/0.045 = 10.1 kA. That is the order of the 10 kA the brewery example uses as input.
- Changing to 500 kVA with the same z raises it to 16.9 kA and rules out every 10 kA breaker in the panel.

## Site traps
- A protection CT that saturates during a fault. Check its class with the real current and burden.
- Insulating oil near a walkway with no containment basin or fire wall.
- Backfeed from the client's generator. It needs an interlock accepted by the utility.
- A connection request with installed load and no demand figure: the contract stays high for years.

## Reject if
- The setting was copied from another project.
- The single-line doesn't show the delivery point and the boundary of responsibility.
- The Icu of the low-voltage breakers was not reviewed with the chosen transformer.
- Interlocking or provision for temporary earthing is missing.

## In the program
- Checks: nothing in medium voltage. The supply's `icc_ka` is typed into `projeto.json`, with no check of where it came from.
- Doesn't check: relay, CT, VT, transformer, medium-voltage cable, coordination and utility standard.

## Needs a person
Design, protection study and utility approval by a qualified professional. Tests on relay, CT, transformer and cable before energising. Work on the public power system requires NR-10's specific training.
