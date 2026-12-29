---
name: nbr5410-final-inspection
description: Builds the script for visual inspection and tests before energising following NBR 5410, with expected values taken from the project. Use when creating the test sheet, commissioning or acceptance of the installation.
---
# Final verification before energising

A good script says what the instrument should show. A list with "check continuity" and an empty box doesn't help whoever is in the field.

## Standard
ABNT NBR 5410:2004 (confirm the current edition), chapter 7. Visual inspection is in 7.2.3 and comes before the tests. A machine also goes through NBR IEC 60204-1:2025.

## Inputs
- As-built project, at the same revision as the site.
- Cable list with size and length.
- Settings: motor breaker, relays, timers, drive parameters.
- Calibrated instruments: milliohmmeter or continuity tester at 200 mA, insulation tester, RCD tester, phase sequence meter.

## Step by step
1. De-energise and lock out following NR-10. Confirm absence of voltage.
2. Visual: size, colour, tightening with torque, labelling, IP, distance, labels, document on the door.
3. Continuity of the PE and bonding connections. Compare with the calculated value of the cable.
4. Insulation between live conductors and earth, in DC. Disconnect drive, power supply, SPD and PLC first.
5. Automatic disconnection: Zs, or a calculation with the measured PE. RCD with current and time.
6. Energise in stages: supply, 24 V control, one load at a time.
7. Phase sequence and rotation of each motor, uncoupled when turning backwards breaks something.
8. Functional: emergency stop, reset, phase loss, level, temperature, return of power.
9. Measure the current of each motor and compare it with the nameplate. Record value, instrument, date and person.

## Calculation: expected value on the sheet
- PE resistance = 0.01786·L/S, in Ω, at 20 °C.
- R2: 16 mm², 9 m, 10 mΩ. Mill: 2.5 mm², 14 m, 100 mΩ. Feeder: 50 mm², 30 m, 10.7 mΩ.
- A reading of 45 mΩ on R2's PE "passes" a generic 1 Ω limit. The calculation shows there is a bad lug.

## Site traps
- Insulation tester with the drive connected: it burns the input. Write on the sheet which terminals to open.
- An SPD lowers the insulation reading and looks like a bad cable. Remove the module during the test.
- A cable end left without its lug after the test. Tighten again and mark it.
- A centrifugal pump turning backwards still pumps. Low flow becomes a "process problem".
- Emergency stop tested only at the door button. Test every button, one by one.

## Reject if
- The script has no expected value and no field for the measured one.
- The test for loss and return of power with control in automatic is missing.
- The insulation test doesn't say what to disconnect.
- The sheet says to tighten screws and doesn't give the torque or where to find it.

## In the program
- Checks: what is drawn, such as wire, tag, connected load and PLC point. It creates the basis for the script.
- Doesn't check: anything that was built. `APROVADO` on the screen doesn't replace a single test.
- The example's sheet of tests before switching on is a starting model.

## Needs a person
All the tests. A qualified professional signs the report and the technical responsibility record. Work inside a panel requires NR-10 authorisation.
