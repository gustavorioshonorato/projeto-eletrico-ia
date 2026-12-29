---
name: iec-60947-switchgear
description: Selects breakers, disconnectors, contactors, motor breakers and buttons following the IEC 60947 series, by utilisation category and coordination. Use when building a bill of materials or replacing a part with an equivalent.
---
# Switching and protection following the 60947 series

"25 A contactor" is not a specification. The same device carries 25 A in AC-1 and only 9 A in AC-3.

## Standard
- NBR IEC 60947-1:2013, general rules, and -2:2013, circuit breakers. Both were under national consultation until November 2026.
- NBR IEC 60947-3:2014, disconnectors. NBR IEC 60947-4-1:2018, contactors and motor starters.
- NBR IEC 60947-4-2:2011, soft starters and semiconductors. NBR IEC 60947-5-1:2020, auxiliary contacts and buttons.
- IEC already has -2:2024 and -4-1:2023. Check which edition the catalogue declares.

## Inputs
- Load: motor, resistor, transformer, capacitor. Current, voltage and operations per hour.
- Fault level at the point and upstream protection.
- Coil voltage and auxiliary contacts needed.
- Temperature inside the panel and altitude above 2000 m.

## Step by step
1. Find the category. AC-1 resistor; AC-3 squirrel-cage motor, switched off while running; AC-4 inching and reversing; AC-15 AC coil; DC-13 DC coil.
2. Read the operational current Ie in that category and at the site voltage. AC-3 at 440 V differs from 220 V.
3. A contactor at the input of a drive works in AC-1, because it closes with no load when the control is well designed.
4. Motor breaker: the range contains the nameplate current, away from the end of the scale.
5. Icu ≥ fault level. Ics says how much it withstands and stays in service.
6. Starter coordination: type 1 accepts damage to the contactor; type 2 accepts only light contact welding, easy to separate. Use the manufacturer's table with the exact codes.
7. Main disconnector: AC-23 for motors, AC-21 for resistors. Handle that takes a padlock.
8. Count NO and NC. A safety reset contact calls for a mirror contact (contactor) or a force-guided one (relay).

## Example: three contactors in the brewery
| Load | Current | Criterion |
|---|---|---|
| Mill, 3 cv | 4.76 A | AC-3 of 9 A or more |
| R1, 24 kW | 36.5 A | AC-1 ≥ 36.5 × 1.2 = 43.8 A |
| R2, 36 kW | 54.7 A | AC-1 ≥ 54.7 × 1.2 = 65.6 A |

R1's contactor in the catalogue has 50 A in AC-1 and only 32 A in AC-3. On a 36 A motor it would be rejected.

## Site traps
- A 24 Vdc coil draws current the PLC output can't give. Use an interface relay and a suppressor.
- A diode across the coil delays the contactor's opening. In a safety circuit this counts in the stopping time.
- Changing brand breaks the type 2 coordination table, even with the same current.
- An auxiliary contact with 5 V and 1 mA oxidises. Look at the minimum load.

## Reject if
- The item in the list has no category, coil voltage and contacts.
- Coordination was mentioned with no manufacturer's table.
- A disconnector was used as a breaker.
- The drawing asks for more contacts than the part has.

## In the program
- Checks: Icu of the motor breaker against the fault level at the supply, Icu of the miniature and main breakers against the fault current at the panel, contactor with `ac3` or `ac1` above the current, motor breaker range and number of NO and NC contacts per tag.
- Doesn't check: voltage column, AC-4, coordination, electrical life, mirror contact and coil current at the PLC output.

## Needs a person
The manufacturer confirms the coordination in writing. Whoever signs the project approves any replacement by an equivalent.
