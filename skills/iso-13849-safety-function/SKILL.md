---
name: iso-13849-safety-function
description: Calculates the performance level (PL) of a safety function following ISO 13849-1, with PLr, category, MTTFd, DC and CCF. Use for emergency stops, interlocked doors, light curtains and safe stop of drives.
---
# Safety function and PL

The PL belongs to the whole function: sensor, logic and contactor. A "PL e" relay with a single contactor doesn't deliver PL e.

## Standard
ABNT NBR ISO 13849-1:2019 and 13849-2:2019 (validation). ISO published the fourth edition of part 1 in 2023. Record which one you used: the new edition changed specification and validation.

## Inputs
- Risk assessment with severity S, frequency F and possibility of avoidance P.
- Circuit diagram with both channels.
- B10d of each part that wears, from the manufacturer. MTTFd or PFHd of the electronic ones.
- Cycles: operations per hour, hours per day, days per year.

## Step by step
1. Write the function in one sentence: "opening cover SM-01 switches off the mill and prevents starting until reset".
2. PLr from the graph: S1 or S2, F1 or F2, P1 or P2, from "a" to "e".
3. Choose the category: B, 1, 2, 3 or 4. Category 3 accepts one fault without losing the function. Category 4 also detects the accumulation of faults.
4. nop = operations/h × h/day × days/year. MTTFd = B10d/(0.1·nop), in years.
5. Add in series within the channel: 1/MTTFd = Σ 1/MTTFd of each part. Ranges: 3 to 10 low, 10 to 30 medium, 30 to 100 high. The channel is capped at 100 in most cases.
6. DC: below 60 % none, 60 to 90 low, 90 to 99 medium, 99 or more high.
7. Common cause failure (CCF): 65 points or more in categories 2, 3 and 4.
8. Read the PL from the standard's figure or table with category, MTTFd and DC. Compare it with PLr.
9. Validate following part 2: cause each fault and write down what happened.

## Calculation: mill cover (example B10d, replace with the catalogue's)
- 6 openings/h × 16 h × 250 days = 24,000 per year.
- Switch with a B10d of 2 million: 833 years. Contactor with 1.3 million: 542 years.
- In series: 328 years, entered as 100. High MTTFd.
- The weak point is DC: switches in series in one channel reduce the chance of finding a fault. That DC decides the PL.

## Site traps
- Two channels in the same cable, crushed by the same door. It counts as common cause.
- A single contactor after the relay: the dual channel ended there.
- A feedback contact made with an ordinary auxiliary, with no declared mechanical link.
- The drive's STO used without reading the cable and test pulse requirements.

## Reject if
- The PL appears without PLr, or PLr without a risk assessment.
- A "typical" B10d with no manufacturer.
- A category 3 function with a single switching element.
- There is no validation plan with fault simulation.

## In the program
- Checks: pins connected and relay and contactor contacts within the quantity the part has.
- Doesn't check: PLr, category, MTTFd, DC, CCF and short circuit between channels. The example has a two-channel circuit and no PL calculation.

## Needs a person
A professional with experience in machine safety signs PLr and validation. The fault test is done on the machine.
