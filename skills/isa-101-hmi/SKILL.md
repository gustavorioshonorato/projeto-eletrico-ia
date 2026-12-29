---
name: isa-101-hmi
description: Designs HMI screens following ISA-101, with hierarchy, functional colour, motor states and navigation. Use when drawing the screens sheet, choosing colours or reviewing an HMI nobody understands.
---
# HMI following ISA-101

A good screen looks dull in normal operation. Colour appears when something is out of place.

## Standard
ANSI/ISA-101.01-2015 (confirm the current edition). IEC has IEC 63303:2024 on the same subject. Alarms follow `isa-18-2-alarms`.

## Inputs
- Operator tasks per shift, in the order they happen.
- I/O list, cause and effect matrix, recipes.
- Screen size, reading distance, use of gloves, light at the location.
- Access levels: operation, maintenance, engineering.

## Step by step
1. Write the style guide before the first screen: colour, font, symbol, button.
2. Build the hierarchy: level 1 overview, 2 area, 3 equipment, 4 diagnostics. Up to three touches from overview to detail.
3. Light grey background. Pipes and motors in grey. Red and yellow are reserved for alarms.
4. Never show a state by colour alone: add text, shape or fill. Some operators can't tell red from green.
5. A value always has a unit and, when it helps, a bar with the normal range.
6. Separate these motor states: stopped, starting, running, fault, interlocked, manual, no communication.
7. A command that causes a loss asks for confirmation with the equipment name.
8. A bad value is shown as bad. Never freeze the last number without a warning.
9. Text height: distance in mm divided by 200, as a starting point. At 700 mm it gives 3.5 mm.

## Calculation: contrast between colour and background
| Pair | Contrast |
|---|---|
| Black on light grey (C0C0C0) | 11.5 to 1 |
| Pure red on the same grey | 2.2 to 1 |
| White on dark red (C00000) | 6.5 to 1 |
| Pure green on white | 1.4 to 1 |

Common target: 4.5 to 1 for text. Red letters on a grey background fail. Use a dark red box with white letters.

## Site traps
- A shiny 3D tank with the value in size 8 font.
- Green for running and red for stopped: a stopped plant fills with red and the alarm disappears.
- A "Start" button that turns into "Stop" in the same place. A double touch does the opposite.
- Confirming the command from the PLC output. Use the contactor feedback.
- Manual mode left on. Show it in the overview.

## Reject if
- Colour is the only difference between two states.
- The screen doesn't distinguish a command sent from equipment running.
- The unit or the bad signal indication is missing.
- The emergency stop exists only as a button on the screen.

## In the program
- Checks: legible text inside the HMI sheet, with no overlap.
- Doesn't check: colour, contrast, hierarchy, states and the link between the screen and the PLC tag. The HMI screens sheet is a drawing; the HMI program is another job.

## Needs a person
A test with a real operator: give them a fault and time how long they take to find the cause. Fix the screen, not the operator.
