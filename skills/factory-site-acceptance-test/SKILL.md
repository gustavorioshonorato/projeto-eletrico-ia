---
name: factory-site-acceptance-test
description: Writes factory (FAT) and site (SAT) acceptance test protocols with step, expected value, criterion and record, following IEC 62381. Use before releasing a panel, program or system for shipment and at commissioning.
---
# FAT and SAT

The FAT exists to find mistakes where they are cheap to fix. A swapped wire on the bench takes five minutes. On site, it takes the team's day.

## Standard
IEC 62381:2024, edition 3 (FAT, FIT, SAT and SIT in process automation). There is a 2026 ANSI/ISA-62381 adoption. Panels follow the routine verification of NBR IEC 61439-1:2016. Machines follow the tests of NBR IEC 60204-1:2025.

## Inputs
- Project at the revision under test, functional description, I/O list, cause and effect matrix.
- PLC and HMI programs with an identified version.
- 4-20 mA simulator, switches for digital signals, power supply, instruments with a certificate.
- Who signs for the client and for the supplier.

## Step by step
1. Freeze the revision. Write the version of each file on the first page.
2. Inspection: materials against the list, labels, torque, clearances, cleanliness.
3. Electrical: PE continuity, insulation, polarity and voltage of each 24 V branch.
4. I/O point by point: from the terminal to the screen. Digital in both states, analogue at five values.
5. Normal sequence, with the times recorded.
6. Faults: broken wire, contactor that doesn't close, lost communication, power that fails and returns.
7. Safety: each button and door, simulated welded contact, reset.
8. Open items with a class: A prevents shipment, B is solved before commissioning, C is improved later. Each with an owner and a date.
9. The SAT repeats what transport and installation may have changed, and adds rotation, complete loops and load.

## Calculation: I/O time for the brewery
- 45 digital points at 3 min, 12 analogue inputs at 10 min, 6 outputs at 8 min.
- 135 + 120 + 48 = 303 min, close to 5 h with two people, with no corrections.
- Setting aside "a morning for the whole FAT" was wrong from the start.

## A protocol line that works
| Step | Action | Expected | Measured | Ok |
|---|---|---|---|---|
| 5.12 | Inject 12 mA at X3:34 to 36 (TT-205) | screen 10 °C ± 0.2 | | |
| 5.13 | Open the TT-205 wire | "bad signal" within 5 s | | |
| 7.03 | Hold K1 closed and reset KS-01 | KS-01 doesn't reset | | |

## Site traps
- Forcing a variable in the PLC and marking it as tested. The test starts at the terminal.
- Script written by the programmer, covering only the path that works.
- Correcting the program halfway and not repeating what had already passed.
- Client signs with an open list that has no class or deadline.

## Reject if
- "Works as designed" appears in place of the expected value.
- The protocol tests no faults.
- The instrument certificate has expired.
- The version tested differs from the one delivered.

## In the program
- Checks: that each I/O point is in a diagram and each loop reaches its channel. The `io` list in `projeto.json` can generate the lines of the protocol.
- Doesn't check: assembly, PLC program, response time and test results.

## Needs a person
The whole test. The supplier carries it out, the client witnesses it and both sign. A safety function requires validation by a competent professional.
