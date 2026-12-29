---
name: iec-61511-process-safety
description: Handles a safety instrumented function (SIF) in a process following IEC 61511, with SIL, PFDavg, test interval and separation from control. Use when level, pressure or temperature can cause an explosion, a leak or death.
---
# Process safety and SIL

SIL comes out of the hazard study. Whoever starts by buying a "SIL 2 transmitter" started at the end.

## Standard
ABNT NBR IEC 61511-1:2024, with a March 2026 corrigendum, and 61511-2:2025 (guidance). At IEC, part 1 is from 2016 with a 2017 amendment. A machine with moving parts follows `iso-13849-safety-function`.

## Inputs
- HAZOP or another study, with cause, consequence and existing barriers.
- The company's tolerable risk criterion.
- Dangerous undetected failure rate λDU of each element, in 1/h, with a certificate or field history.
- Test interval TI in h, process response time, availability target.

## Step by step
1. Do the LOPA: frequency of the cause × PFD of the independent barriers. Compare with the tolerable value.
2. The missing reduction is the RRF of the SIF. SIL 1: 10 to 100. SIL 2: 100 to 1000. SIL 3: 1000 to 10,000.
3. Write the specification (SRS): variable, trip point, safe state, time, reset, bypass.
4. Choose the architecture: 1oo1, 1oo2, 2oo3. Check the fault tolerance required.
5. Calculate 1oo1: PFDavg ≈ λDU·TI/2. Add sensor, logic and final element.
6. Separate it from the process PLC: its own sensor, impulse tapping, logic and valve.
7. Time: detection + logic + valve in less than half the process safety time, as a rule of thumb.
8. Write the periodic test step by step. Without the test, the calculation in item 5 is not valid.
9. Control bypass and changes with a document and a deadline.

## Calculation: high level closing a valve (example rates)
- λDU: sensor 1·10⁻⁶, logic 1·10⁻⁷, valve 2·10⁻⁶ per hour. Yearly test, TI = 8760 h.
- PFD: 0.00438 + 0.00044 + 0.00876 = 0.0136. RRF = 74, SIL 1 range.
- The valve accounts for almost two thirds of the value. A better transmitter changes almost nothing.

## Site traps
- The same transmitter for control and interlock. If it sticks, both go blind.
- A valve that hasn't moved for years and jams on the first demand. A partial test helps.
- A manual valve left closed at the pressure switch tapping.
- An alarm with operator response counted as a barrier with no time to act.

## Reject if
- There is a SIL on the drawing and no hazard study to justify it.
- The SIF goes through the ordinary PLC.
- The TI in the calculation differs from the maintenance plan.
- Bypass with no record and no alarm.

## In the program
- Checks: each loop has +24 V, its own fuse and the right channel.
- Doesn't check: SIL, PFD, independence, voting, bypass and time.
- In the example, LSL and TSH in series cut the heaters by wire. They are interlocks; they have no calculated SIL.

## Needs a person
A hazard study by a multidisciplinary team, SIL verification by a specialist and a test of the complete loop in the plant.
